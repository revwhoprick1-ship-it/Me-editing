# Visual Effects & SFX Teardown: `footage/deagzzz/ref_fx.mp4` vs `out/xs/a2_d1.mp4`

Frame-by-frame analysis of the user's new reference clip (`footage/deagzzz/ref_fx.mp4`, `@VIRALSPRINT` — Speed in South Africa candy shop, `1080×1440`, `30.000 fps`, `807` frames = `26.90 s`), `htdemucs` vocal/no-vocal separation, spectrogram + onset detection (`out/deagzzz_fx/ref_fx_spectrogram.png`), and direct density/alignment comparison against `out/xs/a2_d1.mp4` (`23.69 s`).

- **Side-by-side comparison videos (30 fps `ffmpeg hstack`, 960 px) & stills (1440 px) in `out/deagzzz_fx/`:**
  - `01_green_flash_ref_vs_a2.{mp4,png}` (green flash + emoji/callout)
  - `02_red_flash_ref_vs_a2.{mp4,png}` (red flash + punchline)
  - `03_burn_ref_vs_a2.{mp4,png}` (35mm orange-white film burn vs `a2` gold lightleak)
  - `04_glitch_ref_vs_a2_quiet.mp4` / `04_glitch_ref_vs_a2.png` (block-slice glitch vs `a2` quiet speech stretch)
  - `05_callout_ref_vs_a2.{mp4,png}` (floating `???` reaction vs `a2` `!` alert)
  - `06_outro_ref_vs_a2.{mp4,png}` (desat slowmo + 😂 shockwave echo ring + particles vs `a2` outro)
- **Zoomed frame-by-frame VFX strips in `footage/deagzzz/ref_fx/`:** `sheet_1.jpg`–`sheet_4.jpg`, `vfx_A_cut_echo.jpg`–`vfx_F_dipblur.jpg`, `telemetry.json`, `sfx_onsets.json`.

---

## 1. Density Comparison: `ref_fx.mp4` vs `out/xs/a2_d1.mp4`

Why `a2_d1` felt like it was "missing effects and SFXs": **`ref_fx.mp4` delivers ~2.0× the visual FX density and ~2.8× the SFX density of `a2_d1`**, firing a visual accent roughly every **0.75 s** and an audible SFX roughly every **0.95 s** (keeping energy alive through *every* sentence instead of waiting 3–5 seconds between big hits!).

| Metric | `ref_fx.mp4` (`26.90 s`) | `a2_d1.mp4` (`23.69 s`) | Ratio (`ref_fx / a2_d1`) |
|---|---:|---:|---:|
| **Total visual FX events** (flashes, transitions, glitches, callouts, emojis, text FX, B&W/particles) | **34** (**`1.26 VFX/s`**) | **17** (`13` ev + `4` entrances = **`0.72 VFX/s`**) | **1.75×** |
| **Color flashes alone** (green/red/yellow/cyan) | **9** (`0.33/s`, 1 every `3.0 s`) | **3** (`0.13/s`, 1 every `7.9 s`) | **2.6×** |
| **Cut/blur/burn/glitch transitions** | **9** (`0.33/s`) | **4** (`0.17/s`) | **2.0×** |
| **Distinct SFX events** (curated hits above music bed; 50 raw spectral peaks incl. music transients) | **28** (**`1.04 SFX/s`**, 1 every `0.96 s`) | **9** (**`0.38 SFX/s`**, 1 every `2.63 s`) | **2.74×** |
| **Shot cuts** | **16** (`0.59 cuts/s`) | **6** (`0.25 cuts/s`) | **2.4×** |
| **Median SFX-to-VFX offset** | **`-61 ms`** (`IQR: -98 .. -19 ms`, SFX leads visual!) | `0 ms` (on frame) | Leads by `~60 ms` |
| **Audio LUFS (`full` / `vocals` / `no_vocals`)** | `-13.6` / `-14.5` / `-18.7 LUFS` | `-14.4` / `-16.9` / `-30.9 LUFS` (music) | `ref_fx` uses 2-tier SFX loudness |

