# Neon Task 10 — Literal Build Spec (4 New `deagzzz2` References)

Measured directly at 60 fps and 48 kHz from the 4 references in `footage/deagzzz2/` (all `1440×1920`, 3:4, 60 fps, AV1 + Opus):
- **`ref_leaked.mp4`** (*"Bro leaked his secret game"*, **22.88 s**, 1372 frames) — **MAIN REFERENCE (especially its ending)**
- **`ref_first_thought.mp4`** (*Speed + Paul Pogba "PP's move"*, **31.90 s**, 1913 frames)
- **`ref_mrbeast.mp4`** (*Speed + MrBeast cake soccer ball*, **26.44 s**, 1585 frames)
- **`ref_bird.mp4`** (*Speed + Kaká + Prime Kaká banner kick*, **41.54 s**, 2490 frames)

> **Coordinate conversion rule:** Every measurement below is given at reference **`1440×1920`** AND converted by **`×0.75`** to our **`1080×1440`** 3:4 build canvas (`x1080 = x1440 × 0.75`, `y1080 = y1440 × 0.75`).

---

## 15-Line "MUST COPY" Checklist

1. **Ending entry hit:** `100 ms` audio micro-dip (`-10 to -15 dB`) -> **1-frame bright flash** (`#FEFEF3` warm white or `#EED8AA` gold) -> **`0.22–0.28 s` vertical directional motion blur** (`Gx/Gy = 2.0–4.1`, exponential ease-out to sharp).
2. **Ending special CC (identical adjustment-layer preset across all 4):** Warm bronze-sepia high-contrast edit grade — `saturate(0.55–0.62)`, warm sepia matrix (`R ×1.08, G ×0.96, B ×0.78` / `sepia(0.34)`), `contrast(1.20)`, crushed shadows + dreamy highlight bloom (`blur 28 px` `screen` @ `30%`).
3. **Ending vignette + flicker + snow overlay:** Heavy radial dark vignette (`-60% to -70%` corner luminance), **S_Flicker exposure pulse** (`brightness 0.82–1.17`, std `±8%`, dominant `8 Hz + 17 Hz`), and **`public/xs/overlays/snow.mp4`** drifting dust/snow (`screen` blend, `25–35%` opacity).
4. **Ending motion:** **Freeze frame** (3/4 refs) OR **10–15% optical-flow slow-mo** (`ref_leaked`) + continuous linear slow zoom-in (**`+3.8% to +4.5%/sec`**) + continuous **S_Shake wiggle** (`±15–30 px` @ 1440w / `±11–22 px` @ 1080w, `±0.4°–0.6°` rot, Motion Tile Mirror Edges ON).
5. **Ending emoji + `*ASTERISK*` stack (shared by all 4):** Apple/iOS emoji (`😭` or `☠️` Skull & Crossbones `U+2620`) at **`237×237 px`** (`178×178 px` @ 1080w), centered **`103 px`** (`77 px` @ 1080w) above `LEMON MILK Bold` red `#EE0006` (or green `#30FF20` italic for aura) `*PUNCHLINE*` (`cap_h 65 px` / `49 px` @ 1080w) at **`y = 62%`** (`1195 px` / `896 px` @ 1080w) — riding the ending shake/zoom.
6. **Ending audio + fade-out:** Heavy distorted **phonk/funk 808 bass drop** explodes at `+0.00 s` (`+20 to +25 dB` sub `<120 Hz`, `0 to +7 dB` vs voice), then **smooth fade to pure `#000000` black** over the last **`0.73–0.82 s`** (range `0.40–1.02 s`).
7. **Mouth/person-tracked captions:** Whenever 2+ people share the frame and the speaker is off-center (`|x - W/2| > 15%`) on a short `1–3 word` line, place caption directly under speaker's mouth at **`dy = +110 px`** (`+82 px` @ 1080w; collarbone/neck, NEVER over eyes/mouth), clamped within safe X margins (`110–1330 px` / `82–998 px` @ 1080w).
8. **Fixed center captions:** Use dead-center (`x = 50%`, `y = 48–50%` = `920–960 px` / `690–720 px` @ 1080w) for single-speaker close-ups and `4–8 word` multi-line sentences; reveal **cumulatively word-by-word** (`50–67 ms` pop-in, `scale 0.85→1.05→1.00`).
9. **Caption styling (`LEMON MILK Bold` / `Bold Italic`):** `cap_h 58–63 px` (`44–47 px` @ 1080w; CSS `font-size ≈ 62–66 px`), **NO thick black outline** — use tight dark drop shadow (`0, +6 px`, blur `12 px`, `#000` `82%`) + soft outer color glow (`blur 24 px`), moving white diagonal shine on colored highlight words, plus occasional **hollow stroke-only** emphasis word (`3 px` stroke @ 1080w).
10. **`*ASTERISK*` top narrative text (`*TRIES IT AGAIN*`, `*MEANWHILE KAKÁ*`, `*WAIT FOR IT*`):** Fixed at top-center **`y = 200 px`** (`150 px` @ 1080w = `10.4%`), `LEMON MILK Bold Italic`, `cap_h 65 px` (`49 px` @ 1080w), **typewriter reveal at `50–56 ms/char`** synced with `public/xs/sfx/se/typing.mp3`, holds `0.45–1.00 s`, fades `0.18 s`.
11. **`*ASTERISK*` mid-frame instant reaction (`*NUTMEGGED*`, `*FAILED*`, `*LAUGHS*`, `*STUCK*`):** Centered **`y = 49.5%`** (`950 px` / `712 px` @ 1080w), `LEMON MILK Bold`, instant `60 ms` scale pop synced with full-frame **colour wash** (red `#EE1520` for fail, B&W for laugh) + buzzer/boom SFX, stays `0.65–1.10 s`.
12. **FX density = `1.0–1.4 FX/sec` (`avg 1.18 FX/sec`):** Prioritize short **`0.30–0.55 s` colour washes** (neon green for money/yes, red for fail, yellow for shock, magenta for sus/weird, cyan for reveal), **1–2 frame white flashes**, **brief B&W reaction dips**, **glowing tracked object highlights**, and **red/green callout circles** over excessive big zooms.
13. **SFX palette & loudness:** SFX hit at **`-1 to +6 dB` vs voice** (`vine_boom.mp3`, `se/camera_shutter.mp3`, `se/ding.mp3` / `mi/bell.mp3`, `se/wrong.mp3`, `se/cash_register.mp3`, `se/typing.mp3`, `mi/whoosh_fast.mp3`). **FIX MISSING `"FAHH!"`:** `mi/faah-fahh.mp3` is a wrong anime gasp — copy **`public/sfx/meme-fahh.mp3`** into `public/xs/sfx/mi/`!
14. **Continuous upbeat BGM (never dead silent):** Keep rhythmic funk/trap/awkward-piano BGM running continuously at **`-3.5 to -6.2 dB` below voice** (`0` true-silence runs `<-42 dBFS` in any video), duck/dip `100 ms` before the ending hit, then slam into the loud ending beat drop.
15. **Tight framing & zero empty frames:** **ZERO** top hook banner text, **ZERO** "looking at nothing" empty frames; open mid-action on the speaker at `t = 0.00 s` with speaker face sized **`18–32%` of frame height**, eye-line at **`y = 22–34%`**, dead air cut to **`140–300 ms`** between dialogue turns, and active head-tracking pan with Motion Tile Mirror Edges.

---

## 1. The Ending (SPECIAL CC + Universal Preset — Copy Literally)

All 4 references drop the **exact same After Effects ending adjustment-layer preset** onto the final **`1.82–2.58 s`** (verified down to sub-pixel identical `S_Shake` trajectories between `ref_first_thought` and `ref_bird`, and identical `8 Hz + 17 Hz` `S_Flicker` brightness waveforms across all 4!).

### 1.1 Special Ending Color Correction (CC) — Measured Pixel-by-Pixel

Measured on pixel-aligned BEFORE vs MID ending frames (`ref_mrbeast` `24.05 s` vs `25.10 s`, `ref_leaked` `20.53 s` vs `21.60 s`, `ref_first_thought` `29.20 s` vs `30.50 s`, `ref_bird` `39.65 s` vs `40.70 s`):

