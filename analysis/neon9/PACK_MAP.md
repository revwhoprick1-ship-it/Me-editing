# Speed Edits Pack → Reference & Kit Map (Neon Task 9)

Maps every preset in `footage/packs/speededits/` (`cc.xml`, `shakes.xml`, `text_anim.xml`, `preview.mp4` → `public/xs/sfx/se/*.mp3`) to its measured reference use (`limes.mp4`, `short1..7.mp4`, `ref_fx.mp4`) and exact kit implementation.

## 1. Color Correction (`cc.xml`)

| Pack Preset | Key XML Layers | Reference Use | Kit Implementation |
|---|---|---|---|
| **CC 1 (Default + Black Flashing)** | L1 `gradientoverlay2(#fff→#000, a=0.25)` + `highlightshadow(1.19, 0.88)`; L2 grayscale `soft-light` (`satvib=-1.0`); L3 center `.circle` `+0.50 EV` radial spotlight; L4–L5 dual `linear-dodge` edge bloom; **L6 Rectangle 5 `#000000` + `flicker2(freq=4.37 Hz, mag=0.75)`** | **`limes.mp4` continuous across all 19 shots + outro** (`luma_mean=122.3`, `p05=7`, `p95=249`, `vig=0.85`, ~20–22% dark dips lasting 2–3 frames @ 60 fps) | `GRADE='se_cc1'` + `GRADE_AUTO=True` (`tools/xs/build_xsf.py`) + `dict(kind='se_cc', mode='cc1')` (`src/xs/XSF.tsx`, `evalSeFlicker` in `src/xs/pooriMath.ts`); standalone `kind='blackflash'` |
| **CC 2 (Cool Cyan Punch)** | L1 `#00b9ff→#000` gradient + `highlightshadow(1.10, 0.88)`; L2 cool teal `colorize(-123.2°)` + `satvib(+0.155)` in `soft-light`; L3 spotlight; L4–L5 stronger bloom (`op=0.80`); no black flash | High-saturation cool-toned B-roll / punchy reaction cuts without flicker | `GRADE='se_cc2'` + `dict(kind='se_cc', mode='cc2')` |
| **CC 3 (Moody Desat)** | L1–L5 grayscale `soft-light` + spotlight + bloom; L6 `satvib(saturation=-0.33)`; no black flash | Serious/reflective storytelling beats or contrast drop before punchline | `GRADE='se_cc3'` + `dict(kind='se_cc', mode='cc3')` |

## 2. Shakes (`shakes.xml`)

| Pack Preset | Key XML Effects & Curves | Reference Use | Kit Implementation |
|---|---|---|---|
| **Shake 1 (Heavy Impact Slam)** | `swing2(±17°, 8.88→1.8 Hz)` + `oscillate3(0°/90°)` + `exposure(+0.90 EV)` + `pinchbulge2` zoom + mirrored `tile` | Peak shout / red-wash + anime speedlines hits (`limes.mp4` `"HEY!"`, `"PAPI!"`) | `dict(kind='se_shake', n=1, dur=0.55–0.65, intensity=...)` → `evalSeShake1` in `src/xs/pooriMath.ts` |
| **Shake 2 (Vertical Bounce Punch)** | Vertical `oscillate3(90°, 505→0)` + 2× `dblur(90°)` + `exposure(+2.0 EV)` + subtle `flicker2(7 Hz)` + mirrored `tile` | Comedic reaction punch-ins / emphasis beats (`limes.mp4` punchline cuts) | `dict(kind='se_shake', n=2, dur=0.42–0.55, intensity=...)` → `evalSeShake2` in `src/xs/pooriMath.ts` |
| **Shake 3 (Fast Cut-In)** | 2× `randomdisplace(350→0)` + `shake2(90°, 200→0)` + `exposure(+0.65 EV)` + `motionblur4` + mirrored `tile` | Brisk 0.40–0.44 s cut-ins, B&W glitch flashbacks, quick emphasis punches | `dict(kind='se_shake', n=3, dur=0.38–0.44, intensity=...)` → `evalSeShake3` in `src/xs/pooriMath.ts` |

## 3. Text Animations (`text_anim.xml`)

