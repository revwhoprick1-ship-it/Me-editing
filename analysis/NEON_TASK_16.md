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
