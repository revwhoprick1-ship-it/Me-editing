# Neon task 13: Prowler v5+ (fix user feedback on prowler_v4). You do the work; Claude checks.

Start from `tools/xs/projects/prowler.py` (v4), `analysis/neon12/STYLE.md`, `PROOF_v4.md`. Refs: `footage/deag3/`, `footage/deagzzz2/`.
Output `out/xs/prowler_v5.mp4`, v6, ... Progress lines -> `analysis/neon13/PROGRESS.txt` (append, UTC). Diffs -> `analysis/neon13/DIFF_vN.md`.

## USER RULES — HARD, NEVER CHANGE OR "IMPROVE" THESE
1. Main CC = `GRADE = 'clearfast'` (the fast CLEAR CC, the small-network copy of the user's AE CC; see `tools/xs/projects/tjr1.py`, `a23.py`).
   Do NOT use a custom ffmpeg curves/eq grade. (Ending keeps its `deagend` CC.)
2. Black flash over the ENTIRE video: `dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75)` (as in tjr1.py / a18.py), whole length incl. ending.
3. Video 3:4 (1080x1440). No white bar / hook-bar text box.
4. BG music LOUDER than v4 (v4 rel_db=-10 was too quiet). Measure the refs' BGM-vs-voice level and match it; it must be clearly audible (start ~ -4 to -6 dB vs voice).
5. Music: the user asks "why did the music change?" Use the SAME kind of song deagzzz uses and keep ONE song through the whole edit
   (no switching tracks). Identify what the refs use (funk/phonk; our library: `public/resources/EDITING RESOURCES/BGSONGS/`,
   e.g. `FUNK ABNORMAL (Slowed) - DJ V12.mp3`). Copy how deagzzz handles music, incl. the ending drop (`end_phonk_drop.mp3`).
6. TEXT: EVERY text type (captions, `*ASTERISK*` action texts, ending text) MUST use the vipfx text presets
   (`vipfx_text_colorchange` + `poori_text_shine` for captions as in `tools/xs/projects/tjr6.py`; action texts with
   `preset='vipfx_text_realization' | 'vipfx_text_money' | 'vipfx_text_scale' | 'vipfx_text_stroke' | 'vipfx_text_popup' | 'vipfx_text_texture'`, `anim='vipfx'`).
   No plain text (v4 used se_text1 / anim='type' = plain: WRONG). Pick which preset per text by matching the look in the refs.
7. Text placement like deagzzz: texts sit in the MIDDLE of the screen. Sometimes he makes a text FOLLOW a person: then its position AND size
   are tracked to that person (moves with the head, scales with face size). Measure in the refs when he does this vs when fixed centre;
   do the same (CAP_TRACK='deagzzz' / follow=True exist; extend XSF.tsx if size-tracking is missing).
8. ENDING must SHAKE (v4 ending freeze looked static). Copy the ref endings exactly (shake, CC, flash, zoom, emoji, text, sound, fade).
   Verify by frame-diff that the ending frames actually move.
9. Do not add anything not in the refs. Never cut off words. Never frame empty space. Tracking flawless.

## Loop
Build -> render (pub_slim + bundle + `/tmp/claude-0/run_x_fast.sh prowler prowler_vN`) -> compare beat-by-beat vs >=4 refs ->
write DIFF_vN.md and a rule-check table (rules 1-9: PASS/FAIL with proof) -> fix -> repeat.
Save a still sheet of the latest render to `/tmp/neon12/still.jpg`.
Only when all 9 rules PASS and no style difference remains: write `analysis/neon13/DONE` with the final file name.
Never commit media/credentials. Do not git push.
