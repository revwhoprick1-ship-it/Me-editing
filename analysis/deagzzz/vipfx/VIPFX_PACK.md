# IshowSpeed Editing Pack by @vipfxofficial — Complete Decoded Spec & Kit Mapping

House editing kit decoded from `footage/packs/IshowSpeed Editing Pack by @vipfxofficial/` (media gitignored). Replaces the `poori` pack as the primary house kit while keeping legacy presets intact for `a1`–`a4`.

Raw XML dumps (every layer, effect, parameter, keyframe, easing curve, and parent null):
- `analysis/deagzzz/vipfx/TEXTS_DUMP.md` & `TEXTS_DUMP.json` (1080×1350, 60 fps, 14.515 s, 13 layers, 62 effects, 69 keyframes)
- `analysis/deagzzz/vipfx/CC_SHAKE_1_DUMP.md` & `CC_SHAKE_1_DUMP.json` (1080×1350, 60 fps, 8.016 s, 30 layers, 87 effects, 76 keyframes)
- `analysis/deagzzz/vipfx/CC_SHAKE_2_DUMP.md` & `CC_SHAKE_2_DUMP.json` (1080×1350, 60 fps, 8.016 s, 33 layers, 62 effects, 30 keyframes)
- Side-by-side verification stills: `out/vipfx_verify/SHEET_VIPFX_SIDE_BY_SIDE.jpg`, `SHEET_VIPFX_TEXTS.jpg`, `SHEET_VIPFX_CC_MOTION.jpg`, and `sbs_*.png`.

---

## 1. Fonts Installed (`public/fonts/lemonmilk/`)

All 8 LEMON MILK `.otf` weights from the pack are installed in `public/fonts/lemonmilk/` and registered in `xsFontFaces` (`src/xs/textStyle.tsx`):

| Family Name (`textStyle.tsx`) | Weight / Style | File | Used In XML |
|---|---|---|---|
| `LemonMilk` / `LemonMilkBold` | 700 normal | `LEMONMILK-Bold.otf` | House bold captions |
| `LemonMilk` | 700 italic | `LEMONMILK-BoldItalic.otf` | Bold italic emphasis |
| `LemonMilk` | 500 normal | `LEMONMILK-Medium.otf` | Texts L5 (`REALIZATION`) |
| `LemonMilk` | 500 italic | `LEMONMILK-MediumItalic.otf` | Texts L0, L1, L2, L4, L6, L7 |
| `LemonMilk` | 400 normal | `LEMONMILK-Regular.otf` | Clean regular captions |
| `LemonMilk` | 400 italic | `LEMONMILK-RegularItalic.otf` | Texts L3 (`COLOR CHANGE`) |
| `LemonMilk` | 300 normal | `LEMONMILK-Light.otf` | Subtle light titles |
| `LemonMilk` | 300 italic | `LEMONMILK-LightItalic.otf` | Texts L5 alternate / sub-labels |

---

## 2. Text Presets (`Texts like deadzzzshorts by © vipfxofficial .xml`)

Implemented in `src/xs/textStyle.tsx` (`resolvePooriStyle` / `XSLine`), `src/xs/pooriMath.ts`, and `src/xs/XSF.tsx` (`Action` + `Caption`).

