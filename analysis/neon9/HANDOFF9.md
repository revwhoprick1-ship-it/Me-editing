# Neon Task 9 Handoff — New Deagzzz / Speed Edits Style + `a7`

Ready for Claude to render `XS-a7` (`tools/render.sh XS-a7 out/a7.mp4`). All media, graded shots (`public/xs/a7_g/`), mixed audio (`public/xs/a7.wav`), and composition data (`src/xs/a7.json`) are already built and verified against 6 rendered stills.

---

## 1. What the New Spec Is

Full spec: `analysis/neon9/STYLE_SPEC.md`, machine-readable `analysis/neon9/STYLE_SPEC.json`, pack mapping `analysis/neon9/PACK_MAP.md`, and side-by-side CC/black-flash proofs in `out/neon9/cc/`.

Built from scratch directly from `footage/deagzzz/limes.mp4` (primary reference, 1440×1920 @ 60 fps, 44.20 s, 19 shots, median shot 2.0 s), `short1..7.mp4`, `ref_fx.mp4`, and `footage/packs/speededits/` (`cc.xml`, `shakes.xml`, `text_anim.xml`, `preview.mp4` → `public/xs/sfx/se/`):

- **Speed Edits CC 1 + Black Flashing (top priority):**
  - Default grade (`GRADE='se_cc1'`, `GRADE_AUTO=True`) + real-time overlay (`kind='se_cc', mode='cc1'`): `gradientoverlay2` + `highlightshadow(1.19, 0.88)` + grayscale `soft-light` S-curve + center radial spotlight + dual `linear-dodge` edge bloom + crisp clarity (`unsharp+cas`) + subtle 1 px RGB fringe + vignette.
  - **Black Flashing (`flicker2`):** `#000000` full-frame overlay pulsing at `freq=4.37 Hz`, `mag=0.75`, ~20–22% peak dip (2–3 frames @ 60 fps), continuously active across normal shots AND the outro card.
  - **CC 2** (`se_cc2`): cool cyan-teal (`#00b9ff` / `colorize -123.2°` / `satvib +0.155`), no black flash.
  - **CC 3** (`se_cc3`): moody desaturated (`satvib -0.33`), no black flash.
- **Typography & Head-Tracked Captions (`text_anim.xml`):**
  - Compact `54 px` @ 1080×1920, head-tracked right under the speaker's chin (`CAP_TRACK=True`), **no permanent top title bar**.
  - Multi-font: **LEMON MILK Bold/BoldItalic** default (`se_text1`–`se_text5`: `smoothbevel` + 6-layer `deepglow2` + `dropshadow`, **no diagonal white stripes**), **Montserrat ExtraBold** on declarative punchlines & closing outro card, **Fredoka Bold** on `"???"` reactions.
  - Per-speaker colors: Speed white with semantic `red_outline` (crimson fill + crisp 3.5 px white outer stroke + red glow), `green`, and `yellow`; second speaker (Emma) quoted cyan (`#24eeff`, `se_text3` metallic ridges shimmer on key line).
- **FX & Shakes (`shakes.xml`) & SFX (`public/xs/sfx/se/`):**
  - `se_shake` `n=1` (heavy swing2 ±17° + oscillate3 + +0.9 EV slam), `n=2` (high-energy vertical bounce + dblur + +2.0 EV), `n=3` (fast 0.44 s cut-in randomdisplace + shake2 + +0.65 EV), all with mirrored `tile`.
  - Red wash + anime speedlines on peak shout/exclamation, green wash on payoff, B&W glitch transition on flashback/time-jump, whip-blur cuts, feathered `wipe2` (`se_text5`) `*ASTERISK*` actions, glowing emojis, and Limes-exact closing outro card (blurred/dimmed + active CC 1 flicker + 2 emojis + `*SUMMARY*` → fade to black).
  - Native Speed Edits SFX (`AUTO_SFX='speededits'`): `mouse_click`, `whoosh`, `camera_shutter`, `camera_flash`, `boom`, `shocked`, `punch`, `pop`, `ding`, `typing`, etc., with Aspire campaign music kept at `-14.5 dB` + sidechain ducking (`DUCK=True`).

