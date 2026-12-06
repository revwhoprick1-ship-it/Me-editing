# Poori Alight Motion Preset Pack — Decoded Preset Groups & Math Specification

Source: `footage/deagzzz/preset_poori.xml` (*"IshowSpeed Edits Full Pack - By poori am"*, `1080×1300`, `60 fps`, `31.215 s`, 68 total layers, 248 effects, 212 keyframes). Full layer-by-layer raw dump: [PRESET_DUMP.md](file:///home/user/Me-editing/analysis/deagzzz/preset/PRESET_DUMP.md) and [PRESET_DUMP.json](file:///home/user/Me-editing/analysis/deagzzz/preset/PRESET_DUMP.json).

---

## 1. Alight Motion Core Effect Math (Exact Equations)

Before grouping layers, here is the exact underlying math of Alight Motion's key primitives used across the pack:

1. **`com.alightcreative.effects.lift` ("Copy Background" / Adjustment Layer Primitive)**
   - In Alight Motion, `lift` with `fill = 0.0` copies the composited pixels beneath the shape layer into the shape layer's buffer (replacing 100% of the shape's fill color when `fill = 0.0`), turning a `.rect` or `.circle` shape into an adjustment layer.
   - All subsequent effects on that layer (`exposure`, `highlightshadow`, `gradientoverlay2`, `satvib`, `colorize`, `channelmap`, `threshold`, `motionblur4`, `stretchsegment`, `wipe2`, etc.) operate on those lifted pixels, and the resulting layer is then composited back onto the stack with its `blending` mode (`normal`, `soft-light`, `linear-dodge`, `multiply`, `color-dodge`, `screen`) and `opacity`.
   - When combined with brightness/contrast/exposure/highlightshadow adjustments (`cc1`, `cc2`), the net lift/exposure curve is:
     - `exposure`: $C' = \mathrm{clamp}((C \cdot 2^{\text{exposure}} + \text{offset})^{1/\gamma}, 0, 1)$
     - `highlightshadow`: lifts highlights by factor `highlights` (`1.10`) above mid-luma and scales shadows by `shadows` (`0.88`) below mid-luma.
     - `satvib`: boosts HSL saturation by `+saturation` (`+0.155` -> `1.155×`) and vibrance `vib` (`1.0`).
2. **`com.alightcreative.effects.deepglow2` & `com.alightcreative.effects.deepglow` (Deep Glow)**
   - Multi-octave stacked Gaussian blur with exponential intensity falloff:
     - Extract pixels passing `smoothstep(lowThreshold - feather, lowThreshold + feather, luma)` (pack default: `lowThreshold = 0.10`, `highThreshold = 1.0`, `feather = 0.30`).
     - Compute $K$ geometric blur octaves with radii $r_k = r_0 \cdot 2^k \cdot \text{strength}$ ($k = 0..4$) and falloff weights $w_k \propto \text{oalpha} \cdot \gamma^k$ (for `deepglow`, `rrr = 1.11` sets radius ratio/spread; for `deepglow2`, `strength = 0.26..0.97`, `oalpha = 0.68..1.84`, `bmode = 2` = Screen/Linear-Dodge additive composite).
     - Composite back over original layer (`bmode = 2`, `calpha = 1.0`).
3. **`com.alightcreative.effects.edgeglow` (Double-Stacked Edge Glow)**
   - Detects edges via alpha/luma gradient (`smoothing = 10`, `threshold = 0`, `spread = 1.5`), blurs outward by `strength` (`0.19` or `0.33` tight pass, then `0.81` wide pass). With `blend = 0.0`, glow inherits the glyph's own color (only tinting toward `fillColor=#0088ff` when `blend > 0`).
