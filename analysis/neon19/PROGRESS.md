# NEON TASK 19 — Progress Log

- **Step 1 (Catalogue unique moments):** ✅ DONE
  - Inspected all refs: `footage/deagzzz/short1..7`, `limes.mp4`, `ref_fx.mp4`, `footage/deagzzz2/ref_bird.mp4`, `ref_first_thought.mp4`, `ref_leaked.mp4`, `ref_mrbeast.mp4`, and `analysis/01_video_reports.md`.
  - Located & frame-measured all 3 user signature examples:
    1. **Counting with effects:** `ref_mrbeast.mp4` (`14.55–17.05 s`) — `/tmp/claude-0/neon19/still_count_mrbeast.jpg`
    2. **Green football (object recolor + glow):** `ref_mrbeast.mp4` (`1.38–2.35 s`), `ref_bird.mp4` (`4.05–5.25 s`, `9.50–12.05 s`), `ref_first_thought.mp4` (`3.50 s`, `10.50–11.20 s`) — `/tmp/claude-0/neon19/still_greenball_*.jpg`
    3. **Picture / photo still effect:** `ref_leaked.mp4` (`6.60–8.35 s`) — `/tmp/claude-0/neon19/still_photo_leaked.jpg`
  - Plus 11 additional unique moments (`freeze_label`, `bw_to_color`, `wasted`, `hearts_drain`, `flashback`, `color_wash`, `split_screen`, tracked `circle`, `speedlines`, `map_flight`, `chat_crop`).
  - Wrote `analysis/neon19/UNIQUE_MOMENTS.md` (including Step 3 chooser rule & `UNIQUE = '...'` convention).
- **Step 2 (Build reusable `fx` kinds in `src/xs/XSF.tsx` + `tools/xs/build_xsf.py`):** ⏳ IN PROGRESS
  - Planned kinds: `count`, `recolor`, `photo_still`, `freeze_label`, `bw_to_color`, `wasted`, `color_wash`, `flashback`.
  - Next: read `src/xs/XSF.tsx` and `tools/xs/build_xsf.py`, implement cleanly, document in `analysis/neon19/FX_KINDS.md`, and test every single kind on a short TJR test render + visually inspect stills!
