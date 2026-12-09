# Handoff 2 to Claude: deagzzzshorts Pass 2 Deep Kit + Aspire / IShowSpeed Pick #1 (`a1`)

All Pass 2 deep analysis (`tutorial.mp4` + all 7 `@deagzzzshorts` videos `short1.mp4`–`short7.mp4`), asset sourcing/verification, Remotion/Python kit upgrades, and Aspire with Emma Grede (IShowSpeed episode) clip selection & project build are complete, type-checked, visually verified with side-by-side stills in `out/deagzzz_verify2/`, and committed on the current branch (not pushed). **No final `.mp4` video was rendered — ready for Claude to render.**

---

## 1. Part A — Deep Style Analysis & Kit Upgrades

### Key Pass 2 Discoveries & Code Fixes
1. **Moving White Shine INSIDE Colored Letters (`src/xs/textStyle.tsx`):**
   - Corrected Pass 1's removal of `shine`. 60 fps 4× zoomed strips & kymographs on `short1` (`ISHOWSPEED IN WWE`, `RKO ON THE TABLE!`), `short5` (`*MEANWHILE SPEED DAD*`, `I'M PROUD OF YOU MAN`), and `short7` (`YO LOOK AT THAT`) proved independent slanted white glints moving strictly inside colored letters (whiteness boost `+0.61–0.69`, streak FWHM `24–46 px` @ 1080w, angle `~105°`, background correlation only `0.09–0.20`).
   - Re-enabled & upgraded dual-layer slanted moving white shine (`shine: 0.86`, `shinePeriod: 320`, `shineWidth: 0.24`, `shineSpeed: 120`, `shineAngle: 105`, clipped strictly to non-white solid colored text) + AE `Bevel Alpha 2` top specular rim (`bevel: 0.24`, verified in `tut_ec_343s.png`).
   - Verified side-by-side in `out/deagzzz_verify2/v1_shine_rubik_s1_t0.png`, `v1_shine_rubik_s1_t1.png`, and `v2_shine_lemonmilk_s5.png`.
2. **All 4 Verified Fonts Wired (`src/xs/textStyle.tsx`, `public/fonts/`):**
   - **`LEMON MILK`** (`Bold`, `Bold Italic`, `Medium`) — primary captions, speech, outlined emphasis (`public/fonts/lemonmilk/`).
   - **`Rubik`** (`700`, `800`, `900`, normal + italic, **SIL OFL 1.1**) — `short1` titles/actions, `short3`/`short7` outros, `@DEAGZZZSHORTS` watermark (`public/fonts/rubik/`).
   - **`Luckiest Guy`** (`400`, **Apache 2.0**) — `*FLASHBACK*` badge in `short4` (`public/fonts/luckiestguy/`, 100% pixel-verified in `out/deagzzz_verify2/v3_flashback_s4.png`).
   - **`Pricedown`** — GTA V `wasted` stamp in `short6` (documented in `ASSETS.md`).
   - Added `resolveFont(preset)` (`'lemonmilk' | 'rubik' | 'rubik_black' | 'luckiest'`) + hollow white-stroked emphasis (`white_outline` / `hollow`, verified against `short7` `PROFESSIONALS` in `out/deagzzz_verify2/v3_hollow_s7.png`).
3. **Histogram-Calibrated `GRADE = 'deagzzz'` (`tools/xs/build_xsf.py`):**
   - Measured luminance histograms, saturation, black floor, and Laplacian sharpness across all 7 shorts vs neutral raw studio/vlog sources (`footage/deagzzz/deep2/grade_report.json`).
   - Updated `DEAGZZZ_GRADE` to match AE `Fast Blur -> BCC Unsharp Mask (R=10) -> S_Sharpen` + black anchoring while keeping skin tones natural. Verified side-by-side on Aspire studio footage in `out/deagzzz_verify2/v4_grade_compare.png`.
4. **Verified SFX Kit (`public/xs/sfx/deagzzz/`):**
   - All 12 SFX verified via baseline-subtracted delta-spectrogram (`delta_r` up to `0.802`) and raw log-spectrogram (`spec_r` up to `0.914`) cross-correlation against `htdemucs` `no_vocals.wav` stems across all 7 shorts + tutorial (`footage/deagzzz/deep2/sfx_verified.json`). Wired into `AUTO_SFX` in `build_xsf.py` (still `False` by default).
5. **7-for-7 Background Music IDs (`shazamio` on `no_vocals.wav`):**
   - `short2`, `short3`, `short4`: `yung kai — blue (slowed down)` *(already in `BGSONGS/`)*
   - `short5`: `Ravyn Lenae — Love Me Not` *(already in `BGSONGS/`)*
   - `short1` (`VOCE NA MIRA (Slowed)`), `short6` (`PASSO BEM SOLTO (Mega Slowed)`), `short7` & `tutorial` (`Montagem Lunar Celestia 1.0 (Slowed)`): listed in [`analysis/deagzzz/NEED_FILES.md`](NEED_FILES.md) (no YouTube music downloads).
6. **New Pass 2 Overlays in `src/xs/XSF.tsx`:**
   - `lightleak` (`gold` / `pink` / `cyan` film burns, `0.25–0.48 s`), `flare` (anamorphic horizontal flare + bokeh dust particles), `whipblur` (zoom/directional blur pulse in `CamFX`), `alert` (red `!` pop-bounce), `hearts` (pixelated Minecraft hearts row with optional `drain`), and `watermark` (dual-pass boosted legible brand logo overlay for `xs/aspire_logo.png`).

### Documentation Updated / Created
- [`analysis/DEAGZZZ_STYLE.md`](../DEAGZZZ_STYLE.md) — Pass 2 complete spec across tutorial + all 7 shorts with frame/timestamp citations.
- [`analysis/deagzzz/ASSETS.md`](ASSETS.md) — Every font, SFX (with `delta_r` / `spec_r` match scores), overlay, and song with source URL, license, and local path.
- [`analysis/deagzzz/NEED_FILES.md`](NEED_FILES.md) — Updated with the 3 missing phonk tracks (and confirmed the 2 heartfelt tracks already in `BGSONGS/`).
- [`analysis/deagzzz/PROGRESS.md`](PROGRESS.md) — Complete session progress log.

---

## 2. Part B — Aspire with Emma Grede (IShowSpeed Episode)

### Analysis & Ranked Picks
- Full `medium.en` word-level transcript (`1,280` segments): `footage/aspire/ep.words.json`
- Loudness & laughter spike curve (`0.5 s` windows): `footage/aspire/ep_energy.json`
- Top 5 ranked viral candidates (20–35 s each, 100% brand-safe, standalone, zero rage bait): [`analysis/aspire/PICKS.md`](../aspire/PICKS.md)
  1. **Pick #1 (`a1.py`):** *"1 Million Subscribers in Literally One Week"* (`33:18.08–33:44.92` + kicker `34:00.48–34:03.18`, **`29.53 s`**) — archival 16yo bedroom `975,891` live sub counter B-roll + Emma's hilarious *"I need to do a backflip!"* reaction.
  2. **Pick #2:** *"6 Figures at 15 — And He Only Bought 2 Cars"* (`38:20.85–39:18.35`, `~32.6 s`)
  3. **Pick #3:** *"You Need 40–50M Subs for the YouTube CEO to Call You"* (`34:21.95–34:43.20`, `21.25 s`)
  4. **Pick #4:** *"Bought My Mom a House First — Money Doesn't Turn Me On"* (`39:45.10–40:26.95`, `~32.8 s`)
  5. **Pick #5:** *"Classical Music at the Gym & Watching Anime (Rapid Fire)"* (`57:53.55–58:22.40`, `28.85 s`)

### Ready-to-Render Project: `tools/xs/projects/a1.py` (`XS-a1`)
- **Pre-built & registered:** `src/xs/a1.json` (`708` frames @ `23.976 fps` = `29.53 s`, `21` captions, `11` FX events, `12` graded clips in `public/xs/a1_g/`, mixed audio in `public/xs/a1.wav`), registered in `src/xs/XSF.tsx` as `FPROJECTS.a1` (`XS-a1`).
- **Exact word-gap `aud` pins:**
  - Seg 0: `(1998.08, 2024.92, 'pin_in', 'pin_out')` — pinned inside `-97.3 dB` and `-101.8 dB` studio silence gaps.
  - Seg 1: `(2040.48, 2043.18, 'pin_in', 'pin_out')` — pinned inside `-102.1 dB` and `-96.1 dB` studio silence gaps.
- **Aspire logo watermark:** `public/xs/aspire_logo.png` (copied from `footage/aspire/logo/aspire1.png`, gitignored), rendered via `kind='watermark'` at `x=755, y=56, width=280, boost=True` — clearly visible over both dark studio and bright bedroom B-roll.
- **Music balance:** `Ravyn Lenae - Love Me Not (Lyrics).mp3` (from `27.1 s`), auto-leveled at **`rel_db = -15`** (voice `-15.2 LUFS`, song gain `0.0891`) so music never drowns dialogue.
- **Visual stills already verified in `out/deagzzz_verify2/`:**
  - `a1_f000_open.png` (clean frame 0, fixed top title, crisp Aspire logo, graded Emma close-up)
  - `a1_f135_broll.png` (unclipped `975,891` live sub counter pan + `*16 YEARS OLD*` in Luckiest Guy + legible Aspire logo over bright wall)
  - `a1_f238_oneweek.png` (red flash + `*IN 7 DAYS*` Rubik Bold Italic + red_outline `ONE`)
  - `a1_f462_backflip.png` (warm gold lightleak + `*NEEDS A BACKFLIP*` + Speed beaming smile)
  - `a1_f690_2m.png` (green flash + `*1 MONTH LATER: 2M*` hue-shift + `I HIT 2`)

---

## 3. Commands for Claude to Render `XS-a1`

Everything is already built (`public/xs/a1_g/*.mp4`, `public/xs/a1.wav`, `public/xs/aspire_logo.png`, `src/xs/a1.json`). To render the final video directly:

```bash
npx remotion render XS-a1 out/a1.mp4 --codec=h264 --crf=16
```

If you tweak `tools/xs/projects/a1.py` first, rebuild before rendering:

```bash
python3 tools/xs/build_xsf.py tools/xs/projects/a1.py
npx remotion render XS-a1 out/a1.mp4 --codec=h264 --crf=16
```

### Verification Summary
- `npx tsc --noEmit`: **PASS (exit 0)** across all 17 `FPROJECTS` (including `a1`) + `TextLab`.
- 12 verification stills saved & inspected in `out/deagzzz_verify2/`.
- Git commit created on current branch without pushing; zero media/secrets committed.
