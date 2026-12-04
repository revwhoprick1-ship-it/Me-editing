# Deagzzz / Speed Edits Style Spec (Neon Task 9 — Built from Scratch)

Built directly from frame-by-frame measurements of `footage/deagzzz/limes.mp4` (primary reference, 1440×1920 @ 60 fps, 44.20 s), `short1..7.mp4`, `ref_fx.mp4`, and `footage/packs/speededits/` (`cc.xml`, `shakes.xml`, `text_anim.xml`, `preview.mp4`). All old house rules are dropped.

## 0. Campaign Rules (Non-Negotiable for Aspire × IShowSpeed)
- Footage strictly from the Aspire episode (`footage/aspire/ep.mp4`).
- Aspire with Emma Grede logo clearly visible (`watermark` top-right, never covered).
- Music never drowns the voice (keep music ~13–15 dB below speech with gentle sidechain ducking).
- Verbatim word-for-word captions.
- Any hook / on-screen text is 100% true — no exaggerated claims, no rage bait.
- No AI voices.

---

## 1. Color Correction & Black Flashing (`cc.xml` — TOP PRIORITY)

Measured on `limes.mp4` (normal frames): `luma_mean = 122.3`, `black_p05 = 7.0`, `white_p95 = 249.0`, `contrast = 236.0`, `sat_p50 = 0.204`, `sat_p90 = 0.620`, `lap_var = 999` (ultra-crisp clarity), `vig_corner/center = 0.85`.

| Preset | Kit Name | Exact `cc.xml` Recipe | When to Use |
|---|---|---|---|
| **CC 1 (Default — Limes)** | `GRADE='se_cc1'` + `kind='se_cc', mode='cc1'` | L1 `gradientoverlay2(#fff→#000, a=0.25)` + `highlightshadow(hi=1.19, sh=0.88)`; L2 grayscale `soft-light` (`satvib=-1.0`) pure luminance S-curve; L3 center `.circle` `+0.50 EV` radial spotlight + vignette; L4–L5 dual `linear-dodge` highlight bloom; **L6 Black Flashing (`#000000`, `flicker2` freq=4.37 Hz, mag=0.75, effective peak darken ~20–22%)**; clarity `unsharp+cas` + subtle 1px RGB fringe. | **Default main grade across the whole edit** (Limes uses CC 1 continuously, including over the outro!). Studio footage uses `GRADE_AUTO=True` so highlights land at `p95 ≈ 220–242` with zero cheek blowout and `p05 ≈ 4–10`. |
| **CC 2 (Cool Cyan Punch)** | `GRADE='se_cc2'` + `kind='se_cc', mode='cc2'` | L1 cyan `#00b9ff→#000` gradient + `highlightshadow(1.10, 0.88)`; L2 cool teal `colorize(-123.2°)` + `satvib(+0.155)` in `soft-light`; L3 spotlight; L4–L5 stronger bloom (`op=0.80`); **no black flash**. | Clean cool-toned B-roll, flashbacks, or high-saturation reaction shots without flicker. |
| **CC 3 (Moody Desat)** | `GRADE='se_cc3'` + `kind='se_cc', mode='cc3'` | L1–L5 neutral grayscale `soft-light` + spotlight + bloom; **L6 `satvib(saturation=-0.33)`**; **no black flash**. | Serious storytelling, confession/reflection beats, or gritty contrast shifts before a punchline. |
| **Black Flash (`flicker2`)** | Built into `se_cc` `cc1`, or standalone `kind='blackflash'` | Pure `#000000` full-frame overlay pulsing at **`freq=4.37 Hz`, `mag=0.75`** (`baseOpacity ≈ 0.22–0.28`, measured `164→131` = 20% dip lasting 2–3 frames @ 60 fps every ~12–14 frames). | Continuously active under CC 1 (moderate `opacity=0.20` during dialogue, boosted `0.24–0.28` during high-energy / outro beats — matches `limes.mp4` Shot 0, Shot 15, Shot 18). |

Visual proofs comparing `se_cc1/2/3` and black flashing directly against `limes.mp4` are in `out/neon9/cc/`.

---

## 2. Pacing & Cuts
- **Limes measured:** 19 shots in 44.20 s (median shot **2.0 s**, range **1.0–4.1 s**, faster **1.0–1.5 s** on punchlines/reactions).
- **Cut rhythm:** Cut on speaker switches, comic beats, or zoom punches (`1.06x → 1.24x → 1.30x`) every 1.2–2.2 s so the frame never feels static.
- **No permanent top banner:** None of `limes.mp4`, `short4`, `short5`, `short7` pin a 2-line hook title across the top for the whole clip. Open straight into head-tracked verbatim captions (optionally a brief 1.8–2.2 s centered intro context tag only if needed for context, true to the episode).

