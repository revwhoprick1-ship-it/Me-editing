# VAULT — read this first, every session

This file loads into every session. It points to what the user has already trained. Check here before redoing anything.

## Text styles (trained, pixel-matched)
- **Spec, all 11 deagzzz styles with exact params:** `tools/textstyles/DEAGZZZ_TEXT_STYLES_PROMPT.md`. The user re-uploads this when it gets forgotten. DO NOT FORGET IT.
- **Per-style JSON (source of truth):** `tools/textstyles/deagzzz_*.json`.
- **Reference renderer (the pixel-matched one):** `tools/textstyles/render_text.py`.
  - Same-words training was done with this renderer: REF | REPLICA on the same frame.
- **Remotion port:** `src/textstyles/DeagzzzText.tsx`. It is only an approximation of render_text.py.
  - Never "tweak the look" there without a side-by-side still vs the ref.
- **Training log and pass bars:** `analysis/NEON_TASK_16.md`, `analysis/neon16/PROGRESS.txt`.
- **APPROVED styles ONLY (user, Dec 8):** S01 S03 S06 S08 S13 S17 S18 S20 S21 S23 (r3 fitted, `tools/textstyles/r3/styles/`).
  - Use only these for DeagzGaming + DeagzDefault. Captions: S01 S06 S20 S03 S08 S13 S17 S18. Asterisk/ending: S21 S23.
  - Render: `tools/textstyles/r3/caption.py` (exact PNG via render_text.py).
- **New styles from a new ref:** same method.
  1. Same words on the same frame.
  2. REF | REPLICA | diff.
  3. Iterate until it is pixel perfect.
  4. Send the stills.

## ABSOLUTE: clip choice + hook + structure (user, Dec 13). Do this on EVERY short, no exceptions.
- **Clip pick test (before any editing):**
  - Score the clip with `analysis/FUNNY_RUBRIC.md` (research-backed). It must score ≥ 22/30.
  - ALSO score what the clip SHOWS with `analysis/VISUAL_RUBRIC.md`. Check frames across the WHOLE clip, not the transcript only. It must score ≥ 20/30. Pick the top FUNNY + VISUAL (/60).
  - Candidate lists always include: stills for each, a description, both scores, the planned title hook and the ending asterisk.
  - It must be funny and NOT boring, something that makes viewers engage and comment. Nobody has to talk back to the streamer.
  - Can I say the payoff in one line? If no, pick another clip.
  - Campaign clips must also follow the campaign rules (Jynxzi: Post Malone skin or first-person ON SCREEN as the main focus).
- **The user's hook thinking:**
  - A strong first sentence makes viewers give the video a chance.
  - If the rest stays relevant to that sentence, watch time is high.
  - Uninteresting parts give viewers a chance to scroll, so cut them.
  - If no title hook is obvious, write one that makes viewers stay to see what it talks about. Weak: "bro was too busy scoping to check behind him". Strong: "Jynxzi gets BEAMED and loses his MIND".
- **Hook (first ~5 s):**
  1. Open on the strongest FIRST SENTENCE. It must be direct, with no warm-up and no dead air.
  2. Write a title hook (keywords coloured `{#hex:WORD}`) that plants a question or need the viewer only satisfies by watching to the end.
  3. The text hook and the first sentence work together.
- **Build-up:** this is where viewers skip. Every beat must raise the stakes toward the payoff. Cut every line that is irrelevant or uninteresting.
- **Payoff:** a clear punchline, then the SHORT end card (freeze + asterisk + shake), cut ABRUPTLY.
- **ABRUPT END (user, Dec 14):** keep the special end card but cut it hard after ~1.25 s, with no fade or full 2.8 s tail. People skip long endings, and that kills loops.
  - Use `_jy.make(..., end_tail=1.25)`. Design the last beat to loop back into the first frame.
  - Ending on an open question also drives comments.
  - Main goal = VIEWS (watch time + rewatches).
  - Research + slang: `analysis/MODERN_HOOKS_2026.md`.
- **NO CUT-OFFS (user, Dec 14):** never cut a word mid-way. Whisper ends words early.
  - Check every cut against the audio waveform (RMS per 50 ms) and end ≥ 0.1 s after the energy drops.
- **Ending asterisk (user, Dec 13):**
  - NEVER state the obvious. Weak: *IT WAS HIM THE WHOLE TIME*.
  - It must be the strongest line, the reason viewers watched: a callback to the hook, an ironic twist or a comment-bait verdict.
  - Example: hook "grandma is better than you" → end *GRANDMA STILL BETTER THO*.
  - Write 3 options and pick the best.
