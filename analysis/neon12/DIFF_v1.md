# Neon Task 12 — Visual & Audio Diff Audit: `prowler_v1.mp4` vs `deag3` References

Inspected via `/tmp/neon12/compare/v1_full.jpg`, `/tmp/neon12/compare/v1_end.jpg`, `/tmp/neon12/compare/v1_vs_refs.jpg`, and full audio audition (`/tmp/neon12/compare/v1_audio.mp3`).

## Issues Found in `prowler_v1.mp4` (Must Fix for `v2`)

1. **Cut-off word on Seg 4 (`"Who is this guy, man?"`) & slightly tight start on Seg 0 (`"You"`):**
   - `seg 4` started at `15.10 s`, clipping `"Who"` (we heard `"is this guy, man?"`). Fix: start `seg 4` at `14.40 s` (and update `"Who"` timestamp in `prowler.words.json`).
   - `seg 0` started at `0.85 s`, slightly tight on `"Y"` of `"You"`. Fix: start `seg 0` at `0.72 s`.
2. **Orphan word `"MAN?"` split from `"WHO IS THIS GUY"`:**
   - `MAX_WORDS = 4` caused `"MAN?"` to become a lonely 1-word caption. Fix: set `MAX_WORDS = 5` so `WHO IS THIS / GUY, MAN?` stays balanced on 2 lines.
3. **Top-edge head clipping on Seg 0 (`0.0–0.8 s`), Seg 2 (`2.3–3.1 s`), Seg 4 (`5.3–6.1 s`), and awkward 0.4 s chest-tilt at `26.07 s`:**
   - `cy` was slightly too low on those 3 wide shots, pushing Speed's head near the top border. Fix: raise framing (`cy=420–435`, `Z=0.76–0.78`) so Speed's full head has clean headroom + `???` floats clearly above his forehead (matching `npc.mp4` `26.4 s`).
   - At `src 62.45–62.95 s`, the camera tilts from the green apple up across Speed's chest before reaching his face. Fix: split Seg 12 cleanly at `62.40 s` -> jump cut to `62.95 s` (straight from green apple close-up to Speed's deadpan face!).
4. **`GREEN APPLES.` caption covered Speed's mouth & lingered through his `"AAAAAHHH!!"` scream (`26.77–27.57 s`):**
   - Fix: place `GREEN APPLES.` lower at `y = 1150` canvas (`63%` visible, cleanly below his chin on his Spider-Man chest), AND end the caption right at `63.92 s` (add silent/non-caption scream tail or `nocaps` on the `63.95–64.60 s` scream beat) so his wild screaming face is 100% unobstructed before the ending flash (exact match to `ref_leaked` `20.45–20.61 s`).
5. **Ending emoji (`😭`) & `*NOT THE GREEN APPLES*` sat over Speed's nose/mouth + tiny blur-box artifact on echo (`28.10 s`):**
   - Because Speed's face is a giant solo close-up at the ending (like Prime Kaká in `ref_bird.mp4`), move `deagend_text` down to `y = 1090` canvas (`59%` visible for emoji, `72%` visible for `*NOT THE GREEN APPLES*`, exact match to `ref_bird` `59.6% / 73.0%`) so Speed's iconic wide-eyed face stays clearly visible!
   - Remove `blur(...)` from the expanding echo `<img>` in `DeagEndText` so there is zero rectangular edge box at `28.10 s`.
6. **Caption & top `*ACTION*` size slightly smaller than refs (`v1_vs_refs.jpg` Rows 1 & 2):**
   - Bump `CAP_STYLE` `size: 66 -> 70`, top `*ACTION*` `size: 62 -> 68`.
7. **Caption overlapping Uncle Aaron red circle (`10.6 s`) & overly opaque green flash at `15.33 s`:**
   - Move `UNCLE AARON?` caption to `y = 1140` canvas so it sits cleanly below Uncle Aaron's circled face.
   - Replace the harsh `kind='flash'` at `seg 9 at=0.95` (`15.33 s`) with a softer `kind='wash'` (`intensity=0.45, dur=0.30`).
8. **Ending audio drop punch (`subJump = +4.2 dB`, `end = -16.7 dB` vs ref `+9 to +19 dB` sub jump):**
   - Lower BGM slightly (`rel_db = -10.0` instead of `-8.5`) so voice sits cleaner, and layer `end_phonk_drop.mp3` (`vol=1.15`) + `sub_drop.mp3` (`vol=0.70`) at the ending for true deagzzz bass-drop punch!