---

## 3. Typography, Fonts & Head-Tracked Captions (`text_anim.xml`)
- **Size & Position (measured on `limes.mp4` @ 1920h):**
  - Compact, crisp **`52–58 px`** (at 1080×1920) — significantly smaller and cleaner than 74 px.
  - **Head-tracked (`CAP_TRACK=True`):** sits right below the speaker's chin/mouth (`y ≈ 48%–56%`, i.e. `920–1080 px`, gap `~26–36 px` below face box) and follows head movement. If hands/props block the chin, jump above the forehead (`y ≈ 35%–42%`).
- **Fonts & When to Use Each:**
  - **LEMON MILK Bold / BoldItalic (`lemonmilk`)**: Primary font for 90% of spoken captions and `*ASTERISK*` actions (`letterspacing = 0.03em`).
  - **Montserrat ExtraBold (`montserrat`)**: Declarative punchline lines (`"I NEED A GREEN APPLE"`) and the closing outro card (`"*SCAMMED HIMSELF*"`).
  - **Fredoka Bold (`fredoka`)**: Playful rounded confusion/reaction marks (`"???"`) floating beside the speaker's temple/head.
- **Per-Speaker & Semantic Color Coding:**
  - **Main speaker (Speed):** White default (`#ffffff`), with key punchline words highlighted in **red** (`#ff1f14`, strong red glow; or `#be000a` + `3.5px` white stroke via `se_text4` on peak emphasis), **green** (`#16f014`), or **yellow** (`#fdf418`).
  - **Second speaker (vendor / Emma):** Distinct color (**cyan** `#24eeff`, **yellow** `#fdf418`, or **magenta/pink** `#ff48ec`) and wrapped in quotation marks (`"..."`) or `CAP_OVERRIDES` per speaker turn.
- **Text Animation Presets (`se_text1..5` from `text_anim.xml`):**
  - All 5 use `smoothbevel(r=6)` + **6-layer `deepglow2`** (smooth multi-radius glow, **no diagonal white stripes**) + soft `dropshadow` + final `0.17s` fade-out.
  - **`se_text1`**: Word-by-word soft fade-in (`0.17s/word`). **Use for:** normal spoken captions.
  - **`se_text2`**: Word-by-word fade + deep crimson `#be000a` + subtle `wavewarp2`. **Use for:** angry/intense red shout lines.
  - **`se_text3`**: Word-by-word fade + `ridges2` gold (`#fff↔#ffd300`) or cyan (`#fff↔#00a5e3`) shimmer. **Use for:** standout yellow/cyan phrases or quoted lines.
  - **`se_text4`**: Word-by-word + `#be000a` red fill with `3.5px` white stroke + strong `deepglow2`. **Use for:** peak-emphasis red-stroked punchline words.
  - **`se_text5`**: Left-to-right feathered `wipe2` reveal (`feather=9.1`). **Use for:** `*ASTERISK ACTION*` narrations (`*CHECKING*`, `*TASTES IT*`, `*BARKING*`).

---

## 4. Visual FX — When to Use What (Measured Density)

