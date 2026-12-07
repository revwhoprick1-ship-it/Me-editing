# deagzzzshorts Editing Style Spec — Pass 2 Deep Edition (Every Detail)

Frame-level specification reverse-engineered from **8 reference videos**:
- **Tutorial:** `footage/deagzzz/tutorial.mp4` (`rKJALimK9mo`, 1920×1080, 60 fps, 11:08.66) — Adobe After Effects 2026 + Topaz Video AI 3.4.3 + Adobe Premiere Pro 2023. Frames in `footage/deagzzz/frames/tut/`, 1:1 UI crops in `footage/deagzzz/tut_crops*/`, `footage/deagzzz/deep/overlays/tut_panel_*.png`, and `footage/deagzzz/deep2/tut_ec_*.png`.
- **Short 1:** `footage/deagzzz/short1.mp4` (`5Vh5SU2XL8c`, *"iShowSpeed Finally Fought Back in 2026"*, ~351M views, 1440×1920, 60 fps, 56.78 s).
- **Short 2:** `footage/deagzzz/short2.mp4` (`HZSh5WnLx6Y`, *"He even got it cleaned, mad respect @Trever Hatch"*, ~289M views, 1080×1440, 60 fps, 59.92 s).
- **Short 3:** `footage/deagzzz/short3.mp4` (`5coWlxtlWMQ`, *"We made the right person famous"*, ~231M views, 1080×1440, 60 fps, 59.00 s).
- **Short 4:** `footage/deagzzz/short4.mp4` (`n2c1NroYCLs`, *"Bro met the Cutest Girl on omegle"*, ~63M views, 1440×1920, 60 fps, 43.53 s).
- **Short 5:** `footage/deagzzz/short5.mp4` (`Qq1Z14c_RyQ`, *"W Dad for Showing Up When It Matters Most"*, ~50M views, 1440×1920, 60 fps, 38.63 s).
- **Short 6:** `footage/deagzzz/short6.mp4` (`-FQXx2Zshiw`, *"Speed Is Built Different FR"*, ~48M views, 1440×1920, 60 fps, 47.37 s).
- **Short 7:** `footage/deagzzz/short7.mp4` (`fHZI03_3Inw`, *"Rudy Just Wanted To Aura Farm"*, ~39M views, 1440×1920, 60 fps, 37.75 s).

Full asset manifest (URLs, licenses, match scores, local paths): [`analysis/deagzzz/ASSETS.md`](deagzzz/ASSETS.md).

---

## Part 1: Deep Technique-by-Technique Spec (Pass 2 Complete)

### 1. Moving White Shine Inside the Text *(Pass 1 Correction — Verified at 60 fps)*
Pass 1 wrongly disabled `shine` because `tutorial.mp4` (`rKJALimK9mo`) does not demonstrate a moving shine plugin on its demo text (`tut_ec_331s.png`–`tut_ec_484s.png`, `deep/shine_tut_outro.png`, `deep/dark_tut_hugs.png`). **60 fps zoomed 4× frame strips and kymographs across all 7 published shorts prove that deagzzzshorts DOES apply moving white light glints/streaks strictly INSIDE colored letters** on titles, headers, and punchline captions:
- **Confirmed clips & kymographs (60 fps):**
  - `short1.mp4`: `ISHOWSPEED IN WWE` (`0.90–1.45 s`, `deep2/strip_s1_hook_wwe.png`, `deep2/shine_map_s1_hook_wwe.png`; repeated at `27.95–28.60 s`, `deep/dark_s1_2026.png`, `deep2/shine_map_s1_2026_wwe.png`); `RKO ON THE TABLE!` (`8.40–8.95 s`, `deep/dark_s1_rko_table.png`).
  - `short5.mp4`: `*MEANWHILE SPEED DAD*` (`11.00–13.00 s`, `deep2/font_s5_hdr_meanwhile.png`, `deep2/strip_s5_meanwhile.png`, `deep2/shine_map_s5_meanwhile.png`); `I'M PROUD OF YOU MAN` (`29.20–29.85 s`, `deep2/font_s5_cap_proud.png`, `deep2/strip_s5_proud.png`, `deep2/shine_map_s5_proud.png`); `*DAD ALWAYS BY HIS SIDE*` (`37.0 s`, `deep2/font_s5_outro_dad.png`).
  - `short7.mp4`: `YO LOOK AT THAT` (`0.55 s`, `deep2/s7_alert_0.5s.png`).
  - **Where omitted:** Static short dialogue (`short2` `14.2 s` `mean_glint_std = 3.66`) and pure white words (no extra glare on `#FFFFFF`).
