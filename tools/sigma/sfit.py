"""SigmaOhio text fitter: same-words-on-same-frame fit of the deagzzz caption look.
Reuses the r3 fit engine (tools/textstyles/r3/fit.py) with any ref video + 60fps frame index.
usage: SOUT=dir python3 tools/sigma/sfit.py T1 [T2 ...]   (targets in tools/sigma/targets.json)
Writes tools/sigma/styles/<id>.json and $SOUT/<id>_cmp.png (REF / REPLICA / DIFF x4)."""
import os, sys, json, argparse
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'textstyles', 'r3'))
import fit as F
ROOT = F.ROOT
F.CLS['magenta'] = lambda r, g, b: (r > 0.75) & (g < 0.45) & (b > 0.6)
F.CLS['cyan'] = lambda r, g, b: (r < 0.55) & (g > 0.7) & (b > 0.72)
F.CLS['green'] = lambda r, g, b: (g > 0.7) & (r < 0.6) & (b < 0.5)
F.CLS['white'] = lambda r, g, b: (r > 0.84) & (g > 0.84) & (b > 0.84)
F.HERE = HERE
F.OUT = os.environ.get('SOUT', '/tmp/claude-0/sig/fit'); os.makedirs(F.OUT, exist_ok=True)
_cur = {}
def load_frame(_k):
    cap = cv2.VideoCapture(os.path.join(ROOT, _cur['src'])); cap.set(1, _cur['frame']); ok, im = cap.read()
    return im[:, :, ::-1].astype(np.float32) / 255.0
F.load_frame = load_frame

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('ids', nargs='+'); a = ap.parse_args()
    T = {t['id']: t for t in json.load(open(os.path.join(HERE, 'targets.json')))}
    for i in a.ids:
        t = dict(T[i]); t.setdefault('n', 1); _cur.update(src=t['src'], frame=t['frame'])
        f = F.run(t)
