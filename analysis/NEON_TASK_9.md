# Neon task 9: a new deagzzz editing style, built from scratch

Run on Gemini 4 Neon (High). Claude (Opus) then edits and renders the clip.

**Start over.** The old style specs (`analysis/DEAGZZZ_STYLE.md`, the HANDOFF files and the house rules in them) are NOT the target any more. The user's old style rules are dropped.

You follow exactly two things:
1. **The Speed campaign rules** (Aspire with Emma Grede × IShowSpeed):
   - footage only from the episode
   - the Aspire logo clearly visible
   - music never drowns the voice
   - captions are word for word
   - the hook and all on-screen text are true, with no false or exaggerated claims and no rage bait
   - no AI voices
2. **The reference editing style.** Copy it fully, down to every small detail.

Never commit media: footage, SFX, XML, fonts or renders. Delete any Remotion bundles you create (`/tmp/remotion-webpack-bundle-*`); disk space is limited.

## Sources
- **Main reference: `footage/deagzzz/limes.mp4`** ("Limes Are Yellow", 1440×1920, 60 fps, 44 s). This is the most important one.
- All the other deagzzz shorts: `footage/deagzzz/short1.mp4` … `short7.mp4`, `ref_fx.mp4`, `tutorial.mp4`.
- **New Alight Motion pack:** `footage/packs/speededits/`
  - `cc.xml`: "Speed Edits CC", 3 CC presets
  - `shakes.xml`: "Speed Edits Shakes", 3 presets
  - `text_anim.xml`: "Speed Edits Text Animation", 5 presets in LEMON MILK BoldItalic
  - `preview.mp4`: an SFX demo
  - The raw parser dumps are in `analysis/deagzzz/speededits/*_DUMP.md` and `.json` (made with `tools/xs/parse_poori_xml.py`). Read the XMLs themselves too.
- The SFX from `preview.mp4` are already cut into `public/xs/sfx/se/*.mp3`: bone_crack, camera_flash, cash_register, clock, ding, kick_ball, mouse_click, pop, punch, shocked, sword_splash, football_in_net, missed_wrong, ball_hits_post, typing, boom, whoosh, wrong, mentality, camera_shutter, cartoon_slip.
- Older packs (use only where the references match): `footage/packs/IshowSpeed Editing Pack by @vipfxofficial/` and `footage/deagzzz/preset_poori.xml`.
- What Claude already saw in Limes, as a starting point only. Verify every item and measure it.
  - **Head-tracked text:** text sits under or next to the speaker's face and follows it.
  - **Several fonts:**
    - LEMON MILK Bold for most captions
    - a Montserrat-like ExtraBold for "I NEED A GREEN APPLE" and "*SCAMMED HIMSELF*"
    - a rounded bubble font for "???"
  - **A colour per speaker:**
    - the vendor's lines are quoted, in yellow "LIMON", cyan "TRY THIS" and magenta "PAPI"
    - Speed's lines are white, with words in red (white outline, red glow) or green
  - **Asterisk action text:** "*CHECKING*", "*TASTES IT*", "*BOUGHT IT*", "*GIVES MONEY*".
  - **Full-frame colour washes:** red "???", red with anime speed lines on "HEY!", green on "*BOUGHT IT*"/"*GIVES MONEY*".
  - **Other effects:**
    - a B&W glitch flash
    - whip and motion-blur transitions
    - emojis (🍏, 😭🥀)
    - an RGB edge fringe and strong clarity
    - a vignette
  - **Ending:** the shot blurs and dims behind a "*SCAMMED HIMSELF*" card (yellow, red glow, emojis), then fades out.
  - **SFX:**
    - mouse clicks as caption words appear
    - a cash register on the money moment
    - a camera flash or shutter on zooms
    - a whip or whoosh on transitions
    - a boom into the outro
  - **Music:** an unidentified slowed/phonk-type song under the voice.

