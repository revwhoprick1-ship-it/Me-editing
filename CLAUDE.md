# VAULT — read this first, every session

This file loads into every session. It points to what the user has already trained. Check here before redoing anything.

## Text styles (trained, pixel-matched)
- **Spec, all 11 deagzzz styles with exact params:** `tools/textstyles/DEAGZZZ_TEXT_STYLES_PROMPT.md`. The user re-uploads this when it gets forgotten. DO NOT FORGET IT.
- **Per-style JSON (source of truth):** `tools/textstyles/deagzzz_*.json`.
- **Reference renderer (the pixel-matched one):** `tools/textstyles/render_text.py`.
  - Same-words training was done with this renderer: REF | REPLICA on the same frame.
- **Remotion port:** `src/textstyles/DeagzzzText.tsx`. It is only an approximation of render_text.py.
  - Never "tweak the look" there without a side-by-side still vs the ref.
- **Training log and pass bars:** `analysis/NEON_TASK_16.md`, `analysis/neon16/PROGRESS.txt`.
- **New styles from a new ref:** same method.
  1. Same words on the same frame.
  2. REF | REPLICA | diff.
  3. Iterate until it is pixel perfect.
  4. Send the stills.

## Edit styles
- House style: `analysis/DEAGZ_DEFAULT.md`, `analysis/DEAGZZZ_STYLE.md`.
- Gaming clips: `analysis/DEAGZ_GAMING.md`. It holds all the rules: split, hook, SFX, BGM, no AI tendencies, 1440x1920 30 fps.
- Pipeline: `tools/xs/build_xsf.py`, `tools/render_q.sh`, `src/xs/XSF.tsx`.

## Standing rules
- **Talk:** caveman mode (short replies). Times in PHT (UTC+8).
- **Workflow:** send stills + plan first, wait for the user, then render.
- **Repo is public:** never commit media, credentials or personal info.
  - The Whop key lives only in `~/.config/whop/api_key`.
- **Git:** push only to the session's `claude/...` branch.
