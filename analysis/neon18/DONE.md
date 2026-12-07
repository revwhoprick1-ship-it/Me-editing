# NEON TASK 18 — DONE (`tjr12_v2`)

## Deliverables
- **Final HQ render:** `out/xs/tjr12_v2.mp4` (`1080×1440` 3:4, `30 fps`, `20.20 s` / `606` frames, H.264 `High@4.1` `17.0 Mbps`, EBU R128 `-14 LUFS` AAC `192k`)
- **0.25 s contact sheet:** `/tmp/claude-0/neon18/tjr12_v2_sheet.jpg` (`81` verified sharp frames)
- **Project file:** `tools/xs/projects/tjr12.py` (with `UNIQUE = '...'` declaration, `GRADE = 'clearnn'`)
- **Song analysis & pick:** `analysis/neon18/SONG.md`, `analysis/neon18/PICK.md`
- **Audio stem & verified words:** `footage/miami/tjr12_stem.wav`, `footage/miami/tjr12.words.json`

## Summary of Edit & Unique Moment
- **Source:** `footage/miami/miami1080.mp4` (`1369.72–1387.58 s` dialogue + `1389.10–1390.30 s` dap-up handshake + `1394.80–1395.35 s` sharp smiling TJR + Tim outro). 100% unused range.
- **Song:** `public/music/blue-yung-kai.mp3` (ONLY song, `start = 49.82 s`, `rel_db = -10.8`, `DUCK = True`, gentle `+3.2 dB` boost on Seg 5 ending).
  - The `57.30–58.20 s` silence breath lands right as TJR says *"help this kid..."* (`7.58–8.38 s`).
  - **Chorus 1 (`58.20 s`: *"I'll imagine we fell in love..."*)** blooms on the exact frame (`8.38 s` / source `1378.50 s`) TJR turns and points back at Tim.
  - **Chorus 1 bar 5 (`67.22 s`: *"I think I'll picture us, you with the waves..."*)** swells smoothly on frame 0 of the `deagend` ending (`17.40 s`).
- **Unique Moment (`UNIQUE`):**
  - **`label` (`8.33–9.97 s`):** Glowing neon-green **`TIM ▼`** tag YuNet-tracked above Tim's head as TJR turns and points back (*"help this kid right behind me"*).
  - **`snapshot` (`9.89–11.11 s`):** White camera shutter flash (`camera_shutter.mp3`) → crisp frozen still of Tim's unobstructed proud smile next to TJR (`1380.00 s`, `snap_cx=695`, zero mic logo) with a **glowing neon-green ring** (`[303, 964, 165, '#24FF18']`) popping right onto Tim's face → warm gold burn back into live video.

## Pass-Bar & `v2` Review Fix Verification (`/tmp/claude-0/neon18/tjr12_v2_sheet.jpg`)
1. **TJR screen time:** **100%** (TJR is main character in every single frame from `0.00 s` to `20.20 s`).
2. **Text styles:** 100% new `deagzzz_*` JSON styles (`deagzzz_cyan_italic`, `deagzzz_yellow_shine`, `deagzzz_white_yellow_accent`, `deagzzz_pink_italic`, `deagzzz_red_stroke_lime`, `deagzzz_ending_gold_sweep`). Zero old presets.
3. **Claude `v1` review fixes — all verified in `tjr12_v2_sheet.jpg`:**
   - **Fix 1 (`0.00–2.00 s` framing):** Recentered `K_SEG0` (`785→755` @ `Z=0.75`) — BOTH TJR's full head/face on left AND Interviewer's full face on right fit cleanly inside full-bleed 3:4 with zero cut faces.
   - **Fix 2 (`12.75 s` asterisk):** Dropped `*ALL FOR HIS BRO*` (and its typing SFX) so nothing sits over spoken dialogue; the ending `❤️‍🩹 *REALEST FRIEND*` carries the verdict cleanly.
   - **Fix 3 (`16.25–20.00 s` sharp tail):** Replaced soft `1397–1399 s` frames (`sharp=12–17`) with razor-sharp `1389.10–1390.30 s` dap-up handshake (`sharp=45–58`) for Seg 4 and `1394.80–1395.35 s` (`sharp=81–86`) showing Tim smiling on the left + TJR beaming ear-to-ear on the right for the `deagend` ending.
   - **Bonus (`ENTER = [None]`):** Removed all default clip-entry blur/yellow/bw flashes (`2.25 s`, `7.00 s`, `11.50 s`, `16.25 s`) — every cut is tack-sharp.
4. **Constraints respected:** `src/xs/XSF.tsx` and `tools/xs/build_xsf.py` were NOT modified (`tjr12` registered cleanly in `src/Root.tsx`). Zero media committed, zero logos/AI/profanity.

## Suggested `#TJR` Caption
> He already made it — his whole goal now is changing his friend's life ❤️‍🩹 #TJR #shorts #wholesome #brotherhood
