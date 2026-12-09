# NEON TASK 17 — TJR clip that deagzzzshorts would post (GRADE = 'clearnn')

Owner: agy (Gemini). Reviewer: Claude. Do NOT stop until every pass bar below is met.

## Why tjr10 was rejected (learn from it)
- TJR was a background character. The clip was about Tim (pink headwrap). **TJR campaign = TJR must be the main character**: he talks, he reacts, or the story is about him.
- Old text presets were used. Now ONLY the 11 new styles in `tools/textstyles/deagzzz_*.json` are allowed.
- Asterisk texts just echoed what was said (`*GOT T-BONED*` right after "I got T-boned"). That is NOT how deagzzz uses them.
- Camera locked on one face even when two people were talking to each other.

## Step 1 — re-analyse deagzzz (write findings to `analysis/neon17/ASTERISK_STUDY.md`)
Refs: `footage/deagzzz/` (s1–s7, tut, limes.mp4), `footage/deagzzz2/ref_*.mp4`, `analysis/DEAGZZZ_STYLE.md`, `analysis/06_master_style_guide.md`.
For EVERY `*...*` text in the refs, log: time, text, what was on screen, what was said right before/after, position, style, duration, SFX.
Answer: when does he use one? (narrator context like `*MEANWHILE SPEED DAD*`, a silent action/reaction nobody says out loud like `*WAKES UP*`, `*AFTER GETTING RKO*`, the outro verdict `*PURE AURA*`). How many per video? Never a repeat of the spoken words.
Also log: how often he shows 2+ people in frame (wide / two-shot) vs a single face, and when he cuts in.

## Step 2 — pick the clip
Source: `footage/miami/miami1080.mp4` (+ `miami.words.json`), or the Vegas vlog used by tjr1–5.
Who is TJR: bleach-white hair (see tjr8 comment "bleach-white hair in salon chair", tjr9 TOPY note). Verify with frames before picking.
Already used, do NOT reuse: Miami 221–260 (tjr7), 1918–1963 (tjr10), 2296–2460 (tjr9), 2475+ (tjr6), 2611+ (tjr8); Vegas 653, 933, 1270 and tjr4/5 ranges.
Pick a moment where TJR drives it: a strong hook in the first sentence (no dead air), a build-up that makes people stay, and a payoff. 15–30 s. Write 3 candidates with reasons in `analysis/neon17/PICK.md`, then choose the best.
No negative portrayal or hate farming of TJR. No logos, no AI content.

## Step 3 — edit (project `tools/xs/projects/tjr11.py`, copy the structure of `tjr9.py`)
- `GRADE = 'clearnn'`. 3:4. Lemon Milk. Full-length black flash. No white bars. No rainbow / colorchange.
- **Text: ONLY the 11 new styles** (`tools/textstyles/deagzzz_*.json`, React: `src/textstyles/DeagzzzText.tsx`, Python: `tools/textstyles/render_text.py`). Wire them into `src/xs/XSF.tsx` as caption + action presets (e.g. `preset='deagzzz_yellow_shine'`) — captions AND asterisk texts must render through DeagzzzText. Pick each style the way deagzzz does (see `tools/textstyles/DEAGZZZ_TEXT_STYLES_PROMPT.md`: which style for hooks, realizations, money, ending).
- Asterisks: follow your Step 1 rules. Typing SFX (`public/xs/sfx/mi/typing_se.mp3`) on each, placed a bit higher than captions.
- Framing: when 2+ people are in the moment (talking to each other, reacting), show them together (lower zoom / wider crop, the build allows Z down to 0.76; add a wider option if needed). Single face only when one person carries the line. Measure face x with `models/yunet.onnx` (see how Claude did it), never guess. No blur frames, no cut-off heads, no words cut off.
- Moving text stays on one person. SFX only with a reason. ONE song for the whole video incl. the ending (drop on the ending's first frame). Ending: deagend + shake.
- Censor swears (F*CK, SH*T).
- Build: `python3 tools/xs/build_xsf.py tools/xs/projects/tjr11.py`, register in `src/xs/XSF.tsx`, copy `public/xs/tjr11.wav` + `public/xs/tjr11_g` into `/tmp/claude-0/pub_slim/xs/`, `npx remotion bundle --public-dir=/tmp/claude-0/pub_slim --out-dir=/tmp/claude-0/bnd`, then `bash /tmp/neon15/render_hq.sh tjr11 tjr11_v1`. `rm -rf public/xs/tjr11_g` whenever clip count changes.

## Pass bar (Claude checks all)
1. TJR is the main character in >= 70 % of screen time.
2. Every text uses a new deagzzz_* style. Zero old presets.
3. Asterisks match your Step 1 rules (never echo dialogue).
4. Two-shots where two people interact. Contact sheet at 0.25 s steps: no blur, no cut heads, no clipped words.
5. Hook in first sentence, no dead air. 15–30 s. GRADE clearnn.
6. Write `analysis/neon17/DONE.md` with the contact sheet path, the render path and a #TJR caption. Never commit media, keys or personal details.
