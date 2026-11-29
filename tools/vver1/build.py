"""VVER1 builder: turns an edit config (list of source segments + text beats) into a 1:1 clip for Remotion (src/vver1/VVER1.tsx).
usage: python3 tools/vver1/build.py tools/vver1/projects/<project>.py
needs: the source video, a word-level transcript (tools/transcribe.py), models/yunet.onnx

Steps
  1. cut every segment from the source and join them into public/vver1/<name>.mp4 (30 fps, 10 ms audio fades at each join -> no clicks)
  2. detect faces on every frame (YuNet), per segment keep the main face, reject outliers, fill gaps, smooth (zero-phase) and
     speed-limit -> camera centre per frame for the 1:1 crop (no jitter, no jumps inside a shot)
  3. build captions from the transcript (speaker label + 1-2 lines, keyword colours) and timed beats
  -> src/vver1/<name>.json"""
import importlib.util, json, os, re, subprocess, sys
import cv2, numpy as np

FPS = 24  # timeline fps = source frame rate (23.976 played at 24: no duplicated frames, 0.1% speed, audio re-synced per segment)
spec = importlib.util.spec_from_file_location('proj', sys.argv[1]); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
NAME, SRC = P.NAME, P.SRC
SEGS = P.SEGMENTS
CENSOR = {'fuck': 'F**K', 'fucking': 'F**KING', 'shit': 'SH*T', 'damn': 'DAMN', 'dick': 'D**K', 'bitch': 'B**CH'}

def run(cmd): subprocess.run(cmd, check=True)

def cut():
    os.makedirs('public/vver1', exist_ok=True); out = f'public/vver1/{NAME}.mp4'
    tmp = f'footage/vver1/{NAME}_parts'; os.makedirs(tmp, exist_ok=True); parts = []
    for i, s in enumerate(SEGS):
        n = round((s['b'] - s['a']) * FPS); d = n / FPS; p = f'{tmp}/{i:02d}.mp4'
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{s['a']:.3f}", '-i', SRC, '-t', f'{d:.4f}',
             '-vf', f'setpts=N/({FPS}*TB),scale=1920:1080,setsar=1', '-r', str(FPS), '-frames:v', str(n),
             '-af', f'aresample=48000,apad,atrim=0:{d:.4f},afade=t=in:d=0.01,afade=t=out:st={max(0, d - 0.012):.4f}:d=0.012',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', p.replace('.mp4', '.mov')])
        parts.append(p.replace('.mp4', '.mov')); s['n'] = n
    open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', out])
    return out

def gs(a, sigma):
    a = np.asarray(a, float)
    if len(a) < 3 or sigma <= 0: return a
    r = int(3 * sigma); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
    return np.convolve(np.pad(a, r, mode='edge'), k, 'valid')

def speed_limit(x, v):
    y = np.array(x, float)
    for i in range(1, len(y)): y[i] = y[i - 1] + np.clip(y[i] - y[i - 1], -v, v)
    for i in range(len(y) - 2, -1, -1): y[i] = y[i + 1] + np.clip(y[i] - y[i + 1], -v, v)
    return y

def fill(v):
    v = np.array([np.nan if x is None else x for x in v], float); i = np.arange(len(v)); ok = ~np.isnan(v)
    return np.interp(i, i[ok], v[ok]) if ok.any() else None

def faces_per_frame(path):
    det = cv2.FaceDetectorYN.create('models/yunet.onnx', '', (960, 540), 0.6, 0.3, 5000)
    cap = cv2.VideoCapture(path); out = []
    while True:
        ok, f = cap.read()
        if not ok: break
        _, d = det.detect(cv2.resize(f, (960, 540)))
        out.append([] if d is None else [(float(x) * 2 + float(w), float(y) * 2 + float(h), float(w) * 2, float(h) * 2) for x, y, w, h, *_ in d])
    return out

