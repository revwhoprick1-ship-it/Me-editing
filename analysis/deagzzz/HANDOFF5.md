# Handoff 5 to Claude: Myinstants-Only SFX Kit (`public/xs/sfx/mi/`) + Builder Guard + `a3` Rebuild

All requirements of `analysis/NEON_TASK_5.md` are complete: full SFX provenance audit, 17 real `myinstants.com` SFX downloaded and spectrogram-verified into `public/xs/sfx/mi/`, `tools/xs/build_xsf.py` and `tools/xs/projects/a3.py` rewired to `public/xs/sfx/mi/` only with a runtime path guard, all 15 non-myinstants (Mixkit) files deleted from `public/xs/sfx/deagzzz/`, `tools/xs/get_assets.sh` and style docs updated, `a3` rebuilt (`public/xs/a3.wav` + `src/xs/a3.json`), `npx tsc --noEmit` passing (exit 0), and committed locally (not pushed). **Claude's visual FX edits to `a3.py` (removal of banned end particles/emoji/flare and 19.50 s sparkle) were preserved untouched; `a1` and `a2` were NOT touched; NO `.mp4` render was performed.**

---

## 1. Full Provenance Audit (Before Rewire)

**Synthesis check (explicit verdict):** **ZERO** SFX files in `public/xs/sfx/deagzzz/`, `tools/xs/build_xsf.py`, `tools/xs/projects/a3.py`, or `public/xs/sfx/` were made, generated, or synthesized with `ffmpeg` (`aevalsrc`, `anoisesrc`, `sine`), `numpy`, or any synth. Local system `ffmpeg` is `6.1.1` (`libavcodec 60.31.102`, `LAME3.100`), whereas every audited file carried third-party download encoder signatures (`LAME3.99r` VBR 95–294 kbps for Mixkit previews, `Lavf57.83.100` / `Lavf58.29.100` 128 kbps for Myinstants, or Adobe Media Encoder / ReplayKit / GarageBand tags for `EDITING RESOURCES`).

**However, 15 of 18 files in `public/xs/sfx/deagzzz/` were from Mixkit (not myinstants.com), and 2 files in `build_xsf.py`'s legacy `AUTO_SFX=True` branch (`riser.mp3`, `shock.mp3`) were from the `EDITING RESOURCES` Google Drive pack:**

### A. `public/xs/sfx/deagzzz/` (18 files audited)

