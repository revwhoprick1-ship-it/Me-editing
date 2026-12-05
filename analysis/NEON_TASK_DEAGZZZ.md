# Task for Neon: replicate the deagzzzshorts editing style in VVER2

You do the analysis and code. Claude does the final rendering and test edits, so don't render full videos. A few stills or a short 3–5 s test render to check your work is fine.

## Inputs
- Tutorial: https://www.youtube.com/watch?v=rKJALimK9mo. It's a guide to replicating the deagzzzshorts style. It uses editing software (CapCut/Premiere/AE style), so imitate each technique in our Remotion + Python system as closely as you can.
- Channel: https://www.youtube.com/@deagzzzshorts. Pick 3 of the most popular shorts.
- Current system: `analysis/VVER2_STYLE.md`, `tools/xs/build_xsf.py`, `src/xs/XSF.tsx`, `src/xs/textStyle.tsx`, `tools/xs/projects/c1.py`. VVER2 is an incomplete and inconsistent copy of deagzzzshorts. Your job is to fix that.

## Rules
1. **Really follow the tutorial, not just its transcript.** Watch the video frames. Extract frames (for example 2 fps with ffmpeg) at every step the tutorial shows, and look at them. For each technique, write down exactly what the tutorial does on screen: effect name, settings and values shown, keyframes, timing, font, colors, stroke/glow/shadow values, caption position, words per caption, animation curves, transitions, zoom/shake amounts, SFX placement, music level. A summary of the narration alone is a failure.
2. Do the same frame-level analysis on the 3 deagzzzshorts shorts: measure caption size/position/colors from frames, cut rate (shots per second), zoom/punch timing, overlays, and the hook text style.
3. **Downloads:** if YouTube refuses with "Sign in to confirm you're not a bot", do NOT use proxies, cookies, or any bypass. Stop, write the list of exact URLs you need into `analysis/deagzzz/NEED_FILES.md`, and tell me. The user will upload them to Google Drive. Put any videos you get in `footage/deagzzz/` (it's gitignored).
4. Write `analysis/DEAGZZZ_STYLE.md`: a technique-by-technique spec, with a timestamp and frame filename for each claim. Then list every gap: "VVER2 does X, deagzzz does Y".
5. Fix the gaps in `src/xs/XSF.tsx`, `src/xs/textStyle.tsx`, and `tools/xs/build_xsf.py`, plus any new fx kinds. Keep the existing project files building.
6. Keep these standing preferences unless the tutorial clearly contradicts them (if it does, note the conflict in the spec):
   - no effect in the first second
   - title hook on top, captions at the bottom
   - text inside the frame
   - no cut-off speech
   - lip sync
   - no stray clips
   - no end card, so the clip loops
   - few SFX
   - music not funk and not too loud
   - decent 1080p
7. Verify: `npx tsc --noEmit` passes, `python3 tools/xs/build_xsf.py tools/xs/projects/c1.py` runs, and `npx remotion still` frames of XS-c1 look right. Compare them side by side with the deagzzz frames.
8. Don't commit secrets. Commit your changes on the current branch, but don't push.
9. When done, write `analysis/deagzzz/HANDOFF.md` for Claude: what changed, how to use the new fx in a project file, and what to check in the CoCo test edit.

CoCo brief (Claude will make the test edit): https://docs.google.com/document/d/1b8Y0IhlJqFQN5U90zD6e-x6HaMatyFvu2IA43X4FhqQ/edit?tab=t.0
