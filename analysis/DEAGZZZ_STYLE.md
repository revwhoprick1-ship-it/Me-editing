# deagzzzshorts Editing Style Spec & VVER2 Gap Analysis

Frame-level specification reverse-engineered from:
- **Tutorial:** `footage/deagzzz/tutorial.mp4` (`rKJALimK9mo`, 1920×1080, 60 fps, 11:08.66) — Adobe After Effects 2026 + Topaz Video AI 3.4.3 + Adobe Premiere Pro 2023. Frames extracted at 2 fps (`footage/deagzzz/frames/tut/tut_0001.jpg`–`tut_1337.jpg`, where frame `#N` is at `t = (N-1) * 0.5s`) and cropped 1:1 in `footage/deagzzz/tut_crops*/`.
- **Short 1:** `footage/deagzzz/short1.mp4` (`5Vh5SU2XL8c`, *"iShowSpeed Finally Fought Back in 2026"*, 1440×1920, 60 fps, 56.78 s). Frames in `footage/deagzzz/frames/s1/` and `footage/deagzzz/short_inspect/s1_*.png`.
- **Short 2:** `footage/deagzzz/short2.mp4` (`HZSh5WnLx6Y`, *"He even got it cleaned, mad respect @Trever Hatch"*, 1080×1440, 60 fps, 59.92 s). Frames in `footage/deagzzz/frames/s2/` and `footage/deagzzz/short_inspect/s2_*.png`.
- **Short 3:** `footage/deagzzz/short3.mp4` (`5coWlxtlWMQ`, *"We made the right person famous"*, 1080×1440, 60 fps, 59.00 s). Frames in `footage/deagzzz/frames/s3/` and `footage/deagzzz/short_inspect/s3_*.png`.

---

## Part 1: Technique-by-Technique Spec (Tutorial + Verified on Shorts)

### 1. Canvas, Aspect Ratio & Frame Rate
- **Tutorial composition:** `1080 × 1440` (3:4 portrait), `60.00 fps`, 8 bpc (`04:46`, `tut_0573.jpg` / `tut_crops/05_effects_04m46s.png`, `iShowSpeed.mov 1080 x 1440 (1.00), 60.00 fps`).
- **Published shorts:** All three `@deagzzzshorts` videos are also **3:4 portrait at 60 fps** (`short1.mp4` 1440×1920 @ 60 fps; `short2.mp4` & `short3.mp4` 1080×1440 @ 60 fps).
- **Remotion adaptation:** VVER2 renders `1080 × 1920` (9:16). Because both canvases share width `1080 px`, horizontal sizes (font px, stroke px, glow radius, tracking) map 1:1, while vertical placements expressed as `%` of height or anchored to `capY` adapt cleanly to 9:16.

### 2. Face Tracking, Stabilization & Motion Tile
- **Face stabilization (X-only):** In AE Tracker panel, select `Stabilize Motion`, place the track box on the subject's nose (`02:34–02:44`, `tut_0309.jpg`–`tut_0329.jpg`), set Options → Adapt Feature → `Stop Tracking` (`02:40`, `tut_0321.jpg`), then Apply with **`X Only`** (`02:56–02:58`, `tut_0353.jpg`–`tut_0357.jpg`) to avoid black bars on top/bottom.
- **Motion Tile edge-fill:** Apply `Motion Tile` with `Tile Center: 1080.0, 1920.0`, `Tile Width/Height: 100.0`, `Output Width/Height: 300` (shown turning on at `03:08`, `tut_0377.jpg` / `tut_crops/03b_motiontile_03m08s.png`), and **`Mirror Edges: Checked`** so camera shake and zoom-out never expose black borders.

### 3. Pacing, Freeze Frames & Slow-Mo
- **Hard cuts & Freeze on Last Frame:** Split clip with `Ctrl+Shift+D` (`01:36`, `tut_0193.jpg`), right-click → `Time → Freeze on Last Frame` (`01:40`, `tut_0201.jpg`) to hold dramatic reaction frames (e.g., before a spotlight callout or punchline).
- **Outro Slow-Mo (`Time Stretch: 500%`):** Mute audio, `Time → Time Stretch`, set **`Stretch Factor: 500`** (5× slower = 20% speed; `01:58–02:00`, `tut_0237.jpg`–`tut_0241.jpg` / `tut_crops2/ts_0239.png`), then enable **Frame Blending (pixel motion / click twice)** and **Motion Blur** (`02:10–02:16`, `tut_0261.jpg`–`tut_0273.jpg`) on all video layers.

