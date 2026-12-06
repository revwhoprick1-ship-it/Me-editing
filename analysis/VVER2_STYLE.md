# VVER2 style

VVER2 is the xstariix-style edit built for the Marlon clips. Build it with `tools/xs/build_xsf.py` and render it with `src/xs/XSF.tsx`.
The design references are in `analysis/XSTARIIX_STYLE.md`.

## Picture
- **Frame and crop:** Full vertical 9:16, cropped around the speaker's face. A shot never ends on a single stray frame.
- **Lip sync:** Every talking shot plays in sync with its own audio (`'sync'` clips). A voice-over line runs over B-roll, never over a silent face.
- **Grade:** An After Effects-style "quality fix" is applied only to the clips the edit uses. It is `GRADE` in the project file.
  - Light denoise.
  - S-curve contrast.
  - Saturation and vibrance.
  - Contrast-adaptive sharpening plus an unsharp mask.

## Text
Captions use LEMON MILK Bold (font family `LemonMilkBold`, locked to LEMONMILK-Bold.otf) in stacked layers:
- A thin dark edge and a 3D extrude down-right.
- A wide glow in the word's own color.
- A per-letter gradient, pale on the left and full color on the right.
- A slight darkening toward the bottom of each letter.
- A moving white highlight that slides across the letters.

Placement and animation:
- Speech captions build word by word at the lower-middle. They cut on phrase ends, and key words are colored.
- `*ACTION*` captions sit above the speech captions. They type in letter by letter with a keyboard sound.
- All captions slowly grow while they are on screen.

## Effects
- **Shot entrances:** A zoom-blur entrance with a black-and-white, yellow or white flash.
- **Color flashes:** Green for money or wins, red for shock, yellow for big moments, pink for embarrassing moments.
- **Hits:** Every flash, punch or emoji triggers a zoom punch, camera shake and RGB split (on red), and a riser that peaks on the hit.
- **Shot motion:** A slow push-in on every shot, plus a vignette.
- **Overlays and memes:**
  - Hand-drawn red circles or `vipfx_circle` sunburst rings that track the subject.
  - Emojis and memes placed beside faces, never on them.
  - Keyed / screen-blended pack overlays (`vipfx_trans` optical light-leaks, `xs/vipfx/snow.mp4`, particles/flares where they fit — only avoid stacking exploding-head emoji over face + particles + flare on the final beat).
  - The "A Few Moments Later" card.
  - A black-and-white rewind for "earlier that day".
- **Loop:** A fire burst at the start and end, so the Short loops.

## Sound
- **SFX: `vipfx` pack (`public/xs/sfx/vipfx/`, preferred) and `myinstants.com` (`public/xs/sfx/mi/`) only, never generated.** Every SFX must come from `public/xs/sfx/vipfx/` (preferred house pack; see `analysis/deagzzz/vipfx/VIPFX_PACK.md`) or `public/xs/sfx/mi/` (enforced by a runtime guard in `tools/xs/build_xsf.py`). Never synthesize, generate, or recreate SFX with ffmpeg, numpy, or any synth.
- Voices come from the demucs vocal stems. Every cut snaps to a gap between words, so no word is cut off.
- Music is a slowed song, about 15 dB under the voice.
- Automatic SFX:
  - A whoosh on every shot entrance.
  - A riser into every hit.
  - A per-color hit sound: ding, boom, shock or camera flash.
- Manual meme SFX, used only where they fit: vine boom, cash register, bruh, huh, glitch, crowd gasp, aww, mogged.
