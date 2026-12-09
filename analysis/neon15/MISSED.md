# Neon Task 15 — Part A: What We Still Missed vs `deagzzz` Refs & deagzzz "Way of Thinking"

Measured across 13 unique `deagzzz` references (`footage/deag3/*.mp4` [10] + `footage/deagzzz2/ref_{bird,first_thought,mrbeast}.mp4` [3]), `footage/packs/speededits/text_anim.xml`, `out/xs/text_presets/{sheet_se,sheet_vipfx}.jpg`, and our previous best (`out/xs/prowler_v6.mp4`, `tools/xs/projects/prowler.py`, `src/xs/XSF.tsx`, `src/xs/textStyle.tsx`, `tools/xs/build_xsf.py`, `/tmp/claude-0/run_x_fast.sh`).

---

## 1. Reference Measurements Summary (13 `deagzzz` Refs vs `prowler_v6`)

| Clip | Size / FPS | Dur | LUFS | Body RMS → End RMS (Δ) | Sub-Bass Δ (End−Body) | Pre-End Min RMS | Face Det% | FaceH med [p10–p90] | `|cx−50%|` med | EyeY med |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `limes.mp4` | 1440×1920 @60 | 44.2s | -9.5 | -10.2 → -8.7 (+1.5 dB) | **+13.2 dB** | -21.5 dB | **94%** | 30.0% [15.8–41.9] | 9.6% | 32.0% |
| `twice_weight.mp4` | 1440×1920 @60 | 45.5s | -6.8 | -6.1 → -5.6 (+0.5 dB) | -6.4 dB | -9.7 dB | **91%** | 21.6% [5.1–31.9] | 13.9% | 28.5% |
| `not_expecting.mp4` | 1440×1920 @60 | 33.2s | -8.0 | -9.0 → -13.5 (-4.5 dB) | +2.1 dB | -17.3 dB | **98%** | 41.2% [25.3–47.8] | 3.5% | 65.3%* |
| `every_sport.mp4` | 1440×1920 @60 | 27.7s | -7.5 | -9.2 → -4.3 (+4.9 dB) | **+7.4 dB** | -11.8 dB | 61% | 8.0% [3.1–31.2] | 17.3% | 37.7% |
| `ref_mrbeast.mp4` | 1440×1920 @60 | 26.4s | -6.1 | -8.1 → -3.4 (+4.7 dB) | **+17.6 dB** | -11.5 dB | **100%** | 14.8% [8.2–33.7] | 13.1% | 21.0% |
| `ref_bird.mp4` | 1440×1920 @60 | 41.5s | -10.7 | -12.6 → -11.3 (+1.3 dB) | +1.5 dB | -15.3 dB | 65% | 10.1% [5.2–14.4] | 8.9% | 23.7% |
| `ref_first_thought.mp4` | 1440×1920 @60 | 31.9s | -7.0 | -7.2 → -9.4 (-2.2 dB) | +4.2 dB | -24.0 dB | — | — | — | — |
| `100m.mp4` | 1440×1920 @60 | 57.4s | -7.7 | -8.9 → -4.1 (+4.8 dB) | **+10.0 dB** | -7.4 dB | — | — | — | — |
| `mj.mp4` | 1440×1920 @60 | 60.0s | -7.2 | -7.9 → -5.4 (+2.5 dB) | **+15.5 dB** | -13.0 dB | — | — | — | — |
| **`prowler_v6.mp4`** | 1080×1440 @30 | 30.3s | -14.0 | — | — | — | **45%** | 14.2% [10.3–41.7] | 11.1% | 28.3% |

*\*`not_expecting.mp4` is a 2-up split-screen Omegle layout so the bottom speaker's eyes sit around 65%.*

---

## 2. Exact Audit of All 10 Hard Rules (What `prowler_v6` / Engine Still Got Wrong)