| Kit Preset ID | Source XML Layer | Font & Weight | Core Visual Look | Keyframed Animation & Easing | Default Color / Override |
|---|---|---|---|---|---|
| `vipfx_text` | Default house caption | `LEMONMILK-MediumItalic` (500i) | Bright deagzzz yellow (`#fdf418`) / white speech with diagonal `135°` light stripes, top bevel highlight, inner glow + two-tier black shadow | Smooth micro-zoom + tracking settle (`EASE_VIPFX_SCALE_UP`) | `#fdf418` yellow default (orange `#ff8e00` optional) |
| `vipfx_text_popup` | L0 `POP UP TEXT` (`0.00–1.50 s`) | `LEMONMILK-MediumItalic` (500i) | Vivid cyan-blue (`#0092c7`), diagonal light shine, crisp glow & dark drop shadow | Elastic pop-up `0.76 -> 1.00` over `0.325 s` (`elasticEase`, amp `0.358`, period `0.135`) + `3 px` settle blur | `#0092c7` (respects token color) |
| `vipfx_text_scale` | L1 `TEXT SCALE UP` (`1.50–3.00 s`) | `LEMONMILK-MediumItalic` (500i) | Bright yellow (`#fdf418`, matching `short1` `RKO ON THE TABLE!`), `135°` animated glossy light stripes (`stripes`), deep bevel + bloom | Cubic scale-up `0.65 -> 1.00` over `0.37 s` (`EASE_VIPFX_SCALE_UP`) + `y` slide settle | `#fdf418` (orange `#ff8e00` optional) |
| `vipfx_text_fade` | L2 `FADE IN TEXT` (`3.00–4.50 s`) | `LEMONMILK-MediumItalic` (500i) | Deep orange-red (`#cd2d00`) with warm inner bloom & dark shadow | Opacity fade-in + `tracking` expansion `0 -> +4 px` + subtle blur dissolve (`EASE_VIPFX_FADE`) | `#cd2d00` |
| `vipfx_text_colorchange` | L3 `COLOR CHANGE` (`4.50–6.00 s`) | `LEMONMILK-RegularItalic` (400i) | Continuous 9-stop RGB spectrum cycle (`VIPFX_RAINBOW_STOPS`: cyan -> green -> lime -> yellow -> orange -> red -> magenta -> purple -> blue) | Scale `0.87 -> 1.00` over `0.58 s` (`EASE_VIPFX_COLOR_SCALE`) + continuous rainbow fill/glow | 9-stop `sampleVipfxRainbow(t)` |
| `vipfx_text_money` | L4 `MONEY TEXT` (`6.00–7.50 s`) | `LEMONMILK-MediumItalic` (500i) | Punchy magenta/pink (`#ff009d`) or money green with **double-bevel specular rim** + rich neon glow | Elastic **slam-down** `1.42 -> 1.00` over `0.458 s` (`elasticEase`, amp `0.354`, period `0.140`) | `#ff009d` (respects `green` / `yellow` token) |
| `vipfx_text_realization` | L5 `REALIZATION` (`7.50–9.00 s`) | `LEMONMILK-Medium` (500) / `LightItalic` | Electric royal-blue (`#2266ff`) glow with subtle organic wave-warp shimmer (`wavewarp`) | Slow cinematic drift + gentle scale breath (`EASE_VIPFX_REALIZATION`) | `#2266ff` |
| `vipfx_text_texture` | L6 `TEXTURE TEXT` (`9.00–10.50 s`) | `LEMONMILK-MediumItalic` (500i) | Red/white turbulent organic texture fill (`turbulence2` SVG fractal overlay) + fiery red aura | Smooth zoom `0.87 -> 1.00` over `0.74 s` (`EASE_TEXT_ZOOM_74`) | `#ff2a1a` + white noise glaze |
| `vipfx_text_stroke` | L7 `TEXT WITH STROKE` (`10.50–12.00 s`) | `LEMONMILK-MediumItalic` (500i) | Pure vivid red fill (`#ff0000`) + crisp `2.5 px` white outline (`Stroke Over Fill`) + red bloom (exact match to `short5` `WOULD'VE CAME`) | Quick crisp pop-in + clean glow pulse | `#ff0000` fill + `#ffffff` stroke |
| `vipfx_circle` | L8 `CIRCLE EFFECT` (`12.00–14.51 s`) | SVG vector (23-ray sunburst) | Rotating 23-wedge neon orange (`#ff7200`) sunburst ring with triple layered glow (`drop-shadow`) | Rotation `5.49° -> 108.66°` (`EASE_VIPFX_CIRCLE`), `kind="vipfx_circle"` | `#ff7200` (customizable via `color`) |

---

## 3. Color Correction & Shake Presets (`CC + SHAKE #1` & `#2`)

Implemented in `tools/xs/build_xsf.py` (`GRADE`), `src/xs/pooriMath.ts` (`evalVipfxShake1`, `evalVipfxShake2`), and `src/xs/XSF.tsx` (`vipfx_cc`, `vipfx_shake1`, `vipfx_shake2`).

