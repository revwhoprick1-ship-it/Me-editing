# Missing Elements (Observed in `deagzzz` References, Not Present in Current Kit)

Per `analysis/NEON_TASK_12.md`: *"Only use presets from our kit (`public/xs/sfx/vipfx`, `public/xs/sfx/mi`, vipfx_text_* / poori_* / se_* kinds in `src/xs/XSF.tsx`) that MATCH what the refs show. If a ref element has no matching preset, write it down in ELEMENTS_MISSING.md (what it looks like, timestamps) instead of inventing one."*

1. **Green Apple Apple/iOS Emoji PNG (`🍏` `U+1F34F`)**
   - **Seen in:** `footage/deag3/limes.mp4` at `1.0–2.0 s` (centered below `WAIT IS HE SELLING GREEN APPLES?`, `~200×200 px` @ 1440w, soft green glow + drop shadow).
   - **Status:** Missing from `public/xs/emoji/` and `public/emoji/`. (We will NOT invent/draw a custom SVG apple; we rely on neon green colour wash + glowing green caption text + `bell.mp3` instead, or if needed we note its absence here.)
2. **Lime Emoji PNG (`🍋‍🟩`) & Wilted Rose Emoji PNG (`🥀` `U+1F940`)**
   - **Seen in:** `footage/deag3/limes.mp4` (`7.2 s` lime; `42.4–44.2 s` `😭🥀`), `footage/deag3/twice_weight.mp4` (`43.6–45.4 s` `🥀`).
   - **Status:** Not in `public/xs/emoji/` or `public/emoji/`. (`public/xs/emoji/loudly-crying-face_1f62d.png` `😭` and `skull-and-crossbones_2620-fe0f.png` `☠️` ARE in the kit and match 10/13 ref endings.)
3. **True 90° Vertical-Only Directional Motion Blur (`Gx/Gy ≈ 3–4`) on `deagend` entry**
   - **Seen in:** All 13 refs during the first `0.22–0.28 s` of the ending (`every_sport` `25.38 s`, `twice_weight` `43.43 s`, `limes` `42.20 s`, `not_expecting` `31.22 s`, `leaked` `20.65 s`).
   - **Status:** `XSF.tsx` `CamFX` currently uses isotropic CSS `blur(9px)` on `deagend` entry (note: we keep `deagend` CC + flash/fade per task instructions; an SVG `<feGaussianBlur stdDeviation="0,Y">` vertical-only blur would match the vertical streak even closer if needed, without altering CC/flash/fade).
4. **Live Millisecond Stopwatch / MPH Speedometer Overlay**
   - **Seen in:** `footage/deag3/100m.mp4` (`18.0–21.4 s`, `46.8–51.0 s`), `footage/deag3/fastest_woman.mp4` (`26.4–37.2 s`, `40.8–50.4 s`), `footage/deag3/twice_weight.mp4` (`33.6–36.2 s`).
   - **Status:** Not needed for the Prowler skit (not a race/sprint), noted for completeness.
5. **Awkward Comedic Piano Loop BGM**
   - **Seen in:** `footage/deagzzz2/ref_first_thought.mp4` (`10.6–29.3 s`).
   - **Status:** Not in `public/xs/sfx/` (we have `public/music/Fluffing_a_Duck.mp3` / `Sneaky_Snitch.mp3` / `FUNK ABNORMAL (Slowed) - DJ V12.mp3` / `LOS VOLTAJE (Slowed) - Sayfalse.mp3` in the kit).
6. **Glowing Tracked Object Aura (Mid-air Ball Halo)**
   - **Seen in:** `footage/deagzzz2/ref_bird.mp4` (`4.0–5.3 s`, `9.4–12.8 s`, `33.5–34.3 s`), `ref_first_thought.mp4` (`3.15–3.75 s`, `10.6–11.6 s`), `ref_mrbeast.mp4` (`1.4–2.25 s`).
   - **Status:** No soccer ball in Prowler; noted for completeness.