### Key Structural Takeaways from `ref_fx.mp4`
1. **Which beats get an effect:**
   - **Every major cut** gets a tactile visual transition (`brightcut` white-exposure lift + blur, `dipblur` dark-exposure dip + blur, `filmburn` 35mm orange-to-white burn, or `enter='bw'`/`'punch'`).
   - **Every emphasis/punchline word or number** gets a color-matched `flash` (`green` for positive/approvals, `red` for disbelief/negation/conflict, `yellow` for questions/emphasis, `cyan` for confusion/surprises) — 9 flashes in 26.9 s!
   - **Every speaker reaction or deadpan pause** gets a graphic overlay (`🇿🇦` flag, `🍬` emoji, floating `???` above head, `blockglitch` on frantic `"OKAY! OKAY!"`, rainbow hue-shifting word on `"CAAANNDDYYY!!!"`, or outro 😂 shockwave echo ring + floating dust particles).
   - **Every caption phrase** has vivid multi-color pops (zero long monochrome white stretches) and melts smoothly on exit with a subtle `3.5 px` phantom blur dissolve.
2. **Exact SFX alignment (ms):** Across 21 visual FX anchors, SFX **lead the visual hit by a median of `-61 ms`** (`IQR: -98 ms` to `-19 ms`). Leading the flash/cut by ~60 ms makes edits feel twice as snappy!
3. **Two-tier SFX loudness relative to voice (`vocals = -14.5 LUFS`):**
   - **Tier 1 (Transition booms / film burns / outro drop in cut gaps):** peaks at `-2.7` to `-6.6 dBFS` (`+3.8` to `+6.9 dB` above mean voice RMS — sits in speech gaps so it hits hard without masking words).
   - **Tier 2 (Mid-speech chimes / pops / glitches / typewriter ticks):** peaks at `-13.1` to `-18.8 dBFS` (`-6` to `-13 dB` below voice — crisp ear-candy clearly audible *under* speech without ever masking a syllable).

---

## 2. Complete Frame-by-Frame Visual FX Table (`ref_fx.mp4`, 30 fps, 807 frames)

