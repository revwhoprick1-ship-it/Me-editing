"""Find the basketball (orange/red blob) per frame. usage: balltrack.py src t0 dur  -> t, x, y, area"""
import cv2, sys, numpy as np
src, t0, dur = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
cap = cv2.VideoCapture(src); cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000); fps = cap.get(5)
for i in range(int(dur * fps)):
    ok, f = cap.read()
    if not ok: break
    hsv = cv2.cvtColor(f[:975], cv2.COLOR_BGR2HSV)
    m = (((hsv[..., 0] < 14) | (hsv[..., 0] > 170)) & (hsv[..., 1] > 90) & (hsv[..., 2] > 110)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    best = None
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if 40 < a < 9000 and 0.6 < w / max(h, 1) < 1.6 and a > 0.5 * w * h:
            if best is None or a > best[3]: best = (cen[k][0], cen[k][1], k, a)
    if i % 3 == 0: print(f'{t0 + i / fps:.2f}', '-' if best is None else f'{best[0]:.0f} {best[1]:.0f} {best[3]}')