| Kit Name | Source XML | Grade / Motion Behavior | Usage |
|---|---|---|---|
| `GRADE="vipfx_cc1"` | `CC + SHAKE #1` L3–L13 | Pre-render ffmpeg grade: light `hqdn3d`, glossy S-curve (`0.05/0.025`, `0.50/0.52`, `0.86/0.93`), `contrast=1.10`, `saturation=1.14`, subtle cool-clarity `unsharp` + `cas=0.52` | Clean glossy Speed/deagzzz base look across all shots |
| `GRADE="vipfx_cc2"` | `CC + SHAKE #2` L3–L9 | Pre-render ffmpeg grade: richer shadows + warm-highlight / cool-shadow split (`curves`), `contrast=1.12`, `saturation=1.10`, `cas=0.55` | Deeper dramatic base look |
| `kind="vipfx_cc"` (`mode="cc1"`) | `CC + SHAKE #1` L3–L13 | Live overlay glaze: contrast/sat pop + bottom vignette multiply + crisp sky-blue top highlight glaze | Use on beat segments (`t >= 1.0 s`) |
| `kind="vipfx_cc"` (`mode="cc1_aura"`) | `CC + SHAKE #1` L20–L25 | Warm golden-peach radial aura bloom (`screen`) + soft-light lift (no banding) | Emotional / wholesome payoff beats |
| `kind="vipfx_cc"` (`mode="cc2"`) | `CC + SHAKE #2` L3–L9 | Warm-top / cool-bottom `soft-light` + subtle upper-left violet optical bloom (`rgba(140,30,246,0.16)`) | Story / buildup segments |
| `kind="vipfx_cc"` (`mode="cc2_dark"`) | `CC + SHAKE #2` L11–L25 | High-contrast dramatic dark grade (`saturate(0.82)`, bottom multiply shadow + subtle crimson center vignette) | Punchline / serious realization beats |
| `kind="vipfx_shake1"` | `CC + SHAKE #1` L0–L2 (`2.016 s`) | Multi-axis damped harmonic shake (`x/y` swing + `±2.8°` roll + front-loaded `1.16 -> 1.00` zoom punch + exposure flash + directional blur + mirrored edges) | Big cut impacts & beat drops |
| `kind="vipfx_shake2"` | `CC + SHAKE #2` L0–L2 + `Null 1` (`2.016 s`) | Snappier parent-null displacement shake (`±28 px` kick + fast decay blur + crisp exposure lift + mirrored edges) | Rapid emphasis hits & cut transitions |

---

## 4. Transitions (`kind="vipfx_trans"`) & Snow Overlay (`kind="overlay"`)

All **44** transition clips in the pack (`21` in `Blue & Green Transitions`: `01–11, 13–22` — note `12.mp4` is absent from the source zip — and `23` in `Purple & GoldTransitions`: `01–23`) were probed and contact-sheeted (`out/vipfx_verify/trans_sheets/{bluegreen,purplegold}_sheet.jpg`).
- **Visual nature:** 100% are optical prism / light-leak sweeps rendered on pure `#000000` black (no chroma green screen or alpha channel needed).
- **Conversion:** Trimmed leading/trailing dead black padding, resized to 1280×720 H.264 30 fps (`+faststart`) into `public/xs/vipfx/trans/{bluegreen,purplegold}/NN.mp4` (`13 MB` total including `snow.mp4`).
- **Kit usage:** `dict(kind="vipfx_trans", pack="bluegreen"|"purplegold", n=<id>, at=<cut_sec>)`. `build_xsf.py` automatically looks up `peak_s` and `dur` from `TRANSITIONS_CATALOG.json`, centers the brightest peak frame directly on `at`, clamps `t0 >= 1.0 s` (never leaking into the first second), and renders with `mixBlendMode: "screen"`.
- **Snow overlay:** `Falling Snow Realistic Overlay .mp4` converted to `public/xs/vipfx/snow.mp4` (1280×720 H.264 30 fps, pure black background -> `mixBlendMode: "screen"`). Use via `dict(kind="overlay", src="xs/vipfx/snow.mp4", t0=..., t1=..., opacity=0.65)`.

