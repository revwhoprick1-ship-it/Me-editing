#!/usr/bin/env python3
"""Frame-accurate text style, geometry, color/gradient, shine, position, and timing analyzer (Worker A, Task 8).

Modes:
  1) Full reference pass (default):
       python3 analysis/team/A/tools/measure_text.py
     Measures all 8 reference videos (short1..short7 + ref_fx), saves 4x zoom crops into out/team/A/text/,
     and writes out/team/A/text_metrics.json.

  2) QA mode (for Lead to measure rendered a6 stills or video sections on the exact same 1080w scale):
       python3 analysis/team/A/tools/measure_text.py --qa <image_or_video> [--t <sec>] [--y <y0,y1>] [--mode <auto|white|red|yellow|green|cyan|pink|red_outline|hollow>]
"""
import os, sys, json, argparse, glob
import cv2, numpy as np

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)
from glyphgeom import ridge_stem, slant_deg


def resize_1080w(frame):
    H, W = frame.shape[:2]
    H1 = int(round(H * 1080 / W))
    H1 -= H1 % 2
    if W == 1080 and H == H1:
        return frame.copy(), H1
    return cv2.resize(frame, (1080, H1), interpolation=cv2.INTER_AREA), H1


def grab_frame_1080w(vid_path, t_sec=None, frame_idx=None):
    cap = cv2.VideoCapture(vid_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 60.0
    if frame_idx is None:
        frame_idx = int(round((t_sec or 0.0) * fps))
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
    ok, f = cap.read()
    cap.release()
    if not ok or f is None:
        raise RuntimeError(f"Could not read frame {frame_idx} from {vid_path}")
    f1, H1 = resize_1080w(f)
    return f1, H1, fps, frame_idx


def fit_poly2_bg(img_bgr, exclude_mask):
    """Fit smooth 2D quadratic background surface outside exclude_mask (fast, zero slope bias)."""
    H, W = img_bgr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    yn = (yy - H / 2) / max(1.0, H / 2)
    xn = (xx - W / 2) / max(1.0, W / 2)
    valid = exclude_mask == 0
    if valid.sum() < 40:
        valid = np.ones((H, W), bool)
    A = np.stack([
        np.ones_like(xn[valid]),
        xn[valid], yn[valid],
        xn[valid] * yn[valid],
        xn[valid] ** 2, yn[valid] ** 2
    ], axis=-1)
    A_full = np.stack([np.ones_like(xn), xn, yn, xn * yn, xn ** 2, yn ** 2], axis=-1)
    bg = np.zeros_like(img_bgr, dtype=np.float32)
    for c in range(3):
        yv = img_bgr[..., c].astype(np.float32)[valid]
        coef, _, _, _ = np.linalg.lstsq(A, yv, rcond=None)
        bg[..., c] = (A_full @ coef).clip(0, 255)
    return bg


def color_signal(roi_bgr, mode):
    f = roi_bgr.astype(np.float32)
    B, G, R = f[..., 0], f[..., 1], f[..., 2]
    if mode in ("white", "hollow", "watermark"):
        return np.minimum(np.minimum(R, G), B)
    if mode in ("red", "red_outline", "wasted"):
        return R - 0.50 * (G + B)
    if mode == "green":
        return G - 0.50 * (R + B)
    if mode == "yellow":
        return 0.52 * (R + G) - 0.85 * B
    if mode == "orange":
        return 0.65 * R + 0.35 * G - 0.85 * B
    if mode == "cyan":
        return 0.52 * (G + B) - 0.85 * R
    if mode == "pink":
        return 0.52 * (R + B) - 0.75 * G
    # auto: combine high brightness white OR strong chroma saturation
    V = np.maximum(np.maximum(R, G), B)
    C = V - np.minimum(np.minimum(R, G), B)
    return np.maximum(np.minimum(np.minimum(R, G), B), 0.65 * C + 0.35 * V)


def rgb_to_hex(rgb_arr):
    r, g, b = [int(round(np.clip(v, 0, 255))) for v in rgb_arr]
    return f"#{r:02x}{g:02x}{b:02x}"


def measure_roi_text(roi_bgr, mode="auto", expected_cap_range=(16, 125)):
    """Measure cap height, glyph stem width, slant, white outline stroke width, glow radius, shadow offset, and fill/gradient colors on a 1080w ROI."""
    H, W = roi_bgr.shape[:2]
    sig = color_signal(roi_bgr, mode)
    p15 = float(np.percentile(sig, 15))
    p99 = float(np.percentile(sig, 99.2))
    thr = p15 + 0.50 * (p99 - p15)
    raw_m = (sig >= thr).astype(np.uint8)

    # Filter connected components to real letter glyphs
    n, lab, st, cen = cv2.connectedComponentsWithStats(raw_m, 8)
    min_h, max_h = expected_cap_range
    keep = np.zeros_like(raw_m)
    glyph_hs, glyph_stems, glyph_slants, glyph_boxes = [], [], [], []
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if h < min_h or h > max_h or w < 3 or w > 2.8 * h or a < 24:
            continue
        # Reject border-touching background blobs
        if (y == 0 or y + h >= H) and h > 0.75 * H:
            continue
        gm = (lab[y:y+h, x:x+w] == k).astype(np.uint8)
        sol = a / float(w * h)
        if sol < 0.14 or sol > 0.96:
            continue
        keep[y:y+h, x:x+w] |= gm
        glyph_hs.append(h)
        glyph_boxes.append((x, y, w, h))
        stm = ridge_stem(gm)
        if not np.isnan(stm):
            glyph_stems.append(stm)
        if w >= 0.35 * h and h >= 22:
            glyph_slants.append(slant_deg(np.pad(gm, ((0, 0), (14, 14)))))

    # Group kept glyphs on the dominant text line(s) by height consistency
    if glyph_hs:
        h_med0 = float(np.median(glyph_hs))
        filt = [(b, h) for b, h in zip(glyph_boxes, glyph_hs) if abs(h - h_med0) <= 0.28 * h_med0]
        if filt:
            glyph_boxes = [b for b, _ in filt]
            glyph_hs = [h for _, h in filt]
            keep = np.zeros_like(raw_m)
            glyph_stems, glyph_slants = [], []
            for (x, y, w, h) in glyph_boxes:
                gm = raw_m[y:y+h, x:x+w]
                keep[y:y+h, x:x+w] |= gm
                stm = ridge_stem(gm)
                if not np.isnan(stm):
                    glyph_stems.append(stm)
                if w >= 0.35 * h and h >= 22:
                    glyph_slants.append(slant_deg(np.pad(gm, ((0, 0), (14, 14)))))

    if keep.sum() < 30 or not glyph_hs:
        return None

    cap_px = float(np.median(glyph_hs))
    stem_px = float(np.median(glyph_stems)) if glyph_stems else float("nan")

    # Subpixel 4x refinement for stem_px and outline_stroke_px!
    up = cv2.resize(roi_bgr, (W * 4, H * 4), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    Bu, Gu, Ru = up[..., 0], up[..., 1], up[..., 2]
    Wu = np.minimum(np.minimum(Ru, Gu), Bu)
    sig_u = color_signal(up, mode)
    thr_u = float(np.percentile(sig_u, 15) + 0.50 * (np.percentile(sig_u, 99.2) - np.percentile(sig_u, 15)))
    keep_u = cv2.resize(keep, (W * 4, H * 4), interpolation=cv2.INTER_NEAREST)
    keep_u_dil = cv2.dilate(keep_u, np.ones((9, 9), np.uint8))
    m_u = ((sig_u >= thr_u) & (keep_u_dil > 0)).astype(np.uint8)

    outline_stroke_px = 0.0
    if mode == "hollow":
        # White ring IS m_u; hollow stroke thickness is ridge_stem(m_u)/4
        dt_r = cv2.distanceTransform(np.pad(m_u, 2), cv2.DIST_L2, 5)[2:-2, 2:-2]
        rd = (dt_r >= cv2.dilate(dt_r, np.ones((3, 3), np.uint8))) & (dt_r > 1.5)
        if rd.sum() > 10:
            outline_stroke_px = float(2.0 * np.median(dt_r[rd]) * 0.25)
        stem_sub_px = outline_stroke_px
    else:
        # Subpixel stem thickness from 4x upsampled mask
        sub_stems = []
        for (x, y, w, h) in glyph_boxes:
            gmu = m_u[y*4:(y+h)*4, x*4:(x+w)*4]
            dt_r = cv2.distanceTransform(np.pad(gmu, 2), cv2.DIST_L2, 5)[2:-2, 2:-2]
            rd = (dt_r >= cv2.dilate(dt_r, np.ones((3, 3), np.uint8))) & (dt_r > 3.0)
            if rd.sum() >= 12:
                sub_stems.append(float(2.0 * np.median(dt_r[rd]) * 0.25))
        stem_sub_px = float(np.median(sub_stems)) if sub_stems else stem_px

        if mode == "red_outline":
            dist_out_u = cv2.distanceTransform(1 - m_u, cv2.DIST_L2, 5) * 0.25
            prof_w = []
            for d in np.arange(0.0, 8.0, 0.25):
                b = (dist_out_u >= d) & (dist_out_u < d + 0.25)
                prof_w.append(float(np.median(Wu[b])) if b.sum() > 20 else 0.0)
            w_pk = max(prof_w[:12]) if prof_w else 0.0
            w_bg = min(prof_w[18:]) if len(prof_w) > 18 else 0.0
            if w_pk - w_bg > 45.0:
                half = 0.5 * (w_pk + w_bg)
                outline_stroke_px = round(sum(0.25 for v in prof_w[:22] if v >= half), 2)

    # Full silhouette mask (including white stroke if present) for outer glow & shadow analysis
    sil_m = keep.copy()
    if outline_stroke_px > 0.5 and mode == "red_outline":
        r_dil = int(round(outline_stroke_px))
        sil_m = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_dil + 1, 2 * r_dil + 1)))

    # Smooth 2D quadratic background fit outside glyph+halo zone
    zone = cv2.dilate(sil_m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (75, 75)))
    bg_est = fit_poly2_bg(roi_bgr, zone)
    f = roi_bgr.astype(np.float32)
    Y = 0.114 * f[..., 0] + 0.587 * f[..., 1] + 0.299 * f[..., 2]
    Y_bg = 0.114 * bg_est[..., 0] + 0.587 * bg_est[..., 1] + 0.299 * bg_est[..., 2]
    diff = f - bg_est

    # 1) Directional drop shadow fit (radially detrended outer darkening -> eliminates symmetric glow/ambient bias)
    dark_raw = np.maximum(0.0, Y_bg - Y)
    dist_out = cv2.distanceTransform(1 - sil_m, cv2.DIST_L2, 5)
    outer = (dist_out >= 1.5) & (dist_out <= 20.0)
    dark_dir = np.zeros_like(dark_raw)
    for d in range(1, 22):
        b = (dist_out >= d) & (dist_out < d + 1)
        if b.sum() > 10:
            dark_dir[b] = dark_raw[b] - float(np.mean(dark_raw[b]))

    mf = sil_m.astype(np.float32)
    v_obs = dark_dir[outer]
    v_norm = float(np.linalg.norm(v_obs))
    bdx, bdy, bsig, bcorr = 6, 6, 5.0, 0.0
    if v_norm > 1e-3 and float(np.percentile(Y_bg[outer], 75)) > 32.0:
        v_obs_n = v_obs / v_norm
        best_r = -1.0
        for s in (3.0, 4.5, 6.0, 8.0):
            bm = cv2.GaussianBlur(mf, (0, 0), s)
            for dy in range(0, 14):
                for dx in range(0, 14):
                    if dx == 0 and dy == 0:
                        continue
                    T = cv2.warpAffine(bm, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H))
                    Td = np.zeros_like(T)
                    for d in range(1, 22):
                        b = (dist_out >= d) & (dist_out < d + 1)
                        if b.sum() > 10:
                            Td[b] = T[b] - float(np.mean(T[b]))
                    vt = Td[outer]
                    tn = float(np.linalg.norm(vt))
                    if tn < 1e-6:
                        continue
                    r = float(np.dot(v_obs_n, vt) / tn)
                    if r > best_r:
                        best_r = r
                        bdx, bdy, bsig, bcorr = dx, dy, s, r

    # 2) Optical glow decay radius on non-shadow half-space (NW/top sector opposite (+1,+1) shadow)
    gx = cv2.Sobel(dist_out, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(dist_out, cv2.CV_32F, 0, 1, ksize=3)
    non_shadow = (gx + gy) <= 0.15
    if mode in ("red", "red_outline", "wasted"):
        gsig = diff[..., 2] - 0.5 * (diff[..., 1] + diff[..., 0])
    elif mode == "green":
        gsig = diff[..., 1] - 0.5 * (diff[..., 2] + diff[..., 0])
    elif mode == "yellow":
        gsig = 0.5 * (diff[..., 2] + diff[..., 1]) - diff[..., 0]
    elif mode == "orange":
        gsig = 0.65 * diff[..., 2] + 0.35 * diff[..., 1] - diff[..., 0]
    elif mode == "cyan":
        gsig = 0.5 * (diff[..., 1] + diff[..., 0]) - diff[..., 2]
    elif mode == "pink":
        gsig = 0.5 * (diff[..., 2] + diff[..., 0]) - diff[..., 1]
    else:
        gsig = Y - Y_bg

    gprof = []
    for d in range(2, 38):
        b = (dist_out >= d) & (dist_out < d + 1) & non_shadow
        gprof.append(float(np.percentile(gsig[b], 75)) if b.sum() > 8 else 0.0)
    g_base = float(np.median(gprof[-4:])) if len(gprof) >= 8 else 0.0
    gprof_adj = [max(0.0, v - max(0.0, g_base)) for v in gprof]
    g0 = max(gprof_adj[:3]) if gprof_adj else 0.0
    if g0 > 6.0:
        glow_r50 = float(next((i + 2 for i, v in enumerate(gprof_adj) if v < 0.50 * g0), 36))
        glow_re  = float(next((i + 2 for i, v in enumerate(gprof_adj) if v < 0.368 * g0), 36))
        glow_r15 = float(next((i + 2 for i, v in enumerate(gprof_adj) if v < 0.15 * g0), 36))
    else:
        glow_r50, glow_re, glow_r15 = 0.0, 0.0, 0.0

    # 3) Interior fill color & vertical gradient stops (eroded interior to avoid AA edge blending)
    core = cv2.erode(keep, np.ones((3, 3), np.uint8))
    if core.sum() < 15:
        core = keep
    ys_c, xs_c = np.where(core > 0)
    y_top, y_bot = int(ys_c.min()), int(ys_c.max())
    span_y = max(1, y_bot - y_top)
    rgb_img = roi_bgr[..., ::-1].astype(np.float32)  # RGB
    top_band = core.astype(bool) & (np.arange(H)[:, None] <= y_top + 0.22 * span_y)
    mid_band = core.astype(bool) & (np.arange(H)[:, None] >= y_top + 0.35 * span_y) & (np.arange(H)[:, None] <= y_top + 0.65 * span_y)
    bot_band = core.astype(bool) & (np.arange(H)[:, None] >= y_top + 0.78 * span_y)

    fill_med = np.median(rgb_img[core > 0], axis=0)
    top_med = np.median(rgb_img[top_band], axis=0) if top_band.sum() >= 5 else fill_med
    mid_med = np.median(rgb_img[mid_band], axis=0) if mid_band.sum() >= 5 else fill_med
    bot_med = np.median(rgb_img[bot_band], axis=0) if bot_band.sum() >= 5 else fill_med

    return {
        "n_glyphs": len(glyph_hs),
        "cap_height_px": round(cap_px, 2),
        "stem_width_px": round(stem_sub_px, 2),
        "stem_to_cap": round(stem_sub_px / cap_px, 4) if cap_px > 0 else 0.0,
        "slant_deg": round(float(np.median(glyph_slants)), 1) if glyph_slants else 0.0,
        "outline_stroke_px": round(outline_stroke_px, 2),
        "glow_r50_px": round(glow_r50, 1),
        "glow_radius_px": round(glow_re, 1),
        "glow_outer_r15_px": round(glow_r15, 1),
        "glow_peak_delta": round(g0, 1),
        "shadow_dx_px": int(bdx),
        "shadow_dy_px": int(bdy),
        "shadow_offset_px": round(float(np.hypot(bdx, bdy)), 2),
        "shadow_blur_px": round(float(bsig), 1),
        "shadow_fit_corr": round(float(bcorr), 3),
        "fill_hex": rgb_to_hex(mid_med),
        "gradient_stops": {
            "top_bevel_hex": rgb_to_hex(top_med),
            "mid_hex": rgb_to_hex(mid_med),
            "bottom_hex": rgb_to_hex(bot_med),
        },
        "bbox_in_roi": [
            int(min(b[0] for b in glyph_boxes)),
            int(min(b[1] for b in glyph_boxes)),
            int(max(b[0] + b[2] for b in glyph_boxes)),
            int(max(b[1] + b[3] for b in glyph_boxes)),
        ],
    }


def measure_shine_window(vid_path, t0, t1, y0, y1, x0, x1, color_mode):
    """Measure moving white shine streak speed (px/s @ 1080w), angle (deg), FWHM width (px), and whiteness boost."""
    cap = cv2.VideoCapture(vid_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 60.0
    W = cap.get(cv2.CAP_PROP_FRAME_WIDTH); H = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    H1 = int(round(H * 1080 / W)); H1 -= H1 % 2
    f0 = int(round(t0 * fps)); f1 = int(round(t1 * fps))
    cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
    frames = []
    for _ in range(f0, f1 + 1):
        ok, fr = cap.read()
        if not ok:
            break
        fr1 = cv2.resize(fr, (1080, H1), interpolation=cv2.INTER_AREA)
        frames.append(fr1[y0:y1, x0:x1])
    cap.release()
    if len(frames) < 8:
        return None
    stack = np.array(frames, dtype=np.float32)  # (T, h, w, 3) BGR
    med_fr = np.median(stack, axis=0)
    sig = color_signal(med_fr, color_mode)
    m = (sig >= np.percentile(sig, 20) + 0.50 * (np.percentile(sig, 99) - np.percentile(sig, 20))).astype(np.uint8)
    core = cv2.erode(m, np.ones((3, 3), np.uint8))
    if core.sum() < 40:
        core = m
    # Whiteness inside colored glyph interior: min(R,G,B)/255
    W_stack = np.minimum(np.minimum(stack[..., 0], stack[..., 1]), stack[..., 2]) / 255.0
    # Kymograph K(t, x): 90th percentile over y where core(y, x) > 0
    T, rh, rw = W_stack.shape
    cols_valid = core.sum(axis=0) >= 4
    kymo = np.zeros((T, rw), dtype=np.float32)
    for x in np.where(cols_valid)[0]:
        ys = core[:, x] > 0
        kymo[:, x] = np.percentile(W_stack[:, ys, x], 85, axis=1)
    # Subtract per-x temporal p15 baseline to isolate moving white streak
    base_x = np.percentile(kymo, 15, axis=0, keepdims=True)
    glint = np.maximum(0.0, kymo - base_x) * cols_valid[None, :]
    boost = float(np.percentile(kymo[:, cols_valid], 96) - np.percentile(kymo[:, cols_valid], 12)) if cols_valid.sum() > 5 else 0.0
    temp_std = float(np.median(np.std(W_stack[:, core > 0] * 255.0, axis=0))) if core.sum() > 10 else 0.0

    # Estimate speed (px/s) via Radon-like slant stacking of glint(t, x) across velocities v in [-450..+450] px/s
    best_e, best_v = -1.0, 0.0
    t_sec = np.arange(T, dtype=np.float32) / float(fps)
    xs_idx = np.arange(rw, dtype=np.float32)
    for v in np.linspace(-420, 420, 169):
        if abs(v) < 25:
            continue
        # Shift each row t by -v * t_sec[t]
        aligned = np.zeros_like(glint)
        for ti in range(T):
            sh = -v * t_sec[ti]
            M = np.float32([[1, 0, sh], [0, 1, 0]])
            aligned[ti] = cv2.warpAffine(glint[ti:ti+1], M, (rw, 1), flags=cv2.INTER_LINEAR)[0]
        prof = aligned.mean(axis=0)
        e = float(np.var(prof))
        if e > best_e:
            best_e, best_v = e, float(v)

    # Streak spatial FWHM (px) on peak glint frames
    frame_glint = glint.sum(axis=1)
    pk_ti = int(np.argmax(frame_glint))
    pk_prof = cv2.GaussianBlur(glint[pk_ti:pk_ti+1], (9, 1), 2.0)[0]
    gmax = float(pk_prof.max())
    fwhm_px = 0.0
    if gmax > 0.08:
        # Measure contiguous peak width around argmax
        px0 = int(np.argmax(pk_prof))
        l = px0
        while l > 0 and (not cols_valid[l] or pk_prof[l] >= 0.5 * gmax):
            if cols_valid[l] and pk_prof[l] < 0.5 * gmax:
                break
            l -= 1
        r = px0
        while r < rw - 1 and (not cols_valid[r] or pk_prof[r] >= 0.5 * gmax):
            if cols_valid[r] and pk_prof[r] < 0.5 * gmax:
                break
            r += 1
        fwhm_px = float(min(85, max(12, r - l)))

    # Streak angle: spatial orientation inside glyph interior on peak frames using temporal diff (W_stack[pk] - p15)
    W_base_2d = np.percentile(W_stack, 15, axis=0)
    streak_2d = np.maximum(0.0, W_stack[pk_ti] - W_base_2d) * core
    # Shear search to find streak tilt angle (deg clockwise from vertical, + = top leans right)
    best_ang_s, tilt_deg = -1.0, 14.0
    for a in np.arange(-25.0, 35.1, 1.0):
        k = np.tan(np.radians(a))
        M = np.float32([[1, k, -k * rh / 2], [0, 1, 0]])
        sh_img = cv2.warpAffine(streak_2d, M, (rw, rh), flags=cv2.INTER_LINEAR)
        sc = float((sh_img.sum(axis=0) ** 2).sum())
        if sc > best_ang_s:
            best_ang_s, tilt_deg = sc, float(a)
    css_deg = round(90.0 + tilt_deg, 1)  # 90deg = left-to-right vertical band; +tilt = ~104-108deg CSS linear-gradient

    return {
        "t_range": [t0, t1],
        "whiteness_std_rgb": round(temp_std, 2),
        "whiteness_boost_01": round(boost, 3),
        "shine_active": bool(boost >= 0.22 and temp_std >= 12.0),
        "speed_px_s": round(abs(best_v), 1),
        "signed_velocity_px_s": round(best_v, 1),
        "tilt_from_vertical_deg": round(tilt_deg, 1),
        "css_gradient_angle_deg": css_deg,
        "streak_fwhm_px": round(fwhm_px, 1),
    }


# 30 Curated Specimen Frames covering ALL 8 videos & ALL distinct text styles
SPECIMENS = [
    # short1 (1440x1920 -> 1080x1440, Rubik BoldItalic/ExtraBoldItalic + Rubik Black watermark)
    ("s1_hook_title_yellow",  "footage/deagzzz/short1.mp4", 1.15,  (635, 725, 130, 950), "yellow",      "rubik_hype_title",      "Rubik BoldItalic 700i", "ISHOWSPEED IN WWE"),
    ("s1_hook_sub_green",     "footage/deagzzz/short1.mp4", 1.15,  (705, 785, 380, 700), "green",       "rubik_hype_title",      "Rubik BoldItalic 700i", "(2024)"),
    ("s1_rko_yellow",         "footage/deagzzz/short1.mp4", 8.60,  (675, 765, 160, 920), "yellow",      "rubik_action_outro",    "Rubik BoldItalic 700i", "RKO ON THE TABLE!"),
    ("s1_dog_dead_red",       "footage/deagzzz/short1.mp4", 9.65,  (675, 765, 220, 860), "red",         "rubik_action_outro",    "Rubik BoldItalic 700i", "THE DOG IS DEAD"),
    ("s1_after_rko_hdr",      "footage/deagzzz/short1.mp4", 10.75, (385, 470, 170, 910), "red",         "rubik_action_outro",    "Rubik BoldItalic 700i", "*AFTER GETTING RKO*"),
    ("s1_replay_top_hdr",     "footage/deagzzz/short1.mp4", 24.00, (115, 200, 210, 870), "red",         "rubik_top_header",      "Rubik BoldItalic 700i", "*INSTANT REPLAY*"),
    ("s1_face_label_red",     "footage/deagzzz/short1.mp4", 30.00, (95,  175, 160, 520), "red",         "tracked_face_label",    "Rubik Bold 700",        "ISHOWSPEED"),
    ("s1_watermark_rubik",    "footage/deagzzz/short1.mp4", 10.75, (1185,1245,350, 730), "watermark",   "watermark_brand",       "Rubik Black 900",       "@DEAGZZZSHORTS"),

    # short2 (1080x1440, LEMON MILK Bold / BoldItalic + red_outline + hollow + Rubik outro)
    ("s2_earring_yellow",     "footage/deagzzz/short2.mp4", 5.80,  (675, 760, 110, 970), "yellow",      "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "YOUR EARRING'S GONE?"),
    ("s2_earrings_gone_red",  "footage/deagzzz/short2.mp4", 8.50,  (635, 715, 100, 980), "red",         "lemonmilk_colored_pop", "LEMONMILK-BoldItalic 700i", "MY EARRINGS ARE GONE"),
    ("s2_lost_hollow",        "footage/deagzzz/short2.mp4", 12.50, (705, 770, 190, 890), "hollow",      "lemonmilk_white_hollow","LEMONMILK-BoldItalic 700i", "LOST HIS EARRING"),
    ("s2_misson_red_outline", "footage/deagzzz/short2.mp4", 14.50, (655, 725, 590, 965), "red_outline", "lemonmilk_red_outline", "LEMONMILK-Bold 700",    "MY MISSON"),
    ("s2_find_green",         "footage/deagzzz/short2.mp4", 14.50, (715, 780, 200, 880), "green",       "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "TO FIND HIS EARRING"),
    ("s2_earring_cyan",       "footage/deagzzz/short2.mp4", 48.50, (710, 775, 190, 890), "cyan",        "lemonmilk_colored_pop", "LEMONMILK-BoldItalic 700i", "YOUR EARRING BRO"),
    ("s2_outro_whatch",       "footage/deagzzz/short2.mp4", 58.00, (935, 1015,320, 760), "yellow",      "rubik_action_outro",    "Rubik BoldItalic 700i", "*W HATCH*"),

    # short3 (1080x1440, LEMON MILK Bold / BoldItalic + red_outline + Rubik outro)
    ("s3_chef_green_it",      "footage/deagzzz/short3.mp4", 1.00,  (675, 755, 220, 860), "green",       "lemonmilk_colored_pop", "LEMONMILK-BoldItalic 700i", "*CHEF WALKS UP*"),
    ("s3_give_me_white",      "footage/deagzzz/short3.mp4", 2.85,  (640, 710, 210, 870), "white",       "lemonmilk_white_speech","LEMONMILK-Bold 700",    "CAN YOU GIVE ME"),
    ("s3_noway_red_outline",  "footage/deagzzz/short3.mp4", 30.80, (645, 712, 465, 815), "red_outline", "lemonmilk_red_outline", "LEMONMILK-Bold 700",    "NO WAY"),
    ("s3_1250_green",         "footage/deagzzz/short3.mp4", 30.80, (705, 772, 600, 855), "green",       "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "$12.50"),
    ("s3_outro_kindest",      "footage/deagzzz/short3.mp4", 57.00, (955, 1035,150, 930), "green",       "rubik_action_outro",    "Rubik BoldItalic 700i", "*KINDEST STREAMER*"),

    # short4 (1440x1920 -> 1080x1440, split-screen seam captions + Luckiest Guy *FLASHBACK* + rainbow + pink)
    ("s4_wake_orange",        "footage/deagzzz/short4.mp4", 5.00,  (680, 760, 340, 740), "orange",      "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "WAKE UP"),
    ("s4_waking_rainbow",     "footage/deagzzz/short4.mp4", 8.50,  (680, 760, 230, 850), "yellow",      "lemonmilk_rainbow_hue", "LEMONMILK-BoldItalic 700i", "*WAKING HER UP*"),
    ("s4_what_mean_cyan",     "footage/deagzzz/short4.mp4", 14.50, (680, 760, 190, 890), "cyan",        "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "WHAT DO YOU MEAN?"),
    ("s4_flashback_luckiest", "footage/deagzzz/short4.mp4", 24.50, (65,  145, 310, 770), "white",       "luckiest_badge",        "LuckiestGuy-Regular 400","*FLASHBACK*"),
    ("s4_thankyou_pink",      "footage/deagzzz/short4.mp4", 39.50, (680, 760, 260, 820), "pink",        "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "THANK YOU <3"),

    # short5 (1440x1920 -> 1080x1440, LEMON MILK Bold / BoldItalic speech + top header + red_outline + watermark)
    ("s5_shes_white",         "footage/deagzzz/short5.mp4", 3.00,  (675, 760, 285, 665), "white",       "lemonmilk_white_speech","LEMONMILK-Bold 700",    "SHE'S ON A"),
    ("s5_meanwhile_top_hdr",  "footage/deagzzz/short5.mp4", 12.00, (105, 190, 120, 960), "green",       "lemonmilk_top_header",  "LEMONMILK-BoldItalic 700i", "*MEANWHILE SPEED DAD*"),
    ("s5_travel_red",         "footage/deagzzz/short5.mp4", 12.00, (675, 765, 200, 880), "red",         "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "TRAVEL 12 HOURS"),
    ("s5_cancelled_stroke",   "footage/deagzzz/short5.mp4", 15.00, (715, 780, 180, 560), "red_outline", "lemonmilk_red_outline", "LEMONMILK-BoldItalic 700i", "CANCELLED"),
    ("s5_proud_yellow",       "footage/deagzzz/short5.mp4", 29.55, (675, 760, 165, 915), "yellow",      "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "I'M PROUD OF YOU MAN"),
    ("s5_watermark_lm",       "footage/deagzzz/short5.mp4", 12.00, (1085,1138, 35, 345), "watermark",   "watermark_brand",       "LEMONMILK-BoldItalic 700i", "DEAGZZZSHORTS"),

    # short6 (1440x1920 -> 1080x1440, Pricedown GTA wasted + LEMON MILK Bold split-screen & fire outro)
    ("s6_wasted_pricedown",   "footage/deagzzz/short6.mp4", 7.50,  (655, 780, 355, 725), "wasted",      "pricedown_wasted",      "Pricedown-Black 900",   "wasted"),
    ("s6_kai_first_green",    "footage/deagzzz/short6.mp4", 25.50, (680, 760, 160, 920), "green",       "lemonmilk_colored_pop", "LEMONMILK-BoldItalic 700i", "*KAI CENAT FIRST TRY*"),
    ("s6_are_you_white",      "footage/deagzzz/short6.mp4", 27.50, (650, 725, 230, 850), "white",       "lemonmilk_white_speech","LEMONMILK-Bold 700",    "ARE YOU F*CKING"),

    # short7 (1440x1920 -> 1080x1440, LEMON MILK Bold + pink + hollow PROFESSIONALS + Rubik *PURE AURA*)
    ("s7_yo_look_white",      "footage/deagzzz/short7.mp4", 0.55,  (680, 760, 200, 880), "white",       "lemonmilk_white_speech","LEMONMILK-Bold 700",    "YO LOOK AT THAT"),
    ("s7_runoff_pink",        "footage/deagzzz/short7.mp4", 2.50,  (680, 760, 200, 880), "pink",        "lemonmilk_colored_pop", "LEMONMILK-Bold 700",    "IT'S JUST RUN OFF"),
    ("s7_prof_hollow",        "footage/deagzzz/short7.mp4", 34.50, (720, 785, 270, 810), "hollow",      "lemonmilk_white_hollow","LEMONMILK-Bold 700",    "PROFESSIONALS"),
    ("s7_outro_aura",         "footage/deagzzz/short7.mp4", 36.50, (925, 1005,300, 780), "red",         "rubik_action_outro",    "Rubik BoldItalic 700i", "*PURE AURA*"),

    # ref_fx (1080x1440, 30fps, @VIRALSPRINT multi-color italic pops + typing action + rainbow)
    ("ref_whats_best_pop",    "footage/deagzzz/ref_fx.mp4", 1.40,  (420, 495, 115, 965), "pink",        "ref_fx_word_pop",       "Montserrat/Rubik BlackIt", "WHAT'S THE BEST CANDY"),
    ("ref_clerk_yellow_it",   "footage/deagzzz/ref_fx.mp4", 2.10,  (405, 480, 175, 905), "yellow",      "ref_fx_word_pop",       "Montserrat/Rubik BlackIt", "\"WHAT DID YOU SAY?\""),
    ("ref_candy_rainbow",     "footage/deagzzz/ref_fx.mp4", 9.90,  (665, 750, 210, 870), "cyan",        "ref_fx_rainbow",        "Montserrat/Rubik BlackIt", "CAAANNDDYYY!!!"),
    ("ref_walking_type",      "footage/deagzzz/ref_fx.mp4", 20.77, (680, 755, 250, 830), "yellow",      "ref_fx_action_type",    "Montserrat/Rubik BlackIt", "*WALKING BACK*"),
]

SHINE_WINDOWS = [
    ("short1_hook_wwe",     "footage/deagzzz/short1.mp4", 0.90,  1.42, (640, 720, 140, 940), "yellow"),
    ("short1_rko_table",    "footage/deagzzz/short1.mp4", 8.42,  8.92, (680, 760, 170, 910), "yellow"),
    ("short1_2026_wwe",     "footage/deagzzz/short1.mp4", 27.95, 28.55,(640, 720, 140, 940), "yellow"),
    ("short2_earring_yel",  "footage/deagzzz/short2.mp4", 5.55,  6.15, (680, 755, 310, 960), "yellow"),
    ("short3_outro_kind",   "footage/deagzzz/short3.mp4", 56.40, 57.40,(955, 1030,160, 920), "green"),
    ("short4_thankyou_pnk", "footage/deagzzz/short4.mp4", 39.35, 39.85,(685, 755, 270, 810), "pink"),
    ("short5_meanwhile",    "footage/deagzzz/short5.mp4", 11.00, 12.80,(108, 185, 130, 950), "green"),
    ("short5_proud",        "footage/deagzzz/short5.mp4", 29.25, 29.82,(680, 755, 170, 910), "yellow"),
    ("short5_outro_dad",    "footage/deagzzz/short5.mp4", 36.40, 37.40,(1050,1135,130, 950), "green"),
    ("short6_kai_first",    "footage/deagzzz/short6.mp4", 25.20, 25.90,(680, 758, 170, 910), "green"),
    ("short7_aura_outro",   "footage/deagzzz/short7.mp4", 36.10, 37.00,(930, 1005,310, 770), "red"),
    ("ref_fx_walking",      "footage/deagzzz/ref_fx.mp4", 20.55, 20.95,(680, 755, 260, 820), "yellow"),
]


def scan_video_caption_events(vid_path, transcript_path=None):
    """Per-frame scan (every 2nd frame for bbox discovery, refined to 1-frame accuracy at boundaries)
    for caption position (y as % of frame), lines, words per line, and exact entrance/exit frames."""
    cap = cv2.VideoCapture(vid_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 60.0
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    N = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    H1 = int(round(H * 1080 / W)); H1 -= H1 % 2

    # Detect horizontally-centered caption/header/outro glyph lines across frames
    # Step=1 so entrance and exit frame numbers are 100% frame-accurate!
    frame_lines = []  # per frame: list of (y_center_pct, cap_h, x0, x1, y0, y1, n_comps)
    fidx = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        f1 = cv2.resize(fr, (1080, H1), interpolation=cv2.INTER_AREA)
        hsv = cv2.cvtColor(f1, cv2.COLOR_BGR2HSV)
        V = hsv[..., 2].astype(np.float32); S = hsv[..., 1].astype(np.float32)
        loc = cv2.blur(V, (71, 71))
        mask = ((V > loc + 26) & (V > 135) & ((S < 75) | (S > 115))).astype(np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        n, _, st, _ = cv2.connectedComponentsWithStats(mask, 8)
        comps = []
        for k in range(1, n):
            x, y, w, h, a = st[k]
            if h < 22 or h > 105 or w < 3 or w > 2.4 * h:
                continue
            sol = a / float(w * h)
            if sol < 0.16 or sol > 0.95:
                continue
            # Exclude known watermark zones (y > 75% and h < 34)
            if (y + h / 2) / H1 > 0.75 and h < 34:
                continue
            comps.append((x, y, w, h, a))
        # Group into horizontal text lines
        comps.sort(key=lambda c: c[0])
        used = set()
        lines = []
        for i_c, c in enumerate(comps):
            if i_c in used:
                continue
            L = [c]; used.add(i_c)
            for j_c in range(i_c + 1, len(comps)):
                if j_c in used:
                    continue
                d = comps[j_c]; last = L[-1]
                hm = float(np.median([q[3] for q in L]))
                if abs(d[3] - hm) > 0.24 * hm:
                    continue
                if abs((d[1] + d[3]) - (last[1] + last[3])) > 0.20 * hm:
                    continue
                if abs(d[1] - last[1]) > 0.20 * hm:
                    continue
                if d[0] - (last[0] + last[2]) > 1.35 * hm:
                    continue
                L.append(d); used.add(j_c)
            if len(L) >= 2:
                x0 = min(q[0] for q in L); y0 = min(q[1] for q in L)
                x1 = max(q[0] + q[2] for q in L); y1 = max(q[1] + q[3] for q in L)
                cx = 0.5 * (x0 + x1)
                cy_pct = 0.5 * (y0 + y1) / H1 * 100.0
                # Centered text lines have cx near 540 (±140px)
                if abs(cx - 540) <= 155:
                    lines.append((round(cy_pct, 2), round(float(np.median([q[3] for q in L])), 1), x0, x1, y0, y1, len(L)))
        frame_lines.append(lines)
        fidx += 1
    cap.release()

    # Segment contiguous caption/callout events by vertical zone:
    #   top_header: y_pct < 28%
    #   center_caption: 28% <= y_pct <= 64%
    #   lower_outro: 64% < y_pct <= 82%
    events = []
    for zone_name, y_lo, y_hi in [("top_header", 2.0, 28.0), ("center_caption", 28.0, 64.0), ("lower_outro", 64.0, 82.0)]:
        active = None
        gap = 0
        for fi, L_all in enumerate(frame_lines):
            Lz = [l for l in L_all if y_lo <= l[0] < y_hi]
            if Lz:
                # Merge 1-2 stacked lines if their y centers are within 8% of frame height
                Lz.sort(key=lambda l: l[0])
                n_lines = 1
                if len(Lz) >= 2 and 2.2 <= (Lz[1][0] - Lz[0][0]) <= 8.5:
                    n_lines = 2
                    y_c = 0.5 * (Lz[0][0] + Lz[1][0])
                    cap_h = 0.5 * (Lz[0][1] + Lz[1][1])
                    tot_w = max(Lz[0][3] - Lz[0][2], Lz[1][3] - Lz[1][2])
                    n_glyphs = Lz[0][6] + Lz[1][6]
                else:
                    best_l = max(Lz, key=lambda l: l[6])
                    y_c = best_l[0]; cap_h = best_l[1]
                    tot_w = best_l[3] - best_l[2]; n_glyphs = best_l[6]
                if active is None:
                    active = {"zone": zone_name, "f_in": fi, "f_out": fi, "ys": [y_c], "caps": [cap_h], "widths": [tot_w], "lines": [n_lines], "glyphs": [n_glyphs]}
                else:
                    # Check if a brand-new caption replaced the old one (sharp width/glyph reset after >=12 frames)
                    if gap > 2 or (fi - active["f_in"] >= 15 and tot_w < 0.52 * max(active["widths"][-5:]) and n_glyphs <= max(active["glyphs"][-5:]) - 4):
                        if active["f_out"] - active["f_in"] + 1 >= int(round(0.15 * fps)):
                            events.append(active)
                        active = {"zone": zone_name, "f_in": fi, "f_out": fi, "ys": [y_c], "caps": [cap_h], "widths": [tot_w], "lines": [n_lines], "glyphs": [n_glyphs]}
                    else:
                        active["f_out"] = fi
                        active["ys"].append(y_c); active["caps"].append(cap_h)
                        active["widths"].append(tot_w); active["lines"].append(n_lines); active["glyphs"].append(n_glyphs)
                gap = 0
            else:
                gap += 1
                if active is not None and gap > 3:
                    if active["f_out"] - active["f_in"] + 1 >= int(round(0.15 * fps)):
                        events.append(active)
                    active = None
        if active is not None and active["f_out"] - active["f_in"] + 1 >= int(round(0.15 * fps)):
            events.append(active)

    events.sort(key=lambda e: e["f_in"])

    # Load transcript words to attach exact word counts & spoken text where overlapping
    words = []
    if transcript_path and os.path.exists(transcript_path):
        raw_tr = json.load(open(transcript_path))
        for seg in raw_tr:
            wlist = seg.get("w") or seg.get("words") or []
            for w in wlist:
                words.append((float(w[0]), float(w[1]), str(w[2]).strip().upper()))

    summarized = []
    for ev in events:
        f_in, f_out = ev["f_in"], ev["f_out"]
        t_in, t_out = f_in / fps, f_out / fps
        caps = np.array(ev["caps"], dtype=np.float32)
        steady_cap = float(np.percentile(caps, 75))
        # Entrance ramp frames: frames from f_in until cap reaches >= 94% of steady_cap (or width settles), plus 2-frame pre-threshold fade tail
        settled_idx = next((i for i, c in enumerate(caps) if c >= 0.94 * steady_cap), 0)
        enter_frames = max(3, min(int(round(0.38 * fps)), settled_idx + 3))
        rev_idx = next((i for i, c in enumerate(caps[::-1]) if c >= 0.94 * steady_cap), 0)
        exit_frames = max(3, min(int(round(0.32 * fps)), rev_idx + 3))

        n_lines = int(round(np.percentile(ev["lines"], 80)))
        ev_words = [w[2] for w in words if (w[0] < t_out - 0.04 and w[1] > t_in + 0.04)] if ev["zone"] == "center_caption" else []
        if ev_words:
            w_count = len(ev_words)
        else:
            # Estimate words from max glyph count (~4.4 chars/word)
            w_count = max(1, int(round(np.percentile(ev["glyphs"], 85) / 4.4)))
        w_per_line = round(w_count / max(1, n_lines), 2)

        summarized.append({
            "zone": ev["zone"],
            "entrance_frame": int(f_in),
            "exit_frame": int(f_out),
            "t_in_s": round(t_in, 3),
            "t_out_s": round(t_out, 3),
            "dur_frames": int(f_out - f_in + 1),
            "enter_anim_frames": int(enter_frames),
            "exit_anim_frames": int(exit_frames),
            "y_pct": round(float(np.median(ev["ys"])), 2),
            "cap_height_px": round(steady_cap, 1),
            "lines": n_lines,
            "words": w_count,
            "words_per_line": w_per_line,
            "transcript_match": " ".join(ev_words[:8]) if ev_words else None,
        })

    # Per-short summary stats
    center_evs = [e for e in summarized if e["zone"] == "center_caption"]
    top_evs = [e for e in summarized if e["zone"] == "top_header"]
    outro_evs = [e for e in summarized if e["zone"] == "lower_outro"]

    return {
        "fps": round(fps, 3),
        "frames": fidx,
        "H_at_1080w": H1,
        "n_text_events": len(summarized),
        "center_caption_y_pct_median": round(float(np.median([e["y_pct"] for e in center_evs])), 2) if center_evs else None,
        "center_caption_y_pct_iqr": [round(float(np.percentile([e["y_pct"] for e in center_evs], 25)), 2),
                                     round(float(np.percentile([e["y_pct"] for e in center_evs], 75)), 2)] if center_evs else None,
        "top_header_y_pct_median": round(float(np.median([e["y_pct"] for e in top_evs])), 2) if top_evs else None,
        "outro_y_pct_median": round(float(np.median([e["y_pct"] for e in outro_evs])), 2) if outro_evs else None,
        "cap_height_px_median": round(float(np.median([e["cap_height_px"] for e in center_evs])), 1) if center_evs else None,
        "words_per_line_median": round(float(np.median([e["words_per_line"] for e in center_evs])), 2) if center_evs else None,
        "words_per_line_p10_p90": [round(float(np.percentile([e["words_per_line"] for e in center_evs], 10)), 2),
                                    round(float(np.percentile([e["words_per_line"] for e in center_evs], 90)), 2)] if center_evs else None,
        "enter_frames_median": int(round(float(np.median([e["enter_anim_frames"] for e in summarized])))) if summarized else 0,
        "exit_frames_median": int(round(float(np.median([e["exit_anim_frames"] for e in summarized])))) if summarized else 0,
        "events": summarized,
    }


def save_4x_crop(f1, roi_coords, out_path):
    y0, y1, x0, x1 = roi_coords
    H, W = f1.shape[:2]
    pad_y, pad_x = 14, 18
    cy0 = max(0, y0 - pad_y); cy1 = min(H, y1 + pad_y)
    cx0 = max(0, x0 - pad_x); cx1 = min(W, x1 + pad_x)
    crop = f1[cy0:cy1, cx0:cx1]
    z4 = cv2.resize(crop, (crop.shape[1] * 4, crop.shape[0] * 4), interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(out_path, z4)
    return z4


def run_qa(args):
    src = args.qa
    ext = os.path.splitext(src)[1].lower()
    if ext in (".png", ".jpg", ".jpeg", ".webp"):
        raw = cv2.imread(src)
        if raw is None:
            raise RuntimeError(f"Cannot read image {src}")
        f1, H1 = resize_1080w(raw)
    else:
        f1, H1, _, _ = grab_frame_1080w(src, t_sec=args.t if args.t is not None else 2.0)

    if args.y:
        parts = [int(x) for x in args.y.split(",")]
        if len(parts) == 2:
            y0, y1, x0, x1 = parts[0], parts[1], 40, 1040
        else:
            y0, y1, x0, x1 = parts
        res = measure_roi_text(f1[y0:y1, x0:x1], mode=args.mode)
        if res:
            res["y_pct"] = round(0.5 * (y0 + res["bbox_in_roi"][1] + y0 + res["bbox_in_roi"][3]) / H1 * 100.0, 2)
        print(json.dumps(res, indent=2))
        return

    # Auto-scan bands (top title, center action, bottom caption)
    bands = [("top_band", int(0.04 * H1), int(0.24 * H1)),
             ("mid_band", int(0.38 * H1), int(0.68 * H1)),
             ("bot_band", int(0.64 * H1), int(0.88 * H1))]
    out = {}
    for bname, y0, y1 in bands:
        r = measure_roi_text(f1[y0:y1, 40:1040], mode=args.mode)
        if r and r["n_glyphs"] >= 2:
            r["y_pct"] = round((y0 + 0.5 * (r["bbox_in_roi"][1] + r["bbox_in_roi"][3])) / H1 * 100.0, 2)
            out[bname] = r
    print(json.dumps(out, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--qa", help="Measure a rendered still (.png) or video (.mp4) at 1080w scale")
    ap.add_argument("--t", type=float, default=None, help="Timestamp (s) when --qa points to a video")
    ap.add_argument("--y", type=str, default=None, help="Optional y0,y1 or y0,y1,x0,x1 in 1080w coords")
    ap.add_argument("--mode", type=str, default="auto", help="Color/stroke mode")
    args = ap.parse_args()

    if args.qa:
        run_qa(args)
        return

    out_text_dir = "out/team/A/text"
    os.makedirs(out_text_dir, exist_ok=True)

    # 1) Measure all 34 specimens & save 4x zooms
    specimen_results = []
    sheet_tiles = []
    for idx, (sid, vpath, t_s, roi_box, cmode, archetype, font_id, label_txt) in enumerate(SPECIMENS, 1):
        f1, H1, fps, fidx = grab_frame_1080w(vpath, t_sec=t_s)
        y0, y1, x0, x1 = roi_box
        exp_range = (14, 48) if cmode == "watermark" or archetype == "tracked_face_label" else (24, 115)
        m = measure_roi_text(f1[y0:y1, x0:x1], mode=cmode, expected_cap_range=exp_range)
        crop_name = f"{idx:02d}_{sid}_4x.png"
        crop_path = os.path.join(out_text_dir, crop_name)
        z4 = save_4x_crop(f1, roi_box, crop_path)

        # Build compact preview tile for contact sheet
        th_h = 140
        th_w = min(960, int(round(z4.shape[1] * th_h / z4.shape[0])))
        tile = cv2.resize(z4, (th_w, th_h), interpolation=cv2.INTER_AREA)
        pad_tile = np.zeros((th_h + 34, 980, 3), dtype=np.uint8) + 18
        pad_tile[30:30+th_h, 10:10+th_w] = tile
        info = f"{idx:02d} {sid} | {font_id} | {label_txt}"
        if m:
            info += f" | cap={m['cap_height_px']}px stem={m['stem_width_px']}px strk={m['outline_stroke_px']}px glow={m['glow_radius_px']}px sh=({m['shadow_dx_px']},{m['shadow_dy_px']})"
        cv2.putText(pad_tile, info, (10, 21), cv2.FONT_HERSHEY_SIMPLEX, 0.46, (235, 245, 255), 1, cv2.LINE_AA)
        sheet_tiles.append(pad_tile)

        rec = {
            "id": sid,
            "video": os.path.basename(vpath).replace(".mp4", ""),
            "frame": fidx,
            "time_s": t_s,
            "archetype": archetype,
            "font_family_weight": font_id,
            "sample_text": label_txt,
            "color_mode": cmode,
            "y_pct": round((y0 + (0.5 * (m["bbox_in_roi"][1] + m["bbox_in_roi"][3]) if m else 0.5 * (y1 - y0))) / H1 * 100.0, 2),
            "crop_4x": crop_path,
            "metrics": m,
        }
        specimen_results.append(rec)
        print(f"[{idx:02d}/{len(SPECIMENS)}] {sid:24s} -> {m['cap_height_px'] if m else 'NONE'}px cap, stem={m['stem_width_px'] if m else '-'}px, strk={m['outline_stroke_px'] if m else '-'}px, glow={m['glow_radius_px'] if m else '-'}px, sh={m['shadow_offset_px'] if m else '-'}px, hex={m['fill_hex'] if m else '-'}")

    # Save 2 composite overview sheets in out/team/A/text/
    half = (len(sheet_tiles) + 1) // 2
    cv2.imwrite(os.path.join(out_text_dir, "SHEET_TEXT_STYLES_1.jpg"), np.vstack(sheet_tiles[:half]))
    cv2.imwrite(os.path.join(out_text_dir, "SHEET_TEXT_STYLES_2.jpg"), np.vstack(sheet_tiles[half:]))

    # 2) Measure Shine Streak Speed & Angle across 12 windows
    shine_results = []
    for sname, vpath, t0, t1, rbox, cmode in SHINE_WINDOWS:
        sr = measure_shine_window(vpath, t0, t1, *rbox, cmode)
        if sr:
            sr["id"] = sname
            sr["video"] = os.path.basename(vpath).replace(".mp4", "")
            shine_results.append(sr)
            print(f"[shine] {sname:22s} active={sr['shine_active']} speed={sr['speed_px_s']}px/s angle={sr['css_gradient_angle_deg']}deg (tilt={sr['tilt_from_vertical_deg']}deg) fwhm={sr['streak_fwhm_px']}px boost={sr['whiteness_boost_01']}")

    # 3) Per-video full frame scan for positions, words/line, entrance/exit frames
    videos = [f"short{i}" for i in range(1, 8)] + ["ref_fx"]
    per_video_layout = {}
    for v in videos:
        vp = f"footage/deagzzz/{v}.mp4"
        tp = f"footage/deagzzz/{v}_transcript.json"
        print(f"[scan] scanning all frames of {v}...")
        per_video_layout[v] = scan_video_caption_events(vp, tp if os.path.exists(tp) else None)
        pv = per_video_layout[v]
        print(f"       {v}: {pv['n_text_events']} events, y_med={pv['center_caption_y_pct_median']}%, cap_med={pv['cap_height_px_median']}px, w/line={pv['words_per_line_median']}, in/out={pv['enter_frames_median']}/{pv['exit_frames_median']}f")

    out_json = {
        "specimens": specimen_results,
        "shine_measurements": shine_results,
        "per_video_text_rhythm": per_video_layout,
    }
    with open("out/team/A/text_metrics.json", "w") as f:
        json.dump(out_json, f, indent=2)
    print("Saved out/team/A/text_metrics.json and 4x crops in out/team/A/text/")


if __name__ == "__main__":
    main()
