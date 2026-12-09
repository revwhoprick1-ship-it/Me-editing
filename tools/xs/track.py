"""Track an object in the source with the ViT tracker. usage: track.py src start dur x y w h [step]  -> keyframes [t, cx, cy] (source px)"""
import cv2, sys, json
src, t0, dur, x, y, w, h = sys.argv[1], *map(float, sys.argv[2:8]); step = float(sys.argv[8]) if len(sys.argv) > 8 else 0.25
cap = cv2.VideoCapture(src); cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000); fps = cap.get(5)
p = cv2.TrackerVit_Params(); p.net = 'models/vittrack.onnx'; tr = cv2.TrackerVit_create(p)
ok, f = cap.read(); tr.init(f, (int(x), int(y), int(w), int(h))); out = [[0.0, x + w / 2, y + h / 2]]; i = 0; nxt = step
while True:
    ok, f = cap.read(); i += 1
    if not ok or i / fps > dur: break
    ok2, b = tr.update(f)
    if i / fps >= nxt - 1e-6:
        out.append([round(i / fps, 3), round(b[0] + b[2] / 2, 1), round(b[1] + b[3] / 2, 1)]); nxt += step
print(json.dumps(out))
