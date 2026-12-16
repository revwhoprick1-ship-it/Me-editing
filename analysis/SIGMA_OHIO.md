# SigmaOhio: @deagzzzshorts full replica (user-named style, Dec 16 2026)

SigmaOhio is the frame-by-frame copy of @deagzzzshorts' current (Dec 2026) edit style.
It starts from scratch with a new renderer, new fitter and new Remotion comp. It does not reuse the DeagzGaming layout.

## Refs used
- `footage/deag3/*.mp4`: the 10 newest downloaded deagzzz shorts, all 1440x1920 @ 60 fps. Main refs are `npc.mp4` and `100m.mp4`.
- `footage/deagzzz/short1-7.mp4` + `tutorial.mp4` (his own AE tutorial): older, used for the AE effect stack.
- The 8 newest shorts (GeE2TpRi1Ao, Vqpv0KNqhRU, 0LtOY9SOpk0, XgKswyQahtA, 4SFYY1jxCmU, BrERRwYhQdI, 3iay4hkp0ek, vXE3epY9W-Q) could not be downloaded: YouTube answered 403 (bot check). Upload them if you want them in the set.
- Web search (Dec 16): no public deagzzz preset or SFX pack exists. Packs online are generic. His own tutorial plus the @vipfxofficial pack (`analysis/deagzzz/vipfx/VIPFX_PACK.md`) remain the best sources.

## 1. Format
- 1440x1920 (3:4), 60 fps, single full-frame shot.
  - No split screen, no title bar, no progress bar, no border.
- The hook is the FIRST SENTENCE.
  - Speech starts on frame 1 and the first caption fades in at frame 1.
  - Context labels sit on top of the shot: a yellow name label with a red ▼ over the person, e.g. "USAIN BOLT".
- Watermark: small white bold text, centred, y ≈ 1622 (84.5% of the height), on every frame.
  - SigmaOhio uses the user's own handle there, never deagzzz's.
- Typical length 23–60 s. Shots run 0.8–7.4 s (median 2.3 s, npc).

## 2. Captions (fitted, `tools/sigma/sfit2.py`, targets T01–T11 on npc.mp4)
- **Font:** LEMON MILK, ALL CAPS.
  - The glyph-IoU test on "I'M SPEED" gives Lemon Milk Bold Italic 0.843, Lemon Milk Medium Italic 0.814, Montserrat 800 0.780, Poppins XB 0.766.
  - Both Bold (upright) and Bold Italic are used, chosen per caption.
    - Upright: WHO ARE YOU?, I KNOW, YOU AND ME?, I'M JUST LIVE, WHY WOULD ANYONE.
    - Italic: I'M SPEED, YOU HAVE LAST, WHAT ARE THEY FILMING, BECAUSE, I'M THE MAIN MAN.
- **Size:** font ≈ 78–80 px on the 1920 frame (cap height 62–64 px, measured from the strongest top/bottom luma edges; the fitter now locks size to this ±2.5%). Track ≈ 0.10–0.14 em, word gap +0.05 em. The size stays the same for every caption, so long captions are simply wider (up to ~1300 px).
- **Position:**
  - Centre y ≈ 950–975 (frame middle).
  - Centre x is usually 716–720, but it moves off centre to avoid faces (e.g. "YOU HAVE LAST" at cx 556).
  - 1 line is usual; 2 lines (line height ≈ 1.25 em) appear when the text is long.
- **Colour:** one colour per caption.
  - Colours: yellow #fcfd2a, red #fd0b0e, green, cyan #1bdbf3, magenta, white/grey.
  - Sometimes a split, e.g. "SPEED" red + "RONANO" green inside white quotes.
  - Red captions can carry a white outline ("WHY WOULD ANYONE"): FLAT red #fd4b4e fill, white outline ≈ 4.5 px outside, faint dark rim, no gradient (hand-set in `tools/sigma/looks_manual.json`).
  - Plain red ("CARE TO SEE", same frame) is FLAT #ea0b0b–#ff1414, crisp, faint red glow, no white top.
