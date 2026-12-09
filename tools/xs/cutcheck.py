"""Check every audio piece boundary of a build_xsf project: is it inside a word, and how loud is the voice there?
usage: python3 tools/xs/cutcheck.py tools/xs/projects/<name>.py"""
import importlib.util, json, subprocess, sys, numpy as np
spec = importlib.util.spec_from_file_location('p', sys.argv[1]); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
W = []
for path, off in P.WORDS:
    for s in json.load(open(path)):
        for w in s['w']: W.append((w[0] + off, w[1] + off, w[2].strip()))
W.sort()
def rms(t):
    for path, off, dur in P.STEMS:
        if off <= t < off + dur:
            x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, t - off - 0.04):.3f}', '-t', '0.08', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                                             capture_output=True).stdout, np.int16).astype(float) / 32768
            return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6)
    return None
for i, S in enumerate(P.SEGS):
    for a, b in S.get('aud', []):
        for name, t in (('in ', a), ('out', b)):
            inside = [w for w in W if w[0] + 0.02 < t < w[1] - 0.02]
            near = [w for w in W if abs(w[0] - t) < 0.25 or abs(w[1] - t) < 0.25]
            r = rms(t); flag = ('INSIDE ' + inside[0][2]) if inside else ('LOUD' if r is not None and r > -32 else '')
            print(f'seg {i:2d} {name} {t:8.2f}  voice {r:6.1f} dB  {flag:18s} near: ' + ' '.join(f'{w[2]}[{w[0]:.2f}-{w[1]:.2f}]' for w in near))