### Blue & Green Transitions (`pack="bluegreen"`, 21 clips)
| ID | File | Trimmed Dur (s) | Peak Offset `peak_s` (s) | Peak Luma | Blend |
|---|---|---|---|---|---|
| 01 | `xs/vipfx/trans/bluegreen/01.mp4` | 0.767 | 0.550 | 170.0 | `screen` |
| 02 | `xs/vipfx/trans/bluegreen/02.mp4` | 0.892 | 0.217 | 186.7 | `screen` |
| 03 | `xs/vipfx/trans/bluegreen/03.mp4` | 0.309 | 0.050 | 114.6 | `screen` |
| 04 | `xs/vipfx/trans/bluegreen/04.mp4` | 0.434 | 0.217 | 182.2 | `screen` |
| 05 | `xs/vipfx/trans/bluegreen/05.mp4` | 0.392 | 0.133 | 128.4 | `screen` |
| 06 | `xs/vipfx/trans/bluegreen/06.mp4` | 0.676 | 0.175 | 195.0 | `screen` |
| 07 | `xs/vipfx/trans/bluegreen/07.mp4` | 0.792 | 0.459 | 209.2 | `screen` |
| 08 | `xs/vipfx/trans/bluegreen/08.mp4` | 1.009 | 0.751 | 194.1 | `screen` |
| 09 | `xs/vipfx/trans/bluegreen/09.mp4` | 1.101 | 0.550 | 119.0 | `screen` |
| 10 | `xs/vipfx/trans/bluegreen/10.mp4` | 2.261 | 1.343 | 117.0 | `screen` |
| 11 | `xs/vipfx/trans/bluegreen/11.mp4` | 0.976 | 0.384 | 175.0 | `screen` |
| 13 | `xs/vipfx/trans/bluegreen/13.mp4` | 1.310 | 0.133 | 202.4 | `screen` |
| 14 | `xs/vipfx/trans/bluegreen/14.mp4` | 0.309 | 0.092 | 125.7 | `screen` |
| 15 | `xs/vipfx/trans/bluegreen/15.mp4` | 0.434 | 0.092 | 190.2 | `screen` |
| 16 | `xs/vipfx/trans/bluegreen/16.mp4` | 0.434 | 0.133 | 232.8 | `screen` |
| 17 | `xs/vipfx/trans/bluegreen/17.mp4` | 0.809 | 0.592 | 236.0 | `screen` |
| 18 | `xs/vipfx/trans/bluegreen/18.mp4` | 0.767 | 0.509 | 171.5 | `screen` |
| 19 | `xs/vipfx/trans/bluegreen/19.mp4` | 0.892 | 0.592 | 228.3 | `screen` |
| 20 | `xs/vipfx/trans/bluegreen/20.mp4` | 0.309 | 0.133 | 137.9 | `screen` |
| 21 | `xs/vipfx/trans/bluegreen/21.mp4` | 0.434 | 0.133 | 167.5 | `screen` |
| 22 | `xs/vipfx/trans/bluegreen/22.mp4` | 0.676 | 0.217 | 228.3 | `screen` |

### Purple & Gold Transitions (`pack="purplegold"`, 23 clips)
| ID | File | Trimmed Dur (s) | Peak Offset `peak_s` (s) | Peak Luma | Blend |
|---|---|---|---|---|---|
| 01 | `xs/vipfx/trans/purplegold/01.mp4` | 0.767 | 0.550 | 172.5 | `screen` |
| 02 | `xs/vipfx/trans/purplegold/02.mp4` | 0.892 | 0.217 | 191.4 | `screen` |
| 03 | `xs/vipfx/trans/purplegold/03.mp4` | 0.309 | 0.050 | 116.9 | `screen` |
| 04 | `xs/vipfx/trans/purplegold/04.mp4` | 0.434 | 0.217 | 185.9 | `screen` |
| 05 | `xs/vipfx/trans/purplegold/05.mp4` | 0.392 | 0.133 | 132.3 | `screen` |
| 06 | `xs/vipfx/trans/purplegold/06.mp4` | 0.676 | 0.175 | 199.6 | `screen` |
| 07 | `xs/vipfx/trans/purplegold/07.mp4` | 0.792 | 0.459 | 211.4 | `screen` |
| 08 | `xs/vipfx/trans/purplegold/08.mp4` | 1.009 | 0.751 | 197.9 | `screen` |
| 09 | `xs/vipfx/trans/purplegold/09.mp4` | 1.101 | 0.550 | 124.1 | `screen` |
| 10 | `xs/vipfx/trans/purplegold/10.mp4` | 2.261 | 1.343 | 118.7 | `screen` |
| 11 | `xs/vipfx/trans/purplegold/11.mp4` | 0.976 | 0.384 | 182.0 | `screen` |
| 12 | `xs/vipfx/trans/purplegold/12.mp4` | 1.919 | 0.667 | 227.5 | `screen` |
| 13 | `xs/vipfx/trans/purplegold/13.mp4` | 1.310 | 0.133 | 206.8 | `screen` |
| 14 | `xs/vipfx/trans/purplegold/14.mp4` | 0.309 | 0.092 | 127.4 | `screen` |
| 15 | `xs/vipfx/trans/purplegold/15.mp4` | 0.434 | 0.175 | 193.3 | `screen` |
| 16 | `xs/vipfx/trans/purplegold/16.mp4` | 0.434 | 0.133 | 234.7 | `screen` |
| 17 | `xs/vipfx/trans/purplegold/17.mp4` | 0.809 | 0.592 | 237.4 | `screen` |
| 18 | `xs/vipfx/trans/purplegold/18.mp4` | 0.767 | 0.509 | 174.1 | `screen` |
| 19 | `xs/vipfx/trans/purplegold/19.mp4` | 0.892 | 0.592 | 230.3 | `screen` |
| 20 | `xs/vipfx/trans/purplegold/20.mp4` | 0.309 | 0.133 | 140.8 | `screen` |
| 21 | `xs/vipfx/trans/purplegold/21.mp4` | 0.842 | 0.133 | 172.5 | `screen` |
| 22 | `xs/vipfx/trans/purplegold/22.mp4` | 0.676 | 0.217 | 230.0 | `screen` |
| 23 | `xs/vipfx/trans/purplegold/23.mp4` | 1.802 | 1.501 | 235.0 | `screen` |

