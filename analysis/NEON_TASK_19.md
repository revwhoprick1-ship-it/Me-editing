# NEON TASK 19 — deagzzz "unique moment" study + kit (every video gets one)

Owner: agy. Reviewer: Claude. Start right after Task 18's PICK.md.

## Rule (from the user, permanent)
The deagzzz style is reusable, but EVERY video must also have at least one UNIQUE edit moment built for that clip only.
User's examples seen in the refs: counting with effects (numbers pop up as money/items are counted), a football turning green (object recolor / glow on the thing that matters), a picture effect (photo / polaroid / freeze-frame still of the moment).

## Step 1 — catalogue every unique moment in the refs
Refs: `footage/deagzzz/s1..s7`, `tut`, `limes.mp4`, `footage/deagzzz2/ref_*.mp4`, plus `analysis/01_video_reports.md` (freeze-frame flash-forward, darkened `*COUNTING MONEY*`, B&W-to-colour fade, `MOMENTS LATER` pink flash, green wash on `SAVED`, split-screen, GTA WASTED stamp, hearts drain, `*FLASHBACK*`).
For each: video + time, what triggers it (what is happening / said), exactly how it looks frame by frame (masking? tracking? colour? scale? timing in frames), SFX, how long, and why it works (retention / rewatch / comment bait).
Find the counting, the green football and the picture effect for sure. Write `analysis/neon19/UNIQUE_MOMENTS.md` with stills in `/tmp/claude-0/neon19/` (not committed).

## Step 2 — build them as reusable fx kinds in `src/xs/XSF.tsx` + `tools/xs/build_xsf.py`
At least: `count` (numbers tick/pop with SFX per count, tied to word times), `recolor` (tint one object/person/area green or any colour, tracked box or mask, glow), `photo_still` (freeze → white flash → polaroid/photo frame of the moment with tilt + shutter SFX), `freeze_label` (freeze + darken + muffle + riser, from 01_video_reports), `bw_to_color`. Add anything else you find. Document each in `analysis/neon19/FX_KINDS.md` with params.
Test each one on a short TJR test render; check stills.

## Step 3 — rule for picking
In `UNIQUE_MOMENTS.md`, write a short chooser: "clip has X → use Y". Every new project file must have a `UNIQUE = '...'` comment saying which unique moment it uses and why.

Never commit media. Save notes often (machine can restart). Update `analysis/neon19/PROGRESS.md`.