| File | True Origin | Encoder / Metadata Proof | Synthesized? | Referenced By (Before) | Action Taken |
|---|---|---|---|---|---|
| `bell_ding.mp3` | Mixkit (`mixkit.co/free-sound-effects/bell/`) | `LAME3.99r` VBR 233k, 0.522 s | No | `build_xsf.py` (`deagzzz`), `a3.py` | **Deleted** -> `mi/bell.mp3` |
| `boing_pop.mp3` | Mixkit ID `616` | `LAME3.99r` VBR 235k, 1.254 s | No | `build_xsf.py` (`deagzzz`), `a3.py` | **Deleted** -> `mi/boing.mp3` |
| `bubble_pop.mp3` | Mixkit ID `2354` | `LAME3.99r`, `TSS=Logic Pro 9.1.8`, 1.097 s | No | `build_xsf.py` (`deagzzz`), `a3.py` | **Deleted** -> `mi/pop_bubble.mp3` |
| `camera_shutter.mp3` | Mixkit (`mixkit.co/free-sound-effects/camera/`) | `LAME3.99r` VBR 233k, 1.071 s | No | `build_xsf.py` (both), `a3.py` | **Deleted** -> `mi/camera_flash.mp3` |
| `camflash_mi.mp3` | **myinstants.com** (`camera-flash-sound-effect.mp3`) | `Lavf58.29.100` 128k, `mp42`, 2.064 s | No | *(unreferenced by `build_xsf.py`/`a3.py`)* | Kept in `mi/camera_flash.mp3` |
| `chime_bright.mp3` | Mixkit ID `933` | `LAME3.99r` VBR 248k, 3.396 s | No | `build_xsf.py` (`deagzzz`), `a3.py` | **Deleted** -> `mi/ding.mp3` |
| `ding_mi.mp3` | **myinstants.com** (`ding-sound-effect_2.mp3`) | `Lavf57.83.100` 128k, `mp42`, 2.978 s | No | `build_xsf.py` (legacy `else:`) | Kept in `mi/ding.mp3` |
| `film_burn.mp3` | Mixkit ID `1348` | `LAME3.99r` VBR 245k, 2.194 s | No | `build_xsf.py` (`deagzzz`), `a3.py` | **Deleted** -> `mi/film_burn.mp3` |
| `glitch_static.mp3` | Mixkit (`mixkit.co/free-sound-effects/glitch/`) | `LAME3.99r` VBR 191k, 1.985 s | No | `build_xsf.py` (both), `a3.py` | **Deleted** -> `mi/glitch_static.mp3` |
| `impact_thud.mp3` | Mixkit (`mixkit.co/free-sound-effects/impact/`) | `LAME3.99r` VBR 144k, 1.515 s | No | `build_xsf.py` (legacy `else:`) | **Deleted** -> `mi/impact_thud.mp3` |
| `pop_click.mp3` | Mixkit (`mixkit.co/free-sound-effects/pop/`) | `LAME3.99r` VBR 241k, 2.377 s | No | `build_xsf.py` (legacy `else:`) | **Deleted** -> `mi/pop_bubble.mp3` |
| `sparkle_chime.mp3` | Mixkit (`mixkit.co/free-sound-effects/magic/`) | `LAME3.99r` VBR 260k, 1.985 s | No | `build_xsf.py` (both), `a3.py` | **Deleted** -> `mi/chime_sparkle.mp3` |
| `sub_drop.mp3` | Mixkit ID `1492` | `LAME3.99r` VBR 258k, 1.384 s | No | `build_xsf.py` (`deagzzz`), `a3.py` | **Deleted** -> `mi/sub_drop.mp3` |
| `swoosh_air.mp3` | Mixkit (`mixkit.co/free-sound-effects/whoosh/`) | `LAME3.99r` VBR 288k, 0.235 s | No | `build_xsf.py` (both), `a3.py` | **Deleted** -> `mi/swoosh.mp3` |
| `type_tick.mp3` | Mixkit ID `1133` | `LAME3.99r` VBR 294k, 0.392 s | No | `build_xsf.py` (`deagzzz`) | **Deleted** -> `mi/typing_tick.mp3` |
| `vineboom_mi.mp3` | **myinstants.com** (`vine-boom.mp3`) | `Lavf57.83.100` 128k, `title=BOOM`, `artist=VINE` | No | `build_xsf.py` (both), `a3.py` | Kept in `mi/vine_boom.mp3` |
| `whoosh_deep.mp3` | Mixkit (`mixkit.co/free-sound-effects/whoosh/`) | `LAME3.99r` VBR 257k, 1.149 s | No | *(unused in `a3`)* | **Deleted** -> `mi/whoosh_deep.mp3` |
| `whoosh_fast.mp3` | Mixkit (`mixkit.co/free-sound-effects/whoosh/`) | `LAME3.99r` VBR 244k, 2.351 s | No | `build_xsf.py` (both), `a3.py` | **Deleted** -> `mi/whoosh_fast.mp3` |

### B. Other Paths Previously Referenced by `tools/xs/build_xsf.py` (legacy `AUTO_SFX=True` `else:` branch)

| File | True Origin | Synthesized? | Action Taken |
|---|---|---|---|
| `public/xs/sfx/riser.mp3` | `EDITING RESOURCES/riser sfx.mp3` (Adobe Media Encoder 2025 Free SFX Pack XMP) | No | Rewired -> `public/xs/sfx/mi/riser.mp3` |
| `public/xs/sfx/shock.mp3` | `EDITING RESOURCES/shock sfx.mp3` (`Lavf57.83.100`, `dash/iso6mp41`) | No | Rewired -> `public/xs/sfx/mi/shock.mp3` |

---

## 2. Verified `myinstants.com` SFX Catalog (`public/xs/sfx/mi/`)

Every file below was downloaded directly from `https://www.myinstants.com/media/sounds/<file>.mp3`, verified with `ffprobe` (valid MP3, crisp onset), and scored via 40-band log-spectrogram cross-correlation (`delta_r` = baseline-subtracted delta spectrogram correlation; `spec_r` = raw log-spectrogram correlation; ±200 ms alignment search) against `htdemucs` `no_vocals.wav` stems from `footage/deagzzz/short1..7.mp4` and `footage/deagzzz/ref_fx.mp4`.

