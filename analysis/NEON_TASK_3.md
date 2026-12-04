# Neon task 3: replica audit of a1_d1 against deagzzz, apply the gaps, then prep the next Aspire clip

Run on Gemini 4 Neon, High. Claude renders. You analyze, write code, and write project files.

## Part A: side-by-side replica audit
1. Make side-by-side comparison videos and stills of `out/xs/a1_d1.mp4` (our render) next to the deagzzz shorts. Use `footage/deagzzz/short1.mp4` through `short7.mp4`; the Speed and podcast-style ones (short1, short5, short6) matter most.
   - Use `ffmpeg hstack`, with both sides scaled to the same height.
   - Write them to `out/deagzzz_audit/`.
   - Compare at full fps on matching beats: the opening second, a caption-heavy moment, a punchline flash, an action pop, a B-roll cut, and the end/loop.
2. Score every dimension from 0 to 10, with frame evidence:
   - caption font, size, position, and words per line
   - caption colors and the emphasis-word logic
   - shine inside the text (is it visible at all, and how fast)
   - glow, shadow, and stroke
   - title hook look
   - action/pop text
   - grade (contrast, saturation, sharpness, black level)
   - cut rate and shot length
   - zooms, punch-ins, and camera motion
   - transitions and flashes
   - overlays (light leaks, flares)
   - SFX choice, density, and loudness
   - music choice and level
   - pacing, the hook in the first 2 s, and how cleanly it loops
3. For every dimension under 9/10: say exactly what's different, then FIX it in the kit (`src/xs/textStyle.tsx`, `src/xs/XSF.tsx`, `tools/xs/build_xsf.py`).
   - Also apply anything from `analysis/DEAGZZZ_STYLE.md` that a1 did not use.
   - Do not edit `tools/xs/projects/a1.py`, and do not re-edit a1.
4. Verify with `npx tsc --noEmit`, then make new side-by-side stills of the fixed kit against the references, using a quick still render of `XS-a1` (stills only, no full render).
5. Write the scores before and after, plus the fixes, to `analysis/deagzzz/AUDIT_A1.md`.

## Part B: next Aspire clip, `a2`
- Use the next best pick from `analysis/aspire/PICKS.md` (pick #2, "6 figures at 15", unless your audit says another pick is stronger; explain why).
- Write `tools/xs/projects/a2.py` using the fixed kit and everything learned in the audit. The campaign rules still apply:
  - The Aspire logo is clearly visible.
  - Music stays under the voice.
  - Captions stay word-for-word. Never insert or change words, except spelling fixes for numbers.
  - On-screen text and the hook are true, with no exaggeration.
  - Every cut is pinned in a word gap.
  - No stray shots under 0.5 s.
  - Action/pop text sits on the shot of the person who says the line.
- Create the stub `src/xs/a2.json`, register `a2` in `src/xs/XSF.tsx`, and run `python3 tools/xs/build_xsf.py tools/xs/projects/a2.py`. Check 6 stills. Do NOT render the full video; Claude renders it.
- Commit when done (no push), and write `analysis/deagzzz/HANDOFF3.md` for Claude.
