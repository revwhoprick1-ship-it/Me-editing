# NEON TASK 17 — Step 2: Clip Selection (`tjr11`)

## 1. Visual Verification of TJR & Used Ranges
- **TJR verified via extracted frames:**
  - `footage/miami/miami1080.mp4` (`2301 s` & `2675 s` salon): TJR has a short buzzcut (bleached white in the salon segment at `2611+ s`).
  - `footage/tjr/vegas1080.mp4` (`585–647 s` & `1635–1695 s`): TJR has curly brown hair, goatee/mustache, white polo shirt, and gold watch (same creator as `tjr1`–`tjr5`).
- **Excluded (already used) ranges verified from `tools/xs/projects/tjr1.py`–`tjr10.py`:**
  - Miami: `221–260 s` (`tjr7`), `1918–1963 s` (`tjr10`), `2296–2460 s` (`tjr9`), `2475+ s` (`tjr6`, `tjr8`).
  - Vegas: `60–190 s` (`tjr4`), `653–685 s` (`tjr1`), `930–980 s` (`tjr3`), `1265–1495 s` (`tjr2`, `tjr4`), `1515–1605 s` (`tjr5`).

---

## 2. Three Candidates Considered

### Candidate 1 — Vegas `585.3–637.1 s` (`footage/tjr/vegas1080.mp4`): *"TJR Gives Away Free Cash in Vegas — Stranger Turns Down $500"* ✅ **CHOSEN**
- **Unused check:** `585–637 s` is completely before `tjr1` (`653.88 s`) and after `tjr4` (`184.91 s`). 100% unused.
- **TJR screen time:** **~95–100%** — TJR is in frame driving every beat, talking to every stranger, handing out bills, and delivering the punchline.
- **Arc (~23–25 s):**
  - **Hook (0.0 s, zero dead air):** Elevator two-shot — TJR holds cash out to a stranger: *"Excuse me — want some money to gamble with?"* → stranger takes it → TJR grins: *"There we go, you're our first victim! We're giving out money for people to gamble with."*
  - **Build-up:** Casino walkway two-shot/three-shot — TJR approaches a couple: *"You guys want a couple hundred bucks?"* → Dad: *"No."* → TJR: *"I swear I'm serious, take it! I'm giving away the profits!"* → Dad hesitates, realizes it's real, takes the bills → *"There you go, congratulations!"*
  - **Escalation:** Hallway two-shot — TJR holds cash out to the next passerby: *"Want some money?"* → *"I'm good."* → *"You're sure?"* → *"Okay."*
  - **Payoff:** Cuts to single-face close-up on TJR counting the bills the guy just refused: *"Wait... one, two... that's 500 bucks! Yo, what?!"*
  - **Ending (`deagend` + shake + song drop):** Slow-mo on TJR holding up the $500 fan of bills in disbelief + `*TURNED DOWN $500*`!
- **Why it wins:**
  1. **True IRL deagzzz DNA:** Directly mirrors `short3` (Waffle House tipping) and `limes.mp4` (`*GIVES MONEY*`) — generous, charismatic, funny, 100% positive portrayal of TJR.
  2. **Natural two-shots + purposeful single-face cut:** 3 distinct multi-person interaction two-shots (elevator, couple, passerby) followed by a punchy solo close-up on TJR for the `"500 bucks! Yo, what?!"` payoff — matching Step 1's exact framing rules!
  3. **Zero-echo `*...*` asterisks fit naturally:** Real silent physical actions (`*GIVES HIM CASH*` during the silent elevator handoff, `*THOUGHT IT WAS A PRANK*` / `*TAKES THE CASH*` during the dad's silent hesitation) + outro verdict (`*TURNED DOWN $500*`).
  4. **Clean visuals:** Crisp 1080p lighting in Caesar's Palace, no logos/watermarks, no AI content.

---

### Candidate 2 — Miami `1813.4–1869.9 s` (`footage/miami/miami1080.mp4`): *"Why TJR Keeps $9.6M Out of $10M in Puerto Rico (4% Tax)"*
- **Unused check:** Between `tjr7` (`260 s`) and `tjr10` (`1918 s`). 100% unused.
- **TJR screen time:** ~82% (TJR in black tee on right with 2 friends listening on left; reverse cut to friend in camo jacket asking *"Make 10 million right? How much you paying?"*).
- **Arc (~26 s):** *"4% federal income tax, 0% capital gains... everybody my age making the same money as me, I'm making double..."* → *"Make 10 million right? How much you paying?"* → *"400k, versus in the States 3 and a half [million]... so you get to keep 9.6!"*
- **Why runner-up:** Strong viral finance hook and good two-shot/three-shot framing, **but** it's pure sit-down talking with zero silent physical action beats — mid-video `*...*` asterisks wouldn't have the genuine unspoken physical action moments that Candidate 1 has.

---

### Candidate 3 — Vegas `1640.5–1694.0 s` (`footage/tjr/vegas1080.mp4`): *"Plays For Himself After Winning a Fan's Car → 5 Minutes Later Loses $11K"*
- **Unused check:** After `tjr5` (ends `1600.26 s`). 100% unused.
- **TJR screen time:** 100%.
- **Arc (~22 s):** *"This entire time we were playing for you guys — now I need to play for myself..."* → *"5 minutes later... I lost like 11k... we're gonna deduct that against the car — I'm kidding! One of you guys is winning a $45,000 car!"*
- **Why rejected:** **Zero two-shots** (TJR is alone talking to camera the entire clip — cannot satisfy Pass Bar #4's two-shot interaction requirement) and contains a baked-in SpongeBob `"5 MINUTES LATER..."` meme card at `1665 s`.

---

## 3. Final Decision
**Selected: Candidate 1 — Vegas `585.3–637.1 s` (`footage/tjr/vegas1080.mp4`, project `tjr11`).**
It maximizes every single pass bar: >=90% TJR screen time, instant first-sentence hook, 3 genuine two-shot interactions + 1 solo punchline close-up, authentic unspoken physical actions for deagzzz `*...*` asterisks, strong comedic/wholesome payoff, and positive `#TJR` campaign portrayal.
