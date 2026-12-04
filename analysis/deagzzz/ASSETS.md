# deagzzzshorts Pass 2 — Verified Asset Catalog

Every font, SFX, overlay/effect, and background song reverse-engineered from `footage/deagzzz/tutorial.mp4` and 7 top `@deagzzzshorts` videos (`short1.mp4`–`short7.mp4`), with source URL, license, match evidence, and local path.

---

## 1. Fonts

| # | Font Family | Weights / Styles Used | Where Observed (Frames & Timestamps) | Source URL | License | Local Path |
|---|---|---|---|---|---|---|
| 1 | **LEMON MILK** (by MARSNEV) | Bold (700), Bold Italic (700i), Medium (500) | Tutorial Character panel (`01:20` `tut_crops/01b_char_panel_01m20s.png`, `07:27` `tut_crops3/stroke_0895.png`, `10:02` `tut_crops/12b_outro_10m02s.png`); speech & emphasis captions in `short2`–`short7` (`deep/font_s2_speech.png`, `deep/font_s3_1250.png`, `deep2/font_s4_cap_mongolia.png`, `deep2/font_s5_hdr_meanwhile.png`, `deep2/font_s6_cap_hard.png`, `deep2/font_s7_cap_hospital.png`); lower-left `DEAGZZZSHORTS` watermark in `short4`–`short7` | https://www.dafont.com/lemon-milk.font | Free for personal use; commercial license available from MARSNEV (dafont) | `public/fonts/lemonmilk/LEMONMILK-{Bold,BoldItalic,Medium,MediumItalic,Regular,RegularItalic,Light,LightItalic}.otf` |
| 2 | **Rubik** (by Philipp Hubert & Sebastian Fischer) | Bold Italic (700i), ExtraBold Italic (800i), Black (900) | `short1` titles & actions (`ISHOWSPEED IN WWE (2024)`, `*AFTER GETTING RKO*`, `RKO ON THE TABLE!`, `*BRO'S UNSTOPPABLE NOW*` — `deep/font_match_s1_v2.png`); `short3` outro (`*KINDEST STREAMER*` — `deep/font_s3_outro.png`); `short7` outro (`*PURE AURA*` — `deep2/font_s7_outro_aura.png`); lower-center `@DEAGZZZSHORTS` watermark in `short1`–`short3` (`deep/font_match_wm_v2.png`) | https://fonts.google.com/specimen/Rubik (GitHub `google/fonts/ofl/rubik`) | **SIL Open Font License 1.1 (OFL)** — free for commercial use | `public/fonts/rubik/Rubik-Normal.ttf`, `public/fonts/rubik/Rubik-Italic.ttf` |
| 3 | **Luckiest Guy** (by Astigmatic) | Regular (400) | `short4` `23.5–25.5 s` `*FLASHBACK*` callout badge (`deep2/font_match_flashback.png` — 100% letterform match on 5-point star `*`, flared `F/L/A`, tilted `H`, asymmetric `B`, kick-leg `K`) | https://fonts.google.com/specimen/Luckiest+Guy (GitHub `google/fonts/apache/luckiestguy`) | **Apache License 2.0** — free for commercial use | `public/fonts/luckiestguy/LuckiestGuy-Regular.ttf` |
| 4 | **Pricedown** (by Typodermic Fonts) | Black (GTA V `wasted` overlay) | `short6` `7.0–8.0 s`, `12.5–13.5 s`, `18.5–19.5 s` GTA V `wasted` B&W meme stamp (`sheets/s6_sheet.jpg`) | https://www.dafont.com/pricedown.font | Typodermic Freeware Desktop License (free for commercial desktop/video use) | *(meme stamp only; not needed as caption font)* |

All 3 active caption/title/callout fonts (`LemonMilkBold`/`LemonMilk`, `Rubik`, `LuckiestGuy`) are wired into `src/xs/textStyle.tsx` (`xsFontFaces` + `resolveFont`) and verified side-by-side in `out/deagzzz_verify2/`.

---

## 2. Sound Effects (SFX) — `myinstants.com` Only (`public/xs/sfx/mi/`)

