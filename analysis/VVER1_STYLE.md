# VVER1: reusable 1:1 Shorts style

Source reference: `his-students-had-other-plans` (21.06 s, 1080×1440, 30 fps, −9.6 LUFS).

This doc has two parts:
- §1 is the measured breakdown of the reference: frames, cut and zoom detection, spectrogram and transcript.
- §2–§5 turn it into the reusable **VVER1** system, implemented in `src/vver1/VVER1.tsx` and `tools/vver1/build.py`.

Evidence labels: **[C]** = confirmed, measured or seen in frames. **[G]** = educated guess (sound names, font name).

---

## 1. Reference breakdown

### Timeline

| Time | Picture | Text | Effect | Audio |
|---|---|---|---|---|
| 0.00 | Teacher on the laptop screen, mid-sentence | `TEACHER:` label + `I DON'T SEE ANYBODY` (keywords green) | Starts **mid-dialogue**, no intro [C] | Dialogue "I don't see anybody with a camera" from frame 0 |
| 0.87 / 1.87 | Grid of cameras-off tiles, back to teacher | `WITH THEIR CAMERA ON` | Hard cuts [C] | Dialogue continues over the cuts (J/L cuts) |
| **2.33** | Teacher hand on forehead (emotional) | Typewriter `*HIS LAST CLASS WITH` / `HIS STUDENT*` (red / white-outline / yellow), ~1 char per frame, done in ~0.45 s [C] | **Yellow flash** (whole frame gold, fades over ~0.3 s). **Red curved arrow** with white outline draws on toward his face in ~6 frames [C] | **Typing clicks** under the typewriter (2.35–3.4) [C]. Dialogue **ducked** to about −28 dB until 6.2 [C] |
| 4.33 | Grid of tiles | `STUDENT:` / `*CAMERA STILL OFF*` (yellow) | Hard cut | Quiet bed |
| 6.23 | Flat screen-recording of the grid | `TEACHER:` / `*FEELING HURT*` (pink + outline) | Caption fades in from a blur over 3 frames [C] | Dialogue back at full level: "Seriously, is it my fault…" |
| **8.97** | Same grid, very dark with a **cold blue glow** | `BUT THEN...` cyan, typewriter | Brightness down ~60 %, blue radial glow [C] | **Bell/chord sting** (stacked tones at 4.3/5.8/6.8/9.7 kHz) + typing clicks [C, G for the name] |
| 10.63 | Grid, angled | `STUDENT:` / `*ABOUT TO SURPRISE HIM*` (yellow keyword) | Hard cut | Dialogue: "Dr. Brown, we actually wanted to do something" |
| **14.63** | Close-up of the teacher | Green `?!` **pinned to his forehead** (tracked) [C] | Pop-in | Short pop/click at 14.72 [C] |
| 15.75 | Same | `*CONFUSED*` yellow **above his head** | — | Dialogue "…with your camera on" |
| 17.5 | Same | `*WAIT FOR IT*` pink typewriter | — | Typing clicks 17.4–18.4 [C] |
| **19.13** | Whip into the payoff: every student holding thank-you signs | — | **Vertical motion-blur whip** (3 frames), grey, then a **big translucent red heart** that scales and fades over ~0.5 s [C] | **Sub-bass hit + whoosh** at 19.17; music **swells** to the loudest part (−5 dB) [C] |
| 20.08 | Close-up of the signs | — | **Double-exposure dissolve** into a warm, soft, zoomed-in shot [C] | Music |

### Hook and retention
- **Starts mid-dialogue** on a sad line: an instant "what's going on?" gap.
- **Title at 2.3 s**, framed as an event ("his LAST class"), with an arrow forcing the eye to the face. The audio drops out, so the text has your full attention.
- An **"BUT THEN…" pattern interrupt** at 43 %: dark screen, sting, a new music feel.
- **Reaction labels** (`?!`, `*CONFUSED*`) give the viewer an emotion to mirror.
- **"WAIT FOR IT"** right before the payoff stops people swiping in the last seconds.
- The **payoff is the final 2 s**, with the biggest audio and visual hit.

### Pacing
- 9 cuts in 21 s, an average shot of about 2.3 s.
- Something new on screen roughly **every 1–2 s**: a caption, a label or an effect.

### Typography [C, font name G]
- Heavy geometric sans, ALL CAPS. The closest match is **Poppins Black/ExtraBold**.
- Captions are **sentence blocks**, not word-by-word: a small white `SPEAKER:` label over 1–2 lines.
- **Keyword** = solid colour with a strong same-colour glow (green, yellow, pink, red, cyan).
- **Other words** = white with a dark inner outline and a soft white glow.
- `*asterisks*` mark actions and narration.
- Entrance is a 3-frame fade + blur + scale; exit is a hard cut.

