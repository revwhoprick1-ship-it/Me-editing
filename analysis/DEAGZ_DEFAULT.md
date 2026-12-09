# DeagzDefault — the main house edit style (user-named)

DeagzDefault = everything in `analysis/DEAGZZZ_STYLE.md` + `analysis/neon19/UNIQUE_MOMENTS.md` + the rules below. Approved examples: `tjr12.py`, `tjr13.py`.

- **Text:** only `deagzzz_*` styles (`tools/textstyles/`), never `split_green_red` / `flag_tricolor`. Text look = `DEAGZ_DEFAULT` in `src/textstyles/DeagzzzText.tsx`: a toned-down glow plus After Effects-style **drop glow** (glow colour, pushed down) and **drop shadow** (135°, small distance, low softness).
- **Hook:** the first word is the strongest line. No question lead-in, no "yeah so", no dead air.
- **Subs:** middle of the 3:4 frame, `CAP_Y` about 1000–1060.
- **Song:** one song for the whole video, heard the whole time (`rel_db=-3.5`, `DUCK=False`). The chorus' first sung word or the beat drop lands on the ending's first frame. Ending boost 1.5 dB.
- **Asterisks:** silent actions, hidden facts or the outro verdict only. Never echo dialogue. On screen about 2.4 s.
- **Unique:** one unique moment per video (`UNIQUE = '...'`).
- **Look:** `GRADE='clearnn'`, full-length black flash, no white bars, deagend + shake ending.

## Sub-genres
- **DeagzGaming:** gaming clips. See `analysis/DEAGZ_GAMING.md`.
- **Ending text:** in the middle of the frame.

## Text styles — APPROVED ONLY (Dec 8)
Only S01 S03 S06 S08 S13 S17 S18 S20 S21 S23 (r3). Captions rotate S01 S06 S20 S03 S08 S13 S17 S18; asterisk/ending S21 S23. Render with `tools/textstyles/r3/caption.py`.