---

## 5. Sound Effects (`public/xs/sfx/vipfx/`, 120 files) & Pack Music (2 songs)

**Rule Update (Task 7):** `build_xsf.py` allows SFX strictly from `public/xs/sfx/vipfx/` (preferred) and `public/xs/sfx/mi/` (myinstants fallback), and raises `ValueError` for anything else. Generated/synthesized SFX remain strictly banned.

### Full-Length Songs Moved to `BGSONGS/` (NOT SFX)
| Original File | Destination | Duration | Notes |
|---|---|---|---|
| `LOS VOLTAJE (Slowed) - Sayfalse.mp3` | `public/resources/EDITING RESOURCES/BGSONGS/LOS VOLTAJE (Slowed) - Sayfalse.mp3` | 105.09 s | Moved out of SFX per rule |
| `SEMPERO (Ultra Slowed) - QMIIR.mp3` | `public/resources/EDITING RESOURCES/BGSONGS/SEMPERO (Ultra Slowed) - QMIIR.mp3` | 173.64 s | Moved out of SFX per rule |

### `AUTO_SFX = "deagzzz"` Default Mapping (Pack-First)
| Trigger Event | Primary `vipfx` Sound (`ss` onset trim) | Role |
|---|---|---|
| Shot cut / `vipfx_trans` | `swoosh.mp3` (`ss=0.14`), `swoosh_2.mp3` (`ss=0.12`), `whoosh_wind.mp3` (`ss=0.05`) | `whoosh` |
| `vipfx_shake1` / `vipfx_shake2` / red flash | `punch.mp3` (`ss=2.02`) / `explosion.mp3` (`ss=0.26`) | `impact` |
| `whiteflash` / `lightleak` | `camera_flash.mp3` (`ss=0.06`) | `camera_flash` |
| Green / yellow flash | `correct_ding.mp3` (`ss=1.88`) / `ta_da.mp3` (`ss=0.20`) | `ding_bell` |
| Money / purchase callout | `cha_ching_money.mp3` (`ss=2.88`) / `cash_money.mp3` (`ss=1.22`) | `money` |
| Action pop / `vipfx_circle` / alert | `pop.mp3` (`ss=2.92`) / `minecraft_click_cropped.mp3` (`ss=0.00`) / `twitch_alert.mp3` (`ss=1.08`) | `pop_click` / `alert` |

### Complete 120-File `vipfx` SFX Catalog (Grouped by Role)

#### `whoosh` (11 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `fast_rocket_whoosh_1714.mp3` | 4.78 | — | fast-rocket-whoosh-1714.mp3 |
| `main_swoosh.mp3` | 1.42 | 0.20 s | Main Swoosh @adobebasics.wav |
| `sfx_riser_metallic_transition.mp3` | 5.35 | — | SFX - Riser Metallic (Transition).mp3 |
| `swoosh.mp3` | 0.74 | 0.14 s | SWOOSH.mp3 |
| `swoosh_06_351021.mp3` | 1.13 | 0.12 s | swoosh-06-351021.mp3 |
| `swoosh_2.mp3` | 0.77 | 0.12 s | SWOOSH #2.mp3 |
| `transition_sfx.mp3` | 3.74 | — | transition-sfx.mp3 |
| `whoosh.mp3` | 3.67 | 0.00 s | Whoosh Sound Effect @adobebasics.mp3 |
| `whoosh_sounds_1.mp3` | 49.49 | — | Whoosh Sounds-1 @adobebasics.mp3 |
| `whoosh_wind.mp3` | 0.70 | 0.05 s | whoosh-wind.mp3 |
| `woosh.mp3` | 4.13 | — | woosh.mp3 |

