# Neon task 12: full deagzzz style clone on the Prowler clip (you do most of the work)

Run on Gemini 4 Neon (High). You do analysis AND build/render/compare loops. Claude only steps in if you hit your limit.

## Inputs (media is gitignored; never commit media)
- References (deagzzz shorts, 1440x1920 60 fps): `footage/deag3/*.mp4` (10 files) + older ones in `footage/deagzzz2/`.
- Source to edit: `footage/prowler/src.mp4` — "iShowSpeed DEFEATS The Prowler | JAMAL GREEN APPLE", 143 s, 1920x1080 60 fps.
- Earlier specs to start from (verify them, fix what is wrong): `analysis/neon10/SPEC.md`, `analysis/deagzzz/`, `campaigns/STYLE_NOTES.md`.
- Frame grabs / scratch: `/tmp/neon12/` only.

## Goal
A COMPLETE, ACCURATE copy of deagzzz's editing style on the Prowler clip. Imitate how he thinks:
which moment he picks, where he cuts, when he tracks, when he stops tracking, where text sits and when it moves.
- Copy exactly: effects, CC, flashes, shakes, zooms, transitions, overlays, pop-ups/elements, SFX, music, ending.
- Tracking must be flawless: follow the head when he does, lock/stop when he does. Never frame an empty wall/room.
- Exact text placement (captions, `*ASTERISK*` texts): position, size, font, colour, stroke, when they follow the person, when they move.
- DO NOT ADD anything that is not in the references. If deagzzz does not do it, we do not do it.
- NO white top bars / hook-bar text box (BarHook): remove it.
- CC and black flash: keep our current ones (the `deagend` CC + its flash/fade, `src/xs/XSF.tsx`).
- Only use presets from our kit (`public/xs/sfx/vipfx`, `public/xs/sfx/mi`, vipfx_text_* / poori_* / se_* kinds in `src/xs/XSF.tsx`) that MATCH what the refs show.
  If a ref element has no matching preset, write it down in ELEMENTS_MISSING.md (what it looks like, timestamps) instead of inventing one.
- Never cut off a word. Length like the refs (check their lengths; refs are 23-60 s).

## Step 1: analysis -> `analysis/neon12/STYLE.md`
Measure, do not guess (ffmpeg frames every 0.1-0.25 s, every frame around beats; audio RMS for SFX).
Per reference: timeline of every effect / text / SFX / cut / tracking state. Then a merged rulebook:
"deagzzz does X when Y" (e.g. which words get *ASTERISK* text, when caption follows mouth vs fixed centre,
what triggers a shake/flash/zoom, how he opens (hook), how he builds, how he ends). Numbers in 1440x1920 AND our 1080x1440 3:4 frame.

## Step 2: build
- Pipeline: project file `tools/xs/projects/prowler.py` (copy structure from `tools/xs/projects/tjr6.py`),
  `python3 tools/xs/build_xsf.py tools/xs/projects/prowler.py`, register `prowler` in `src/xs/XSF.tsx` (import + FPROJECTS),
  slim public dir + bundle + render: see `/tmp/claude-0/run_x_fast.sh` and the pub_slim notes in `campaigns/STYLE_NOTES.md`
  (`cp -al` public/fonts, emoji, sfx and public/xs/* but only prowler_g of the *_g dirs into /tmp/claude-0/pub_slim;
  `npx remotion bundle --public-dir=/tmp/claude-0/pub_slim --out-dir=/tmp/claude-0/bnd`; then `/tmp/claude-0/run_x_fast.sh prowler prowler_vN`).
- Transcribe source words with `tools/transcribe.py` (or existing whisper setup) into `footage/prowler/`.
- Tracking: measure head x with `models/yunet.onnx` (see WHIP() in tjr6.py for per-0.1 s framing on fast pans).
- If the kit lacks a feature the refs need (e.g. text that moves a certain way), you may add it in `src/xs/XSF.tsx` / build_xsf.py, matching the ref exactly.

## Step 3: compare loop (DO NOT STOP until it is a complete copy)
After each render `out/xs/prowler_vN.mp4`: make side-by-side contact sheets vs the refs (same beats), list every difference in
`analysis/neon12/DIFF_vN.md`, fix, re-render. Repeat until no style difference remains. Write a 1-line status to
`analysis/neon12/PROGRESS.txt` after each step (append, with UTC time). Put a still of the latest render in `analysis/neon12/still.jpg`... NO: put it in `/tmp/neon12/still.jpg` (no media in git).

## Done
When the latest render is a full copy: write `analysis/neon12/DONE` with the final file name.
Rules: never commit media, credentials, or personal details. Do not git push (Claude does). Do not delete other projects' files.
