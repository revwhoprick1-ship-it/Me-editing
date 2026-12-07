# NEON TASK 20 — DONE (`tjr13_v1`)

## Deliverables
- **Final HQ render:** `out/xs/tjr13_v1.mp4` (`1080×1440` 3:4, `30 fps`, `19.73 s` / `592` frames, H.264 `High@4.1` `16.15 Mbps`, EBU R128 `-14 LUFS` AAC `192k`)
- **0.5 s contact sheet:** `/tmp/neon20/tjr13_v1_sheet_05s.jpg` (`40` tiles, verified sharp & clean)
- **0.25 s contact sheet:** `/tmp/neon20/tjr13_v1_sheet_025s.jpg` (`79` tiles, verified zero blur / zero cut heads / zero clipped words)
- **Project file:** `tools/xs/projects/tjr13.py` (`GRADE = 'clearnn'`, `UNIQUE = '...'` declared)
- **Clip pick & candidates:** `analysis/neon20/PICK.md`
- **Audio stem & verified words:** `footage/tjr/tjr13_stem.wav`, `footage/tjr/tjr13.words.json`

## Summary of Edit & Unique Moment
- **Source:** `footage/tjr/vegas1080.mp4` (`442.16–445.64 s` hook, `441.65 s` freeze spotlight, `409.82–416.92 s` cash fan, `417.65–418.55 s` cash thrust, `419.95–422.02 s` payoff, `445.82–448.24 s` outro cue, `471.05–471.55 s` slow-mo bathtub cash rain). 100% unused range, zero baked-in vlog text.
- **Hook (word 1):** `"My top clipper made 50 — more than $50,000 last month."` — straight into TJR's strongest line at frame 0, zero dead air, zero interviewer question.
- **Song:** `public/music/joyful-chess-slowed.mp3` (ONLY song, not `blue`; `start = 75.02 s`, `rel_db = -3.5`, `DUCK = False`, `+1.5 dB` boost on Seg 6 ending).
  - Verified via spectrogram (`/tmp/neon20/music/chess_spec.png`) and 10 ms RMS onset: massive `+21.3 dB` full-spectrum beat drop at `91.950 s` (after `90.8–91.94 s` dip).
  - Final rendered audio RMS check confirms the beat drop explodes (`-28.7 dB → -5.7 dB`, `+23.0 dB`) right on Seg 6 frame 0 (`16.933 s`, `75.02 + 16.933 = 91.953 s`).
- **Unique Moment (`UNIQUE`):**
  - **Freeze-Frame Spotlight + Red Ring + Curved Sticker Arrow** (`3.48–4.43 s`, distinct from `tjr11` `count+objglow` and `tjr12` `label+snapshot`): white shutter flash (`camera_shutter.mp3`) into razor-sharp `441.65 s` (`sharp=52`, `slowmo=30.0` `clearnn`-graded hold) showing TJR holding the 5-stack `$50,000` cash brick → circular `spotlight` dims the room (`dim=0.54`) around `(710, 920)` → glowing red `circle` (`rx=285, ry=215`) wraps the brick + curved white-outlined red sticker `arrow` (`x=670, y=555, rot=78`) pops straight down onto the stack (`pop_bubble.mp3`).

## Pass-Bar Verification
1. **TJR screen time:** **100%** (TJR is main character in every single frame `0.00–19.73 s`).
2. **Subs & text styles:** `CAP_Y = 1040` (middle of 3:4 frame); **100% `deagzzz_*` styles** (`deagzzz_white_yellow_accent`, `deagzzz_red_stroke_lime`, `deagzzz_yellow_shine`, `deagzzz_cyan_italic`, `deagzzz_pink_italic`, `deagzzz_ending_gold_sweep`); `F*CKING` properly censored; `$50,000` cleanly formatted.
3. **Asterisks:** Only the outro verdict `*PURE MOTION*` (`2.80 s`, `deagend_text` with `money-bag_1f4b0.png`, shake, snow); zero redundant dialogue echoes.
4. **Framing & visual audit (`/tmp/neon20/tjr13_v1_sheet_05s.jpg` & `025s.jpg`):** YuNet-measured `cx` keyframes across all shots, `ENTER = [None]`, full-length blackflash (`opacity=0.14`), zero white bars, zero cut heads, zero unintentional blur frames, zero clipped words.
5. **Constraints respected:** `tools/xs/build_xsf.py` untouched; `src/xs/XSF.tsx` edited ONLY to register `tjr13` (+2/-1 lines). No media committed; no git commit made.

## Suggested `#TJR` Caption
> His top clipper really pulled over $50,000 in one month 💰🔥 #TJR #shorts #clipping #motion