### 4. Quality Enhancement & Color/Sharpen Stack
The tutorial uses a 3-stage quality pipeline:
1. **Pre-Topaz AE Sharpen (`03:13–03:20`, `tut_0387.jpg`–`tut_0401.jpg`):** Light sharpen adjustment layer before exporting `QuickTime Apple ProRes 422 HQ` (`03:26–03:36`, `tut_0413.jpg`–`tut_0433.jpg`).
2. **Topaz Video AI 3.4.3 (`03:42–04:04`, `tut_0445.jpg`–`tut_0489.jpg`, zoomed panel at `03:58`, `tut_0477.jpg` / `tut_crops/04b_topaz_03m58s.png`):**
   - Upscale: `2x`, Video Type: `Progressive`, AI Model: **`Proteus`** (`_prob3.mov`), Parameters: `Manual`:
   - `Revert Compression: 80`, `Improve Detail: 100`, `Sharpen: 0`, `Reduce Noise: 25`, `Dehalo: 0`, `Anti-Alias/Deblur: -100`, `Add Noise: 0`, `Recover Original Detail: 20`, `Grain: Off`.
3. **Post-Topaz AE Adjustment Layers (`Adjustment Layer 22`, placed above video and below text; `10:08–10:12`, `tut_1217.jpg`–`tut_1225.jpg` / `tut_crops/13a_cc_10m08s.png`, `13c_cc_10m12s.png`):**
   - **Option A (`10:08`, `13a_cc_10m08s.png`):** `Fast Blur` (`Blurriness: 1.5`, Repeat Edge Pixels) → `BCC Unsharp Mask 2` (`Radius: 10.0`, `Amount: 10.0`, `Threshold: 3`) → `S_Sharpen 3` (`Sharpen Amp: 0.500`, `Edge Threshold: 0.1000`, `Small Detail Size: 1.50`, Tiny `3.0`, Small `3.0`, Medium `2.0`).
   - **Option B (`10:12`, `13c_cc_10m12s.png`):** `Fast Blur` (`Blurriness: 1.0`, Repeat Edge Pixels) → `S_Sharpen` (`Sharpen Amp: 1.000`, `Edge Threshold: 0.2000`, `Small Detail Size: 4.00`, Tiny `2.0`, Small `2.0`, Medium `1.5`, Large `2.5`, Luma `1.100`) → `BCC Unsharp Mask 2`.
   - **Visual result on shorts:** Micro-contrast "local clarity" (large-radius unsharp mask + slight blur-then-sharpen) gives skin/jerseys a crisp, glossy HDR look (`s1_t01.0_hook_title.png`, `s3_t31.0_multi_color_cap.png`). In ffmpeg `GRADE`, this maps to light denoise (`hqdn3d`) + slight S-curve contrast + saturation boost + large-radius unsharp/clarity (`unsharp=7:7:0.35` + `cas=strength=0.45`).

### 5. Typography & Exact Text Effect Stack
This is the single most recognizable part of the deagzzzshorts look.

#### Character Panel Settings
- **Font Family:** `LEMON MILK`, Style: `Bold` (and `Bold Italic` in shorts — see Italic rules below) (`01:20`, `tut_0161.jpg` / `tut_crops/01b_char_panel_01m20s.png`; `07:27`, `tut_0895.jpg` / `tut_crops3/stroke_0895.png`; `10:02`, `tut_1205.jpg` / `tut_crops/12b_outro_10m02s.png`).
- **Font Size:** `59 px` (main captions, `01:20`), `60 px` (outro `*BRO UNLOCKED EVERY CELEBRITY*`, `10:02`), `65 px` (2-line dialogue `YO CAN I GET / A PICTURE`, `07:27`). Measured cap-height on the 3 shorts is `44–48 px` at `1080 px` width (`4.07%–4.44%` of `W`), corresponding to **`60–62 px`** font size in LEMON MILK Bold.
- **Leading:** `65 px` at 59 px size (`1.10×`), `73 px` at 65 px size (`1.12×`), `61 px` at 60 px size (`1.02×`).
- **Tracking:** `80` (`0.08 em`) on captions (`01:20`, `07:27`), `100` (`0.10 em`) on outro (`10:02`).
- **Case:** All Caps (`TT` button enabled).

#### Complete AE Text Effect Stack (`05:30–05:50`, `tut_0661.jpg`–`tut_0697.jpg` / `tut_crops/06_text_fx_05m30s.png`, `06e_text_fx_05m48s.png`; `07:34`, `10a_huesat_07m34s.png`; `08:22`, `10d_huesat_08m22s.png`):
1. **`S_Gradient` (Vertical Top-to-Bottom Fill Gradient):**
   - `Start XY: 540.0, 689.0` (top of glyph) → `End XY: 540.0, 728.6` (bottom of glyph, ~40 px vertical span).
   - `Start Color: #FFFFFF` (white/pale top) → `End Color: #F9E504` (saturated target color at bottom, e.g. yellow `#F9E504`). `Combine: Grad Only`, `Output Opacity: Copy From Input`.
   - Verified on `short1` (`s1_t01.0_hook_title.png`, `ISHOWSPEED IN WWE` pale-white top → rich `#FEF241` bottom; `(2024)` bright coral top → `#FF2E16` bottom) and `short3` (`s3_t31.0_multi_color_cap.png`).