---

## 2. VVER1 spec (what the code does)

| Element | Setting |
|---|---|
| **Canvas** | **1080 × 1080 (1:1)**. Frame rate = source frame rate (24 for film), so no duplicated frames. |
| **Camera** | One continuous video; a 1:1 crop follows the **main face** (YuNet). Per shot: outlier rejection, gap fill, zero-phase smoothing (σ 8 frames), speed limit 6 px/frame, locked if drift < 60 px. |
| **Motion** | Slow push-in 100 → 105 % on every shot (eased). Last shot: 122 → 130 %, warm/soft grade. |
| **Captions** | Poppins 900. `SPEAKER:` 40 px over 1–2 lines up to 74 px. **Auto-fit**: measured with `@remotion/layout-utils` and shrunk or split to ≤ 960 px, so text can't leave the frame. Centred at 64 % height, moved lower or to the top if it would cover the tracked face. 3-frame fade/blur in, hard cut out. |
| **Keyword colours** | red `#FF2E2E` danger · green `#39FF5A` good/answer · yellow `#FFD60A` key fact · cyan `#33E6FF` question · magenta `#FF4FE0` suspense |
| **Title beat** | Gold flash (80 % → 0 over 9 frames) + typewriter `*TITLE*` on 2 rows (1 char/frame, auto-fit) + red curved arrow (white outline) drawn on in 6 frames to the **tracked face**. Dialogue ducked to 25 %. SFX: flash + typing. |
| **BUT THEN beat** | Picture brightness −60 %, cold blue radial glow, cyan typewriter `BUT THEN...`. SFX: bell sting + typing. |
| **React beat** | Green `?!` pops on the forehead (tracked, ≤ 12 frames, pop SFX), then a yellow `*LABEL*` above the head. |
| **WAIT beat** | Magenta typewriter `*WAIT FOR IT*` + typing. |
| **Payoff** | 3-frame vertical motion-blur whip either side of the cut, grey. Big translucent emoji scales 0.5 → 1.15 and fades. SFX: whoosh into the cut + 808 sub hit. Music swells. |
| **Final** | 6-frame double-exposure dissolve into a warm push-in. |
| **Audio** | Dialogue at full level (ducked under the title). Music bed low under dialogue; ×2.2 on the title, ×1.5 on BUT THEN / WAIT, ×3.2 on the payoff. 10 ms fades at every audio join (no clicks). Export −14 LUFS. |
| **Never** | Freeze frames, end cards, watermarks, voice "ding" samples, anything not listed here. |

## 3. Structure template (any video)

1. **Hook (0–3 s):** the most intense line or shot, mid-dialogue, with captions.
2. **Title beat (~3–5 s):** 2-row `*title*` that states the stakes, plus the arrow on the subject.
3. **Build (5 s → ~60 %):** dialogue blocks with speaker labels, one keyword colour per line.
4. **BUT THEN… (~60 %):** a dark cutaway (a clock, a detail, a wide shot).
5. **Pressure (~60–85 %):** the question, then a react beat (`?!` + label).
6. **WAIT FOR IT (~85 %).**
7. **Payoff / cliffhanger (last 2 s):** whip + emoji + sub hit, then the final warm push-in.

## 4. How to make a new VVER1 video

```
python3 tools/transcribe.py <source.mp4> <source.words.json>
# write tools/vver1/projects/<name>.py  (copy robot60.py: SEGMENTS = source in/out + speaker + keyword colours + beats)
python3 tools/vver1/build.py tools/vver1/projects/<name>.py     # cuts, tracks faces, builds captions -> src/vver1/<name>.json
# add the json to PROJECTS in src/vver1/VVER1.tsx
tools/render.sh VVER1-<name> out/<name>.mp4                     # fastest render + -14 LUFS export (keeps 1:1 + fps)
python3 tools/lag.py out/<name>.mp4                             # must say "repeated 0.00"
```

## 5. QA checklist (all run on robot60)
- [x] 1080×1080, 24 fps, 914 frames, every frame unique (`lag.py` → 0.00, plus a per-frame scan).
- [x] Every caption and beat checked in a rendered still: no text outside the frame (auto-fit), no caption over a face where a clear slot exists.
- [x] The arrow lands on the face in the title shot. `?!` and the label stay on the right person (beats are split at cutaways).
- [x] Loudness −14.1 LUFS.