| # | Start (`s` / `f`) | End (`s` / `f`) | Dur (`f`) | VFX Type | Visual Description & Measured Intensity | Beat / Trigger |
|---:|---|---|---:|---|---|---|
| 1 | `0.23 s` / `f007` | `1.63 s` / `f049` | 42 | Multi-color word pop | `WHAT'S THE BEST CANDY IN SOUTH AFRICA?` (pink/green/blue/yellow rapid pops) | Opening question |
| 2 | `1.17 s` / `f035` | `1.63 s` / `f049` | 14 | Flag graphic overlay | Glowing 🇿🇦 South Africa flag pops cleanly below `SOUTH AFRICA?` | Country reveal |
| 3 | `1.40 s` / `f042` | `1.63 s` / `f049` | 7 | Zoom-in pulse | `zoom +0.72` radial flow push into Speed's face | Question emphasis |
| 4 | `1.57 s` / `f047` | `1.73 s` / `f052` | 5 | Phantom caption dissolve | Blur + opacity cross-fade of outgoing caption over incoming `"WHAT DID YOU SAY?"` (`vfx_A`) | Cut to clerk |
| 5 | `1.67 s` / `f050` | `1.77 s` / `f053` | 3 | Hard cut + punch | `diff=69.2`, crisp camera cut to clerk (`"WHAT DID YOU SAY?"` yellow italic) | Speaker switch |
| 6 | `2.13 s` / `f064` | `2.30 s` / `f069` | 5 | **`brightcut`** (white exp + blur) | `luma 111→170`, `sat 0.31→0.10`, `lap 2578→217` soft white exposure blur (`vfx_B`) | Cut back to Speed |
| 7 | `2.70 s` / `f081` | `3.23 s` / `f097` | 16 | **Green `flash`** | `G=197 / R=86`, `sat=0.54`, `lap=818`, exponential decay `0.53 s` | `"THE BEST"` |
| 8 | `3.77 s` / `f113` | `3.93 s` / `f118` | 5 | **`dipblur`** (dark dip + blur) | `luma 120→73`, `lap 1530→181` dark vignette dip + blur (`vfx_F`) | Phrase reset |
| 9 | `5.23 s` / `f157` | `5.67 s` / `f170` | 13 | Cut + **Red `flash`** + zoom | `diff=74.0`, `R=212 / G=94`, `zoom +0.74`, `0.43 s` decay | `"I DON'T UNDERSTAND"` |
| 10 | `5.87 s` / `f176` | `6.00 s` / `f180` | 4 | Hard cut + punch | `diff=63.3`, snaps back to Speed (`OKAY! OKAY!` green/white) | Reaction cut |
| 11 | `6.27 s` / `f188` | `6.57 s` / `f197` | 9 | **`blockglitch`** (slice displace) | 6–10 horizontal video slices shifted `±30–75 px` + digital blocks + shake (`vfx_C`) | Frantic `"OKAY! OKAY!"` |
| 12 | `7.17 s` / `f215` | `7.33 s` / `f220` | 5 | **`dipblur`** (dark dip + blur) | `luma 119→68`, `lap 808→144`, `diff=46.4` dark blur cut to clerk | `"VERY SLOW"` → `"WHAT"` |
| 13 | `7.83 s` / `f235` | `7.93 s` / `f238` | 3 | Rapid back-and-forth cut | `diff=74.0` cut to Speed (`"IS"`) | Rhythmic ping-pong |
| 14 | `8.40 s` / `f252` | `8.50 s` / `f255` | 3 | Rapid back-and-forth cut | `diff=69.9` cut to clerk (`"THE"`) | Rhythmic ping-pong |
| 15 | `8.87 s` / `f266` | `9.27 s` / `f278` | 12 | **Green `flash`** | `G=191 / R=77`, `sat=0.58`, `0.40 s` decay | `"THE BEST"` |
| 16 | `9.33 s` / `f280` | `9.50 s` / `f285` | 5 | **`brightcut`** (white haze + blur) | `luma→178`, `lap→101` soft luminous cut to Speed | Setup for candy yell |
| 17 | `9.53 s` / `f286` | `10.47 s` / `f314` | 28 | **Rainbow hue-shift text (`:rainbow`)** | `CAAANNDDYYY!!!` cycles green → cyan → pink → red continuously (`~260°/s`) | Elongated punchline |
| 18 | `9.53 s` / `f286` | `10.47 s` / `f314` | 28 | **Inline `emoji`** (`🍬`) | Glowing candy emoji bouncing right below `CAAANNDDYYY!!!` | Keyword illustration |
| 19 | `10.50 s` / `f315` | `11.10 s` / `f333` | 18 | Cut + **Yellow `flash`** + `🍬` | `diff=70.1`, `R=175/G=177/B=97`, `luma→184`, `"CANDY"` + glowing 🍬 | Clerk repeats `"CANDY"` |
| 20 | `11.10 s` / `f333` | `11.20 s` / `f336` | 3 | Cut + multi-color caption | Cut back to Speed (`IN SOUTH AFRICA?` red/yellow/cyan) | Continuation |
| 21 | `12.73 s` / `f382` | `12.87 s` / `f386` | 4 | Cut + zoom settle | Cut to clerk thinking (`MAYBE...` yellow italic) | Beat pause |
| 22 | `13.53 s` / `f406` | `14.27 s` / `f428` | 22 | **Floating `???` reaction (`Alert`)** | Glowing yellow `???` pops & wobbles above clerk's head during `UMMM...` (pink) | Confusion beat |
| 23 | `14.30 s` / `f429` | `14.93 s` / `f448` | 19 | Cut + **Cyan/Teal `flash`** | `G=201 / B=190 / R=87`, `*SPEED CONFUSED*` cyan action text | Deadpan reaction |
| 24 | `15.50 s` / `f465` | `15.97 s` / `f479` | 14 | Cut + **Red `flash`** | `R=212 / G=99`, `*SHRUGS*` red action text on clerk | Clerk shrugs |
| 25 | `16.03 s` / `f481` | `16.67 s` / `f500` | 19 | Cut + zoom-in/out bounce | `zoom +0.86` → `-0.66`, `COME ON BRO Y'ALL` (cyan/yellow) | Speed reacts |
| 26 | `16.73 s` / `f502` | `17.20 s` / `f516` | 14 | **Yellow `flash`** | `luma→190`, warm yellow full-frame flash on `WHAT'S THE BEST` | Re-asking with "sweet" |
| 27 | `17.93 s` / `f538` | `18.50 s` / `f555` | 17 | Cut + **Green `flash`** | `G=195 / R=81`, `"MAIN ARTS"` green caption on crowd member | Breakthrough answer! |
| 28 | `18.63 s` / `f559` | `19.27 s` / `f578` | 19 | Zoom punch + shake | `zoom +0.83`, `shake +4.8px`, `MAIN ART?` → `OH THESE!` | Discovery |
| 29 | `19.80 s` / `f594` | `20.03 s` / `f601` | 7 | **`filmburn` #1 (35mm orange→white)** | Orange corner burn → `luma 253` pure whiteout (`f598`) → settle (`vfx_D`) | Time skip to walking back |
| 30 | `20.07 s` / `f602` | `20.87 s` / `f626` | 24 | Typing `*ACTION*` + camera shake | `*WALKING BACK*` character-by-character typing + handheld zoom/shake (`-5.7 px`) | Action montage |
| 31 | `21.97 s` / `f659` | `22.23 s` / `f667` | 8 | **`filmburn` #2 (35mm orange→white)** | Warm orange-amber burn → `luma 246` pure whiteout (`f664`) → settle | Time skip to opening pack |
| 32 | `22.27 s` / `f668` | `23.97 s` / `f719` | 51 | Typing `*ACTION*` + color switch | `*OPENING PACKAGE*` (green) → `*TRIES CANDY*` (magenta) | Tasting montage |
| 33 | `24.07 s` / `f722` | `24.73 s` / `f742` | 20 | **Green `flash`** | `G=196 / R=89`, `*SPEED APPROVED*` glowing green | Payoff approval |
| 34 | `24.83 s` / `f745` | `26.87 s` / `f806` | 61 | **Desat/B&W + `particles` + 😂 shockwave `echo` + slowmo** | `sat→0.11`, blur `lap→141`, drifting white dust particles + 😂 emoji with `1.0×→3.4×` expanding ghost shockwave ring + `"HARDEST SIDE QUEST"` (`vfx_E`) | Outro comedic punchline |

