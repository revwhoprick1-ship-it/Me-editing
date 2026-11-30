# xstariix style (from 3 refs: v4 "Speed can't drive in GTA 6", v5 "Speed found his Dad", v6 "Speed killed the Terminator")

Refs were uploaded by the user (YouTube downloads are blocked here). They are 480x640, 30 fps, AAC 48 kHz.

## Layout
- Split screen: the streamer cam fills the top half and the content/gameplay fills the bottom half.
- A thin white line sits at the seam, about 4 px at 640 tall (about 12 px at 1920).
- The @XSTARIIX watermark sits centered in the bottom half. The Marlon campaign bans logos, so we skip it.
- Outros can go full screen. In v6 the last 8 s is a single full-frame movie clip.

## Captions
- The font is a wide geometric bold sans, all caps, with slight tracking (Montserrat ExtraBold/Black class).
- Captions sit centered on the seam, mostly overlapping the bottom edge of the cam half. Max 2 lines.
- Speech captions build word by word: words add up until the phrase ends, then clear.
- Most words are pure white with a hard dark drop shadow straight down.
- One or two key words per phrase are colored (yellow, green, red, cyan or pink) and glow in their own color.
- Action captions use asterisks, e.g. `*SPEED SHOCKED*`, `*SAVES HIM*`, `*TERMINATOR WALKS IN 🤖*`. They type in letter by letter and are often red, green or yellow.
- Small context tags appear above a caption in a smaller white font, e.g. `(MISSION)` over `GETTING JASON OUT OF THE HOSPITAL`.

## Hook (first 1-2 s)
- Starts on the loudest or funniest raw line, with no title card ("Yo I'm really driving a scooter bro", "Yo I'm in the game!", "Holy crap chat").
- An energy overlay (red/orange lightning sparks) covers the first ~0.5 s.
- A red hand-drawn circle highlights the subject in the content half.
- A color flash lands on the key word.

## Effects
- Full-frame color flashes (red, green, yellow, cyan or magenta tint) for 2-6 frames on key words and reactions.
  - Green goes with money or saves, red with danger or a "WAIT", cyan with a "WHAT?".
- Hand-drawn red ellipse/circle around names, objects or locations (WATKINS sign, Sahara truck, map pin).
- Apple-style emoji PNGs with glow: 💰💰💰 for money, ☠️ for the outro, 🥹 for the wholesome outro, 🤖 inside a caption.
- Time skip: a black-and-white segment with a ⏩ icon and the caption `YEARS LATER...`.
- Inserted screenshot (a Google search result) over the content half.
- Zoom-blur or B&W punch flash. White flash or light leak between sections.
- Outro: a big emoji at the seam, an asterisk caption (`*GTA ENCOUNTERS ARE CRAZY*`, `*W ROCKSTAR FR*`, `*ROCKSTAR COOKED*`), then a fire/film-burn light leak over the last ~0.5 s.

## Music (Shazam on the demucs no-vocals stem)
| Ref | Track | Mood |
|---|---|---|
| v4 | "Lunar Celestia Funk (Super Slowed)", TOKYOPHILE & MC Pogba | chaos/funny |
| v5 | "blue (slowed down)", yung kai | wholesome/emotional |
| v6 | "FUNK ABNORMAL (Slowed)", sxid | hype/aura |

- Slowed funk/phonk for funny or hype clips, a slowed sad-pop song for wholesome ones.
- The music is low-passed (muffled) under long dialogue stretches and opens back up on hype moments (v4 20.7-26.6 s and 30.8-35.3 s).

## SFX (to confirm against downloaded candidates)
- v4 2.9-7.2 s: broadband noise, the car crash (game audio plus a crash SFX).
- v4 17.7 s (green "SAVES HIM" flash): a bright harmonic chime/ding.
- v4 30.3 s ($$$ emoji): a short bright transient with harmonics, likely a cash-register cha-ching.
- Outro: boom/impact under the emoji.

## Round-2 findings (used in tools/xs/build_xsf.py + src/xs/XSF.tsx)
- **Layout:** the refs split the screen only because Speed plays a game. For vlog sources like Marlon, use the full 9:16 frame cropped around the speaker's face, with the same text and effects.
- **Flashes (measured):** full tint on the hit frame, then an exponential fade. Green, yellow, cyan and pink fade in about 0.5 s; red fades in about 0.7 s.
- **Speech captions:** words appear instantly, with no pop or scale. Lines run up to about 24 characters before wrapping, with wide tracking (about 0.06 em).
- **Action captions:** typed at about 1 letter per frame.
- **SFX:** found by subtracting the known song from the ref's no-vocals stem, then scoring 530 online candidates (Mixkit and Myinstants) at each hit.

| Mixkit file | Use | Match |
|---|---|---|
| `fire_1341` (fire whoosh) | fire-burst intro/outro | 0.80–0.84 in v5 and v6 |
| `whoosh_1714` | red flash | 0.78 in v4 |
| `coin_271` | ding on green/positive hits | recurring in v4 |
| `impact_833` | impact hits | recurring in v4 |

- **Time-skip sound:** the rising sweep at v5 9.2 s is the clip's own audio, speed-ramped. It is not a separate SFX, so we speed-ramp real footage, reversed for "earlier that day".
- **Music muffle:** the music is low-passed under long dialogue (v4 20.7–26.6 s and 30.8–35.3 s) and opens on the punchline flash.
- **Punch transition (v6 15.0 s):** one posterised B&W frame, one white frame, then the cut.