All 5 presets use `smoothbevel(r=6)` + **6-layer `deepglow2`** (`buildSeDeepGlowShadows`, no diagonal white stripes) + soft `dropshadow` + clean `0.15–0.17 s` fade-out.

| Pack Preset | Key XML Effects | Reference Use | Kit Implementation |
|---|---|---|---|
| **`se_text1`** | Per-word soft fade-in (`0.14–0.17 s`), `0.03em` tracking, 6× `deepglow2` | Default head-tracked spoken captions (`limes.mp4` LEMON MILK Bold, white + red/green/yellow emphasis; also Montserrat outro with `glowColor='#ff1f14'`) | `CAP_STYLE=dict(preset='se_text1', size=54)` / `preset='se_text1'` |
| **`se_text2`** | Crimson `#be000a` fill + `wavewarp2` + boosted 6× `deepglow2` | Intense/angry shouted lines | `preset='se_text2'` |
| **`se_text3`** | `ridges2` metallic shimmer (`#fff↔#ffd300` gold or `#fff↔#24eeff` cyan) + 6× `deepglow2` | Quoted second-speaker lines / standout callouts (`limes.mp4` vendor quotes `"LIMON"`, `"TRY THIS"`, `"PAPI"`) | `preset='se_text3'` (respects `color='cyan'` / `'yellow'`) |
| **`se_text4`** | Crimson `#be000a` fill + `3.5 px` crisp white outer stroke + boosted `deepglow2` | Peak-emphasis red-stroked punchline words (`limes.mp4` `"WAIT IS HE SELLING"` / red-stroked words) | `preset='se_text4'` (and `red_outline` token under `se_text1`) |
| **`se_text5`** | Left-to-right feathered `wipe2(feather=9.1)` + 6× `deepglow2` | `*ASTERISK*` physical/narrative action callouts (`*CHECKING*`, `*TASTES IT*`, `*BOUGHT IT*`, `*GIVES MONEY*`) | `dict(kind='action', preset='se_text5', ...)` |

## 4. SFX Library (`preview.mp4` → `public/xs/sfx/se/*.mp3`)

| File | Role | Reference / Auto-SFX Trigger (`AUTO_SFX='speededits'`) |
|---|---|---|
| `mouse_click.mp3` | Crisp caption phrase tick | Caption group onset (spaced ≥ `SFX_T2_GAP`, vol `0.24–0.28`) |
| `whoosh.mp3` | Whip/blur cut sweep | `whipblur` transitions (`-60 ms` lead, vol `0.36–0.40`) |
| `camera_shutter.mp3` | Flashback / zoom shutter | `bw` glitch transitions & zoom punch-ins (vol `0.38–0.42`) |
| `camera_flash.mp3` | Bright flash / punch cut | `punch` cut entrances (vol `0.34–0.40`) |
| `boom.mp3` | Heavy impact / outro drop | Peak red-wash + speedlines hit, `se_shake n=1`, and `outro` drop (vol `0.38–0.42`) |
| `shocked.mp3` | Disbelief / confusion sting | `"???"` Fredoka reaction & shock cuts (vol `0.28–0.32`) |
| `punch.mp3` | Comedic hit / shake punch | `se_shake n=2` / roast impact (vol `0.34–0.38`) |
| `pop.mp3` | Upbeat pop | `emoji` pop-ins and green `wash` payoff (vol `0.32–0.38`) |
| `ding.mp3` | Positive win / realization | Upbeat payoff word or realization beat (vol `0.28–0.34`) |
| `cash_register.mp3` | Money / purchase beat | `*GIVES MONEY*` / `*BOUGHT IT*` (manual trigger on money moments) |
| `typing.mp3` | Rapid typing bed | `action` with `preset='se_text5'` or `anim='type'` (vol `0.24`) |
| `wrong.mp3` / `missed_wrong.mp3` | Denial / contradiction | Explicit "no!" / wrong-answer moments |
| `cartoon_slip.mp3`, `bone_crack.mp3`, `sword_splash.mp3`, `clock.mp3`, `kick_ball.mp3`, `football_in_net.mp3`, `ball_hits_post.mp3`, `mentality.mp3` | Situational comedy/sports | Only when visually/narratively matched |