- **Measured 60 fps quantitative parameters (normalized to `1080 px` width):**
  - **Independence from background:** Temporal std of whiteness inside colored glyphs is **`21.5–35.0`** RGB units (`p90 = 38.5–49.1`), while correlation with adjacent background pixels is only **`0.09–0.20`** (`s1_rko_table: 0.094`, `s1_hook_wwe: 0.147`, `s5_meanwhile: 0.148`, `s5_proud: 0.201`).
  - **Whiteness boost (`opacity`):** Pushes colored fills from `p10 = 0.06–0.19` up to **`p95 = 0.72–0.81`** (`boost = +0.61–0.69`), turning yellow/green peaks into crisp glossy white-tinted streaks.
  - **Streak width (FWHM):** **`24–46 px`** (`~32–38 px` median at 1080w, ~1–1.5 letter widths), with smooth Gaussian feathered edges.
  - **Angle:** Gradient angle median `73°–84°` -> streaks tilted **`~12°–17°` clockwise from vertical** (`105°` CSS gradient angle), matching italic letter slant!
  - **Spacing & Motion:** Multiple simultaneous soft streaks (`~200–320 px` spacing) gliding and shimmering smoothly across the line (classic AE glossy reflection / dual-wave light-streak matte clipped to text alpha).
- **Remotion implementation (`src/xs/textStyle.tsx`):**
  - `XS_DEFAULT`: `shine: 0.86`, `shinePeriod: 320`, `shineWidth: 0.24`, `shineSpeed: 120`, `shineAngle: 105`.
  - Dual-pass normal-composited pure `#FFFFFF` overlay glyphs clipped strictly to colored (non-white, non-hollow) letters via `shineMask(t, st, seed, false)` (primary sweep `+120 px/s`, `105°`) + `shineMask(t, st, seed, true)` (counter-drifting organic shimmer `-50 px/s`, `101°`, `0.48×` opacity).
  - Verified side-by-side against `short1` & `short5` in `out/deagzzz_verify2/v1_shine_rubik_s1_t0.png`, `v1_shine_rubik_s1_t1.png`, and `v2_shine_lemonmilk_s5.png`.

### 2. Complete Font Inventory (4 Families Identified Across Tutorial + Shorts 1–7)
Pass 1 only identified `LEMON MILK`. Pass 2 zoomed letterform matching (`deep/font_match_s1_v2.png`, `deep/font_match_wm_v2.png`, `deep2/font_match_flashback.png`) revealed **4 distinct font families**:

1. **`LEMON MILK`** (`Bold 700`, `Bold Italic 700i`, `Medium 500`) — **Primary speech, caption, outline, and action font.**
   - *Evidence:* Tutorial Character panel (`01:20` `tut_crops/01b_char_panel_01m20s.png`, `07:27` `tut_crops3/stroke_0895.png`, `10:02` `tut_crops/12b_outro_10m02s.png`); sharp geometric vertices on `A/M/W/N`, flat-topped `5`, bar-protruding `$`, 5-point sharp asterisk `*` (`deep/font_s2_speech.png`, `deep/font_s3_1250.png`, `deep2/font_s4_cap_mongolia.png`, `deep2/font_s5_hdr_meanwhile.png`, `deep2/font_s6_cap_hard.png`, `deep2/font_s7_cap_hospital.png`), plus `DEAGZZZSHORTS` lower-left watermark in `short4`–`short7`.
   - *License:* Free for personal use / commercial license via MARSNEV (dafont). *Local:* `public/fonts/lemonmilk/`.