4. **`com.alightcreative.internal.smoothbevel` / `smoothbevelnew` (Smooth Bevel)**
   - Computes an interior normal field by blurring the alpha matte with `radius` (`2..6 px`), then evaluates Phong diffuse (`angle_d`, `color_d`, `intensity_d`) + specular (`angle_s`, `elevation_s = 2.2..3.1`, `spec = 35..50`, `color_s`) lighting strictly inside the glyph alpha — creating the crisp glossy top-left specular rim on colored letters.
5. **`com.alightcreative.effects.stripes` (Moving White Shine — THE Exact Shine Mechanism)**
   - On Layer 41 (`18.033–20.048 s`), a diagonal white specular streak (`color = #ffffff`, `angle = 135°`, `amount = 0.50`, `width = 0.04`, `smoothing = 0.015`, `punchout = false`, `screenSpace = false`) sweeps across the text interior as `phase` animates from `1.19 -> 0.84` with easing `cubicBezier(0.0, 0.0, 0.49479166, 1.0)`.
   - In addition, Layer 44 (`24.683–26.849 s`) uses `turbulence2` (`#ea1900` <-> `#ffffff`, `scale = 2.42`, `intensity = 1.01`, `evolution: 1.17 -> 4.49`) for flowing white-hot highlights inside red text.
