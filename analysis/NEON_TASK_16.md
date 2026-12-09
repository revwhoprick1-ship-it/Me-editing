# Neon task 16: pixel-perfect replicas of the deagzzz text styles + reusable style files

You do the work. Claude checks.
- Progress: `analysis/neon16/PROGRESS.txt` (append, UTC).
- When finished: `analysis/neon16/DONE`.
- Never commit media, credentials or personal details. Do not git push.

## Targets
- `/tmp/neon16/target_styles.jpg`: 11 styles, one per tile. Grid is 2 columns, tiles 540x127, scaled from 1440x1920 refs.
- Source frames are in `footage/deag3/npc*.mp4` and `footage/deag3/limes*.mp4`. Use the full-res frames, not the jpg.
  - Find the exact frames with `/tmp/claude-0/tx/band.py` logic. Bands: (110,430), (800,1140), (1140,1460).
- Some styles have **moving textures** (shine/gradient sweeps, animated fills, glow pulse). Check frame by frame (every frame, not every 1/3 s) and copy the motion too.
- Font: Lemon Milk (find it in the repo / resources). Check weight, italic/skew, letter spacing, stroke, glow radius and colour, drop shadow, gradient, texture.
- Presets that may already match: `out/xs/text_presets/TEXT_STYLE_GUIDE.md`, the vipfx XML in `footage/packs/`, `footage/packs/speededits/text_anim.xml`, and `src/xs/XSF.tsx`.

## Steps
1. For each style: measure from the ref frame, then make a replica with the text **"GAYLORD JORHO"**.
   - Keep the same colour logic: a two-colour style keeps its accent on one word, and so on.
2. Render each replica on the same background crop as the ref, at the same size and position.
3. Compare the ref text with the replica text on that background:
   - side by side
   - a diff heat map
   - edge/colour metrics
4. Fix every difference and repeat. **Do not stop until each style matches pixel-perfect**: same font, stroke, glow, colours, gradient, texture and motion. Only the letters differ.
5. For moving styles, also compare a frame strip over the animation.

## Deliver
- **Reusable style files, usable anywhere:** `tools/textstyles/`.
  - One file per style, `deagzzz_<name>.json`. Each holds every parameter: font file, size, tracking, skew, fill/gradient stops, stroke, glow layers, shadow, texture + motion keyframes, entry animation.
  - Plus `tools/textstyles/render_text.py`: a renderer CLI that renders any text with any style.
    - `--style --text --out png|mov(alpha) --w --h --dur`
    - Must output transparent PNG and transparent video (ProRes 4444 / webm alpha).
  - Plus a Remotion component `src/textstyles/DeagzzzText.tsx` that reads the same JSON.
  - Plus `tools/textstyles/README.md`: a table with style name, what deagzzz uses it for (caption / accent word / *asterisk* realization / ending) and the usage command.
- Stills, saved to `/tmp/neon16/` (not git):
  - `/tmp/neon16/compare.jpg`: rows of REF | REPLICA "GAYLORD JORHO", for all 11 styles.
  - `/tmp/neon16/replicas.jpg`: all replicas only.
  - Strips for the moving styles.
- Write `analysis/neon16/DONE` only when every style passes.

## Claude review of iter2 (fix all of these)
- Letter spacing too wide in most styles. Match the ref tracking.
- Cyan style: the ref is ITALIC/skewed; the replica is upright.
- Glow and outer bloom are weaker than the refs, especially green/red split, red aura and yellow shine.
- Background cleaning leaves smeared white/blurred blocks where the old text was (rows 4, 5, 7). Use a clean frame from a moment without text, or a better inpaint.
- Aura crimson: the ref has a darker red bevel/outline and a heavier shadow.

## USER SUGGESTION (do this now)
We already have text presets that look similar. Start each style from the closest existing preset and tweak it until it is pixel perfect; take its layers, glow, stroke, shine and animation. Presets to check:
- `out/xs/text_presets/`, including TEXT_STYLE_GUIDE.md
- `out/xs/presets_used/`
- the vipfx XML (`vipfx_text_*`) in `footage/packs/`
- SE_3 / SE_4 and `footage/packs/speededits/text_anim.xml`
- the presets in `src/xs/XSF.tsx`

Write in each style JSON which preset it was based on (`"base_preset"`).

## Claude review of iter3 (it got WORSE; fix)
- The glow is now overblown and the letter fill is washed out and blurry. The refs have a crisp, solid fill with a sharp edge, and the glow sits only outside the letters. Keep the iter2 sharpness and raise only the outer glow.
- Green/red split and white/yellow accent: the fill is lost and the letters look like neon outlines. Make the fill solid.
- Lime JORHO (style 7): the fill is too faint. The ref is solid bright lime with a darker green bottom gradient.
- Measure per style: fill-colour MAE inside the letter mask, and glow profile vs distance from the edge. Report both in PROGRESS.

## Claude review of iter4 (much better; keep it)
- Row 7, lime JORHO: the fill is still too faint/transparent. Make it solid lime like "GREEN APPLES".
- Row 9, money lime: the replica is yellow-green; the ref is purer green. Match the hue.
- Row 3, split: the red half in the ref is slightly orange-red with a soft glow. Close; check the hue.
- Then do the motion check (shine sweeps, typewriter, flicker) and write the strips.

