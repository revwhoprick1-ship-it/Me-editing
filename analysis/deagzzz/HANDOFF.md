# Handoff to Claude: deagzzzshorts Style Upgrade in VVER2

All frame-level analysis of `footage/deagzzz/tutorial.mp4` (`rKJALimK9mo`) and the 3 top `@deagzzzshorts` videos (`short1.mp4`–`short3.mp4`) is documented in [`analysis/DEAGZZZ_STYLE.md`](../DEAGZZZ_STYLE.md), and the VVER2 gaps have been fixed across `src/xs/textStyle.tsx`, `src/xs/XSF.tsx`, and `tools/xs/build_xsf.py`.

---

## 1. What Changed

### [`src/xs/textStyle.tsx`](../../src/xs/textStyle.tsx)
- **Vertical `S_Gradient` fill (`180deg`):** Replaced the washed-out left-to-right per-letter gradient (`100deg`, `letterLight: 0.72`) with the tutorial's vertical top-to-bottom gradient (`pale top -> vivid fill bottom`), matching AE `S_Gradient`.
- **Two-tier black drop shadow + `Deep Glow 3`:** Removed the blocky 4-step dark 3D extrude and dark stroke. Replaced with the tutorial's exact two-tier black shadow (tight `135°` down-right shadow + wide soft ambient black backing cushion) plus multi-radius optical own-color glow. Text now pops cleanly over bright highlights (e.g., light fixtures/windows) with zero muddy outline.
- **Removed sliding white shine bar:** Disabled `shine` by default (`shine: 0`) since neither the tutorial nor the 3 shorts use it.
- **Signature red-fill + `4 px` white stroke emphasis:** Added `outline` / `red_outline` (and `<color>_outline` or `:outline` suffix) rendering vivid red/accent fill + crisp `3.5 px` white `Stroke Over Fill` + red glow (`NO WAY`, `MADE THIS WAFFLE`, `A PICTURE`).
- **Italic & size/palette calibration:** Default font size bumped `53 -> 60 px` (tracking `0.08`, leading `1.12`), vivid deagzzz palette (`yellow: #fdf418`, `green: #1cfb14`, `red: #ff2e16`, `cyan: #2cf2ff`, `pink: #ff4df0`, `orange: #ff7b1c`), and per-word/per-line `LEMON MILK Bold Italic` support (`:italic` suffix or `italic={true}`).