| # | Role | Local File (`public/xs/sfx/mi/`) | Direct Myinstants URL | Dur / Onset | Role Anchor Score (`delta_r` / `spec_r`) | Best Cross-Ref (`delta_r` / `max_sr`) | Reference Match Notes |
|---:|---|---|---|---|---|---|---|
| 1 | **Sub drop** | `sub_drop.mp3` | `https://www.myinstants.com/media/sounds/sub-drop-808.mp3` | `2.01 s` / `0.00 s` | **`0.374` / `0.939`** (`ref_fx@2.07s`) | `0.500` / `0.952` | Clean 50 Hz 808 sub drop, instant attack |
| 2 | **Whoosh (fast)** | `whoosh_fast.mp3` | `https://www.myinstants.com/media/sounds/whoosh-clean.mp3` | `0.48 s` / `0.07 s` | **`0.577` / `0.709`** (`short2@57.00s`) | `0.679` / `0.777` | Crisp `0.48 s` whip-blur transition whoosh |
| 3 | **Whoosh (deep)** | `whoosh_deep.mp3` | `https://www.myinstants.com/media/sounds/whoosh-1.mp3` | `1.59 s` / `0.04 s` | **`0.719` / `0.801`** (`short6@44.50s`) | `0.719` / `0.939` | Deep 89 Hz cinematic whoosh (`kit_r = 0.892`) |
| 4 | **Swoosh** | `swoosh.mp3` | `https://www.myinstants.com/media/sounds/swoosh-sound-effects.mp3` | `0.36 s` / `0.06 s` | **`0.495` / `0.289`** (`short4@7.65s`) | `0.660` / `0.615` | **Byte-for-byte match** to `public/xs/sfx/swoosh.mp3` (`ref_fx` `0.55–0.63`) |
| 5 | **Camera flash / shutter** | `camera_flash.mp3` | `https://www.myinstants.com/media/sounds/camera-flash-sound-effect.mp3` | `2.06 s` / `0.12 s` | **`0.561` / `0.491`** (`short2@5.13s`) | `0.582` / `0.760` | **Byte-for-byte match** to deagzzz `tutorial.mp4 @ 10:52` (`camflash_mi.mp3`, `0.640` in `ASSETS.md`) |
| 6 | **Ding** | `ding.mp3` | `https://www.myinstants.com/media/sounds/ding-sound-effect_2.mp3` | `2.98 s` / `0.14 s` | **`0.266`** (`ref_fx@19.01s`), **`0.626`** (`short4@33.00s`) | `0.415` / `0.176` | **Byte-for-byte match** to `ding_mi.mp3`; exact `2645 Hz` green-flash ding in `ref_fx` & `short4` |
| 7 | **Bell** | `bell.mp3` | `https://www.myinstants.com/media/sounds/service-bell-scr.mp3` | `3.79 s` / `0.06 s` | **`0.462`** (`short7@7.12s`) | `0.631` / `0.311` | Metallic service desk bell (`3.7 kHz`), yellow flash / milestone |
| 8 | **Chime / sparkle** | `chime_sparkle.mp3` | `https://www.myinstants.com/media/sounds/sparkle-sound-effect.mp3` | `6.17 s` / `0.13 s` | **`0.385` / `0.255`** (`short1@28.95s`) | `0.498` / `0.410` | Bright shimmering sparkle (`5.4 kHz`), cyan/pink flashes |
| 9 | **Pop / bubble** | `pop_bubble.mp3` | `https://www.myinstants.com/media/sounds/pop-sound-effect_AsEdnw2.mp3` | `0.73 s` / `0.02 s` | **`0.467` / `0.387`** (`short5@21.50s`) | `0.600` / `0.572` | Crisp UI/bubble pop (`kit_r = 0.744`), instant `0.02 s` attack |
| 10 | **Boing** | `boing.mp3` | `https://www.myinstants.com/media/sounds/boing_lmke36X.mp3` | `0.94 s` / `0.00 s` | **`0.446`** (`ref_fx@10.51s`), **`0.468`** (v1) | `0.626` / `0.587` | Classic cartoon spring boing (`1.2 kHz`), `0.00 s` onset (`???` alert) |
| 11 | **Typing tick** | `typing_tick.mp3` | `https://www.myinstants.com/media/sounds/wii-keyboard-click-3.mp3` | `0.18 s` / `0.00 s` | **`0.487` / `0.346`** (`ref_fx@20.15s`) | `0.487` / `0.417` | Single crisp `0.12 s` keystroke tick (`2.6 kHz`), ideal for rapid `0.11 s` typing ticks |
| 12 | **Glitch / static** | `glitch_static.mp3` | `https://www.myinstants.com/media/sounds/glitch-gameboy-xc.mp3` | `0.82 s` / `0.13 s` | **`0.415` / `0.291`** (`short7@13.20s`) | `0.613` / `0.388` | Crisp high-freq (`4.3 kHz`) digital glitch/static burst (`blockglitch` / `glitch`) |
| 13 | **Film burn / fire whoosh** | `film_burn.mp3` | `https://www.myinstants.com/media/sounds/flamewhoosh.mp3` | `3.61 s` / `0.13 s` | **`0.629` / `0.756`** (`short6@44.50s`) | `0.629` / `0.855` | Warm flame whoosh (`kit_r = 0.669`), matches `short6` & `ref_fx` film burns |
| 14 | **Impact / thud** | `impact_thud.mp3` | `https://www.myinstants.com/media/sounds/thud-sfx.mp3` | `0.37 s` / `0.03 s` | **`0.601` / `0.838`** (`short1@7.02s`) | `0.601` / `0.838` | Punchy `0.33 s` low thud (`69 Hz`), instant `0.03 s` hit |
| 15 | **Vine boom** | `vine_boom.mp3` | `https://www.myinstants.com/media/sounds/vine-boom.mp3` | `1.31 s` / `0.09 s` | **`0.397` / `0.873`** (`short1@36.18s`), **`0.752`/`0.889`** | `0.448` / `0.950` | **Byte-for-byte match** to `vineboom_mi.mp3` (canonical Vine Boom) |
| 16 | **Riser** *(legacy auto-pair)* | `riser.mp3` | `https://www.myinstants.com/media/sounds/riser-suspense.mp3` | `2.88 s` / `1.88 s` | **`0.366` / `0.919`** (`short3@23.00s`) | `0.387` / `0.949` | Suspense riser (`kit_r = 0.731`) for legacy `AUTO_SFX=True` |
| 17 | **Shock** *(legacy auto-pair)* | `shock.mp3` | `https://www.myinstants.com/media/sounds/vine-shock.mp3` | `0.63 s` / `0.01 s` | **`0.348` / `0.658`** (`short7@0.55s`) | `0.520` / `0.807` | Punchy shock hit (`kit_r = 0.730`) for legacy `AUTO_SFX=True` |

