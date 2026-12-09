# Neon Task 15 — `tjr8_v2` Diff & Audit (`out/xs/tjr8_v2.mp4`)

- **Render:** `out/xs/tjr8_v2.mp4` (`1080×1440`, 30 fps, H.264 High@4.1, `16.43 Mbps`, `28.27 s`, `58.8 MB`, render wall time `181 s`)
- **Still Sheet (every 0.25 s):** `/tmp/neon15/still.jpg`
- **Side-by-Side Ref Sheet:** `/tmp/neon15/v2_vs_refs.jpg`

## Rules 1–10 + Campaign Compliance Table (`tjr8_v2`)

| # | Rule | Status | Measured Proof / Issue Found |
|---|---|---|---|
| 1 | **Look & CC** (`clearnn` + blackflash, 3:4, no white bars) | **PASS** | `GRADE='clearnn'` + `blackflash(4.37Hz, 0.15)` + `1080×1440` + zero white bars (`Top-160px max luma = 177.8`, zero opaque flash walls). |
| 2 | **Text Presets** (`se_text3`/`se_text4` + non-rainbow `vipfx_text_*`, Lemon Milk only, NO rainbow) | **PASS** | Used presets: `['se_text3', 'se_text4', 'vipfx_text', 'vipfx_text_money', 'vipfx_text_popup', 'vipfx_text_realization']`. Forbidden: `[]`. Non-Lemon-Milk fonts: `[]`. |
| 3 | **ID-Locked Moving Text** | **PASS** | Tracked Cap 4 (`NO.`) locked cleanly on Brez (`x=15.0→17.0`, `y=1012.7→993.2`, max y-step `6.4 px`), zero jumps. |
| 4 | **`*ASTERISK*` Realizations** (positive, centered/clear, typing SFX) | **PASS** | All 3 realizations 100% campaign-positive (`*SPEECHLESS*`, `*DIFFERENT MINDSET*`, `*PURE PERSPECTIVE*`), cleanly placed (`y=895` optically centered on Brez; `y=395` cleanly above TJR's hair), all paired with `typing_se.mp3`. |
| 5 | **Purposeful SFX (no spam)** | **PASS** | 11 motivated SFX across `28.27 s` (~1 per `2.6 s`), strictly from deagzzz kit. |
| 6 | **ONE Background Song Including Ending** | **PASS** | Single song `FUNK ABNORMAL (Slowed)` (`start=57.09s`, natural drop `83.00s` synced to `25.91s`), `LUFS=-14.0`, `TruePeak=-1.4 dBFS`, `end_rms − body_rms = +3.4 dB`, `end_bass − body_bass = +18.2 dB`. |
| 7 | **Framing Centered & Smooth** | **FAIL (Ending only)** | Body (`0..25.90s`): **`104/104 (100.0%)` face det**, `0` outliers, `faceH med=31.6%`, `|cx−50%| med=1.2%` (max `7.5%`), `eyeY med=30.9%`, Brez razor-sharp (`49.9–55.3`). **Bug caught in ending (`27.00–28.00s`):** `Seg 7` passed `'face'` on `slowmo=6.2`, causing `face_track_shots` to track past the `2688.95s` vlog cut in real-time and pan TJR's face off the left edge! |
| 8 | **Clean Cuts** | **PASS** | Zero cut-off words; both trimmable gaps (`10.26s`, `24.41s`) eliminated; remaining pauses are natural comedic beats (`530 ms` inside `"Minus ... 1.5"` and `780 ms` Brez `*SPEECHLESS*` stare). |
| 9 | **Higher Output Quality** | **PASS** | Single-pass HQ encode (`High@4.1`, `16.43 Mbps`, CRF 14, AAC 192k, `181 s`). |
| 10 | **Creative `deagzzz` FX & Ending Match** | **PARTIAL FAIL** | Ending brightness & text readability fixed (`26.0–27.75s` lumas `133–160`, bold `72px` crimson `se_text4` `*ELITE MINDSET*` + `🤯`, shake `frame-diff=22.00`, final `endY=0.00`). Fails only because of the `Seg 7` `slowmo` horizontal face drift fixed in `tjr8_v3`. |

## Fix for `tjr8_v3`
- Lock `Seg 7` `cx = 992` (numeric instead of `'face'`) so TJR stays 100% dead center throughout the entire `2.35 s` `slowmo=6.2` ending!
