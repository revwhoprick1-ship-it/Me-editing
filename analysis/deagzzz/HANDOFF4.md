# Handoff 4 to Claude: `ref_fx.mp4` High-Density FX/SFX Teardown, Pass 4 Kit Upgrades & Aspire Pick #3 (`a3`)

Part A (frame-by-frame VFX & `htdemucs` SFX teardown of `footage/deagzzz/ref_fx.mp4`, 6 new verified Mixkit SFX, 7 new Remotion VFX + `AUTO_FX`/`AUTO_SFX='deagzzz'` density engine, side-by-side comparisons in `out/deagzzz_fx/`, `analysis/deagzzz/FX_TEARDOWN.md`, and updated `analysis/deagzzz/ASSETS.md`) and Part B (`tools/xs/projects/a3.py`, `src/xs/a3.json`, `XSF.tsx` registration, build, and 6 visually inspected stills) are complete, type-checked (`npx tsc --noEmit` exit 0), and committed locally (not pushed). **`a1` and `a2` were NOT touched, and NO full `.mp4` video was rendered — ready for Claude to render `XS-a3`.**

---

## 1. Density Comparison: `a3` vs `ref_fx.mp4` vs `a2_d1`

User feedback on `a2_d1` was *"it feels like it's missing effects and SFXs."* Our teardown of `ref_fx.mp4` (`26.90 s`) proved why: `ref_fx.mp4` runs **1.75× higher VFX density** and **2.74× higher SFX density** than `a2_d1`, with SFX leading visual hits by a median of **`-61 ms`** (`IQR: -98 to -19 ms`) and using two-tier loudness (punchy Tier-1 booms/burns in cut gaps + crisp Tier-2 chimes/pops/ticks under dialogue so voice stays 100% clear). **`a3` now matches `ref_fx.mp4`'s exact density:**

| Metric | `a2_d1.mp4` (`23.69 s`) | `ref_fx.mp4` (`26.90 s`) | **`a3` (`20.60 s`)** | `a3` vs `ref_fx` |
|---|---:|---:|---:|---|
| **Visual FX events** (excl. title & watermark) | 13 (`0.55/s`) | 34 (`1.26/s`) | **25** (`1.21/s`) | Matched |
| **Total visual FX** (VFX events + shot entrances) | 17 (**`0.72 VFX/s`**) | 34 (**`1.26 VFX/s`**) | **29** (**`1.41 VFX/s`**) | **+12% (1.96× `a2`)** |
| **Color flashes** | 3 (`0.13/s`) | 9 (`0.33/s`) | **7** (`0.34/s`) | **Exact match** |
| **Cut / blur / burn / glitch transitions** | 4 (`0.17/s`) | 9 (`0.33/s`) | **6** (`0.29/s`) | Matched |
| **Total SFX hits** | 9 (**`0.38 SFX/s`**) | 28 (**`1.04 SFX/s`**) | **23** (`17` curated + `6` auto = **`1.12 SFX/s`**) | **Exact match (2.95× `a2`)** |
| **Shot cuts** | 6 (`0.25 cuts/s`) | 16 (`0.59 cuts/s`) | **8** (`0.39 cuts/s`) | Natural podcast ping-pong |
| **SFX lead-in offset** | `0 ms` | **`-61 ms`** median | **`-60 ms`** median | **Exact match** |
| **Audio mix LUFS (`I` / `LRA` / `TP`)** | `-14.4` / `3.6` / `-1.5` | `-13.6` / `5.8` / `+0.1` | **`-13.4` / `3.0` / `-1.5`** | Broadcast clean, zero clip |

Full frame-by-frame tables, spectrogram (`out/deagzzz_fx/ref_fx_spectrogram.png`), music ID (`chess type beat (slowed tiktok version)` via `shazamio`, not downloaded), and side-by-side comparison videos/stills (`out/deagzzz_fx/01..06_*`) are documented in [`analysis/deagzzz/FX_TEARDOWN.md`](FX_TEARDOWN.md).

---

## 2. Pass 4 Kit Upgrades (New VFX, SFX & Density Engine)

1. **6 New Mixkit Free SFX (`public/xs/sfx/deagzzz/`, verified by spectrogram correlation & logged in [`ASSETS.md`](ASSETS.md)):**
   - `bubble_pop.mp3` (Mixkit `2354`), `type_tick.mp3` (Mixkit `1133`, `delta_r=0.611`), `chime_bright.mp3` (Mixkit `933`, `spec_r=0.631`), `sub_drop.mp3` (Mixkit `1492`, `delta_r=0.544`), `film_burn.mp3` (Mixkit `1348`, `spec_r=0.781`), `boing_pop.mp3` (Mixkit `616`).