#### `impact` (14 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `belt_whoop.mp3` | 1.13 | — | belt whoop.mp3 |
| `bone_break_crack.mp3` | 3.05 | — | Bone Break Crack Snap Sound Effect (original)(720P_HD).mp4 |
| `bonk.mp3` | 0.58 | 0.06 s | Bonk.MP3 |
| `explosion.mp3` | 2.93 | 0.26 s | Explosion - Sound - SR.mp3 |
| `football_kick.mp3` | 5.64 | — | FOOTBALL KICK SOUND EFFECT _ FIFA WORLD CUP(1080P_HD).mp4 |
| `metal_pipe_hit.mp3` | 3.22 | — | metal-pipe-hit.mp3 |
| `minecraft_fall_damage_crack.mp3` | 2.04 | — | Minecraft Fall Damage (Crack) - Sound Effect (HD) ( 160kbps ).mp3 |
| `minecraft_hit_sfx.mp3` | 1.10 | — | minecraft-hit-sfx.mp3 |
| `punch.mp3` | 3.07 | 2.02 s | Punch Sound Effect(480P).mp4 |
| `slap.mp3` | 3.53 | — | Slap.mp3 |
| `sword.mp3` | 4.44 | — | Sword Sound Effect(1080P_HD).mp4 |
| `tactical_nuke_sound_mw2.mp3` | 17.78 | — | Tactical Nuke Sound MW2.mp3 |
| `whip_crack.mp3` | 1.10 | 0.24 s | Whip crack.MP3 |
| `wtf_boom.mp3` | 9.53 | — | WTF BOOM.mp3 |

#### `money` (2 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `cash_money.mp3` | 4.32 | 1.22 s | Cash_Money Sound Effect(1080P_HD).mp4 |
| `cha_ching_money.mp3` | 5.28 | 2.88 s | Cha-Ching_ Money SOUND ( HD ) THE LUCKY SOUND(1080P_HD).mp4 |

#### `camera_flash` (1 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `camera_flash.mp3` | 2.14 | 0.06 s | Camera flash sound effect(720P_HD).mp4 |

#### `ding_bell` (4 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `bing_bing_bang.mp3` | 8.69 | — | Bing bing bang.mp3 |
| `correct_ding.mp3` | 5.76 | 1.88 s | Correct Ding - Sound effect (HD)(1080P_HD).mp4 |
| `ta_da.mp3` | 1.87 | 0.20 s | Ta Da - Sound - SR.mp3 |
| `taco_bell_bong_sfx.mp3` | 1.94 | 0.04 s | taco-bell-bong-sfx.mp3 |

#### `pop_click` (4 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `minecraft_click_cropped.mp3` | 0.24 | 0.00 s | minecraft-click-cropped.mp3 |
| `mouse_click.mp3` | 1.13 | — | Mouse click sound effectcomputer mouse click sound effectkeyboard and mouse click sound effect.mp3 |
| `pop.mp3` | 7.51 | 2.92 s | Pop Sound Effect_ __FREE TO DOWNLOAD__(1080P_HD).mp4 |
| `squeak.mp3` | 2.81 | — | Squeak.mp3 |

#### `alert` (9 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `among_us_sus.mp3` | 5.50 | — | Among us Sus.mp3 |
| `brainrot_alarm.mp3` | 6.36 | — | brainrot alarm.mp3 |
| `iphone_ringtone.mp3` | 9.22 | — | Iphone Ringtone.mp3 |
| `samsung_ring_tone.mp3` | 1.94 | — | Samsung Ring Tone.MP3 |
| `shocked.mp3` | 5.14 | 1.58 s | Shocked Sound Effect(1080P_HD).mp4 |
| `twitch_alert.mp3` | 4.90 | 1.08 s | Twitch Alert Sound Effect(1080P_HD).mp4 |
| `warning.mp3` | 5.50 | — | Warning.mp3 |
| `windows_11_startup_sound.mp3` | 4.20 | — | Windows 11 Startup Sound.mp3 |
| `windows_error.mp3` | 1.34 | — | Windows Error - Sound - SR.mp3 |

