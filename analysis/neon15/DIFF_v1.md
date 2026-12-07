# Neon Task 15 — `tjr8_v1` Diff & Audit (`out/xs/tjr8_v1.mp4`)

- **Render:** `out/xs/tjr8_v1.mp4` (`1080×1440`, 30 fps, H.264 High@4.1, `16.18 Mbps`, `28.63 s`, `58.6 MB`, render wall time `202 s`)
- **Still Sheet (every 0.25 s):** `/tmp/neon15/still.jpg`
- **Compared against refs:** `limes.mp4`, `twice_weight.mp4`, `not_expecting.mp4`, `every_sport.mp4`, `ref_mrbeast.mp4`, `ref_first_thought.mp4`

## Rules 1–10 + Campaign Compliance Table (`tjr8_v1`)

| # | Rule | Status | Measured Proof / Issue Found |
|---|---|---|---|
| 1 | **Look & CC** (`clearnn` + blackflash, 3:4, no white bars) | **PARTIAL FAIL** | `GRADE='clearnn'` + `blackflash(4.37Hz, 0.15)` + `1080×1440` + zero white bars PASS. **Issue:** opaque `Flash` (`aSolid=0.78`, ignoring `intensity`) and `whiteflash` (`19.25s`, top luma `255.0`) completely blanked out 3 frames (`6.50s`, `9.25s`, `19.25s`), unlike translucent `deagzzz` tints. |
| 2 | **Text Presets** (`se_text3`/`se_text4` + non-rainbow `vipfx_text_*`, Lemon Milk only, NO rainbow) | **PASS** | Used presets: `['se_text3', 'se_text4', 'vipfx_text', 'vipfx_text_money', 'vipfx_text_popup', 'vipfx_text_realization']`. Forbidden/rainbow: `[]`. Non-Lemon-Milk fonts: `[]`. |
| 3 | **ID-Locked Moving Text** | **PASS** | Tracked Cap 4 (`NO.`) smoothly followed Brez (`x=17.0→-24.5`, max step `15.4 px`, `y=1031.7→999.4`, max step `10.2 px`), never jumped to person on right. |
| 4 | **`*ASTERISK*` Realizations** (centered + typing SFX) | **FAIL** | Keyboard typing SFX (`typing_se.mp3`) wired on all 3 realizations PASS. **Issues:** (a) `*ULTIMATE COPE*` & `*BRO IS ACTUALLY LAUGHING*` mock TJR (violates TJR campaign rule — replace with positive/admiring mindset realizations); (b) `TOPY=575` sat right on TJR's forehead/bleach hair instead of clear above head (`400`) or centered (`895`); (c) `*SOUL LEFT HIS BODY*` was too long to finish typing in `0.70 s`. |
| 5 | **Purposeful SFX (no spam)** | **PASS** | 11 motivated SFX across `28.63 s` (~1 per `2.6 s`), strictly from deagzzz kit (`vine_boom`, `fahh`, `awkward`, `bell`, `camera_shutter`, `typing_se`, `camera_flash`). |
| 6 | **ONE Background Song Including Ending** | **PASS** | Single song `FUNK ABNORMAL (Slowed)` from `0.00 s` to `28.63 s` (zero `end_phonk_drop.mp3`, zero song switch). Natural beat drop aligned at `26.29 s`: `LUFS=-14.0`, `TruePeak=-1.4 dBFS`, `end_rms − body_rms = +3.9 dB`, `end_bass − body_bass = +19.3 dB`. |
| 7 | **Framing Centered & Smooth** | **FAIL** | Body face det `102/105 (97.1%)`, `faceH med=31.6%`, `|cx−50%| med=1.0%`, `eyeY med=31.1%`. **Issues:** (a) Brez shots at `~1.5–2.0 s` and `~4.5–5.25 s` were soft/blurry (source AF lag + `vipfx_shake1` horizontal blur); (b) 3 `NOFACE` frames caused by opaque flash walls (`6.50s`, `9.25s`, `19.25s`). |
| 8 | **Clean Cuts (no cut-off words / no dead air)** | **PARTIAL FAIL** | Zero cut-off words. **Issue:** two trimmable gaps `>= 350 ms` at `10.26–10.66 s` (`400 ms`) and `24.41–24.76 s` (`350 ms`). |
| 9 | **Higher Output Quality** | **PASS** | Single-pass HQ encode (`High@4.1`, `16.18 Mbps`, CRF 14, AAC 192k, `202 s` render time — same speed, eliminates 3rd lossy encode). |
| 10 | **Creative `deagzzz` FX & Ending Match** | **FAIL** | Shake active (`mean frame-diff=20.98`), `endY=0.00`. **Issues:** (a) Ending faded to black too early (`dur - 0.80 s`), making the final ~0.9 s almost pitch-black with unreadable text (refs stay bright until final `~0.38 s`); (b) ending text `*MOST EXPENSIVE LESSON*` was too small (`56 px`) and mocked TJR. |

## Action Plan for `tjr8_v2`
1. **Campaign-positive realizations & ending:** Replace `*ULTIMATE COPE*` → `*DIFFERENT MINDSET*`, `*BRO IS ACTUALLY LAUGHING*` → `*PURE PERSPECTIVE*`, `*SOUL LEFT HIS BODY*` → `*SPEECHLESS*`, ending `*MOST EXPENSIVE LESSON*` → `*ELITE MINDSET*` (`size=72`, bold crimson `se_text4`, 🔥 or 🤯 emoji — zero mocking of TJR!).
2. **Fix blurry Brez shots:** Keep Seg 0 on razor-sharp TJR (`2610.70–2612.40` + gentle push-in, OR check sharpest Brez frame); for Seg 2 (`"No."`), use Brez's sharpest locked focus window (`2626.05–2627.05`, no blurry `vipfx_shake1` — clean crisp snap zoom instead!).
3. **Fix ending fade-out timing & text readability:** Update `DeagEndCC`, `DeagEndText`, and `Overlay` (`mode='deagend'`) in `src/xs/XSF.tsx` so brightness holds 100% until `dur - 0.38 s`, then smoothly fades to pure black (`endY < 2`) over the last `0.38 s` (exact match to `limes`, `twice_weight`, `every_sport`, `ref_mrbeast`). Increase ending text size to `72 px`.
4. **Fix opaque flash walls:** Make `Flash` in `src/xs/XSF.tsx` respect `e.intensity` with capped translucent `aSolid`, replace harsh opaque `flash`/`whiteflash` walls with translucent `deagzzz` `wash` tints so TJR's face stays 100% visible on every single frame (`105/105 = 100%` face det!).
5. **Fix `*ASTERISK*` vertical clearance & completion:** Raise `TOPY` from `575` (forehead!) to `400` (cleanly above TJR's hair!), keep `MIDY=895` for centered realizations during clean beats, and keep phrases crisp (`1–2` words) so typing completes cleanly.
6. **Tighten the two `>=350ms` gaps** (`10.26–10.66s` and `24.41–24.76s`) down to `~180ms`.
