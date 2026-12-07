# Neon Task 13 — `prowler_v5.mp4` Audit vs Refs (`DIFF_v5.md`)

**Render:** `out/xs/prowler_v5.mp4` (`1080×1440` 3:4, `30.00 fps`, `909 frames`, `30.30 s`)
**Refs compared:** `footage/deag3/leaked.mp4`, `footage/deag3/every_sport.mp4`, `footage/deag3/twice_weight.mp4`, `footage/deag3/npc.mp4`, `footage/deagzzz2/ref_mrbeast.mp4`, `footage/deagzzz2/ref_bird.mp4`, `footage/deagzzz2/ref_first_thought.mp4`

---

## Rule-Check Table (Rules 1–9)

| Rule | Requirement | Status | Measured Proof on `prowler_v5.mp4` |
|---|---|---|---|
| **1** | Main CC = `GRADE = 'clearfast'` (no custom ffmpeg curves/eq; ending keeps `deagend` CC) | **FAIL (artifact)** | `GRADE = 'clearfast'` set in `prowler.py` (no custom curves/eq) & ending uses `deagend`. **HOWEVER**, `tools/xs/clear/CLEAR_color.cube` has 2,339 cubic-polynomial out-of-gamut entries where saturated red (`R>0.53, G≈0, B≈0`) collapses to `[0,0,0]` black — causing pitch-black holes on Speed's red Spider-Man shoulders/gloves (`1.85s, 4.00s, 5.20s, 8.90s, 18.40s, 25.55s`). Must fix the LUT's red-collapse overflow while preserving 100% of in-gamut CLEAR CC pixels (`<0.06/255` diff). |
| **2** | Black flash over ENTIRE video (`opacity=0.15, freq=4.37, mag=0.75`) | **PASS** | `GLOBAL_FX = [dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75)]` -> `prowler.json` event `f0=0..f1=910` covers entire length incl. ending. |
| **3** | Video 3:4 (`1080×1440`), NO white bar / hook-bar text box | **PASS** | Verified `1080×1440` (`0.7500`), `CROP_PAD=240`, zero `barhook` events, verified visually across all 30 frames of `v5_still.jpg`. |
| **4** | BG music louder than v4 (~ `-4` to `-6 dB` vs voice) | **PASS** | `rel_db = -5.5`, `DUCK = False`. Measured `body[p20=-22.4, p50=-19.3, p80=-15.2, gap(p20-p80)=-7.2 dB, sil_frames=0]` — matches `leaked.mp4` (`-7.1 dB`) and `every_sport.mp4` (`-7.5 dB`) vs v4's quiet `-11.7 dB`! |
| **5** | ONE funk/phonk song through whole edit + ending drop (`end_phonk_drop.mp3`) | **PASS** | Single track `FUNK ABNORMAL (Slowed) - DJ V12.mp3` (`start=15.0`, tight `1.6 LU` LRA, steady Brazilian funk groove throughout `0..28.08s`) -> `100 ms` dip -> `end_phonk_drop.mp3` (`end_p70=-14.2 dB`). |
| **6** | EVERY text type uses vipfx text presets (no plain text) | **PASS** | Captions alternate `vipfx_text_colorchange` + `poori_text_shine` (tjr6.py exact); scream `UNCLE AARON!!` uses `vipfx_text_stroke`; actions use `vipfx_text_scale` & `vipfx_text_realization` (`anim='vipfx'`); alert `???` uses `vipfx_text_stroke`; ending `*NOT THE GREEN APPLES*` uses `vipfx_text_money`. Zero `se_text*` or plain `<div>`/`anim='type'`. |
| **7** | Middle-of-screen text placement + face position & size tracking when following | **FAIL (clipping/target)** | `CAP_Y=945` (49% vis) & `CAP_TRACK='deagzzz'` + `follow=True` + `track='face'` implement full `(x, y, scale)` tracking (`*UNMASKS HIM*` scales `0.916→0.989` & follows head; `"COME ON!"` tracks left helper at `scale 0.873→0.888`). **HOWEVER**, visually in `v5_still.jpg`: `18.40s` (`SOMEBODY PLEASE!`) clips off the right edge (`SOMEBODY PLE`), `21.10s` (`UNCLE AARON`) hugs right edge, `23.25s` (`HOW?`) jumped to kneeling left bystander (`xk=-340`), and `9.80s` (`*UNMASKS HIM*`) nearly touches right border. |
| **8** | Ending SHAKES + exact ref ending clone (verified by frame-diff) | **PARTIAL (end fade)** | Verified frame-diff & shake on ending (`f=842..908`): `mid_diff_mean=18.94`, `mid_diff_min=11.71`, dominant shake `6.3/4.7/5.5 Hz`, slow-mo `5.5×` on wide-eyed shock→scream, vertical directional blur entry (`28.13s`/`28.25s`), 1-frame `#FEFEF3` flash (`f0_Y=242.5`), `deagend` CC + snow + `😭` below chin + `vipfx_text_money` red text. **Minor fix:** final frame `last_Y=6.62` (slightly above pure black `<2.0` in all refs) — finish fade 2 frames earlier (`dur - 0.06`). |
| **9** | Ref-backed only, no cut-off words, no empty space, tracking flawless | **FAIL (see #7)** | Audio pin-cuts & framing are clean with zero cut-off words and zero empty frames, but text clipping at `18.40s` and wrong-person caption target at `23.25s` must be fixed before PASS. |

---

## Beat-by-Beat Diff vs Refs (`v5` -> Fixes for `v6`)
1. **Seg 0–14 (`CLEAR_color.cube` red-corner bug):** Fix the polynomial fold-back (`R>0.53 -> [0,0,0]`) inside `tools/xs/clear/CLEAR_color.cube` using the LUT's own monotonic neutral tone curve ONLY in the collapsed red region (in-gamut diff `<0.06/255`), keeping `GRADE = 'clearfast'` untouched.
2. **Seg 6 (`*UNMASKS HIM*`), Seg 9 (`SOMEBODY PLEASE!`, `UNCLE AARON...`), Seg 10 (`HOW?`):**
   - Add width-aware horizontal clamping (`half_w`) to `track_span()` in `build_xsf.py` so tracked text NEVER clips off screen edges.
   - Pin `SOMEBODY PLEASE!`, climactic `UNCLE AARON / IT WAS YOU / THE WHOLE TIME!`, and `HOW?` to fixed dead-center (`track=False`), keeping genuine position+size person-tracking on `???` (Seg 4), `*UNMASKS HIM*` (Seg 6), `"I'M HERE!"` (Seg 9), `"COME ON" / "COME ON!"` (Seg 9), and `HOW COULD YOU?` (Seg 11).
3. **Seg 15 (Ending fade to pure black):** Complete `DeagEndCC` / `DeagEndText` / `Overlay(deagend)` fade by `dur - 0.06` so the final frame hits pure `#000000` (`last_Y < 1.0`, matching all refs' `endY < 2.0`).