---

## 2. What Changed in the Kit

- **`src/xs/pooriMath.ts`:**
  - Added `SeTextPresetId` (`se_text1`..`se_text5`) to `TextPresetId`.
  - Added exact Speed Edits easing curves (`EASE_SE_SHAKE1_SWING`, `EASE_SE_SHAKE1_OSC`, `EASE_SE_SHAKE2_EXP`, `EASE_SE_SHAKE2_DBLUR`, `EASE_SE_SHAKE3_DISP`, `EASE_SE_SHAKE3_EXP`, `EASE_SE_SHAKE3_MB`).
  - Added `evalSeFlicker(tSec, freq=4.37, mag=0.75, seed=0)` for CC 1 black flashing.
  - Added `buildSeDeepGlowShadows()` for the 6-layer `deepglow2` stack from `text_anim.xml`.
  - Added `evalSeShake1`, `evalSeShake2`, `evalSeShake3`.
- **`src/xs/textStyle.tsx`:**
  - Added `se_text1`..`se_text5` to `POORI_TEXT_PRESETS` (smoothbevel + `se_deepglow` 6-layer glow, no stripes; `se_text2` wavewarp2; `se_text3` `ridges2` gold/cyan shimmer; `se_text4` crimson + 3.5 px white stroke + boosted glow; `se_text5` feathered L→R `wipe2` reveal).
  - Updated `resolvePooriStyle` to preserve explicit custom fonts (`montserrat`, `fredoka`) when paired with a preset.
  - Preserved rich colored drop-shadow on `red_outline` words under `se_deepglow` presets so white-stroked emphasis words retain their Limes red halo.
- **`src/xs/XSF.tsx`:**
  - Added `SeCC` (`kind='se_cc'`, `mode='cc1'|'cc2'|'cc3'`, built-in CC 1 black flashing) and standalone `BlackFlash` (`kind='blackflash'`).
  - Wired `se_shake` (`n=1|2|3`) into `hitsOf` / `evalCamAt` with mirrored `TileMirror` and temporal motion blur.
  - Updated `Outro` to keep CC 1 `evalSeFlicker` active over the blurred/dimmed outro card before fading to black.
  - Updated `Captions` and `Action` to handle `se_text1..5` (steady scale, soft per-word fade, `se_text5` wipe, clean fade-out, custom `glowColor`).
  - Softened `<Vignette />` (`soft={true}`) when `se_cc` is present to avoid triple-stacking vignette with `SE_CC1_GRADE`.
- **`tools/xs/build_xsf.py`:**
  - Added `SE_CC1_GRADE`, `SE_CC2_GRADE`, `SE_CC3_GRADE` (`GRADE='se_cc1'|'se_cc2'|'se_cc3'`).
  - Added `AUTO_SFX='speededits'` using `public/xs/sfx/se/*.mp3` and allowed `public/xs/sfx/` library packs in the SFX path check.
  - Extended `CAP_OVERRIDES` to support `preset` per time range.
- **Typecheck:** `npx tsc --noEmit` passes with exit code 0.

---

## 3. `a7` Edit Decisions ("Speed has been barking since he was a kid")

