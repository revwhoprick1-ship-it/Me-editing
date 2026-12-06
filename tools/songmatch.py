"""Identify which song (and where in it) is playing in a clip: chroma cross-correlation.
usage: python3 tools/songmatch.py <clip_audio> <songs...>"""
import subprocess, sys, numpy as np
SR, HOP, WIN = 11025, 512, 4096
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
def chroma(x):
    n = 1 + (len(x) - WIN) // HOP; fr = np.lib.stride_tricks.as_strided(x, (n, WIN), (x.strides[0] * HOP, x.strides[0]))
    S = np.abs(np.fft.rfft(fr * np.hanning(WIN), axis=1)); f = np.fft.rfftfreq(WIN, 1 / SR)
    ok = (f > 60) & (f < 4000); pc = np.round(12 * np.log2(f[ok] / 440)) % 12
    C = np.stack([S[:, ok][:, pc == k].sum(1) for k in range(12)], 1)
    C = np.log1p(C); C -= C.mean(1, keepdims=True); return C / (np.linalg.norm(C, axis=1, keepdims=True) + 1e-9)
q = chroma(load(sys.argv[1])); res = []
for p in sys.argv[2:]:
    s = chroma(load(p)); m = len(q)
    if len(s) <= m: continue
    best, bi = -1, 0
    for i in range(0, len(s) - m, 2):
        c = float((s[i:i + m] * q).sum(1).mean())
        if c > best: best, bi = c, i
    for i in range(max(0, bi - 2), min(len(s) - m, bi + 3)):
        c = float((s[i:i + m] * q).sum(1).mean())
        if c > best: best, bi = c, i
    res.append((best, bi * HOP / SR, p.split('/')[-1]))
for b, t, n in sorted(res, reverse=True)[:8]: print(f'{b:.3f} at {t:7.2f}s  {n}')