| Effect | Kit Kind | Exact Visual Spec | Trigger Rule (When to Use) | Density |
|---|---|---|---|---|
| **Red Wash** | `wash` (`#ff1f14`) | Full-frame crimson tint (`color` + solid overlay), holds ~0.12 s then decays over `0.40 s` (`24 frames @ 60fps`). | Sudden shock, "HEY!", "NO!", "WTF", "???", or yelling punchlines. | 1 per 8–12 s (4 in Limes) |
| **Red Wash + Anime Speed Lines** | `wash` + `speedlines` | Red wash + white tapered radial edge lines refreshed every 2 frames (`0.40–0.50 s`). | Peak shouting/exclamation beat (`"HEY!"`, `"PAPI!"`, `"BARKING!"`). | 1–2 per clip (2 in Limes) |
| **Green Wash** | `wash` (`#16f014`) | Full-frame bright green flash/wash (`0.40 s` decay). | Money/deal moments (`*GIVES MONEY*`, `*BOUGHT IT*`), positive wins, or "YEAH / IT'S JUST ME" payoff. | 1–2 per clip (2 in Limes) |
| **B&W Glitch Transition** | `glitch` + `bw` clip enter | White flash (`2 frames`) + desaturated B&W + crisp white horizontal scanline bars (`0.15–0.25 s`). | Flashback, sudden realization, or comedic freeze/time-jump (`11, 12 years old`). | 1 per clip |
| **Whip / Blur Cut** | `whipblur` | Fast zoom + motion blur bell (`0.18–0.22 s`) straddling a cut. | Major speaker/topic switch or cut into outro card. | 2–4 per clip |
| **Speed Edits Shakes** | `se_shake` (`n=1\|2\|3`) | `n=1`: heavy impact (`swing2 ±17°` + `oscillate3` + `+0.9 EV` + `pinchbulge2`); `n=2`: high-energy vertical bounce + `dblur` + `+2.0 EV`; `n=3`: snappy 0.44 s cut-in (`randomdisplace` + `shake2` + `+0.65 EV`). All use mirrored `tile`. | `n=1` on peak shout/red-wash hit; `n=2` on comic reaction punch; `n=3` on brisk cut-ins/emphasis punches. | 2–4 per clip |
| **Asterisk Action Text** | `action` (`se_text5` or `type`) | `*ACTION*` in yellow or red LEMON MILK BoldItalic, wiped or typed letter-by-letter near the subject. | Visual/physical narration not spoken aloud (`*CHECKING*`, `*LAUGHING*`, `*FLASHBACK*`). | 2–4 per clip |
| **Reaction `"???"`** | `action` (`font='fredoka'`) | Yellow rounded Fredoka `"???"` popped beside the speaker's head over a red wash or reaction cut. | Confusion, disbelief, or "are you kidding me?" reaction. | 1–2 per clip |
| **Emojis** | `emoji` | Large glowing Apple-style PNG (`190–230 px`), pop-bounce right under caption or next to head (`0.8–1.2 s`). | Concrete noun mentioned (🍏, 🍋‍🟩, 🐶, 🕺) or closing outro card (😭🥀 / 😭🐶). | 2–4 per clip |
| **Closing Outro Card** | `outro` + `emoji` + `action` | Whip-blur into blurred, slightly dimmed/vignetted background (**CC 1 black flicker stays active!**) + 2 centered emojis above `*SHORT SUMMARY*` (Montserrat ExtraBold, warm yellow fill + red glow, horizontal blur-slide enter) → fade to black over final `0.35 s`. | Final 2.0–2.8 s of every clip, summarizing the joke cleanly and truthfully. | Always 1 (ending) |

---

## 5. Audio, Music & Speed Edits SFX (`public/xs/sfx/se/`)
- **Music (measured on `limes.mp4`):** Slowed phonk/moody beat at **91.2 BPM** (`0.658 s/beat`). Full mix `-9.5 LUFS`, vocals `-10.9 LUFS`, novox `-19.1 LUFS` (music sits `-8.3 dB` below voice in Limes; for Aspire campaign compliance we keep music at **`rel_db = -14` to `-15 dB` + sidechain `DUCK=True`** so speech is always effortlessly clear).
- **Speed Edits `se/` SFX Mapping (when to use each):**
  - `mouse_click.mp3` (0.21 s): Crisp micro-click as key caption phrases/words land (spaced ≥ 0.7 s, subtle vol `0.24–0.32`).
  - `whoosh.mp3` (0.17 s): Whip/blur cut transitions (`-60 ms` lead-in before cut, vol `0.36–0.42`).
  - `camera_shutter.mp3` (0.46 s) / `camera_flash.mp3` (0.31 s): Zoom punch-ins, B&W glitch flashbacks, photo/video references (vol `0.38–0.42`).
  - `boom.mp3` (1.2–1.5 s): Peak red-wash/speed-lines hit AND drop into the blurred outro card (vol `0.38–0.42`).
  - `shocked.mp3` (1.1 s): `"???"` confusion/disbelief reactions (vol `0.28–0.32`).
  - `punch.mp3` (0.41 s): Heavy shake / comedic roast hit (vol `0.34–0.38`).
  - `pop.mp3` (0.21 s): Emoji pop-ins or green-wash payoff (vol `0.34–0.38`).
  - `ding.mp3` (0.86 s): Positive realization, upbeat action word, or win (vol `0.28–0.34`).
  - `cash_register.mp3` (0.86 s): Money/buying moments (`*GIVES MONEY*`).
  - `typing.mp3`: Fast typing bed under letter-by-letter `*ASTERISK*` action narration.
  - `wrong.mp3` / `missed_wrong.mp3`: Contradiction or "no!" denial moments.
  - `cartoon_slip.mp3`, `bone_crack.mp3`, `sword_splash.mp3`, `clock.mp3`, `kick_ball.mp3`, `football_in_net.mp3`, `ball_hits_post.mp3`, `mentality.mp3`: Situational comedy/sports accents only when directly matched to the visual/story.