| Property | Measured Effect (Before → Ending) | Exact Build Parameters (Remotion / CSS / Canvas / FFmpeg) |
|---|---|---|
| **Desaturation** | Royal blue shirt `S: 62% → 35%`; Luffy cyan neon `S: 25% → 9%`; green turf turns olive-brown | **`saturate(0.58)`** (range `0.52–0.65`; cools/blues muted hardest) |
| **Warm Sepia-Bronze Tint** | `R/B` jumps `+25% to +42%` (neutral sky `0.94 → 1.26`; grey ceiling `1.09 → 1.37`; MrBeast shadows `1.08 → 1.40`) | **`sepia(0.34)`** OR RGB channel multipliers **`R ×1.08, G ×0.96, B ×0.78`** + warm shadow tint `#2A1F16`, warm highlight tint `#F5EAD8` |
| **Contrast & Tonal Curve** | Luma std increases **`+11% to +34%`** (`ref_leaked` `75.2→83.8`, `ref_mrbeast` `61.4→82.1`); shadows crush `p5: 14–29 → 5–10`; highlights push `p95: 252–254` | **`contrast(1.22)`**, S-curve black point crush `-10` (0–255), highlight lift `+12` |
| **Highlight Bloom / Glow** | Bright whites/skin (Speed's teeth, MrBeast's forehead & shirt, sky behind Pogba, Kaká's smile) bloom softly outward | Duplicate video layer → threshold highlights `> 190` → Gaussian blur **`32 px`** @ 1440w (**`24 px`** @ 1080w) → composite **`screen`** at **`0.28–0.35`** opacity |
| **Heavy Dark Vignette** | Radial luminance drop from center (`r=0`) to corner (`r=1.2`): `ref_leaked` `165→64` (**`-61%`**), `ref_mrbeast` `152→45` (**`-70%`**), `ref_bird` `158→1.3` (**`-99%`**) | Radial gradient overlay: `transparent` from `r = 0–35%` → `rgba(10, 6, 3, 0.45)` at `r = 72%` → `rgba(0, 0, 0, 0.82)` at `r = 100%` (multiply/normal) |
| **Exposure Flicker (`S_Flicker`)** | Identical organic exposure pulse across all 4: **`mult = 0.82–1.17`**, `std = ±8.0%`, FFT peaks at **`8.0 Hz`** (`amp 0.045`), **`17.0 Hz`** (`amp 0.036`), **`1.0 Hz`** (`amp 0.058`) | Per-frame brightness multiplier: `b(t) = 1.0 + 0.055*sin(2π*1.0*t) + 0.045*sin(2π*8.0*t + 1.1) + 0.035*sin(2π*17.0*t + 2.4)` (clamped `[0.82, 1.18]`) |
| **Black & White?** | **NOT pure B&W** — it is **heavy desaturated warm sepia-bronze** (`~40%` color retention; red jerseys & skin stay warm muted red/peach while blues turn slate/charcoal) | Do NOT use `grayscale(1)`; keep `saturate(0.58) sepia(0.34)` |
| **Grain** | No heavy added film grain (`HF` noise stays low `2.5–3.7` and softens slightly due to bloom/Topaz smooth skin) | Optional subtle `2–3%` monochrome grain only |
| **Floating Snow/Dust Overlay** | Diagonal motion-blurred white/grey dust/snow particles drifting across the full frame in `ref_leaked`, `ref_mrbeast`, `ref_bird` | Overlay **`public/xs/overlays/snow.mp4`** (already in repo!), **`mix-blend-mode: screen`**, **`opacity: 0.28–0.35`** |

### 1.2 Ending Entry Transition, Motion, Text/Emoji, Sound & Fade-Out

- **Timing relative to last spoken line:**
  - `ref_leaked`: Last line (`"I remember that!"` + scream) peaks at `20.00–20.53 s` -> **`100 ms` audio dip** (`20.53 s`) -> **ending hits at `20.63 s`** (`+0.65 s` after last word / right at peak scream face) -> lasts **`2.25 s`** (`20.63–22.88 s`).
  - `ref_first_thought`: Last line (`"...a different PP"`) ends at `27.58 s` -> `1.74 s` comedic awkward silent stare on Pogba (with quiet piano) -> **ending hits at `29.32 s`** -> lasts **`2.58 s`** (`29.32–31.90 s`).
  - `ref_mrbeast`: Last line (`"I was like, woah!"`) ends at `23.96 s` -> **`150 ms` gap/dip** -> **ending hits at `24.11 s`** -> lasts **`2.33 s`** (`24.11–26.44 s`).
  - `ref_bird`: Banner unstuck reaction (`"You got it!"`) ends at `37.50 s`, banner finishes unfurling to `39.70 s` -> **ending hits at `39.72 s`** -> lasts **`1.82 s`** (`39.72–41.54 s`).
  - **Rule for Claude:** Trigger ending **`0.10–0.20 s` after the last punchline syllable** (or after a `1.0–1.5 s` silent awkward reaction stare if the joke is a deadpan reaction). Total ending duration: **`2.20–2.40 s`** (match `ref_leaked`'s **`2.25 s`**).

- **Entry transition (`+0.00 s` to `+0.28 s` of ending):**
  1. `t = +0.00 s` (1 frame, `17 ms`): **Bright Flash** (`ref_leaked`: `#FEFEF3` warm white `Y=253`; `ref_mrbeast`: `#EED8AA` gold-white `Y=218`; `ref_bird`: green-dark flash).
  2. `t = +0.02 s` to `+0.25 s` (~14 frames): **Vertical Directional Motion Blur** (`Gx/Gy` spikes to `2.0–4.1` — pure vertical `90°` blur starting at **`~80–110 px`** @ 1440w / **`60–82 px`** @ 1080w, easing exponentially (`cubic-bezier(0.16, 1, 0.3, 1)`) to `0 px` by `+0.27 s`).
  3. `t = +0.15 s` to `+0.25 s`: Ending text + emoji resolve cleanly out of the vertical blur (they are inside the same blurred/shaken precomp!).

- **Ending Motion (measured via 60 fps SIFT affine tracking):**
  - **Base footage speed:**
    - `ref_leaked`: **Ultra slow-mo (`~12–15%` speed optical-flow/Twixtor)** of Speed & fan screaming/laughing.
    - `ref_first_thought`, `ref_mrbeast`: **Exact Freeze Frame (`0%` speed)** of the peak comedic pose.
    - `ref_bird`: **Static portrait photo** (Prime Kaká).
  - **Continuous Zoom-In:** Smooth linear scale push-in from `1.000` -> `1.068` over `1.65–1.80 s` = **`+3.8% to +4.5% per second`** (`+8% to +10%` total over a `2.25 s` ending; `ref_leaked` uses subtle `~+1.5%/sec` with camera drift).
  - **Continuous `S_Shake` Camera Wiggle (identical across all 4):**
    - Horizontal `tx`: `±15–30 px` @ 1440w (**`±11–22 px`** @ 1080w)
    - Vertical `ty`: `±10–25 px` @ 1440w (**`±8–19 px`** @ 1080w)
    - Rotation `rot`: **`±0.35° to ±0.65°`**
    - Dominant motion frequency: **`~3.5–5.5 Hz`** organic Perlin/sine sum; **Motion Tile Mirror Edges** (or pre-scale `1.05×`) so no black edges appear.

- **Ending Text & Emoji Spec (1:1 measured at 1440×1920 & 1080×1440):**

| Reference | Emoji (`1440w` / `1080w`) | Emoji Center `cy` | Gap to Text | Ending Text | Text `cy` | Cap Height (`1440w` / `1080w`) | Font & Core Hex |
|---|---|---|---|---|---|---|---|
| **`ref_leaked`** | `😭` (`238×235` / **`178×176 px`**) | `950 px` (`49.5%`) / **`712 px`** | `106 px` / **`80 px`** | `*BRO PLAYED WHAT?!*` | `1204 px` (`62.7%`) / **`903 px`** | `62 px` / **`46.5 px`** | `LEMON MILK Bold`, `#E80205` |
| **`ref_first_thought`** | `😭` (`234×240` / **`176×180 px`**) | `930 px` (`48.4%`) / **`698 px`** | `102 px` / **`76 px`** | `*BRO IS SO DONE*` | `1185 px` (`61.7%`) / **`889 px`** | `67 px` / **`50.2 px`** | `LEMON MILK Bold`, `#EE0006` |
| **`ref_mrbeast`** | `☠️` (`237×235` / **`178×176 px`**) | `950 px` (`49.5%`) / **`712 px`** | `100 px` / **`75 px`** | `*HIGH RISK NO REWARD*` | `1200 px` (`62.5%`) / **`900 px`** | `66 px` / **`49.5 px`** | `LEMON MILK Bold`, `#E90002` |
| **`ref_bird`** | `☠️` (`238×235` / **`178×176 px`**) | `1145 px` (`59.6%`) / **`859 px`** | `103 px` / **`77 px`** | `*TOO MUCH AURA*` | `1402 px` (`73.0%`) / **`1052 px`** | `69 px` / **`51.8 px`** | `LEMON MILK Bold Italic`, `#30FF20` (+ `#A2FF69`/`#FFF` shine) |

  - **Standard Build Rule (Comedy Ending = `ref_leaked` / `ref_first_thought` / `ref_mrbeast`):**
    - Emoji: Apple/iOS PNG (`😭` or `☠️` `U+2620`), **`178×178 px`** at `1080×1440`, centered at `x = 540 px`, `y = 710 px (49.3%)`, soft drop shadow `0 8px 22px rgba(0,0,0,0.65)` (+ faint warm yellow glow on `😭`).
    - Text: **`LEMON MILK Bold`** ALL CAPS wrapped in `*...*`, CSS `font-size: 68–70 px` (`cap_h = 49 px` @ 1080w), centered at `x = 540 px`, `y = 900 px (62.5%)` (gap `77 px` below emoji), fill **`#EE0006`**, **NO thick black stroke** — use tight black drop shadow `0 5px 10px rgba(0,0,0,0.88)` + outer red glow `0 0 26px rgba(255,0,0,0.75)` + `0 0 48px rgba(255,0,0,0.40)`.
    - Animation: Enters inside the vertical-blur precomp at `+0.15 s`, rides the ending `S_Shake` + `+4%/sec` zoom-in continuously, and fades out with the full frame.

- **Ending Sound & How the Video Ends:**
  - **Audio:** `100 ms` dip (`-10 to -15 dB`) right before `+0.00 s` -> **Impact/Shutter/Vine Boom + Heavy Distorted Phonk/Funk 808 Beat Drop** (`ref_leaked` & `ref_mrbeast` literally use the exact same `100 BPM` phonk drop; `ref_first_thought` uses a saxophone+808 beat drop; `ref_bird` uses a Brazilian funk 808 drop). Sub-bass `<120 Hz` jumps **`+20 to +25 dB`**, overall ending plateau sits **`0 to +7 dB` louder than voice** (`ref_leaked: +0.5 dB`, `ref_mrbeast: +7.2 dB`, `ref_bird: +2.9 dB`).
  - **Video End (ALL 4):** **Smooth fade to pure `#000000` black** (NOT a hard cut, NOT a loop point!):
    - `ref_leaked`: fades `22.11 s → 22.85 s` (**`0.73 s`**, hits `Y = 0.00` on last frame)
    - `ref_first_thought`: fades `30.83 s → 31.85 s` (**`1.02 s`**, hits `Y = 1.04`)
    - `ref_mrbeast`: fades `25.59 s → 26.41 s` (**`0.82 s`**, hits `Y = 0.38`)
    - `ref_bird`: fades `41.12 s → 41.52 s` (**`0.40 s`**, hits `Y = 0.71`, audio also fades `-20 dB`)
    - **Build spec:** Fade video linearly/ease-in-out to pure `#000000` over the final **`0.75 s`**; either let the phonk bass ride out to `-4 dB` fade in the last `0.25 s` (`ref_leaked`/`ref_mrbeast`) or fade audio `-18 dB` over the last `0.50 s` (`ref_bird`).

### 1.3 Frame-by-Frame Timelines of the Last 4 Seconds (All 4 References)

#### A. `ref_leaked.mp4` (`22.881 s` total — Last 4 s: `18.88 s → 22.88 s`)
| Timestamp (`-from end`) | Visual / Motion | Text / Overlay | Audio |
|---|---|---|---|
| `18.88–19.15 s` (`-4.00→-3.73`) | Two-shot close-up (Speed left, fan right); normal warm color (`Sat 41%`, `Y 104–118`) | `CAME AT THE` (white) `SAME TIME` (red `#EE0006`) centered `y=50%` | Fan speaking (`-8 dBFS`) over upbeat `"go go"` BGM |
| `19.20–19.58 s` (`-3.68→-3.30`) | Camera shakes gently; Speed laughs & reacts | `BRO` (green `#29FF20`) tracked right-center (`x=56%`) | Fan interjects `"bro"` |
| `19.60–20.45 s` (`-3.28→-2.43`) | Speed & fan burst into screaming laugh, leaning toward camera | `I REMEMBER THAT` (yellow `#FFFF24`) pops word-by-word centered, fades out `20.20–20.43 s` | Speed: `"I remember that!"` (`-6 dBFS`) |
| `20.45–20.61 s` (`-2.43→-2.27`) | Both faces huge & wide-open screaming toward camera; fast camera movement (`MAD 18→29`) | No caption | **`20.53 s`: `100 ms` audio dip (`-22 dBFS`, sub `-52 dB`)** |
| **`20.631 s` (`-2.25 s`, f164)** | **1-FRAME WARM-WHITE FLASH** (`RGB 254,254,243`, `Y=252.9`, `MAD=127.3`) | Clean flash | **IMPACT + PHONK 808 BASS DROP HITS** (`All -7.3→-5.1 dB`, `Sub -5.4 dB`) |
| `20.648–20.848 s` (`-2.23→-2.03`) | **Vertical directional blur** (`Gx/Gy 3.77→1.26`, `Lap 85→105`) easing out; **Special Ending CC + vignette + snow overlay + flicker ON** | **`20.781 s` (f173):** `*BRO PLAYED WHAT?!*` + `😭` appear & de-blur over `5 frames (83 ms)` | Heavy phonk bass (`-5.1 dBFS`) |
| `20.86–22.10 s` (`-2.02→-0.78`) | **12–15% ultra slow-mo** of both screaming + **`S_Shake`** (`tx ±20 px`, `ty ±20 px`, `rot ±0.6°`) + **`S_Flicker`** (`Y 89–135`, `8 Hz + 17 Hz`) + drifting `snow.mp4` | `😭` (`238×235 px` @ `y=49.5%`) + `*BRO PLAYED WHAT?!*` (`#E80205`, `y=62.7%`) riding shake | Phonk beat pulsing every `0.60 s` (`100 BPM`: `20.73, 21.33, 21.93, 22.43 s`) |
| `22.11–22.86 s` (`-0.77→-0.02`) | **Smooth `0.73 s` fade to pure black** (`Y 107→0.00`); slow-mo & shake continue underneath | Text + emoji fade with frame (`Y=0.00` at `22.864 s`) | Phonk rides to `-10 dBFS` end cut |

#### B. `ref_first_thought.mp4` (`31.901 s` total — Last 4 s: `27.90 s → 31.90 s`)
| Timestamp (`-from end`) | Visual / Motion | Text / Overlay | Audio |
|---|---|---|---|
| `27.90–28.10 s` (`-4.00→-3.80`) | Fast horizontal **whip pan** right from Speed to Pogba (`motion blur`) | `DIFFERENT PP` (red) whips off-screen | Fast whoosh (`27.85 s`) |
| `28.10–29.30 s` (`-3.80→-2.60`) | Pogba solo medium-wide shot; lifts hand to cap in stunned silence (`Sat 19%`, cool sky `R/B=0.94`) | None (deliberate deadpan beat) | Quiet awkward piano loop (`-17 to -28 dBFS`) |
| **`29.318–29.618 s` (`-2.58→-2.28`)** | **Hard cut to wide 2-shot freeze** + **heavy vertical directional blur** (`Gx/Gy 2.23`, `Lap 64–108`) + **Special Ending CC ON** (`R/B 0.94→1.26`) | **`29.518 s` (f155):** `*BRO IS SO DONE*` + `😭` + glowing **red circle** around Pogba's head resolve out of blur (`~100 ms`) | **`29.32 s`: VINE BOOM / IMPACT + SAXOPHONE/808 BEAT DROP** (`All -7.0 dB`, `Sub -8.8 dB`) |
| `29.65–30.82 s` (`-2.25→-1.08`) | **100% FREEZE FRAME** + linear zoom-in (`1.000→1.038`, **`+3.8%/sec`**) + **`S_Shake`** (`tx ±20 px, ty ±15 px`) + **`S_Flicker`** (`Y 102–140`) | `😭` (`234×240 px`, `y=48.4%`) + `*BRO IS SO DONE*` (`#EE0006`, `y=61.7%`) + red circle | Saxophone + 808 beat pulsing every `0.65 s` (`29.32, 29.97, 30.62, 31.22, 31.82 s`) |
| `30.83–31.88 s` (`-1.07→-0.02`) | **Smooth `1.02 s` fade to black** (`Y 114→1.04`); zoom reaches `+6.83%` | Text + emoji + circle fade with frame | Beat continues to final kick at `31.82 s` |

#### C. `ref_mrbeast.mp4` (`26.441 s` total — Last 4 s: `22.44 s → 26.44 s`)
| Timestamp (`-from end`) | Visual / Motion | Text / Overlay | Audio |
|---|---|---|---|
| `22.44–23.35 s` (`-4.00→-3.09`) | MrBeast medium shot leaning forward, holding up 2 fingers (`Sat 26%`, cool blue Luffy sign) | `WHEN HE HIT IT THAT SECOND TIME` (white + red `HE HIT` / pink `SECOND`) centered `y=52%` | MrBeast speaking (`-6 to -10 dBFS`) over `"go go"` BGM |
| `23.35–24.09 s` (`-3.09→-2.35`) | MrBeast tightens fists, wide-eyed `"woah"` expression | `I WAS LIKE-` (cyan `#29FFFD`, `23.35–23.75 s`) -> `WOAH` (red→yellow→green `#29FF20`, `23.79–24.09 s`) | `"I was like, woah!"` -> **`24.01 s`: `100 ms` audio dip (`-21 dBFS`, sub `-44 dB`)** |
| **`24.108 s` (`-2.33 s`, f158)** | **1-FRAME WARM GOLD FLASH** (`RGB 238,216,170`, `Y=217.7`, `MAD=150.5`) | Flash | **IMPACT + PHONK 808 BASS DROP HITS** (`All -2.1 dB`, `Sub -2.9 dB`, `+7.2 dB` vs voice!) |
| `24.124–24.391 s` (`-2.32→-2.05`) | **Vertical directional blur** (`Gx/Gy 4.12→1.16`, `Lap 50–78`) + **Special Ending CC** (blue sign turns sepia-white!) + snow overlay | **`24.308 s` (f170):** `*HIGH RISK NO REWARD*` + `☠️` resolve out of vertical blur (`~83 ms`) | Heavy distorted phonk drop (`-2.1 dBFS`) |
| `24.40–25.58 s` (`-2.04→-0.86`) | **100% FREEZE FRAME** + linear zoom-in (`+4.1%/sec`) + **`S_Shake`** + **`S_Flicker`** (`Y 60–97`, `8 Hz + 17 Hz`) + `snow.mp4` | `☠️` (`237×235 px`, `y=49.5%`) + `*HIGH RISK NO REWARD*` (`#E90002`, `y=62.5%`) | Same `100 BPM` phonk drop as `ref_leaked` (`24.21, 24.81, 25.36, 25.91 s`) |
| `25.59–26.42 s` (`-0.85→-0.02`) | **Smooth `0.82 s` fade to black** (`Y 73→0.38`); zoom reaches `+6.80%` | Text + skull fade with frame | Loud phonk rides to end (`-2.2 dBFS`) |

#### D. `ref_bird.mp4` (`41.541 s` total — Last 4 s: `37.54 s → 41.54 s`)
| Timestamp (`-from end`) | Visual / Motion | Text / Overlay | Audio |
|---|---|---|---|
| `37.54–39.70 s` (`-4.00→-1.84`) | Stadium banner finishes unfurling (`welcome kaká from adidas & KEITH`), camera pulls back to show Kaká from behind | None | Crowd cheers + Brazilian funk vocal build-up (`-14 dBFS`) |
| **`39.724–40.041 s` (`-1.82→-1.50`)** | **Hard cut to Prime Kaká AC Milan portrait** + **green-dark vertical directional blur** (`Gx/Gy 2.94`, `Lap 8–52`) + **Special Ending CC** (`R/B 0.96→1.35`, corner vig `-99%`) | **`39.958 s` (f202):** `*TOO MUCH AURA*` + `☠️` + faint floating skull bokeh + `snow.mp4` resolve out of blur | **`39.72 s`: MASSIVE SUB DROP + BRAZILIAN PHONK DROP** (`All -3.7 dB`, `Sub -3.5 dB`) |
| `40.06–41.10 s` (`-1.48→-0.44`) | **STILL PHOTO** + linear zoom-in (`+5.3%/sec`, `+5.83%` total) + **EXACT same `S_Shake` & `S_Flicker` preset** as `ref_first_thought`! | `☠️` (`238×235 px`, `y=59.6%`) + `*TOO MUCH AURA*` (neon green `#30FF20` italic + moving white shine, `y=73.0%`) | Heavy funk bass decays smoothly from `-3.7 dB` (`40.0 s`) to `-22 dB` (`41.0 s`) |
| `41.12–41.52 s` (`-0.42→-0.02`) | **Smooth `0.40 s` fade to black** (`Y 40→0.71`) | Text + skull fade with frame | Audio fades out (`-28.9 dBFS` last 100 ms) |

### 1.4 Shared Elements Matrix (What ALL 4 Endings Have in Common)
- **4/4 share:** Special warm-sepia/bronze desaturated high-contrast CC (`R/B +25–42%`), heavy radial vignette, `8 Hz + 17 Hz` `S_Flicker` (`±8%` std), `0.22–0.30 s` vertical directional blur entry, continuous `S_Shake` (`±15–30 px` @ 1440w), slow zoom-in (`+1.5 to +5.3%/sec`), `237×237 px` (`178×178 px` @ 1080w) iOS emoji centered `103 px` (`77 px` @ 1080w) above glowing `LEMON MILK` `*ASTERISK*` punchline, loud sub-bass beat drop (`+20 dB` sub), and smooth fade to `#000000` black (`0.40–1.02 s`).
- **3/4 share:** Red `#EE0006` upright `LEMON MILK Bold` ending text at `y = 62%` (all 3 comedy videos; `ref_bird` is an aura-flex video so it uses green italic at `y = 73%`); freeze frame / still photo (`ref_leaked` uses 12–15% slow-mo instead); `snow.mp4` dust overlay (prominent in `ref_leaked`, `ref_mrbeast`, `ref_bird`).

---

## 2. Captions That Follow the Mouth / Person vs Fixed Center

### 2.1 Exact Decision Rule: Tracked vs Fixed Center

| Mode | Trigger Condition | Exact Position (`1440×1920`) | Exact Position (`1080×1440`) | Observed Examples |
|---|---|---|---|---|
| **Speaker / Mouth-Tracked** | **2+ people in frame** AND speaker is **off-center (`|mouth_x - W/2| > 15% W`)** AND line is **short (`1–3 words`)** | `x = clamp(mouth_x, 180, 1260)` (nudged `25–145 px` inward near edges); **`y = mouth_y + 110 px`** (range `+85 to +145 px`, directly over collarbone/neck) | `x = clamp(mouth_x, 135, 945)`; **`y = mouth_y + 82 px`** (range `+64 to +109 px`) | `YES BRO` (`ref_leaked` 3.4s: mouth `1175,980` → text `1030,1065`, `dy=+85`); `SPEED` (`ref_mrbeast` 0.4s: mouth `1020,390` → text `900,535`, `dy=+145`); `SORRY` (`ref_first_thought` 12.3s: mouth `925,450` → text `890,560`, `dy=+110`); `ONE SECOND` (`ref_bird` 25.9s: mouth `455,1010` → text `430,1120`, `dy=+110`); `DON'T WORRY` (`ref_bird` 28.8s: tracks Kaká left-to-right at `dy=+120`) |
| **Fixed Center** | **Single speaker centered**, OR **multi-word line (`4–8 words`)** spanning 2 lines across a two-shot | **`x = 720 px` (`50%`)**, **`y = 920–960 px` (`48–50%`)** | **`x = 540 px` (`50%`)**, **`y = 690–720 px` (`48–50%`)** | `HOW YOU GOT MY` (`ref_leaked` 0.5s: `720,950`), `POKE THE BONER / IN THE BATHROOM?` (`ref_leaked` 14.3s: `720,940`), `IF YOU CAN JUGGLE THIS 10 TIMES` (`ref_mrbeast` 2.3s: `720,950`), `I'M GONNA TEACH YOU SOMETHING` (`ref_first_thought` 0.7s: `720,925`) |

- **CRITICAL RULE:** Tracked captions sit **below the mouth on the neck/upper chest** (`+82 px` @ 1080w) — they **NEVER** cover the speaker's eyes or mouth, and they follow the speaker smoothly when the speaker walks (`DON'T WORRY` in `ref_bird` `28.4–29.4 s`)!

### 2.2 Caption Typography, Palette, Stroke, Shadow, Glow & Animation

- **Font:** **`LEMON MILK Bold`** (`public/fonts/lemonmilk/LEMONMILK-Bold.otf`) — ALL CAPS. Occasional emphatic callouts (`SPEED`, `DON'T WORRY`) use **`LEMON MILK Bold Italic`** (`LEMONMILK-BoldItalic.otf`).
- **Size:**
  - Standard dialogue: `cap_h = 58–63 px` @ 1440w → **`cap_h = 43.5–47.2 px`** @ 1080w (**CSS `font-size: 62–66 px`**).
  - Compact side-tracked interjections (`YES BRO`, `ONE SECOND`): `cap_h = 52 px` @ 1440w → **`39 px`** @ 1080w (**CSS `font-size: 54 px`**).
- **Exact Measured Hex Colour Palette:**
  - **Neutral / Setup words:** Pure White **`#FFFFFF`**
  - **Money / Yes / Positive / Skill:** Neon Green **`#24FF18` / `#29FF20`** or Lime **`#A7FF1C`**
  - **Questions / Hype / Setup Highlight:** Bright Yellow **`#FFFF24`**
  - **Sus / Weird / Surprise / Meme emphasis:** Hot Pink / Magenta **`#EE21D7`**
  - **Calm / Cool / Side speaker / Punch-back:** Electric Cyan **`#29FFFD` / `#50FFF1`**
  - **Danger / Shock / Anger / Swear / Fail:** Pure Red **`#EE0006` / `#ED1B09`**
  - **Hollow Emphasis Variant** (e.g., `BATHROOM?` in `ref_leaked` `14.3 s`, `SPEED` in `ref_mrbeast` `0.4 s`): Transparent or dark-tinted fill + **`4 px` stroke** @ 1440w (**`3 px`** @ 1080w) in `#FF36B5` / `#FF1212` + outer glow.
- **Stroke, Shadow, Glow & Shine (NO thick black cartoon stroke!):**
  - **Stroke:** None on solid words (`0 px` black outline).
  - **Drop Shadow:** Tight dark shadow for legibility over bright backgrounds: `0, +6 px` (`+4.5 px` @ 1080w), blur `12 px` (`9 px` @ 1080w), `rgba(0, 0, 0, 0.82)`.
  - **Outer Glow:** Matching fill color glow: `0, 0`, blur `24–30 px` (`18–22 px` @ 1080w), `55–70%` opacity (white words use soft black/grey ambient shadow `blur 18 px` instead of bright white halo).
  - **Moving White Shine:** Applied selectively to colored highlight words & `*ASTERISK*` headers (diagonal `105°` soft white reflection sweep across colored glyphs, matching `DEAGZZZ_STYLE.md`).
- **Words Per Caption & Pop Animation (measured at 60 fps):**
  - **Words per caption group:** **1–3 words** for punchy reactions/tracked lines (`45%` of lines), **4–7 words** split across 1–2 lines for full sentences (`55%` of lines).
  - **Reveal pattern:** **Cumulative word-by-word build** on the same line (`HIGH` -> `HIGH SCHOOL` -> `HIGH SCHOOL PICTURE` -> `BRO?`), with 1–2 key words colored differently from white setup words!
  - **Word pop-in curve (measured on `ref_leaked` & `ref_mrbeast` at 60 fps):** Each word enters over **3–4 frames (`50–67 ms`)**: `opacity: 0 → 1`, `scale: 0.78 → 1.06 → 1.00` (fast ease-out overshoot, `cubic-bezier(0.22, 1.25, 0.36, 1)`), subtle floating idle drift (`±4 px` @ 1080w). Exit: instant cut to next group or `80–120 ms` fast opacity fade.

---

## 3. `*ASTERISK*` Action Text & Player Tracking Tags

Deagzzz uses **3 distinct `*ASTERISK*` action-text formats** plus **1 head-tracked player tag format**:

| Subtype | Examples | Position (`1440w` / `1080w`) | Tracking / Motion | Font & Colour | Duration | Entry / Exit Animation |
|---|---|---|---|---|---|---|
| **1. Top Narrative Action** | `*TRIES IT AGAIN*` (`ref_first_thought` 13.2s), `*MEANWHILE KAKÁ*` (`ref_bird` 7.1s), `*WAIT FOR IT*` (`ref_bird` 29.5s) | Top-center **`y = 200 px` (`10.4%`)** / **`150 px`** @ 1080w; `cx = 50%` (right above subject's head) | Gentle floating drift (`±6 px`) + slow `+2.5%` scale creep | **`LEMON MILK Bold Italic`**, `cap_h 62–69 px` (**`46.5–51.8 px`** @ 1080w). Green `#93FF62`, Cyan `#29FFFD`, Red `#F13633` + moving white shine + glow | **`1.25–1.90 s`** (`0.80–0.90 s` typing + `0.45–1.00 s` hold) | **Entry:** **Typewriter char-by-char at `50–56 ms/char`** (`18–20 chars/s`) synced to `se/typing.mp3`. **Exit:** `0.18 s` opacity fade (or hard cut to flash). |
| **2. Mid-Frame Instant Action / Reaction** | `*NUTMEGGED*` (`ref_first_thought` 10.8s), `*FAILED*` (`ref_mrbeast` 17.2s, `ref_first_thought` 14.6s @ `y=14%`), `*LAUGHS*` (`ref_mrbeast` 19.5s), `*STUCK*` (`ref_bird` 24.3s), `*MEANWHILE PRIME KAKÁ*` (`ref_bird` 16.8s) | Dead center **`y = 950 px` (`49.5%`)** / **`712 px`** @ 1080w (or `y = 14%` above runner on `ref_first_thought` `*FAILED*`, `y = 56%` next to red arrow on `*STUCK*`) | Continuous slow scale-up (`+5% to +11%` over hold) + subtle micro-shake (`±4 px`) | **`LEMON MILK Bold`** upright (Italic on `*MEANWHILE PRIME KAKÁ*`), `cap_h 59–77 px` (**`44–58 px`** @ 1080w). Red `#ED1B09` (fail/nutmeg/stuck), Lime `#B0FF1A` (laughs), Cyan `#29FFFD` (meanwhile) | **`0.65–1.10 s`** (`1.80 s` for typewriter `*MEANWHILE PRIME KAKÁ*`) | **Entry:** `50–67 ms` impact pop (`scale 0.80→1.06→1.00`) synced to colour wash + SFX. **Exit:** `0.15 s` fade OR **horizontal RGB glitch split** (`ref_first_thought` `15.4 s`). |
| **3. Ending Punchline** | `*BRO PLAYED WHAT?!*`, `*BRO IS SO DONE*`, `*HIGH RISK NO REWARD*`, `*TOO MUCH AURA*` | **`y = 1195 px` (`62.3%`)** / **`896 px`** @ 1080w (`73%` on headshot `ref_bird`), `103 px` (`77 px`) below emoji | Rides full-frame ending `S_Shake` + `+4%/sec` zoom-in | `LEMON MILK Bold` `#EE0006` (or Bold Italic `#30FF20` for aura), `cap_h 62–69 px` (**`47–52 px`** @ 1080w) | **`1.55–2.20 s`** (entire ending) | **Entry:** De-blurs out of ending vertical blur (`+0.15 s`). **Exit:** Fades to black with frame (`0.75 s`). |
| **4. Head-Tracked Player Tag** | `POGBA ▼` (`ref_first_thought` 0.0–2.0s), `KAKÁ ▼` (`ref_bird` 1.6–3.2s) | Directly **above player's head**: `x = head_cx`, **`y = head_top - 70 px`** (**`-52 px`** @ 1080w) | **Actively tracks player's head `(x, y)` every frame** even as they move across/off screen! | `LEMON MILK Bold` Cyan `#29FFFD` + soft cyan glow + red downward triangle `▼` (`#EE0006`) centered below name | **`1.6–2.0 s`** | **Entry:** Pops in on cyan flash (`ref_bird`) or present from `t=0` (`ref_first_thought`). **Exit:** Tracks off-screen or `0.15 s` fade. |

---

## 4. Complete Effects Inventory (Every Timestamp + Avg FX/sec)

### 4.1 `ref_leaked.mp4` (`22.88 s`) — **24 FX (`1.05 FX/sec`)**
- `0.00–1.60 s`: Subtle impact micro-zoom (`+1.7%`) on beat + cumulative pink/green captions
- `3.20–3.60 s`: Mouth-tracked cyan caption (`YES BRO`)
- `4.40–4.75 s`: **Yellow colour wash / flash** (`RGB 206,193,79`, peak `~70%`, `0.35 s` exponential decay) + micro-shake on `OH!`
- `6.40–6.95 s`: Punch-in crop on photo card held in hands (`scale ~1.35×` via cut)
- `7.00–7.10 s`: **White camera flash** (`Y=243`, `0.10 s` decay) -> freeze on high-school basketball photo
- `7.10–8.05 s`: **Dual callout circles overlay** (glowing red circle around Speed + glowing green circle around friend) + slow zoom-in (`~+5%`)
- `8.05–8.25 s`: **Red/orange film-burn flash** (`RGB 216,152,125`) transitioning out of photo
- `8.25–8.85 s`: **B&W desaturation** (`Sat 12%`) + soft blur ramp back into color on `WE WERE IN THE SAME`
- `10.00 s`: Cut to medium close-up of fan (framing zoom)
- `11.00 s`: Cut back to two-shot + soft shake
- `14.30 s`: **Hollow pink stroke text** on `BATHROOM?`
- `14.80–15.25 s`: **Bright Neon Green colour wash** (`RGB 144,244,95`, `0.45 s` decay) + **`-9% → +2%` impact recoil zoom** (`14.80–15.15 s`) on `YES BRO`
- `16.80–17.25 s`: **B&W flash/desaturation** (`Sat 4.1%`) + light leak transition on `AND UMM-`
- `20.63 s`: **1-frame warm-white flash** (`Y=253`)
- `20.65–20.85 s`: **Vertical directional motion blur** (`Gx/Gy 3.77`, `0.20 s`)
- `20.65–22.86 s`: **Special Ending CC** + **heavy vignette** + **`S_Flicker`** (`8/17 Hz`) + **`S_Shake`** + **`snow.mp4` overlay** + **12–15% ultra slow-mo** + **`😭` + `*BRO PLAYED WHAT?!*` overlay**
- `22.11–22.86 s`: **`0.73 s` fade to black**

### 4.2 `ref_first_thought.mp4` (`31.90 s`) — **32 FX (`1.00 FX/sec`)**
- `0.00–2.00 s`: **Head-tracked player tag** `POGBA ▼` (tracks `x: 82% → 51%`)
- `3.15–3.75 s`: **Glowing neon green aura tracking soccer ball** in mid-air
- `4.00–4.85 s`: Punch-in/whip framing on Pogba back + censored caption
- `6.40–6.52 s`: **Full white flash transition** (`Y=254`)
- `7.80–8.15 s`: **Glowing green ball highlight** during juggle
- `8.65–8.95 s`: **Warm yellow-white flash / film burn** (`Y=238`) transition to Speed close-up
- `10.60–10.75 s`: **Green ball glow** right as Pogba nutmegs Speed
- `10.80–11.15 s`: **Deep Red colour wash** (`RGB 199,22,39`, `0.35 s` decay) + **`*NUTMEGGED*`** impact pop
- `11.10–11.60 s`: **Red danger glow** tracking the ball on the grass
- `12.20–12.90 s`: Mouth-tracked `SORRY` (yellow→red→yellow)
- `13.00–13.12 s`: **Full white flash transition** (`Y=253`)
- `13.20–14.45 s`: **`*TRIES IT AGAIN*` typewriter** (`50 ms/char`)
- `14.60–14.95 s`: **Deep Red colour wash** (`RGB 179,49,59`, `0.35 s` decay) + **`*FAILED*`**
- `15.40–15.52 s`: **Horizontal RGB split / glitch echo exit** on `*FAILED*`
- `15.55–16.05 s`: **B&W flash/desaturation** (`Sat 3.3%`, `0.50 s` color recovery) on `BRO`
- `21.80–22.10 s`: **Bright Yellow flash wash** (`Y=213`) on `PP?`
- `27.00–27.38 s`: **Bright Magenta/Pink colour wash** (`RGB 207,26,176`, `0.38 s` decay) + **`-6%` recoil shake** on `DIFFERENT PP`
- `27.85–28.10 s`: **Fast horizontal whip-pan motion blur** to Pogba
- `29.32–29.62 s`: **Vertical directional blur entry** (`0.30 s`)
- `29.32–31.88 s`: **Freeze frame** + **Special Ending CC** + **vignette** + **`S_Flicker`** + **`S_Shake`** + **`+3.8%/sec` zoom-in** + **glowing red circle around Pogba** + **`😭` + `*BRO IS SO DONE*`**
- `30.83–31.88 s`: **`1.02 s` fade to black**

### 4.3 `ref_mrbeast.mp4` (`26.44 s`) — **36 FX (`1.36 FX/sec`)**
- `0.00–0.85 s`: Mouth-tracked red hollow/glowing `SPEED`
- `1.40–2.25 s`: **Green glow aura** tracking soccer ball in MrBeast's hands
- `3.40–3.82 s`: **Bright Neon Green colour wash** (`RGB 72,217,51`, `0.42 s` decay) on `A MILLION DOLLARS`
- `3.95–4.15 s`: **Fast horizontal whip-pan blur** to Speed + fiery red blurred `WHAT?`
- `8.20–9.10 s`: **Floating 🍰 Cake Emoji overlay** centered below `IT'S MADE OF CAKE`
- `11.00–11.12 s`: **Digital scanline / RGB glitch transition**
- `11.15–11.60 s`: **B&W desaturation** (`Sat 7.8%`) + subtle rack blur on `ALRIGHT READY?`
- `11.80–12.35 s`: **Bright Neon Green colour wash** (`RGB 79,236,51`, `0.55 s` decay) on `$1,000,000`
- `14.60–17.00 s`: **Tracked juggle counter numbers** (`1` yellow, `2` magenta, `3` cyan, `4` green) popping near the ball/foot
- `17.20–17.65 s`: **Deep Red colour wash** (`RGB 148,15,25`, `0.45 s` decay) + **`*FAILED*`** + impact shake
- `18.00–18.30 s`: **Orange-red film burn flash** (`RGB 236,127,92`)
- `19.40–19.95 s`: **B&W desaturation (`Sat 8.1%`) + slow-mo** + scaling lime `*LAUGHS*` (`+11%`)
- `21.40 s`: Cut to MrBeast wide -> `22.40 s` slight zoom-in -> `23.40 s` closer crop
- `24.11 s`: **1-frame warm gold flash** (`Y=218`)
- `24.12–24.39 s`: **Vertical directional motion blur** (`Gx/Gy 4.12`, `0.27 s`)
- `24.12–26.42 s`: **Freeze frame** + **Special Ending CC** + **heavy vignette** + **`S_Flicker`** (`8/17 Hz`) + **`S_Shake`** + **`+4.1%/sec` zoom-in** + **`snow.mp4`** + **`☠️` + `*HIGH RISK NO REWARD*`**
- `25.59–26.42 s`: **`0.82 s` fade to black**

### 4.4 `ref_bird.mp4` (`41.54 s`) — **54 FX (`1.30 FX/sec`)**
- `1.60–1.95 s`: **Bright Cyan colour wash** (`RGB 105,218,216`, `0.35 s` decay) + **head-tracked `KAKÁ ▼` tag** (`1.60–3.20 s`)
- `4.05–4.95 s`: **Green glow aura** tracking ball mid-air (2 bounces) -> `5.00–5.30 s` **Red glow aura** when ball hits bystander
- `6.80–7.15 s`: **Gaussian blur rack transition** to Kaká
- `7.15–8.88 s`: **`*MEANWHILE KAKÁ*` typewriter** (`56 ms/char`)
- `9.40–12.80 s`: **6× rhythmic green ball-glow flashes** synced to every juggle touch (`9.44, 9.90, 10.62, 11.12, 11.64, 12.10 s`)
- `13.20 s`: Bright exposure pop on Speed reaction (`DAMN OKAY`)
- `16.60–16.75 s`: **Full white flash transition** (`Y=253`) into Prime Kaká stadium footage
- `16.80–18.65 s`: **`*MEANWHILE PRIME KAKÁ*` typewriter**
- `18.80–19.20 s`: **B&W flash + horizontal light-bar wipe** (`Sat 3.1%`)
- `21.75–22.25 s`: **Fast horizontal whip-pan motion blur** (`0.50 s`) to stadium banner
- `24.15–24.35 s`: **White flash** (`Y=215`) -> **B&W freeze** (`24.35–25.15 s`) + **glowing red circle + curved red arrow + `*STUCK*`**
- `25.20–25.55 s`: **Red/orange burn flash → bright yellow-white flash** (`Y=246`)
- `25.60–25.95 s`: **B&W fade-back to color** + mouth-tracked `ONE SECOND` / `GUYS?` / `"IT'S STUCK"` / `DON'T WORRY`
- `29.50–31.35 s`: **`*WAIT FOR IT*` typewriter**
- `31.40–31.65 s`: **Rack focus blur** -> **tracked glowing red circle** around ball on grass (`31.50–33.40 s`)
- `33.55–34.30 s`: **Orange-gold glow** tracking kicked ball flying up to banner
- `35.80–36.25 s`: **Bright Neon Green colour wash** (`RGB 169,236,175`, `0.45 s` decay) + green impact glow on banner
- `39.72–40.04 s`: **Green-dark vertical directional blur** (`0.32 s`)
- `39.72–41.52 s`: **Prime Kaká still** + **Special Ending CC** + **vignette** + **`S_Flicker`** + **`S_Shake`** + **`+5.3%/sec` zoom-in** + **`snow.mp4`** + **ghosted skull bokeh** + **`☠️` + `*TOO MUCH AURA*`**
- `41.12–41.52 s`: **`0.40 s` fade to black**

### 4.5 Average FX Density Summary
| Video | Duration | Total Distinct FX Events | Average FX / sec |
|---|---:|---:|---:|
| `ref_leaked.mp4` | `22.88 s` | 24 | **`1.05 FX/sec`** |
| `ref_first_thought.mp4` | `31.90 s` | 32 | **`1.00 FX/sec`** |
| `ref_mrbeast.mp4` | `26.44 s` | 36 | **`1.36 FX/sec`** |
| `ref_bird.mp4` | `41.54 s` | 54 | **`1.30 FX/sec`** |
| **Overall Average** | **`30.69 s`** | **146 total** | **`1.18 FX/sec`** (target **`1.0–1.4 FX/sec`**) |

---

## 5. SFX Breakdown, Loudness, Local File Matching & Missing Sounds

### 5.1 Complete Timestamped SFX Log (All 4 References)

| Video | Timestamp | SFX Type | Synced To | Loudness vs Voice | Best Match in `public/xs/sfx/` |
|---|---|---|---|---|---|
| **`ref_leaked`** | `4.40 s` | Pop / impact whoosh | Yellow flash `OH!` | `-1 dB` | `mi/whoosh_fast.mp3` + `se/pop.mp3` |
| **`ref_leaked`** | `7.00–7.04 s` | **Camera shutter/flash + Vine boom** | White flash → high school photo | **`-0.3 dB`** (`Sub -10 dBFS`) | `se/camera_shutter.mp3` + `mi/vine_boom.mp3` |
| **`ref_leaked`** | `8.15 s` | Film burn / whoosh | Red flash out of photo | `-2 dB` | `mi/film_burn.mp3` (trimmed `0.4 s`) |
| **`ref_leaked`** | `10.88 s` | Crisp click / pop | Caption `BRO` cut | `-5 dB` | `se/pop.mp3` / `se/mouse_click.mp3` |
| **`ref_leaked`** | `14.80–14.82 s` | **Vine boom + Bell/ding** | Neon green wash `"YES BRO"` | **`-3.8 dB`** (`Sub -14 dBFS`, `+17 dB` jump) | `mi/vine_boom.mp3` + `mi/bell.mp3` (or `se/ding.mp3`) |
| **`ref_leaked`** | `16.80 s` | Glitch / whoosh | B&W flash `"AND UMM-"` | `-2 dB` | `mi/glitch_static.mp3` (trimmed `0.3 s`) |
| **`ref_leaked`** | **`20.63 s` (END)** | **Camera flash/impact + Phonk 808 drop** | Ending 1-frame flash & blur | **`+0.5 dB`** (peak `+2.6 dB`, `Sub -5.4 dBFS`) | `se/camera_flash.mp3` + `mi/sub_drop.mp3` + Phonk drop |
| **`ref_first_thought`** | `2.74, 3.28 s` | Football kick + sparkle ding | Pogba glowing green ball touches | **`+4.1 to +5.5 dB`** | `se/kick_ball.mp3` + `se/ding.mp3` |
| **`ref_first_thought`** | `3.95, 9.00 s` | Censor bleep (1 kHz) | `"F*CK"` swear censor | `0 dB` | *(Synthesize 1 kHz sine, `0.25 s`)* |
| **`ref_first_thought`** | `6.40, 8.80, 13.00 s` | Camera flash / whoosh | White flash transitions | `-2 dB` | `se/camera_flash.mp3` / `mi/whoosh_fast.mp3` |
| **`ref_first_thought`** | `10.80 s` | **Wrong buzzer / Vine boom → Awkward piano starts** | Red wash `*NUTMEGGED*` | `+2 dB` | `se/missed_wrong.mp3` + `mi/vine_boom.mp3` + awkward SFX |
| **`ref_first_thought`** | `13.20–14.00 s` | **Keyboard typing** | `*TRIES IT AGAIN*` typewriter | `-4 dB` | `se/typing.mp3` |
| **`ref_first_thought`** | `14.60 s` | **Wrong buzzer** | Red wash `*FAILED*` | `+2 dB` | `se/wrong.mp3` |
| **`ref_first_thought`** | `15.40 s` | Glitch static | `*FAILED*` RGB glitch exit | `-2 dB` | `mi/glitch_static.mp3` |
| **`ref_first_thought`** | `21.80, 27.00 s` | **Vine boom / awkward shock sting** | Yellow `PP?` & Magenta `DIFFERENT PP` | `+1 dB` | `mi/vine_boom.mp3` + `vipfx/awkward_anime.mp3` (or `se/shocked.mp3`) |
| **`ref_first_thought`** | `27.85 s` | Fast whip whoosh | Whip pan to Pogba | `-1 dB` | `mi/whoosh_fast.mp3` |
| **`ref_first_thought`** | **`29.32 s` (END)** | **Vine boom / impact + Sax/808 drop** | Ending cut `*BRO IS SO DONE*` | **`+3.5 dB`** (`Sub -8.8 dBFS`) | `mi/vine_boom.mp3` + `mi/sub_drop.mp3` + Beat drop |
| **`ref_mrbeast`** | `1.40, 8.22 s` | Crisp pop / ding | Ball green glow & 🍰 cake emoji | `-3 dB` | `se/pop.mp3` / `se/ding.mp3` |
| **`ref_mrbeast`** | `3.40, 11.80 s` | **Cash register cha-ching** | Green wash `$1,000,000` | **`+1.5 dB`** | `se/cash_register.mp3` |
| **`ref_mrbeast`** | `3.94 s` | Fast whoosh | Whip pan to Speed | `+1.0 dB` | `mi/whoosh_fast.mp3` |
| **`ref_mrbeast`** | `11.00 s` | Glitch static | Scanline glitch cut | `-1 dB` | `mi/glitch_static.mp3` |
| **`ref_mrbeast`** | `14.6, 15.2, 15.8, 16.8 s` | **Bell / ding counter** | Juggles `1, 2, 3, 4` | `+1 dB` | `se/ding.mp3` |
| **`ref_mrbeast`** | `17.00–17.20 s` | **Vine boom + Wrong buzzer** | Cake explodes / Red wash `*FAILED*` | **`+5.5 dB`** (`Sub -14 dBFS`) | `mi/vine_boom.mp3` + `se/wrong.mp3` |
| **`ref_mrbeast`** | `18.00 s` | Film burn whoosh | Orange burn flash | `0 dB` | `mi/film_burn.mp3` |
| **`ref_mrbeast`** | **`24.11 s` (END)** | **Camera flash/impact + Phonk 808 drop** | Ending gold flash `*HIGH RISK NO REWARD*` | **`+4.8 to +7.2 dB`** (`Sub -2.9 dBFS`) | `se/camera_flash.mp3` + `mi/sub_drop.mp3` + Phonk drop |
| **`ref_bird`** | `1.60 s` | Pop / camera flash | Cyan flash `KAKÁ ▼` | `0 dB` | `se/camera_flash.mp3` |
| **`ref_bird`** | `4.08, 4.80 s` & `9.44–12.10 s` (6×) | **Bell / ding + kick thud** | Every glowing green ball touch | **`+2.2 to +6.2 dB`** | `se/ding.mp3` / `mi/bell.mp3` + `se/kick_ball.mp3` |
| **`ref_bird`** | `5.05 s` | Wrong hit / thud | Red ball hits bystander | `+1 dB` | `se/missed_wrong.mp3` / `mi/impact_thud.mp3` |
| **`ref_bird`** | `7.15, 16.80, 29.50 s` | **Keyboard typing** | `*MEANWHILE*` & `*WAIT FOR IT*` | `-3 dB` | `se/typing.mp3` |
| **`ref_bird`** | `16.60, 21.80, 25.40 s` | Flash / whip whoosh / film burn | Scene transitions | `0 to +3 dB` | `se/camera_flash.mp3`, `mi/whoosh_fast.mp3`, `mi/film_burn.mp3` |
| **`ref_bird`** | `24.14 s` | **Vine boom + Camera shutter** | White flash → B&W freeze `*STUCK*` | **`+3.8 dB`** (`Sub -11 dBFS`) | `mi/vine_boom.mp3` + `se/camera_shutter.mp3` |
| **`ref_bird`** | `33.56 s` | Football kick + Vine boom + riser | Kaká kicks ball to banner | **`+4.4 dB`** | `se/kick_ball.mp3` + `mi/vine_boom.mp3` + `mi/riser.mp3` |
| **`ref_bird`** | `35.80 s` | **Bell / ding impact** | Ball hits banner + green wash | `+3 dB` | `mi/bell.mp3` / `se/ding.mp3` |
| **`ref_bird`** | **`39.72 s` (END)** | **Vine boom/sub drop + Brazilian funk 808 drop** | Ending cut `*TOO MUCH AURA*` | **`+5.2 dB`** (`Sub -3.5 dBFS`) | `mi/vine_boom.mp3` + `mi/sub_drop.mp3` + Phonk drop |

### 5.2 Core 5 User-Mentioned SFX — Exact Local Match Audit (`public/xs/sfx/{vipfx,mi,se}/`)

| User's Core SFX | Best Match in `public/xs/sfx/` (Auditioned!) | Notes / Quality |
|---|---|---|
| **1. Awkward SFX** | `public/xs/sfx/vipfx/awkward_anime.mp3` (`1.68 s`) & `public/xs/sfx/mi/awkward-cricket-sound-effect.mp3` (`4.47 s`) / `vipfx/crickets.mp3` | `awkward_anime.mp3` is a clean short metallic anime awkward sting; `crickets` for silent stares. **NOTE:** The quirky *awkward piano loop* from `ref_first_thought` (`10.6–29.3 s`) is NOT in `public/xs/sfx/` (closest comedy music in repo is `public/music/Curb_Credits.mp3` or `Fluffing_a_Duck.mp3`). |
| **2. Vine Boom** | **`public/xs/sfx/mi/vine_boom.mp3`** (`1.31 s`) — **EXACT MATCH** | Auditioned: crisp, punchy authentic Vine boom! (`se/boom.mp3` is a secondary alt.) |
| **3. Bell** | **`public/xs/sfx/mi/bell.mp3`** (`3.79 s`, resonant metallic bell) + **`public/xs/sfx/se/ding.mp3`** (`0.89 s`, fast crisp ding) + **`public/xs/sfx/vipfx/taco_bell_bong_sfx.mp3`** (`1.94 s`, comedic deep bong) | Use `se/ding.mp3` for rapid juggles/counters, `mi/bell.mp3` for punchline confirmations, `taco_bell_bong_sfx.mp3` for comedic shock! |
| **4. `"FAHH"`** | **MISSING INSIDE `public/xs/sfx/{vipfx,mi,se}/`!!** | **WARNING:** Do **NOT** use `public/xs/sfx/mi/faah-fahh.mp3` (auditioned: it is a female anime moan/gasp `"Ahh!"`, NOT fahh!) and do **NOT** use `public/xs/sfx/mi/crazy-fahhhh.mp3` (chaotic `3.76 s` multi-scream). **GOOD NEWS:** The clean authentic meme `"FAHH!"` ALREADY exists in the repo at **`public/sfx/meme-fahh.mp3`** (and `public/sfx/fahhh.mp3`) — copy it into `public/xs/sfx/mi/` or load it directly! |
| **5. Camera Shutter** | **`public/xs/sfx/se/camera_shutter.mp3`** (`0.50 s`) & **`public/xs/sfx/se/camera_flash.mp3`** (`0.47 s`) — **EXACT MATCH** | Auditioned: crisp mechanical SLR click + clean flash burst! (Avoid `mi/camera_flash.mp3` `2.06 s` if you don't want the long capacitor whine.) |

### 5.3 Missing Sounds List (From `public/xs/sfx/{vipfx,mi,se}/`)
1. **Clean `"FAHH!"` meme vocal hit** — missing from `public/xs/sfx/*` (existing file at `public/sfx/meme-fahh.mp3` must be copied/used).
2. **Awkward comedic piano loop** (SpongeBob / deadpan piano loop from `ref_first_thought` `10.6–29.3 s`).
3. **1 kHz censor bleep** (trivial to synthesize on demand when censoring profanity).
4. **Ending Phonk / Brazilian Funk 808 Beat Drop tracks** — not in `public/xs/sfx/`, **BUT** already available in **`public/music/`** (`funk-do-balkan.mp3`, `montagem-alquimia.mp3`, `montagem-pegadora.mp3`, `montagem-uranium.mp3`, `spooky-phonk-fennecxx.mp3`, `public/res/songs/Ogryzek - AURA (PHONK).mp3`).

---

## 6. Music (BGM Level, Style & Ending Drop Behavior)

| Video | BGM Present? | Track Style & Structure | Voice Median (`dBFS`) | BGM / Pause Level (`dBFS`) | **BGM vs Voice** | Ending Behavior |
|---|---|---|---|---|---|---|
| **`ref_leaked`** | **YES (100%)** | Upbeat hip-hop/funk `"go, go"` groove (`0–20.5 s`) → Heavy distorted `100 BPM` phonk 808 drop (`20.63–22.88 s`) | `-7.5 dBFS` | `-10.9 dBFS` | **`-3.5 dB`** | **`100 ms` dip (`-22 dBFS`) at `20.53 s`**, then phonk drop explodes to `-5.1 dBFS` (`+0.5 dB` vs voice, `+20 dB` sub) |
| **`ref_first_thought`** | **YES (100%)** | Funk beat (`0–10.5 s`) → Awkward comedy piano (`10.6–29.3 s`) → Sax + 808 drop (`29.32–31.90 s`) | `-10.5 dBFS` | `-15.1 dBFS` | **`-4.6 dB`** | Ducks quiet (`-19 to -28 dBFS`) on silent stare `28.5–29.2 s`, then sax/808 drop hits `-7.0 dBFS` |
| **`ref_mrbeast`** | **YES (100%)** | **EXACT same `"go, go"` groove + `100 BPM` phonk drop as `ref_leaked`!** | `-10.5 dBFS` | `-15.7 dBFS` | **`-5.2 dB`** | **`100 ms` dip (`-21 dBFS`) at `24.01 s`**, then phonk drop slams `-2.1 dBFS` (`+7.2 dB` vs voice, `+25 dB` sub) |
| **`ref_bird`** | **YES (100%)** | Soccer funk `"HEY!"` beat (`0–16.6 s`) → Brazilian funk vocal (`16.7–39.7 s`) → Heavy funk 808 drop (`39.72–41.54 s`) | `-12.2 dBFS` | `-18.4 dBFS` | **`-6.2 dB`** | Brief dip (`-22.6 dBFS`) at `39.62 s`, then drop hits `-3.7 dBFS` (`+2.9 dB` vs voice, `+19.5 dB` sub), fades out `40.7–41.5 s` |

- **Build Rule:** Always run continuous upbeat BGM at **`-5 dB` to `-6 dB` below voice** (ducked gently during speech so dialogue is crystal clear, rising slightly during non-speech visual action). At `t_end - 0.10 s`, cut/dip BGM for **`100 ms`**, then slam the **ending phonk/funk 808 drop** at **`0 to +4 dB` relative to voice** (normalized so peak stays `-0.5 to 0.0 dBFS`).

---

## 7. Clip Choice, Pacing, Dead Air Removal & Empty-Frame Audit

- **Moment Selection:** High-energy **funny/crazy viral streamer moments** (iShowSpeed interacting with a fan or celebrity: Speed leaking an embarrassing game, Speed misunderstanding "PP" with Pogba, MrBeast pranking Speed with a cake ball, Speed vs Prime Kaká). Every clip has a **clear 3-beat arc**: instant hook question/challenge (`0–3 s`) → escalating comedic payoff/reaction (`3–20 s`) → single hilarious/aura punchline freeze/slow-mo ending (`last 2.2 s`).
- **Lengths:** `22.9 s`, `26.4 s`, `31.9 s`, `41.5 s` (**sweet spot for comedy dialogue clips: `22–32 s`**).
- **Hook (First `1–2 s`):** **ZERO cold intro / ZERO dead air.** Speech begins at **`t = 0.00 s` on frame 1** with an immediate provocative question or challenge:
  - `ref_leaked`: `0.00 s` — *"How you got my high school picture, bro?"*
  - `ref_first_thought`: `0.00 s` — *"I'm gonna teach you something, can you do this?"*
  - `ref_mrbeast`: `0.00 s` — *"Speed, if you can juggle this 10 times, I'll give you a million dollars."*
  - `ref_bird`: `0.00 s` — *"Yo Kaká, can you do this?"*
- **Dead Air Removal & Jump Cuts (Measured from Whisper word timestamps + 20 ms RMS envelope):**
  - **True silence runs (`<-42 dBFS`, `>=40 ms`):** **`0` across all 4 videos!**
  - **Dialogue turn gaps:** Tightly jump-cut to **`140–300 ms`** median (`ref_leaked` median `280 ms`, range `60–380 ms`; `ref_first_thought` dialogue median `220 ms`, range `80–280 ms`; `ref_mrbeast` dialogue median `160–460 ms`).
  - **Only intentional pauses `> 0.5 s`:** Visual action beats (juggling ball, unfurling banner, photo reveal, or Pogba's `1.5 s` deadpan reaction stare — always filled with BGM + SFX/captions, never dead air).
- **Empty Frame ("Looking at Nothing") Audit:** **ZERO empty frames in any of the 4 videos.** Every single frame shows either a speaker's face/expression, two people interacting, or the active focal object (the high-school photo, the soccer ball mid-skill, or the unfurling Adidas banner).
- **Top Hook Text Audit:** **NONE.** None of the 4 references use a permanent top title banner / hook box (`"BRO LEAKED HIS SECRET GAME"` is ONLY the YouTube Shorts metadata title, NOT burned onto the video!). The top `y = 200 px` (`10.4%`) zone is reserved strictly for temporary `1.2–1.9 s` `*ASTERISK*` narrative action text (`*TRIES IT AGAIN*`, `*MEANWHILE KAKÁ*`, `*WAIT FOR IT*`) and head-tracked player tags (`POGBA ▼`, `KAKÁ ▼`).

---

## 8. Framing & Head-Tracking Camera

Measured across all 4 references from our `100 px` grid overlays (`1440×1920` / `1080×1440`):

- **Dialogue / Close-Up Shots (`ref_leaked`, `ref_mrbeast`):**
  - **Tight medium close-up / two-shot crop** — subjects fill **`70–95%` of frame width**.
  - **Face height:** **`22–34%` of frame height** (`420–650 px` @ 1920h = **`315–488 px`** @ 1440h).
  - **Eye-line Y:** **`y = 24–36%`** from top (`460–690 px` @ 1920h = **`345–518 px`** @ 1440h; e.g., Speed's eyes at `y = 600 px = 31%` in `ref_leaked`, MrBeast's eyes at `y = 320 px = 17%` in close-up / `y = 24%` in medium).
  - **Caption safe clearance:** Keeps the `y = 48–52%` chest zone completely clear of faces so centered captions never overlap mouths or eyes!
- **Full-Body Action / Sports Two-Shots (`ref_first_thought`, `ref_bird`):**
  - Framed wide enough to keep head-to-ball visible (`head top ≈ y = 14–22%`, `feet/ball ≈ y = 78–88%`), leaving the **`y = 10%` top band** clear for `*ASTERISK*` narrative headers and `PLAYER ▼` tags, and the **`y = 48–52%` torso band** clear for captions.
- **How the Camera Follows Heads:**
  - **Active horizontal keyframe panning (9:16 / 3:4 reframe from 16:9 source):** Continuously pans to keep the active speaker's face centered (`x = 45–55%`) in single shots, or holds both faces symmetrically inside `x = 22%` and `x = 78%` in two-shots (`ref_leaked` `12–20 s`).
  - **Rapid speaker swaps:** Uses either a **hard jump cut** (`0 ms`) or a **`0.20–0.30 s` horizontal whip-pan with directional blur + `mi/whoosh_fast.mp3`** (`ref_first_thought` `27.85 s`, `ref_mrbeast` `3.95 s`, `ref_bird` `21.80 s`).
  - **Edge handling during shake/pan:** **Motion Tile with Mirror Edges ON** (clearly visible at right border of `ref_mrbeast_before.jpg` and `ref_leaked_pokeboner_grid.jpg`) or minimum **`1.05×` base overscan** so `S_Shake` never exposes black borders.
  - **Channel Watermark Placement (for reference only — replace with our own or omit):** Centered horizontally at `y = 1620 px` (`84.4%` @ 1920h = `1215 px` @ 1440h), staying clear of the `y = 50–63%` caption/ending zone.
