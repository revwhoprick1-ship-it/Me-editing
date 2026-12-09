# Neon Task 14 — Fast CLEAR CC Neural Grader Benchmark (`BENCH.md`)

**Hardware:** 4× Intel Xeon CPU cores (`AVX-512` / `AVX2` / `AMX-BF16`), no GPU.  
**30 s clip test:** `footage/miami/miami1080.mp4` (`-ss 100 -t 30`, `1920×1080`, `30 fps`, `900 frames`, full decode + grade + `libx264 -preset veryfast -crf 14 -pix_fmt yuv420p` encode), plus portrait `1080×1920` `30 fps` (`900 frames`).  
**Held-out AE accuracy test:** All 17 held-out pixel-aligned AE pairs (`P[1::2]` from the 35-pair CLEAR CC dataset; inner `960×960` mask matching `fit4.py`/`cnn.py`, plus full `1080×1080`).

---

## Main Comparison Table

| Method | Grade Key / Script | 30 s Clip Wall Time (`1920×1080p30`, 900 f, incl. dec+enc) | 30 s Clip Wall Time (`1080×1920p30`, 900 f, incl. dec+enc) | Held-Out AE MAE (`960×960` inner, n=17) | Held-Out AE MAE (`1080×1080` full, n=17) | Speedup vs Old Full |
|---|---|---:|---:|---:|---:|---:|
| **Old full model** | `py:clear` (`CLEAR_FULL=1 clear_cc.py`) | **~27,310 s** *(7.6 h, est. from 30.32 s/fr)* | **~27,310 s** *(est.)* | **2.5259 / 255** | **2.9916 / 255** | 1× |
| Old half-res `grade_fast` | `py:clear` (default `clear_cc.py`) | ~2,374 s *(39.6 min, est. from 2.615 s/fr)* | ~2,374 s *(est.)* | 3.6463 / 255 | — | ~11.5× |
| **clearfast** (`lut3d` + `unsharp`) | `clearfast` (`ffmpeg`) | **43.74 s** *(measured)* | — | **6.6999 / 255** | — | ~624× |
| **New `clearnn`** (`ClearResNetV9`) | `clearnn` (`tools/xs/clear_fast_nn.py`) | **55.74 s** *(measured, 61.9 ms/fr)* | **58.35 s** *(measured, 64.8 ms/fr)* | **2.2221 / 255** *(min 2.068, max 2.337)* | **2.3532 / 255** | **~490×** |

### Acceptance Criteria Check
- **Wall time ≤ 60 s for 30 s 1080p30 clip (incl. decode + encode):** **PASS** — `55.74 s` (`1920×1080`) and `58.35 s` (`1080×1920`), verified across multiple runs (`55.63 s` / `55.74 s` landscape; `54.74 s` / `58.35 s` portrait).
- **Held-out AE MAE ≤ Old Full + 0.3/255 (`≤ 2.8259 / 255`):** **PASS** — `2.2221 / 255` inner (`0.3038 / 255` **better** than old full; `0.6038 / 255` below threshold) and `2.3532 / 255` full-frame (`0.6384 / 255` better than old full).
- **No visible differences (banding, halos, colour shifts, red/black holes):** **PASS** — verified numerically (`0` red/black holes on all Prowler & Miami frames) and visually on `/tmp/neon14/compare.jpg`, `/tmp/neon14/prowler_compare.jpg`, and `/tmp/neon14/miami_compare.jpg`.

---

## Architecture & Per-Stage Timing Breakdown (`1920×1080`, 4 CPU cores)

`tools/xs/clear_fast_nn.py` (`tools/xs/clear/clearnn.pt`, **287 KB**, + `tools/xs/clear/clear_fast_kernel.cpp`):
1. **Exact multi-scale factorization of `clear_model4.pkl` (`W4`):**
   - `BL = (4, 12, 40, 120, 300)` + `r2` vignette collapsed into a single `1/4`-res planar `3×4` affine map `mb4 (12, 270, 480)` via a shared zero-OpenCV C++ pyramid (`a4 → a8 → a16 → a32`, `BORDER_REFLECT_101`).
   - `SIG = (0.7, 1.5, 3, 6)` computed via fused C++ separable blurs on 1-ch luma `Ly` (`g0`, `g1` full-res; `g2`, `g3` at `1/2` res).
