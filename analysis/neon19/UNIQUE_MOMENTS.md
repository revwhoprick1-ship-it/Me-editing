# deagzzz "unique moments" — catalogue + chooser (Neon 19, Claude)

**Rule (user, permanent):** reusable house style + at least ONE unique moment per video, built for that clip only.
Each project file states it in a `UNIQUE = '...'` line.

Studied: `short1`–`short7`, `limes`, `ref_bird`, `ref_first_thought`, `ref_leaked`, `ref_mrbeast`, `ref_fx` (0.5 s sheets + 5–10 fps zooms).

## Catalogue (what he does, where, how it looks)

| # | Moment | Where | How it looks | Why it works |
|---|---|---|---|---|
| 1 | **Counting with effects** | `ref_mrbeast` 14.4–17.0 s (juggle 1-2-3-4) | Each touch pops a new number next to the player at waist height, Lemon Milk, new colour every count (green → pink → cyan → green), pop-bounce, holds until the next touch. Fail = full red wash + `*FAILED*`. | Viewer counts along → tension → payoff on the fail. |
| 2 | **Object turns green** | `ref_bird` 4.0–5.5 s, 9.5–12.0 s; `ref_first_thought` 3.5 s, 10.5–11.0 s | The ball itself glows neon green (hue swapped, bright core, wide soft halo) for ~3–6 frames on every clean touch; **red** on a miss / nutmeg. Tracks the ball. | Turns skill into a readable score; green = good, red = bad. |
| 3 | **Picture effect** | `ref_leaked` 6.9–8.3 s | Cut to the real old photo full-screen (white fade in, slow push-in), red ring on one face, green ring on the other (glowing, pop 1.45→1), warm orange burn + white flash back. | Proof / flashback in one second; rings tell you who is who. |
| 4 | Number box ticker | `ref_mrbeast` 20.6–21.5 s | White box with a big number (`179,019`) slides in from the left edge, top-left. | Shows scale (viewers, money). |
| 5 | Countdown clock | `short5` 12.5–20.0 s | Small clock at the top ticks down (`08:47 → 08:28`) under `*MEANWHILE SPEED DAD*`. | Time pressure while a story is told. |
| 6 | Name tag ▼ | `ref_bird` 1.5–3.0 s, `ref_first_thought` 0–1.5 s | Name in cyan Lemon Milk + small ▼ above the person's head, follows him. | Tells who the guest is instantly. |
| 7 | Red ring on the key thing | `short5` 21.5–22.5 (tiny Speed on stage), `short6` 4.5–7 & 41–44 (egg), `short7` 20–21 (finger in water), `ref_bird` 31.5–32.5 (ball) | Tracked red ellipse, glow. | "Look here." |
| 8 | Magnify ring | `ref_bird` 24.5–25.0 s | Circle zoom of the far detail (ball stuck on the sign) + arrow + `*STUCK*`. | Shows a detail too small to see. |
| 9 | Game HUD | `short2` 0–1.5, `short6` 24–28 | Minecraft hearts over a head, drain on each hit. | Turns a fight into a game. |
| 10 | GTA WASTED | `short6` 7–8, 13–14, 18–19.5 | B&W freeze + WASTED stamp on each fail, repeats per contestant. | Running gag. |
| 11 | Map route | `short2` 41.5–42.5 | Map, plane path `THAILAND → CAMBODIA`. | Travel in one second. |
| 12 | Chat wall | `short6` 20–21.5 | Full black screen, live chat scrolling, `*CHAT CHALLENGE HIM*`. | Social proof / pressure. |
| 13 | Year chapters | `short1` 0–2, 12–13, 27–28 | `ISHOWSPEED IN WWE (2024)` title per era. | Structure for a montage. |
| 14 | Instant replay | `short1` 20.5–25 | `*INSTANT REPLAY*` header over the replay angle. | Rewatch the best bit. |
| 15 | Glowing eyes | `short1` 37, 38.5 | Red glow on the eyes on a hype beat. | Aura. |
| 16 | Freeze flash-forward | `01_video_reports.md` (airsoft) | Freeze, darken, muffle, riser, then rewind to start. | Hook with the worst moment. |
| 17 | Object emoji at the word | `limes` 0.5–1 (🍏), 7 (🍋), `ref_fx` 1 (flag), 9.5 (🍬), `short5` 12.5 (🚌) | Emoji of the thing named, popped beside the word. | Instant meaning. (Use sparingly; user dislikes random emoji.) |
| 18 | Subject cut-out | `short6` 41–44 (on green), endings | Person cut out on flat colour / B&W. | Spotlight. |

## Built so far (`src/xs/XSF.tsx`, `tools/xs/build_xsf.py`)
- `count` — items `[[t_rel, text, preset?]]`, position `okeys` (output px) / `keys` (source px) / `x,y`; deagzzz styles cycle; pop-bounce. (#1, also #4/#5 with text)
- `objglow` — tracked object recolour + halo; `hits=[[t_rel, colour]]`, `hold`, `rx`; `okeys`/`keys`. (#2)
- `snapshot` — still photo of a source frame (`snap_t`, `snap_cx`) or any `src`; rings `[[x, y, r, colour, t_pop]]`; white in, warm burn out. (#3) — tested on tjr11 (still check OK; photo is not CC-graded, looks like a real photo).
- Existing: `circle` (#7), `label`/`tag` (#6), `hearts` (#9), `emoji` (#17), seg `freeze` (#10/#16 base).

## Chooser — "clip has X → use Y"
- Counting money / reps / attempts / touches → **count** (+ **objglow** on the object each count).
- A skill / trick with an object (ball, cards, dice) → **objglow** green on success, red on fail.
- Someone mentions the past, a photo, "remember…" → **snapshot** with rings on the people.
- A new guest / famous person appears → **name tag ▼**.
- Something tiny or far matters → **magnify ring** / red **circle**.
- Repeated fails by several people → **WASTED** running gag.
- Story with waiting / time passing → **countdown clock**.
- Travel between places → **map route**.
- Montage across years / eras → **year chapters**.
- Big number (money, viewers) → **number box ticker**.

## Used so far
- `tjr11`: **count + objglow** — `$100 → $500` pop by TJR's hands while he counts the refused cash, cash flashes green per count.
- `tjr12`: **name tag ▼ + snapshot** — `TIM ▼` tag on the blue chorus drop, then a freeze photo of Tim with a green ring.
- `tjr13`: **freeze spotlight + red ring + arrow** on the $50,000 cash brick.
