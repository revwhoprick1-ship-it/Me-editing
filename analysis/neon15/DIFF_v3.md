# Neon Task 15 — `tjr8_v3` Final Diff & Audit (`out/xs/tjr8_v3.mp4`)

- **Final Video:** `out/xs/tjr8_v3.mp4` (`1080×1440`, 30 fps, H.264 High@4.1, `16.53 Mbps`, `28.27 s`, `59.1 MB`, render wall time `186 s`)
- **Project File:** `tools/xs/projects/tjr8.py` (registered in `src/xs/XSF.tsx`)
- **Every-0.25 s Still Sheet:** `/tmp/neon15/still.jpg` (113 tiles inspected with YuNet boxes + eyes)
- **Side-by-Side Ref Sheet:** `/tmp/neon15/v3_vs_refs.jpg` (compared directly against `limes.mp4`, `twice_weight.mp4`, `every_sport.mp4`, `ref_mrbeast.mp4`)

---

## Rules 1–10 + Campaign Compliance Table (`tjr8_v3` — ALL 10 PASS)

| # | Hard Rule | Status | Measured Proof (`out/xs/tjr8_v3.mp4` vs `deagzzz` refs) |
|---|---|---|---|
| 1 | **Look & CC** (`clearnn` + black flashing, 3:4, no white bars) | **PASS** | `GRADE='clearnn'` (fast neural CLEAR CC, held-out AE MAE `2.22/255`) + `GLOBAL_FX blackflash(4.37 Hz, opacity=0.15, mag=0.75)` + `1080×1440` (`CROP_PAD=240`) + zero white bars (`Top-160px max mean luma = 177.8`, well below 230). |
| 2 | **Text Presets** (`se_text3`/`se_text4` + non-rainbow `vipfx_text_*`, Lemon Milk only, NO rainbow) | **PASS** | Used presets strictly from allowed set: `['se_text3', 'se_text4', 'vipfx_text', 'vipfx_text_money', 'vipfx_text_popup', 'vipfx_text_realization']`. Forbidden / rainbow (`vipfx_text_colorchange`, `poori_text_*`): `[]`. Non-Lemon-Milk fonts: `[]` (100% `LemonMilkBold`). |
| 3 | **ID-Locked Moving Text** | **PASS** | Upgraded `track_span()` & `e['track']=='face'` in `tools/xs/build_xsf.py` to ID-locked tracking (distance + size-ratio gating; holds cleanly if locked person exits). Tracked Cap 4 (`NO.`, `4.50–5.47 s`) locked cleanly on Brez (`x=15.0→17.0`, `y=1012.7→993.2`, max y-step `6.4 px`), zero jumps to person on right. |
| 4 | **`*ASTERISK*` Realizations** (positive, centered/clear, keyboard typing SFX) | **PASS** | All 3 realizations 100% campaign-positive (`*SPEECHLESS*` at `y=895` optically centered on Brez; `*DIFFERENT MINDSET*` and `*PURE PERSPECTIVE*` at `y=395` cleanly above TJR's white hair with zero forehead/caption collision); every single one paired with `public/xs/sfx/mi/typing_se.mp3`. |
| 5 | **Purposeful SFX (no spam)** | **PASS** | 11 motivated SFX across `28.27 s` (~1 per `2.6 s`), 1-to-1 with comedic beats using strictly the ref kit (`vine_boom`, `fahh`, `awkward-cricket-sound-effect`, `bell`, `camera_shutter`, `typing_se`, `camera_flash`). |
| 6 | **ONE Background Song for WHOLE Video Including Ending** | **PASS** | Single song `FUNK ABNORMAL (Slowed) - DJ V12.mp3` plays continuously `0.00–28.27 s` (`start=57.09 s`, zero `cut`, zero `end_phonk_drop.mp3`). Song's own natural breakdown plays under `"It's like a lesson. That's all."` and its `+52 dB` beat drop lands on exact frame 0 of Seg 7 (`25.91 s`) with `+4.5 dB` lift + `+2.5 dB` bass shelf: `LUFS=-14.0`, `TruePeak=-1.4 dBFS`, `end_rms − body_rms = +3.4 dB`, `end_bass − body_bass = +18.2 dB` (matches refs' `+1.5..+4.9 dB` RMS / `+7..+18 dB` bass lift). |
| 7 | **Framing Always Centered & Smooth** | **PASS** | **100.0% face detection across ALL 112 active 0.25 s frames**: body `104/104 (100.0%)`, `faceH med=31.6%` (`[29.3–36.6%]`, matches `limes.mp4` `30.0%`), `|cx−50%| med=1.2%` (`p90=3.1%`, `max=7.5%`), `eyeY med=30.9%` (`[28.6–32.1%]`, matches `limes.mp4` `32.0%`), `0` framing outliers. Ending active `8/8 (100.0%)`, `|cx−50%| med=1.8%` (`max=3.0%`). Zero blurry frames (Brez locked on sharp `2625.88s` window, sharpness `50+`). |
| 8 | **Clean Cuts (zero cut-off words, zero dead air)** | **PASS** | Every boundary verified on 10 ms RMS waveform (`nosnap=True`), zero cut-off syllables, all inter-segment gaps crisp (`140–240 ms`); only 2 internal pauses `>=350 ms` are intentional comedic delivery beats (`530 ms` inside `"Minus ... 1.5"` and `780 ms` Brez `*SPEECHLESS*` stare). |
| 9 | **Higher Output Video Quality (same render speed)** | **PASS** | Single-pass HQ export via `/tmp/neon15/render_hq.sh` (`--jpeg-quality=96 --crf=10` intermediate + single final `libx264 -preset slow -crf 14` High@4.1 crop+encode + 2-pass `loudnorm` AAC 192k): **`16.53 Mbps`** (vs `prowler_v6`'s 3-generation `10.3 Mbps`) in `186 s` total wall time. |
| 10 | **Creative `deagzzz` FX & Ending Match + TJR Campaign Rules** | **PASS** | Motivated translucent red/green/yellow washes, snap punch-ins, and signature `deagend` ending (`mean frame-diff = 22.60`, `phaseCorr FFT peak = 6.79 Hz` vs ref `6.7 Hz`, bright vivid `111–133` mean luma through `27.75 s`, bold `72px` crimson `se_text4` `*ELITE MINDSET*` + `🤯`, clean final `0.38 s` fade to pure black `endY = 0.00`). **Campaign:** features TJR prominently, 100% English, zero logos, zero AI content, 100% positive/respectful portrayal of TJR's mindset, `#TJR` in `CAPTION.md`. |

---

## Side-by-Side Comparison Summary (`v1` → `v2` → `v3`)

| Metric | `tjr8_v1` | `tjr8_v2` | **`tjr8_v3` (FINAL)** | `deagzzz` Refs Target |
|---|---:|---:|---:|---|
| Active Face Det (`@0.25s`) | 97.1% (102/105) | 100% body / drifted end | **100.0% (112/112)** | 91–100% |
| Framing Outliers | 3 (opaque flashes) | 0 body / 4 ending drift | **0 / 112** | 0 |
| `|cx − 50%|` med / max (body) | 1.0% / 11.1% | 1.2% / 7.5% | **1.2% / 7.5%** (end 1.8% / 3.0%) | < 10% |
| Ending `27.5s` Mean Luma | dark (<40) | 154.9 | **124.0 → `endY=0.00`** | bright till final `0.38s` → `<2` |
| Ending Single-Song Bass Lift | +19.3 dB | +18.2 dB | **+18.2 dB** (1 song) | +7 to +18 dB (1 song) |
| Ending Shake FFT Peak | — | — | **6.79 Hz** (`diff=22.60`) | ~6.7 Hz |
| Bitrate / Quality | 16.18 Mbps | 16.43 Mbps | **16.53 Mbps** (CRF 14 slow, 1-pass) | High@4.1 sharp |
| Hard Rules Passed | 5 / 10 | 8 / 10 | **10 / 10 PASS** | 10 / 10 |