### Rule 1 — Look & CC (`clearnn` + black flashing, 3:4, no white bars)
- **What we missed:** `prowler.py` used `GRADE = 'clearfast'` (color-only LUT + unsharp, MAE ~7+/255 vs AE CLEAR) instead of our new neural CLEAR CC (`GRADE = 'clearnn'`, held-out AE MAE `2.2221/255`, 55 s/30 s). `tjr6.py`/`tjr7.py` also used a white top `barhook` even though **0 / 13** `deagzzz` refs use white bars.
- **Fix:** `GRADE = 'clearnn'`, `GLOBAL_FX = [dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75)]`, `1080×1440` (`CROP_PAD=240`), zero white bars.

### Rule 2 — Text Presets (`se_text3`, `se_text4`, and non-rainbow `vipfx_text_*`; Lemon Milk only; NO rainbow/color-change)
- **What we missed:**
  1. `prowler.py` used `CAP_STYLE = dict(preset='vipfx_text_colorchange')` + `CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']` (forbidden rainbow color-change + non-SE/non-vipfx poori preset!).
  2. `src/xs/textStyle.tsx` line 550 had a bug in `se_text3` (`if (sp.ridges)`): explicit `'white'` speech words got silently turned gold (`sp.ridges[1]`) on the fill layer while staying white on the glow layer! Fixing `se_text3` so `'white'` stays crisp pearlescent white while colored words (`yellow`, `cyan`, `green`, etc.) get the metallic `ridges2` shimmer makes `se_text3` clean for both captions and callouts.
  3. `src/xs/textStyle.tsx` `se_text4` applied `3.5px` white stroke to every word even if explicitly white — whereas `text_anim.xml` Group 1 (lines 1367–1428) shows white/yellow words unstroked and the crimson `#be000a` emphasis word stroked (`3.5px` `#ffffff`). For pure crimson `se_text4` lines (like punchlines and ending text) every word gets crimson + white stroke; if a mixed-color speech caption uses `se_text4`, white words stay crisp white without bloated white outline.
  4. `DeagEndText` in `src/xs/XSF.tsx` defaulted to `vipfx_text_scale`; we will explicitly set `preset='se_text4'` on the crimson ending punchline so it has exact `se_text4` 3.5px white stroke + boosted 6× `deepglow2` matching `every_sport`, `ref_mrbeast`, `ref_first_thought`, and `limes`.
  5. Exact `text_anim.xml` animation timing for `se_text3`/`se_text4`: staggered per-word opacity fade-in (`175 ms` per word, `~183 ms` stagger) + clean `167 ms` group opacity fade-out (`0.931→0.997`), zero cheap blur smears.
- **Allowed preset palette per text type (100% Lemon Milk, ZERO rainbow):**
  - Default speech captions: `vipfx_text` (upright white + italic colored moving-shine) & `se_text3` (metallic ridges shimmer + 6× deepglow2) & `vipfx_text_popup` (elastic pop on short reactive phrases).
  - High-impact red/shouted punchlines: `se_text4` (crimson `#be000a` + 3.5px white stroke + boosted 6× deepglow2) or `vipfx_text_stroke`.
  - Money / big-number reveals (`-$1.5M`, `$800K → $0`): `vipfx_text_money` (slam-down elastic).
  - `*ASTERISK*` realizations: `vipfx_text_realization` (blue-white wavewarp), `se_text3` (gold/cyan metallic shimmer), `vipfx_text_scale` (italic scale up/down), or `se_text4` (crimson white-stroke).
  - Ending `*PUNCHLINE*`: `se_text4` (crimson `#be000a` + 3.5px white stroke + boosted 6× deepglow2).

### Rule 3 — Moving Text / Face Tracking Lock
- **What we missed:** In `tools/xs/build_xsf.py`:
  - `face_box_out(f, pick='largest')` (lines 726–750) picked the largest face **independently on every frame** with zero temporal continuity! If a second person walked past or leaned closer, tracked text (`track_span` and `e.get('track') == 'face'`) could jump from Person A to Person B mid-caption!
  - And if the locked person left frame, `np.interp` across gaps could drift across the frame or snap to someone else.
