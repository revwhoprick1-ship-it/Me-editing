"""Prototype: caption glyph detector on single frames -> debug overlay."""
import sys, cv2, numpy as np

def detect(f1):
    hsv = cv2.cvtColor(f1, cv2.COLOR_BGR2HSV)
    V = hsv[..., 2].astype(np.float32); S = hsv[..., 1].astype(np.float32)
    loc = cv2.blur(V, (75, 75))
    mask = ((V > loc + 28) & (V > 140) & ((S < 70) | (S > 120))).astype(np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask, 8)
    comps = []
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if h < 18 or h > 200 or w > 2.2 * h or w < 3: continue
        sol = a / (w * h)
        if sol < 0.18 or sol > 0.95: continue
        comps.append((x, y, w, h, a, k))
    return comps, mask

def group(comps):
    comps = sorted(comps, key=lambda c: c[0]); used = set(); lines = []
    for i, c in enumerate(comps):
        if i in used: continue
        line = [c]; used.add(i)
        for j in range(i + 1, len(comps)):
            if j in used: continue
            d = comps[j]; last = line[-1]
            hm = np.median([q[3] for q in line])
            if abs(d[3] - hm) > 0.22 * hm: continue
            if abs((d[1] + d[3]) - (last[1] + last[3])) > 0.18 * hm: continue
            if abs(d[1] - last[1]) > 0.18 * hm: continue
            if d[0] - (last[0] + last[2]) > 1.2 * hm: continue
            line.append(d); used.add(j)
        if len(line) >= 2: lines.append(line)
    return lines

if __name__ == '__main__':
    src = sys.argv[1]; out = sys.argv[2]; ts = [float(x) for x in sys.argv[3:]]
    cap = cv2.VideoCapture(src); W = cap.get(3); H = cap.get(4); H1 = int(round(H * 1080 / W))
    tiles = []
    for t in ts:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
        f1 = cv2.resize(f, (1080, H1), interpolation=cv2.INTER_AREA)
        comps, mask = detect(f1); lines = group(comps)
        vis = f1.copy()
        for c in comps: cv2.rectangle(vis, (c[0], c[1]), (c[0] + c[2], c[1] + c[3]), (0, 255, 255), 1)
        for L in lines:
            x0 = min(c[0] for c in L); y0 = min(c[1] for c in L); x1 = max(c[0] + c[2] for c in L); y1 = max(c[1] + c[3] for c in L)
            cv2.rectangle(vis, (x0, y0), (x1, y1), (0, 0, 255), 4)
        cv2.putText(vis, f'{t:.2f}', (20, 60), 0, 2, (0, 255, 0), 4)
        tiles.append(cv2.resize(vis, (360, int(H1 / 3))))
    cv2.imwrite(out, np.hstack(tiles))
