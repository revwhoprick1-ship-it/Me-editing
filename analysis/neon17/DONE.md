# NEON TASK 17 — DONE (`tjr11_v2`)

## Deliverables
- **Final HQ Render:** `out/xs/tjr11_v2.mp4` (`1080x1440` 3:4, H.264 High@4.1, `30.00 fps`, `25.70 s` / `771 frames`, `16.8 Mbps`, AAC 192 kbps, `-13.9 LUFS` / `-1.8 dBFS` true peak)
- **0.25 s Contact Sheet (103 frames):** `out/xs/tjr11_v2_contact_025s.jpg`
- **Project File:** [tjr11.py](file:///home/user/Me-editing/tools/xs/projects/tjr11.py)
- **Supporting Docs:** [ASTERISK_STUDY.md](file:///home/user/Me-editing/analysis/neon17/ASTERISK_STUDY.md), [PICK.md](file:///home/user/Me-editing/analysis/neon17/PICK.md), [FRAMING_PLAN.md](file:///home/user/Me-editing/analysis/neon17/FRAMING_PLAN.md), [PROGRESS.md](file:///home/user/Me-editing/analysis/neon17/PROGRESS.md)

## Pass Bar Verification (6 / 6 Met)
1. **TJR is the main character in >= 70% of screen time:** **~97% of screen time** — TJR drives every single beat across the elevator, the skeptical couple, the passerby, and the $500 reveal + slow-mo ending. Positive, generous, comedic portrayal; no logos, no AI content.
2. **Every text uses a new `deagzzz_*` style (zero old presets):** Verified programmatically on `src/xs/tjr11.json` — **100% `deagzzz_*`** via `DeagzzzText.tsx` (Lemon Milk only):
   - Captions: `deagzzz_white_yellow_accent`, `deagzzz_yellow_shine`, `deagzzz_cyan_italic`, `deagzzz_pink_italic`, `deagzzz_red_stroke_lime`
   - Asterisks: `deagzzz_money_lime`, `deagzzz_checking_orange_type`
   - Ending: `deagzzz_aura_crimson_bevel`
3. **Asterisks follow Step 1 rules (never echo dialogue):** 3 total — `*GIVES HIM CASH*` (`2.83–3.67 s`, unspoken physical cash handoff), `*WALKS RIGHT PAST*` (`16.33–17.43 s`, silent laugh beat as stranger walks past outstretched bills), and outro verdict `*TURNED DOWN $500*` (`23.37–25.70 s`). Mid-video asterisks sit cleanly above captions (`y = 360` vs `CAP_Y = 935`) with `public/xs/sfx/mi/typing_se.mp3` on each.
4. **Full-bleed two-shots where two people interact + clean 0.25 s contact sheet:** Every clip fills the full `1080x1440` 3:4 frame (`Z >= 0.75`, `min sh*s = 1440.0 px`, zero blur borders/bars). Full-bleed two-shots/three-shots across every multi-person interaction (elevator handoff, couple approach / `"No."` / cash handoff / `"Congratulations!"`, passerby rejection & walk-past); solo close-ups for TJR's explanation and $500 payoff. All 103 frames at `0.25 s` checked: zero blur frames (`median sharpness = 126.0`, `21.0–21.25 s` = `175/163`), zero cut heads, zero clipped words.
5. **Hook in first sentence, no dead air, 15–30 s, `GRADE = 'clearnn'`:** Opens at `0.07 s` straight into *"Excuse me. Want some money to gamble with?"*, tight cuts throughout (`25.70 s` total), `GRADE = 'clearnn'`, full-length Speed Edits black flash (`4.37 Hz`, `opacity = 0.15`), zero white bars, no rainbow. ONE song (`FUNK ABNORMAL (Slowed) - DJ V12.mp3`, `start = 59.65 s`) builds through the whole video and hits its natural `83.00 s` beat drop on frame 0 of the `deagend` + shake ending (`23.35 s`).
6. **Clean repo hygiene:** No media, keys, or personal details committed.

## Suggested Social Caption
He really walked right past $500 in Vegas 😭💸 #TJR #vegas #cashgiveaway #casino #shorts
