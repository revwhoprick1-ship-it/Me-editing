"""Flag 1-2 frame stray shots in a render (big change in, big change out within 2 frames).
usage: python3 tools/xs/strayframes.py video.mp4 [threshold]"""
import cv2, sys, numpy as np
cap = cv2.VideoCapture(sys.argv[1]); fps = cap.get(5); thr = float(sys.argv[2]) if len(sys.argv) > 2 else 35
G = []
while True:
    ok, f = cap.read()
    if not ok: break
    G.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (90, 160)).astype(float))
d = [np.abs(G[i] - G[i - 1]).mean() for i in range(1, len(G))]
for i in range(len(d) - 2):
    if d[i] > thr and (d[i + 1] > thr or d[i + 2] > thr):
        print(f'frame {i + 1} ({(i + 1) / fps:.2f}s): diffs {d[i]:.0f} {d[i + 1]:.0f} {d[i + 2]:.0f}')