6. **`com.alightcreative.effects.tile` (Mirror-Edge Tiles)**
   - Repeats texture outside `[0, 1] × [0, 1]` UV bounds with `mirror = true` (ping-pong reflection: $u' = 1 - |((u \bmod 2) + 2) \bmod 2 - 1|$), preventing black borders during large vertical slides (`-101.5 -> 650 px`) or heavy camera shakes (`oscillate3` 500 px / `shake2` 70 px).
7. **`com.alightcreative.effects.motionblur4` (Multi-Sample Directional Shutter Blur)**
   - Averages $N$ temporal sub-samples across the shutter window $[t - \Delta t \cdot \text{tune}/2,\; t + \Delta t \cdot \text{tune}/2]$ using layer position (`usePos`), scale (`useScale`), and rotation (`useAngle`) velocity vectors.
   - In Layers 13–18 & 25–30, 4× `motionblur4` effects (`tune = 1, 1, 4->0, 4->0`) are stacked across 6 copies during the `0.432 s` vertical slide (`dy = +751.5 px` with `cubicBezier(0.0, 1.0, 1.0, 1.0)`), producing a dramatic multi-sample directional motion streak at $t = 0$ that snaps crisp by $t = 0.432\text{ s}$.
8. **Easing Curves (exact XML curves)**
   - **Snap-Out / Exponential Decel (`cubicBezier(0.0, 1.0, 1.0, 1.0)`)**: Used on `poori_slide_blur` location, `oscillate3.mag`, `shake2.mag`, `shake2.angle`. Instant velocity impulse at $t = 0$, asymptotic settle to target.
   - **Fast Exposure Decay (`cubicBezier(0.0, 1.0, 0.828125, 1.0)`)**: Used on `Rectangle 2` exposure (`+1.01 -> 0.00`).
   - **Smooth Ease-Out Zoom (`cubicBezier(0.0, 0.0, 0.74, 1.0)`, `0.51`, `0.1558`)**: Used on text scale-ins (`0.643 -> 0.999` or `0.529 -> 1.000`).
   - **Elastic Spring (`elastic(0.31705728, 1.0, 0.12849265, 1.0)`)**: Used on Layer 45 blue text pop (`0.379 -> 0.923` over `0.492 s`).
   - **Cyclic Pulse (`cyclic(0.06696429, 1.0, 0.5, 0.0, 0.0)` and `cyclic(0.050037216, 0.0, 0.5, 0.0, 0.0)`)**: Used on exposure flicker layers (`-0.13 <-> +0.14` and `+0.14 <-> -0.18`).

---

## 2. Preset Groups in the Pack

### A. Color Correction / Quality Presets ("CC")

| Preset ID | Pack Layers & Time | Effect Stack | On-Screen Visual Effect | Kit Mapping |
|---|---|---|---|---|
| **`poori_cc1`** | L3–L9 (`0.000–3.882 s`, `cc1 - poori am`) | `gradientoverlay2(#fff->#000, a=0.25, blend=1)` + `highlightshadow(1.10, 0.88)` + center `.circle` `gaussianblur(2.0)` `exposure(+0.50)` + 3× `linear-dodge` edge `stretchsegment(900)+wipe2(feather=100)+gblur(0.19)` + `soft-light` `satvib(+0.155)` + cyclic `exposure(-0.13..+0.14)` | Bright crisp subject-centered spotlight (+0.5 EV), punched highlights/deeper shadows, subtle luminous edge glow streaks, rich soft-light saturation, gentle breathing exposure. | `GRADE='poori_cc1'` (`build_xsf.py`) + `kind='poori_cc'` (`mode='cc1'`) in `XSF.tsx` |
| **`poori_cc2`** | L31–L38 (`5.650–9.532 s`, `cc2 - poori am`) | `poori_cc1` base + `multiply(opacity=0.352)` `colorize(-177.5°, sat=0.699)` + `soft-light` `colorize(-123.2°, sat=0.417)` + `satvib(+0.155)` | Dramatic cool cyan-teal cinematic grade with deep shadowed edges, luminous center face highlight, and feathered additive edge bloom. | `GRADE='poori_cc2'` (`build_xsf.py`) + `kind='poori_cc'` (`mode='cc2'`) in `XSF.tsx` |
| **`poori_cc_red`** | Group 1 child L1–L5 (`3.883–5.632 s`) | `gradientoverlay2(a=0.317)` + `highlightshadow(1.10, 0.88)` + `soft-light` `colorize(75.8°, 0.256)` + center `.circle` `exposure(+0.17, gamma=0.81)` + `linear-dodge` edge streak + **`channelmap(R=R, G=0, B=0, A=A)`** | Pure crimson-red monochromatic "AURA" dramatic freeze-frame grade (`short1` 1.5s, `short7` 27.5s). | `kind='poori_cc'` (`mode='red'`) in `XSF.tsx` |
| **`poori_cc_gold`** | Group 2 child L1–L8 (`9.533–11.549 s`) | `cc2` base + `soft-light` `colorize(88.1°, 0.913)` + `color-dodge(0.496)` `#ffa900` + `screen(0.498)` `threshold(0.40) -> spectralmap(#000/#874e00/#884f00) -> gaussianblurplus(2.0)` | Dreamy golden halation & warm amber aura bloom (`short5` 28.95s, 36.0s). | `kind='poori_cc'` (`mode='gold'`) in `XSF.tsx` |

### B. Transitions, Shakes & Motion Effects

| Preset ID | Pack Layers & Time | Exact Keyframes & Curves | On-Screen Visual Effect | Kit Mapping |
|---|---|---|---|---|
| **`poori_slide_blur`** | L13–L18 (`3.883–4.315 s`) & L25–L30 (`9.533–9.965 s`), `dur=0.432 s` | `location.y`: `-101.5 -> 650` (`cubicBezier(0, 1, 1, 1)`), `tile(mirror=true)`, 6× layers × 4× `motionblur4(tune=1,1,4->0,4->0)`, `exposure`: `+1.01 -> 0.00` (`cubicBezier(0, 1, 0.828, 1)`) | Signature vertical whip-slide cut with mirrored edges, multi-sample directional motion blur streak, and decaying +1.01 EV flash (`short7` 35.5s, `short5` 26.0s). | `kind='poori_slide_blur'` in `XSF.tsx` (also supports horizontal/vertical angle) |
| **`poori_shake`** | `Group 1` (`3.883–5.633 s`) & `Group 2` (`9.533–11.549 s`) | `tile(mirror=true)` + `oscillate3(90°, 3.65 Hz, mag: 500->0, 0.42s, cubicBezier(0,1,1,1))` + `shake2(mag: 70->0, freq: 12.39->5.93, angle: 45°->1382°, 0.75s)` + `randomdisplace(mag=22, evo: 2.27->10.75)` + `swing2(3.5 Hz, ±0.5°)` + `motionblur4(1.3->0)` | Heavy beat-drop vertical bounce + decaying omnidirectional micro-shake + continuous handheld jitter + subtle pendulum sway + shutter blur, with mirror-tiled edges. | `kind='poori_shake'` in `XSF.tsx` (multi-sample shutter + mirror-tile `CamFX`) |
| **`poori_wipe`** | L5–L7, L31–L32, L34, G1-L4, G2-L3–L4 | `stretchsegment(angle=0°, stretch=900, smooth=1.0)` + `wipe2(start=1.0, end=0.578, feather=100)` + `gaussianblur(0.19)` in `linear-dodge` | Feathered directional stretch-wipe light streak / transition bloom across frame edges (can also animate wipe `end: 0 -> 1` as a cut transition). | `kind='poori_wipe'` in `XSF.tsx` |
| **`poori_flicker`** | L9, L12, L24, L38 | `lift(0)` + `exposure` oscillating `-0.13..+0.14` or `+0.14..-0.18` (`cyclic` easing) | Subtle rhythmic exposure pulse / cinema gate flicker. | `kind='poori_flicker'` in `XSF.tsx` |
| **`poori_echo`** | G1-L8 (`0.632 s`) & G2-L11 (`0.483 s`) | `scale: 1× -> 5.8×..6.25×` (`cubicBezier(0, 0, 0.37, 1)`), `opacity: 1 -> 0`, `deepglow2(0.97, oalpha=0.68)` | Expanding ghost shockwave pulse (`short7` 36s, `ref_fx` 745f). | `echo=true` / `kind='poori_echo'` (note: no end-of-clip emoji stacks in `a4`) |
| **`poori_stars`** *(preview only — banned in Aspire clips)* | L11 (`3.883–5.632 s`), L23 (`9.533–11.549 s`) | `simplestars2(starCount=23, scale=0.42, starSize=0.078, y: 171->400, blend=Add)` | Rising white bokeh starfield. **Banned in `a4` per standing rules; documented & rendered only in standalone preset showcase.** | Reference-only preview component |

### C. Text Style Presets (All 10 Text Layers in Pack)

| Preset Name (`preset=`) | XML Layer | Font & Tracking | Fill / Gradient / Stroke | Effects & Animation Curve | Visual Signature |
|---|---|---|---|---|---|
| **`poori_text_gold_aura`** | G1 L7 (`"+999 AURA"`) | `LEMONMILK-BoldItalic`, `0.04em` | `#ff4444` + `gradientoverlay2(#fae965 -> #dc7d00, a=0.75)` | `smoothbevelnew(r=6, 45°)` + `dropshadow(2.6,4.5, a=1.21)` + `layerShadow(70)` + `deepglow2(0.675, 1.84)` + `deepglow(0.24, rrr=1.11)` | Intense golden-yellow beveled aura title with double Deep Glow |
| **`poori_text_green_stroke`** | G2 L10 (`“W SPEED”`) | `LEMONMILK-BoldItalic`, `0.04em` | `#00ff00` + **White `3px` centered stroke** | `dropshadow(2,5, a=1.15)` + `deepglow2(0.76, 1.60)` + `deepglow(0.415, rrr=1.11)` | Neon green + crisp 3px white outline + double green Deep Glow |
| **`poori_text_orange`** | L39 (`13.85–15.87 s`) | `LEMONMILK-BoldItalic`, `0.09em` | `gradientoverlay2(#c79d74 -> #ff5200, off=41,-68, sc=0.66)` | `smoothbevelnew(r=5, 21°)` + `dropshadow(2,1)` + `deepglow2(0.26, 1.32)` + **`randomdisplace(50->0)` + `motionblur4(1.9->0)`**, scale `0.643->1.0` (`cubicBezier 0,0,0.156,1`) | Metallic orange-gold text assembling from scattered displacement + motion blur |
| **`poori_text_wave_pink`** | L40 (`15.95–17.97 s`) | `LEMONMILK-Medium`, `0.01->0.08em` | `gradientoverlay2(#ffffff -> #b60064, sc=2.35)` | `texttransform(0.21->1.0)` + `smoothbevel(r=2, 125°)` + **2× `edgeglow(0.19, 0.81)`** + `dropshadow(5,2)` + **`wavewarp2(a=-10°, m=0.3)` + `fractalwarp4`** | Liquid white-to-magenta text with gentle wave warp & double edge glow |
| **`poori_text_shine`** (alias **`poori_text`**) | L41 (`18.03–20.05 s`) | `LEMONMILK-BoldItalic`, `0.03->0.09em` | `#ff8e00` (or any accent color) + **2× `smoothbevel(r=4,6, #ffff00)`** | ⭐ **`stripes(135°, w=0.04, smooth=0.015, #fff, phase 1.19->0.84, cubicBezier 0,0,0.495,1)`** ⭐ + **2× `edgeglow(0.33, 0.81)`** + `dropshadow(5,2)`, scale `0.643->1.0` (`cubicBezier 0,0,0.74,1`) | Signature glossy diagonal moving white shine sweeping inside colored beveled letters |
| **`poori_text_rainbow`** | L42 (`20.20–22.42 s`) | `LEMONMILK-Medium` (`skewX=-10°`), `0.00->0.08em` | **14-keyframe `solidcolor` neon rainbow cycle** | `texttransform(0.095->1.0)` + 2× `edgeglow(0.19, 0.81)` + `dropshadow(5,2)` + `layerShadow(43, off=9.6,12)` + `smoothbevel(r=6, #ffe400)` | Rapid 14-stop RGB rainbow color-cycling text with yellow bevel |
| **`poori_text_pink`** | L43 (`22.60–24.62 s`) | `LEMONMILK-Bold`, `0.00->0.09em` | `gradientoverlay2(#ecb0d4 -> #ff3ce0, off=41,-68, sc=0.66)` | `smoothbevelnew(r=4, 45°)` + `dropshadow(2,1)` + `deepglow2(0.26, 1.32)`, scale `0.529->1.0` (`cubicBezier 0,0,0.74,1`) | Glossy bubblegum-to-hot-pink beveled text with Deep Glow |
| **`poori_text_fire`** | L44 (`24.68–26.85 s`) | `LEMONMILK-Medium` (`skewX=-10°`), `0.01->0.10em` | **`turbulence2` (`#ea1900` <-> `#ffffff`, sc=2.42, evo `1.17->4.49`)** | `texttransform(0.175->1.0, words)` + 2× `edgeglow(0.19, 0.81)` + `dropshadow(5,2)` + `layerShadow(39, off=9.6,12)` | Flowing red-and-white turbulent magma/fire fill with double edge glow |
| **`poori_text_blue_pop`** | L45 (`27.02–29.03 s`) | `LEMONMILK-BoldItalic`, `0.04em` | Solid `#0084ff` | `dropshadow(2,1)` + `layerShadow(33)` + `deepglow2(0.26, 1.32)`, **`scale 0.379->0.923` over `0.492 s` (`elastic(0.317, 1, 0.128, 1)`)** | Snappy elastic spring-pop electric blue text |
| **`poori_text_red_stroke`** | L46 (`29.20–31.22 s`) | `LEMONMILK-Bold`, `-0.01->0.10em` | Solid `#ff0000` + **White `3px` centered stroke** | `dropshadow(2,1)` + `layerShadow(33)` + `deepglow2(0.26, 1.32)`, scale `0.643->1.0` (`cubicBezier 0,0,0.51,1`) | Iconic crimson red + 3px white outline + Deep Glow + expanding tracking |