*(Note: No letterbox bars detected — `top_l` & `bot_l` full-bleed across all 807 frames; subtle dark vignette during outro fade at `26.4–26.9 s`.)*

---

## 3. Complete SFX & Music Teardown (`ref_fx.mp4` via `htdemucs` + Spectrograms)

### Music Identified (via `shazamio`, NOT downloaded)
- **Track:** **`chess type beat (slowed tiktok version)`** — *Quardium, ¥arikuッ & slowed down audioss*
  - Shazam URL: https://www.shazam.com/track/812260940/chess-type-beat-slowed-tiktok-version
  - Matched cleanly at `1.15×` and `1.25×` speed compensation on `htdemucs` `no_vocals.wav` (`floor = -30` to `-42 dB` during `0–24.8 s`, exploding to **`-11.6 dB` RMS / `-0.4 dBFS` peak** at the `24.81 s` outro drop).

### Curated SFX Event Log (28 Distinct SFX Hits in `26.90 s` = `1.04 SFX/s`)

| # | Time (`s`) | Visual Sync (`ms` offset) | Spectral Band | Peak (`dBFS`) / Rel Vox | Matched Kit SFX (`delta_r` / `spec_r`) | Role / Beat |
|---:|---:|---:|---|---:|---|---|
| 1 | `0.20 s` | `0 ms` (open) | BASS/RISE | `-10.6` / `+0.9` | `riser.mp3` (`0.41 / 0.70`) + `boom.mp3` (`0.42 / 0.86`) | Opening hook sweep |
| 2 | `1.00 s` | `-172 ms` (`1.17 s` flag) | MID/POP | `-7.4` / `-3.8` | `deagzzz/bubble_pop.mp3` / `swoosh.mp3` (`0.55`) | 🇿🇦 flag pop-in |
| 3 | `1.44 s` | `+40 ms` (`1.40 s` zoom) | SUB/AIR | `-20.1` / `-11.5` | `deagzzz/whoosh_fast.mp3` (`0.47 / 0.80`) | Subtle zoom push |
| 4 | `2.07 s` | `-63 ms` (`2.13 s` cut) | BASS | **`-3.5` / `+6.8`** | `boom.mp3` (`0.68 / 0.92`) / `deagzzz/sub_drop.mp3` | `brightcut` white blur |
| 5 | `2.64 s` | `-65 ms` (`2.70 s` flash) | HIGH (`2.6 kHz`) | `-17.7` / `-9.4` | `deagzzz/chime_bright.mp3` / `ding_mi.mp3` (`0.49`) | Green flash (`THE BEST`) |
| 6 | `3.17 s` | `-600 ms` (pre-cut) | BASS/RISE | `-26.0` / `-16.8` | `riser2.mp3` (`0.70 / 0.60`) | Subtle tension riser |
| 7 | `3.60 s` | `-171 ms` (`3.77 s` dip) | BASS | **`-2.9` / `+4.6`** | `boom.mp3` (`0.73 / 0.94`) / `deagzzz/sub_drop.mp3` | `dipblur` dark cut |
| 8 | `4.31 s` | `0 ms` (caption pop) | HIGH | `-21.6` / `-13.8` | `deagzzz/camera_shutter.mp3` (`0.62 / 0.62`) | `SOUTH AFRICA?` pop |
| 9 | `4.89 s` | `-380 ms` (pre-red) | MID | `-18.7` / `-11.5` | `swoosh.mp3` (`0.59`) | Lead-in to clerk |
| 10 | `5.35 s` | `+82 ms` (`5.27 s` red) | HIGH/SNAP | `-13.1` / `-7.5` | `swoosh.mp3` (`0.60`) + `whoosh_deep.mp3` (`0.47`) | Red flash (`DON'T UNDERSTAND`) |
| 11 | `5.83 s` | `-40 ms` (`5.87 s` cut) | SUB/POP | `-20.3` / `-12.3` | `deagzzz/pop_click.mp3` (`0.40 / 0.71`) | Cut back to Speed |
| 12 | `6.36 s` | `+62 ms` (`6.30 s` glitch) | HIGH/ZAP | `-17.2` / `-13.7` | `deagzzz/swoosh_air.mp3` (`0.71`) / `glitch_static.mp3` | `blockglitch` (`OKAY!`) |
| 13 | `7.13 s` | `-71 ms` (`7.20 s` dip) | BASS | **`-4.1` / `+6.5`** | `vineboom.mp3` (`0.69 / 0.92`) / `deagzzz/sub_drop.mp3` | `dipblur` cut to clerk |
| 14 | `7.86 s` | `+30 ms` (`7.83 s` cut) | HIGH | `-18.5` / `-9.6` | `deagzzz/camera_shutter.mp3` (`0.53 / 0.65`) | Ping-pong cut (`IS`) |
| 15 | `8.80 s` | `-70 ms` (`8.87 s` green) | HIGH (`2.6 kHz`) | `-15.5` / `-7.2` | `deagzzz/chime_bright.mp3` + `whoosh_fast.mp3` (`0.58 / 0.77`) | Green flash (`THE BEST`) |
| 16 | `9.17 s` | `-158 ms` (`9.33 s` cut) | BASS | **`-3.2` / `+5.0`** | `vineboom.mp3` (`0.81 / 0.90`) | `brightcut` into candy yell |
| 17 | `9.74 s` | `+210 ms` (🍬 bounce) | MID/POP | `-14.7` / `-8.5` | `swoosh.mp3` (`0.63`) / `deagzzz/bubble_pop.mp3` | `CAAANNDDYYY` + 🍬 |
| 18 | `10.51 s` | `-23 ms` (`10.53 s` yel) | HIGH/POP | `-7.0` / `-3.4` | `deagzzz/bubble_pop.mp3` + `swoosh.mp3` (`0.62`) | Yellow flash (`"CANDY"`) |
| 19 | `12.63 s` | `-98 ms` (`12.73 s` cut) | BASS | **`-2.7` / `+6.9`** | `boom.mp3` (`0.62 / 0.91`) / `deagzzz/sub_drop.mp3` | Cut to thinking clerk |
| 20 | `13.56 s` | `+30 ms` (`13.53 s` `???`) | MID/QUIRK | `-15.4` / `-6.4` | `deagzzz/boing_pop.mp3` + `whoosh_fast.mp3` (`0.44 / 0.87`) | Floating `???` pop |
| 21 | `14.27 s` | `-31 ms` (`14.30 s` cyan) | HIGH/CHORD | `-13.5` / `-5.7` | `animewow.mp3` (`0.42`) / `deagzzz/sparkle_chime.mp3` | Cyan flash (`*CONFUSED*`) |
| 22 | `15.46 s` | `-36 ms` (`15.50 s` red) | BASS | `-9.0` / `+0.3` | `deagzzz/vineboom_mi.mp3` (`0.75 / 0.94`) / `boom.mp3` | Red flash (`*SHRUGS*`) |
| 23 | `16.67 s` | `-58 ms` (`16.73 s` yel) | HIGH | `-13.2` / `-5.9` | `deagzzz/glitch_static.mp3` (`0.39`) / `bell_ding.mp3` | Yellow flash (`BEST`) |
| 24 | `17.74 s` | `-190 ms` (`17.93 s` grn) | HIGH (`2.6 kHz`) | `-18.4` / `-10.6` | `deagzzz/chime_bright.mp3` / `ding_mi.mp3` (`0.50`) | Green flash (`MAIN ARTS`) |
| 25 | `19.01 s` | `+6 ms` (`19.00 s` find) | HIGH/POP | `-17.3` / `-13.2` | `ding.mp3` (`0.56`) / `deagzzz/bubble_pop.mp3` | Discovery (`OH THESE!`) |
| 26 | `19.70 s` | `-98 ms` (`19.80 s` burn) | SWOOSH/FIRE | **`-6.6` / `+3.8`** | `deagzzz/film_burn.mp3` (`0.61 / 0.78`) + `whoosh_fast.mp3` | 35mm `filmburn` #1 |
| 27 | `20.07–23.48 s` | typing `*ACTION*` | SHARP TICKS | `-16.1` to `-18.5` | `deagzzz/type_tick.mp3` (`0.61`) + `swoosh_air.mp3` (`0.62`) | Rapid keystrokes on typing text (`*WALKING BACK*`, `*OPENING*`, `*TRIES*`) |
| 28 | `24.01 s` & `24.81 s` | `-61 ms` & `-19 ms` | `2.6 kHz` + DROP | `-18.8` / **`-0.4` (`+11.6`)** | `deagzzz/chime_bright.mp3` (`0.62`) → `deagzzz/sub_drop.mp3` (`0.54`) + music drop | Green flash (`*APPROVED*`) → Outro 😂 shockwave drop |