2. **`Bevel Alpha 2`:** Adds a subtle crisp inner highlight/rim on the glyph edges (`05:37`, `tut_0675.jpg` / `tut_crops3/bevel_0675.png`).
3. **`S_DropShadow 2` + `Drop Shadow 2` + `Drop Shadow` (Two-Tier Black Shadow, `07:34`, `10a_huesat_07m34s.png`):**
   - **`Drop Shadow 2` (tight readable shadow):** Color `#000000`, Opacity `100%`, Direction `135.0°` (down-right), Distance `10.0`, Softness `8.0`.
   - **`Drop Shadow` (wide ambient dark halo):** Color `#000000`, Opacity `85%`, Direction `135.0°`, Distance `0.0`, Softness `200.0`. Creates an invisible dark cushion behind letters so white/neon text pops over bright backgrounds **without any hard black stroke or 3D block extrude**.
4. **`Deep Glow 3`:** Lush optical own-color glow (tight intense inner bloom + wide soft atmospheric halo).
5. **Signature Accent Style — Red Fill + 4 px White Stroke Over Fill (`07:18–07:27`, `tut_0885.jpg`–`tut_0895.jpg` / `tut_crops3/stroke_0895.png`):**
   - Select emphasis words → set Fill to Red (e.g. `#E8282E` / `#F54F54`) → enable Stroke, Color `#FFFFFF`, **`Stroke Width: 4 px`**, **`Stroke Over Fill`**.
   - Heavily used in `short2` (`MY MISSON`, `LOST HIS EARRING`, `FREAKING EARRING`, `FROM THAILAND` — `s2_t14.5_outline_green_cap.png`, `s2_p4.jpg`) and `short3` (`MADE THIS WAFFLE`, `TASTE THE`, `NO WAY`, `THE FOOD'S GONNA`, `OH SH*T...` — `s3_t05.0_speech_yellow_outline.png`, `s3_t16.5_white_outline_cap.png`, `s3_t31.0_multi_color_cap.png`).
6. **`Hue/Saturation` (Continuous Color Shift / Morph, `07:58–08:22`, `tut_0971.jpg`, `tut_1005.jpg` / `tut_crops3/hue_0971.png`, `tut_crops/10d_huesat_08m22s.png`):**
   - Keyframe `Channel Range` (`Master Hue` from `0°` at layer start to `+165°` at layer end) on any non-white colored text.
   - Seen across all 3 shorts: `short1` `SUUUUUUUIIII!!!!` yellow→green (`s1_p4.jpg` `#0100–#0101`), `short2` `*SO HAPPY*` orange→yellow→green (`s2_p4.jpg` `#0106–#0108`), `short3` `*ENJOYS IT*` yellow→green→cyan (`s3_p1.jpg` `#0026–#0028`) and `*GETS HAPPY*` yellow→green (`s3_p3.jpg` `#0088–#0089`).
7. **Italic Usage (from the 3 shorts):**
   - `short1`: Almost 100% `LEMON MILK Bold Italic`.
   - `short2` & `short3`: Upright `Bold` for standard white/yellow/green speech words; **`Bold Italic`** for `*ACTION*` captions (`*KINDEST STREAMER*`, `*W HATCH*`, `*AFTER GETTING RKO*`), hype/money emphasis (`$12.50`, `SUUUUUUUIIII!!!!`), and outlined emphasis words (`MADE THIS WAFFLE`, `TASTE THE`).
