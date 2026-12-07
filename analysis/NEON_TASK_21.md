# NEON TASK 21 — DeagzGaming style + 2 SUSSY gaming edits (agy edits, Claude reviews)

Base style = `analysis/DEAGZ_DEFAULT.md` (read it plus everything it links). The text glow is already done; don't change `DeagzzzText.tsx`.

## Step 1 — analyse deagzzz GAMING edits → `analysis/DEAGZ_GAMING.md`
- Refs: `footage/deagzzz/short*.mp4`, `limes.mp4`, `ref_fx.mp4`, `footage/deagzzz2/ref_*.mp4`, `analysis/01_video_reports.md`. Find the gaming ones (Minecraft / Fortnite / etc. gameplay).
- Log with times: the hook (first 2 s), and above all **how he does split screen**: layout (top/bottom, ratio, which part is the facecam vs the gameplay, the divider line, zoom on each part, when it switches to full screen). Also log the text, SFX, game HUD gags, zooms and endings he uses on gaming clips.
- Write it as rules (DeagzGaming = sub-genre of DeagzDefault), the same way `DEAGZZZ_STYLE.md` is written.

## Step 2 — build split screen if missing
If XSF has no split-screen layout, add one. Allowed: a NEW component in `src/xs/XSF.tsx` and a new seg option in `tools/xs/build_xsf.py` (e.g. a `split=dict(...)` seg with a facecam crop on top and a gameplay crop below, matching Step 1). Do NOT change existing behaviour; tjr12/tjr13 must still build the same.

## Step 3 — edit 2 clips (gameplay streams, 16:9 with a facecam)
- `footage/gaming/bubble.mp4` (32 s): "Come in my bubble" → project `gm1`
- `footage/gaming/faceplant.mp4` (11.5 s, Caedrel): "F*ck me in the ass, please!" → project `gm2`
- Theme = **SUSSY** meme edit: play up the accidental sexual double meaning, meme style. Be creative: e.g. the sussy line gets a freeze + zoom on the streamer's face, a 🤨 / "sussy" sound or vine boom, a slow zoom, a text verdict like `*NO CONTEXT*` / `*HE MEANT THE GAME*`, a sus heart-eyes song on the ending. Keep it funny, not explicit. Censor swears (F*CK).
- Hook: the sussy line or the build-up to it within the first 1–2 s (tease with text if the line comes later). Use split screen like deagzzz does.
- One unique moment each. A song from `public/music/` that fits (funny / sus); the drop lands on the ending. All DeagzDefault rules.
- Measure facecam and gameplay crop boxes from frames, don't guess. No blur, no cut heads, no clipped words.
- Render `gm1_v1`, `gm2_v1` (`bash /tmp/neon15/render_hq.sh gm1 gm1_v1`; build steps in NEON_TASK_17.md). Check a contact sheet for each.

## Done
Write `analysis/neon21/DONE.md` (render paths + a caption for each). Never commit media. Don't git commit; Claude commits.