---

## 4. What Was Added to the Kit (Pass 4)

### 6 New Free Mixkit SFX Downloaded & Verified (`public/xs/sfx/deagzzz/`)
1. `bubble_pop.mp3` (Mixkit `2354`, `1.10 s`, `delta_r=0.323 @ 10.51 s`) — crisp UI/sticker/emoji pop.
2. `type_tick.mp3` (Mixkit `1133`, `0.39 s`, `delta_r=0.611 @ 6.36 s`) — rapid single keystroke tick for `anim='type'` callouts.
3. `chime_bright.mp3` (Mixkit `933`, `3.40 s`, `delta_r=0.537 / spec_r=0.631`) — pure high-frequency bell chime for green flashes & reveals.
4. `sub_drop.mp3` (Mixkit `1492`, `1.38 s`, `delta_r=0.544 @ 24.81 s`) — clean cinematic bass transition boom for `dipblur` / `bw` cuts.
5. `film_burn.mp3` (Mixkit `1348`, `2.19 s`, `delta_r=0.609 / spec_r=0.781`) — warm analog fire/film-burn whoosh for `filmburn` transitions.
6. `boing_pop.mp3` (Mixkit `616`, `1.25 s`, `delta_r=0.359`) — playful cartoon pop for floating `???` confusion callouts.

