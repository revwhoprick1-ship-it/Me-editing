"""Render a looks.json style on a target frame with a given geometry: REF | REPLICA | DIFF (for hand-set looks).
usage: python3 tools/sigma/check_look.py T09 '<geo json>' '<slot per word json>'"""
import sys, os, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfit2 as F2, stext as S
T = {t['id']: t for t in json.load(open(os.path.join(F2.HERE, 'targets.json')))}
t = T[sys.argv[1]]; p = json.loads(sys.argv[2]); slots = json.loads(sys.argv[3])
L = json.load(open(os.path.join(F2.HERE, 'looks.json')))
F = F2.Fit(t); F.p = p; F.xr = (0, F.W); F.make_bg()
geo = F.geo(p)
out = S.render_on(F.bg, F.lines, F.fonts, geo, [L[s] for s in slots], ss=3)
diff = np.clip(np.abs(out - F.roi) * 4, 0, 1)
def lab(im, s):
    im = (im[:, :, ::-1] * 255).astype(np.uint8).copy(); cv2.putText(im, s, (8, 26), 0, 0.8, (0, 255, 255), 2); return im
cv2.imwrite(os.path.join(F2.OUT, t['id'] + '_look.png'), np.vstack([lab(F.roi, t['id'] + ' REF'), lab(out, 'REPLICA (looks.json)'), lab(diff, 'DIFF x4')]))
print('text err', round(float(np.abs(out - F.roi)[F.pad].mean() * 255), 2))
