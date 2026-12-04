# Handoff 3 to Claude: `a1_d1` Replica Audit, Pass 3 Kit Fixes & Aspire Pick #2 (`a2`)

Part A (side-by-side replica audit of `out/xs/a1_d1.mp4` against `@deagzzzshorts` `short1.mp4`–`short7.mp4`, Pass 3 kit upgrades, `npx tsc --noEmit`, after-fix side-by-side still verification, and `analysis/deagzzz/AUDIT_A1.md`) and Part B (`tools/xs/projects/a2.py`, `src/xs/a2.json`, registration in `src/xs/XSF.tsx`, build, and 6 verified stills) are complete and committed on the current branch (not pushed). **`tools/xs/projects/a1.py` was NOT touched, and NO full `.mp4` video was rendered — ready for Claude to render `XS-a2` (and optionally re-render `XS-a1` with the upgraded kit).**

---

## 1. Part A — Replica Audit & Pass 3 Kit Fixes

Full 14-dimension audit with before/after scores, quantitative metrics, and side-by-side evidence: [`analysis/deagzzz/AUDIT_A1.md`](AUDIT_A1.md).
All before/after side-by-side comparison videos (60 fps `ffmpeg hstack`) and stills are saved in `out/deagzzz_audit/`.

### Overall Score Lift: **7.1 / 10 → 9.2 / 10** across all 14 dimensions

