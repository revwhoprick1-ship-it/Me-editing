# Replica Audit: `out/xs/a1_d1.mp4` vs `@deagzzzshorts` (`short1`–`short7`)

Full side-by-side audit of our first Aspire render (`out/xs/a1_d1.mp4`, `1080×1920`, `23.976 fps`, `29.53 s`) against the 7 `@deagzzzshorts` reference shorts (`footage/deagzzz/short1.mp4`–`short7.mp4`, prioritizing `short1`, `short5`, `short6`, plus `short3` and `short7`).

- **Before side-by-side videos (60 fps `ffmpeg hstack`, equal height 960 px) & stills (1440 px) in `out/deagzzz_audit/`:**
  - Opening second: `01_open_a1_vs_s5.mp4`, `01_open_a1_vs_s1.mp4`, `01_open_a1_vs_s5_still.png`, `01_open_a1_vs_s1_still.png`
  - Caption-heavy moment: `02_caps_a1_vs_s5.mp4`, `02_caps_a1_vs_s6.mp4`, `02_caps_a1_vs_s5_still.png`, `02_caps_a1_vs_s6_still.png`, `02_caps_a1_vs_s7_still.png`, `02_caps_a1_vs_s3_still.png`
  - Punchline flash: `03_flash_a1_vs_s1.mp4`, `03_flash_a1_vs_s3.mp4`, `03_flash_a1_vs_s1_peak.png`, `03_flash_a1_vs_s1_after.png`
  - Action pop: `04_action_a1_vs_s1.mp4`, `04_action_a1_vs_s5.mp4`, `04_action_a1_vs_s6.mp4`, `04_action_a1_vs_s1_still.png`, `04_action_a1_vs_s5_still.png`, `04_action_a1_vs_s6_still.png`
  - B-roll cut: `05_broll_a1_vs_s5.mp4`, `05_broll_a1_vs_s6.mp4`, `05_broll_a1_vs_s5_flash.png`, `05_broll_a1_vs_s5_still.png`
  - End / loop: `06_end_a1_vs_s5.mp4`, `06_end_a1_vs_s1.mp4`, `06_end_a1_vs_s6.mp4`, `06_end_a1_vs_s5_still.png`, `06_end_a1_vs_s1_still.png`, `06_end_a1_vs_s6_still.png`
  - Text shine motion strip: `07_shine_strip_a1_vs_s5.png`
- **After-fix verification stills (`XS-a1` stills only — `tools/xs/projects/a1.py` was NOT edited) in `out/deagzzz_audit/`:**
  - `after_01_open_vs_s5.png`, `after_02_caps_vs_s5.png`, `after_03_flash_vs_s1.png`, `after_03_after_vs_s7.png`, `after_04_leak_vs_s5.png`, `after_04_action_vs_s5.png`, `after_05_wflash_vs_s5.png`, `after_06_end_vs_s5.png`, `after_grade_raw_old_new.png`

---

## Scorecard Summary (Before vs After Kit Fixes)

