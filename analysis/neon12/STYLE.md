# Neon Task 12 — Complete `deagzzz` Style Analysis & Rulebook

Measured directly across all **13 unique reference shorts** (`1440×1920`, 3:4, 60 fps) in `footage/deag3/` (10 files) + `footage/deagzzz2/` (3 additional unique files; `leaked.mp4` == `ref_leaked.mp4`).

> **Coordinate Conversion Reference**
> - **Reference frame:** `1440 × 1920` (3:4)
> - **Our final 3:4 output frame:** `1080 × 1440` (`× 0.75` of reference: `x1080 = x1440 × 0.75`, `y1080 = y1440 × 0.75`)
> - **Our XSF build canvas (with `CROP_PAD = 240`):** `1080 × 1920`, cropped to `y ∈ [240, 1680]` at export -> **`y_canvas = 240 + y1080 = 240 + 0.75 × y1440`**.

---

## 1. Per-Reference Measured Timelines (All 13 References)

### 1.1 `100m.mp4` (`57.38 s`, Speed + Usain Bolt 100m sprint)
- **Audio:** `med -12.2 dBFS`, ending `-7.6 dBFS` (`+8.3 dB` sub-bass jump). Continuous upbeat sports/epic BGM, zero dead air.
- **Visual / FX timeline:**
  - `0.0–1.0 s`: Immediate speech hook (`USAIN BOLT` yellow top-tracked label above Bolt's head, `y=8%`).
  - `1.2–14.8 s`: Tight dialogue shot/reverse-shot between Speed & Bolt (`y=50%` upright `LEMON MILK Bold` captions: white + green/red/yellow highlight words). Red colour wash `5.5 s` (`THAT'S YOUR WORST TIME?`), green colour wash `12.5 s` (`LET'S GO`).
  - `15.0–17.0 s`: White flash + B&W dip -> top-center red italic typewriter `*FIRST ATTEMPT*` (`y=10%`).
  - `18.0–21.4 s`: Sprint with live top-center digital timer (`00:00:25 -> 00:07:59`) -> neon green colour wash `21.4 s` on finish.
  - `22.8–35.6 s`: Dialogue + top-center yellow italic `*NOT SATISFIED*` (`26.4 s`, `y=10%`), mouth/chest-level short reactions (`TRUST` cyan, `I'M IMPRESSED` green, `I GOTTA` red, `COMPETITIVE` green).
  - `35.7–46.0 s`: White flash + B&W dip -> `*SECOND ATTEMPT*` -> motivational build-up (`YOU GOT IT` green -> yellow -> glowing orange on black).
  - `46.8–51.6 s`: Second sprint -> neon green wash `51.1 s` + `*FINISHED*` green centered (`y=50%`).
  - `54.0–57.38 s`: Giant result `10.352` -> red/gold flash `56.2 s` -> `LET'S GO!` + `0.38 s` fade to black (`endY=10.6`).

### 1.2 `every_sport.mp4` (`27.63 s`, Speed trampoline dunk)
- **Audio:** `med -11.9 dBFS`, ending `-8.5 dBFS` (`+9.6 dB` sub jump). Continuous upbeat funk BGM -> ending phonk/funk bass drop.
- **Visual / FX timeline:**
  - `0.0–2.2 s`: Immediate hook (`WATCH THIS OKAY?` yellow `y=50%`, `I'MMA WATCH` magenta/pink).
  - `3.2–5.6 s`: Top-center yellow italic typewriter `*PERFORMING TRICKS*` (`y=10.0%` = `192 px` @ 1920h / `144 px` @ 1440h / `384 px` canvas).
  - `8.8 s`: Neon green full-frame colour wash when trampoline dunk lands.
  - `9.4–9.8 s`: Fast horizontal whip-pan motion blur (`0.3 s`) to Speed's reaction.
  - `10.4–11.6 s`: Neon green wash -> green italic typewriter `*IMPRESSED*` positioned directly above Speed's head (`y=14%`).
  - `12.0–17.2 s`: Centered dialogue (`HOLD ON WAIT` red, `Y'ALL GOTTA GET ME` white+green, `I GOTTA` cyan, `C'MON` yellow, `LIKE AND SUB` green, `LET'S GO!` white+green).
  - `17.6–19.6 s`: Top-center yellow italic typewriter `*WAIT FOR IT*` (`y=10%`).
  - `20.0–24.8 s`: Active tracking pan following Speed's trampoline dunk -> neon green colour wash `24.63 s` on rim slam.
  - `25.38–27.63 s` (**Ending, `2.25 s`**): Vertical directional motion blur entry (`25.38 s`) -> warm sepia-bronze CC + heavy vignette + `S_Flicker` + `S_Shake` + slow zoom-in + slow-mo -> `☠️` (`y=50%`) + `*TOO ATHLETIC*` red `#EE0006` (`y=62.5%`) + `0.43 s` fade to pure black (`endY=1.2`).

### 1.3 `fastest_woman.mp4` (`52.63 s`, Speed vs Sha'Carri Richardson 100m)
- **Audio:** `med -11.4 dBFS`, ending `-8.6 dBFS` (`+10.0 dB` sub jump).
- **Visual / FX timeline:**
  - `0.0–11.5 s`: Street interview two-shot (`y=48-50%` centered captions: `YOU ARE AN AMAZING`, `WHO WOULD IT`, `SPEED` red, `ISHOWSPEED` green, `BE FAST` green). Green wash `8.0 s`.
  - `11.5–13.5 s`: Red wash `11.5 s` -> glowing **red callout circle** around bystander's head + 🤡 emoji (`12.0–13.3 s`) -> white flash + B&W dip `13.3 s`.
  - `14.4–25.5 s`: Speed confronts Sha'Carri (`IT'S SHA'CARRI!`, `SHA'CARRI LET'S`, `I DON'T RACE` red, `I'MMA STILL WIN` white+green). Red washes `17.5 s`, `18.8 s`, `25.5 s`; white flash `25.6 s`.
  - `26.4–37.8 s`: Top-center green italic `*HER WORLD RECORD*` (`y=10%`) + live sprint timer (`00:00:36 -> 00:10:63`) -> B&W freeze + white flash `36.6–38.0 s`.
  - `38.4–40.4 s`: Red wash `37.9 s` + mid-frame red italic typewriter `*MEANWHILE SPEED*` (`y=50%`).
  - `40.8–50.0 s`: Speed's 100m sprint with live timer (`00:01:09 -> 00:10:35` turns green!).
  - `50.13–52.63 s` (**Ending, `2.50 s`**): Vertical motion blur + bright flash (`50.13 s`) -> freeze frame + sepia-bronze CC + vignette + shake + flicker + snow + `☠️` + `*CASUALLY BROKE IT*` red `#EE0006` + `0.43 s` fade to black (`endY=0.7`).

### 1.4 `leaked.mp4` == `ref_leaked.mp4` (`22.87 s`, Speed high-school secret game)
- **Audio:** `med -7.8 dBFS`, ending `-7.3 dBFS` (`+18.0 dB` sub jump). Upbeat `"go go"` groove -> `100 ms` silence dip `20.53 s` -> `100 BPM` phonk 808 drop `20.63 s`.
- **Visual / FX timeline:**
  - `0.0–3.6 s`: Immediate hook `HOW YOU GOT MY HIGH SCHOOL PICTURE BRO?` (green+pink+white centered), mouth-tracked cyan `YES BRO` (`3.2–3.6 s`).
  - `4.3–4.7 s`: Yellow colour wash + flash on `OH!`.
  - `7.0–8.2 s`: White camera flash (`7.0 s`) -> high-school photo freeze with **red + green callout circles** -> orange/red burn flash `8.1 s` -> B&W dip `8.2–8.8 s`.
  - `14.3–15.3 s`: Hollow pink stroke `BATHROOM?` -> neon green colour wash `14.8–15.3 s` + recoil zoom on `YES BRO`.
  - `16.8–17.3 s`: B&W flash/dip on `AND UMM-`.
  - `20.63–22.87 s` (**Ending, `2.24 s`**): 1-frame warm-white flash -> `0.20 s` vertical blur -> `12–15%` ultra slow-mo + sepia-bronze CC + vignette + `S_Flicker` + `S_Shake` + `snow.mp4` + `😭` (`y=49.5%`) + `*BRO PLAYED WHAT?!*` red `#E80205` (`y=62.7%`) + `0.73 s` fade to pure black.

### 1.5 `limes.mp4` (`44.20 s`, Speed buying "green apples" that are limes/guava)
- **Audio:** `med -14.3 dBFS`, ending `-16.7 dBFS` (`+6.5 dB` sub jump). Continuous light comedy/funk BGM; mouse-click / pop / vine boom / wrong buzzer / typing SFX.
- **Visual / FX timeline:**
  - `1.0–2.0 s`: `WAIT IS HE SELLING` (red + crisp white stroke) / `GREEN APPLES?` (neon green) + **🍏 green apple emoji** centered below (`y=66%`).
  - `7.2 s`: `THESE ARE LIME?` + lime emoji (`y=52%`).
  - `9.8–11.4 s`: B&W dip `9.8 s` -> red wash `10.9 s` + top-center red italic `*CHECKING*` (`y=11%`).
  - `13.7 s`: Red wash on `CHAT THIS A LIME`.
  - `19.2–27.6 s`: Quotes around vendor's off-camera/second-speaker lines (`"LIMON"`, `"TRY THIS"`, `"GUAVA"`). Neon green colour wash `26.2 s` + `*BOUGHT IT*` green italic centered.
  - `33.6–37.2 s`: Red wash `34.0 s` + top-center yellow italic `*TASTES IT*` (`36.0 s`, `y=10%`).
  - `40.8–42.0 s`: **Red colour wash + white anime radial speedlines** (`40.8–41.2 s`) on `PAPI! PAPI! PAPI!` scream!
  - `42.20–44.20 s` (**Ending, `2.00 s`**): Vertical motion blur (`42.20 s`) -> freeze/slow-mo + sepia-bronze CC + vignette + shake + flicker + `😭🥀` + `*SCAMMED HIMSELF*` red `#EE0006` + fade out.

### 1.6 `mj.mp4` (`60.00 s`, Speed winning Streamer of the Year 2023–2026)
- **Audio:** `med -11.3 dBFS`, ending `-9.5 dBFS` (`+17.1 dB` sub jump).
- **Visual / FX timeline:**
  - Structured into 4 yearly chapters (`*STREAMER AWARDS 2023*`, `*2024*`, `*2025*`, `*2026*`) separated by white flashes + B&W dips (`10.1, 23.0, 27.5, 39.7, 57.7 s`).
  - Green washes on wins/hype (`2.5, 21.2 s`), red washes on dramatic lines (`22.9, 38.2, 39.6 s`), top-center green italic `*CAN'T STOP WINNING*` (`28.8 s`).
  - `57.75–60.00 s` (**Ending, `2.25 s`**): Bright white flash + vertical motion blur (`57.75 s`) -> slow-mo backflip landing + sepia-bronze CC + vignette + shake + flicker + `☠️` + `*2027 WINNER ALREADY*` neon green `#30FF20` + `0.70 s` fade to black (`endY=4.1`).

### 1.7 `not_expecting.mp4` (`33.20 s`, Speed Omegle PS5 vs Xbox "W Husband")
- **Audio:** `med -13.6 dBFS`, ending `-18.3 dBFS` (`+3.6 dB` sub jump).
- **Visual / FX timeline:**
  - Split-screen webcam format; centered captions sit right along the `y=50%` seam!
  - `2.4–4.8 s`: Red `*NO RESPONSE*` (`3.2 s`) + top-center yellow `*TWEAKING*` (`4.0 s`).
  - `8.7 s`: Bright **yellow colour wash + flash** on `OH!`.
  - `12.0 s`: **Floating yellow `?` alert** next to Speed's head when husband walks in. Red wash `12.4 s` + B&W dip `12.5 s`.
  - `29.5 s`: Bright **neon green colour wash** on `HAPPY WIFE HAPPY LIFE`.
  - `31.22–33.20 s` (**Ending, `1.98 s`**): Vertical motion blur (`31.22 s`) -> sepia-bronze CC + vignette + shake + flicker + `😂` (with expanding echo ring) + `*W HUSBAND*` neon green `#30FF20` + `0.30 s` fade to black.

### 1.8 `not_giving_up.mp4` (`55.40 s`, Speed learning to backflip montage)
- **Audio:** `med -10.7 dBFS`, ending `-12.4 dBFS`. Emotional storytelling BGM -> triumphant drop.
- **Visual / FX timeline:**
  - `0.0–14.0 s`: Sit-down interview close-up; upright `LEMON MILK Bold` centered captions (`y=50%`). White flash + B&W dips (`2.3, 14.2 s`).
  - `14.4–45.6 s`: Rapid-fire `*ASTERISK*` action narration montage (`*ISHOWSPEED LEARNING HOW TO BACKFLIP*`, `*FREAKS OUT*` red wash `20.0 s`, `*FAILS*`, `*BUT HE KEEPS TRYING*` green, `*AGAIN*`, `*AND AGAIN*`, `*HITS HEAD*` red wash `30.9 s`, `*CRYING*`, `*BUT HE DON'T GIVE UP*` top red, `*AFTER MANY FAILS*` red, `*ALMOST LANDS IT*` cyan wash `41.6 s`, `*HITS BACKFLIP*` green wash `44.9 s`).
  - `46.8–51.8 s`: Top-center yellow italic `*FIRST BACKFLIP OUTSIDE*` -> neon green wash `51.4 s` on landing.
  - `52.90–55.40 s` (**Ending, `2.50 s`**): Vertical motion blur (`52.90 s`) -> slow-mo + sepia-bronze CC + vignette + shake + flicker + ❤️‍🩹 (with expanding echo ring) + `*NEVER GIVE UP*` green/yellow + fade to black.

### 1.9 `npc.mp4` (`38.60 s`, Speed at Katz's Deli with Old Jewish Men)
- **Audio:** `med -9.7 dBFS`, ending `-13.5 dBFS` (`+4.8 dB` sub jump). Fast cut dialogue, tight `150–250 ms` turn gaps.
- **Visual / FX timeline:**
  - Shot/reverse-shot dialogue between Speed and grandpa; captions centered (`y=50%`) or slightly nudged under active speaker on 1-word beats (`I'M`, `SPEED?`, `WHAT?`). Quotes on misheard `"SPEED RONANO"`.
  - `4.8 s` & `26.4 s`: **Floating glowing red `???`** directly above Speed's forehead (`y=34%` @ 1920h = `490 px` @ 1440h) on awkward silence beats!
  - White flashes + B&W dips (`5.2, 10.0, 23.3 s`), red washes (`19.0, 32.6 s`).
  - `36.35–38.60 s` (**Ending, `2.25 s`**): Bright vertical motion blur (`36.35 s`) -> freeze/slow-mo + sepia-bronze CC + vignette + shake + flicker + `😂` + `*GRANDPA GOT AURA*` red `#EE0006` + `0.30–0.50 s` fade to black.

### 1.10 `twice_weight.mp4` (`45.43 s`, Speed & Jamal nighttime race — CLOSEST VISUAL MATCH TO PROWLER!)
- **Audio:** `med -9.8 dBFS`, ending `-13.1 dBFS` (`+6.1 dB` sub jump). Continuous dark/upbeat funk BGM + vine booms, bell/ding, awkward stings, wrong buzzer, ending drop.
- **Visual / FX timeline (NIGHTTIME OUTDOOR FOOTAGE):**
  - `0.0–5.0 s`: Tight two-shot / single-shot tracking at night; clean warm/natural grade that keeps faces crisp without crushing night backgrounds. Red wash `1.3 s` (`CAN I RACE YOU?`), red wash + flash + B&W dip `5.0 s`.
  - `6.0–22.0 s`: Tight cut dialogue (`SOMEBODY WANTS TO RACE YOU`, `HE'S LIKE TWICE YOUR WEIGHT`, `WHAT'S YOUR NAME?`, `OKAY JAMAL`, `SO THIS IS A EQUAL RACE RIGHT HERE`, quotes `"MY TUMMY"`). Yellow wash `17.0 s`.
  - `22.8–26.8 s`: **Deep Red colour wash (`22.8 s`)** -> intense close-up whisper with **fiery magma red text (`F*CK TERRY UP`, `DO NOT EMBARRASS`)** at `y=50%` (`960 px` @ 1920h)!
  - `29.2–32.6 s`: Red wash + white flash + B&W dip `29.2 s` -> green wash `32.6 s` (`GET SET`).
  - `33.6–36.5 s`: Top-center yellow speed callouts (`0.8 MPH`, `1.7 MPH`) tracking the race.
  - `36.9–37.8 s`: **Deep Red colour wash** + centered red `*LOST RACE*` (`y=50%`).
  - `40.8–43.2 s`: Clean centered two-shot captions (`I'VE NEVER SEEN YOU RUN THAT FAST` -> `A DAY IN MY LIFE` neon green).
  - `43.43–45.43 s` (**Ending, `2.00 s`**): Vertical motion blur (`43.43 s`) -> freeze frame + sepia-bronze CC + vignette + shake + flicker + `🥀` (with echo ring) + red curved arrow pointing at Jamal + `*TOP SPEED : 2 MPH*` red `#EE0006` (`y=62.5%`) + `0.63 s` fade to pure black (`endY=0.1`).

### 1.11–1.13 `ref_bird.mp4` (`41.50 s`), `ref_first_thought.mp4` (`31.88 s`), `ref_mrbeast.mp4` (`26.42 s`)
- Verified consistent with `analysis/neon10/SPEC.md`:
  - All 3 open immediately on frame 1 speech (`0.00 s`), zero white top bar, zero empty frames, `1.00–1.36 FX/sec` density.
  - All 3 use upright `LEMON MILK Bold` centered (`y=48-50%`) captions with selective mouth-tracking on off-center short lines, typewriter top `*ASTERISK*` italic headers (`y=10%`), instant mid-frame `*ASTERISK*` reactions (`y=50%`), color washes (green/red/yellow/magenta/cyan), white flashes, B&W dips, and the exact `2.0–2.5 s` ending preset (`deagend` sepia-bronze CC + vertical blur entry + `S_Shake` + `S_Flicker` + zoom + snow + `😭`/`☠️` + `*PUNCHLINE*` + fade to black).

---

## 2. Corrections to Earlier Specs / `tjr6.py`

Direct side-by-side verification against all 13 refs revealed **4 major discrepancies** in `tjr6.py` / older specs that MUST be fixed:
1. **NO white top bar (`BarHook`)**: 0 / 13 refs have a white top hook bar. Removed completely.
2. **NO cycling rainbow/skewed caption presets (`CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']`)**: In 13 / 13 refs, standard dialogue captions are **CLEAN UPRIGHT `LEMON MILK Bold`** (`se_text1` preset — crisp 0.03em tracking, smooth bevel, 6× deep glow, soft dark drop shadow, NO crazy `-10°` skew or rainbow cycling!). Only *special* emphatic lines use `se_text4` (red + white stroke, like `limes` `WAIT IS HE SELLING`) or `poori_text_fire` / `vipfx_text_texture` (fiery magma red on intense whisper/scream, like `twice_weight` `F*CK TERRY UP`).
3. **NO random optical pack flares (`vipfx_trans` purplegold)**: 0 / 13 refs use purple-gold prism flare overlays. Transitions in deagzzz are strictly: hard jump cuts, 1-frame white flash, colour washes, brief B&W dips, horizontal whip-pan blur, or film burn.
4. **Ending snow overlay must fade to black WITH `deagend`**: In `XSF.tsx`, `overlay` renders after `deagend`, so `snow.mp4` stays bright during `deagend`'s final `0.75 s` black fade unless faded out cleanly. Must fade `snow.mp4` out over the final `0.75 s` (or fade black on top) so the final frame hits pure `#000000` (`endY < 2`) like all refs.

---

## 3. Merged `deagzzz` Rulebook ("He Does X When Y")

| Situation (Y) | Exact Action (X) | 1440×1920 | 1080×1440 (3:4) | XSF Canvas (`CROP_PAD=240`) |
|---|---|---|---|---|
| **Video opening (`t=0.00 s`)** | Start **mid-action on first spoken word**, zero cold intro, zero hook bar, face sized 18–34% of frame height | `t = 0.00 s` | `t = 0.00 s` | `t = 0.00 s` |
| **Dead air / silent pacing (`> 0.4 s` without visual punchline)** | **Hard jump cut** cleanly in silent gap (never cut off a syllable!). Dialogue gaps trimmed to `140–300 ms`. Keep visual beats only if comedic/action-packed (filled with BGM + `*ACTION*` text). | gap `0.15–0.30 s` | gap `0.15–0.30 s` | `snap_in` / `snap_out` or pinned silent edges |
| **Normal speech captions** | **Upright `LEMON MILK Bold` (`se_text1`)**, ALL CAPS, 1–2 lines (`<=16–18` chars/line, 1–5 words), cumulative word-by-word reveal (`50–80 ms` pop/fade), white setup words + 1–2 vibrant solid color keywords (`#EE0006` red danger/anger, `#24FF18` green win/money/apple, `#FFFF24` yellow hype/question, `#29FFFD` cyan cool/other speaker, `#EE21D7` magenta sus/weird). | `cap_h 58–63 px`, `cy = 960 px (50%)` | `cap_h 44–47 px`, `cy = 720 px (50%)` | `CAP_Y = 945` (`size = 64–68`, `preset = 'se_text1'`) |
| **2nd speaker / off-camera short line** | Wrap in `"QUOTES"` and color cyan/yellow/white; if 2 people share frame & speaker is off-center (`|x - W/2| > 15%`) on 1–3 words, track below mouth (`dy = +82 px` @ 1080w), clamped safely off eyes/mouth. | `dy = +110 px` | `dy = +82 px` | `CAP_TRACK = 'deagzzz'`, `CAP_OVERRIDES` for `"..."` |
| **Intense shout / scream / dramatic line** | Use `se_text4` (red + white stroke) or `vipfx_text_texture` (fiery magma red) + **red colour wash (`0.35–0.45 s`)** + `vipfx_shake1` / `se_shake` + `vine_boom.mp3`! On full unhinged scream (like `limes` `PAPI!`), add **white anime speedlines** (`kind='speedlines'`). | `y = 960 px (50%)` | `y = 720 px (50%)` | `CAP_OVERRIDES` + `wash` `#EE1520` + `speedlines` |
| **Narrative stage / silent visual action** | **Top-center `*ASTERISK*` typewriter text** (`LEMON MILK Bold Italic`, `50–56 ms/char` synced with `typing_se.mp3`), yellow/green/red/cyan, holds `0.6–1.0 s`, `0.15 s` fade. | `cy = 192–210 px (10–11%)`, `cap_h 65 px` | `cy = 144–158 px (10–11%)`, `cap_h 49 px` | `y = 370–390`, `size = 64`, `anim = 'type'`, `italic = True` |
| **Instant comedic beat / fail / reveal** | **Mid-frame `*ASTERISK*` pop** (`LEMON MILK Bold` or `Bold Italic`) synced with **colour wash** (`0.35–0.45 s`) + SFX (`vine_boom`, `wrong`, `bell`, `fahh`). | `cy = 950 px (49.5%)`, `cap_h 62–72 px` | `cy = 712 px (49.5%)`, `cap_h 47–54 px` | `y = 950` (when no caption) or `y = 1080` (below cap), `size = 62` |
| **Confusion / awkward beat** | Floating glowing red **`???`** directly above speaker's forehead (`alert`, `text='???'`, `color='#EE0006'`) + `awkward_anime.mp3` or `vine_boom.mp3` + brief **B&W dip (`0.4–0.5 s`)**. | `y ≈ head_top - 40 px` | `y ≈ head_top - 30 px` | `kind='alert'`, `track='face'`, `offset=[0, -150]` |
| **Subject / object reveal** | Glowing **red callout circle** (`kind='circle'`) around the focal face/object + `camera_shutter.mp3` or `bell.mp3` + white flash (`0.12–0.18 s`). | `stroke 7–9 px` | `stroke 5–7 px` | `kind='circle'`, `keys=[...]` |
| **Positive / meme keyword (e.g. GREEN APPLES)** | **Neon green colour wash (`0.38–0.45 s`)** + `bell.mp3` / `ding.mp3` (and relevant emoji below caption if in kit). | wash `0.40 s` | wash `0.40 s` | `kind='wash'`, `color='#24FF18'` |
| **Camera framing & tracking** | Follow the active speaker's head smoothly (`HEAD_FOLLOW=True`, eye-line `y = 22–34%`); **lock off** when head moves `< 140 px`; **never pan across a camera cut** (`TRACK='shots'`); on fast pans/whips use explicit per-0.1s YuNet keyframes (`WHIP()`) so frame **NEVER** lands on an empty wall/street! | `1440×1920` crop | `1080×1440` crop | `TRACK='shots'`, `HEAD_Y=680`, `CROP_PAD=240` |
| **FX density target** | **`1.0–1.4 FX/sec`** (average `1.18 FX/sec`), every FX motivated by a beat/word/cut — never random spam. | `1.18 FX/s` | `1.18 FX/s` | ~30–40 purposeful FX on a ~30 s edit |
| **BGM & SFX loudness** | Continuous rhythmic funk/comedy BGM (`rel_db = -7 to -9 dB` below voice, gentle `DUCK=True` so speech is crystal clear, zero dead-silent gaps). SFX (`vine_boom`, `awkward_anime`, `bell`, `fahh`, `camera_shutter`, `typing_se`, `whoosh_fast`, `wrong`) hit clearly (`vol 0.45–0.65`, `SFX_NORM=True`). | BGM `-4 to -6 dB` vs voice | BGM `-7 to -9 dB` LUFS | `DUCK=True`, `SFX_NORM=True` |
| **Ending (`last 2.25 s`)** | `100 ms` BGM cut/dip (`MUSIC['cut']`) -> **1-frame warm-white flash** (`#FEFEF3`) + `0.22 s` vertical blur -> **freeze frame or `6×` ultra slow-mo** on peak comedic face + **`deagend` sepia-bronze CC + vignette + `S_Flicker` + `S_Shake` + `+4.2%/s` zoom-in** + `snow.mp4` (`opacity 0.30`, fading to black!) + **`178×178 px` Apple emoji (`😭`/`☠️`)** at `y = 49.5%` (`952` canvas) + **`*3–4 WORD PUNCHLINE*`** in red `#EE0006` `LEMON MILK Bold` (`size=66`) at `y = 62.5%` (`1140` canvas) + **`end_phonk_drop.mp3` + `camera_flash.mp3` + `vine_boom.mp3`** + **smooth `0.75 s` fade to pure `#000000` black**. | `2.00–2.58 s`, `endY < 2` | `2.25 s`, `endY < 2` | `deagend` + `deagend_text` + `snow.mp4` + `end_phonk_drop.mp3` |
