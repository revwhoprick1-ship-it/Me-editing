# Team task 8: a full deagzzz replica, then the best unedited Aspire clip

Three Antigravity sessions work in parallel. Claude (the orchestrator, outside Antigravity) renders the final video.
Do not touch a1–a5. Never commit media. Delete any Remotion bundles you create (`build/`, `/tmp/remotion-webpack-bundle-*`); disk space is limited.

## User feedback that must be fixed
- **"The fonts look skinny now."** a5 used `LEMONMILK-Medium` / weight 500 presets. deagzzz text is thick: LEMON MILK **Bold / BoldItalic** with heavy stroke, glow and shadow. Every caption, title and pop must match deagzzz's stroke thickness and weight, measured in pixels, not guessed.
- The user wants a **perfect replica** of the deagzzz editing style. Nothing gets sent until it is one.

## Sources
- `footage/deagzzz/short1.mp4` … `short7.mp4`, `ref_fx.mp4`, `tutorial.mp4`
- Preset packs:
  - `footage/deagzzz/preset_poori.xml` (decoded in `analysis/deagzzz/preset/`)
  - `footage/packs/IshowSpeed Editing Pack by @vipfxofficial/` (decoded in `analysis/deagzzz/vipfx/`)
- Earlier specs: `analysis/DEAGZZZ_STYLE.md`, `analysis/deagzzz/*.md`

---

## Worker A: Claude Opus 5.5 (High). Re-analyze the reference videos
Write ONLY under `analysis/team/A/` and `out/team/A/`. Do not edit source code.

For each of the 7 shorts plus ref_fx, build a frame-accurate measurement table:
1. **Text:**
   - font and weight; cap height, stroke width, glow radius and shadow offset in px at 1080 width
   - fill colors and gradient stops; shine streak speed and angle
   - position (y as % of the frame), words per line, entrance and exit frames
   - Crop 4× zooms of each text style into `out/team/A/text/`.
2. **Edit rhythm:**
   - every cut, with shot lengths
   - every effect (flash, zoom, shake, blur, transition, overlay), with start/end frame and intensity
   - every SFX onset, using demucs stems and the existing stems in `footage/deagzzz/sep`
   - effects and SFX per second
3. **Grade:**
   - per-short histogram stats (black p05, white p95, saturation p50/p90)
   - sharpness (Laplacian variance) and vignette
4. Write `analysis/team/A/REFERENCE_METRICS.json` (the machine-readable targets) and `analysis/team/A/REFERENCE_REPORT.md`, then write `analysis/team/A/DONE`.

## Worker B: Claude Sonnet 5.5 (High). Match the preset packs to the shorts
Write ONLY under `analysis/team/B/` and `out/team/B/`. Do not edit source code.

1. For each preset in the poori and vipfx packs (text styles, CC grades, shakes, transitions, overlays, SFX), find where deagzzz uses it in the shorts, or note that it isn't used. Record the timestamps, match confidence, and the evidence frames.
2. Find the deagzzz text styles and effects that NEITHER pack covers, and describe exactly how to build them.
3. List the pack SFX that match SFX heard in the shorts (spectrogram correlation against the `footage/deagzzz/sep` stems).
4. Write `analysis/team/B/PACK_MAP.md` and `analysis/team/B/PACK_MAP.json`, then write `analysis/team/B/DONE`.

## Lead: Gemini 4 Neon (High). Integrate, fix the kit, build the clip
1. Fix the skinny fonts right away. Default every text preset to LEMON MILK Bold/BoldItalic. Match stroke, glow and shadow to deagzzz measurements; use Worker A's numbers when they arrive.
2. When `analysis/team/A/DONE` and `analysis/team/B/DONE` exist, read both reports and update `textStyle.tsx`, `XSF.tsx` and `build_xsf.py` so every measured dimension matches. Keep the house rules:
   - SFX only from myinstants or the vipfx pack
   - no effect in the first second
   - the voice stays clear
   - the only banned ending is the a3 combo (🤯 over the face + particles + flare)
3. Pick the best **unedited** Aspire moment. a1–a5 used 33:18–34:03, 38:20–39:18, 34:21–34:43, 57:53–58:22 and 39:45–40:27. Search `footage/aspire/ep.words.json` + `ep_energy.json` for the strongest standalone, true, high-virality 20–35 s moment. Write `tools/xs/projects/a6.py` following all campaign rules:
   - the Aspire logo is visible
   - music stays under the voice
   - captions are verbatim
   - the hook and text are true to what is said
   - cuts land in word gaps, with no shots under 0.5 s
   - pops go on the speaker's shot
4. **Replica QA loop, repeated until it passes:**
   - Render a 6–10 s test section of a6, plus stills at matching beats. Delete the bundles afterwards.
   - Measure them with the same scripts Worker A used, and compare against `REFERENCE_METRICS.json`.
   - Every metric must fall within the reference range across the 7 shorts:
     - text stroke and weight, glow, cap height
     - effects and SFX per second, shot length
     - grade stats, sharpness
   - Also do side-by-side visual checks.
   - Log each iteration in `analysis/team/QA_LOG.md`, then fix and repeat. Stop only when every metric passes.
5. Commit (no push), and write `analysis/team/HANDOFF8.md` with:
   - the final metric table (a6 vs the reference range)
   - why a6 is the pick
   - what changed in the kit