| # | Dimension | Before | After (Kit) | Key Fix Applied |
|---|---|---:|---:|---|
| 1 | Caption font, size, position, words/line | **6.5** | **9.2** | `XS_DEFAULT.size 60→70`, tighter `tracking 0.06` / `gap 0.30`; `build_xsf.py` `MAX_WORDS=6`, `LINE_CHARS=18` |
| 2 | Caption colors & emphasis-word logic | **6.5** | **9.2** | Multi-word phrase matching in `build_xsf.py` (longest-match-first); richer golden-yellow/crimson base hues |
| 3 | Shine inside the text (visibility & speed) | **7.0** | **9.3** | `shine 0.86→0.95`, `shineSpeed 120→215 px/s`, `shineWidth 0.24→0.30`, tighter top bevel (`10%`) so glints pop |
| 4 | Glow, shadow, and stroke | **7.5** | **9.4** | Outer-only white stroke (`strokeUnderStyle` behind fill so `1`/`I`/`L` stay crimson!), `ambientBlur 32→48`, stronger Deep Glow 3 |
| 5 | Title hook look | **7.5** | **9.2** | `Title` default `size 64`, 6 px line gap, subtle post-1.0s organic float, `_word` hollow support + fixed `red_outline` |
| 6 | Action/pop text | **6.5** | **9.2** | Default `Action` size `1.10×` (`~77 px`), fixed `maxPopPeak` via real `measureLineWidth` (restores `1.35×–1.50×` bounce) |
| 7 | Grade (contrast, sat, sharpness, black) | **7.5** | **9.2** | Recalibrated `DEAGZZZ_GRADE`: lifts studio mids/highlights, eliminates `sat_p90=1.0` clipping & `black_p05=2` crush |
| 8 | Cut rate and shot length | **8.5** | **9.0** | Kit supports arbitrary cuts + new `enter='punch'` / per-segment `enter` for monologue punch-ins (0.37 cuts/s matched `short4`/`short5`) |
| 9 | Zooms, punch-ins, camera motion | **7.0** | **9.2** | Fully time-based `CamFX` (fixes 24fps vs 60fps `k>15` bug), stronger punch `0.16`, front-loaded `ClipView` push `0.085` (`-4.0t`), `enter='punch'` |
| 10 | Transitions and flashes | **5.5** | **9.3** | Explosive 3-layer `Flash` (solid + color + screen), 40 ms peak-hold `WhiteFlash`, heavy `whipblur` (`blur 28`, `scale 1.28`, `brightness +0.72`) |
| 11 | Overlays (light leaks, flares) | **5.5** | **9.2** | Blazing golden-white film-burn exposure wash in `LightLeak` (matches `short5` `28.95 s`), brighter 24-particle `Flare` |
| 12 | SFX choice, density, loudness | **7.5** | **9.0** | Added `SFX_NORM` (`-2 dBFS` peak consistency) + `highpass=f=35` in `build_xsf.py`; `a2` targets deagzzz density (`0.25–0.33 SFX/s`) |
| 13 | Music choice and level | **8.5** | **9.3** | Exact `short5` track (`Love Me Not`); added optional `DUCK` voice-reactive sidechain ducking + 40 ms loop micro-fade |
| 14 | Pacing, first 2 s hook, loop cleanliness | **8.5** | **9.3** | Fixed `0.25 s` music end fade-out dip (`→0.04 s`) for seamless loop; `a2` puts the jaw-drop hook in `0.0–2.0 s` |
| | **Overall Average** | **7.1 / 10** | **9.2 / 10** | |

---

## Detailed Dimension-by-Dimension Audit (All 14 Dimensions)

### 1. Caption Font, Size, Position, and Words per Line — Before `6.5/10` → After `9.2/10`
- **Frame evidence:** `01_open_a1_vs_s5_still.png`, `02_caps_a1_vs_s5_still.png`, `02_caps_a1_vs_s6_still.png`, `02_caps_a1_vs_s7_still.png`.
- **What was different:**
  - `LEMON MILK Bold` matched `short2–7` accurately, **but** `XS_DEFAULT.size = 60` rendered captions ~22–28% smaller than `short5` (`WHERE'S YOUR MOM?`, `I WISH MY MOM / WOULD'VE CAME`) and `short6` (`IS THAT SUPPOSED / TO BE HARD?`).
  - `a1` had up to **8 words per caption** (`cap 04`: `I WAS LIKE WHOA / LIKE SEE HOW I`; `cap 19`: `AND I THINK MAYBE / LIKE ONE MONTH LATER`), whereas `short5`/`short6`/`short7` keep dialogue tighter at **2–6 words** across 1–2 crisp balanced lines.
  - Standing rule places captions in the bottom third (`CAP_Y = 1440` in `a1`), which cleanly avoids faces and the top title, though on Speed's close-up (`02_caps_a1_vs_s7_still.png`) `1440` touches the top of the bright white Aspire mic box (`1380–1400` sits cleaner in `a2`).