> **Standing Rule:** **SFX: myinstants.com only, never generated.** Every SFX used by `tools/xs/build_xsf.py` and projects (`a3.py`, etc.) MUST be a real audio file downloaded directly from `https://www.myinstants.com/media/sounds/<file>.mp3` into `public/xs/sfx/mi/`. `build_xsf.py` enforces this with a runtime guard that raises `ValueError` if any SFX path is outside `public/xs/sfx/mi/`. All 15 prior Mixkit files in `public/xs/sfx/deagzzz/` were deleted.

Verified against `htdemucs` `no_vocals.wav` stems from `short1.mp4`–`short7.mp4` + `ref_fx.mp4` using both **baseline-subtracted delta-spectrogram cross-correlation (`delta_r`)** and **raw log-spectrogram cross-correlation (`spec_r`)** over 40 log-frequency bands (50–7600 Hz, ±200 ms alignment search). All 17 files are fetched automatically by `bash tools/xs/get_assets.sh`.

| Local Path | Sound Role | Direct Myinstants URL | Role Anchor Match (`delta_r` / `spec_r`) | Best Cross-Ref Match (`delta_r` / `max_sr`) | Verified Anchor / Provenance |
|---|---|---|---|---|---|
| `public/xs/sfx/mi/sub_drop.mp3` | Sub drop (`dipblur`, `bw` cuts, bass transition) | `https://www.myinstants.com/media/sounds/sub-drop-808.mp3` | `0.374` / `0.939` (`ref_fx@2.07s`) | `0.500` / `0.952` | `ref_fx @ 2.07 s` (`brightcut` bass drop), `short2 @ 57.00 s` |
| `public/xs/sfx/mi/whoosh_fast.mp3` | Whoosh (fast — whip-blur, quick cuts) | `https://www.myinstants.com/media/sounds/whoosh-clean.mp3` | `0.577` / `0.709` (`short2@57.00s`) | `0.679` / `0.777` | `short2 @ 57.00 s` (`whipblur` outro), `short1 @ 7.02 s` |
| `public/xs/sfx/mi/whoosh_deep.mp3` | Whoosh (deep — heavy transitions & impacts) | `https://www.myinstants.com/media/sounds/whoosh-1.mp3` | `0.719` / `0.801` (`short6@44.50s`) | `0.719` / `0.939` | `short6 @ 44.50 s` (fire transition), `kit_r = 0.892` |
| `public/xs/sfx/mi/swoosh.mp3` | Swoosh (fast cuts, `brightcut`, punch-ins) | `https://www.myinstants.com/media/sounds/swoosh-sound-effects.mp3` | `0.495` / `0.289` (`short4@7.65s`) | `0.660` / `0.615` | Exact byte-for-byte match to legacy `swoosh.mp3` (`short4 @ 7.65 s`, `ref_fx @ 4.89 s`) |
| `public/xs/sfx/mi/camera_flash.mp3` | Camera flash / shutter (`whiteflash`, `lightleak`) | `https://www.myinstants.com/media/sounds/camera-flash-sound-effect.mp3` | `0.561` / `0.491` (`short2@5.13s`) | `0.582` / `0.760` | Exact byte-for-byte match to deagzzz tutorial `Camera flash sound effect.mp3` (`10:52`) & `camflash_mi.mp3` |
| `public/xs/sfx/mi/ding.mp3` | Ding (bright `2.6 kHz` green-flash chime) | `https://www.myinstants.com/media/sounds/ding-sound-effect_2.mp3` | `0.266` (`ref_fx@19.01s`), `0.626` (`short4@33.00s`) | `0.415` / `0.176` | Exact byte-for-byte match to `ding_mi.mp3` (`2645 Hz` green flash ding in `short4` & `ref_fx`) |
| `public/xs/sfx/mi/bell.mp3` | Bell (yellow flash / milestone ding) | `https://www.myinstants.com/media/sounds/service-bell-scr.mp3` | `0.462` (`short7@7.12s`) | `0.631` / `0.311` | `short7 @ 7.12 s` (yellow flash `TOUCH THE WATER`) |
| `public/xs/sfx/mi/chime_sparkle.mp3` | Chime / sparkle (cyan/pink flashes & reveals) | `https://www.myinstants.com/media/sounds/sparkle-sound-effect.mp3` | `0.385` / `0.255` (`short1@28.95s`) | `0.498` / `0.410` | `short1 @ 28.95 s` (optical flare / tag), `short4 @ 39.00 s` |
| `public/xs/sfx/mi/pop_bubble.mp3` | Pop / bubble (alerts, circles, arrows, Tier-2 pops) | `https://www.myinstants.com/media/sounds/pop-sound-effect_AsEdnw2.mp3` | `0.467` / `0.387` (`short5@21.50s`) | `0.600` / `0.572` | `short5 @ 21.50 s` (circle reveal), `ref_fx @ 1.00 s`, `kit_r = 0.744` |
| `public/xs/sfx/mi/boing.mp3` | Boing (floating `???` confusion callouts) | `https://www.myinstants.com/media/sounds/boing_lmke36X.mp3` | `0.446` (`ref_fx@10.51s`), `0.468` (v1) | `0.626` / `0.587` | `ref_fx @ 13.56 s` (`???` above head), instant `0.00 s` onset |
| `public/xs/sfx/mi/typing_tick.mp3` | Typing tick (`anim='type'` action callouts) | `https://www.myinstants.com/media/sounds/wii-keyboard-click-3.mp3` | `0.487` / `0.346` (`ref_fx@20.15s`) | `0.487` / `0.417` | `ref_fx @ 20.15 s` (`*WALKING BACK*` keystrokes), crisp `0.12 s` single tick |
| `public/xs/sfx/mi/glitch_static.mp3` | Glitch / static (`glitch`, `blockglitch`) | `https://www.myinstants.com/media/sounds/glitch-gameboy-xc.mp3` | `0.415` / `0.291` (`short7@13.20s`) | `0.613` / `0.388` | `short7 @ 13.20 s` (VHS scanline glitch), `ref_fx @ 6.36 s` (`blockglitch`) |
| `public/xs/sfx/mi/film_burn.mp3` | Film burn / fire whoosh (`filmburn` transitions) | `https://www.myinstants.com/media/sounds/flamewhoosh.mp3` | `0.629` / `0.756` (`short6@44.50s`) | `0.629` / `0.855` | `short6 @ 44.50 s` (fire transition), `ref_fx @ 19.70 s`, `kit_r = 0.669` |
| `public/xs/sfx/mi/impact_thud.mp3` | Impact / thud (heavy hit accent) | `https://www.myinstants.com/media/sounds/thud-sfx.mp3` | `0.601` / `0.838` (`short1@7.02s`) | `0.601` / `0.838` | `short1 @ 7.02 s` (RKO red flash hit), tight `0.33 s` punchy thud |
| `public/xs/sfx/mi/vine_boom.mp3` | Vine boom (red flashes, punchlines) | `https://www.myinstants.com/media/sounds/vine-boom.mp3` | `0.397` / `0.873` (`short1@36.18s`), `0.752`/`0.889` | `0.448` / `0.950` | Exact byte-for-byte match to `vineboom_mi.mp3` (`short1`, `short6`, `ref_fx @ 15.46 s`) |
| `public/xs/sfx/mi/riser.mp3` | Riser (legacy `AUTO_SFX=True` pre-hit build) | `https://www.myinstants.com/media/sounds/riser-suspense.mp3` | `0.366` / `0.919` (`short3@23.00s`) | `0.387` / `0.949` | `short3 @ 23.00 s`, `ref_fx @ 1.44 s`, `kit_r = 0.731` |
| `public/xs/sfx/mi/shock.mp3` | Shock (legacy `AUTO_SFX=True` yellow hit) | `https://www.myinstants.com/media/sounds/vine-shock.mp3` | `0.348` / `0.658` (`short7@0.55s`) | `0.520` / `0.807` | `short7 @ 0.55 s` (`!` alert), `short2 @ 5.13 s`, `kit_r = 0.730` |

