# Neon task 5: SFX from myinstants.com only

Run on Gemini 4 Neon, High. The user's rule: **SFX must NOT be made, generated, synthesized or recreated. Every SFX must be a real file downloaded from https://www.myinstants.com.**

1. Audit every SFX the builder can use: everything in `public/xs/sfx/deagzzz/`, every SFX path in `tools/xs/build_xsf.py` (AUTO_SFX and auto-pairing), and `tools/xs/projects/a3.py`.
   - For each file, report its true origin.
   - If any file was made with ffmpeg, numpy or another synth (aevalsrc, anoisesrc, sine, etc.), say so explicitly.
2. For each sound role, find the closest real myinstants sound and download it into `public/xs/sfx/mi/<name>.mp3`, using the direct `https://www.myinstants.com/media/sounds/<file>.mp3` URL. The roles are:
   - sub drop, whoosh (fast and deep), swoosh, camera flash/shutter, ding, bell, chime/sparkle
   - pop/bubble, boing, typing tick, glitch/static, film burn/fire whoosh, impact/thud, vine boom
   - Where possible, prefer the exact myinstants sounds deagzzz and ref_fx use (`analysis/deagzzz/FX_TEARDOWN.md`). Verify the match by spectrogram correlation against those references.
3. Rewire `tools/xs/build_xsf.py` (AUTO_SFX 'deagzzz' and every auto-pair) and `tools/xs/projects/a3.py` to use only `public/xs/sfx/mi/` files.
   - Delete the non-myinstants files from `public/xs/sfx/deagzzz/`, or stop referencing them.
   - Add a guard in `build_xsf.py` that raises an error if any SFX path is outside `public/xs/sfx/mi/`.
4. Add every myinstants SFX to `tools/xs/get_assets.sh`, with the exact myinstants URL, so a fresh clone can fetch them.
5. Update `analysis/deagzzz/ASSETS.md`, and add the rule "SFX: myinstants.com only, never generated" to `analysis/VVER2_STYLE.md` and `analysis/DEAGZZZ_STYLE.md`.
6. Do NOT edit the a3 visual FX; Claude is changing those. Do NOT touch a1 or a2. Do not render.
7. Rebuild a3 (`python3 tools/xs/build_xsf.py tools/xs/projects/a3.py`), run `npx tsc --noEmit`, commit (no push), and write `analysis/deagzzz/HANDOFF5.md` listing every role, its myinstants URL, and its match score.