### 7 New Visual Effects Built (`src/xs/XSF.tsx` & `src/xs/textStyle.tsx`)
1. **`blockglitch`** (`CamFX` in `XSF.tsx`): real 6-band horizontal video slice displacement (`clipPath: inset(...)` + `±22–80 px` shifts + RGB fringe + shake, matching `ref_fx` `f=188–196`).
2. **`filmburn`** (`FilmBurn` in `XSF.tsx`): true 35mm orange-amber → blazing pure whiteout (`#fffdf5` at `p=0.55`) → crisp settle (`ref_fx` `f=593–601`, `660–667`).
3. **`dipblur` & `brightcut`** (`CamFX` in `XSF.tsx`): dark-exposure blur cut (`brightness 0.55`, `blur 16`, `scale 1.12`) and luminous white-exposure blur cut (`brightness 1.65`, `blur 12`, `scale 1.14`).
4. **Emoji Shockwave Echo Pulse (`echo: true` on `Emoji`)**: expanding translucent ghost copy (`1.0× → 3.4×`, `opacity 0.58 → 0` over `0.48 s`, `ref_fx` `f=745–760`).
5. **`particles`** (`Particles` in `XSF.tsx`): standalone drifting white dust/sparkle bokeh layer (`ref_fx` `f=745–790`).
6. **Custom-Text `Alert` (`text='???'`)**: floating glowing reaction symbols with elastic pop-bounce + wiggle (`ref_fx` `f=406–428`).
7. **`:rainbow` per-word hue shift (`textStyle.tsx`) + Phantom Caption Exit Blur (`XSF.tsx`)**: continuous `260°/s` rainbow cycling on hype caption words (`CAAANNDDYYY!!!`) + smooth `3.5 px` exit blur dissolve (`ref_fx` `f=48–52`).

### New `"deagzzz"` Density Automation (`AUTO_FX = 'deagzzz'`, `AUTO_SFX = 'deagzzz'` in `tools/xs/build_xsf.py`)
- Automatically adds `brightcut`/`dipblur` on un-accented cuts (`t >= 1.0 s`), color-matched `flash`/`punch` accents on numbers, emphasis words, and exclamations (spaced `>= 1.65 s`), and places `-60 ms` lead-in two-tier voice-safe SFX (`Tier 1: 0.36–0.44` on transitions/flashes, `Tier 2: 0.20–0.30` on typing ticks & caption pops) with `SFX_NORM` peak consistency. Strictly blocks all FX/SFX in the first `1.0 s`.