- **Every delivery = TITLE + DESCRIPTION (user, Dec 13):**
  - **Title:** it is a hook too (same rules as the text hook), with no hashtags. Exception: if the campaign requires hashtags in the title/caption, put them in the title.
  - **Description:** long, well-formed sentences explaining the video, then SEO keywords and every hashtag it needs. Campaign hashtags go here only if the campaign rules allow it.
- **Fundamentals first:** strong first sentence + title hook + clean captions. Pops, asterisks and SFX only sit on top.
- Full detail: `analysis/DEAGZ_GAMING.md` (HOOK RULE), `analysis/REF_SPEED_2026.md`.

## VIEWS PLAYBOOK (user, Dec 14). ALWAYS apply. Full research: `analysis/MODERN_HOOKS_2026.md`
- **Goal = VIEWS (CPM).** Views come from a 3-second hold, then a full watch, then a rewatch/loop. Likes come from the payoff. Comments push distribution.
- **Text hook formula:**
  - ≤ ~7 words, specific, one coloured keyword. The first frame already shows the stakes (visual-first).
  - Plant an open question or verdict ("should be ILLEGAL", "nobody warned him", "Fortnite let him do WHAT").
  - Beat the generic competitor titles ("BRO was NOT expecting this 😂"). Be more specific and more absurd.
  - Never use "watch till the end" or "in today's video".
- **Modern humor (late 2026):** aura / aura farming, crash out, cooked, chopped, lock in, -maxxing, 67, rage bait, "should be illegal", NPC, W/L, cracked, "chat".
  - Brainrot: Tung Tung Tung Sahur, Italian brainrot. Jynxzi meme: "Ahh almost almost" (Nov 2026).
  - Use slang only where it fits naturally. Forced slang reads as AI or boomer.
- **Loops:** one-joke clips of 7–15 s. The last beat flows back into the first frame. The end card is cut abruptly (~1.25 s).
- **Comments, without forced controversy:**
  - End on an open question, or leave a yes/no, W/L or "who's right" debate in the clip.
  - Add a pinned comment with ONE specific question (e.g. "be honest… twerk or dance? 🤔").
  - Use a controversial take only when the clip has one, never a negative portrayal on campaigns.
- **Edit density:** every beat gets a matching effect and SFX:
  - punch/crash zoom, shake, flash and whoosh on cuts
  - a red circle on the key thing (skin, face, object)
  - asterisks on silent reactions (*BITES LIP*, *CANNOT BREATHE*)
  - an instant replay with glitch + shutter when the visual IS the joke
- **Every delivery:** title hook (no hashtags unless the campaign needs them) + a long description (sentences + SEO keywords + hashtags) + a pinned comment question.

## Edit styles (named by the user)
- **DeagzGaming** (user, Dec 16: "this current style"): the gm33–gm47 style.
  - Split cam top + game bottom, title hook bar, captions, dense SFX/FX, short end card.
  - Built with `tools/xs/projects/_jy.py` `make()` → `tools/xs/build_xsf.py` → `src/xs/XSF.tsx`. Rules: `analysis/DEAGZ_GAMING.md`.
- **SigmaOhio** (user, Dec 16, no spaces): the full frame-by-frame replica of @deagzzzshorts (text, hooks, grade, transitions, endings, SFX).
  - Spec + progress: `analysis/SIGMA_OHIO.md`. Code: `tools/sigma/`, `src/sigma/`.
  - Text fit (same words on same frame, REF | REPLICA | DIFF): `tools/sigma/sfit2.py` + `tools/sigma/targets.json` → `make_looks.py` → `looks.json`. Build: `tools/sigma/build.py tools/sigma/projects/<name>.py`.
- **DeagzDefault** (older house style): `analysis/DEAGZ_DEFAULT.md`, `analysis/DEAGZZZ_STYLE.md`.
- **Research to reuse on EVERY short (saved, keep using):** `analysis/FUNNY_RUBRIC.md`, `analysis/VISUAL_RUBRIC.md`, `analysis/MODERN_HOOKS_2026.md`, `analysis/REF_SPEED_2026.md`, `analysis/DEAGZ_GAMING.md` (HOOK RULE). Campaign rules: `analysis/CORE_GAMING.md`, `analysis/JYNX_TOP7.md`.
- Pipeline: `tools/xs/build_xsf.py`, `tools/render_q.sh`, `src/xs/XSF.tsx`.

## Standing rules
- **Talk:** caveman mode (short replies). Times in PHT (UTC+8).
- **Workflow:** send stills + plan first, wait for the user, then render.
- **Repo is public:** never commit media, credentials or personal info.
  - The Whop key lives only in `~/.config/whop/api_key`.
- **Git:** push only to the session's `claude/...` branch.
