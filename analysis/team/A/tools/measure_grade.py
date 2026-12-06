#!/usr/bin/env python3
"""Frame-accurate grade, histogram, sharpness, and vignette analyzer (Worker A, Task 8).

Modes:
  1) Full reference pass (default):
       python3 analysis/team/A/tools/measure_grade.py
     Reads out/team/A/vis/{short1..short7,ref_fx}.npz and writes out/team/A/grade_metrics.json.

  2) QA mode (for Lead to measure rendered a6 clips, .npz files, or stills on the exact same 1080w scale):
       python3 analysis/team/A/tools/measure_grade.py --qa <path.npz | path.mp4 | path.png>
"""
import os, sys, json, argparse, subprocess, tempfile
import cv2, numpy as np


def summarize_npz(npz_path):
    d = np.load(npz_path)
    N = len(d["t"])
    Y_mean = d["Y_mean"]
    lap = d["lap"]

    # Clean content mask: exclude whiteout flashes, dead black tail frames, and extreme whip-blur transition frames
    clean = (Y_mean >= 18.0) & (Y_mean <= 215.0) & (lap >= max(40.0, 0.08 * float(np.median(lap))))
    if clean.sum() < max(5, int(0.3 * N)):
        clean = np.ones(N, dtype=bool)

    def stat(arr, m=clean, digits=2):
        v = arr[m]
        return {
            "median": round(float(np.median(v)), digits),
            "p25": round(float(np.percentile(v, 25)), digits),
            "p75": round(float(np.percentile(v, 75)), digits),
            "mean": round(float(np.mean(v)), digits),
        }

    rad = d["rad"][clean]  # (M, 10)
    rad_med = np.median(rad, axis=0)
    c_luma = float(np.mean(rad_med[:2]))
    e_luma = float(np.mean(rad_med[8:]))
    dropoff_pct = (1.0 - e_luma / max(1e-3, c_luma)) * 100.0
    corner_ratio = float(rad_med[9] / max(1e-3, rad_med[0]))

    return {
        "frames_total": int(N),
        "frames_clean": int(clean.sum()),
        "fps": round(float(d["fps"]), 3),
        "native_W": int(d["W"]),
        "native_H": int(d["H"]),
        "black_p01": stat(d["Y_p01"], clean, 2),
        "black_p05": stat(d["Y_p05"], clean, 2),
        "mid_p50": stat(d["Y_p50"], clean, 2),
        "white_p95": stat(d["Y_p95"], clean, 2),
        "white_p99": stat(d["Y_p99"], clean, 2),
        "luma_mean": stat(Y_mean, clean, 2),
        "luma_std_contrast": stat(d["Y_std"], clean, 2),
        "sat_p50": stat(d["S_p50"], clean, 4),
        "sat_p90": stat(d["S_p90"], clean, 4),
        "sat_mean": stat(d["S_mean"], clean, 4),
        "rgb_mean": {
            "R": round(float(np.median(d["R"][clean])), 2),
            "G": round(float(np.median(d["G"][clean])), 2),
            "B": round(float(np.median(d["B"][clean])), 2),
        },
        "sharpness_lap_var": stat(lap, clean, 1),
        "sharpness_center_lap_var": stat(d["lap_c"], clean, 1),
        "sharpness_border_lap_var": stat(d["lap_e"], clean, 1),
        "sharpness_all_frames_median": round(float(np.median(lap)), 1),
        "vignette": {
            "dropoff_pct": round(dropoff_pct, 2),
            "corner_to_center_ratio": round(corner_ratio, 4),
            "center_minus_edge_luma": round(c_luma - e_luma, 2),
            "radial_luma_10bin": [round(float(x), 2) for x in rad_med],
            "radial_norm_10bin": [round(float(x / max(1e-3, rad_med[0])), 4) for x in rad_med],
        },
    }