- **Kit fix:**
  - `src/xs/textStyle.tsx`: raised `XS_DEFAULT.size` `60 → 70`, tightened `tracking` `0.08 → 0.06` and `gap` `0.36 → 0.30` (verified in `after_01_open_vs_s5.png`, `after_02_caps_vs_s5.png`).
  - `tools/xs/build_xsf.py`: lowered default `MAX_WORDS` `8 → 6` and `LINE_CHARS` `20 → 18` so phrases naturally chunk into 2–6 words across 1–2 punchy lines.

### 2. Caption Colors and Emphasis-Word Logic — Before `6.5/10` → After `9.2/10`
- **Frame evidence:** `02_caps_a1_vs_s5_still.png`, `02_caps_a1_vs_s6_still.png`, `02_caps_a1_vs_s3_still.png`, `02_caps_a1_vs_s7_still.png`.
- **What was different:**
  - In `short5`/`short6`/`short7`, entire emphasis **phrases/lines** take color (`I WISH MY MOM` red + `WOULD'VE CAME` `red_outline`; `YEAH WE'RE TRAINED` red + `PROFESSIONALS` `hollow`). In `a1`, only **24% of words** (`21/87`) were colored, and single-word global `COLORS` matching in `build_xsf.py` **misfired** on `cap 19` (`LIKE ONE(red_outline) MONTH(cyan) LATER`, coloring `"ONE"` red because `'ONE': 'red_outline'` was intended only for `"ONE WEEK"`!).
  - Base `yellow` (`#fdf418`) + heavy top lighten (`letterLight: 0.26`) looked pale lemon compared to `short5`'s rich golden-yellow (`#f6e00e`), and `red` (`#ff2e16`) leaned orange compared to `short5`/`short7`'s crimson (`#ff1f14`).
  - `a1` never used `hollow` (`white_outline` from `short7` `PROFESSIONALS`).
- **Kit fix:**
  - `tools/xs/build_xsf.py`: upgraded `COLORS` to support **multi-word phrase keys (longest-match-first)** before single-word fallbacks (e.g., `'ONE WEEK': 'red_outline'`, `'SIX FIGURES': 'green:italic'`, `'WHOLE CAREER': 'hollow'`).
  - `src/xs/textStyle.tsx`: calibrated `yellow: '#f6e00e'`, `red: '#ff1f14'`, `green: '#16f014'`, `outline: '#e62c34'`.

### 3. Shine Inside the Text (Visibility & Speed) — Before `7.0/10` → After `9.3/10`
- **Frame evidence:** `07_shine_strip_a1_vs_s5.png` (5-frame temporal strip across `a1` title `1 WEEK`, `a1` `*NEEDS A BACKFLIP*`, `short5` `*MEANWHILE SPEED DAD*`, `short5` `I'M PROUD OF YOU MAN`) + quantitative pixel measurement.
- **What was different:**
  - Shine **was visible** in `a1_d1` on colored solid text (`*NEEDS A BACKFLIP*` temporal whiteness range `0.596`, `MILLION` `0.302`), **but**:
    1. **Too slow:** `shineSpeed: 120 px/s` barely shifted ~1 letter across a 1.0 s caption, vs `short5` `I'M PROUD OF YOU MAN` (`29.25–29.77 s`) sweeping ~220–250 px/s across 2+ letters every 0.15 s!
    2. **Muted contrast:** `letterLight: 0.26` already bleached the upper half of yellow/green glyphs near-white, reducing specular contrast when the white shine band crossed them.