---

## 3. Code, Script & Documentation Updates

- **`tools/xs/build_xsf.py`**:
  - Rewired `AUTO_SFX == 'deagzzz'` and legacy `AUTO_SFX` `else:` branch to use ONLY `MI = 'public/xs/sfx/mi/'`.
  - Added an airtight path guard right before mixing `P.SFX` that normalizes and resolves every `s['src']` (`os.path.normpath` + `os.path.realpath` + `os.path.commonpath`) and raises `ValueError` if any SFX path falls outside `public/xs/sfx/mi/` (and `FileNotFoundError` if missing).
- **`tools/xs/projects/a3.py`**:
  - Rewired only lines 124–143 (`MI = 'public/xs/sfx/mi/'` for all 16 curated SFX entries).
  - Zero visual FX lines touched; Claude's removal of end particles, exploding-head emoji, flare, and 19.50 s sparkle was preserved 100%.
- **`public/xs/sfx/deagzzz/`**:
  - Deleted all 15 non-myinstants (Mixkit) files (`bell_ding.mp3`, `boing_pop.mp3`, `bubble_pop.mp3`, `camera_shutter.mp3`, `chime_bright.mp3`, `film_burn.mp3`, `glitch_static.mp3`, `impact_thud.mp3`, `pop_click.mp3`, `sparkle_chime.mp3`, `sub_drop.mp3`, `swoosh_air.mp3`, `type_tick.mp3`, `whoosh_deep.mp3`, `whoosh_fast.mp3`).
- **`tools/xs/get_assets.sh`**:
  - Added `mkdir -p public/xs/sfx/mi` and all 17 exact `https://www.myinstants.com/media/sounds/<file>.mp3` downloads into `public/xs/sfx/mi/`. Validated with `bash -n`.
- **Docs updated**:
  - `analysis/deagzzz/ASSETS.md` — replaced Section 2 with the verified `public/xs/sfx/mi/` table and standing rule.
  - `analysis/VVER2_STYLE.md` — added **"SFX: myinstants.com only, never generated."** under `## Sound`.
  - `analysis/DEAGZZZ_STYLE.md` — added **"SFX: myinstants.com only, never generated."** under Section 5 and Standing Preferences.

---

## 4. Verification Summary

- **`python3 tools/xs/build_xsf.py tools/xs/projects/a3.py`**: **PASS** (`auto sfx 7`, total 23 myinstants SFX hits, `voice -15.2 LUFS`, `music gain 0.1047`, `graded 9 clips`, `a3 frames 494 (20.60s) caps 18 events 24 clips 9`).
- **Audio loudness (`public/xs/a3.wav` via `ebur128`)**: `I = -13.4 LUFS`, `LRA = 3.0 LU`, `True Peak = -1.5 dBFS` (broadcast clean, zero clipping).
- **Guard test**: Passed a temporary project pointing at `public/xs/sfx/deagzzz/vineboom_mi.mp3` -> **PASS** (`exit 1`, `ValueError: SFX path must be inside public/xs/sfx/mi/ (myinstants.com only, never generated): public/xs/sfx/deagzzz/vineboom_mi.mp3`).
- **`src/xs/a3.json` FX check**: 24 events — confirmed **zero** `particles`, `emoji`, or `flare` events.
- **`npx tsc --noEmit`**: **PASS (exit 0)**.
- **Scope check**: `a1.py` and `a2.py` untouched; no `.mp4` rendered; committed locally (no push).

Ready for Claude to render `XS-a3`:
```bash
npx remotion render XS-a3 out/xs/a3_d1.mp4 --codec=h264 --crf=16
```
