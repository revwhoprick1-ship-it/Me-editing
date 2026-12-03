# Prompt: clone the VVER2 editing system

Paste everything below the line into your AI coding agent (Antigravity, Claude Code, Cursor and so on), with an empty folder or this repo open.

Source repo: https://github.com/revwhoprick1-ship-it/Me-editing (branch `claude/charming-gates-tzhexl`)

---

You are setting up and running my **VVER2** short-form video editing system. It turns long videos (vlogs, streams, films) into vertical 9:16 clips (1080×1920) for paid clipping campaigns on TikTok, Reels and Shorts. Only use the VVER2 style. Ignore VVER1, LJ, and anything else in the repo.

## 1. Get the code
```
git clone https://github.com/revwhoprick1-ship-it/Me-editing.git
cd Me-editing
git checkout claude/charming-gates-tzhexl
```
The VVER2 files that matter:

| File | What it does |
|---|---|
| `analysis/VVER2_STYLE.md` | The style spec. Read it first and follow it. |
| `tools/xs/build_xsf.py` | Builder. It reads a project file, cuts audio to the gaps between words, face-tracks the crop, grades the clips it uses, builds captions, mixes voice, music and SFX at −14 LUFS, and writes `src/xs/<name>.json` and `public/xs/<name>.wav`. |
| `tools/xs/projects/*.py` | One file per clip. Use `b3.py` (vlog), `e1.py` (stream split screen) or `c1.py` (4K vlog) as templates. |
| `src/xs/XSF.tsx` | Remotion renderer: shots, entrances, flashes, camera FX, circles, emoji and meme overlays, title, captions, action text. |
| `src/xs/textStyle.tsx` | The caption look: LEMON MILK Bold, dark edge, 3D extrude, light glow, per-letter gradient, moving highlight, auto-fit inside the frame. |
| `src/xs/TextLab.tsx` + `tools/xs/lab.sh` | Compares our text against a reference frame, pixel by pixel. |
| `src/Root.tsx` | Registers every `XS-<name>` composition. |
| `tools/render.sh` + `tools/export.sh` | Fast Remotion render, then the final H.264/AAC encode at −14 LUFS. |
| `tools/transcribe.py` | Word-level transcript (faster-whisper). |
| `tools/xs/track.py`, `tools/xs/balltrack.py` | Object and ball tracking, used for the red circles and for crops that follow the action. |
| `tools/lag.py`, `tools/xs/strayframes.py`, `tools/xs/cutcheck.py`, `tools/sheet.py` | QA checks: frozen frames, stray clips, cut-off words, contact sheets. |

## 2. Install the packages

**System**
- ffmpeg 6.x, with `cas`, `vibrance`, `chromakey`, `despill`, `loudnorm` and `ebur128`.
- Node.js 22 and npm.
- Python 3.11 or newer.
- Chromium or Chrome. For Remotion, a headless shell works; pass `--browser-executable=<path>` if Remotion can't find one.
- Optional: `yt-dlp` for Twitch VODs, and `gdown` for Google Drive files.

**Node:** run `npm install` in the repo. Key packages:
- `remotion`, `@remotion/cli`, `@remotion/fonts`, `@remotion/layout-utils`, `@remotion/media-utils` (all 4.0.538)
- `react` and `react-dom` 18.3.1
- `typescript`

**Python**
```
pip install faster-whisper==1.2.1 demucs==4.1.0 torch torchaudio opencv-python-headless numpy gdown yt-dlp shazamio
```
| Package | Used for |
|---|---|
| faster-whisper | Word timestamps. Use `small.en` by default and `medium.en` for noisy audio (`--model=medium.en`). |
| demucs (htdemucs, `--two-stems=vocals`) | Separates voice from music, so cuts and captions come from clean voice and the source's own music is removed. |
| opencv | Face detection and object tracking. |
| shazamio | Identifies songs in reference videos. Optional. |

**Models**, in `models/` (both are in the repo):
- `yunet.onnx`: the OpenCV YuNet face detector, for the face-tracked crop.
- `vittrack.onnx`: the OpenCV ViT tracker, for tracking objects with red circles.

If they're missing, download them from the OpenCV Zoo (`face_detection_yunet`, `object_tracking_vittrack`).

**Fonts** in `public/fonts/`:
- `lemonmilk/LEMONMILK-*.otf`: LEMON MILK by marsnev, from dafont. Free for personal use; donationware for commercial use.
- `montserrat-var-*.woff2` as the fallback.

## 3. Assets: one command gets them all
Run this after cloning and installing:
```
bash tools/xs/get_assets.sh
```
It downloads every asset that isn't in git from its original source.

| Asset | Where it comes from |
|---|---|
| Songs, most SFX, meme images (`think`, `laugh`, `rizz`), "A Few Moments Later", money-rain video | The EDITING RESOURCES Google Drive folder, https://drive.google.com/drive/folders/1Sf4n4Ve2tKlpiLiYoCbkFxcQIYEY1B0L. Downloaded with gdown into `public/resources/`. |
| `fire_whoosh`, `whoosh`, `ding`, `impact` SFX | Mixkit (free): `assets.mixkit.co/active_storage/sfx/<1341, 1714, 271, 833>/<id>-preview.mp3` |
| `vineboom`, `cash`, `bruh`, `crowdshock`, `glitch`, `boom`, `fastwhoosh` | Myinstants: `myinstants.com/media/sounds/<file>.mp3` (file names are in the script) |
| `moneyfall_a.webm` (money rain without the green screen) | Built by the script from `money fall.mp4` with ffmpeg `chromakey` + `despill` into VP9 alpha |
| Fire burst overlay (`public/xs/fire.mp4`) | Mixkit stock video 48288 |
| Apple emoji PNGs (`public/xs/emoji/`) | Already in git. More can be fetched from `em-content.zobj.net/source/apple/391/<name>_<code>.png`. |
| LEMON MILK font | Already in git (`public/fonts/lemonmilk/`). Original: dafont.com/lemon-milk.font |
| Face and tracking models | Already in git (`models/yunet.onnx`, `models/vittrack.onnx`). Originals: OpenCV Zoo. |
| Whisper and demucs models | Download themselves on first use (`small.en`/`medium.en`, `htdemucs`). |

