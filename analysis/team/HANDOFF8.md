# Handoff 8: a6 replica QA (finished by Claude after the agy quota ran out)

## Final metrics: a6_d1 vs the 7 @deagzzzshorts (same script on both, full-frame median of samples every 0.5 s)
| metric | deagzzz shorts 1-7 (min-max) | a6_t1 (before) | a6_d1 (final) | pass |
|---|---|---|---|---|
| black p05 | 6 - 20 | 9 | 15 | yes |
| white p95 | 208 - 249 | 181.5 | 213.5 | yes |
| luma mean | 94 - 114 | 81.8 | 99.8 | yes |
| contrast (std) | 59 - 81 | 52.7 | 63.3 | yes |
| sat p50 | 0.26 - 0.41 | 0.31 | 0.30 | yes |
| sat p90 | 0.44 - 0.89 | 0.72 | 0.68 | yes |
| sharpness (Laplacian var) | 394 - 2835 | 426 | 432 | yes |
| scene-cut rate /s | 0.35 - 0.83 | 0.94 | 0.80 | yes |
| real cuts /s (Worker A: p25 0.52, p75 0.84) | | 0.40 | 0.70 | yes |
| median shot (ref median 1.08 s) | | 2.34 s | 1.29 s | close |
| effects /s (ref 0.99 - 1.22) | | 1.13 | 1.13 | yes |
| SFX /s (ref_fx 1.90) | | 0.90 | 1.14 | below ref_fx |
| loudness | -14 LUFS | -14.0 | -14.0 | yes |
| repeated frames | 0 | 0 | 0 | yes |

## Text (side by side with out/team/A/text/*_4x.png)
- deagzzz captions: white words are UPRIGHT LEMON MILK Bold; colored words are BoldItalic (the font's own slant, no extra skew); tracking is about 0.06 em.
- Our vipfx_text was italic on every word plus a -6 deg skew (about 17 deg total) and tighter tracking, so it read narrow. Fixed.
- red_outline: the reference is a red fill with a crisp WHITE border. Ours had a red stroke and a red halo. Fixed: white outer stroke, faint glow, dark drop shadow.

## Kit changes
- build_xsf.py `GRADE_AUTO`: measures each shot's 9:16 crop and pre-levels it, so the deagzzz grade lands in the reference range. The studio footage was about 20% too dark in a vertical crop.
- build_xsf.py `SFX_T2_GAP`: per-project gap for the Tier-2 caption-word pops (default unchanged at 0.70; a6 uses 0.40).
- textStyle.tsx: vipfx_text / vipfx_text_scale slant and tracking; white border for red_outline.

## a6 changes
- 13 shots became 22. Zoom-cut punch-ins sit at word gaps, face-tracked (YuNet). The hook shot uses a fixed framing.
- The vipfx_cc overlays dropped from 0.68-0.72 to 0.35 (they were multiplying the frame dark).
- The stadium b-roll is reframed to crop off the stream's scoreboard bar, which covered the Aspire logo.
