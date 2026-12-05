#!/usr/bin/env python3
"""Per-frame visual measurement pass (Worker A, team task 8).

usage: python3 vis_pass.py <video> <out.npz>

Every frame is decoded. All pixel measurements are normalised to a 1080 px wide frame
(the frame is resized to width 1080 before measuring), so a 1440x1920 reference and a
1080x1920 render are measured on the same scale.

Per-frame arrays written to the npz:
  t                  timestamp (s)
  Y_mean, Y_std      BT.601 luma (cv2 gray, 0..255)
  Y_p01..Y_p99       luma percentiles (p01,p05,p50,p95,p99)
  S_p50, S_p90, S_mean  HSV saturation (0..1)
  R,G,B              channel means
  lap                Laplacian variance of the 1080w gray frame (sharpness)
  lap_c, lap_e       Laplacian variance of the centre 40% box / of the outer border
  rad                10-bin radial luma profile (r normalised by half-diagonal)
  diff               mean |gray(t)-gray(t-1)| on a 270w thumbnail
  hdiff              Bhattacharyya distance between HSV histograms of t and t-1
  scale,dx,dy,rot    frame-to-frame similarity transform (LK flow, RANSAC), dx/dy in 1080w px
  inl                inlier ratio of that fit
  chroma             R-vs-B channel misregistration (px @1080w, phase correlation)
  rowglitch          max/median of full-width row-to-row step energy (slice-glitch detector)
  thumb              64x(64*h/w) gray thumbnails (uint8) for cut verification
"""
import sys, cv2, numpy as np

src, out = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
H1 = int(round(H * 1080 / W)); H1 -= H1 % 2
TW = 270; TH = int(round(H * TW / W))
MW = 64; MH = int(round(H * MW / W))

yy, xx = np.mgrid[0:H1, 0:1080].astype(np.float32)
r = np.hypot((xx - 540) / 540, (yy - H1 / 2) / (H1 / 2)) / np.sqrt(2)
rbin = np.minimum((r * 10).astype(np.int32), 9).ravel()
rcount = np.bincount(rbin, minlength=10).astype(np.float64)
cy0, cy1 = int(H1 * 0.3), int(H1 * 0.7); cx0, cx1 = int(1080 * 0.3), int(1080 * 0.7)
bw = int(1080 * 0.12)
hann = cv2.createHanningWindow((TW, TH), cv2.CV_64F)

keys = ['t', 'Y_mean', 'Y_std', 'Y_p01', 'Y_p05', 'Y_p50', 'Y_p95', 'Y_p99', 'S_p50', 'S_p90', 'S_mean',
        'R', 'G', 'B', 'lap', 'lap_c', 'lap_e', 'diff', 'hdiff', 'scale', 'dx', 'dy', 'rot', 'inl', 'chroma', 'rowglitch']
D = {k: [] for k in keys}; RAD = []; THUMB = []
prev = None; prevh = None; i = 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    f1 = cv2.resize(f, (1080, H1), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(f1, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(f1, cv2.COLOR_BGR2HSV)
    S = hsv[..., 1]
    hist = np.bincount(g.ravel(), minlength=256).cumsum() / g.size
    pct = lambda q: float(np.searchsorted(hist, q))
    sh = np.bincount(S.ravel(), minlength=256).cumsum() / S.size
    spct = lambda q: float(np.searchsorted(sh, q)) / 255
    lapimg = cv2.Laplacian(g, cv2.CV_32F)
    border = np.ones_like(g, bool); border[bw:-bw, bw:-bw] = False
    D['t'].append(i / fps); D['Y_mean'].append(float(g.mean())); D['Y_std'].append(float(g.std()))
    for q, k in [(0.01, 'Y_p01'), (0.05, 'Y_p05'), (0.5, 'Y_p50'), (0.95, 'Y_p95'), (0.99, 'Y_p99')]:
        D[k].append(pct(q))
    D['S_p50'].append(spct(0.5)); D['S_p90'].append(spct(0.9)); D['S_mean'].append(float(S.mean()) / 255)
    b_, g_, r_ = cv2.mean(f1)[:3]
    D['R'].append(r_); D['G'].append(g_); D['B'].append(b_)
    D['lap'].append(float(lapimg.var())); D['lap_c'].append(float(lapimg[cy0:cy1, cx0:cx1].var()))
    D['lap_e'].append(float(lapimg[border].var()))
    RAD.append(np.bincount(rbin, weights=g.ravel().astype(np.float64), minlength=10) / rcount)
    t = cv2.resize(g, (TW, TH), interpolation=cv2.INTER_AREA)
    th = cv2.calcHist([cv2.resize(hsv, (TW, TH), interpolation=cv2.INTER_NEAREST)], [0, 1], None, [30, 16], [0, 180, 0, 256])
    cv2.normalize(th, th, 1, 0, cv2.NORM_L1)
    THUMB.append(cv2.resize(g, (MW, MH), interpolation=cv2.INTER_AREA))
    # chroma misregistration R vs B on thumbnail
    small = cv2.resize(f1, (TW, TH), interpolation=cv2.INTER_AREA).astype(np.float64)
    (sx, sy), resp = cv2.phaseCorrelate(small[..., 2], small[..., 0], hann)
    D['chroma'].append(float(np.hypot(sx, sy)) * 1080 / TW)
    # slice glitch: full-width rows with abnormal row-to-row step
    rs = np.abs(np.diff(t.astype(np.float32), axis=0))
    rowmed = np.median(rs, axis=1)  # median over width -> only full-width discontinuities survive
    D['rowglitch'].append(float(rowmed.max() / (np.median(rowmed) + 1.0)))
    sc, dx, dy, rot, inl = 1.0, 0.0, 0.0, 0.0, 0.0
    if prev is not None:
        D['diff'].append(float(np.abs(t.astype(np.int16) - prev.astype(np.int16)).mean()))
        D['hdiff'].append(float(cv2.compareHist(prevh, th, cv2.HISTCMP_BHATTACHARYYA)))
        p0 = cv2.goodFeaturesToTrack(prev, 300, 0.01, 5)
        if p0 is not None and len(p0) > 12:
            p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, t, p0, None, winSize=(21, 21), maxLevel=3)
            okm = st.ravel() == 1
            if okm.sum() >= 10:
                m, inliers = cv2.estimateAffinePartial2D(p0[okm], p1[okm], method=cv2.RANSAC, ransacReprojThreshold=1.5)
                if m is not None:
                    sc = float(np.hypot(m[0, 0], m[1, 0])); rot = float(np.degrees(np.arctan2(m[1, 0], m[0, 0])))
                    # translation of the frame centre, in 1080w px
                    c = np.array([TW / 2, TH / 2]); cc = m[:, :2] @ c + m[:, 2]
                    dx, dy = [(cc[k] - c[k]) * 1080 / TW for k in (0, 1)]
                    inl = float(inliers.mean())
    else:
        D['diff'].append(0.0); D['hdiff'].append(0.0)
    D['scale'].append(sc); D['dx'].append(dx); D['dy'].append(dy); D['rot'].append(rot); D['inl'].append(inl)
    prev, prevh = t, th; i += 1
cap.release()
arr = {k: np.array(v, np.float32) for k, v in D.items()}
arr['rad'] = np.array(RAD, np.float32); arr['thumb'] = np.array(THUMB, np.uint8)
arr['fps'] = np.float32(fps); arr['W'] = np.int32(W); arr['H'] = np.int32(H)
np.savez_compressed(out, **arr)
print(out, i, 'frames', fps, 'fps')