def measure_single_image(img_path):
    f = cv2.imread(img_path)
    if f is None:
        raise RuntimeError(f"Cannot read {img_path}")
    H, W = f.shape[:2]
    H1 = int(round(H * 1080 / W)); H1 -= H1 % 2
    f1 = cv2.resize(f, (1080, H1), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(f1, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(f1, cv2.COLOR_BGR2HSV)
    S = hsv[..., 1]
    hist = np.bincount(g.ravel(), minlength=256).cumsum() / g.size
    pct = lambda q: float(np.searchsorted(hist, q))
    sh = np.bincount(S.ravel(), minlength=256).cumsum() / S.size
    spct = lambda q: float(np.searchsorted(sh, q)) / 255.0
    lapimg = cv2.Laplacian(g, cv2.CV_32F)
    yy, xx = np.mgrid[0:H1, 0:1080].astype(np.float32)
    r = np.hypot((xx - 540) / 540, (yy - H1 / 2) / (H1 / 2)) / np.sqrt(2)
    rbin = np.minimum((r * 10).astype(np.int32), 9).ravel()
    rad = np.bincount(rbin, weights=g.ravel().astype(np.float64), minlength=10) / np.bincount(rbin, minlength=10)
    c_luma = float(np.mean(rad[:2])); e_luma = float(np.mean(rad[8:]))
    return {
        "black_p05": round(pct(0.05), 2),
        "mid_p50": round(pct(0.50), 2),
        "white_p95": round(pct(0.95), 2),
        "luma_mean": round(float(g.mean()), 2),
        "luma_std_contrast": round(float(g.std()), 2),
        "sat_p50": round(spct(0.50), 4),
        "sat_p90": round(spct(0.90), 4),
        "sharpness_lap_var": round(float(lapimg.var()), 1),
        "vignette_dropoff_pct": round((1.0 - e_luma / max(1e-3, c_luma)) * 100.0, 2),
        "vignette_corner_to_center_ratio": round(float(rad[9] / max(1e-3, rad[0])), 4),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--qa", help="Measure grade/sharpness/vignette on .npz, .mp4, or .png")
    args = ap.parse_args()

    if args.qa:
        ext = os.path.splitext(args.qa)[1].lower()
        if ext == ".npz":
            print(json.dumps(summarize_npz(args.qa), indent=2))
        elif ext in (".png", ".jpg", ".jpeg", ".webp"):
            print(json.dumps(measure_single_image(args.qa), indent=2))
        else:
            with tempfile.NamedTemporaryFile(suffix=".npz", delete=False) as tf:
                tmp_npz = tf.name
            try:
                vis_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vis_pass.py")
                subprocess.check_call([sys.executable, vis_py, args.qa, tmp_npz])
                print(json.dumps(summarize_npz(tmp_npz), indent=2))
            finally:
                if os.path.exists(tmp_npz):
                    os.remove(tmp_npz)
        return

    names = [f"short{i}" for i in range(1, 8)] + ["ref_fx"]
    per_video = {}
    for nm in names:
        p = f"out/team/A/vis/{nm}.npz"
        per_video[nm] = summarize_npz(p)
        v = per_video[nm]
        print(f"{nm:8s} | p05={v['black_p05']['median']:5.1f} p95={v['white_p95']['median']:5.1f} std={v['luma_std_contrast']['median']:5.1f} | Sp50={v['sat_p50']['median']:.3f} Sp90={v['sat_p90']['median']:.3f} | lap={v['sharpness_lap_var']['median']:6.1f} | vig_drop={v['vignette']['dropoff_pct']:+5.1f}% (c/0={v['vignette']['corner_to_center_ratio']:.3f})")

    # Compute 7-short reference range (short1..short7) as required by Lead Step 4
    s7 = [per_video[f"short{i}"] for i in range(1, 8)]
    def rng(getter):
        vals = [getter(x) for x in s7]
        return {
            "min": round(float(min(vals)), 4),
            "p25": round(float(np.percentile(vals, 25)), 4),
            "median": round(float(np.median(vals)), 4),
            "p75": round(float(np.percentile(vals, 75)), 4),
            "max": round(float(max(vals)), 4),
        }

    summary = {
        "shorts_1_to_7_range": {
            "black_p05": rng(lambda x: x["black_p05"]["median"]),
            "white_p95": rng(lambda x: x["white_p95"]["median"]),
            "luma_mean": rng(lambda x: x["luma_mean"]["median"]),
            "luma_std_contrast": rng(lambda x: x["luma_std_contrast"]["median"]),
            "sat_p50": rng(lambda x: x["sat_p50"]["median"]),
            "sat_p90": rng(lambda x: x["sat_p90"]["median"]),
            "sharpness_lap_var": rng(lambda x: x["sharpness_lap_var"]["median"]),
            "vignette_dropoff_pct": rng(lambda x: x["vignette"]["dropoff_pct"]),
            "vignette_corner_to_center_ratio": rng(lambda x: x["vignette"]["corner_to_center_ratio"]),
        },
        "per_video": per_video,
    }
    os.makedirs("out/team/A", exist_ok=True)
    with open("out/team/A/grade_metrics.json", "w") as f:
        json.dump(summary, f, indent=2)
    print("Saved out/team/A/grade_metrics.json")


if __name__ == "__main__":
    main()