#### `riser` (3 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `drumroll.mp3` | 7.68 | — | Drumroll.mp3 |
| `riser.mp3` | 5.33 | — | Riser - Sound Effect (Free)(1080P_HD).mp4 |
| `suspense_1.mp3` | 8.14 | — | SUSPENSE #1.mp3 |

#### `typing` (3 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `keyboard_typing_sound_effect.mp3` | 10.10 | 0.00 s | keyboard-typing-sound-effect.mp3 |
| `typewriter.mp3` | 4.10 | — | Typewriter sound effecttypewriter soundtypewriter sound effect no copyrighttypewriter sound.mp3 |
| `typing.mp3` | 18.91 | — | Typing Sound Effect (no copyright)(360P).mp4 |

#### `crowd_reaction` (6 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `kids_cheering.mp3` | 5.09 | — | Kids Cheering - Gaming Sound Effect (HD) ( 160kbps ).mp3 |
| `sitcom_laughter_applause.mp3` | 30.05 | — | Sitcom Laughter Applause - Gaming Sound Effect (HD) ( 160kbps ).mp3 |
| `wow_2.mp3` | 3.41 | 0.00 s | wow_2.mp3 |
| `wrong_crowd_gasp.mp3` | 1.66 | — | wrong-crowd-gasp.mp3 |
| `yay.mp3` | 4.78 | — | YAY.mp3 |
| `yay_roblox.mp3` | 1.03 | — | yay-roblox.mp3 |

#### `cartoon_comedy` (15 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `awkward_anime.mp3` | 1.68 | — | Awkward Moment Anime Sound   Sound Effect for editing(360P).mp4 |
| `badum_tss.mp3` | 2.23 | — | Badum tss sound effectbadum badum badumbadum tssbadum tss sound effect no copyrightbadum tss.mp3 |
| `cartoon_slip.mp3` | 2.02 | — | Cartoon Slip - Gaming Sound Effect (HD) ( 160kbps ).mp3 |
| `cartoon_tire_screech.mp3` | 1.37 | — | CARTOON TIRE SCREECH.mp3 |
| `looney_tunes.mp3` | 297.55 | — | Looney Tunes.mp3 |
| `mario_jump_small.mp3` | 0.62 | — | Mario_jump-small.wav |
| `reverb_fart.mp3` | 7.06 | — | Reverb Fart - Sound Effect (HD) ( 160kbps ).mp3 |
| `rizz.mp3` | 1.37 | — | Rizz.MP3 |
| `rubber_duck.mp3` | 0.82 | — | RUBBER DUCK.mp3 |
| `sad_trombone.mp3` | 5.02 | — | Sad Trombone - Gaming Sound Effect (HD) ( 160kbps ).mp3 |
| `sad_violin.mp3` | 22.51 | — | Sad Violin - Sound Effect (HD).mp3 |
| `slipandfall_1.mp3` | 1.87 | — | slipandfall (1).mp3 |
| `snore_mimimimmii.mp3` | 3.41 | — | Snore mimimimmii.MP3 |
| `super_mario_64_yahoo_sound.mp3` | 1.73 | — | super-mario-64-yahoo-sound.mp3 |
| `uh_oh.mp3` | 1.44 | — | uh oh sound effectuh oh sound effect cartoonuh oh sound effect free downloaduh oh sound effect.mp3 |

#### `ambience` (4 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `99_days_in_forest_2.mp3` | 25.42 | — | 99 days in forest 2.mp3 |
| `clock_ticking.mp3` | 5.47 | — | Clock Ticking Sound Effect(1080P_HD).mp4 |
| `crickets.mp3` | 10.06 | — | Crickets.mp3 |
| `minecraft_cave_ambience.mp3` | 4.08 | — | Minecraft Cave Ambience - Sound Effect (HD)(1080P_60FPS).mp4 |

