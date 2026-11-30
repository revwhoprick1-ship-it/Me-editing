"""VVER1 builder (exact replica of the "his students had other plans" edit).
usage: python3 tools/vver1/build.py tools/vver1/projects/<project>.py

The project file lists SHOTS (source in/out + per-shot look) and EVENTS (text, arrow, flash, sfx) timed
relative to a shot. This script:
  1. cuts the shots from the source into public/vver1/<name>.mp4 at the source frame rate (no duplicated
     frames), with 10 ms audio fades at every join,
  2. tracks the main face on every frame (YuNet) -> smooth crop centre for the 3:4 frame + face boxes for
     the arrow / '?!' / label placement,
  3. writes src/vver1/<name>.json with every shot/event in output frames."""
import importlib.util, json, os, re, subprocess, sys
import cv2, numpy as np

FPS = 24
spec = importlib.util.spec_from_file_location('proj', sys.argv[1]); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)

def run(cmd): subprocess.run(cmd, check=True)

def cut():
    os.makedirs('public/vver1', exist_ok=True); out = f'public/vver1/{P.NAME}.mp4'
    tmp = f'footage/vver1/{P.NAME}_parts'; os.makedirs(tmp, exist_ok=True); parts = []
    for i, s in enumerate(P.SHOTS):
        n = round((s['b'] - s['a']) * FPS); d = n / FPS; p = f'{tmp}/{i:02d}.mov'
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{s['a']:.3f}", '-i', P.SRC, '-t', f'{d:.4f}',
             '-vf', f'setpts=N/({FPS}*TB),scale=1920:1080,setsar=1,' + getattr(P, 'GRADE', 'eq=saturation=1.32:contrast=1.07,unsharp=5:5:1.2:5:5:0.0,unsharp=3:3:0.5:3:3:0.0'), '-r', str(FPS), '-frames:v', str(n),
             '-af', f'aresample=48000,apad,atrim=0:{d:.4f},afade=t=in:d=0.01,afade=t=out:st={max(0, d - 0.012):.4f}:d=0.012',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', p])
        parts.append(p); s['n'] = n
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

def faces(path):
    det = cv2.FaceDetectorYN.create('models/yunet.onnx', '', (960, 540), 0.5, 0.3, 5000)
    cap = cv2.VideoCapture(path); out = []
    while True:
        ok, f = cap.read()
        if not ok: break
        _, d = det.detect(cv2.resize(f, (960, 540)))
        out.append([] if d is None else [(float(x) * 2 + float(w), float(y) * 2 + float(h), float(w) * 2, float(h) * 2) for x, y, w, h, *_ in d])
    return out

def camera(F, s):
    n = len(F)
    if 'x' in s: return [float(s['x'])] * n, [None] * n
    big = [max(fs, key=lambda f: f[2] * f[3]) if fs else None for fs in F]
    have = [b[0] for b in big if b]
    if len(have) < max(3, 0.3 * n):
        return [float(np.median(have)) if have else 960.0] * n, [None] * n
    med = float(np.median(have)); big = [b if b and abs(b[0] - med) < 260 else None for b in big]
    x = speed_limit(gs(fill([b[0] if b else None for b in big]), 8), 5)
    if np.ptp(x) < 70: x = np.full(n, float(np.median(x)))
    cols = [gs(fill([b[j] if b else None for b in big]), 3) for j in range(4)]
    # keep the whole face inside the full-screen vertical view (1080 / 1.778 = 607 source px visible, 25 px margin);
    # faces wider than the view stay centred
    half = 1080 / (1920 / 1080) / 2 - 25
    lo = cols[0] + cols[2] / 2 - half; hi = cols[0] - cols[2] / 2 + half
    x = np.where(lo <= hi, np.clip(x, lo, hi), cols[0])
    x = speed_limit(gs(x, 3), 9)
    return [float(v) for v in x], [[float(cols[j][i]) for j in range(4)] for i in range(n)]

