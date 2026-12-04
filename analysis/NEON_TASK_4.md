# Neon task 4: more effects and SFX (new reference), then the next Aspire clip `a3`

Run on Gemini 4 Neon, High. Claude renders. Do NOT touch a1 or a2 (their project files and renders).

User feedback on a2_d1: "it feels like it's missing effects and SFXs." The user gave a new reference that "uses effects and SFXs nicely": `footage/deagzzz/ref_fx.mp4` (1080×1440, 26.9 s).

## Part A: tear down the effects and SFX in ref_fx.mp4
1. Go through it frame by frame at full fps. List EVERY visual effect with its start time, end time and frames, what it looks like, and its intensity. Include:
   - flashes (color, layers)
   - zoom/punch/shake (amount and easing)
   - blur and whip transitions
   - RGB split or chromatic aberration
   - glitches, light leaks, flares, particles
   - speed ramps and freeze frames
   - overlays and stickers, emojis, arrows, circles
   - text animations
   - color changes (B&W, hue shift)
   - vignette, letterbox
2. List EVERY SFX with its timestamp. Separate the voice and music out with `htdemucs`, then run onset detection plus spectrograms.
   - Identify each sound and match it to the kit in `public/xs/sfx/deagzzz/` and `public/xs/sfx/`.
   - If it's missing, download the exact sound from a legitimate free source (myinstants, mixkit, pixabay, CC0 freesound) and verify the match by spectrogram correlation.
   - Also identify the music (shazamio). Never download music from YouTube.
3. Measure density, as effects per second and SFX per second, and compare it with a2_d1 (`out/xs/a2_d1.mp4`). Also measure:
   - which beats get an effect
   - how SFX line up with effects and cuts (offset in ms)
   - SFX loudness relative to the voice
4. Make side-by-side stills and short clips of ref_fx and a2_d1 at matching beats, in `out/deagzzz_fx/`.
5. Build every effect the kit is missing in `src/xs/XSF.tsx`, `src/xs/textStyle.tsx` and `tools/xs/build_xsf.py`. Add an `AUTO_FX` / `AUTO_SFX` "deagzzz density" option that places effects and SFX the way ref_fx does: punchline words, cuts, number reveals, laughs.
   - Keep the standing rules: no effect in the first second, and the voice stays clearly audible over SFX and music.
6. Write everything to `analysis/deagzzz/FX_TEARDOWN.md`: tables of effects and SFX with timestamps, the density numbers, and what was added. Update `ASSETS.md` with the new SFX sources and licenses.

## Part B: next clip, `a3`
- Use pick #3 from `analysis/aspire/PICKS.md`: "You need 40–50M subs for the YouTube CEO to call you" (34:21.95–34:43.20, no internal cuts needed).
- Write `tools/xs/projects/a3.py`, matching ref_fx's effect and SFX density, with effects and SFX on every beat that deserves one, not just 3–5. The campaign rules still apply:
  - The Aspire logo is clearly visible.
  - Music stays under the voice, and SFX never mask words.
  - Captions are word for word.
  - The hook and on-screen text are true.
  - Cuts are pinned in word gaps, with no shots under 0.5 s.
  - Pops go on the speaker's shot.
- Make the stub `src/xs/a3.json`, register a3 in `XSF.tsx`, build it, and check 6 stills. Do NOT render the full video.
- Commit (no push), then write `analysis/deagzzz/HANDOFF4.md` for Claude, including the density numbers for a3 vs ref_fx vs a2.
