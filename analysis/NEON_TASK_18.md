# NEON TASK 18 — Find the best clip for "blue" by yung kai (high virality)

Owner: agy. Reviewer: Claude. Pick only (no edit yet) unless Claude says go.

Song: `public/music/blue-yung-kai.mp3` (258 s). Soft, romantic, nostalgic ("your morning eyes, I could stare like watching stars...").
Campaign: TJR (#TJR). TJR must be the main character. No negative portrayal, no logos, no AI content.

## Do
1. Listen to the song. Note the section edits use most (the hook/chorus) with exact start/end seconds. Write it to `analysis/neon18/SONG.md`.
2. Search ALL TJR footage (`footage/miami/miami1080.mp4` + `miami.words.json`, `footage/tjr/vegas1080.mp4` + `vegas.words.json`) for moments that fit "blue": wholesome, sweet, emotional, a crush/romance moment, a kind act, a friend or fan moment, a beautiful slow visual of TJR (sunset, water, night lights, laughing with friends). Look at frames, not only words.
3. Avoid already used ranges (see `analysis/NEON_TASK_17.md` list + Vegas 585-637 for tjr11).
4. Rank the top 5 in `analysis/neon18/PICK.md`: source times, why it would go viral with "blue" (emotion, hook in 1st 2 s, loop/rewatch value, comment bait), TJR screen %, visual quality (sharp, no blur), and which song seconds line up. Add a 0.5 s contact sheet per candidate (`/tmp/claude-0/neon18/cand_N.jpg`).
5. Pick #1 and say why. Then STOP and wait for Claude.
Never commit media or personal details. Save notes often (machine can restart).

## Part 2 — edit the pick (Claude says go)
Project `tools/xs/projects/tjr12.py`, clip = PICK #1 (Miami 1365.2–1389.5 + 1397.0–1401.0, "change this kid's life").
- Same rules as Task 17 (`analysis/NEON_TASK_17.md`): TJR lead, ONLY `deagzzz_*` text styles, asterisks per `analysis/neon17/ASTERISK_STUDY.md` (stay ~2.4 s on screen), two-shots when TJR + Tim/interviewer share the moment, yunet-measured framing, no blur / cut heads / clipped words, GRADE = 'clearnn', black flash, deagend ending.
- Song: `public/music/blue-yung-kai.mp3` is the ONLY music. Line the chorus start (58.2 s) up with TJR pointing back at Tim (~1378.5 s), as PICK.md says. Softer edit: fewer flashes/SFX than tjr11, warm and emotional; keep dialogue clear.
- UNIQUE MOMENT (required): read `analysis/neon19/UNIQUE_MOMENTS.md`. Suggested: when TJR says "help this kid right behind me" and points, freeze-free **name tag ▼ "TIM"** over Tim (use `label`/`tag` kinds with face track) or a **snapshot** with a green ring on Tim. Add a `UNIQUE = '...'` line.
- Claude is changing `src/xs/XSF.tsx` + `tools/xs/build_xsf.py` (new kinds count/objglow/snapshot). Do NOT edit those two files; ask Claude if you need a new kind.
- Render `tjr12_v1`, contact sheet at 0.25 s, then write `analysis/neon18/DONE.md` and stop.