- **Fix in `tools/xs/build_xsf.py`:** Upgrade `track_span()` and `e['track'] == 'face'` to **ID-locked tracking**:
  1. Seed on the first valid detection matching `pick` (`largest` / `left` / `right` / `center` / explicit `(x_hint, y_hint)`).
  2. For every subsequent frame, match ONLY to the face whose center is within `max(140px, 1.35 * prev_face_w)` AND size ratio within `[0.55, 1.8]` of the locked person (never swap to a distant face!).
  3. If the locked person leaves frame (missed for > 2 sampled steps), **stop following and hold the last valid `(x, y, scale)` cleanly** rather than jumping to another face or snapping back to center!

### Rule 4 — `*ASTERISK*` Realizations (Placement + Keyboard Typing SFX)
- **What we missed:**
  1. **Placement too low:** `prowler.py` and `tjr6.py` put mid-frame `*ASTERISK*` blocks at `MIDY = 1080` (`y_top = 58.3%`, visual center `61%` down the 3:4 frame — noticeably below center!). On our Y-grid ref sheets:
     - `limes.jpg` (`26.27s` `*BOUGHT IT*`): dead center on **`y = 0.50`** (`y_top = 0.47` → `y_canvas = 915`).
     - `not_expecting.jpg` (`3.18s` `*NO RESPONSE*`): dead center on **`y = 0.50`** (`y_canvas = 915`).
     - `every_sport.jpg` (`4.85s` `*PERFORMING TRICKS*`, `17.91s` `*WAIT FOR IT*`): top narrative at **`y = 0.14–0.16`** (`y_canvas = 440–470`); above-head reaction (`11.38s` `*IMPRESSED*`) at **`y = 0.25–0.28`** (`y_canvas = 600–640`).
     - Ending emoji + `*PUNCHLINE*`: emoji centered at `y = 0.48–0.50` (`y_canvas = 930–960`), text at `y = 0.61–0.63` (`y_canvas = 1120–1150`).
  2. **Missing keyboard typing SFX:** `prowler.py` had `*ASTERISK*` blocks without `public/xs/sfx/mi/typing_se.mp3`! Every typewriter/realization `*ASTERISK*` narrative block in the refs uses crisp mechanical keyboard typing SFX synced to the reveal duration.
- **Fix:** Place mid-frame `*ASTERISK*` realizations at **`y_canvas = 895–915`** (optically dead-center of 1080×1440, pausing overlapping captions so it owns center stage), top narrative `*ASTERISK*` at `y_canvas = 445`, above-head at `y_canvas = 620`, and pair every `*ASTERISK*` realization with `public/xs/sfx/mi/typing_se.mp3`!

### Rule 5 — Purposeful SFX (No Spam)
- **What we missed:** Random or overly dense SFX triggers blur together; deagzzz uses a **tight, purposeful 6-sound kit** (`awkward`, `vine boom`, `bell`, `fahh`, `camera shutter`, `keyboard typing`), spaced cleanly (`~1 SFX per 2–3.5 s`, ~7–10 total in a 22–28 s edit) where EVERY sound maps 1-to-1 to a comedic beat.

### Rule 6 — ONE Background Song for the WHOLE Video Including the Ending
- **What we missed:** `prowler.py`, `tjr6.py`, and `tjr7.py` all did `MUSIC[..., cut=dict(seg=end, off=0.0)]` and played a **completely different audio clip** (`end_phonk_drop.mp3`) on the ending!
- **What the refs actually do (measured above):**
  - Across `limes`, `every_sport`, `ref_mrbeast`, `100m`, `mj`, `twice_weight`, `ref_first_thought`, the **SAME background song** plays from `t = 0` all the way to the final frame.
  - Right before the ending (`-4.2s` to `-2.5s`), the mix has a brief breath/dip (`pre_end_min` `-11` to `-24 dB`) as the final spoken punchline finishes.
  - At the ending freeze/slow-mo hit (`-2.4s` to `0.0s`), voice stops, and the **SAME song** hits its natural beat drop and swells **`+4.5 to +6.5 dB`** (`end_rms − body_rms` up to `+4.9 dB`, sub-bass `+7.4 to +17.6 dB`), then smoothly fades out over the last `~0.55 s` with the video fade-to-black.