2. **`Rubik`** (`Bold Italic 700i`, `ExtraBold Italic 800i`, `Black 900`) — **Hype titles, action headers, outro callouts, and `@DEAGZZZSHORTS` watermark.**
   - *Evidence:* Rounded corners on every stem, curved `R` leg, horizontal-crossbar `G`, open-top `4`, chunky 6-spoke rounded asterisk `*` (`deep/font_match_s1_v2.png` matching `ISHOWSPEED IN WWE (2024)` & `*AFTER GETTING RKO*`; `deep/dark_s1_unstoppable.png` `*BRO'S UNSTOPPABLE NOW*`; `deep/font_s3_outro.png` `*KINDEST STREAMER*`; `deep2/font_s7_outro_aura.png` `*PURE AURA*`; `deep/font_match_wm_v2.png` matching `@DEAGZZZSHORTS` in `Rubik Black 900` across `short1`–`short3`).
   - *License:* **SIL OFL 1.1** (Google Fonts, free commercial use). *Local:* `public/fonts/rubik/`.
3. **`Luckiest Guy`** (`Regular 400`) — **Comic / meme callout badges.**
   - *Evidence:* 100% pixel-identical match on `short4` `23.5–25.5 s` `*FLASHBACK*` (`deep2/font_match_flashback.png`, verified in `out/deagzzz_verify2/v3_flashback_s4.png` — 5-point tilted star `*`, top-heavy `F`, flared `L/A`, tilted `H`, asymmetric `B`, kick-leg `K`).
   - *License:* **Apache License 2.0** (Google Fonts, free commercial use). *Local:* `public/fonts/luckiestguy/`.
4. **`Pricedown`** (`Black`) — **GTA V `wasted` stamp overlay** (`short6` `7.0–8.0 s`, `12.5–13.5 s`, `18.5–19.5 s`, `sheets/s6_sheet.jpg`). *License:* Typodermic Freeware Desktop License.

### 3. Exact AE Text Effect Stack (`tut_ec_331s.png`–`tut_ec_484s.png`)
Full Effect Controls list verified on `and we're gonna see` & `oh my gosh!`:
1. `Turbulent Displace` *(disabled in tutorial; `Amount 15.0, Size 15.0, Complexity 1.0` — `tut_panel_1174.png`)*.
2. **`S_Gradient`:** Vertical top-to-bottom (`Start XY: 540, 689` -> `End XY: 540, 728.6`, `Start Color: #FFFFFF`, `End Color: <color>`, `Combine: Grad Only`, `Output Opacity: Copy From Input` — `tut_ec_349s.png`).
3. **`Bevel Alpha 2`:** **`Edge Thickness: 4.00`, `Light Angle: 0.0°` (straight from top), `Light Color: #F9E504`/bright highlight, `Light Intensity: 1.00`** (`tut_ec_343s.png`; clearly visible as the crisp glossy top rim in `deep/font_s1_action.png`, `deep/font_s2_label.png`, `deep2/strip_s7_hospital.png`). Implemented as `bevel: 0.24` top specular stop in `fillStyle`.
4. **`S_DropShadow 2` + `Drop Shadow 2` + `Drop Shadow` (Two-Tier Black Shadow, `tut_ec_454s.png`):**
   - Tight readable shadow: `#000000`, Opacity `100%`, Direction `135°`, Distance `10`, Softness `8`.
   - Wide ambient dark halo: `#000000`, Opacity `85%`, Direction `135°`, Distance `0`, Softness `200`.
