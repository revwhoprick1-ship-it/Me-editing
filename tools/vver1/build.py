"""VVER1 builder (exact replica of the "his students had other plans" edit).
usage: python3 tools/vver1/build.py tools/vver1/projects/<project>.py

The project file lists SHOTS (source in/out + per-shot look) and EVENTS (text, arrow, flash, sfx) timed
relative to a shot. This script:
  1. cuts the shots from the source into public/vver1/<name>.mp4 at the source frame rate (no duplicated
     frames), with 10 ms audio fades at every join,
  2. tracks the main face on every frame (YuNet) -> smooth crop centre for the 3:4 frame + face boxes for
     the arrow / '?!' / label placement,
  3. writes src/vver1/<name>.json with every shot/event in output frames."""
import importlib.util, json, os, subprocess, sys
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
             '-vf', f'setpts=N/({FPS}*TB),scale=1920:1080,setsar=1', '-r', str(FPS), '-frames:v', str(n),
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
    det = cv2.FaceDetectorYN.create('models/yunet.onnx', '', (960, 540), 0.6, 0.3, 5000)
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
    return [float(v) for v in x], [[float(cols[j][i]) for j in range(4)] for i in range(n)]

def main():
    path = cut(); F = faces(path)
    shots, cam, face, f0 = [], [], [], 0
    for s in P.SHOTS:
        n = s['n']; part = (F[f0:f0 + n] + [[]] * n)[:n]
        cx, fb = camera(part, s); cam += cx; face += fb
        shots.append({k: v for k, v in s.items() if k not in ('a', 'b')} | dict(src=[s['a'], s['b']], f0=f0)); f0 += n
    ev = []
    for e in P.EVENTS:
        s = shots[e['shot']]; st = s['f0'] + round(e.get('at', 0) * FPS)
        end = s['f0'] + s['n'] if e.get('to') is None else shots[e['to'][0]]['f0'] + (round(e['to'][1] * FPS) if e['to'][1] is not None else shots[e['to'][0]]['n'])
        if 'dur' in e: end = st + round(e['dur'] * FPS)
        ev.append({k: v for k, v in e.items() if k not in ('shot', 'at', 'to', 'dur')} | dict(f0=st, f1=max(st + 1, end)))
    data = dict(name=P.NAME, fps=FPS, frames=f0, shots=shots, cam=[round(v, 1) for v in cam],
                face=[None if b is None else [round(v, 1) for v in b] for b in face], events=ev, music=P.MUSIC)
    os.makedirs('src/vver1', exist_ok=True); json.dump(data, open(f'src/vver1/{P.NAME}.json', 'w'))
    print(P.NAME, 'frames', f0, f'({f0 / FPS:.2f}s)', 'shots', len(shots), 'events', len(ev), 'face frames', sum(1 for b in face if b))

if __name__ == '__main__': main()
