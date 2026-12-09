# Neon task 10: decode 4 new deagzzz references (analysis only: no editing, no renders)

Run on Gemini 4 Neon (High). You do ALL the analysis. Claude only builds the video from your spec.

## References (1440x1920, 60 fps) in `footage/deagzzz2/`
- `ref_leaked.mp4` ("Bro leaked his secret game", 23 s): the user's MAIN reference, ESPECIALLY ITS ENDING.
- `ref_first_thought.mp4` (32 s)
- `ref_mrbeast.mp4` (26 s)
- `ref_bird.mp4` (42 s)

Use ffmpeg to pull out frames and audio, then look at them:
- Grab frames every 0.1–0.25 s around beats, and every frame around the ending.
- Measure; do not guess.
- Put all frame grabs in `/tmp/neon10/`, NOT in the repo. Never commit media.

## What the user says we got wrong (answer each one precisely)

1. **The ending.** Copy it exactly. There is a SPECIAL CC (colour correction) on the ending. Describe exactly:
   - Colour: colours, saturation, contrast, tint.
   - Look: vignette, blur, glow, black and white, flicker, grain, any overlay.
   - Timing: when it starts relative to the last line, and how long it lasts.
   - Motion: speed changes (slow-mo or freeze), zoom or scale moves.
   - Text on the ending: font, colour, size, position, animation.
   - Sound: SFX and music on the ending.
   - How the video ends: hard cut, fade, or loop point.

   Give a frame-by-frame timeline of the last 4 s of each reference, and say which elements all 4 share.

2. **Captions that follow the mouth or person.**
   - When does the caption track the speaker? Give its position relative to the mouth or face, with offsets in px at 1440x1920.
   - When is it fixed in the middle instead?
   - Font, size, colours, stroke, shadow, glow.
   - Words per caption, and the pop animation.

3. **`*ASTERISK*` action text that follows the person.** Same detail as captions:
   - Where it sits relative to the person, and how it moves.
   - Font and colour.
   - How long it stays.
   - Entry and exit animation.

4. **Effects.** List every effect with timestamps, for each reference:
   - zooms and punch-ins (scale %, duration, easing)
   - shakes, flashes, colour washes, blur
   - freeze frames, speed ramps, transitions, overlays

   Give the average FX per second.

5. **SFX.** The user says he mainly uses: an awkward sfx, vine boom, bell, "fahh" and camera shutter.
   - For every SFX: timestamp, which type, what it is synced to (word, reaction or cut), and loudness relative to the voice.
   - Which SFX does each ending use?
   - Compare against the files we have in `public/xs/sfx/vipfx/*.mp3`, `public/xs/sfx/mi/*.mp3` and `public/xs/sfx/se/*.mp3`. Name the best match for each.
   - List any sound we are MISSING (e.g. "fahh").

6. **Music.**
   - Is there BGM?
   - What is its level against the voice?
   - Does it drop out at the punchline or ending?

7. **Clip choice and pacing.**
   - What kind of moments are these (crazy or funny)?
   - Length, and the hook (first 1–2 s).
   - How is dead air removed? Jump cuts? How tight, in ms?
   - Does any shot ever show nobody or an empty frame? The user hates "looking at nothing".
   - Is there a top hook text? If so, its style and duration.

8. **Framing.**
   - Crop and zoom on the speaker, and face position in frame.
   - How the camera follows heads.

## Output
Write `analysis/neon10/SPEC.md`: a build spec Claude can follow literally.
- Use numbers: px at 1440x1920 AND converted to our 1080x1440 3:4 frame, seconds, hex colours, easing.
- Lead with a 15-line "MUST COPY" checklist.

Then create `analysis/neon10/DONE`.
