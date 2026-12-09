# Neon task 11: pick the best TJR clips from the Miami vlog (analysis only)

Run on Gemini 4 Neon (High). You pick the clips; Claude builds the videos.

## Source
- `footage/miami/miami1080.mp4` — TJR "My Weekend In Miami With Adin Ross & Brez (UNCENSORED)", 49 min, 1080p30.
- Word timestamps: `footage/miami/miami.words.json` (format: [{s, e, t, w: [[start, end, word], ...]}]).
- Frame grabs go to `/tmp/neon11/` only. Never commit media.

## Campaign rules (TJR, Reach)
- Every clip must feature TJR on screen. English. No logos added. Never portray TJR negatively; no hate farming.
- Platforms: TikTok, IG Reels, YT Shorts.

## What the user wants
- CRAZY and FUNNY moments (like the deagzzz references in `footage/deagzzz2/`: "Bro leaked his secret game", "Bro's first thought was CRAZY",
  "Bro made Mr.Beast SCARED", "Hey bird can you fly"). Self-contained mini-story, laugh or shock payoff.
- Length 15–30 s, target ~20 s (after removing dead air).
- Hook: first sentence direct, no dead air, plants a question the viewer needs answered.
- Build-up: the part where viewers skip; it must keep escalating.
- Payoff: the funny/crazy punchline, then the ending.
- NEVER "looking at nothing": every kept shot must show a person (TJR or whoever is talking/reacting). Check frames; reject shots of empty
  rooms, cars, scenery, tables, phones only.
- NEVER cut off a word: give cut points in silent gaps (check the audio waveform/RMS; cut points must sit between words, ≥60 ms from speech).

## Output
Write `analysis/neon11/CLIPS.md` with the TOP 4 clips ranked. For each:
- Title idea + top hook text (2 short lines, ≤22 chars each, true, no false claims).
- Why it is crazy/funny; hook / build-up / payoff breakdown.
- Exact keep-ranges in source seconds (jump cuts allowed to remove dead air), each with its verbatim words.
- For each range: who is on screen and where the speaker's face is (x,y in the 1920x1080 frame), and confirm no empty shots.
- Suggested `*ASTERISK*` action texts and SFX moments (awkward / vine boom / bell / fahh / camera shutter) with source timestamps.
- Final length.
Then create `analysis/neon11/DONE`.
