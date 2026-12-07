# NEON TASK 17 — Step 4: YuNet Face Measurements & Framing Plan (`tjr11`)

- **Source:** `footage/tjr/vegas1080.mp4` (`1920x1080`, `23.976 fps`)
- **Vocal stem:** `footage/tjr/tjr11_stem.wav` (`56.0 s`, verified cross-correlation offset = `584.0000 s`, `r = 0.9946`)
- **Verified speech corrections (direct audio listening):**
  - `588.24–588.80 s`: Bald guy says `"Sure."` (Whisper hallucinated `"Shit hurts"`).
  - `633.60–635.58 s`: TJR says `"That was 500 bucks!"` (Whisper wrote `"Those 500 bucks"`).
  - Exact verified word transcript saved to `footage/tjr/tjr11.words.json`.

## Segment-by-Segment Framing & Cut Table (YuNet Measured)

| Seg | Timeline | Source Audio | Source Video | Framing Mode | Zoom `Z` (`vw`) | YuNet Face `cx` Measurements & Camera `cx` Keyframes |
|---|---|---|---|---|---|---|
| **0** | `0.00–3.67 s` | `585.28–588.95` | `sync` | **Wide 2-shot** (Bald guy left + TJR right + cash handoff) | `0.52` (`1168 px`) | Bald guy `390→243→377→496→541`, TJR `1135→1143→1277→1370→1361` → midpoint `cx: 760→710→830→935→950` |
| **1** | `3.67–7.17 s` | `591.68–595.18` | `sync` | **Solo TJR** (delivers solo explanation to camera; skips `589.2–591.6` shoulder obstruction) | `0.76` (`800 px`, full-bleed 3:4) | TJR `cx: 1138→1108→1060→1073→1110`, `cy ≈ 390` (sharpness `106–232`) |
| **2a** | `7.17–8.53 s` | `618.14–619.50` | `618.22–619.58` | **Wide 3-shot** (TJR profile left + couple approaching right) | `0.54` (`1125 px`) | TJR `726→822→571`, couple `1032..1600` → `cx: 1140→1180→1020` |
| **2b** | `8.53–9.45 s` | `620.68–621.60` | `sync` | **Wide 3-shot** (Couple left saying `"No."` + TJR right holding cash; trims `619.5–620.68` dead air & foreground passerby) | `0.52` (`1168 px`) | Couple `457..951`, TJR `1237..1389` → `cx: 940→870→810` |
| **2c** | `9.45–13.33 s` | `621.60–625.48` | `621.60–624.90` + hold `624.95–625.53` | **Full-bleed 2-shot** (`Z=0.75`, `vw=810 px`, zero bars) on TJR + couple handoff, then hard cut at `624.92` (`sharp=415`) | `0.75` (`810 px`) → `0.50` (`1215 px`) | TJR `384→596→718→872`, couple `573→750→910→1089` → `cx: 500→600→785→890→975→970`; at `624.95` wide 3-shot `cx: 1085` |
| **2d** | `13.33–14.57 s` | `625.96–627.20` | `625.00–626.24` | **Wide 3-shot** (Smiling couple left + TJR right `"There you go, congratulations!"`, avoids `626.55+` pan blur) | `0.50` (`1215 px`) | Couple `571, 888`, TJR `1485..1593` → `cx: 1085` (sharpness `131–419`) |
| **3a** | `14.57–16.01 s` | `627.64–629.08` | `sync` | **Wide 2-shot** (TJR left offering cash + passerby right waving `"I'm good."`) | `0.50` (`1215 px`) | TJR `870→711`, passerby `1780→1492` → `cx: 1220→1240→1140` |
| **3b** | `16.01–17.58 s` | `629.08–630.65` | `629.38–630.95` | **Wide 2-shot** (TJR smiling `"You're sure?"` + passerby walking right past; skips 5-frame `629.13–629.34` pan blur) | `0.58` (`1047 px`) | TJR `326→767`, passerby `665→1272` → `cx: 600→750→860` |
| **3c** | `17.58–22.61 s` | `630.65–635.68` | `sync` | **Solo TJR** counting bills `"Okay! He just— wait, one, two... That was 500 bucks!"` | `0.76` (`800 px`, full-bleed 3:4) | TJR `cx: 740→880→838→900→945→855→1010→1085→1020` (sharpness `92–554`) |
| **3d** | `22.61–23.83 s` | `636.04–637.26` | `sync` | **Solo TJR close-up** `"Yo, what?!"` (skips `635.68–636.04` gap & soft frames) | `0.76` (`800 px`, full-bleed 3:4) | TJR `cx: 880→765→1015→980` |
| **4** | `23.83–26.18 s` | `tail=2.35 s` | `634.82–635.20` (`slowmo=6.2`) | **Ending `deagend` + shake + snow + ONE song drop** (`FUNK ABNORMAL` drop at `83.00 s` → `start = 59.17 s`) | `0.76` (`800 px`, full-bleed 3:4) | TJR fanning $500 bills in both hands in disbelief (`cx = 1045`, `sharp = 95–98`), `*TURNED DOWN $500*` (`deagzzz_aura_crimson_bevel`) + `😭` |

## Asterisk Plan (Step 1 Zero-Echo Compliance)
1. **Seg 0 (`at=2.85 s`, `dur=0.82 s`):** `*GIVES HIM CASH*` — `deagzzz_money_lime`, `y=415`, `typing_se.mp3` (physical handoff right after `"Sure."`, never spoken aloud).
2. **Seg 3 (`at=1.90 s`, `dur=1.12 s`):** `*WALKS RIGHT PAST*` — `deagzzz_checking_orange_type`, `y=415`, `typing_se.mp3` (silent laugh gap `629.55–630.65 s` as stranger literally walks past outstretched $500, zero dialogue).
3. **Seg 4 (`at=0.0 s`, `dur=2.35 s`):** `*TURNED DOWN $500*` — `deagzzz_aura_crimson_bevel`, `y=960` (`deagend_text`), outro verdict on song beat drop.