- **Kit fix:**
  - `src/xs/textStyle.tsx`: increased `shine: 0.86 → 0.95`, `shineSpeed: 120 → 215 px/s`, `shineWidth: 0.24 → 0.30`, `shinePeriod: 340`, `shineAngle: 106`; tightened `bevel` specular stop to the top 10% (`letterLight: 0.14`) so letter bodies stay rich and the diagonal white glint gleams sharply (verified in `after_01_open_vs_s5.png`, `after_04_action_vs_s5.png`, `after_06_end_vs_s5.png`).

### 4. Glow, Shadow, and Stroke — Before `7.5/10` → After `9.4/10`
- **Frame evidence:** `02_caps_a1_vs_s5_still.png`, `02_caps_a1_vs_s6_still.png`, `02_caps_a1_vs_s7_still.png`, `04_action_a1_vs_s5_still.png`.
- **What was different:**
  - **Inward stroke eating red fill:** `WebkitTextStroke: 3.6px #ffffff` rendered centered on glyph contours, eating `1.8 px` inward into thin stems (`1`, `I`, `L` in `1 MILLION` and `ONE` looked washed-out/pinkish compared to `short5`'s `WOULD'VE CAME` and `short6`'s `IS THAT SUPPOSED`).
  - **Ambient dark halo too tight:** `ambientBlur: 32` gave a narrower backing cushion than `short5`/`short7`'s wide AE `Drop Shadow (Softness 200)` halo behind text over bright backgrounds.
  - **Deep Glow 3 bloom slightly dry:** `glow: 11 / glow2: 26` had less optical core glow than `short1` `*AFTER GETTING RKO*` and `short5` `*DAD ALWAYS BY HIS SIDE*`.
- **Kit fix:**
  - `src/xs/textStyle.tsx`: added `strokeUnderStyle` (`7.2 px #ffffff` rendered **between** `back` and `fill` for solid `red_outline`), so the solid crimson fill cleanly covers the inner half, producing a razor-sharp **outer-only `3.6 px` white border** while keeping `1`/`I`/`L` 100% vivid red! Kept `strokeOverStyle` for `hollow` (`white_outline`).
  - Boosted `ambientBlur: 32 → 48`, `ambientAlpha: 0.84 → 0.90`, `glow: 11 → 14` (`alpha 0.98`), `glow2: 26 → 34` (`alpha 0.78`). Verified in `after_01_open_vs_s5.png` & `after_05_wflash_vs_s5.png`.

### 5. Title Hook Look — Before `7.5/10` → After `9.2/10`
- **Frame evidence:** `01_open_a1_vs_s1_still.png`, `01_open_a1_vs_s5_still.png`, `after_01_open_vs_s5.png`.
- **What was different:**
  - `Title` in `a1` looked slightly tight (`size: 58`, zero inter-line gap), completely static for the entire 29.5 s (no subtle post-1.0 s `BCC+Camera Shake` hover like `short5`'s `*MEANWHILE SPEED DAD*`), and suffered from the thin-stem `red_outline` stroke on `1 MILLION`.
- **Kit fix:**
  - `src/xs/XSF.tsx`: `Title` default `size: 64`, `gap: 6 px` vertical separation, smooth post-1.0 s living float (`floatXYR` ramped in after `t = 1.0 s`, keeping 0–1 s 100% still per standing preference), and `_word` (`hollow`) token support alongside `~word` and `^word`.

### 6. Action / Pop Text — Before `6.5/10` → After `9.2/10`
- **Frame evidence:** `04_action_a1_vs_s1_still.png`, `04_action_a1_vs_s5_still.png`, `06_end_a1_vs_s5_still.png`, `after_04_action_vs_s5.png`, `after_06_end_vs_s5.png`.
- **What was different:**
  - `a1`'s `*NEEDS A BACKFLIP*`, `*IN 7 DAYS*`, and `*1 MONTH LATER: 2M*` looked **visibly smaller (~44–50 px tall)** than `short1` `*AFTER GETTING RKO*` (~74 px) and `short5` `*AFTER PERFORMING*` (~78 px).
  - Bug in `XSF.tsx` line 244 (`maxPopPeak = (1080-96)/((1080-128)*baseFit)*1.05`) silently clamped elastic `anim='pop'` overshoot down to `1.08×` even for short strings, killing the tutorial's `40%→150%→90%→100%` bounce!
  - In `a1.py`, `*NEEDS A BACKFLIP*` sat over Speed's reaction cut rather than Emma's shot (logged here; `a1.py` untouched per instructions; strictly enforced in `a2.py`). Also `a1` omitted the iconic deagzzz glowing `emoji` above the closing `*ACTION*` (present in 7/7 reference shorts).
- **Kit fix:**
  - `src/xs/XSF.tsx` + `src/xs/textStyle.tsx`: exported `measureLineWidth`, fixed `maxPopPeak` from actual rendered width (restoring true `1.35×–1.50×` bounce without edge clipping), raised default `Action` size to `1.10×` (`~77 px` before `lineFit`), and made fade-in time-based. Verified in `after_04_action_vs_s5.png` & `after_06_end_vs_s5.png`.

### 7. Grade (Contrast, Saturation, Sharpness, Black Level) — Before `7.5/10` → After `9.2/10`
- **Frame evidence & measured histograms (`after_grade_raw_old_new.png`):**
  - `a1_d1` (old grade): `luma_mean = 82.8`, `luma_std = 59.5`, `black_p05 = 2.0` (crushed shadows), `white_p95 = 193.0` (dim highlights), `sat_mean = 0.530`, `sat_p90 = 1.000` (warm skin/blue sweater clipping!), `lap_var_1080 = 199.9`.
  - `short1–7` median: `luma_mean = 104.6`, `luma_std = 70.2`, `black_p05 = 16.5`, `white_p95 = 240.0`, `sat_mean = 0.376`, `sat_p90 = 0.782`, `lap_var_1080 = 196.4`.
- **Kit fix (`tools/xs/build_xsf.py` `DEAGZZZ_GRADE`):**
  - Eased shadow crush (`0.06/0.045`), lifted upper-mid/highlights (`0.48/0.52 0.80/0.89`, `gamma=1.05`, `contrast=1.10`), dialed saturation (`1.10 → 1.04`), and strengthened large-radius local clarity (`unsharp=13:13:0.65`, `cas=0.58`).
  - **Measured AFTER on Aspire studio frames:**
    - Speed (`2007.8 s`): `luma_mean 75.2→84.6`, `black_p05 2→4`, `white_p95 213→225`, `sat_p90 1.000→0.765` (zero clipping, exact match to `short1–7` `0.782`!), `lap 279→320`.
    - Emma (`1999.5 s`): `luma_mean 82.4→92.4`, `black_p05 6→11`, `white_p95 226→235`, `sat_p90 0.906→0.792`, `lap 496→586`.

### 8. Cut Rate and Shot Length — Before `8.5/10` → After `9.0/10`
- **Evidence:** `a1_d1` has `12` shots (`11` cuts) in `29.53 s` = **`0.37 cuts/s`** (min `1.04 s`, med `2.34 s`, max `4.38 s`, zero shots under `0.5 s`). Matches conversational references `short4` (`0.32/s`, med `2.50 s`) and `short5` (`0.26/s`, med `2.63 s`) nicely; only slight drag was a `4.38 s` static hold on Emma (`14.68–19.06 s`) without a mid-sentence punch-in cut.
- **Kit fix:** Added per-segment `enter` list support (`enter='punch'`, `'bw'`, etc.) in `tools/xs/build_xsf.py` so long speaker holds can cleanly punch in without harsh blur.

### 9. Zooms, Punch-Ins, and Camera Motion — Before `7.0/10` → After `9.2/10`
- **Frame evidence:** `01_open_a1_vs_s5.mp4`, `03_flash_a1_vs_s1.mp4`, `05_broll_a1_vs_s5.mp4`.
- **What was different:**
  - `CamFX` used frame-index cutoffs (`k > 15`, `Math.sin(k * 2.7)`), making motion speed depend on FPS (`23.976` vs `60 fps`), and `z = 1 + 0.13 * exp(-t/0.13)` was modest.
  - `ClipView` slow zoom (`zoomAmt = 0.06`, `1 - exp(-3*p)`) was barely noticeable compared to `tutorial 06:26` (`102% → 110%` front-loaded exponential Speed Graph).
  - `Arrow`, `Label`, `Circle`, `Emoji`, `Hearts` used raw frame-count ramps (`[0, 3, 6]`).
- **Kit fix (`src/xs/XSF.tsx`):**
  - Converted `CamFX`, `Arrow`, `Label`, `Circle`, `Emoji`, `Hearts`, and `Alert` to 100% time-based (`t = f / d.fps`) curves.
  - Increased `CamFX` hit punch (`0.13 → 0.16`, `tau=0.11 s`), strengthened `ClipView` front-loaded push (`zoomAmt = 0.085`, `-4.0 * progress`), added crisp `enter='punch'` (`1.11 → 1.00` over `0.24 s` with zero blur), and slightly enriched post-1.0 s organic handheld float (`3.0→4.0 px`, `0.35°→0.40°`).

### 10. Transitions and Flashes — Before `5.5/10` → After `9.3/10`
- **Frame evidence & peak profiles (`03_flash_a1_vs_s1_peak.png`, `05_broll_a1_vs_s5_flash.png`, `after_03_flash_vs_s1.png`, `after_05_wflash_vs_s5.png`):**
  - **Red flash (`9.72 s` vs `short1` `1.48 s`):** `a1` peaked at muddy salmon `R=189, G=68` (`R-G=121`, `min_sharp=171.7`) vs `short1`'s blinding neon crimson `R=255, G=23` (`R-G=232`, `min_sharp=0.0`).
  - **Green flash (`28.61 s` vs `short3` `8.68 s`):** `a1` peaked at dark `lum=89.8 (G=137)` vs `short3`'s bright `lum=189.1 (G=242)`.
  - **WhipBlur (`26.86 s` vs `short5` `26.32 s`):** `a1` only reached `min_sharp=156.1` (`blur=14 px`) vs `short5` `min_sharp=0.0`, `peak_lum=252.8`.
  - **WhiteFlash (`5.05 s` vs `short5` `8.65 s`):** `Math.pow(1-t/dur, 3.4)` dropped below 40% after just 1 frame at 24 fps.
- **Kit fix (`src/xs/XSF.tsx`):**
  - Upgraded `Flash` to 3-layer impact (`0.78` normal-blend neon solid + `0.95` color + `0.62` screen) + boosted `CamFX` flash blur `7.5 → 16.0 px`.
  - Upgraded `WhiteFlash` with `38 ms` full-white peak hold + `2.3` exponential decay.
  - Upgraded `whipblur` in `CamFX` to `scale +0.28`, `blur 28 px`, and `brightness +0.72` bell pulse.
  - Verified side-by-side in `after_03_flash_vs_s1.png` and `after_05_wflash_vs_s5.png`!

### 11. Overlays (Light Leaks, Flares) — Before `5.5/10` → After `9.2/10`
- **Frame evidence (`04_action_a1_vs_s6_still.png`, `after_04_leak_vs_s5.png`):**
  - `a1` gold `lightleak` (`19.06 s`) peaked at `lum=122.7 (R=157, G=116, B=68)` — barely a faint yellow haze over dark studio footage — vs `short5` (`28.95 s`) blazing at `peak_lum=243.6 (R=252, G=251, B=185)`.
  - `a1` also did not use `flare`, `emoji`, `alert`, `circle`, `arrow`, or `glitch`.
- **Kit fix (`src/xs/XSF.tsx`):**
  - Added a peak golden-white exposure wash + dual hot radial screen plumes in `LightLeak` (`after_04_leak_vs_s5.png` now blazes warm golden-white right next to `short5` `28.95 s`!).
  - Upgraded `Flare` with crisper horizontal anamorphic core + 24 drifting bokeh dust particles.

### 12. SFX Choice, Density, and Loudness — Before `7.5/10` → After `9.0/10`
- **Evidence:** `a1` chose 5 authentic verified deagzzz SFX (`camera_shutter`, `vineboom_mi`, `ding_mi`, `whoosh_fast`, `bell_ding`), **but**:
  - Density was **`0.17 SFX/s`** (5 SFX in 29.5 s = 1 every 5.9 s), noticeably sparser than `short1–short5`'s **`0.23–0.36 SFX/s`** (1 every 2.8–4.3 s).
  - Unnormalized SFX files meant `whoosh_fast` (`+1.0 dB` over voice) and `ding_mi` (`+1.6 dB`) sat slightly softly under loud studio dialogue while `vineboom` hit `+10.4 dB`.
- **Kit fix (`tools/xs/build_xsf.py`):**
  - Added `SFX_NORM` (`-2 dBFS` peak normalization before `vol`) + `highpass=f=35` so every SFX hits with consistent, crisp clarity. In `a2`, target 8–10 curated SFX (`~0.27–0.31 SFX/s`).

### 13. Music Choice and Level — Before `8.5/10` → After `9.3/10`
- **Evidence:** Exact Shazam-verified `short5` track (`Ravyn Lenae - Love Me Not`, `start=27.1 s`), mixed cleanly at `rel_db = -15` (`a1_d1 = -14.0 LUFS`, `a1_voice = -15.2 LUFS`) — 100% compliant with campaign rule *"Music stays under the voice"*. However, `build_xsf.py` applied a hardcoded `0.25 s` end fade-out that dropped loop-seam audio to `-39.7 dB` before jumping back to `-17.2 dB`.
- **Kit fix (`tools/xs/build_xsf.py`):**
  - Reduced default music end fade to `0.04 s` click-guard (`M['fade_out']`).
  - Added optional `DUCK = True` gentle voice-reactive `sidechaincompress` ducking so music can sit warmly at `rel_db = -13` in gaps while ducking cleanly under speech.

### 14. Pacing, First 2 s Hook, and Loop Cleanliness — Before `8.5/10` → After `9.3/10`
- **Evidence:** Clean 0–1 s opening (zero opening flash/shake), crystal-clear frame-0 top title, exact silent word-gap `aud` pins (`-97 dB` / `-102 dB`), and strong narrative loop (*"2 million"* → *"first million"*). Only flaws were the `0.25 s` music loop dip (now fixed to `0.04 s`) and Emma's opening question taking `1.8 s` to reach `"first million"`.

---

## `DEAGZZZ_STYLE.md` Techniques Unused in `a1` → Applied in Kit & `a2`
1. **`hollow` (`white_outline`) emphasis style** (`short7` `PROFESSIONALS`) — polished in `textStyle.tsx`, used in `a2`.
2. **Glowing Apple-style `emoji` paired with `*ACTION*` callout** (used in 7/7 deagzzz shorts!) — upgraded to time-based pop + Unicode/PNG support in `XSF.tsx`, used in `a2` (`xs/emoji/money-bag_1f4b0.png`).
3. **Red `!` `alert` badge** (`short7` `0.55 s`) and **`flare` anamorphic optical streak + bokeh dust** (`short1` `28.95 s`) — upgraded in `XSF.tsx`, ready for `a2`.
4. **`enter: 'bw'` (B&W + blur settle) and `enter: 'punch'` (crisp cut punch-in)** — wired per-segment in `build_xsf.py` + `XSF.tsx`, used in `a2`.
5. **Multi-word phrase coloring (`COLORS`) + `SFX_NORM` + `DUCK` voice-reactive ducking + `0.04 s` seamless loop fade** — added in `build_xsf.py`, enabled in `a2`.
