# VISUAL CLIP RUBRIC (2026): score what the clip SHOWS, not just what is said

Run this alongside `FUNNY_RUBRIC.md` on EVERY candidate. Pull frames every 1–2 s across the whole clip (not just one frame) plus the facecam, then score.

Pass bar: **≥ 20 / 30**, and no 0 on #1, #5 or #9. Final pick = highest **FUNNY + VISUAL** (out of 60). Both rubrics must pass.

| # | Criterion (0–3 each) | What a 3 looks like | Evidence |
|---|---|---|---|
| 1 | **Reaction face** | The facecam shows a big, readable emotion (shock, rage, laughing fit, disbelief) at the key beat | Photos with faces get ~38% more likes and ~32% more comments (Bakhshi, Shamma & Gilbert, CHI 2014). Emotions spread to viewers (emotional contagion, Hatfield et al. 1993) |
| 2 | **Freeze-worthy peak frame** | One frame works as the ending freeze AND the thumbnail on its own: a face mid-reaction plus the key object | The ending freeze + asterisk needs a strong still. Close-up and medium framing matter for TikTok virality (Ling et al. 2021) |
| 3 | **On-screen action** | Something visibly happens: a kill, a death, a fall, a reveal, a glitch, an emote, the skin doing something. Not idle menus | High-sensation visual features predict short-video engagement (multimodal Reels study, 2026) |
| 4 | **Change rate** | The picture changes every ~2–3 s (new screen, camera move, face shift), so there are no long static stretches after cuts | Fast, edited pacing is the platform norm (TikTok humor study 2024). Static stretches = scroll |
| 5 | **Campaign focus visible** | The campaign item (Jynxzi: Post Malone skin or first-person view) is big, clear and the MAIN subject for most of the clip | Campaign rule (a hard gate) |
| 6 | **Phone readability** | The key thing still reads at 9:16 / 3:4 crop on a phone: not tiny UI text, not a far-away speck | Viewers watch on small screens, and the crop removes the edges |
| 7 | **First frame hook** | Frame 0 is already interesting: a face mid-reaction, mid-action or a weird visual. Not a loading screen or lobby | First seconds decide the swipe (YouTube Shorts / TikTok retention practice) |
| 8 | **Visual matches joke** | What you SEE backs up what is SAID (a roast about the skin while the skin is on screen; "I'm better than you" while he dies) | Incongruity between modalities raises humor ratings (Vine incongruity study) |
| 9 | **Clean frame** | No logos, sponsor overlays, warning or loading screens, ads, or other creators' branding in key moments | Campaign rule: no logos. Loading screens kill retention |
| 10 | **Visual variety** | At least 2 distinct visual states (locker → gameplay, face close-up → wide), which feeds the split layout | Keeps the change rate up without fake zooms |

## Auto-fail (VISUAL = 0)
- The campaign item is not visible for most of the clip.
- The key beat happens on a black, loading, warning or menu screen with a still face.
- A logo or sponsor is on screen at the payoff.

## How to check (every time)
1. `ffmpeg -ss A -t D -vf fps=1,scale=480:-1` over the whole clip, then a contact sheet.
2. Mark the peak frame (for the freeze/thumbnail) and the first frame.
3. Score 1–10 and write `VISUAL xx/30` next to `FUNNY xx/30` in the project docstring.

## Sources
- Bakhshi, Shamma & Gilbert (2014), *Faces Engage Us*, CHI — https://www.news.gatech.edu/news/2014/03/20/face-it-instagram-pictures-faces-are-more-popular
- Ling et al. (2021), *Slapping Cats, Bopping Heads, and Oreo Shakes: Indicators of Virality in TikTok* — https://arxiv.org/abs/2111.02452
- Multimodal short-video engagement (Instagram Reels, sensation value) — https://arxiv.org/html/2604.19995
- Hatfield, Cacioppo & Rapson (1993), *Emotional Contagion*, Current Directions in Psychological Science 2:96–99
- Incongruity in short videos (Vine) — https://escholarship.org/uc/item/2f78q0pd
- TikTok humor + pacing (Spanish creators, 2024) — https://revistascientificas.us.es/index.php/Ambitos/article/download/24546/22552/121249
