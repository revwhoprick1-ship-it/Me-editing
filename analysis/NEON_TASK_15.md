# Neon task 15: quick re-analysis of the deagzzz refs, then ONE best TJR edit

You do the work; Claude checks.
- Progress: `analysis/neon15/PROGRESS.txt` (append, UTC).
- Diffs: `analysis/neon15/DIFF_vN.md`.
- Output: `out/xs/tjr8_vN.mp4`.
- When finished: `analysis/neon15/DONE`.

Rules: never commit media, credentials or personal details. Do not git push.

## Part A — quick re-analysis (≤ 20 min)
Refs: `footage/deag3/*.mp4`, `footage/deagzzz2/*.mp4`. Start from:
- `analysis/neon12/STYLE.md`
- `analysis/neon13/DIFF_v6.md`
- the Prowler v6 build (`tools/xs/projects/prowler.py`)

Write `analysis/neon15/MISSED.md`: what we still got wrong vs the refs. At minimum, measure:
- the user's points below;
- **why** deagzzz adds each effect / SFX / *ASTERISK* text — what happened on screen that triggered it. Write his "way of thinking" as rules: trigger → what he adds.

## USER FEEDBACK ON PROWLER v6 — HARD RULES, DO NOT CHANGE

### 1. CC and quality
- `GRADE = 'clearnn'` (the new fast CLEAR network, task 14).
- Keep the full-length black flash: `dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75)`.
- 3:4 output, 1080x1440.
- No white bars.

### 2. Text presets
- USER UPDATE: also use the **vipfx text presets** (`vipfx_text_*`, from `footage/packs/IshowSpeed Editing Pack by @vipfxofficial/Texts like deadzzzshorts by © vipfxofficial .xml`), together with SE_4 / SE_3. Pick per text type what matches the refs. Still NO rainbow / `vipfx_text_colorchange`.
- Speed Edits presets **SE_4 and SE_3** (`se_text4`, `se_text3`). See:
  - `out/xs/text_presets/TEXT_STYLE_GUIDE.md`
  - `out/xs/presets_used/SE Speed Edits pack/`
- Use their text animations from the Speed Edits XML `footage/packs/speededits/text_anim.xml`, the way the refs animate text.
- Font: Lemon Milk only.
- **NO rainbow / colour-change caption preset** (no `vipfx_text_colorchange`, no `poori_text_shine` rainbow).
- Copy which preset the refs use for which text type (captions vs *ASTERISK* vs ending).
- If `se_text3` is not wired into `src/xs/XSF.tsx` yet, wire it exactly per the guide / XML.

### 3. Moving text that follows a person
- It stays on ONE person for its whole life. It must NEVER jump or swap to another person.
- Lock the track to that person's face ID (IoU / nearest to the previous position, not "any face").
- If that person leaves the frame, the text stops following and holds; it does not jump.

### 4. Moments of realization / *ASTERISK* texts
- Copy how the refs do them: when they appear, wording style, length, entry/exit.
- They MUST have the keyboard typing SFX (`public/xs/sfx/mi/typing_se.mp3` or the matching keyboard sound in our kit).
- Place them a bit HIGHER so the text block looks centred (measure the ref y).

### 5. SFX
- Step up the SFX, but NO spam: each SFX must have a reason (a reaction, a punchline, a cut, a realization), as in the refs.
- Main kit: awkward, vine boom, bell, fahh, camera shutter, keyboard typing.

### 6. Music
- ONE background song for the WHOLE video, ending included. Do not switch to a different song at the ending (v6 did; wrong).
- Copy how the refs handle the ending sound with the same song (drop, cut, swell — measure it).
- BG music clearly audible (keep the v6 level or match the refs).

### 7. Framing and tracking
- Proper, centred framing, always looking at the subject.
- Not too zoomed in, not too zoomed out.
- Never feet only, never off-angle, never half a person, never empty space, never looking at something random.
- Tracking smooth.
- Check every 0.25 s of the render with face detection + eyes; fix any bad frame.

### 8. Clean cuts
- No word cut-offs.
- No dead air (gaps 140–300 ms like the refs).

### 9. Quality
- Higher output quality IF render time stays about the same (e.g. better x264 settings / lower crf in the final export).
- Do not make rendering much slower.

### 10. Be creative like deagzzz
- Effects, SFX and realizations come from what happens on screen, the way he thinks.
- Nothing that is not in the refs.

## Part B — the TJR edit (ONE best clip)

### Source
- `footage/miami/miami1080.mp4`: TJR "My Weekend In Miami With Adin Ross & Brez".
- Words: `footage/miami/miami.words.json`.
- Earlier picks: `analysis/neon11/CLIPS.md`.
  - Already used: the Brez "pause" clip and the van cigs clip. Do not reuse them.
  - Pick the single best remaining clip. Look again for the craziest / funniest moment if a better one exists.

### TJR campaign rules
- Every clip features TJR. English.
- No logos added.
- Never portray TJR negatively. No hate farming.
- No AI content.
- Caption must include #TJR.

### Length and structure
- 15–30 s, target ~20 s.
- Hook → build-up → payoff. Strong first sentence.
- deagzzz ending (deagend CC + shake + emoji + red text) with the SAME song.

### Build
- Project: `tools/xs/projects/tjr8.py`. Base its structure on `prowler.py` / `tjr6.py`.
- Register it in `src/xs/XSF.tsx`.
- Bundle with pub_slim (only tjr8_g), then run `/tmp/claude-0/run_x_fast.sh tjr8 tjr8_vN`.
- Compare loop vs ≥ 4 refs. Fix every difference. Repeat.
- After each render, write a rule table: rules 1–10 PASS/FAIL with proof.
- Save a still sheet to `/tmp/neon15/still.jpg`.
- Write a caption + #TJR to `analysis/neon15/CAPTION.md`.

### Finish
Write `analysis/neon15/DONE` only when all rules PASS.