- **Look:**
  - Vertical gradient fill (yellow/green/cyan/magenta/white): white at the top, the colour from about 45% of the cap height down. Red has no white top.
  - AE Bevel Alpha rim light on the top edges, plus a thin dark edge.
  - Glow in the fill colour: tight + wide.
  - Soft dark drop shadow, offset mostly RIGHT (+15–20 px) and a little down (+4–6 px), blur ~16 px (zoomed npc f45 "WHO").
  - Fitted looks per colour: `tools/sigma/styles/Txx.json` → `tools/sigma/looks.json` (`make_looks.py`). Fit error (mean abs, 0–255) on the text: green 10.5, white 12.9, yellow 15.3, cyan 28.3, magenta 30.5.
- **Animation (measured frame by frame at 60 fps, npc f0–f60):**
  - The words of a caption appear one by one at their spoken time.
  - **Word in:** 35% opacity and ~5 px blur, sharp at 100% by frame 4–5 (0.08 s).
  - **Group scale:** 0.85 → 1.00 ease-out over ~0.75 s, anchored at the caption centre, then a slow creep.
  - **Out:** glow + shadow vanish in ~3 frames, then the fill fades over ~10 frames (0.18 s) with a slight blur. Then a 1–3 frame gap.

## 3. Camera moves (ORB similarity tracking per frame, npc)
- **Opening:** the first shot starts ~110% zoomed with motion blur and eases out to 100% in ~0.3 s.
- **Punch-in on the punchline:** 100% → 140% in ~0.5 s ease-out (npc 34.8 s, "I'M THE MAIN MAN"), then a second jump into the ending (→ 162%).
- The source handheld motion is kept, with no stabilisation.

## 4. Grade (per-video stats, deag3 medians)
- Frame stats (npc f45 / f990 / 35.5 s): HSV sat 0.40 / 0.33 / 0.31, luma std 65 / 73 / 73, luma mean 86 / 93 / 142, Lab b* +11 / +4 / +10.
- `sigma_warm` in `tools/sigma/build.py` is tuned to land inside these on Aspire footage (sat 0.30–0.40, std 61–65, b* +7–9).
- The grade changes per video and matches the mood:
  - 100m: dark teal/green, crushed, heavy vignette.
  - npc: warm, bright.
- Always present:
  - luma std 52–81 (hard contrast)
  - p1 black 0–4 (crushed)
  - saturation 0.26–0.43
  - warm b* +2..+14
  - strong clarity/sharpening (Topaz-style detail)

## 5. Overlays
- **Colour flash (measured, 100m f1279/f3066/f327):** the peak frame is a SOLID colour that covers everything (video, captions, watermark): green #00fb00 or red #c50708 (red peak ≈ 80%).
  - It then fades LINEARLY over ~30 frames (0.5 s). The picture comes back slower than the colour goes (base weight ≈ (1−a)^1.5): modelled as a black underlay 1−√(1−a) under the colour layer.
  - It sits on a cut: the new shot starts under the flash.
- **Header (measured, 100m 15.2–16.8 s "*FIRST ATTEMPT*", 36 s "*SECOND ATTEMPT*"):** top, centre y ≈ 210 (11%).
  - Lemon Milk Bold Italic, size ≈ 76, tight tracking (~0.05 em), red with a bevel highlight.
  - A BIG soft DARK-red halo around it (blur ~26 px), not a bright glow.
  - Typed letter by letter, ~3 frames per character, centred on the final text (the left edge stays put).
- **Timer:** yellow digits at the top (y ≈ 8%), e.g. "00:01:22", counting up.
- **Big 3D number:** white extruded digits, e.g. "10.352", with a typed green sub-caption "10.35 SECONDS".
- **Name label:** yellow text with a small red ▼ over the person (100m "USAIN BOLT", mj "ISHOWSPEED"), Lemon Milk Bold Italic, white-top gradient like the captions.
- **Reaction asterisk header** at the top (y ≈ 11–14%): *CHECKING* (limes 10.5 s, red), *TWEAKING* (not_expecting 3.8 s, orange), *FIRST ATTEMPT* (100m). It names a silent reaction; it is NOT a title bar. deagzzz has no title hook: his hook is the first sentence + first caption.
- **"???"** small orange text above a confused head (twice_weight 1.5 s).
- **Red circle** (thick red ring with red glow) around a face + an emoji on the person (🤡, fastest_woman 12 s).
- **Red tint hold:** whole shot tinted red for 0.5–1 s (twice_weight, 100m 18.95 / 25.95 / 41.75 s) on a "danger" beat.
- **Split screen** top/bottom (not_expecting: streamer cam top, other person bottom), white divider.
- **Caption crossfade:** the next caption's first word can start while the previous caption is still fading (leaked 0.8 s).