#### `meme_voice` (44 files)
| Slug (`public/xs/sfx/vipfx/`) | Dur (s) | Acoustic Onset `ss` | Original Pack Filename |
|---|---|---|---|
| `fortnite_chug_jug_sound.mp3` | 16.10 | — | FORTNITE CHUG JUG [SOUND].mp3 |
| `get_out_meme.mp3` | 4.46 | — | You need to GET OUT_ Meme Sound Effect(1080P_HD).mp4 |
| `go_crazy_go_stupid_meme_sound.mp3` | 11.74 | — | Go Crazy! Go Stupid! (Meme Sound) - Sound Effect .mp3 |
| `gta_v_wasted.mp3` | 7.51 | — | GTA V Wasted - Sound - SR.mp3 |
| `ha_gay.mp3` | 3.26 | — | HA GAY.mp3 |
| `hahaha_wtf_was_that.mp3` | 12.14 | — | HAHAHA WTF WAS THAT!.mp3 |
| `hello_muthafucka.mp3` | 3.10 | — | Hello Muthafucka.mp3 |
| `japanese_kuru_kuru.mp3` | 1.54 | — | Japanese kuru kuru.MP3 |
| `john_cena.mp3` | 11.69 | — | John Cena.mp3 |
| `no_god_please_no.mp3` | 16.30 | — | NO GOD! PLEASE NO! NOOOOO - Sound Effect - Free Download.mp3 |
| `no_god_please_no_2.mp3` | 9.31 | — | no-god-please-no-noooooooooo.mp3 |
| `nooo.mp3` | 2.28 | — | NOOO .mp3 |
| `obi_wan_hello_there.mp3` | 0.86 | — | obi-wan-hello-there.mp3 |
| `ohh_my_godd_what_da_helll.mp3` | 6.74 | — | Ohh my godd what da helll.MP3 |
| `ok_i_pull_up.mp3` | 7.25 | — | ok-i-pull-up.mp3 |
| `roblox_bye.mp3` | 1.30 | — | roblox-bye.mp3 |
| `roblox_woah.mp3` | 1.13 | — | roblox-woah.mp3 |
| `run.mp3` | 13.01 | — | Run sound effect.mp3 |
| `sheeeeeesh.mp3` | 1.78 | — | Sheeeeeesh.MP3 |
| `sorry_bro.mp3` | 1.44 | — | Sorry Bro - Sound - SR.mp3 |
| `spongebob_2_hours_later.mp3` | 60.02 | — | Spongebob 2 hours later (complete) sound effectspongebob 2 hours later meme.mp3 |
| `suiiiiiii.mp3` | 6.29 | — | suiiiiiii.mp3 |
| `tiktok_core.mp3` | 0.74 | — | TikTok Core Sound Effect(1080P_HD).mp4 |
| `to_infinity_and_beyond.mp3` | 3.14 | — | TO INFINITY AND BEYOND.mp3 |
| `tuco_get_out_1.mp3` | 1.06 | — | tuco-get-out (1).mp3 |
| `wait_a_minute_who_are_you.mp3` | 6.91 | — | wait-a-minute-who-are-you.mp3 |
| `wait_wait_wait_wait_waait_hell.mp3` | 4.03 | — | wait wait wait wait waait hell.MP3 |
| `wasted_gta.mp3` | 7.87 | — | wasted gta.mp3 |
| `we_like_fortnite_meme.mp3` | 18.84 | — | We like fortnite meme.mp3 |
| `we_ll_be_right_back.mp3` | 2.93 | — | We_ll Be Right Back - Sound - SR.mp3 |
| `weeeee.mp3` | 6.62 | — | WEEEEE - Sound - SR.mp3 |
| `welcome_to_the_party.mp3` | 64.97 | — | welcome to the party.mp3 |
| `what_da_dog_doin.mp3` | 1.20 | — | What da dog doin.MP3 |
| `where_is_my_super_suit.mp3` | 4.03 | — | WHERE IS MY SUPER SUIT - Sound Effect (HD) ( 160kbps ).mp3 |
| `why_you_bully_me.mp3` | 2.11 | — | Why You Bully Me - Sound Effect (HD) ( 160kbps ).mp3 |
| `woah_roblox.mp3` | 1.15 | — | woah-roblox.mp3 |
| `wtf_sound.mp3` | 1.44 | — | WTF sound.MP3 |
| `wtf_was_that_gaming.mp3` | 2.04 | — | What in the F_ck was that_ - Gaming Sound Effect (HD) ( 160kbps ).mp3 |
| `yeet.mp3` | 1.18 | — | YEET - Sound - SR.mp3 |
| `yes_sir_yes_sirrrr.mp3` | 2.04 | — | yes sir yes sirrrr.MP3 |
| `yessir.mp3` | 7.10 | — | Yessir Sound Effect.mp3 |
| `you_better_stop_0rggtbi.mp3` | 5.59 | — | you-better-stop_0RgGtbi.mp3 |
| `you_suck.mp3` | 1.70 | — | YOU SUCK.mp3 |
| `zesty_get_out.mp3` | 1.03 | — | zesty-get-out.mp3 |
