# deagzzzshorts Deep Pass 2 + Aspire Clip Pick — Progress Notes

## Status Summary (Resumed Session)
- **Existing Pass 1 + killed-session artifacts found:**
  - `footage/deagzzz/tutorial.mp4`, `short1.mp4`–`short7.mp4` all present!
  - `footage/deagzzz/deep/` has kymographs (`kymo_*.png`), shine strips (`shine_*.png`, `dark_*.png`), font crops & matches (`font_*.png`), and overlay frames (`overlays/`).
  - `footage/deagzzz/sep/htdemucs/short{1,2,3}_48k/` and `shazam_clips/` present for shorts 1–3.
  - `public/fonts/rubik/` and `public/xs/sfx/deagzzz/` (12 SFX files) already downloaded.
  - `footage/aspire/ep.mp4` (1920×1080, 23.976 fps, 59:46.54) and `footage/aspire/logo/aspire{1,2}.png` present. Previous transcription died at ~566 s without writing JSON.

## Checklist
- [ ] **Prep:** Transcribe `footage/aspire/ep.mp4` (`medium.en`, chunked checkpointed) + energy/laughter spike analysis.
- [ ] **Prep:** Extract 48k WAV, 2fps frames, contact sheets, cuts, transcripts, and `htdemucs` stems for `short4`–`short7`.
- [ ] **A1 (Moving White Shine):** Inspect kymographs/shine strips + tutorial panels + shorts 4–7; measure exact speed, width, angle, opacity, period, blend mode, and AE plugin/effect.
- [ ] **A2 (Fonts):** Inspect font match crops + tutorial Character panels + shorts 4–7; verify every font, license, download into `public/fonts/<name>/`, wire into `textStyle.tsx`.
- [ ] **A3 (Color Correction & Filters):** Measure histograms/saturation/contrast/black level across shorts 1–7 + tutorial adjustment layers; refine `GRADE = 'deagzzz'`.
- [ ] **A4 (SFX):** Run onset/spectrogram analysis on demucs stems for shorts 1–7; verify cross-correlation/spectrogram match scores for every SFX in `public/xs/sfx/deagzzz/`; download any missing exact SFX.
- [ ] **A5 (Background Music):** Run `shazamio` on demucs `no_vocals` stems for shorts 1–7; record song name, section, speed/slowed, LUFS diff vs voice; update `NEED_FILES.md` for missing songs.
- [ ] **A6 (Overlays & Effects):** Audit overlays, flares, light leaks, particles, glitches, shakes, zooms, transitions, easing/durations in frames across tutorial + shorts 1–7; download CC0/free overlays or rebuild in Remotion.
- [ ] **A7 (Small Details):** Line breaks, words/cap, case, punctuation, emojis, letter spacing, entrances/exits, position changes, borders/vignettes, zoom on punchlines, freeze/speed ramps across all 7 shorts.
- [ ] **Code + Verification:** Update `textStyle.tsx`, `XSF.tsx`, `build_xsf.py`; run `npx tsc --noEmit`; render side-by-side verification stills to `out/deagzzz_verify2/`.
- [ ] **Docs:** Update `analysis/DEAGZZZ_STYLE.md`, write `analysis/deagzzz/ASSETS.md`, update `analysis/deagzzz/NEED_FILES.md`.
- [ ] **Part B (Aspire):** Rank top 5 candidate clips (20–35 s), write `analysis/aspire/PICKS.md`, write `tools/xs/projects/a1.py` with exact `aud` pins in word gaps + Aspire logo overlay.
- [ ] **Finish:** Git commit (no push, no media/secrets) and write `analysis/deagzzz/HANDOFF2.md`.
