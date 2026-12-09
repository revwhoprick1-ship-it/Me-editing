# NEON TASK 17 — Progress Notes

## Step 1 — DONE
- Audited all 13 deagzzz reference videos (`short1`–`short7`, `tutorial`, `limes.mp4`, `ref_leaked`, `ref_first_thought`, `ref_mrbeast`, `ref_bird`).
- Findings documented in [ASTERISK_STUDY.md](file:///home/user/Me-editing/analysis/neon17/ASTERISK_STUDY.md).

## Step 2 — DONE
- Verified TJR identity across Miami (`2301 s`, `2675 s`) and Vegas (`585–647 s`, `1635–1695 s`) frames, checked all excluded timestamp ranges across `tjr1`–`tjr10`.
- Evaluated 3 candidates in [PICK.md](file:///home/user/Me-editing/analysis/neon17/PICK.md) and selected **Candidate 1: Vegas `585.3–637.1 s`** (*"Giving Away Free Cash in Vegas — Stranger Turns Down $500"*).
- Extracted clean vocal stem via `demucs` (`footage/tjr/tjr11_stem.wav`) and listened directly to audio clips to verify exact speech (`"Sure."`, `"That was 500 bucks!"`).

## Step 3 (Code Wiring) — DONE
- Enhanced [DeagzzzText.tsx](file:///home/user/Me-editing/src/textstyles/DeagzzzText.tsx) with optional `wordStartTimes` (for exact Whisper word-by-word sync), `maxWidthPx` (prevents any horizontal word clipping), and live in-place `turbulence` cloud shimmer.
- Wired all 11 `deagzzz_*` styles into [XSF.tsx](file:///home/user/Me-editing/src/xs/XSF.tsx) across `Captions`, `Action`, `DeagEndText`, and `Title`.

## Step 4 (Face Measuring, Sharpness & Audio Boundary Verification) — DONE
- Verified vocal stem cross-correlation offset (`584.0000 s`, `r = 0.9946`) and listened to stitched voice cuts to eliminate clipped syllables and Whisper hallucinations.
- Measured per-frame YuNet face coordinates `(cx, cy, w)`, Laplacian sharpness, and hard-cut timestamps across `584.5–638.0 s`, saved in [FRAMING_PLAN.md](file:///home/user/Me-editing/analysis/neon17/FRAMING_PLAN.md) and verified transcript [tjr11.words.json](file:///home/user/Me-editing/footage/tjr/tjr11.words.json).

## Step 5 (Edit, Build, HQ Render & Review Fixes) — DONE
- Built `tools/xs/projects/tjr11.py`, registered `tjr11` in `src/xs/XSF.tsx`, rendered `out/xs/tjr11_v1.mp4`, and audited at `0.25 s` steps.
- Fixed every review item for `tjr11_v2`:
  - Raised every clip to full-bleed 3:4 (`Z >= 0.75`, `sh*s >= 1440 px`, `zoom = 0.0` on two-shots): zero blur borders or fill bands anywhere.
  - Split Seg 0 into centered TJR offering cash (`0a`) -> bald guy `"Sure."` + hands exchanging cash (`0b`): zero cut faces at `0.0–0.5 s` or `1.5–3.6 s`.
  - Recentered `Seg 2a/2b/2c/2d` and `Seg 3a/3b` from preview-verified full-bleed `Z = 0.75` crops: zero cut heads at `9.0–9.25 s`, `13.75–14.00 s`, or `14.5–15.5 s`.
  - Removed artificial flash/shake motion blur (`noCamFx = True` on flashes, removed `vipfx_shake1`, low-shutter `poori_zoom`) and started Seg 3d at `636.12 s`: crisp frames at `15.25 s`, `21.0–21.25 s`, and `22.5 s`.
- Rendered final `out/xs/tjr11_v2.mp4` (`1080x1440`, `30 fps`, `25.70 s`, `16.8 Mbps`, `-13.9 LUFS` / `-1.8 dBFS`) and verified all 103 frames on `out/xs/tjr11_v2_contact_025s.jpg`.

## Step 6 (Final Deliverables) — DONE
- Wrote [DONE.md](file:///home/user/Me-editing/analysis/neon17/DONE.md) with render path, contact sheet path, pass-bar checklist, and `#TJR` caption.