def main():
    path = cut(); F = faces(path)
    shots, cam, face, f0 = [], [], [], 0
    for s in P.SHOTS:
        n = s['n']; part = (F[f0:f0 + n] + [[]] * n)[:n]
        cx, fb = camera(part, s); cam += cx; face += fb
        shots.append({k: v for k, v in s.items() if k not in ('a', 'b')} | dict(src=[s['a'], s['b']], f0=f0, i=len(shots))); f0 += n
    ev = []
    for e in P.EVENTS:
        s = shots[e['shot']]; st = s['f0'] + round(e.get('at', 0) * FPS)
        end = s['f0'] + s['n'] if e.get('to') is None else shots[e['to'][0]]['f0'] + (round(e['to'][1] * FPS) if e['to'][1] is not None else shots[e['to'][0]]['n'])
        if 'dur' in e: end = st + round(e['dur'] * FPS)
        ev.append({k: v for k, v in e.items() if k not in ('shot', 'at', 'to', 'dur')} | dict(f0=st, f1=max(st + 1, end)))
    # auto subtitles: word-level transcript mapped onto the timeline, 1-3 word chunks, gone as soon as speech stops
    subs = []
    words = [w for seg in json.load(open(P.WORDS)) for w in seg['w']] if hasattr(P, 'WORDS') else []
    for s in shots:
        if s.get('duck') or s.get('look') == 'butthen' or s.get('nosubs'): continue
        a, b = s['src']; ws = [w for w in words if a - 0.15 <= w[0] < b - 0.04 and w[1] - w[0] > 0.02 and w[2].strip().lower().strip(',.') not in getattr(P, 'DROP', {}).get(s['i'], [])]; cur = []
        def flush():
            if not cur: return
            st = s['f0'] + max(0, round((cur[0][0] - a) * FPS)); en = s['f0'] + min(s['n'], round((min(cur[-1][1], b) - a + 0.12) * FPS))
            subs.append(dict(f0=st, f1=max(st + 5, en), words=[dict(t=re.sub(r'[^A-Za-z0-9\'?!-]', '', w[2]).upper(), f=s['f0'] + max(0, round((w[0] - a) * FPS))) for w in cur]))
        for w in ws:
            if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.3 or re.search(r'[.?!,]$', cur[-1][2].strip())): flush(); cur = []
            cur.append(w)
        flush()
    # narration subtitles (VO = dict(words=<json>, shot=<index>, at=<s>)): same chunking, timed on the voice-over
    for VOx in ([P.VO] if isinstance(getattr(P, 'VO', None), dict) else getattr(P, 'VO', [])):  # one or several narration chunks
        if VOx.get('nosubs'): continue
        vw = [w for seg in json.load(open(VOx['words'])) for w in seg['w']]; base = shots[VOx['shot']]['f0'] + round(VOx.get('at', 0) * FPS); cur = []
        def vflush():
            if cur: subs.append(dict(f0=base + round(cur[0][0] * FPS), f1=base + round((cur[-1][1] + 0.15) * FPS),
                                     words=[dict(t=re.sub(r"[^A-Za-z0-9'?!-]", '', w[2]).upper(), f=base + round(w[0] * FPS)) for w in cur]))
        for w in vw:
            if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.3 or re.search(r'[.?!,]$', cur[-1][2].strip())): vflush(); cur = []
            cur.append(w)
        vflush(); subs.sort(key=lambda x: x['f0'])
    for i in range(len(subs) - 1): subs[i]['f1'] = min(subs[i]['f1'], subs[i + 1]['f0'])
    for x in subs:  # word fixes for transcription slips, e.g. {'HELLO': 'BELLA', 'ON A ROOM': 'OWN ROOM'}
        for k, v in getattr(P, 'FIXES', {}).items():
            ks, vs = k.split(), v.split(); ts = [w['t'] for w in x['words']]
            for i in range(len(ts) - len(ks) + 1):
                if ts[i:i + len(ks)] == ks:
                    new = x['words'][:i] + [dict(t=t, f=x['words'][i + min(j, len(ks) - 1)]['f']) for j, t in enumerate(vs)] + x['words'][i + len(ks):]
                    x['words'] = new; break
    subs = [x for x in subs if x['f1'] > x['f0'] and any(w['t'] for w in x['words'])]
    subs = [x for i, x in enumerate(subs) if not (i and [w['t'] for w in x['words']] == [w['t'] for w in subs[i - 1]['words']])]
    data = dict(name=P.NAME, fps=FPS, subs=subs, frames=f0, shots=shots, cam=[round(v, 1) for v in cam],
                face=[None if b is None else [round(v, 1) for v in b] for b in face], events=ev, music=P.MUSIC)
    os.makedirs('src/vver1', exist_ok=True); json.dump(data, open(f'src/vver1/{P.NAME}.json', 'w'))
    print(P.NAME, 'frames', f0, f'({f0 / FPS:.2f}s)', 'shots', len(shots), 'events', len(ev), 'face frames', sum(1 for b in face if b))

if __name__ == '__main__': main()