### [`src/xs/XSF.tsx`](../../src/xs/XSF.tsx)
- **Upgraded `Captions`:** Soft 3-frame per-word fade-in with subtle blur settle, Easy Ease phrase scale-in (`93% -> 100%`), subtle organic float (`BCC+Camera Shake` drift, suppressed during first 1.0 s), and clean exit fade-out.
- **Upgraded `Action` (`kind='action'`):** Defaults to `Bold Italic` (matching all 3 shorts). Now supports:
  - `anim`: `'type'` (AE `Fade Up Characters`, default), `'pop'` (tutorial's 4-keyframe elastic bounce `40% -> 150% -> 90% -> 100%` over `0.25 s`, auto-clamped so wide lines stay inside frame), or `'fade'`.
  - `shake`: `True` or numeric multiplier (tutorial's `S_Shake`, `20 Hz` damped shake + motion blur).
  - `hueShift`: degrees (tutorial's `Hue/Saturation` continuous color shift, e.g., `85` turns yellow -> neon green across the action's lifetime).
  - `outline`: `True` for white-stroked emphasis; `pts` for face-tracked floating captions.
- **Upgraded `ClipView` & `CamFX`:**
  - Smoother `~0.46 s` B&W+blur shot entrance (measured on `short3` `35.2 s`).
  - `enter: 'white'` now includes the tutorial's pure-white exponential ease-out solid flash.
  - Front-loaded exponential ease-out shot push-in (matching AE Speed Graph `102% -> 110%`), plus optional `float: True` subtle handheld drift (automatically disabled in first 1.0 s).
  - Color flashes now trigger a brief synced impact blur decay in `CamFX` and settle in `~0.45 s`.
- **Upgraded `Title`:** Keeps standing preference (fixed on top, zero animation on frame 0). Now supports `^word` for signature red-fill + white-stroke emphasis alongside `~word` for accent color.
- **New FX kinds:**
  - `whiteflash`: Pure `#FFFFFF` solid with steep exponential ease-out (`0.23–0.35 s`).
  - `spotlight`: Circular feathered mask dimming the background outside `(x, y, rx, ry)` to `50%` brightness (tutorial `04:27–04:53`).
  - `arrow`: Curved red sticker arrow with crisp white outline, red glow, pop-in, rotation/flip (tutorial `04:53–05:04`, `short1` `10.5 s`).
  - `label`: Glowing `Bold Italic` name + matching glowing downward triangle (`▼`), static or face-tracked (`short1` `29–30 s`, `short2` `0.5 s`).
  - `glitch`: Brief VHS horizontal scanline/RGB burst (`short3` `10.0 s`).

### [`tools/xs/build_xsf.py`](../../tools/xs/build_xsf.py)
- **`GRADE = 'deagzzz'` preset:** Resolves to `DEAGZZZ_GRADE` (light `hqdn3d` denoise + S-curve contrast/saturation + large-radius clarity `unsharp` + `cas`, approximating Topaz Proteus + AE `Fast Blur / Unsharp Mask / S_Sharpen`). Explicit ffmpeg filter strings still work unchanged.
- **Punctuation-tolerant `COLORS` lookup:** Fixed bug where `COLORS` keys containing punctuation (like `c1.py`'s `'TRANSITION.'`, `'EDIT.'`, `'READY?'`) were previously missed after stripping punctuation.
- **Generalized keyframe & auto face-tracking:** Source-space `keys=[[t, sx, sy], ...]` now works on `circle`, `spotlight`, `arrow`, `label`, and `action`. Alternatively, set `track='face'` with optional `offset=[dx, dy]` (output px) to auto-track the biggest face with `yunet.onnx`.
- **Segment helpers:** `float=True` (subtle handheld drift), `zoom=0.08` (override exponential push-in), `freeze=True|'last'` (freeze frame), `slowmo=3.0` (frame-blended slow-mo), and `CAP_STYLE = dict(italic=..., size=...)`.
- **First-second safety guard:** `enter` transitions starting within `< 1.0 s` are automatically suppressed unless `ALLOW_EARLY_FX = True`.
- **`AUTO_SFX`:** Automatically pairs `whiteflash` with `camflash.mp3` when `AUTO_SFX = True`.

---

## 2. How to Use the New Features in a Project File (`.py`)

```python
# Optional quality preset (Topaz + AE clarity approximation)
GRADE = 'deagzzz'

# Optional global caption style override (defaults: upright Bold, 60 px)
CAP_STYLE = dict(italic=False, size=60)

# Word color tokens in COLORS (punctuation-safe!)
# Append '_outline' or ':outline' for red-fill + 4px white stroke; ':italic' for Bold Italic
COLORS = {
    'TRANSITION': 'pink',
    'NO': 'red_outline',
    'WAY': 'red_outline',
    'EAT': 'green:italic',
    'GLAM': 'yellow',
    'RHYMED': 'cyan',
}

# Top hook title: ~word = accent color, ^word = signature red-fill + 4px white stroke
GLOBAL_FX = [
    dict(kind='title', f0=0, text='COCO JONES TRIED THE | ^TRANSITION ~TREND', color='pink', y=200),
]

SEGS = [
    dict(
        aud=[(1.20, 12.40, 'pin_in', 'pin_out')],
        v=[('sync', 'face', 640, 1.0)],
        float=True,  # optional subtle handheld drift (auto-off during first 1.0 s)
        fx=[
            # 1) Circular spotlight dim (static output px OR track='face' OR source keys)
            dict(kind='spotlight', at=4.0, dur=1.8, track='face', rx=300, ry=300, dim=0.52, feather=14),

            # 2) Curved red sticker arrow pointing at subject (rot in deg; flip=True mirrors curve)
            dict(kind='arrow', at=4.0, dur=1.8, x=760, y=980, rot=-140, size=230),

            # 3) Person label with glowing down-triangle above tracked face
            dict(kind='label', at=4.0, dur=1.8, track='face', offset=[0, -240], text='COCO JONES', color='cyan'),

            # 4) Pop-bounce + continuous Hue/Saturation color-shift action (yellow -> neon green)
            dict(kind='action', at=4.2, dur=1.5, text='*WAIT FOR IT*', color='yellow',
                 anim='pop', hueShift=85, y=1300),

            # 5) Impact-shaken exclamation text (tutorial S_Shake)
            dict(kind='action', at=8.45, dur=1.2, text='*OH MY GOD!*', color='red',
                 anim='pop', shake=True, y=1300),

            # 6) Tutorial white-solid exponential flash (pair with camflash.mp3 in SFX)
            dict(kind='whiteflash', at=8.40, dur=0.30),

            # 7) Brief VHS/scanline glitch burst (optional on time skips)
            dict(kind='glitch', at=10.5, dur=0.18),
        ],
    ),
]
```

> **Tip on `spotlight` / `arrow` / `label` timing:** Keep all FX at `at >= 1.0` in segment 0 so the opening second stays completely clean per standing preferences.

---

## 3. Verification Already Completed

- `npx tsc --noEmit` — **passed (exit 0)** across all 15 existing `FPROJECTS` (`m1`–`m6`, `m2b`, `b1`–`b5`, `c1`, `e1`, `r1`) + `TextLab`.
- `python3 tools/xs/build_xsf.py tools/xs/projects/c1.py` — **passed (exit 0)**, rebuilt `src/xs/c1.json` (463 frames, 19.31 s, 14 caps, 3 events, 2 clips).
- Rendered side-by-side stills in `out/deagzzz_verify/` (gitignored):
  - `tl_compare2.png`: Our `XSLine` (`CHAT NO WAY / THIS WAS $12.50`) rendered directly under `@deagzzzshorts` `short3.mp4` (`31.0 s`) — matched font, size, vertical gradient, red+white stroke, italic green, dark ambient halo, and Deep Glow.
  - `c1_f000.png`, `c1_f048.png`, `c1_f204.png`, `c1_f270.png`, `c1_f300.png`, `c1_f345.png`: Verified clean frame 1, top title hook over bright light, bottom captions, pink flash + blur, white flash entrance, and italic green `*IT ACTUALLY ATE*`.
  - `fx_test_1.png`, `fx_test_2.png`: Smoke-tested `spotlight`, `arrow`, `label`, `action(anim='pop', hueShift=85)`, and `whiteflash`.

---

## 4. What to Check in the CoCo Test Edit

When building and rendering the CoCo test edit (from the CoCo brief), check:
1. **First-second rule:** Frame 0–23 (`0.0–1.0 s`) has NO flash, NO zoom entrance, NO shake, NO float — only clean footage + fixed top title hook.
2. **Layout & safe margins:** Title hook stays cleanly at top (`y ≈ 190–210`), speech captions stay at bottom (`CAP_Y ≈ 1420–1460`), `*ACTION*` captions sit just above captions (`y ≈ 1280–1330`) without overlapping faces or clipping edges during `anim='pop'` overshoot.
3. **Typography mix:** Use white base words + 1–2 colored key words per phrase, and reserve `red_outline` (red fill + 4 px white stroke) for 1–2 punchline/emphasis phrases so it pops like `short2`/`short3` without visual clutter.
4. **Effects restraint:** Use 1 `whiteflash` (paired with `camflash.mp3`) or color `flash` on the main transition beat, optionally 1 `spotlight` + `arrow` or `label` if there's a clear reveal beat, and 1–2 `action` captions (`anim='pop'` or `'type'`, optional `hueShift=85` on a hype/glow-up moment).
5. **Loop & audio:** No fade-to-black end card (clip loops cleanly); `AUTO_SFX = False` with only 2–4 targeted SFX (`camflash.mp3`, `swoosh.mp3`, `ding.mp3`, `keys.mp3`); non-funk music auto-leveled comfortably under voice (`rel_db` around `-10` to `-14`); verify lip sync and zero cut-off words at segment boundaries.
6. **Grade:** Try `GRADE = 'deagzzz'` on CoCo's 1440p footage and verify skin tones stay natural (if slightly too punchy on already-sharp 1440p camera footage, drop `unsharp` strength or keep `c1.py`'s lighter grade).
