"""Find which library sound effects occur in a video, and where (log-spectrogram cross-correlation).
usage: python3 tools/sfxmatch.py <video> <sfx files...>   -> best matches sorted by score"""
import subprocess, sys, numpy as np
SR, HOP, WIN = 16000, 160, 1024
def load(p, t=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', p] + (['-t', str(t)] if t else []) + ['-ac', '1', '-ar', str(SR), '-f', 's16le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.int16).astype(np.float32) / 32768
def spec(x):
    if len(x) < WIN: x = np.pad(x, (0, WIN - len(x)))
    n = 1 + (len(x) - WIN) // HOP; fr = np.lib.stride_tricks.as_strided(x, (n, WIN), (x.strides[0] * HOP, x.strides[0]))
    S = np.abs(np.fft.rfft(fr * np.hanning(WIN), axis=1))[:, 4:480]
    B = S.reshape(n, 68, 7).sum(2)  # 68 bands
    return np.log1p(B * 30)
ref = spec(load(sys.argv[1]))
out = []
for p in sys.argv[2:]:
    t = spec(load(p, 1.2))
    e = t.sum(1); keep = e > e.max() * 0.05
    if keep.sum() < 5: continue
    i0 = np.argmax(keep); i1 = len(keep) - np.argmax(keep[::-1]); t = t[i0:i1]
    m = len(t)
    if m >= len(ref): continue
    tz = (t - t.mean()) / (t.std() + 1e-9)
    best, bi = -1, 0
    for i in range(0, len(ref) - m):
        w = ref[i:i + m]; wz = (w - w.mean()) / (w.std() + 1e-9)
        c = float((tz * wz).mean())
        if c > best: best, bi = c, i
    # second best (away from first) for context
    out.append((best, bi * HOP / SR, p.split('/')[-1]))
for s, t, n in sorted(out, reverse=True): print(f'{s:.3f}  at {t:6.2f}s  {n}')
