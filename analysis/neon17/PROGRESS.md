# NEON TASK 17 — Progress Notes

## Step 1 — DONE
- Audited all 13 deagzzz reference videos (`short1`–`short7`, `tutorial`, `limes.mp4`, `ref_leaked`, `ref_first_thought`, `ref_mrbeast`, `ref_bird`).
- Findings documented in [ASTERISK_STUDY.md](file:///home/user/Me-editing/analysis/neon17/ASTERISK_STUDY.md).

## Step 2 — DONE
- Verified TJR identity across Miami (`2301 s`, `2675 s`) and Vegas (`585–647 s`, `1635–1695 s`) frames, checked all excluded timestamp ranges across `tjr1`–`tjr10`.
- Evaluated 3 candidates in [PICK.md](file:///home/user/Me-editing/analysis/neon17/PICK.md) and selected **Candidate 1: Vegas `585.3–637.1 s`** (*"Giving Away Free Cash in Vegas — Stranger Turns Down $500"*).
- Extracted clean vocal stem via `demucs` (`footage/tjr/tjr11_stem.wav`) and listened directly to audio clips to verify exact speech (`"Sure"`, `"That was 500 bucks!"`).

## Step 3 (Code Wiring) — DONE
- Enhanced [DeagzzzText.tsx](file:///home/user/Me-editing/src/textstyles/DeagzzzText.tsx) with optional `wordStartTimes` (for exact Whisper word-by-word sync), `maxWidthPx` (prevents any horizontal word clipping), and live in-place `turbulence` cloud shimmer.
- Wired all 11 `deagzzz_*` styles into [XSF.tsx](file:///home/user/Me-editing/src/xs/XSF.tsx) across `Captions`, `Action`, `DeagEndText`, and `Title`.

## Step 4 — IN PROGRESS
- Measuring every face coordinate `(cx, cy, w)` and sharpness across `585–637.6 s` with `models/yunet.onnx` to lock exact two-shot and single-face framing keyframes for `tools/xs/projects/tjr11.py`.