2. **1/8-res residual dilated GELU CNN (`ClearResNetV9`, `c=48`, 4 layers `d=1,2,4,1`, zero-copy AMX-BF16 NHWC):**
   - Takes the exact 20-channel feature set `[a8, p8, BLC8(6,20,60,180), yy8-0.5, xx8-0.5]` at `135×240` (`1/8` res) and predicts a 19-channel spatial grid: `3×3` affine `A`, nonlinear midtone curve `Q·p·(1-p)`, bias `b`, and 4-band spatial soft-clipped detail modulators `m_sc`.
3. **Fused C++ SIMD apply + direct `yuv420p` output:**
   - Evaluates `W_poly` (20-term cubic), gather-free `2×/4×/8×` horizontal upsampling, `A·p + Q·p·(1-p) + b`, and 4-band soft-clipped/tone-modulated detail (`-mrecip=all`), writing BT.601 studio-range `yuv420p` directly into a 5-slot zero-copy ring buffer feeding `ffmpeg libx264` in parallel (`0.359/255` MAE vs `ffmpeg swscale rgb24→yuv420p`).
   - Exact static-frame reuse via O(1) subsample pre-check + exact full-frame equality.
   - Zero-spin `std::thread` pool + `GOMP_SPINCOUNT=0`, `OMP_WAIT_POLICY=PASSIVE`, `KMP_BLOCKTIME=0` eliminates OpenMP thread contention between PyTorch, C++, and `ffmpeg`.

| Pipeline Stage (`1920×1080`, 4 threads) | Old Full (`clear_cc.py`) | New `clearnn` (`clear_fast_nn.py`) |
|---|---:|---:|
| Low-res blurs + `W4` prep (`X_of` / `clear_v9_prepare`) | 21,829.7 ms | **11.1 ms** |
| `BLC` + CNN forward (`Net` / `ClearResNetV9` BF16 `1/8`-res) | 8,490.0 ms | **6.8 ms** |
| Full-res apply + `yuv420p` pack (`clear_v9_apply_bf16_yuv420`) | — | **12.6 ms** |
| **Total grading compute per frame** | **30,319.7 ms** | **30.5 ms** *(27.5 s / 900 f)* |
| Pipelined decode + grade + `libx264` encode (900 f) | ~27,310 s | **55.74 s** |

---

## Generalization on Unseen Footage (vs Old Full Model)

| Frame | Content | MAE vs Old Full (`0–255`) | p99 Diff (`0–255`) | Red/Black Holes (`R>0.55, G<0.25, B<0.25 -> Y<0.05`) |
|---|---|---:|---:|---:|
| `prowler_12` | Red Spider-Man suit + night street | 2.60 | 14.09 | 0 |
| `prowler_28` | Purple Prowler costume + red glove/shoe + face | 3.74 | 16.52 | 0 |
| `prowler_65` | Skin close-up + bright red glove | 4.29 | 16.63 | 0 |
| `miami_120` | Skin close-up in van | 2.67 | 11.44 | 0 |
| `miami_600` | Bright saturated red jacket + fair skin | 3.78 | 16.96 | 0 |
| `miami_1200` | Skin close-up portrait (bright kitchen) | 3.21 | 18.65 | 0 |

---

## Visual Verification Stills (`/tmp/neon14/`, not in git)

- `/tmp/neon14/compare.jpg` — 4 held-out AE pairs (`00213`, `00219`, `00223`, `00241`): `SOURCE | USER AE | OLD FULL | NEW FAST`
- `/tmp/neon14/prowler_compare.jpg` (+ `prowler_12.jpg`, `prowler_28.jpg`, `prowler_65.jpg`) — 3 Prowler frames: `SOURCE | OLD FULL | NEW FAST`
- `/tmp/neon14/miami_compare.jpg` (+ `miami_120.jpg`, `miami_600.jpg`, `miami_1200.jpg`) — 3 Miami frames: `SOURCE | OLD FULL | NEW FAST`