## 6. Ending (npc 35.9–38.6 s; transition measured frame by frame f2166–2189)
- f2168 (+0): near-white frame (mean 248) with a soft orange vertical streak in the centre.
- +1..+13: heavy VERTICAL directional blur (fully smeared at +2, ~30 px at +10) on a zoomed freeze, with a warm white wash (frame mean ~200 → 160).
- +10: verdict + emoji arrive while still blurred; +14: sharp, bright orange bloom behind the face.
- Implemented: `endVB` / `endWash` in `src/sigma/SigmaOhio.tsx` (SVG vertical-only gaussian `#sigvb`).
1. A 2–4 frame white flash with an orange vertical light streak.
2. Zoom-blur into a FREEZE of the face (punch to ~160%).
3. A warm orange bloom/light leak behind the face that fades out over ~1.5 s, with tiny white dust specks floating.
4. A big emoji (😂, ~220 px, centre y ≈ 1112) above the ending text, plus *ASTERISK VERDICT* in red (centre y ≈ 1366 = 71%, same size as captions, ≤ ~1180 px wide, ~18 chars: "*GRANDPA GOT AURA*").
5. A slow push-in, then the image darkens to black over ~0.6 s.
- SigmaOhio uses the user's ABRUPT END rule for shorts (`end_tail` ≈ 1.25 s, no fade-out). The full deagzzz tail is kept as an option.

## 7. Presets found online (Dec 16 search)
- Nothing official from deagzzz is public. His own tutorial (`rKJALimK9mo`, in `footage/deagzzz/tutorial.mp4`) is the primary preset source.
- Clax Fx "Advanced ISHOWSPEED Editing pack Inspired by @deagzzzshorts" (YouTube TvxwgGfYVkU, Alight Motion, link in pinned comment): YouTube blocks the read from the cloud box. Needs the user to download.
- Generic packs with the same recipe (Lemon Milk + gradient + Bevel Alpha + Deep Glow + drop shadow): riseandinspire Ultimate Text Presets ($15), payhip ULTIMATE EDITING PACK (EUR 9.99, AE 2023), free glows (Creation Effects AfterGlow, Filmbro Perfect Glow). All need checkout/email.
- Model change from the presets: glow B is now an optional Deep Glow octave stack (r·1.88^k, weight 0.62^k, 5 octaves) + 2-tier shadow (ambient wide black cushion). Fit with `SIGMA_DEEP=1` (styles saved as TxxD.json); make_looks keeps whichever model fits better.

## 8. Pipeline
- `tools/sigma/sfit2.py <ids>`: fits geometry + look per target (REF | REPLICA | DIFF stills in `/tmp/claude-0/sig/fit`).
- `tools/sigma/make_looks.py`: best fit per colour + `looks_manual.json` overrides → `looks.json`.
- `tools/sigma/check_look.py`: checks a looks.json style on a target frame.
- `tools/sigma/build.py tools/sigma/projects/<name>.py`: cut/crop/grade/audio/caption PNGs → `public/sigma/<name>/` + `src/sigma/<name>.json`. `SIGMA_REUSE=1` re-renders text only.
- `src/sigma/SigmaOhio.tsx`: comp `SIGMA-<name>`. Words are NOT wrapped in a transformed group (that isolates the glow's screen blend and shows a dark box).

## Progress log
- Dec 16: refs catalogued, font confirmed, caption animation and camera moves measured. New renderer `tools/sigma/stext.py` + fitter `tools/sigma/sfit2.py`.
- Dec 16 (later): size prior from luma edges (fixes small-letter fits), skew/word-gap priors, manual box for white-on-white targets. Good fits: T01 T06 T07 T08 T10 (text err 10–15). Flash, header, ending, grade measured. First test short `so1` (Aspire, Speed × Emma) built and rendering.