8. **Measured Palette (sampled directly from full-res short frames):**
   - White: `#FFFFFF`
   - Yellow: `#FDF814` / `#F9E504` (tutorial color picker `05:48`, `06e_text_fx_05m48s.png`: `#F9E504`)
   - Green: `#1CFB14` / `#25FB27` (neon lime-green, much more saturated than VVER2's `#72ff62`)
   - Red: `#FF2E16` (solid) / `#F03A42` with 4 px `#FFFFFF` stroke (outlined accent)
   - Cyan: `#2CF2FF` (player tags `LA KNIGHT`, `THE CHECK?`, `THIS IS IT BRO`)
   - Pink: `#FF4DF0` (`THANK YOU`, `I BROUGHT`)

### 6. Text Animations
The tutorial demonstrates **5 distinct text animations** (plus subtle organic float):
1. **Subtle Organic Float (`BCC+Camera Shake`, `05:50`, `06:40`, `09:14`, `tut_crops/07d_fx_06m40s.png`, `12a_track_fx_09m14s.png`):**
   - `Amplitude: 100.00`, `Translation: 2.00` (X `100`, Y `100`), `Speed: 70.00`, `Scale: 0.00`, `Rotation: 2.00`, `Edge Mode: Reflect`, `Motion Blur: Off`. Gives text (or the pre-comped spotlight scene) a subtle living hover instead of feeling static.
2. **Smooth Scale-In + Fade-Out (`08:05`, `tut_crops3/hue_0971.png`):**
   - `Scale`: `90.0%` → `100.0%` over `20 frames @ 60 fps` (`0.33 s`), Easy Ease (`F9`).
   - `Opacity`: `100%` → `0%` over the final `17 frames @ 60 fps` (`0.28 s`), Easy Ease (`F9`).
   - `Tracking Amount`: expands slightly (`0` → `+1..+3`) over the caption's lifetime.
3. **Word-by-Word Soft Fade-In (`short2` `#0031–#0034`, `short3` `#0010–#0014`, `#0060–#0063`):**
   - Speech captions add words as spoken, but each new word **fades in smoothly over ~0.08–0.12 s** (soft opacity + tiny subtle blur/scale settle) rather than hard-popping at 1 frame.
4. **Letter-by-Letter `Fade Up Characters` (`08:26–08:36`, `tut_1013.jpg`–`tut_1029.jpg` / `tut_crops3/fadeup_1029.png`):**
   - AE preset `Fade Up Characters`: `Range Selector 1 → Start` from `0%` to `100%` over `~0.4–0.6 s` (adjusted per phrase length). Used on `*ACTION*` captions and punchlines.
5. **4-Keyframe Elastic `Pop-Bounce` (`08:42–09:05`, `tut_1045.jpg`–`tut_1089.jpg` / `tut_crops2/bounce_1069.png`, `bounce_1085.png`, `bounce_1089.png`):**
   - Keyframes entered at `+0f: 40%`, `+2f: 150%`, `+4f: 90%`, `+6f: 100%`, Easy Ease (`F9`), then Alt-dragged to span **`15 frames @ 60 fps` (`0.25 s`)**: `0 ms: 40%` → `83 ms: 150%` → `183 ms: 90%` → `250 ms: 100%`. Used on impact reactions (`*TRUE*`, `WAIT`, `BTS`).
6. **Impact Text Shake (`S_Shake`, `07:34–07:56`, `tut_0941.jpg`–`tut_0955.jpg` / `tut_crops/10b_fx_07m50s.png`, `tut_crops3/hue_0971.png`):**
   - `S_Shake` directly on exclamation text (`OH MY GOSH!`): `Amplitude` keyframed `0.300` (start, bumped from `0.15`) → `0.000` (end, ~1.0 s), `Frequency: 20.00`, `Motion Blur: On`, `Mo Blur Length: 1.000`, `Wrap X/Y: Reflect`.
7. **Face-Tracked Floating Text (`09:15–09:46`, `tut_1117.jpg`–`tut_1169.jpg`):**
   - Track subject's nose (`Track Motion`, `X and Y`) → Apply to `Null Object` → Parent text layer to Null (`i show speed` parented to `7. Null 9`, `10:02`, `12b_outro_10m02s.png`). Verified in `short1` (`LA KNIGHT`, `ISHOWSPEED`, `s1_t29.0_player_tag_cyan.png`, `s1_t30.0_player_tag_red.png`) and `short2` (`ISHOWSPEED` + red down-triangle, `s2_t00.5_hook_tag_hearts.png`).

### 7. Transitions, Flashes & Camera Motion
1. **White Solid Flash Transition (`06:42–07:08`, `tut_0817.jpg`–`tut_0857.jpg` / `tut_crops/08b_flashgraph_07m06s.png`):**
   - `White Solid` (`#FFFFFF`) placed **1 frame before the cut**, `Opacity` keyframed `100%` → `0%` over **`14 frames @ 60 fps` (`0.233 s`)** with a **steep exponential ease-out Speed Graph** (peak drop `-1800%/s` at ~3 frames, smooth tail to 0%).
   - Verified in `short1` (`10.22 s`, `f=613` pure white `lum=251.7`, decays over `~0.35 s`; also `25.67 s`), `short2` (`5.13 s` warm white/yellow flash), `short3` (`23.0 s` warm white/gold flash).
2. **Color Flashes (`short1` `1.48 s`, `7.02 s`, `33.57 s`, `36.18 s`; `short2` `1.07 s`, `34.43 s`, `52.53 s`; `short3` `8.68 s`, `17.0 s`, `24.0 s`):**
   - Measured at 60 fps: instant peak on hit frame (`Rdom=+243.4, sat=254.9` in `short1` `f=90`; `Gdom=+135.3, lum=152.1` in `short3` `f=521`) **paired with strong motion/gaussian blur** (`sharpness` drops `6359 → 0.4` on hit frame!), then smooth exponential decay over **`0.40–0.50 s`**.
3. **B&W + Blur Shot Entrance (`short1` `15.0 s`, `46.0 s`; `short2` `5.5 s`, `17.0 s`; `short3` `32.5 s`, `35.2 s`, `46.0 s`):**
   - Measured at 60 fps on `short3` (`35.20 s`, `f=2112`–`f=2148`): starts almost completely desaturated (`sat=9.0`) and heavily blurred (`sharp=581`), smoothly restoring full color and sharpness over **`~0.55–0.60 s`** (34–36 frames @ 60 fps) — roughly 2× smoother than VVER2's current 0.29 s entrance.
4. **Pre-Comp Exponential Zoom-In + Shake (`06:00–06:42`, `tut_0725.jpg`–`tut_0805.jpg` / `tut_crops/07b_graph_06m26s.png`, `07d_fx_06m40s.png`):**
   - Pre-compose clip + spotlight + arrow + text → animate `Scale` from **`102%` → `110%`** across the shot (`~1.5 s`) with a **front-loaded exponential ease-out Speed Graph** (fast initial punch-in peaking at `~23%/s` in the first 0.1 s, then gliding gently into 110%), Motion Blur ON, plus `BCC+Camera Shake` (`Translation: 2.0`, `Rotation: 2.0`, `Speed: 70`).
5. **VHS / Glitch Scanlines Transition (`short3` `10.0 s`, `s3_p1.jpg` `#0021`):** Brief horizontal RGB/white glitch bars + slight desaturation on a time-skip cut.

### 8. Overlays & Callouts
1. **Circular Spotlight Dim (`04:27–04:53`, `tut_0541.jpg`–`tut_0589.jpg` / `tut_crops/05_effects_04m46s.png`, `06e_text_fx_05m48s.png`):**
   - Duplicate clip layer → set bottom layer **`Opacity: 50%`** (over black comp background = 50% darkened) → draw **Ellipse Mask** on top layer around subject (crisp or softly feathered edge) so the subject glows in a bright spotlight circle while surroundings dim to 50%!
2. **Curved Red Sticker Arrow (`04:53–05:04`, `tut_0589.jpg`–`tut_0609.jpg` / `tut_crops2/spotfx_0587.png`, `tut_crops/06e_text_fx_05m48s.png`; `short1` `10.5 s` `s1_t10.5_arrow_action.png`, `26.0 s`):**
   - Bold curved red arrow (`#EE1B24`) with a thick **white sticker outline (`~5–7 px`)**, soft red/white glow + drop shadow, positioned and rotated (`S`, `R`) to point directly at the focal subject.
3. **Person/Player Tag with Down-Triangle (`short1` `29.0 s` `s1_t29.0_player_tag_cyan.png`, `30.0 s` `s1_t30.0_player_tag_red.png`; `short2` `0.5 s` `s2_t00.5_hook_tag_hearts.png`; tutorial project bin `tringle.png` in `05_effects_04m46s.png`):**
   - Colored glowing name (`ISHOWSPEED` red, `LA KNIGHT` cyan) with a matching glowing downward triangle (`▼`) directly beneath it, tracked above the person's head!
4. **Outro Emoji + Glow + Warm Bloom (`09:48–10:05`, `tut_1177.jpg`–`tut_1213.jpg` / `tut_crops/12b_outro_10m02s.png`; `short1` `55.0 s`, `short2` `58.0 s`, `short3` `57.0 s`):**
   - Large iPhone/Apple-style emoji (`💀`, `😭`, `❤️‍🩹`, `💸`) with wide colored/warm radial glow, centered just above (or below) the final `*ACTION*` caption, over 5× slow-mo footage with warm highlight bloom and fade-to-black. *(Note: Standing preference #6 overrides the fade-to-black end card so clips loop seamlessly.)*

### 9. Audio, Music, SFX & Export (`10:24–11:08`, `tut_1249.jpg`–`tut_1333.jpg`)
- **Music sync (`10:26–10:44`, `tut_crops2/pr_1287.png`, `tut_crops/14a_pr_audio_10m42s.png`):** Tutorial uses `TOKYOPHILE - Montagem Lunar Celestia 1.0 (Slowed).mp3` (phonk/funk), drops marker `M` on the beat drop and syncs it to the outro shake/slow-mo start.
- **SFX placement (`10:45–10:53`, `tut_crops3/prsfx_1293.png`, `tut_crops/14c_pr_sfx2_10m52s.png`):** Added in Premiere Pro on track `A3`, specifically **`Camera flash sound effect.mp3`** synced to the white flash transition (at `00:01:20`), plus minimal targeted whoosh/impact hits.
- **Premiere Export Settings (`10:56–11:05`, `tut_1313.jpg`–`tut_1329.jpg`):** `H.264`, `1920×1080` (or match source), `60 fps`, `VBR, 2 pass`, Target Bitrate `40 Mbps`, Max Bitrate `60 Mbps`.

---

## Part 2: Quantitative Analysis of the 3 `@deagzzzshorts` Videos

| Metric | Short 1 (`short1.mp4`) | Short 2 (`short2.mp4`) | Short 3 (`short3.mp4`) |
|---|---|---|---|
| **Title / Topic** | iShowSpeed WWE 2024–2026 | Trevor Hatch finds Speed's earring | Speed tips Waffle House & takes pic |
| **Resolution / FPS / Length** | 1440×1920, 60 fps, 56.78 s | 1080×1440, 60 fps, 59.92 s | 1080×1440, 60 fps, 59.00 s |
| **Detected Shots / Cut Rate** | 47 shots (**0.83 shots/s**, avg 1.21 s/shot) | 32 shots (**0.53 shots/s**, avg 1.87 s/shot) | 36 shots (**0.61 shots/s**, avg 1.64 s/shot) |
| **Hook (0–2 s)** | Typed center title `ISHOWSPEED IN WWE (2024)` + WWE logo + 1.48 s red flash (`s1_t01.0_hook_title.png`) | Immediate action + tracked `ISHOWSPEED ▼` tag + 4 hearts + 1.07 s red flash (`s2_t00.5_hook_tag_hearts.png`) | Letter-by-letter green `*CHEF WALKS UP*` over Speed drinking (`s3_t01.0_hook_action.png`) |
| **Caption Font & Size** | LEMON MILK Bold Italic, cap-h `57–58 px` @ 1440w (`4.0% W` ≈ `60 px` @ 1080w) | LEMON MILK Bold (+ Italic on actions/outline), cap-h `45–47 px` @ 1080w (`4.2% W` ≈ `61 px`) | LEMON MILK Bold (+ Italic on actions/outline/hype), cap-h `44–48 px` @ 1080w (`4.1%–4.4% W` ≈ `61 px`) |
| **Caption Vertical Position** | Y = `45%–55%` (center); actions `35%–48%`; replay tag `4%` | Y = `46%–54%` (center) | Y = `45%–54%` (center), occasionally `60%–69%` to dodge faces |
| **Words per Caption** | 2–4 words (1–2 lines) | 3–7 words (1–2 lines, max ~22 chars/line) | 2–6 words (1–2 lines, max ~22 chars/line) |
| **Signature Text Colors** | Yellow `#FEF241`, Red `#FF2E16`, Green `#1CFB14`, Cyan `#2CF2FF`, White | White, Yellow `#FDF814`, Green `#25FB27`, Red+4px White Stroke `#C73F3F`, Cyan | White, Yellow `#FDF814`, Green `#1CFB14`, Red+4px White Stroke `#F54F54`, Cyan, Pink |
| **Flashes / Transitions** | Red flash (0.48 s), White flash (0.35 s), Green flash, B&W+blur enter, Red roto glow | Red flash, Warm white/yellow flash, Green flash, B&W+blur enter, Whip-blur pan | Green flash (0.45 s), Pink flash, Warm white flash, B&W+blur enter (0.58 s), VHS glitch |
| **Overlays Used** | Red curved sticker arrow, WWE logo, `NAME ▼` tags, red subject glow, 😭 outro emoji | `NAME ▼` tag, Minecraft hearts, red arrow + water ellipse, plane map, ❤️‍🩹 outro emoji | 💸 money emoji, ❤️‍🩹 outro emoji |
| **Integrated Loudness** | `-11.8 LUFS` (LRA `6.3 LU`) | `-11.6 LUFS` (LRA `4.4 LU`), speech `-10.3..-11.7`, music-only `-14.3` (**~-3.5 dB**) | `-11.3 LUFS` (LRA `4.8 LU`), speech `-11.2..-11.6`, music-only `-10.2..-11.9` |

---

## Part 3: Every Gap — VVER2 vs. deagzzzshorts

| # | Area | VVER2 Currently Does (`X`) | deagzzzshorts + Tutorial Does (`Y`) | Fix Plan |
|---|---|---|---|---|
| 1 | **Text Fill Gradient** | Left-to-right per-letter pale gradient (`100deg`, `letterLight: 0.72`) that washes out letters (`textStyle.tsx:54-60`). | **Vertical top-to-bottom `S_Gradient`** (`180deg`, subtle light/white top → rich saturated color bottom, `05:48`, `06e_text_fx_05m48s.png`). | Change `fillStyle` to clean `180deg` vertical gradient (white/tinted top → rich fill bottom) with subtle inner bevel feel. |
| 2 | **Text Shadow / Edge** | Hard 4-step down-right 3D block extrude + `2px` dark `WebkitTextStroke` (`textStyle.tsx:40-52`). | **No hard dark stroke or block extrude.** Two-tier black drop shadow: tight readable shadow (`135°`, dist `10`, soft `8`, 100%) + wide ambient black halo (dist `0`, soft `200`, 85%) + rich `Deep Glow 3` (`07:34`, `10a_huesat_07m34s.png`). | Replace blocky 3D extrude & dark stroke with exact 2-tier black drop shadow (tight down-right + wide ambient halo) + multi-radius optical Deep Glow. |
| 3 | **Moving White Shine Bar** | Sliding vertical white highlight band across letters (`shineMask`, `textStyle.tsx:62-69`). | **Does not exist** in tutorial or any of the 3 shorts. | Remove `shineMask` from default deagzzz style (`shine: 0`). |
| 4 | **White-Stroked Red Emphasis Words** | Not supported — only flat color keywords. | **Signature accent style:** red/accent fill + **`4 px` crisp white stroke over fill** + red glow (`07:27`, `stroke_0895.png`; `s2_t14.5`, `s3_t16.5`, `s3_t31.0`). | Add `outline` / `red_outline` (or `~word` / `COLORS` suffix `:outline` / `outline` style token) rendering red/colored fill + crisp `4px` white stroke + colored glow. |
| 5 | **Italic Typography** | `italicFor = () => false` — everything forced upright (`textStyle.tsx:34`). | **`LEMON MILK Bold Italic`** used on `*ACTION*` captions, hype/money words, and outlined emphasis (and optionally all captions). | Support `italic` per-line and per-word in `XSLine`, defaulting `*ACTION*` captions and `:italic` / outlined-italic words to `Bold Italic`. |
| 6 | **Caption Font Size & Palette** | `size: 53`, pastel lightened colors (`green: #72ff62`, `yellow: #fff65c`, `red: #ff4048`). | **`59–65 px`** (60 px default at 1080w), vivid neon palette (`yellow: #F9E504`, `green: #1CFB14`, `red: #FF2E16`, `cyan: #2CF2FF`, `pink: #FF4DF0`). | Bump default `size` to `60`, tracking `0.08`, and update palette to measured vivid deagzzz hex values. |
| 7 | **Caption Reveal & Exit** | Speech words pop in abruptly (`0 -> 1` in 1 frame); no caption scale-in or fade-out; constant linear `grow(t)` (`XSF.tsx:85-96`). | Speech words **fade in softly** (`~0.10 s`); captions ease-in `90% → 100%` (`0.33 s`), gently float (`BCC+Camera Shake` subtle drift), and **fade out** (`0.25 s`) at phrase end (`08:05`, `hue_0971.png`). | Add soft per-word fade-in (3 frames), smooth caption entrance scale (`0.92 → 1.0`) + subtle organic float + clean short exit fade-out (`0.18 s`). |
| 8 | **Text Pop-Bounce, Shake & Hue-Shift** | None of these exist in `XSF.tsx`. | **Pop-Bounce** (`40% → 150% → 90% → 100%` in `0.25 s`, `08:42–09:05`), **Impact `S_Shake`** (`0.30 → 0.00`, `20 Hz`, `07:50`), **Continuous `Hue/Saturation` color shift** (`0° → +165°`, `08:05–08:22`). | Add `anim: 'pop' | 'type' | 'fade'`, `shake: true`, and `hueShift: number` (degrees) support to `action` / `caption` / new `callout` fx! |
| 9 | **White Flash Transition** | `punch` is 1 posterized B&W frame + 1 white frame (`XSF.tsx:121-124`); no exponential white-solid flash. | **`White Solid` opacity `100% → 0%` over `0.23–0.35 s`** with steep exponential ease-out (`07:06`, `08b_flashgraph_07m06s.png`; `short1` `10.22 s`). | Add `kind: 'whiteflash'` (and improve `enter: 'white'`) using a clean white solid with steep exponential ease-out (`exp(-10*t)` over ~0.30 s). |
| 10 | **Color Flash Blur + Decay** | `Flash` tints color (`mixBlendMode: 'color'` + `'screen'`) with no blur and slightly long red tail (`0.7 s`). | Color flashes hit with **heavy blur + full saturation** on frame 0 and decay over **`0.40–0.50 s`** (`short1` `1.48 s`, `short3` `8.68 s`). | Add synced brief flash blur decay in `CamFX` and tune flash decay rate to `0.45 s`. |
| 11 | **B&W + Blur Shot Entrance** | `ENTER_N = 7` frames @ 24fps (`0.29 s`), linear slow zoom `1 → 1.05`. | Smoother **`~0.50–0.55 s`** B&W+blur settle (`short3` `35.2 s`) + **exponential front-loaded zoom-in** (`102% → 110%`, `06:26`, `07b_graph_06m26s.png`) + subtle handheld camera float (`BCC+Camera Shake`). | Smooth `ENTER_N` to `0.45–0.50 s` (11–12 frames @ 24fps) with cubic ease-out, add exponential ease-out shot push-in, and optional subtle handheld `camFloat` on clips! |
| 12 | **Circular Spotlight Dim** | Does not exist. | Duplicate footage, bottom at `50%` opacity (dimmed), top masked with circular **Ellipse Mask** (`04:27–04:53`, `06e_text_fx_05m48s.png`). | Add new fx `kind: 'spotlight'` (radial dark vignette/mask darkening everything outside `(x, y, rx, ry)` to 50% brightness, with optional face-tracking keyframes!). |
| 13 | **Curved Red Sticker Arrow** | Only thin red ellipse `circle` exists (`XSF.tsx:127-135`). | Bold **curved red sticker arrow with white outline + glow**, positioned & rotated toward subject (`04:58`, `spotfx_0587.png`; `short1` `10.5 s`, `26.0 s`). | Add new fx `kind: 'arrow'` (crisp SVG curved red sticker arrow with white outline, glow, pop-in animation, `x`, `y`, `rot`, `size`, `flip`). |
| 14 | **Person Tag with Down-Triangle** | `tag` is only a fixed small white text above `capY` (`XSF.tsx:145-152`). | Colored glowing name (`ISHOWSPEED`, `LA KNIGHT`) + **matching glowing down-triangle (`▼`)**, optionally face-tracked (`short1` `29 s`, `short2` `0.5 s`). | Add new fx `kind: 'label'` (or upgrade `tag` + add `label`) with color, glowing `▼` pointer, and optional source-space `keys` tracking like `circle`! |
| 15 | **Slow-Mo / Freeze Support** | Only manual prebuilt `raw` clips; no declarative freeze or slow-mo option. | `Freeze on Last Frame` (`01:40`) and `Time Stretch 500%` (`01:58`) with frame blending. | Add `freeze` / `slowmo` helper support in `build_xsf.py` (using ffmpeg `minterpolate`/`setpts` or freeze-frame clip) so projects can declare them cleanly. |
| 16 | **Grade / Quality Fix** | `c1.py` uses light `eq=contrast=1.04:saturation=1.06,cas=strength=0.5`. | Topaz Proteus + AE large-radius Unsharp Mask (`Radius 10`) + `S_Sharpen` micro-contrast clarity (`03:58`, `10:08–10:12`). | Document recommended `DEAGZZZ_GRADE` ffmpeg filter chain (`hqdn3d`, subtle S-curve, vibrance/saturation, clarity unsharp + CAS) and expose it as a default/helper in `build_xsf.py`. |

---

## Part 4: Standing Preferences & Intentional Conflicts

Per Rule 6 of `analysis/NEON_TASK_DEAGZZZ.md`, the following standing preferences are **preserved as defaults** even where `@deagzzzshorts` or the tutorial differs:

1. **No effect in the first second:** Deagzzz frequently drops flashes/typed titles/tags in `0.0–1.5 s` (`short1` `0.0 s`, `short2` `0.5 s`, `short3` `0.0 s`). **Our rule:** keep `clips[0].enter = None`, keep `Title` clean and unanimated at frame 0, and avoid flashes/shakes/spotlights before `t = 1.0 s`.
2. **Title hook on top, captions at the bottom:** Deagzzz places captions dead-center (`Y = 46–54%`) and has no top title hook. **Our rule:** keep `title` at the top (`y ≈ 180–220` in 1920h) and `CAP_Y` in the lower third (`y ≈ 1380–1460` in 1920h), while applying the exact deagzzz typography/glow/animation style to both.
3. **Text inside the frame:** Keep `lineFit` clamping text within `60 px` horizontal safe margins (accounting for pop-bounce peak or subtle float).
4. **No cut-off speech & lip sync:** Keep `build_xsf.py` vocal-stem word snapping (`snap_in`/`snap_out`) and `'sync'` clips.
5. **No stray clips:** Keep clean frame-accurate cuts.
6. **No end card, so the clip loops:** Tutorial & all 3 shorts fade to black over slow-mo with an outro emoji. **Our rule:** do NOT add a fade-to-black end card by default so Shorts loop seamlessly.
7. **Few SFX & non-funk, not-too-loud music:** Tutorial uses slowed phonk (`Montagem Lunar Celestia 1.0 (Slowed)`) and deagzzz masters hot (`-11.5 LUFS`, music only `~3–4 dB` under voice). **Our rule:** keep `AUTO_SFX = False` by default (use targeted manual SFX like `camflash.mp3`, `swoosh.mp3`, `ding.mp3`), keep `loudnorm=I=-14`, and keep non-funk music auto-leveled comfortably under speech (`rel_db` `-10` to `-15`).
8. **Decent 1080p:** Keep `1080×1920` output with CRF 14 intermediate graded clips and crisp typography.