## Claude: DONE REJECTED (07:33Z)
- compare.jpg is unchanged from iter4. Your own metrics FAIL:
  - S07: fill MAE 66.7. JORHO is still faint/see-through.
  - S06: fill MAE 50. The yellow word measures white.
  - S02: fill MAE 32. Pink too bright.
  - S05: fill MAE 16.
  - S09: money is still yellow-green.
- Pass bar for every style: fill_med_MAE <= 8 AND glow d4/d10 MAE <= 12. Regenerate compare.jpg after each fix.
- Write DONE only when all 11 pass, and print the table.

## USER FEEDBACK (08:10Z): NOT EXACT. REDO. Phase 2, same words.
1. **Same words first.** Render each style with the ref's EXACT words: "WHO ARE YOU?", "YOU HAVE LAST NAME", "RONALDO", "SO YOU MUST BE / ITALIAN RIGHT?", "WHAT ARE THEY FILMING", "WHY THEY FILMING?", "WAIT IS HE SELLING / GREEN APPLES?", "*GRANDPA GOT AURA*", "*GIVES MONEY*", "*CHECKING*", "*SCAMMED HIMSELF*".
   - Same position and size, overlaid on the SAME ref frame with the text removed. Then compare pixel by pixel. With the same letters, any diff is a style error.
2. **Shadows:** copy the exact drop shadow of each style: direction/offset, blur, colour, opacity, and any second shadow layer. Measure from the diff below and right of the letters.
3. **Outline:** copy the exact stroke: width, colour, inner/outer/centre, any second stroke, any gradient or bevel on the stroke. Zoom 4x on single letters (e.g. the "W", "O", "?") and compare edge profiles across the stroke.
4. **Shine/texture motion is NOT just left to right.** Examine every frame of each moving style at full res. Then copy the motion exactly, frame by frame. For each, find:
   - the direction/angle and whether it changes
   - its shape (band / radial / diagonal / sparkle / multiple bands)
   - speed, start/end timing and loop
   - blend mode and colour
   - whether it moves per letter
5. Deliverables:
   - `/tmp/neon16/same_words.jpg`: REF | REPLICA | 4x zoom diff, per style.
   - `/tmp/neon16/zoom_letters.jpg`: 4x zoom crops of the ref vs the replica letters.
   - `/tmp/neon16/motion_<style>.jpg`: every-frame strips, ref above and replica below.
6. **Pass bar:**
   - Per style, on the same words: mean abs diff in the text region (text bbox + 40 px) <= 4/255.
   - The 4x zoom shows no visible difference in stroke or shadow.
   - Motion strips match frame for frame.
7. Then re-render "GAYLORD JORHO" with the final params → `compare.jpg`.
8. Write DONE only when all of the above pass.

## Claude note (09:47Z)
- In calibrate_all11, S05 cyan diverged (12.47 → 28.00; core 64.5). Keep the best-so-far params per style; never accept a worse result. Re-run S05 from its pre-calibration params, with tighter bounds on skew/fill.
- The remaining error is mostly at the EDGE (13–20) → stroke width, softness and anti-aliasing. Fit the stroke profile on the 4x zoom crops.

## Claude note (10:40Z): tuning has plateaued (gains ~0.01). Change approach.
- Even background with no text ("far") differs by 4–8, so MAE ≤ 4 against the real frame is limited by the background and compression, not the style. For the pass check, also measure on a background-only control: MAE(text region) minus MAE(far region) ≤ 4.
- The edge error comes from the ref's video softness. Add an optional `"finish": {"edge_soften_px", "chroma_bleed"}` to each style and fit it, then re-measure.
- Visible gaps still left (4x zoom):
  - S11: the ref fill is a white core → yellow edge gradient.
  - S09: the ref has a darker green inner rim.
  - S08: the bevel is lighter on the top-left of the letters.
  - S07: the lime G has a dark green bottom gradient.
- Then go on to step 6: the motion strips. The shine is NOT just left → right; measure it per frame.

## Claude (11:12Z): took over during agy's quota break
- Measured the ref texture motion after stabilising each frame to the previous one (ECC affine), inside the letter mask. Texture flow is about 0 px/frame: the "shine" EVOLVES IN PLACE (fractal-noise evolution). It is NOT a sweep.
- Per-frame change in the ref vs ours before the fix:
  - S07 2.0 vs 0
  - S08 5.5 vs 0.2
  - S09 8.6 vs 0
  - S01 10 (partly its fade-out)
  - S11 21 (partly the ending shake)
- Installed an evolving turbulence texture on S07 (line1), S08 and S09, fitted to the ref's change rate and texture contrast, with seed/phase re-searched to keep the static match. Static delta: S08 2.34 PASS, S09 3.55 PASS, S07 4.79 (fail, was 4.50).
- S11: the orange turbulence fit looked wrong (the ref is bright yellow/white), so it was REVERTED. TODO for agy: give S11 an in-place evolving white/yellow texture while keeping delta ≤ 4. Measure S11's change without the shake (stabilise per frame).
- TODO for agy:
  - get S07 and S11 to delta ≤ 4;
  - check S01's motion (separate the fade from the texture);
  - write the final `/tmp/neon16/compare.jpg` with "GAYLORD JORHO", then write DONE.
- Tools: `/tmp/claude-0/tx/mo/measure.py`, `fit.py`, `fit2.py`, `ev.py`, `strip.py`. Strip: `/tmp/neon16/motion_compare.jpg`.
