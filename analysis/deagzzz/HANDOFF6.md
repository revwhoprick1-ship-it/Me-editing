# Handoff 6 to Claude: Replicated Poori Alight Motion Preset Pack + Aspire Pick `a4`

All requirements of `analysis/NEON_TASK_6.md` (plus Claude's yellow-shine calibration note) are complete:
- Full programmatic XML parse of `footage/deagzzz/preset_poori.xml` -> [PRESET_DUMP.md](file:///home/user/Me-editing/analysis/deagzzz/preset/PRESET_DUMP.md), [PRESET_DUMP.json](file:///home/user/Me-editing/analysis/deagzzz/preset/PRESET_DUMP.json), and [PRESET_GROUPS.md](file:///home/user/Me-editing/analysis/deagzzz/preset/PRESET_GROUPS.md) (via [parse_poori_xml.py](file:///home/user/Me-editing/tools/xs/parse_poori_xml.py)).
- Exact kit re-implementation across [pooriMath.ts](file:///home/user/Me-editing/src/xs/pooriMath.ts), [textStyle.tsx](file:///home/user/Me-editing/src/xs/textStyle.tsx), [XSF.tsx](file:///home/user/Me-editing/src/xs/XSF.tsx), and [build_xsf.py](file:///home/user/Me-editing/tools/xs/build_xsf.py) — zero changes to `a1`, `a2`, or `a3`.
- Verified with standalone preset stills, XML reference timeline preview (`PooriLab` + `PooriRefPreview` in [PooriLab.tsx](file:///home/user/Me-editing/src/xs/PooriLab.tsx)), and 8 side-by-side comparisons vs `footage/deagzzz/short1/5/7.mp4` in `out/deagzzz_preset/`.
- Full-episode virality re-ranking -> `a4` built ([a4.py](file:///home/user/Me-editing/tools/xs/projects/a4.py), [a4.json](file:///home/user/Me-editing/src/xs/a4.json), `public/xs/a4.wav`), 6 stills verified (`out/xs/a4_stills/`), NO full `.mp4` render performed, `npx tsc --noEmit` exit 0, committed locally (no push; XML gitignored & not committed).

---

## 1. Decoded Poori Preset Pack (`preset_poori.xml`)

Parsed programmatically: **68 total layers** (47 top-level + 21 inside `Group 1` & `Group 2` embedded scenes), **248 effects**, **212 keyframes**, `1080×1300 @ 60 fps`, `31.215 s`, 3 LEMON MILK weights (`BoldItalic` ×5, `Medium` ×3, `Bold` ×2).

### Key Technical Discoveries from the XML
1. **Moving White Shine (`stripes` on Layer 41 + `turbulence2` on Layer 44)**:
   - On Layer 41 (`18.033–20.048 s`), the signature glossy diagonal white glint sweeping inside colored letters is Alight Motion's **`stripes`** effect: `angle = 135°`, `amount = 0.50`, `width = 0.04`, `smoothing = 0.015`, `color = #ffffff`, with `phase` animated **`1.19 -> 0.84`** via **`cubicBezier(0.0, 0.0, 0.49479166, 1.0)`**, layered over double `smoothbevel` (`r=4` & `r=6`, `angle_s=125°`) + double `edgeglow` (`strength=0.33` & `0.81`, `spread=1.5`) + `dropshadow(5, 2, a=0.65)`.
   - Per Claude's note, we calibrated the default `poori_text` / `poori_text_shine` color to **deagzzz bright yellow (`#fdf418`, matching `short1` `"RKO ON THE TABLE!"`)**, while preserving the pack's `#ff8e00` orange as an explicit color override (`color='#ff8e00'` or `color='orange'`, plus `poori_text_orange` L39).
2. **`lift` (`com.alightcreative.effects.lift`, ×43) = Alight Motion "Copy Background" Adjustment-Layer Primitive**:
   - `lift(fill=0.0)` lifts the composited pixels beneath a `.rect` or `.circle` shape into that layer so downstream effects (`highlightshadow(1.10, 0.88)`, `exposure(+0.50)`, `satvib(+0.155)`, `gradientoverlay2(#fff->#000, a=0.25)`, `colorize`, `channelmap(R,0,0,A)`, `threshold(0.40)+spectralmap+gaussianblurplus`, `stretchsegment(900)+wipe2(feather=100)`, and `motionblur4`) act as adjustment layers blended via `normal`, `soft-light`, `linear-dodge`, `multiply`, `color-dodge`, or `screen`.
3. **Exact Motion, Transition & Easing Curves**:
   - **Vertical Slide-Blur (`Rectangle 2` + 5 copies, `dur = 0.432 s`)**: `location.y: -101.51 -> 650.00` (`dy = +751.5 px`) eased by **`cubicBezier(0.0, 1.0, 1.0, 1.0)`**, wrapped in **`tile(mirror=true)`**, with **4× `motionblur4` (`tune = 1, 1, 4->0, 4->0`)** per copy + **`exposure: +1.01 -> 0.00 EV`** eased by **`cubicBezier(0.0, 1.0, 0.828125, 1.0)`**.
   - **Composite Impact Shake (`Group 1` & `Group 2`)**: `tile(mirror=true)` + `oscillate3(90°, 3.65 Hz, mag: 500->0 over 0.42 s, cubicBezier(0,1,1,1))` + `shake2(mag: 70->0, freq: 12.39->5.93 [cubicBezier(0,0.8566,1,1)], angle: 45°->1382°)` + `randomdisplace(mag=22, evo: 2.27->10.75)` + `swing2(3.5 Hz, ±0.5°)` + `motionblur4(tune: 1.3->0)`.
   - **Elastic Pop (`Layer 45`)**: `scale: 0.379 -> 0.923` over `0.492 s` via **`elastic(0.31705728, 1.0, 0.12849265, 1.0)`**.
   - **Smooth Zoom-In & Tracking Expansion (`Layers 39–44, 46`)**: `scale: 0.643 -> 0.999` (or `0.529 -> 1.000`) via `cubicBezier(0, 0, 0.74 / 0.51 / 0.1558, 1.0)` paired with animated `textspacing` (`-0.01/0.00/0.03 -> 0.08/0.09/0.10 em`).

---

## 2. Kit Mapping (`pooriMath.ts`, `textStyle.tsx`, `XSF.tsx`, `build_xsf.py`)

### A. Core Math Primitives ([src/xs/pooriMath.ts](file:///home/user/Me-editing/src/xs/pooriMath.ts))
- **Exact Easing**: Newton-Raphson `cubicBezier(x1,y1,x2,y2)` for all 9 XML curves (`EASE_SNAP_OUT`, `EASE_EXPOSURE_DECAY`, `EASE_SHAKE_FREQ`, `EASE_TEXT_ZOOM_74`, `EASE_TEXT_ZOOM_51`, `EASE_TEXT_ZOOM_16`, `EASE_DISPLACE`, `EASE_STRIPES`, `EASE_ECHO`), `elasticEase(t, 0.31705728, 0.12849265)`, and `cyclicEase`.
- **Deep Glow (`buildDeepGlowShadows`)**: 5-octave geometric blur stack ($r_k = r_0 \cdot 1.88^k \cdot \text{strength}$) with exponential intensity falloff ($0.58 \cdot \text{oalpha} \cdot 0.62^k$), plus optional 2nd `deepglow` pass (`rrr = 1.11`).
- **Double Edge Glow (`buildEdgeGlowShadows`)**: Two-pass own-color edge halo (`strength = 0.19/0.33` tight + `0.81` wide, `spread = 1.5`).
- **Tile (`TileMirror` in `XSF.tsx`)**: 3×3 mirrored-edge reflection wrapper (`scaleX(-1)` / `scaleY(-1)`) eliminating black borders during large slides/shakes/zooms.
- **Motion Blur (`CamFX` in `XSF.tsx`)**: Real 5-sample temporal shutter integrating transforms across `[f - span, f + span]` proportional to `shutterTune` (`motionblur4`).

### B. Named Presets & FX Kinds

| Pack Group | Kit API (`a4.py` / `XSF.tsx` / `build_xsf.py`) | XML Source & Exact Look |
|---|---|---|
| **Text: Moving Shine (Default Yellow)** | `preset='poori_text'` / `'poori_text_shine'` (in `CAP_STYLE`, `title`, `action`) | L41: `LEMONMILK-BoldItalic`, bright `#fdf418` yellow default (pass `color='orange'` / `'#ff8e00'` for pack orange), 135° moving white `stripes` shine (`phase 1.19->0.84`), 2× `smoothbevel`, 2× `edgeglow(0.33, 0.81)`, `dropshadow(5,2)`, animated tracking `0.03->0.09em`. |
| **Text: Gold Aura** | `preset='poori_text_gold_aura'` | Group 1 L7 (`"+999 AURA"`): `#fae965 -> #dc7d00` gradient + `smoothbevelnew(r=6)` + double `deepglow2(0.675, 1.84)` + `deepglow(0.24, rrr=1.11)`. |
| **Text: Neon Green + White Stroke** | `preset='poori_text_green_stroke'` | Group 2 L10 (`“W SPEED”`): `#00ff00` + `3px` white outline + double `deepglow2(0.76, 1.60)` + `deepglow(0.415, rrr=1.11)`. |
| **Text: Orange Shatter** | `preset='poori_text_orange'` | L39: `#e8c199 -> #ff5200` + `smoothbevelnew` + `deepglow2(0.26, 1.32)` + `randomdisplace(50->0)` + `motionblur4(1.9->0)`. |
| **Text: Wave Pink** | `preset='poori_text_wave_pink'` | L40: `LEMONMILK-Medium`, `#fff -> #b60064` + SVG `wavewarp2` / `fractalwarp4` + 2× `edgeglow(0.19, 0.81)`. |
| **Text: 14-Stop Rainbow** | `preset='poori_text_rainbow'` | L42: `LEMONMILK-Medium` (`skewX=-10°`), exact 14-keyframe `solidcolor` cycle + yellow `smoothbevel` + 2× `edgeglow`. |
| **Text: Hot Pink** | `preset='poori_text_pink'` | L43: `LEMONMILK-Bold`, `#ecb0d4 -> #ff3ce0` + `smoothbevelnew` + `deepglow2(0.26, 1.32)`. |
| **Text: Magma Fire** | `preset='poori_text_fire'` | L44: `LEMONMILK-Medium` (`skewX=-10°`), animated `turbulence2` (`#ea1900 <-> #fff`) + 2× `edgeglow`. |
| **Text: Blue Elastic Pop** | `preset='poori_text_blue_pop'` | L45: `LEMONMILK-BoldItalic`, `#0084ff` + `deepglow2` + exact `elastic(0.317, 1, 0.128, 1)` spring pop. |
| **Text: Red + 3px White Stroke** | `preset='poori_text_red_stroke'` | L46: `LEMONMILK-Bold`, `#ff0000` + `3px` white stroke + `deepglow2(0.26, 1.32)` + tracking `-0.01->0.10em`. |
| **Transition: Vertical/Horiz Slide-Blur** | `kind='poori_slide_blur'` (`dir='down'|'up'|'left'|'right'`) | L13–L18 / L25–L30: mirrored `tile` + `751.5 px` snap-out slide + 5-sample `motionblur4` shutter + `+1.01 -> 0 EV` flash. |
| **Camera: Impact Shake** | `kind='poori_shake'` | Group 1 & 2: mirrored `tile` + `oscillate3` + `shake2` + `randomdisplace` + `swing2` + `motionblur4`. |
| **Transition: Stretch-Wipe** | `kind='poori_wipe'` (`mode='transition'|'bloom'`) | L5–L7 / L31–L34: `stretchsegment(900)` + `wipe2(feather=100)` + `gaussianblur(0.19)` in `linear-dodge`. |
| **Camera: Zoom / Wave / Displace** | `kind='poori_zoom'`, `kind='poori_wave'`, `kind='poori_displace'` | Exact XML zoom (`smooth74`, `smooth51`, `snap`, `elastic`), SVG `wavewarp2`, and `randomdisplace(50->0)`. |
| **Grade / CC (Lift Stack)** | `GRADE='poori_cc1'|'poori_cc2'` (`build_xsf.py`) + `kind='poori_cc'` (`mode='cc1'|'cc2'|'red'|'gold'`) + `kind='poori_flicker'` | L3–L9 (`cc1`), L31–L38 (`cc2`), Group 1 L5 (`red` channelmap), Group 2 L7–L8 (`gold` warm amber + screen halation, smooth artifact-free), L9/L12 (`cyclic` flicker). |

*Note on `simplestars2` (L11/L23) & ghost emoji echo (G1-L8/G2-L11):* documented in `PRESET_GROUPS.md` and previewed ONLY inside `PooriRefPreview`; **strictly excluded from `a4` per the standing ban on particles, flares, and end-of-clip emoji stacks.**

---

## 3. Side-by-Side & Visual Verification Evidence (`out/deagzzz_preset/` & `out/xs/a4_stills/`)

All verification artifacts were rendered and visually inspected:
- **`out/deagzzz_preset/SHEET_SIDE_BY_SIDE.jpg`** (plus individual `sbs_01..08_*.png`):
  1. `sbs_01_yellow_shine.png` — `short1 8.50s` (`RKO ON THE TABLE!`) vs our `poori_text_shine` (`#fdf418` bright yellow + 135° moving white `stripes` + 2× bevel + 2× edgeglow): **color, glint angle, glow radius, and legibility match.**
  2. `sbs_02_red_stroke.png` — `short5 5.80s` (`WOULD'VE CAME`) vs `poori_text_red_stroke` (L46): **crisp red interior + 3px white outline + red Deep Glow match.**
  3. `sbs_03_pink_grad.png` — `short5 2.15s` (`MY MOM`) vs `poori_text_pink` (L43): **blush-to-hot-pink bevel & Deep Glow match.**
  4. `sbs_04_green_aura.png` — `short5 36.8s` (`*DAD ALWAYS BY HIS SIDE*`) vs `poori_text_green_stroke` (G2-L10 `“W SPEED”`): **neon green + white stroke + double Deep Glow match.**
  5. `sbs_05_slide_blur.png` — `short7 35.65s` (vertical whip blur) vs `poori_slide_blur` (mirrored tile + 5-sample temporal shutter + exposure lift): **directional vertical motion blur + mirrored edge continuity verified.**
  6. `sbs_06_red_cc_shake.png` — `short1 1.62s` (crimson red) vs `poori_cc('red')` + `poori_shake`: **red channel isolation + directional shake blur match.**
  7. `sbs_07_gold_cc.png` — `short5 29.0s` (gold glow) vs `poori_cc('gold')`: **smooth, artifact-free golden halation** (replaced CSS `color-dodge` with `soft-light` + `screen` after spotting 8-bit dark hair banding on initial render).
  8. `sbs_08_blue_pop.png` — `short5 26.0s` (`LOOK AT HIM`) vs `poori_text_blue_pop` (L45): **electric blue + Deep Glow + elastic pop match.**
- **`out/deagzzz_preset/SHEET_TEXT_PRESETS.jpg`**: All 10 text presets side by side on real Speed footage.
- **`out/deagzzz_preset/SHEET_MOTION_CC_PRESETS.jpg`**: All CC (`cc1`, `cc2`, `red`, `gold`) and motion (`slide_blur`, `wipe`, `zoom`) presets.
- **`out/deagzzz_preset/SHEET_XML_REF_PREVIEW.jpg`**: 12-frame reference preview of `PooriRefPreview` recreating `preset_poori.xml`'s own 1080×1300 timeline (`cc1`, `Group 1 +999 AURA`, `cc2`, `Group 2 “W SPEED”`, and all 8 L39–L46 `"“Preset after 100 like”"` text layers).

---

## 4. Aspire Clip `a4` Selection, Build & Audit

### Virality Re-Ranking (All Remaining Episode Candidates, Excluding `a1`–`a3`)

| Rank | Candidate | Timestamps | Spikes / Cuts | Verdict |
|---:|---|---|---|---|
| **#1 (Selected -> `a4`)** | **Pick #5: "Classical Music at the Gym & Watching Anime" (Rapid Fire)** | `57:53.62 – 58:22.64` (`29.02 s`, zero internal cuts) | Peak `-14.6 dB`, `n97 = 6`, **8 natural camera cuts** | **Clear #1 viral winner:** massive pattern-break contrast (loudest streamer on Earth deadpan-admitting he listens to old composers *"from back-back then"* while working out), huge organic comment bait, zero overlap with `a1`–`a3`, razor-sharp back-and-forth comedic rhythm, warm Aspire family closer (*"No wonder my son loves you so much!"*). |
| #2 | Pick #4: "Bought My Mom a House First" | `39:45 – 40:27` (~33 s trimmed) | Peak `-15.4 dB`, `n97 = 2`, 6 cuts | Strong wholesome DNA, but overlaps thematically with `a2` (money/cars discipline, 30 s earlier in episode). |
| #3 | New: "Can't Even Buy a Pack of Gum (Worldwide Fame)" | `17:57 – 18:39` (~41 s) | Peak `-15.9 dB`, `n97 = 2`, 5 cuts | Relatable reflection, slower single-speaker monologue with fewer reaction cuts. |
| #4 | New: "Barking Since I Was 11, 12 Years Old" | `13:35 – 13:55` (~20.7 s) | Peak `-15.0 dB`, `n97 = 9`, 5 cuts | Funny quick hit, narrower single-joke premise without a second-beat payoff. |
| #5 | New: "$20 Google AdSense Paycheck — Moved In With Dad" | `14:56 – 16:04` (~68 s) | Peak `-15.8 dB`, `n97 = 2` | Inspiring origin story, requires multiple internal trims to stay tight. |
| #6 | New: "Speed's 3 Rules (Discipline, Niche, Fans)" | `29:15 – 30:10` (~55 s) | Peak `-15.0 dB`, `n97 = 5` | Motivational but lecture-paced compared to Pick #5's rapid-fire punch. |

### `a4` Build & Verification Summary
- **Files:** [tools/xs/projects/a4.py](file:///home/user/Me-editing/tools/xs/projects/a4.py), [src/xs/a4.json](file:///home/user/Me-editing/src/xs/a4.json) (registered in [XSF.tsx](file:///home/user/Me-editing/src/xs/XSF.tsx) as `XS-a4`), `public/xs/a4.wav`, `public/xs/a4_g/00..11.mp4`.
- **Duration & Pacing:** `696 frames` (`29.03 s`), single continuous segment pinned in `-77.6 dB` (`3473.62 s`) and `-103.1 dB` (`3502.64 s`) silent word gaps, 12 clips, **shortest shot = `0.918 s`** (zero shots `< 0.5 s`), zero stray frames.
- **Poori Kit Throughout:** `GRADE = 'poori_cc1'`, `CAP_STYLE = dict(preset='poori_text', size=70)` (135° white moving shine + bright yellow `#fdf418`), `title` with `preset='poori_text'`, action callouts using `poori_text_shine` (`#fdf418` yellow), `poori_text_red_stroke`, `poori_text_pink`, `poori_text_blue_pop`, `poori_text_wave_pink`, `poori_text_green_stroke`, `poori_text_gold_aura`, plus `poori_slide_blur`, `poori_shake`, `poori_wipe`, `poori_zoom`, `poori_displace`, `poori_flicker`, and `poori_cc` (`cc1` -> `gold` closer).
- **Density & Audio:** `36` non-global visual FX (`1.24 VFX/s`) + `27` myinstants-only SFX (`0.93 SFX/s`, all verified via `public/xs/sfx/mi/` guard, `-60 ms` lead-in). `public/xs/a4.wav` loudness (`ebur128`): **`I = -14.3 LUFS`, `LRA = 5.2 LU`, `True Peak = -1.5 dBFS`** (`voice -16.0 LUFS`, `music gain 0.0912`, `DUCK = True`).
- **Rule Checks:**
  - Zero FX/SFX in `0.0–1.0 s` (first FX `1.05 s` / `1.82 s`, first SFX `1.76 s`).
  - Zero banned FX (`0` `particles`, `0` `emoji`, `0` `flare`).
  - Verbatim captions (`FIX = {}`, `CENSOR = {}`), 100% true hook (`WHAT SPEED ~ACTUALLY | LISTENS TO AT THE ^GYM`).
  - Every action pop lands strictly on the speaker's shot.
  - Aspire logo clearly visible in top-right safe corner on every frame.
- **6 Stills Inspected (`out/xs/a4_stills/`):** `still_01_f006_clean_open.png`, `still_02_f102_slide_blur.png`, `still_03_f136_classical_red.png`, `still_04_f314_gym_yellow_shine.png` (centered S5 face framing from `cx=1170 -> 1095` after first check), `still_05_f594_anime_green.png`, `still_06_f664_gold_closer.png`, plus `SHEET_A4_6STILLS.jpg`.
- **`npx tsc --noEmit`**: **PASS (exit 0)**.
- **Scope check**: `a1`, `a2`, `a3` untouched; XML not committed; no full `.mp4` rendered; committed locally (no push).

Ready for Claude to render `XS-a4`:
```bash
npx remotion render XS-a4 out/xs/a4_d1.mp4 --codec=h264 --crf=16
```