def camera(faces, seg):
    """per-frame (cx, cy) in source px + main face box (cx, cy, w, h) or None"""
    n = len(faces)
    if 'fixed_x' in seg:
        return [seg['fixed_x']] * n, [None] * n
    big = [max(fs, key=lambda f: f[2] * f[3]) if fs else None for fs in faces]
    xs = [b[0] if b else None for b in big]
    have = [x for x in xs if x is not None]
    if len(have) < max(3, 0.3 * n):  # no reliable face: hold the frame centre (or the median of what was seen)
        cx = float(np.median(have)) if have else 960.0
        return [cx] * n, [None] * n
    med = float(np.median(have))
    big = [b if b and abs(b[0] - med) < 260 else None for b in big]  # outlier rejection
    x = fill([b[0] if b else None for b in big]); x = speed_limit(gs(x, 8), 6)
    if np.ptp(x) < 60: x = np.full(n, float(np.median(x)))  # tiny drift -> locked camera
    boxes = [fill([b[j] if b else None for b in big]) for j in range(4)]
    box = [[float(gs(boxes[j], 3)[i]) for j in range(4)] for i in range(n)]
    return [float(v) for v in x], box

def censor(t):
    core = re.sub(r"[^a-z']", '', t.lower())
    return CENSOR.get(core, t.upper())

def captions(words, seg, f0):
    a, b = seg['a'], seg['b']; ws = [w for w in words if a <= w[0] < b - 0.05]
    if seg.get('no_captions') or not ws: return []
    # sentences first, then split long ones into balanced halves (<= 7 words per caption)
    sents, cur = [], []
    for w in ws:
        if cur and (w[0] - cur[-1][1] > 0.6 or re.search(r'[.?!]$', cur[-1][2].strip())): sents.append(cur); cur = []
        cur.append(w)
    if cur: sents.append(cur)
    groups = []
    for st in sents:  # split at commas first, then balance anything still longer than 7 words
        parts, cur = [], []
        for w in st:
            cur.append(w)
            if w[2].strip().endswith(',') and len(cur) >= 2: parts.append(cur); cur = []
        if cur: parts.append(cur)
        merged = []
        for p_ in parts:
            if merged and len(merged[-1]) + len(p_) <= 6: merged[-1] = merged[-1] + p_
            else: merged.append(p_)
        for p_ in merged:
            k = -(-len(p_) // 7); size = -(-len(p_) // k)
            groups += [p_[i:i + size] for i in range(0, len(p_), size)]
    out = []
    for k, g in enumerate(groups):
        s = f0 + round((g[0][0] - a) * FPS)
        e = f0 + seg['n'] if k == len(groups) - 1 else f0 + round((groups[k + 1][0][0] - a) * FPS)
        e = min(e, f0 + round((g[-1][1] - a + 0.8) * FPS), f0 + seg['n'])
        text = [censor(re.sub(r'[,.]+$', '', w[2].strip())) for w in g]
        fixes = seg.get('fix', {}); text = ' '.join(text); [text := text.replace(k, v) for k, v in fixes.items()]; text = text.split()
        cols = seg.get('colors', {})
        out.append(dict(f0=max(f0, s), f1=max(s + 6, e), speaker=seg.get('speaker'), words=[dict(t=t, col=cols.get(re.sub(r"[^A-Z0-9']", '', t))) for t in text]))
    for i in range(len(out) - 1): out[i]['f1'] = min(out[i]['f1'], out[i + 1]['f0'])
    return [c for c in out if c['f1'] > c['f0']]

def main():
    path = cut()
    faces = faces_per_frame(path)
    words = [w for s in json.load(open(P.WORDS)) for w in s['w']]
    segs, caps, f0 = [], [], 0
    cam, face = [], []
    for s in SEGS:
        n = s['n']; F = faces[f0:f0 + n] + [[]] * max(0, f0 + n - len(faces))
        cx, box = camera(F[:n], s); cam += cx; face += box
        segs.append({k: v for k, v in s.items() if k not in ('a', 'b')} | dict(src=[s['a'], s['b']], f0=f0))
        caps += captions(words, s, f0); f0 += n
    data = dict(name=NAME, frames=f0, segments=segs, cam=[round(v, 1) for v in cam],
                face=[None if b is None else [round(v, 1) for v in b] for b in face], captions=caps, music=P.MUSIC)
    json.dump(data, open(f'src/vver1/{NAME}.json', 'w'))
    print(NAME, 'frames', f0, 'segments', len(segs), 'captions', len(caps), 'frames with face', sum(1 for b in face if b))

if __name__ == '__main__':
    os.makedirs('src/vver1', exist_ok=True); main()