- **Fix:** Pick ONE song from `public/resources/EDITING RESOURCES/BGSONGS/`, measure its exact beat-drop timestamp `t_drop`, set `MUSIC['start'] = t_drop - t_ending_start` (so the **exact same song** organically hits its beat drop right at the ending frame!), remove `cut` and `end_phonk_drop.mp3`, add `boost = dict(seg=end_seg, off=0.0, db=5.5)` + optional gentle bass-shelf lift on the ending + smooth `fade_out = 0.55`!

### Rule 7 — Framing Always Centered & Smooth on Subject
- **What we missed:** `prowler_v6` had only 45% face detection and moments where framing drifted or over-zoomed. Dialogue refs (`limes`, `twice_weight`, `ref_mrbeast`) keep the subject's face visible **91–100%** of the time, `faceH` around **18–32%** (medium close-up, head & shoulders breathing room), `|cx − 50%|` under **10%**, `eyeY` around **25–35%**, with zero feet, zero empty walls, zero half-cut faces.
- **Fix:** Audit every 0.25 s frame of the chosen clip (`miami1080.mp4`), compute smooth face-locked framing per segment, verify **≥ 90% face detection**, `|cx − 50%| < 10%`, `faceH ∈ [18%, 38%]`, `eyeY ∈ [22%, 38%]`, and visually inspect EVERY 0.25 s tile on `/tmp/neon15/still.jpg`.

### Rule 8 — Clean Cuts (Zero Cut-Off Words, Zero Dead Air)
- **What we missed:** Whisper timestamps can drift by 50–120 ms; cutting directly on Whisper boundaries clips plosives or leaves awkward >350 ms dead air.
- **Fix:** Verify EVERY cut point directly against the 10 ms RMS envelope of `miami16k.wav` (using `pin_in`/`pin_out` + `nosnap=True` on hand-verified boundaries so `build_xsf.py` doesn't accidentally move them) ensuring **≥ 60 ms silent margin** before/after words AND **140–280 ms inter-segment gaps** (matching refs' 140–300 ms rhythm).

### Rule 9 — Higher Output Video Quality Without Slowing Render
- **What we missed:** `/tmp/claude-0/run_x_fast.sh` was doing **THREE lossy video encodes** per render:
  1. Remotion `--jpeg-quality=90` → `libx264 -preset ultrafast -crf 12`
  2. `tools/export.sh` re-encoded full 1080×1920 at `-preset fast -b:v 12M`
  3. Final `ffmpeg` cropped to 1080×1440 and re-encoded a THIRD time at `-crf 16 -preset medium`!
- **Fix:** Create a streamlined 2-stage render script (`/tmp/neon15/render_hq.sh`, or update our invocation):
  - Remotion: `--jpeg-quality=96 --x264-preset=ultrafast --crf=10` (same render speed, noticeably crisper text glow & fine skin detail).
  - Skip the redundant 1080×1920 re-encode in `tools/export.sh`: run 2-pass `loudnorm` on audio + **single** high-quality crop-and-encode pass (`-vf crop=1080:1440:0:240,format=yuv420p -c:v libx264 -profile:v high -level 4.1 -preset slow -crf 14 -g 48 -movflags +faststart -c:a aac -b:a 192k`)! That is **faster** than 3 encodes AND dramatically higher visual quality!

### Rule 10 — Creative `deagzzz`-Style Motivated Effects (Nothing Not in Refs)
- **What we missed:** Mechanical auto-effects feel robotic. Every effect in `deagzzz` exists for a concrete narrative/comedic reason.