5. **`Deep Glow 3`:** Multi-radius optical own-color bloom.
6. **Two White-Stroked Accent Styles (`4 px` `Stroke Over Fill`):**
   - **`red_outline`** (`short2`, `short3`, `tut_crops3/stroke_0895.png`): vivid red fill `#E8383F` + crisp `3.6–4 px` `#FFFFFF` stroke + red glow (`NO WAY`, `MADE THIS WAFFLE`, `MY MISSON`).
   - **`white_outline` / `hollow`** *(new in Pass 2 — `short7` `34.5 s` `deep2/font_s7_cap_trained.png` `PROFESSIONALS`)*: dark translucent interior + crisp `3.6–4 px` `#FFFFFF` stroke + subtle white glow! Verified in `out/deagzzz_verify2/v3_hollow_s7.png`.
7. **`Hue/Saturation`:** Continuous `Master Hue` keyframe `0° -> +165°` on colored hype/action captions (`short1` `SUUUUUUUIIII`, `short2` `*SO HAPPY*`, `short3` `*ENJOYS IT*`, `short4` `*WAKING HER UP*` cyan->yellow->magenta `8.0–9.0 s`).
8. **`BCC+Camera Shake`** (`Translation 2.0`, `Rotation 2.0`, `Speed 70`, subtle living hover) + **`S_Shake`** (`Amp 0.30 -> 0.00`, `Freq 20 Hz`, `Mo Blur On`, impact exclamations).

### 4. Color Correction, Topaz & Sharpen Stack (`GRADE = 'deagzzz'`)
- **Tutorial 3-stage pipeline:**
  1. Pre-Topaz AE light sharpen -> export ProRes 422 HQ (`03:13–03:36`).
  2. **Topaz Video AI 3.4.3 (`Proteus`, `2x`, `Manual`, `tut_crops/04b_topaz_03m58s.png`):** `Revert Compression: 80`, `Improve Detail: 100`, `Sharpen: 0`, `Reduce Noise: 25`, `Dehalo: 0`, `Anti-Alias/Deblur: -100`, `Add Noise: 0`, `Recover Original Detail: 20`, `Grain: Off`.
  3. **Post-Topaz AE `Adjustment Layer 22` (`deep/overlays/tut_panel_1214.png`, `tut_panel_1222.png`):**
     - **Option A (`10:08`):** `Fast Blur` (`Blurriness: 1.5`, Repeat Edge Pixels) -> `BCC Unsharp Mask 2` (`Radius: 10.0`, `Amount: 10.0`, `Threshold: 3`) -> `S_Sharpen 3` (`Sharpen Amp: 0.500`, `Edge Threshold: 0.100`, `Small Detail Size: 1.50`, Tiny `3.0`, Small `3.0`, Medium `2.0`).
     - **Option B (`10:12`):** `Fast Blur` (`Blurriness: 1.0`, Repeat Edge Pixels) -> `S_Sharpen` (`Amp: 1.000`, `Edge Threshold: 0.200`, `Small Detail Size: 4.00`, Tiny `2.0`, Small `2.0`, Medium `1.5`, Large `2.5`, Luma `1.100`) -> `BCC Unsharp Mask 2`.
     - *No Lumetri LUT or artificial film grain is used* — the signature "glossy HDR" look comes entirely from Topaz Proteus + blur-then-large-radius-unsharp clarity + deep black anchoring!
- **Measured histogram comparison across all 7 shorts vs raw sources (`footage/deagzzz/deep2/grade_report.json`):**