- **Timeline (26.32 s, 631 frames @ 23.976 fps, 17 graded clips, 23 head-tracked captions):**
  - **Seg 0 (`0.00–18.35 s`, source `13:35.35–13:53.70`):** Opens straight into Speed (`se_cc1` + head-tracked 54 px `se_text1` captions, no permanent top title).
    - `+2.30 s` **"BARKING" (`red_outline`)**: peak Limes hit — full-frame red `wash` + anime `speedlines` + `se_shake n=1` + glowing 🐶 emoji + `whoosh` + `boom`.
    - `+3.38–4.42 s` **"I HAVE VIDEOS OF ME BARKING"**: declarative punchline switched to **Montserrat ExtraBold** (`VIDEOS` yellow, `BARKING` `red_outline`).
    - `+4.41 s` **"WHEN I WAS 11 12 YEARS OLD."**: B&W flashback (`enter='bw'`) + `glitch` + `whiteflash` + `se_shake n=3` + feathered-wipe `*11 YEARS OLD*` (`se_text5`, trimmed cleanly to `5.60 s` before the cut to Emma) + `camera_shutter`.
    - `+5.63 s` cut to Emma (`whipblur` + `whoosh`) → `+6.35 s` **"ARE YOU KIDDING ME?"**: quoted cyan `se_text3` metallic shimmer + red `wash` + yellow **Fredoka** `"???"` + crying emoji 😭 + `shocked.mp3`.
    - `+8.22–11.18 s` Emma **"DID YOUR PARENTS GO LIKE / WHAT ARE YOU DOING?"**: quoted cyan; `se_shake n=2` + `punch.mp3` on `"WHAT ARE YOU DOING?"`; `whipblur` back to Speed at `+11.50 s`.
    - `+14.08 s` **"AN EXPRESSIVE KID"** (green) + wiped `*EXPRESSIVE KID*` (`se_text5`); `+15.35 s` **"ALWAYS DANCING"** (yellow) + `se_shake n=3` + dancing emoji 🕺 + `ding.mp3`; `whipblur` into close-up at `+17.60 s`.
  - **Seg 1 (`18.35–23.60 s`, source `13:23.45–13:28.70`):** `whipblur` into `"I WOULD JUST SAY SPEED"` (`SPEED` yellow) → Montserrat `"IS JUST MY PERSONALITY."` (`PERSONALITY.` `red_outline`, `se_shake n=2` + `punch.mp3`) → `"IT'S JUST ME."` (Montserrat green + green `wash` payoff + `pop` + `ding`).
  - **Seg 2 (`23.60–26.32 s`, source `13:28.72–13:31.45`):** `whipblur` + `boom` into Limes-style closing outro card — blurred/dimmed background with active 4.37 Hz CC 1 black flicker, centered 😭🐶 emojis above **Montserrat ExtraBold** `*SAME PERSON*` (warm yellow `#fff3a0` + crimson `#ff1f14` glow), fading cleanly to black.
- **Campaign compliance:** Episode footage only (`footage/aspire/ep.mp4`), Aspire with Emma Grede logo crisp and unobstructed top-right (`x=755, y=56, width=280`), music at `-14.5 dB` (`gain 0.1303`) with `DUCK=True` (voice `-15.2 LUFS`), verbatim captions, truthful on-screen text, no AI voices.

### Verified Stills (`out/neon9/a7_stills/`)
All 6 stills rendered from `XS-a7` and visually inspected (temporary Remotion bundle deleted afterward):
- `f042.jpg` (`1.75 s`): `se_cc1` grade + head-tracked `se_text1` green caption + Aspire logo.
- `f058.jpg` (`2.42 s`): red wash + anime speedlines + `se_shake n=1` + `BARKING` (`red_outline`) + 🐶.
- `f114.jpg` (`4.75 s`): feathered `se_text5` wipe (`*11 YEARS OLD*`) + head-tracked `WHEN`.
- `f158.jpg` (`6.59 s`): Emma red wash + Fredoka `"???"` + 😭 + quoted cyan `se_text3` `"ARE YOU KIDDING"`.
- `f531.jpg` (`22.15 s`): green wash payoff + Montserrat `"IT'S JUST ME."`.
- `f595.jpg` (`24.82 s`): blurred/dimmed outro with CC 1 flicker + 😭🐶 + Montserrat `*SAME PERSON*` (yellow/red glow).

### Next Step for Claude
```bash
tools/render.sh XS-a7 out/a7.mp4
```
