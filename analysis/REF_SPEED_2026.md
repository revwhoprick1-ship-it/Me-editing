# Ref: "Bro was NOT Having A Good Time Back Then" (Speed/Jynxzi Fortnite, 43.8 s, 720x960)

Layout is split. The facecam is on top and the game below. The seam caption sits in the middle, word by word.
Captions are coloured per speaker: Speed is green or yellow, the other guy is pink or red.
A fixed top hook reads "*ISHOWSPEED IN 2026*" in green italic with asterisks.

## When each effect fires (measured: colour/brightness spikes + audio onsets)

| t (s) | What happens on screen / speech | Effect + SFX |
|---|---|---|
| 0.0 | Hook "SPEED MY REBOOT CARD EXPIRES IN 70 SECONDS" | Boom on frame 1 |
| 1.7–2.3 | Cut to a new speaker | Blue→green colour wash + low hit |
| 3.0 | Speed's loud reaction "BRO YOU THINK" | Red wash + vine boom (strong match 0.97) |
| 6.1 | "WAIT!" (sudden) | Yellow wash + white flash + hit |
| 8.0, 13.3 | Speaker switch | Green wash + hit |
| 9.2–12.4 | Counts "3, 2, 1" | Big number captions, each with a hit |
| 12.4 | Jumps on the rocket, no speech | Asterisk **\*JUMPS\*** + boom |
| 16.2 / 18.6 | Story beats ("memory box", "Mongraal") | White flash transition |
| 18.6 | Says "MONGRAAL" | **Photo pop-up** of Mongraal's face (cut-out) in the game half, next to the player, on the word |
| 23.5 | Flashback starts | White flash + boom, quote captions "*RONALDO AND SPEED THREE YEARS AGO*" |
| 25.6, 29.3 | Reaction faces | Yellow wash + hit |
| 27.4 | Friend laughs, no words | **\*LAUGHING\*** + cyan/pink wash |
| 31.4 / 33.6 | "HELP ME" panic | Cyan wash, then red wash + boom |
| 36.4 | "SPEED FALLING OFF ROCKET" | White flash + **red circle** drawn on the tiny falling player |
| 40.8 | Hits the ground | Red wash + vine boom (0.98) + **\*TAKES FALL DAMAGE\*** |
| 41.5→end | Ending | Blur/zoom whip → freeze, 😭 emoji + red arrow pointing at him, **\*WHAT A MEMORY\***, music swell |

## Rules learned
1. **Asterisk text = an action with no words.** Examples: \*JUMPS\*, \*LAUGHING\*, \*TAKES FALL DAMAGE\*. It is never used on speech. While it shows, it replaces the caption.
2. **Colour wash + hit = a beat change.** That means a new speaker, a sudden loud reaction, or a payoff. Red is for pain/fail. Green/yellow is for hype or a switch. Cyan/pink is for laughs.
3. **Vine boom only on the biggest reactions.** It lands on the face or the fail, with a red wash.
4. **Photo pop-up on a keyword.** It is a real cut-out photo with a transparent background, placed in the game half by the action, on the exact word. It is never an emoji in the top-middle.
5. **White flash = a story transition** (into a flashback, or a new segment).
6. **Circle highlight** when the subject is tiny or off in the distance.
7. **Ending** = whip blur into a freeze, then emoji + arrow + an asterisk summary line.

## Applied in gm21 (Jynxzi muted by a random)

| Moment | What was added |
|---|---|
| "I MUTED that guy" | Muted-mic photo pop + pop SFX |
| Hand over mouth | Red wash + vine + **\*COVERS MOUTH\*** |
| Cringe face after "he doesn't know who you are" | Cyan wash + awkward SFX + **\*CRINGES\*** |
| "I'm good, DAWG" | Corgi-with-glasses photo pop + pop SFX |
| Ducks out of frame laughing | **\*LAUGHING\*** over the face area, so the caption stays + sitcom laugh + shake |
| "I HEARD him, bro" | Green wash + vine, then the deagend ending **\*HE HEARD EVERYTHING\*** 😭 |

## User rules added (Dec 13)
- Asterisk action text = **typewriter** reveal (hard per-char, ~0.045 s/char) + **keyboard typing SFX** for exactly the typing time.
  Only on asterisk text. Set `type=True` on an r3text event; build_xsf measures exact per-char edges from prefix renders.
  `_jy` auto-adds `vipfx/keyboard_typing_sound_effect.mp3` (ss 0.25).
- Text hook: colour the keywords with `{#hex:WORD}` markup (e.g. `{#22b8ff:SCOPING}`, `{#ff1f1f:BEHIND}`).
- Clip choice: in-game funny moments that the screen actually shows (death, getting beamed), not just talk.