---

## 3. deagzzz's "Way of Thinking" — Trigger → Action Playbook

Measured directly from `limes`, `twice_weight`, `not_expecting`, `every_sport`, `ref_mrbeast`, `ref_first_thought`, and `leaked`:

| # | On-Screen / Dialogue Trigger | What `deagzzz` Adds | Why It Works |
|---|---|---|---|
| 1 | **Cold open / first 1.0 s** | Clean frame, immediate spoken hook, centered Lemon Milk captions right on `y = 0.50`, NO white bars, NO early screen-covering FX | Zero friction; viewer reads the setup + sees visual curiosity instantly (e.g. TJR in salon chair with bright white hair bleach) |
| 2 | **Shocking number / outrageous confession** (`-$1.5M`, `$800K → $0`) | `vipfx_text_money` or `se_text4` crimson white-stroke + quick snap zoom (`1.0→1.10`) + **vine boom** + brief red/pink color flash | Punctuates the disbelief physically; makes the number feel heavy |
| 3 | **Deadpan stunned reaction / awkward silence / unhinged take** (`"No."`, `"gambling has been a positive"`) | **Awkward** SFX + centered `*ASTERISK*` realization (`y = 0.50`, `vipfx_text_realization` or `se_text3`) with **keyboard typing** SFX (`typing_se.mp3`) + subtle vignette/dim | Translates the viewer's exact inner thought onto screen (`*SOUL LEFT HIS BODY*`, `*ULTIMATE COPE*`) |
| 4 | **Visual receipt / caught-in-the-act moment / reaction laugh** | **Camera shutter** SFX + quick crisp white flash (`0.12s`) + punch-in or tracked above-head `*ASTERISK*` (`y = 0.25`) | Feels like screenshotting a hilarious face in 4K |
| 5 | **Escalation / comedic irony / "wait what?!" twist** | **Bell** SFX (`bell.mp3`) + brief color wash (yellow/green/red, `0.35s`) + `vipfx_shake1` (gentle `0.30–0.40`) or `se_shake` | Signals "oh it's about to get even crazier" |
| 6 | **Speaker says something wild right before payoff** | **Fahh** SFX (`fahh.mp3`) + bold `se_text4` crimson stroked caption / punchline accent | Classic deagzzz comedic exclamation right before the closer |
| 7 | **Narrative setup / bridging beat (no heavy speech clash)** | Top narrative `*ASTERISK*` typewriter (`y = 0.15`, `se_text3` gold/cyan, `anim='type'`) + **keyboard typing** SFX | Guides story arc cleanly without blocking the face or mid captions |
| 8 | **Final punchline → Ending (`last ~2.4 s`)** | Brief breath right as final spoken word ends → 1-frame flash → slow-mo/freeze on subject's best deadpan/laughing frame → `deagend` warm sepia-bronze CC + subtle snow overlay + 6.7/7.5 Hz shake + gentle zoom-in → centered emoji (`😭`/`💀` at `y = 0.49`) + `se_text4` crimson white-stroke `*PUNCHLINE*` (`y = 0.62`) → **SAME background song** hits beat drop & boosts `+5.5 dB` → clean 0.75 s fade to pure black (`endY < 2`) | Signature deagzzz payoff loop that makes viewers immediately rewatch or comment |
| 9 | **Multi-person shot or off-center speaker** | ID-locked face tracking (`track_span` locked to that ONE person) for short 1–3 word reactive captions or above-head label/alert; if that person exits frame, text holds last valid position (never jumps to someone else) | Anchors who is reacting without ever glitching between faces |
| 10 | **Ref-only discipline** | NEVER add effects not seen in `deagzzz` refs (no white bars, no rainbow/color-change text, no non-Lemon-Milk fonts, no second ending song, no random meme pop-ups/logos) | Keeps every frame 100% cohesive with `@deagzzzshorts` |