---

## 3. Overlays & Visual Effects (Rebuilt Cleanly in Remotion)

All overlays below were verified at 60 fps across `tutorial.mp4` and `short1`–`short7` and rebuilt natively in `src/xs/XSF.tsx` (zero third-party video copyright risk, resolution-independent vector/CSS rendering, exact frame timing):

| FX Kind (`XSF.tsx`) | Reference Evidence (Frames & Timestamps) | Measured Timing (60 fps) | Implementation / Local Path |
|---|---|---|---|
| `whiteflash` | `tutorial.mp4` `06:42–07:08` (`tut_crops/08b_flashgraph_07m06s.png`), `short1` `10.22 s`, `short4` `7.65 s` (`21 f = 0.35 s`), `short5` `8.72 s` (`12 f = 0.20 s`), `short7` `17.18 s` (`21 f = 0.35 s`) | `12–21 f` (`0.20–0.35 s`), steep exponential ease-out (`pow(1-t/d, 3.4)`) | `WhiteFlash` in `src/xs/XSF.tsx` |
| `flash` (color) | `short1` `1.48 s` (red), `33.57 s` (green); `short3` `8.68 s` (green), `17.0 s` (pink); `short4` `39.0 s` (pink); `short7` `7.12 s` (yellow, `25 f = 0.417 s`), `27.5 s` (red) | `18–28 f` (`0.30–0.47 s`) + synced initial blur pulse in `CamFX` | `Flash` + `CamFX` in `src/xs/XSF.tsx` |
| `lightleak` (`gold` / `pink` / `cyan`) | `short1` `14.4 s` (`deep/overlays/s1_t14.4_lightleak.png` pink), `short2` `5.13 s` (`s2_t05.10_gold_burn.png`), `short3` `23.0 s` (`s3_t23.00_gold_flash.png`), `short5` `28.95 s` (`29 f = 0.483 s`), `short6` `8.67 s` (`7 f = 0.117 s`) & `40.5 s` | `15–29 f` (`0.25–0.48 s`), front-loaded peak + warm screen-blend tail | `LightLeak` in `src/xs/XSF.tsx` |
| `flare` | `short1` `28.95 s` (`deep/overlays/s1_t28.95_particles_flare.png` — horizontal anamorphic optical flare + 18 drifting bokeh dust particles) | `18–36 f` (`0.30–0.60 s`), `screen` blend | `Flare` in `src/xs/XSF.tsx` |
| `whipblur` | `short2` `57.0 s` (`deep/overlays/s2_t57.00_whip_blur.png`), `short5` `26.32 s` (`12 f = 0.20 s`), `short7` `35.62 s` (`23 f = 0.383 s`) | `12–23 f` (`0.20–0.38 s`), sinusoidal zoom + directional blur pulse | `CamFX` (`whipblur`) in `src/xs/XSF.tsx` |
| `glitch` | `short3` `10.02 s` (`deep/overlays/s3_t10.02_vhs_glitch.png`), `short7` `13.20 s` (`14 f = 0.25 s`, `deep2/s7_vhs_13.0s.png`) | `10–15 f` (`0.17–0.25 s`), horizontal RGB/white scanlines + desat | `Glitch` in `src/xs/XSF.tsx` |
| `spotlight` | `tutorial.mp4` `04:27–04:53` (`tut_crops/05_effects_04m46s.png`, `06e_text_fx_05m48s.png`) | Ellipse mask dimming surroundings to `50%`, soft feather `12–16 px` | `Spotlight` in `src/xs/XSF.tsx` |
| `arrow` | `tutorial.mp4` `04:53–05:04` (`red-sticker-arrow-6.png`), `short1` `10.5 s` (`s1_t10.5_arrow_action.png`), `short2` water callout | Pop-in `6 f`, curved red `#EE1B24` + white sticker stroke + glow | `Arrow` in `src/xs/XSF.tsx` |
| `label` | `short1` `29–30 s` (`LA KNIGHT`, `ISHOWSPEED`), `short2` `0.5 s`, `short5` `22.0 s` (`deep2/s5_circle_label_22.0s.png`), tutorial `tringle.png` | Face-tracked glowing `Bold Italic` name + down-triangle `▼` | `Label` in `src/xs/XSF.tsx` |
| `circle` | `short5` `22.0 s` (`deep2/s5_circle_label_22.0s.png`), `short6` `4.0–5.5 s` & `41.5–44.0 s`, `short7` `20.0–21.5 s` | Pop-in `4 f`, glowing red ellipse tracking subject | `Circle` in `src/xs/XSF.tsx` |
| `alert` | `short7` `0.55 s` (`deep2/s7_alert_0.5s.png` — red `!` above Speed's head) | Pop-bounce `0.25 s`, bold red `!` with dark outline + ambient halo | `Alert` in `src/xs/XSF.tsx` |
| `hearts` | `short2` `0.5 s` (`s2_t00.5_hook_tag_hearts.png`), `short6` `25.0–27.5 s` (`deep2/s6_hearts_26.5s.png`) | Pixelated Minecraft hearts row (optional `drain: true` HP loss) | `Hearts` in `src/xs/XSF.tsx` |
| `watermark` | Required for Aspire campaign (`footage/aspire/logo/aspire1.png`) | Dual-pass boosted RGBA PNG + contrast shadow for guaranteed legibility | `Watermark` in `src/xs/XSF.tsx` + `public/xs/aspire_logo.png` (gitignored) |
| `fire` | `short6` `44.5–47.0 s` (`sheets/s6_sheet.jpg`) | Screen-blended fire burst loop | `Fire` in `src/xs/XSF.tsx` (`public/xs/fire.mp4`) |
| `blockglitch` | `ref_fx.mp4` `6.27–6.57 s` (`vfx_C_glitch.jpg`) | `9 f` (`0.30 s`), 6 horizontal video slices shifted `±22–80 px` + RGB split | `CamFX` (`blockglitch`) in `src/xs/XSF.tsx` |
| `filmburn` | `ref_fx.mp4` `19.80–20.03 s`, `21.97–22.23 s` (`vfx_D_burn.jpg`) | `7–8 f` (`0.25 s`), orange-amber burn → pure `#fffdf5` whiteout → settle | `FilmBurn` in `src/xs/XSF.tsx` |
| `dipblur` / `brightcut` | `ref_fx.mp4` `2.13 s`, `3.77 s`, `7.17 s`, `9.33 s` (`vfx_B`, `vfx_F`) | `5 f` (`0.17–0.22 s`), dark/bright exposure bell + blur + zoom across cut | `CamFX` in `src/xs/XSF.tsx` |
| `particles` | `ref_fx.mp4` `24.83–26.87 s` (`vfx_E_shockwave.jpg`) | Drifting glowing white bokeh/dust particles (`screen` blend) | `Particles` in `src/xs/XSF.tsx` |
| `emoji` (`echo: true`) | `ref_fx.mp4` `24.83–25.33 s` (`vfx_E_shockwave.jpg`) | `0.48 s` expanding `1.0×→3.4×` translucent shockwave ghost behind emoji | `Emoji` in `src/xs/XSF.tsx` |
| `alert` (`text: '???'`) | `ref_fx.mp4` `13.53–14.27 s` (`05_callout_ref_vs_a2.png`) | Pop-bounce glowing custom reaction text (`???`, `?!`) above subject | `Alert` in `src/xs/XSF.tsx` |
| `:rainbow` modifier | `ref_fx.mp4` `9.53–10.47 s` (`CAAANNDDYYY!!!`) | Continuous `260°/s` per-word `hue-rotate` inside `XSLine` | `parseToken` / `XSLine` in `src/xs/textStyle.tsx` |

---

## 4. Background Music (7-for-7 Identified via `shazamio` on `htdemucs` `no_vocals.wav`)

| Video | Song Title & Artist | Shazam URL | Section Offset | Speed / Pitch (`timeskew`) | Loudness (`full` / `voice` / `music` / `music - voice`) | Local Status (`public/resources/EDITING RESOURCES/BGSONGS/`) |
|---|---|---|---|---|---|---|
| `tutorial.mp4` | **Montagem Lunar Celestia 1.0 (Slowed)** — TOKYOPHILE | https://www.shazam.com/track/717559214/montagem-lunar-celestia-1-0-super-slowed | Beat drop synced to outro shake (`10:42` `tut_crops/14a_pr_audio_10m42s.png`) | Slowed (~0.85×) | Shown in Premiere bin | **Missing** — listed in `analysis/deagzzz/NEED_FILES.md` |
| `short1.mp4` | **VOCE NA MIRA (Slowed)** — Hwungii & DJ VGK1 | https://www.shazam.com/track/826710543/voce-na-mira-slowed | `58.1 s` into slowed track | Slowed (`+0.3%` vs slowed release) | `-11.8` / `-16.4` / `-17.4` LUFS (**`-1.0 dB`**) | **Missing** — listed in `analysis/deagzzz/NEED_FILES.md` |
| `short2.mp4` | **blue (slowed down)** — yung kai | https://www.shazam.com/track/826130077/blue-slowed-down | `41.7 s` into slowed track | Slowed (`-3.1%` further -> `rate ≈ 0.84` vs original) | `-11.6` / `-13.2` / `-17.7` LUFS (**`-4.5 dB`**) | **PRESENT:** `public/resources/EDITING RESOURCES/BGSONGS/yung kai - blue (Lyrics).mp3` (use `rate=0.84`) |
| `short3.mp4` | **blue (slowed down)** — yung kai | https://www.shazam.com/track/826130077/blue-slowed-down | `15.5 s` into slowed track | Slowed (`rate ≈ 0.87` vs original) | `-11.3` / `-13.6` / `-15.3` LUFS (**`-1.7 dB`**) | **PRESENT:** `public/resources/EDITING RESOURCES/BGSONGS/yung kai - blue (Lyrics).mp3` (use `rate=0.87`) |
| `short4.mp4` | **blue (slowed down)** — yung kai | https://www.shazam.com/track/802436605/blue-slowed-down | `113.8 s` into slowed track | Slowed (`rate ≈ 0.87` vs original) | `-8.0` / `-10.2` / `-19.9` LUFS (**`-9.7 dB`**) | **PRESENT:** `public/resources/EDITING RESOURCES/BGSONGS/yung kai - blue (Lyrics).mp3` |
| `short5.mp4` | **Love Me Not** — Ravyn Lenae | https://www.shazam.com/track/875193053/love-me-not | `27.1 s` (pre-chorus/chorus) | Normal (`1.00×`, `timeskew -0.0007`) | `-11.2` / `-12.1` / `-19.1` LUFS (**`-7.0 dB`**) | **PRESENT:** `public/resources/EDITING RESOURCES/BGSONGS/Ravyn Lenae - Love Me Not (Lyrics).mp3` |
| `short6.mp4` | **PASSO BEM SOLTO (Mega Slowed)** — ATLXS | https://www.shazam.com/track/815675397/passo-bem-solto-mega-slowed | `65.5 s` into mega-slowed track | Mega Slowed (`-4.8%` further) | `-8.7` / `-12.6` / `-14.8` LUFS (**`-2.2 dB`**) | **Missing** — listed in `analysis/deagzzz/NEED_FILES.md` |
| `short7.mp4` | **Montagem Lunar Celestia 1.0 (SUPER SLOWED)** — TOKYOPHILE | https://www.shazam.com/track/717559214/montagem-lunar-celestia-1-0-super-slowed | `23.3 s` | Slowed (`+4.2%` vs super-slowed = standard `Slowed` version from tutorial!) | `-7.5` / `-10.6` / `-14.8` LUFS (**`-4.2 dB`**) | **Missing** — listed in `analysis/deagzzz/NEED_FILES.md` |
| `ref_fx.mp4` | **chess type beat (slowed tiktok version)** — Quardium, ¥arikuッ & slowed down audioss | https://www.shazam.com/track/812260940/chess-type-beat-slowed-tiktok-version | Ambient bed (`0–24.8 s`) + beat drop (`24.8–26.9 s`) | Ultra-slowed (`~0.80–0.87×` vs TikTok slowed release) | `-13.6` / `-14.5` / `-18.7` LUFS (**`-4.2 dB`** overall; outro drop `+11.6 dB`) | **Not downloaded** (identified via `shazamio` only) |

> **Important (Campaign & Standing Preference):** While `@deagzzzshorts` mixes hype phonk hot (`-1` to `-4.5 dB` below voice) and heartfelt tracks (`blue`, `Love Me Not`) at `-4.5` to `-9.7 dB` below voice, for our edits (especially the Aspire campaign), we use **non-funk tracks** (`Love Me Not` or `blue`, already in `BGSONGS/`) leveled cleanly at **`rel_db = -13` to `-15`** so music never drowns out the voice.
