# Neon task 7: switch to the vipfx IshowSpeed Editing Pack

Run on Gemini 4 Neon, High. Claude renders. Do not touch a1–a4.

The user says: **use these packs instead.** The new pack replaces the poori pack as the house kit:
`footage/packs/IshowSpeed Editing Pack by @vipfxofficial/` (media is gitignored; never commit it). It contains:
- `Texts like deadzzzshorts by © vipfxofficial .xml`: Alight Motion text presets (1080×1350, 60 fps, 14.5 s)
- `CC + SHAKE #1 ... .xml` and `CC + SHAKE #2 ... .xml`: Alight Motion color correction and shake presets
- `Blue & Green Transitions/01–22.mp4` and `Purple & GoldTransitions/01–23.mp4`: ready-made transition overlay clips
- `Falling Snow Realistic Overlay .mp4`
- `IshowSpeed SFX pack by vipfx/`: 122 SFX files, some of them .mp4
- `lemon_milk/`: the LEMON MILK family

## Rule changes from the user
1. **SFX:** this pack's SFX folder is now an allowed source, alongside myinstants. Update the `build_xsf.py` SFX guard to allow `public/xs/sfx/vipfx/` and `public/xs/sfx/mi/`, and nothing else. Prefer the pack's sounds.
2. **Particles/stars/flare:** the earlier "never use particles, stars or flares" ban was Claude's over-broad guess. The user never said it. Lift the general ban. Keep only the specific a3 ending combo out: the exploding-head emoji over the face, plus particles and a flare stacked on the last beat. Pack overlays, including the falling snow, are allowed where they fit.

## Part A: decode and adopt the pack
1. Parse all 3 XMLs with `tools/xs/parse_poori_xml.py`, generalized if needed. Dump every layer, effect, value and keyframe into `analysis/deagzzz/vipfx/` as DUMP .md and .json files. Group them into named presets (text styles, CC grades, shakes) and describe each one on screen.
2. Implement them in the kit as `vipfx_*` presets: text presets, `GRADE='vipfx_cc1'` / `'vipfx_cc2'`, and shake fx kinds. Match the values and easing exactly; reuse `src/xs/pooriMath.ts` where the effects are the same.
3. **Transitions:**
   - Probe the 45 clips (size, alpha or keying, length, look) and make a contact sheet of each one at its key frames.
   - Work out how each is meant to be used: a screen-blend or luma/green key overlay placed over the cut.
   - Add `kind='vipfx_trans', pack='bluegreen'|'purplegold', n=<id>`, centered on the cut.
   - Convert them to web-friendly files in `public/xs/vipfx/trans/` (VP9 with alpha if they need keying, otherwise H.264 with a blend mode).
4. **SFX:**
   - Convert all pack SFX to mp3 in `public/xs/sfx/vipfx/`, using clean slug names. Extract the audio from the .mp4 files.
   - List each file with its duration, plus a role tag: whoosh, riser, impact, meme voice, money, crowd, alert, and so on.
   - The pack also has a song, `LOS VOLTAJE (Slowed)`. Put it in BGSONGS-equivalent music, not SFX.
   - Rewire AUTO_SFX 'deagzzz' to use the pack's sounds first.
5. Snow overlay: add `kind='overlay', src='xs/vipfx/snow.mp4'` with a screen blend.
6. Install the pack's LEMON MILK weights in `public/fonts/lemonmilk/`, adding any missing ones (Light, Regular, MediumItalic, RegularItalic, LightItalic).
7. Make side-by-side stills of each vipfx preset against the deagzzz shorts in `out/vipfx_verify/`, and run `npx tsc --noEmit`.
8. Write `analysis/deagzzz/vipfx/VIPFX_PACK.md` covering every preset, transition, SFX role and its kit mapping. Update `ASSETS.md` and the style docs with the new rules above.

## Part B: next Aspire clip, `a5`
- Use the best remaining moment: pick #4 ("bought my mom a house first") from `analysis/aspire/PICKS.md`, unless you find a stronger unused moment in `footage/aspire/ep.words.json` (exclude the a1–a4 ranges).
- Write `tools/xs/projects/a5.py` entirely with the vipfx kit: its text presets, a CC grade, shakes, pack transitions on the cuts, and pack SFX. Keep the ref_fx effect and SFX density (task 4). The campaign rules still apply:
  - the logo is visible
  - music stays under the voice
  - captions are verbatim
  - the hook and on-screen text are true to what is said, with no embellishment
  - cuts go in word gaps, with no shots under 0.5 s
  - pops go on the speaker's shot
  - no effect in the first second
- Make the stub, register it, build it, and check 6 stills. Do NOT render the full video. Delete any Remotion bundle you create in `build/` or `/tmp` when you're done; disk space is limited.
- Commit (no push), and write `analysis/deagzzz/HANDOFF7.md`.
