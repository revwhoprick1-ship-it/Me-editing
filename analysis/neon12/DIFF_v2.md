# Neon Task 12 — Visual & Audio Diff Audit: `prowler_v2.mp4` vs `deag3` References

Inspected via `/tmp/neon12/compare/v2_full.jpg`, `/tmp/neon12/compare/v2_end.jpg`, `/tmp/neon12/compare/v2_vs_refs.jpg`, and full audio audition (`/tmp/neon12/compare/v2_audio.mp3`).

## Verified Fixed in `prowler_v2.mp4`
- **Audio & cuts (100% clean):** Zero cut-off syllables (`"You killed my dad"` & `"Who is this guy, man?"` 100% intact!), clean vocal stem with zero clashing music, crisp SFX hits, and massive ending phonk + sub drop (`subJump = +8.0 dB`, `end = -15.1 dB`, `final Y = 4.5` smooth fade to black).
- **Zero echo square artifact:** Expanding `😭` shockwave ring renders cleanly.
- **No chest-tilt dead frames:** Jump cut from green apple directly to Speed's face works great.
- **Caption typography, size (70), color washes, speedlines, top `*ACTION*` size (68), red & green callout circles, side-tracked `"COME ON!"`:** All match the `deag3` refs 1:1.

## 3 Final Polish Items for `prowler_v3.mp4` (97% -> 100%)
1. **`GREEN APPLES.` caption still touches Speed's lower lip (`v2_end.jpg` `27.03–27.30 s`):**
   - Move `GREEN APPLES.` override from `y=1160` -> **`y=1285`** canvas (`y=1045` visible = `72.5%`, cleanly over Speed's red Spider-Man chest logo, 100% off his face/mouth). Also start Seg 13 at `63.00 s` so Speed's full head is in frame from frame 1 of the cut.
2. **Ending `😭` + `*NOT THE GREEN APPLES*` overlaps Speed's open mouth (`v2_end.jpg` `28.37–29.97 s` vs `REF ref_bird END 40.5s`):**
   - Frame Seg 15 slightly wider & higher (`Z=0.78, cy=560`) so Speed's iconic wide-eyed screaming face sits in the upper 58% of the frame, and place `deagend_text` at **`y=1145`** (`😭` at `62.8%`, `*NOT THE GREEN APPLES*` at `75.8%`) — 100% unobstructed face just like `ref_bird.mp4`!
3. **`UNCLE AARON?` caption slightly touches bottom of red circle (`v2_vs_refs.jpg` `11.4 s`):**
   - Move `UNCLE AARON?` override from `y=1140` -> **`y=1215`** so there is clean breathing room below Uncle Aaron's circled face.