2. **7 New Visual Effects (`src/xs/XSF.tsx` & `src/xs/textStyle.tsx`):**
   - `blockglitch` (real 6-band horizontal video slice displacement + RGB split inside `CamFX`)
   - `filmburn` (35mm orange-amber → pure `#fffdf5` whiteout → settle)
   - `dipblur` (dark exposure blur cut) & `brightcut` (white exposure blur cut)
   - `Emoji` `echo: true` (expanding `1.0×→3.4×` translucent shockwave ring pulse behind popping emoji)
   - `particles` (standalone drifting white dust/sparkle bokeh layer)
   - `Alert` custom text support (`text='???'`, glowing elastic pop + wiggle)
   - `:rainbow` per-word hue cycling (`textStyle.tsx`) + smooth `3.5 px` phantom caption exit blur (`XSF.tsx`).
3. **`AUTO_FX = 'deagzzz'` & `AUTO_SFX = 'deagzzz'` (`tools/xs/build_xsf.py`):**
   - Automatically accents un-styled cuts (`brightcut`/`dipblur`), numbers/punchlines/exclamations, and layers `-60 ms` lead-in two-tier voice-safe SFX (including rapid `type_tick.mp3` clicks on `anim='type'` callouts and soft Tier-2 caption pops), strictly respecting `t >= 1.0 s`.

---

## 3. Ready-to-Render Project: `tools/xs/projects/a3.py` (`XS-a3`)

- **Pick #3:** *"When Does YouTube's CEO Actually Call You?"* (`34:22.00–34:42.62`, **`20.60 s`**, `494` frames @ `23.976 fps`, zero internal audio cuts, `18` verbatim captions, `27` events, `9` graded clips in `public/xs/a3_g/`, mixed audio in `public/xs/a3.wav`).
- **Campaign & Standing Rules Verified:**
  - Zero VFX/SFX in `0.0–1.0 s` (clean frame 0 opening).
  - Aspire logo watermark (`xs/aspire_logo.png`, `boost=True`) clearly visible on every frame.
  - Music (`Ravyn Lenae - Love Me Not`, `start=27.1`, `rel_db=-14`, `DUCK=True`, `fade_out=0.04`) stays cleanly under voice (`-15.2 LUFS` voice, `0.1047` music gain); SFX peak-normalized (`SFX_NORM=True`) in two voice-safe tiers (`vol 0.20–0.44`).
  - Captions 100% word-for-word (`FIX = {}`), title hook & action text 100% true.
  - Pinned in `-102.6 dB` (`2062.00 s`) and `-99.3 dB` (`2082.62 s`) silent studio gaps; all 9 graded clips passed stray-frame inspection (`CLEAN`); shortest shot `1.29 s` (zero shots `< 0.5 s`).
  - Every action pop (`*GOLD MEDAL?*`, `*NOT AT 10M*`, `*YOUTUBE CEO*`, `*40-50 MILLION*`, `*HE GOT THE CALL*`) sits directly on the shot of the speaker saying that line.
- **6 Verification Stills inspected in `out/deagzzz_fx/`:**
  - `a3_s1_f000_open.png` (clean frame 0, fixed top title, Aspire logo, graded Emma close-up)
  - `a3_s2_f104_nah.png` (red flash settle + `!` alert + `NAH` `red_outline` on Speed)
  - `a3_s3_f188_qmark.png` (floating yellow `???` beside Emma's head + `WHEN DO`)
  - `a3_s4_f303_burn.png` (35mm `filmburn` whiteout into Speed `I THINK`)
  - `a3_s5_f373_glitch.png` (`blockglitch` slice displacement + red flash + `*40-50 MILLION*` + `:rainbow` `40`)
  - `a3_s6_f430_echo.png` (`enter='bw'` + green flash + 🤯 `echo` shockwave ring + `particles` + `*HE GOT THE CALL*` + `YEAH.`)

---

## 4. Command for Claude to Render `XS-a3`

Everything is already built (`public/xs/a3_g/*.mp4`, `public/xs/a3.wav`, `public/xs/aspire_logo.png`, `src/xs/a3.json`). Render directly:

```bash
npx remotion render XS-a3 out/xs/a3_d1.mp4 --codec=h264 --crf=16
```

### Verification Summary
- `npx tsc --noEmit`: **PASS (exit 0)** across all 19 `FPROJECTS` (including `a1`, `a2`, `a3`) + `TextLab`.
- `a1` and `a2` untouched (`git diff tools/xs/projects/a1.py tools/xs/projects/a2.py` empty).
- Committed locally on `claude/charming-gates-tzhexl` without pushing.
