# Neon Task 12 — Visual & Audio Diff Audit: `prowler_v3.mp4` vs `deag3` References

Inspected via `/tmp/neon12/compare/v3_end.jpg`, `/tmp/neon12/compare/v3_vs_refs.jpg`, and `/tmp/neon12/still.jpg`.

## Final Verification — ZERO Style Differences Remaining
1. **Framing & Tracking:** Flawless across all 18 clips (`30.30 s`, `1080×1440` 3:4, 30 fps). Zero empty frames, zero stream chat/UI (`x >= 1600`), zero bottom YouTube badge (`y >= 1020`), clean headroom, clean jump cut from green apple reveal straight to Speed's deadpan face.
2. **Captions & `*ASTERISK*` Text:** Clean upright `LEMON MILK Bold` (`se_text1`, `size=70`), cumulative word reveal, color-coded keywords, cyan `"QUOTES"` with side-tracking for 2nd speaker, crimson + white stroke (`se_text4`) on `"UNCLE AARON!!"`, Bold Italic top-center typewriter `*UNMASKS HIM*` and `*WAIT WHAT IS THAT*` (`y=10%`), `UNCLE AARON?` cleanly below red callout circle (`y=1215`), `GREEN APPLES.` cleanly below chin on Spider-Man chest (`y=1285`) and cleared before scream. Zero `BarHook` / white top bars.
3. **FX & Transitions (`~1.1 FX/sec`):** Matches `deag3` palette 1:1 — colour washes (red/green/magenta), 1-frame white flashes, floating red `???` alert, red & green glowing callout circles, B&W reaction dip (`"How?"`), anime white radial `speedlines` + shake on final scream. Zero unreferenced optical pack flares.
4. **Audio & SFX:** Clean HTDemucs vocal stem (zero cut-off words, zero clashing background music), continuous upbeat instrumental BGM (`joyful-chess-slowed.mp3`, `rel_db=-10 dB`, `DUCK=True`) cutting `100 ms` before ending, calibrated kit SFX (`vine_boom`, `awkward_anime`, `bell`, `camera_shutter`, `camera_flash`, `typing_se`, `whoosh_fast`, `sub_drop`, `end_phonk_drop`), ending drop `+8.0 dB` sub-bass jump.
5. **Ending (`2.25 s`, `28.08–30.33 s`):** 10% ultra slow-mo on Speed's peak wide-eyed tongue-out scream face (`Z=0.78, cy=560`) + kept `deagend` sepia-bronze CC, vignette, 1-frame `#FEFEF3` flash, `S_Flicker`, `S_Shake`, `+4.2%/s` zoom-in, fading `snow.mp4`, `😭` (with clean echo ring) + red `*NOT THE GREEN APPLES*` (`y=1145`), and smooth `0.75 s` fade to black (`endY=9.5`).

**Verdict: COMPLETE STYLE CLONE — DONE.**