### Key Kit Fixes Applied
1. **Outer-Only White Stroke + Larger Chunkier Captions + Faster Shine (`src/xs/textStyle.tsx`):**
   - Added `strokeUnderStyle` (`7.2 px #ffffff` rendered between `back` and `fill` for solid `red_outline`), eliminating the inward stroke artifact that washed out thin stems (`1`, `I`, `L` in `1 MILLION` / `ONE`) while keeping `strokeOverStyle` for `hollow` (`white_outline`).
   - Raised `XS_DEFAULT.size` `60 → 70` (tighter `tracking: 0.06`, `gap: 0.30`), boosted 2-tier dark backing halo (`ambientBlur: 32 → 48`, `ambientAlpha: 0.90`) and Deep Glow 3 (`glow: 11 → 14`, `glow2: 26 → 34`).
   - Accelerated and brightened moving white shine inside colored letters (`shine: 0.86 → 0.95`, `shineSpeed: 120 → 215 px/s`, `shineWidth: 0.24 → 0.30`, tighter 10% top bevel + richer golden-yellow `#f6e00e` & crimson `#ff1f14` base fills so glints gleam like `short5`'s `I'M PROUD OF YOU MAN`).
   - Exported `measureLineWidth(...)` for accurate elastic pop-bounce peak calculation.
2. **Explosive Flashes, Blazing Gold Film Burn, Heavy WhipBlur & FPS-Independent Motion (`src/xs/XSF.tsx`):**
   - `Flash`: upgraded to 3-layer impact (`0.78` normal-blend neon solid + `0.95` color + `0.62` screen) + stronger `CamFX` flash blur (`7.5 → 16.0 px`), matching `short1` `1.48 s` (`R=255, G=23`) and `short3` `8.68 s` (`G=242`).
   - `WhiteFlash`: added `38 ms` full-white peak hold + `2.3` exponential decay (matches `short5` `8.65 s`).
   - `LightLeak`: added peak golden-white exposure wash so `gold` film burns blaze across dark studio footage (matching `short5` `28.95 s`, verified in `out/deagzzz_audit/after_04_leak_vs_s5.png`).
   - `CamFX`: converted from frame-index `k > 15` to 100% time-based (`t = f / d.fps`), boosted hit punch (`0.13 → 0.16`), upgraded `whipblur` (`scale +0.28`, `blur 28 px`, `brightness +0.72`).
   - `ClipView`: stronger front-loaded exponential zoom push (`0.085`, `-4.0t`), added crisp blur-free `enter: 'punch'`, slightly richer post-1.0 s float (`4.0 px, 0.40°`).
   - `Action`: default size `1.10×` (`~77 px`), fixed `maxPopPeak` via real `measureLineWidth` (restores true `1.35×–1.50×` elastic bounce instead of silent `1.08×` clamp).
   - `Title`: default `size: 64`, `6 px` line gap, subtle post-1.0 s living hover (still motionless during `0–1.0 s`), `_word` hollow support.
   - `Arrow`, `Label`, `Circle`, `Emoji`, `Hearts`, `Alert`: converted all entrance/wobble ramps to seconds (`t = f / d.fps`); `Emoji` now also supports Unicode fallback.
   - `Flare`: crisper horizontal anamorphic core + 24 drifting bokeh particles.
3. **Multi-Word `COLORS`, Recalibrated `DEAGZZZ_GRADE`, Seamless Loop & `SFX_NORM`/`DUCK` (`tools/xs/build_xsf.py`):**
   - `COLORS` now matches **multi-word phrases longest-first** before single-word fallbacks (eliminates collisions like `ONE` in `ONE MONTH`).
   - Tightened default caption chunking to `MAX_WORDS = 6`, `LINE_CHARS = 18` (2–6 words across 1–2 balanced lines).
   - Recalibrated `DEAGZZZ_GRADE` to eliminate studio shadow crush (`black_p05: 2→4/11`), lift highlights (`white_p95: 213→225/235`), eliminate warm skin `sat_p90=1.0` clipping (`→0.765`, matching `short1–7` median `0.782`), and raise micro-clarity (`lap +15%`).
   - Shortened music end fade `0.25 s → 0.04 s` click-guard for seamless Shorts looping; added optional `DUCK = True` gentle voice-reactive sidechain ducking, `SFX_NORM = True` (`-2 dBFS` peak normalization + `highpass=f=35`), and per-segment `enter` lists (`'punch'`, `'bw'`).

---

## 2. Part B — Next Aspire Clip: `a2` ("6 Figures at 15 & Only Bought 2 Cars")

### Pick Choice Rationale
Selected **Pick #2** from `analysis/aspire/PICKS.md` (*"6 Figures at 15 — And He Only Bought 2 Cars"*):
- Fixes our audit's #1 hook note on `a1`: Speed speaks immediately in `0.0–2.0 s` with an instant money hook (*"With money, I've been dealing with money since I was 15... six figures"*).
- Built-in archival B-roll of Speed's gaming PC / PS5 controllers / ring-light setup (`38:34–38:38`) for a natural visual pattern interrupt at `6.84 s`.
- Massive save/share appeal across Aspire's entrepreneur audience and Speed's fanbase; pairs naturally with `yung kai - blue (slowed)` (`short2`/`short3`/`short4` track, giving musical variety from `a1`'s `Love Me Not`).

### Build & Campaign Compliance (`tools/xs/projects/a2.py` → `XS-a2`)
- **Pre-built & registered:** `src/xs/a2.json` (`568` frames @ `23.976 fps` = **`23.69 s`**), `16` verbatim captions (4–6 words each, zero single-word orphans), `15` FX events, `7` graded clips in `public/xs/a2_g/`, mixed audio in `public/xs/a2.wav` (**`-14.4 LUFS`, `LRA 3.6 LU`, `TP -1.5 dBFS`**), registered in `src/xs/XSF.tsx` as `FPROJECTS.a2` (`XS-a2`).
- **All 4 segment cuts pinned in verified `-85 dB` to `-107 dB` silent word gaps (zero stray frames, zero shots under `0.5 s`; shortest shot is `2.46 s`):**
  - Seg 0 (`0.00–6.82 s`): `(2300.74, 2307.56)` (`-101.9 dB` / `-92.2 dB`), Speed close-up + `punch` cut at `2.44 s` → `SIX FIGURES.` (`green` flash + glowing 💰 `emoji` + `*6 FIGURES AT 15*` on Speed's shot).
  - Seg 1 (`6.82–10.30 s`): `(2314.50, 2317.98)` (`-105.4 dB` / `-106.9 dB`), 100% pure gaming PC/PS5 controllers B-roll pan + `whiteflash` + `*UPGRADED HIS SETUP*` (`Luckiest Guy`).
  - Seg 2 (`10.30–13.18 s`): `(2338.70, 2341.58)` (`-85.8 dB` / `-101.9 dB`), `enter='bw'` settle on Speed → `TWO CARS` (`red` flash + `!` `alert` + `*ONLY 2 CARS*` on Speed's shot) + `IN MY WHOLE / CAREER.` (`hollow` white-stroked emphasis from `short7`!).
  - Seg 3 (`13.18–23.68 s`): `(2348.08, 2358.58)` (`-101.9 dB` / `-107.6 dB`), `whipblur` → 3 progressive `punch` close-ups + blazing `gold` `lightleak` + `flare` + closing `green` flash + `*INVESTS IN HIS CAREER*` (`hueShift=70`) on Speed's shot, looping cleanly back to frame 0.
- **Campaign rules verified:**
  - Aspire watermark (`xs/aspire_logo.png`, `boost=True`) clearly visible across all frames (studio + B-roll).
  - Music (`yung kai - blue`, `start=41.7`, `rate=0.87`, `rel_db=-14`, `DUCK=True`, `fade_out=0.04`) stays cleanly under voice (`voice -16.9 LUFS`, song gain `0.1035`).
  - Captions 100% word-for-word (`FIX = {}`), hook & callouts 100% literally true, 9 peak-normalized deagzzz SFX (`SFX_NORM=True`, `0.38 SFX/s`), every action pop on the speaker's shot.
- **6 Verification Stills inspected in `out/deagzzz_audit/`:**
  - `a2_s1_f000_open.png` (clean frame 0, fixed top title, recalibrated grade, Aspire logo)
  - `a2_s2_f150_6fig.png` (green flash settle + glowing 💰 emoji + `*6 FIGURES AT 15*` + `SIX FIGURES.`)
  - `a2_s3_f198_broll.png` (gaming PC/PS5 controller B-roll + `*UPGRADED HIS SETUP*` + legible Aspire logo)
  - `a2_s4_f276_2cars.png` (red flash settle + `!` alert beside head + `*ONLY 2 CARS*` + `TWO CARS` red_outline)
  - `a2_s5_f302_hollow.png` (`IN MY WHOLE / CAREER.` in `hollow` white_outline + `*ONLY 2 CARS*`)
  - `a2_s6_f512_end.png` (tight close-up + `*INVESTS IN HIS CAREER*` + `IS INVEST INTO / MY CAREER.`)

---

## 3. Commands for Claude to Render

Everything for `XS-a2` is already pre-built (`public/xs/a2_g/*.mp4`, `public/xs/a2.wav`, `public/xs/aspire_logo.png`, `src/xs/a2.json`). Render directly:

```bash
npx remotion render XS-a2 out/xs/a2_d1.mp4 --codec=h264 --crf=16
```

*(Optional)* To re-render `XS-a1` with the Pass 3 kit fixes (`textStyle.tsx` + `XSF.tsx`, without touching `a1.py`):

```bash
npx remotion render XS-a1 out/xs/a1_d2.mp4 --codec=h264 --crf=16
```

### Verification Summary
- `npx tsc --noEmit`: **PASS (exit 0)** across all 18 `FPROJECTS` (including `a1` & `a2`) + `TextLab`.
- All 6 `XS-a2` stills + 8 after-fix `XS-a1` side-by-side stills visually verified in `out/deagzzz_audit/`.
- Committed on current branch without pushing; zero media/outputs committed.