| Source | `luma_mean` | `luma_std` (Contrast) | `black_p01` / `p05` | `white_p95` / `p99` | `sat_mean` / `p90` | `sharp_lap_var` |
|---|---|---|---|---|---|---|
| **Shorts 1–7 (median)** | `99.3` | **`68.8`** (`55.6–81.2`) | **`4.0` / `16.0`** | **`234.0` / `252.0`** | **`0.365` / `0.749`** | **`2764`** (`925–5832`) |
| `tut_final_intro` | `124.0` | `67.0` | `8.0` / `12.0` | `221.0` / `247.0` | `0.294` / `0.647` | `3839` |
| `aspire_raw` (neutral studio) | `89.0` | `47.9` | `17.5` / `26.0` | `182.5` / `232.5` | `0.231` / `0.539` | `780` |
| `coco_raw` (neutral vlog) | `74.0` | `54.0` | `2.0` / `5.5` | `168.5` / `203.5` | `0.474` / `0.737` | `364` |

- **Calibrated `DEAGZZZ_GRADE` in `tools/xs/build_xsf.py`:**
  ```
  hqdn3d=1.6:1.6:3.5:3.5,curves=m='0/0 0.06/0.03 0.50/0.52 0.86/0.92 1/1',eq=contrast=1.07:saturation=1.10:gamma=1.01,gblur=sigma=0.35,unsharp=11:11:0.52:5:5:0.0,cas=strength=0.55
  ```
  Verified side-by-side on Aspire studio footage in `out/deagzzz_verify2/v4_grade_compare.png`: boosts raw `std 42.6 -> 54.0`, anchors blacks `p05 22 -> 3`, lifts highlights `p95 163 -> 183`, raises micro-clarity `lap 375 -> 1161` (matching `short3`'s `1198`) while keeping skin tones clean and natural!

### 5. SFX & Background Music (All 7 Shorts Verified + `vipfx` House Pack)
- **SFX: `public/xs/sfx/vipfx/` (preferred) and `public/xs/sfx/mi/` only, never generated.** Every SFX must come from the `@vipfxofficial` IshowSpeed Editing Pack (`120` files in `public/xs/sfx/vipfx/`, preferred; full catalog in [`analysis/deagzzz/vipfx/VIPFX_PACK.md`](deagzzz/vipfx/VIPFX_PACK.md)) or `myinstants.com` (`17` files in `public/xs/sfx/mi/`). Never synthesize/generate SFX with ffmpeg, numpy, or any synth (enforced by a runtime guard in `tools/xs/build_xsf.py`). `AUTO_SFX = 'deagzzz'` uses `vipfx` pack sounds first. See [`analysis/deagzzz/ASSETS.md`](deagzzz/ASSETS.md#2-sound-effects-sfx--vipfx-pack-publicxssfxvipfx-preferred--myinstantscom-publicxssfxmi).
- **Music (7-for-7 Shazam ID):**
  - **Heartfelt / wholesome shorts (4 of 7):** `yung kai — blue (slowed down)` (`short2`, `short3`, `short4`) and `Ravyn Lenae — Love Me Not` (`short5`). **Both tracks are already in `BGSONGS/`!** Mixed at **`-4.5` to `-9.7 dB` below voice** (except `short3` `-1.7 dB`).
  - **Hype / action / aura shorts (3 of 7 + tutorial):** `Hwungii & DJ VGK1 — VOCE NA MIRA (Slowed)` (`short1`), `ATLXS — PASSO BEM SOLTO (Mega Slowed)` (`short6`), and `TOKYOPHILE — Montagem Lunar Celestia 1.0 (Slowed)` (`short7` + `tutorial.mp4`). Mixed hot at **`-1.0` to `-4.2 dB` below voice** (`-7.5` to `-11.8 LUFS` integrated). Listed in `analysis/deagzzz/NEED_FILES.md` (not downloaded from YouTube).

### 6. Overlays, Transitions & Exact 60 fps Motion Timings
Measured frame-by-frame at 60 fps (`footage/deagzzz/deep2/overlay_timings.json`):
- **White Solid Flash (`whiteflash`):** `12–21 f` (`0.20–0.35 s`) steep exponential ease-out (`tutorial` `14 f = 0.233 s`; `short4` `7.65 s`: `21 f`; `short5` `8.72 s`: `12 f`; `short7` `17.18 s`: `21 f`), with `min_sharp` dropping to `0.2–2.0` on peak frame.
- **Color Flash (`flash` — red / green / yellow / pink):** `18–28 f` (`0.30–0.47 s`) exponential decay + initial blur pulse (`short1` `1.48 s`, `short3` `8.68 s`, `short4` `39.0 s`, `short7` `7.12 s`: `25 f = 0.417 s`).
- **Warm Gold Film Burn / Pink Light Leak (`lightleak`):** `15–29 f` (`0.25–0.48 s`, `screen` blend; `short1` `14.4 s` pink, `short2` `5.13 s` gold, `short3` `23.0 s` gold, `short5` `28.95 s` gold `29 f = 0.483 s`, `short6` `8.67 s` & `40.5 s` gold).
- **Anamorphic Optical Flare + Floating Bokeh Dust (`flare`):** `short1` `28.95 s` (`deep/overlays/s1_t28.95_particles_flare.png`), `~0.4–0.6 s` `screen` blend.
- **Whip / Directional Zoom Blur (`whipblur`):** `12–23 f` (`0.20–0.38 s`, `short2` `57.0 s`, `short5` `26.32 s`: `12 f = 0.20 s`, `short7` `35.62 s`: `23 f = 0.383 s`).
- **VHS Horizontal Scanline Glitch (`glitch`):** `10–15 f` (`0.17–0.25 s`, `short3` `10.02 s`, `short7` `13.20 s`: `14 f = 0.25 s`).
- **B&W + Blur Shot Entrance (`enter: 'bw'`):** `~28–36 f` (`0.46–0.60 s`) cubic ease-out (`short3` `35.2 s`).
- **Pre-Comp Exponential Zoom-In + Float:** `102% -> 110%` front-loaded exponential Speed Graph (`tutorial` `06:26`) + `BCC+Camera Shake` (`Translation 2.0, Rotation 2.0, Speed 70`).
- **Callout Overlays:** Circular `spotlight` dim (`50%` outside ellipse, `tutorial` `04:27–04:53`), curved red sticker `arrow` (`tutorial` `04:53`, `short1` `10.5 s`), face-tracked `label` + `▼` (`short1` `29–30 s`, `short2` `0.5 s`, `short5` `22.0 s`), red `circle` (`short5` `22.0 s`, `short6` `4.0 s`/`41.5 s`, `short7` `20.0 s`), red `!` `alert` (`short7` `0.55 s`), pixelated Minecraft `hearts` (`short2` `0.5 s`, `short6` `25.0–27.5 s` with HP drain), `fire` burst outro (`short6` `44.5–47.0 s`), and `watermark` (`XSF.tsx` dual-pass legible brand logo).

### 7. Small Details Audit (All 7 Shorts)
- **Case:** **100% ALL CAPS** across every single caption, title, action, and label in all 7 shorts (never mixed case).
- **Words per caption & line breaks:** `2–6 words` across `1–2 balanced lines`, max `~18–22 chars/line`. High-impact punchlines often drop to `1–3 words` (`NO`, `YEAH`, `OH!`, `WAIT`).
- **Punctuation & conventions:**
  - `*ASTERISKS*` wrap all narrator/action callouts (`*AFTER GETTING RKO*`, `*WAKES UP*`, `*MEANWHILE SPEED DAD*`, `*PURE AURA*`, `*KINDEST STREAMER*`).
  - `"QUOTES"` wrap deadpan/quoted reactions (`short7`: `"IT'S BOILING"`, `"DON'T TOUCH"`, `"IT'S FINE"`).
  - `<3` ASCII hearts used inline on wholesome captions (`short4` `THANK YOU <3`, `short5` `THANK YOU BRO <3`, `LOVE YOU TOO <3`).
  - `?`, `!`, `!!!`, `...`, `$`, `+`, `:` preserved for tone (`$12.50`, `5:00 AM`, `A+ TIER`, `MONGOLIAAAA!!!`, `OH SH*T...`).
  - **Profanity always asterisk-censored:** `F*CK`, `SH*T`, `F*CKING`, `NI*GA` (`short3`, `short4`, `short6`).
- **Emojis:** Apple/iPhone-style glossy PNG emojis with wide colored radial glow:
  - Outro emojis centered above final `*ACTION*`: `😭` (`short1`), `❤️‍🩹` (`short2`, `short3`, `short5`), `💖` (`short4`), `💀` (`short6`, `tutorial`), `🥶` (`short7`).
  - Inline reaction/story emojis: `💸` (`short3`), `🚌` (`short5` `12.5 s`), `♨️` (`short7` `3.0 s`), `💧` forehead sweat drop (`short7` `12.0 s`), Minecraft hearts (`short2`, `short6`).
- **Text entrance/exit & tracking:**
  - Speech words fade in softly (`~0.10 s` = `6 f @ 60fps`) with tiny blur settle; whole caption scales `90–93% -> 100%` (`~0.26–0.33 s`), slowly expands tracking (`+1..+3`), gently hovers (`BCC+Camera Shake`), and fades out over `~0.12–0.28 s`.
  - Action callouts use either AE `Fade Up Characters` (`anim='type'`) or the 4-keyframe elastic **Pop-Bounce** (`40% -> 150% -> 90% -> 100%` over `15 f @ 60fps = 0.25 s`, `anim='pop'`).
- **Position per shot & split screen:**
  - Standard single-cam shots: dead center (`Y = 46–54%`), occasionally shifting to `Y = 60–68%` on outros or to avoid faces, and `Y = 5–10%` for persistent context headers (`*MEANWHILE SPEED DAD*`, `*FLASHBACK*`).
  - Split-screen shots (`short4`, `short6` `29–40 s`): crisp `8–12 px` white horizontal divider bar with soft black drop shadow at `Y = 50%`, captions centered right over the seam.
- **Borders, progress bars, vignettes, speed ramps:**
  - **No progress bars** and **no outer frame borders** in any of the 7 shorts.
  - Subtle edge dark vignette (`~32–36%` corner falloff) + occasional slight chromatic aberration at outer frame edges during heavy shakes.
  - **Freeze on Last Frame** (`tutorial` `01:40`) before spotlight callouts, and **500% Time Stretch** (`20%` speed with Pixel Motion Frame Blending + Motion Blur, `tutorial` `01:58–02:16`) on emotional/hype outros.

---

## Part 2: Quantitative Summary Across All 7 `@deagzzzshorts` Videos

| Metric | S1 (WWE) | S2 (Earring) | S3 (Waffle) | S4 (Omegle) | S5 (Dad) | S6 (Egg) | S7 (Hot Spring) |
|---|---|---|---|---|---|---|---|
| **Res / FPS / Len** | 1440×1920, 60, 56.8s | 1080×1440, 60, 59.9s | 1080×1440, 60, 59.0s | 1440×1920, 60, 43.5s | 1440×1920, 60, 38.6s | 1440×1920, 60, 47.4s | 1440×1920, 60, 37.8s |
| **Cuts / Cut Rate** | 47 (`0.83/s`) | 32 (`0.53/s`) | 36 (`0.61/s`) | 14 (`0.32/s`) | 10 (`0.26/s`) | 23 (`0.49/s`) | 23 (`0.61/s`) |
| **Fonts Used** | Rubik 700i + 900 | LEMON MILK + Rubik 900 | LEMON MILK + Rubik 700i/900 | LEMON MILK + Luckiest Guy | LEMON MILK | LEMON MILK + Pricedown | LEMON MILK + Rubik 700i |
| **Moving White Shine** | **Strong** (`boost 0.65`) | Subtle/Flat | Subtle | Moderate | **Strong** (`boost 0.69`) | Subtle | **Moderate** (`0.55s`) |
| **Music Track** | VOCE NA MIRA (Slowed) | blue (slowed down) | blue (slowed down) | blue (slowed down) | Love Me Not | PASSO BEM SOLTO (Mega Slowed) | Montagem Lunar Celestia 1.0 |
| **LUFS (`full` / `mus-vox`)** | `-11.8` / `-1.0 dB` | `-11.6` / `-4.5 dB` | `-11.3` / `-1.7 dB` | `-8.0` / `-9.7 dB` | `-11.2` / `-7.0 dB` | `-8.7` / `-2.2 dB` | `-7.5` / `-4.2 dB` |
| **Signature FX** | Red/white/green flash, arrow, flare+particles, labels | Red/gold/green flash, hearts, arrow, whip-blur | Green/pink/gold flash, VHS glitch, red_outline | Split-screen, speedlines, white/pink flash, `*FLASHBACK*` | White/gold/pink flash, top header, circle+label, whip-blur | Split-screen, GTA WASTED, hearts drain, gold burn, fire | Red `!`, yellow/red/white flash, VHS glitch, hollow stroke, zoom blur |

---

## Part 3: Standing Preferences, House Kit & Campaign Rules (Updated Task 7)
1. **House Kit (`@vipfxofficial` Pack):** The `vipfx` pack (`analysis/deagzzz/vipfx/VIPFX_PACK.md`) replaces the `poori` pack as the active house kit (`vipfx_text*` with bright `#fdf418` yellow shine default, `GRADE='vipfx_cc1'`/`'vipfx_cc2'`, `vipfx_cc`, `vipfx_shake1`/`vipfx_shake2`, `vipfx_trans` `bluegreen`/`purplegold`, `vipfx_circle`, `xs/vipfx/snow.mp4`, and `public/xs/sfx/vipfx/`).
2. **No effect in the first 1.0 s:** `clips[0].enter = None`, clean fixed top `title` at frame 0, all flashes/shakes/transitions/spotlights/float start at `t >= 1.0 s`.
3. **Layout:** Top title hook (`y ≈ 180–220`), bottom captions (`CAP_Y ≈ 1400–1460`), `*ACTION*` callouts cleanly separated (`y ≈ 1260–1320`), `lineFit` keeping all text `>= 64 px` inside edges.
4. **Overlays / Particles / Flares:** General ban on particles/stars/flares is lifted; pack overlays (including `xs/vipfx/snow.mp4`, optical transitions, flares, particles) are allowed wherever they fit. Keep ONLY the specific `a3` ending combo out (exploding-head emoji over face + particles + flare stacked on the last beat).
5. **Audio & Music:** **SFX: `public/xs/sfx/vipfx/` (preferred) and `public/xs/sfx/mi/` only, never generated** (enforced by `build_xsf.py`), `loudnorm=I=-14`, non-funk music (`Love Me Not` / `blue`) at `rel_db = -13` to `-15` so voice is ALWAYS crystal clear.
6. **Looping:** No fade-to-black end card so Shorts loop cleanly.
7. **Aspire Campaign Watermark:** Always include `kind='watermark', src='xs/aspire_logo.png'` clearly visible across the entire clip (`f0=0`, `f1=total`) in an unobstructed top corner.

## Unique-moment rule (user, permanent)
Reusable house style + at least ONE unique edit moment per video, built for that clip only (e.g. counting with effects, recolouring the key object green, a photo/polaroid still, freeze-frame flash-forward). See `analysis/NEON_TASK_19.md` and `analysis/neon19/UNIQUE_MOMENTS.md`.

- **Auto subs position (user rule):** middle of the 3:4 frame, CAP_Y about 960–1060 (slightly lower is OK). Never in the lower third.
- **Song drop (user rule):** the chorus' first sung word (e.g. blue "I'd" 58.28 s) starts on the ENDING's first frame (deagend), not mid-video. Keep the song loud the WHOLE video: rel_db about -3.5, DUCK = False, small ending boost (1.5 dB).