Not in git and not downloadable by the script: campaign footage. Put each campaign's source videos in `footage/<campaign>/`, then hard-link or copy them into `public/xs/` so Remotion can serve them.

One file is a stand-in: the original keyboard-typing SFX had no known source, so the script uses `typing sfx.mp3` from EDITING RESOURCES instead.

## 4. How to make a VVER2 clip
1. **Read the campaign brief.** List the required names, hashtags, banned timestamps, logo rules and topic.
2. **Get the footage.** Use only the campaign's provided files. For Twitch, use `yt-dlp --download-sections` or download the audio only first. For Drive, use `gdown <fileId>`. Don't use proxies or tricks to get past YouTube's bot checks; ask me to download it instead.
3. **Find the moments.** Transcribe the audio, find loudness spikes, and read the transcript around each one. Pick **funny or action moments, not storytelling**.
4. **Prepare the audio.** Cut the section to wav and run `python3 -m demucs -n htdemucs --two-stems=vocals -o <dir> <file>.wav`. Then transcribe the vocals, or reuse the full transcript with an offset.
5. **Prepare the video.**
   - 4K sources: scale the section to 1440p first.
   - Streams: build a split screen with the face cam on top and gameplay below (see `e1`).
   - Source must be 1080p or less at 30 fps or less for normal render speed.
6. **Write `tools/xs/projects/<name>.py`.** Copy a template and set:
   - `SRC`, `SRC_STATIC`, `SRC_W`/`SRC_H`/`VH` (when the source isn't 1920×1080), `STEMS`, `WORDS`.
   - `SEGS`: each segment has `aud` ranges (add `'pin_in'`/`'pin_out'` to lock a cut) and `v` shots. Use `'sync'` so the picture follows the audio, `'face'` for face tracking, or x keyframes to follow an object.
   - `fx`: `action`, `flash`, `circle`, `emoji`, `overlay`, `punch`.
   - `GLOBAL_FX` with a `title` (the top text hook; `|` splits lines and `~word` colors a word).
   - `MUSIC` with `rel_db` (−9 to −11), `SFX`, `COLORS`, `FIX`, `CENSOR`.
7. **Register** the JSON in `src/xs/XSF.tsx` (the import list and `FPROJECTS`). Create a stub `src/xs/<name>.json` first.
8. **Build:** `python3 tools/xs/build_xsf.py tools/xs/projects/<name>.py`.
9. **Check stills:** `npx remotion still src/index.ts XS-<name> out.png --frame=N`.
10. **Render:** `tools/render.sh XS-<name> out/xs/<name>_d1.mp4`.
11. **QA** (section 6), then send me the draft **before** any redo.

## 5. VVER2 rules (from real rejections, don't break them)
**Structure**
- Every clip has a **text hook** on top (casual words, never AI-sounding), then a **hook** in the first 1–2 s, a **buildup**, and a **payoff**.
- Length is 18–32 s. End mid-moment so it loops. No end card and no black-and-fire outro.
- No effect in the first second; start on a clean frame.

**Audio**
- No cut-off speech. Every cut lands in a gap between words. Pin the cut by hand when the auto-snap is wrong.
- Voice lines never play over a silent face. Use lip-synced `'sync'` shots, and put voice-overs on B-roll.
- Music is a non-funk song from BGSONGS at `rel_db` −9 to −11, so it's never too loud or too faint.
- Use 1–3 SFX per clip, plus keyboard typing on `*ACTION*` captions. Keep `AUTO_SFX = False` unless I ask for more.

**Picture**
- No stray clips: no shot under about 0.5 s except the intended 2-frame punch.
- Start each shot on the source's own camera cut, not 1–4 frames before it.
- No random or repeated shots; every shot matches what's being said.
- Text stays inside the frame, off faces, and away from the bottom edge.
- Keep the glow at the `textStyle.tsx` defaults. Keep side emojis off unless they fit.
- Crop out burned-in subtitles, watermarks and other logos.
- Decent 1080p is the target. Don't render from 4K at 60 fps.

**Campaign**
- Use the required creator name in the on-screen text and caption, plus the required hashtags.
- No negative framing, no other logos, English only.

**Privacy**
- Never put my credentials, keys, email or personal details in files, commits or outside requests.

## 6. QA before sending
- `python3 tools/lag.py <out>` shows 0 repeated frames.
- `python3 tools/xs/strayframes.py <out>`: check every flagged frame by eye. Only intended punches and the source's own whip pans are allowed.
- Loudness is about −14 LUFS: `ffmpeg -i <out> -af ebur128 -f null -`.
- Transcribe the final render: no word is cut or doubled.
- A contact sheet (`tools/sheet.py`) shows no text off screen, no covered faces and no wrong shots.

## 7. What to send me for each clip
- The MP4.
- The hook, buildup and payoff, plus the music and SFX used.
- Anything I should check, such as blood, logos or weak shots.
- A title and description with the required names and hashtags, worded fresh for every post.

Commit and push after each finished clip.
