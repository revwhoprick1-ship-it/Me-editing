# NEON TASK 20 — tjr13: new TJR clip, deagzzz style (agy edits, Claude reviews)

Follow ALL rules in `analysis/NEON_TASK_17.md` (pass bar), `analysis/DEAGZZZ_STYLE.md` (incl. new rules at the bottom) and `analysis/neon19/UNIQUE_MOMENTS.md`.
Copy structure from `tools/xs/projects/tjr12.py` (latest approved).

## Do
1. Pick clip: `footage/miami/miami1080.mp4` (+ `miami.words.json`) or the Vegas vlog. TJR = main character.
   NOT used ranges: Miami 221–260, 1369–1400, 1918–1963, 2296–2460, 2475+, 2611+; Vegas 585–637, 653, 933, 1270, tjr4/5 ranges.
   Write 3 candidates + choice in `analysis/neon20/PICK.md`.
2. Hook = first word is TJR's strong line. No interviewer question first, no "yeah so", no dead air.
3. Song: pick one from `public/music/` that fits the mood (not blue). Chorus/drop first sung word (or beat drop) starts on the ending's first frame. Check timing with spectrogram/whisper words.
   `rel_db=-3.5`, `DUCK=False`, ending boost 1.5 dB. Song heard the whole video.
4. Subs: `CAP_Y` about 1000–1060 (middle). Only deagzzz_* styles. Asterisks only silent actions / verdict, stay ~2.4 s.
5. ONE unique moment, NOT the same as tjr11 (count+objglow) or tjr12 (name tag+snapshot). Pick from the catalogue chooser. Write `UNIQUE = '...'`.
6. Do not edit `src/xs/XSF.tsx` or `tools/xs/build_xsf.py` except registering tjr13 in XSF.tsx.
7. Build + render: `bash /tmp/neon15/render_hq.sh tjr13 tjr13_v1` (see NEON_TASK_17 build steps). Contact sheet at 0.5 s steps; fix blur / cut heads.
8. Write `analysis/neon20/DONE.md` (render path, contact sheet path, #TJR caption). Never commit media. Print DONE in the terminal when finished.
