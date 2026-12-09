# Neon task 6: replicate the deagzzz Alight Motion preset pack, then the next Aspire clip

Run on Gemini 4 Neon, High. Claude renders. Do not touch a1, a2 or a3.

The user found the preset deagzzzshorts used: `footage/deagzzz/preset_poori.xml`. It's an Alight Motion export, "IshowSpeed Edits Full Pack - By poori am": 1080×1300, 60 fps, 31.2 s. Media is gitignored; don't commit the XML.

It contains:
- 248 effects and 212 keyframes
- fonts: LEMON MILK Bold, BoldItalic and Medium
- effect counts: motionblur4 ×51, lift ×43, tile ×21, gaussianblur ×13, dropshadow ×12, textspacing ×10, exposure ×10, wipe2 ×9, stretchsegment ×9, deepglow2 ×9, gradientoverlay2 ×8, edgeglow ×8, colorize ×5, smoothbevel ×7, satvib ×4, highlightshadow ×4, texttransform ×3, randomdisplace ×3, swing2, simplestars2, shake2, oscillate3, deepglow, spectralmap, wavewarp2, turbulence2, threshold, stripes, gaussianblurplus, fractalwarp4, channelmap

## Part A: decode and replicate the preset EXACTLY
1. Parse the whole XML with a script, not by eyeballing it.
   - For every layer and embedded scene, write out:
     - its name and type (text, shape or media)
     - its start and end time
     - its transform keyframes (location, scale, rotation, opacity), including the easing curves
     - every effect, with ALL its property values and keyframes
   - For text layers, also record the content, font, size, color, tracking, stroke, shadow and gradient.
   - Save this to `analysis/deagzzz/preset/PRESET_DUMP.md`, plus a JSON copy.
2. Group the layers into the "presets" in the pack: text style presets, transitions, shakes, zoom-ins, color correction or "quality" (lift, exposure, satvib, highlightshadow, colorize, edgeglow), and so on. For each one, describe what it does on screen.
   - Pay special attention to:
     - the text look: deepglow2 + smoothbevel + gradientoverlay2 + edgeglow + dropshadow, and the moving white shine. Which effects and keyframes make it?
     - the transitions: wipe2, stretchsegment, tile + motionblur4, randomdisplace, wavewarp
     - the shake and zoom keyframe curves
3. Re-implement each preset in our kit (`src/xs/textStyle.tsx`, `src/xs/XSF.tsx`, `tools/xs/build_xsf.py`), matching the parameter values and easing exactly. Where Alight's math is known, implement it:
   - Deep Glow: stacked blurs with an intensity falloff
   - Motion Blur: multi-sample shutter
   - Tile: mirror edges
   - Lift: brightness and contrast
   - Expose the presets as named fx kinds or presets, for example `preset='poori_text'`, `kind='poori_wipe'`, `kind='poori_shake'`, and so on.
4. Verify:
   - Render our version of each preset as a short still sequence. If the XML has enough data, also make a reference preview: a clean recreation of the preset's own timeline with its text and shapes (media missing is fine).
   - Make side-by-side stills against frames of the deagzzz shorts that use it (`footage/deagzzz/short*.mp4`), saved to `out/deagzzz_preset/`.
   - `npx tsc --noEmit` passes.
5. Keep the standing rules:
   - SFX from myinstants only, through the builder guard
   - no effect in the first second
   - no particles, end-of-clip emoji stacks or flares (banned)
   - the voice stays clear
   - verbatim captions
   - the Aspire logo stays visible

## Part B: next best Aspire clip, `a4`
- Re-rank the remaining candidates from `analysis/aspire/PICKS.md` (picks #4 and #5, and any better moment you find in `footage/aspire/ep.words.json` and `ep_energy.json`), excluding the a1–a3 moments. Pick the single best by virality, and explain why.
- Write `tools/xs/projects/a4.py` using the poori preset kit throughout: text style, transitions, shakes, zooms, grade. Keep the ref_fx effect and SFX density from task 4, and all campaign rules:
  - the logo is visible
  - music stays under the voice
  - captions are word for word
  - the hook and text are true
  - cuts are pinned in word gaps, with no shots under 0.5 s
  - pops go on the speaker's shot
- Make the stub `src/xs/a4.json`, register it in `XSF.tsx`, build it, and check 6 stills. Do NOT render the full video.
- Commit (no push), and write `analysis/deagzzz/HANDOFF6.md` for Claude. It should cover:
  - what each preset is
  - how it maps to our kit
  - the side-by-side evidence
  - the a4 pick and why it was chosen
