# Neon task 2: deagzzzshorts deep pass (every detail) + Aspire/IShowSpeed clip pick

Run on Gemini 4 Neon, High. You do the analysis, asset sourcing and code. Claude does the final renders.

## Part A: deep style analysis, EVERY detail
The first pass (`analysis/DEAGZZZ_STYLE.md`) missed things. The user says:

1. **Moving white shine inside the text.** The text in the reference videos has white light streaks or glints moving INSIDE the letters. You removed `shine` in pass 1; that was wrong.
   - Find it frame by frame in the shorts at full fps, not 2 fps. Use crops zoomed 3–4x on the text.
   - Check what the tutorial says and shows about it: plugin name, settings, direction, speed, width, angle, opacity, how often it repeats.
   - Re-implement it to match exactly.
2. **Fonts.** deagzzz uses more than one font.
   - Identify every font: captions, title hook, action text, labels, numbers. Compare letterforms such as R, G, S, Q, W, digits and $ against candidates; WhatTheFont-style reasoning on zoomed crops.
   - Check the tutorial's Character panel frames for font names.
   - Download each font from a legitimate free source (dafont, Google Fonts, fontshare, the designer's site) into `public/fonts/<name>/`, and wire them into `textStyle.tsx`.
   - Note each font's license in the spec.
3. **Color correction and filters.**
   - Every effect, LUT and adjustment the tutorial shows or says: Lumetri, curves, saturation, sharpen, Topaz, grain, vignette, glow, plus their values.
   - Measure the shorts' grade: histogram, saturation, contrast and black level compared with a neutral source frame.
   - Update the `GRADE = 'deagzzz'` preset to match.
4. **SFX.** Find every SFX in all the shorts, with timestamps.
   - Use `demucs` to strip the voice and music, then listen with an onset list and spectrograms.
   - Identify each sound (whoosh, camera flash, vine boom, riser, glitch, ding, etc.) and download the EXACT matching sound from its public free source (myinstants, mixkit, pixabay, freesound CC0) into `public/xs/sfx/deagzzz/`.
   - Verify each match by cross-correlation or spectrogram comparison against the short's audio. Write the match score in the spec.
5. **Background music.**
   - Identify each short's song with `shazamio` on demucs's no-vocals stem.
   - Record the song name, the section used, speed (slowed?), and loudness relative to the voice (LUFS difference).
   - Do not download music from YouTube. If a song isn't in `public/resources/EDITING RESOURCES/BGSONGS/`, list it in `analysis/deagzzz/NEED_FILES.md` for the user.
6. **Overlays and effects.** Find every overlay (light leaks, flares, film burns, particles, emojis, stickers, arrows, glitches, shakes, zoom styles, transitions, blur types, motion blur) and every motion detail (easing, overshoot, durations in frames).
   - Download exact free overlays where they exist (mixkit, pixabay CC0); otherwise rebuild them in Remotion.
7. **Small details**, for example:
   - caption line breaks, words per caption, ALL CAPS vs mixed
   - punctuation, emoji use, letter spacing changes
   - text entrance and exit, text position changes per shot
   - progress bars, borders, vignettes, black bars, zoom on punchlines
   - freeze-frame look, speed ramps

**Videos:**
- Re-use `footage/deagzzz/tutorial.mp4` and `short1–3.mp4`.
- Also pick 4 DIFFERENT popular @deagzzzshorts videos (not the 3 already used). You can list the channel with `yt-dlp --flat-playlist`.
- YouTube blocks downloads here: no proxies, cookies or bypasses. Write their exact URLs into `analysis/deagzzz/NEED_FILES.md` (section "Pass 2") and keep working on the files you already have. When `footage/deagzzz/short4–7.mp4` appear, analyze them too.

**Deliverables:**
- Update `analysis/DEAGZZZ_STYLE.md`. Every claim cites frame files and timestamps.
- Add `analysis/deagzzz/ASSETS.md`: every SFX, font, overlay and song, with its source URL, license, match evidence, and local path.
- Change `textStyle.tsx` / `XSF.tsx` / `build_xsf.py` to match.
- Verify with `npx tsc --noEmit`, plus stills side by side with reference frames, saved to `out/deagzzz_verify2/`.

## Part B: pick the best clip for the Aspire campaign
Campaign: Aspire with Emma Grede, IShowSpeed episode.
- **Wanted:** hooks, curiosity, funny or relatable moments, surprising opinions, money or career lessons, and soundbites that stand alone.
- **Not allowed:** rage bait, exaggerated hooks, made-up facts, NSFW, or controversy.
- **Required:** the Aspire logo watermark must be clearly visible. Music must never drown the voice.
- **Footage:** Claude will put the episode in `footage/aspire/`. Use only that footage. Wait for it to appear if it isn't there yet.

Steps:
1. Transcribe the episode (`tools/transcribe.py`, medium.en) and find loudness and laughter spikes.
2. Rank the top 5 candidate clips (20–35 s each) by virality: hook strength in the first 2 s, payoff, standalone, shareable, Speed's energy.
3. Write `analysis/aspire/PICKS.md` with this for each pick:
   - start and end source timestamps
   - the transcript
   - a text hook (casual, not AI-sounding, true)
   - hook, buildup and payoff
   - suggested effects using the deagzzz kit
   - why it will go viral
4. Write a ready project file for pick #1, `tools/xs/projects/a1.py` (template `c2.py`), with exact `aud` pins in word gaps and the logo overlay. Do not render; Claude renders.

## Rules
Commit to the current branch when done, without pushing. Never commit secrets or media. When finished, write `analysis/deagzzz/HANDOFF2.md` for Claude.