## Part A: analyse everything (High effort; measure, don't guess)
1. **Limes, frame by frame (60 fps), then the 7 shorts and ref_fx.** For every event, record its start and end frame:
   - every cut, with shot lengths
   - every caption:
     - its words, font family and weight
     - size, cap height, tracking, stroke width, glow radius and colour, shadow
     - fill colour per word and per speaker
     - its position as a % of the frame, and whether and how it follows the head (the offset from the face box)
     - how it enters (word by word? pop? scale?) and exits
   - every asterisk action text, emoji, wash/flash (colour, opacity curve, blend mode), black flash, speed lines, glitch, B&W, zoom/punch (scale curve), shake (amplitude and frequency), whip/blur transition, and the ending card
   - every SFX onset (use the demucs stems in `footage/deagzzz/limes_an/sep/htdemucs/limes/`, the no-vocal mix `footage/deagzzz/limes_an/novox.wav`, and the `se/` library). Name the matching file wherever one exists.
   - the music: style, BPM, and how loud it sits under the voice (LUFS)
2. **The CC is the most important part. It has to be exact.**
   - Read `cc.xml` property by property: every `lift`, `exposure`, `highlightshadow`, `satvib`, `colorize`, `gradientoverlay2`, `gaussianblur`, `deepglow2`, `stretchsegment`, `wipe2` and `flicker2` value, with all its keyframes.
   - Work out what each of CC 1, 2 and 3 does to the image, including the **black flashing effect** (flicker2 / the black-frame flashes).
   - Measure the grade on the references:
     - black p05, white p95, luma, contrast
     - saturation p50/p90, hue shifts
     - Laplacian sharpness, vignette, RGB fringe
   - Decide which CC each reference shot uses. Write an exact ffmpeg filter chain and/or Remotion overlay recipe for each CC, and prove it with side-by-side stills against the matching reference frames in `out/neon9/cc/`.
3. **shakes.xml:** decode `shake`, `shake2`, `oscillate`/`oscillate2`/`oscillate3`, `randomdisplace`, `motionblur3`/`motionblur4`, `dblur`, `swing2`, `tile`, `pinchbulge2`, `pixelate2` and `flicker2`, with amplitudes, frequencies, keyframes and easing. Map each shake to where the references use it.
4. **text_anim.xml:** decode the 5 animations: `deepglow2`, `smoothbevel`, `dropshadow`, `textspacing`, `ridges2`, `wavewarp2`, `wipe2`, plus the opacity, scale and location keyframes. Map each one to the reference captions where it appears (asterisk texts, hooks, captions).
5. **preview.mp4 SFX:** list each sound's role, and which reference moments use it.
6. Write:
   - `analysis/neon9/STYLE_SPEC.md`: the new complete style. For every element, give exact numbers, **the rule for when it is used** (what moment or word in the speech triggers it), and its density per second.
   - `analysis/neon9/STYLE_SPEC.json`: the same, machine-readable.
   - `analysis/neon9/PACK_MAP.md`: each pack preset mapped to its reference uses.

## Part B: build it into the kit
Implement the spec in `src/xs/textStyle.tsx`, `src/xs/XSF.tsx` and `tools/xs/build_xsf.py`, matching the numbers exactly. These already exist and can be reused or replaced:
- `CAP_TRACK` (head-tracked captions)
- `CAP_OVERRIDES` (per-speaker font/colour)
- fonts `resolveFont('montserrat' | 'fredoka')`
- fx kinds `wash`, `speedlines`, `outro`, `glitch`, `whipblur`, `emoji`, `action` (asterisk text), `vipfx_cc`, `vipfx_shake1/2`
- `GRADE_EXTRA`
- the SFX library in `public/xs/sfx/se/`

Then add whatever is missing:
- the speededits CC 1/2/3 as `kind='se_cc'` and/or `GRADE='se_cc1|2|3'`
- the black flash
- the speededits shakes as `kind='se_shake'`, n=1..3
- the speededits text animations as caption/action presets `se_text1..5`
- anything else the spec needs

`npx tsc --noEmit` must pass.

## Part C: the clip (Claude renders it)
The clip is "Speed has been barking since he was a kid". Its project already exists at `tools/xs/projects/a7.py`:
- source 13:35.35–13:53.70, then 13:23.45–13:28.70, then 13:28.72–13:31.45 as the outro
- it uses the a7 stem and words already made

Rewrite `a7.py` with the new style. Every effect, SFX, font change, colour, CC and asterisk text must follow the spec's "when to use" rules, and the hook text must stay true.

Build it (`python3 tools/xs/build_xsf.py tools/xs/projects/a7.py`) and check 6 stills. **Do not render the full video;** Claude renders it.

Commit (no push), and write `analysis/neon9/HANDOFF9.md` covering:
- what the spec is
- what changed in the kit
- the a7 edit decisions

Finally, create `analysis/neon9/DONE`.
