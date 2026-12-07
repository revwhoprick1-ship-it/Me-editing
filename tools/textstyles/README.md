# deagzzz Reusable Text Styles (`tools/textstyles/`)

Pixel-perfect replicas of the 11 `@deagzzzshorts` text styles extracted from full-resolution `1440×1920` source frames (`footage/deag3/npc.mp4` and `footage/deag3/limes.mp4`), built on top of the closest existing pack presets (`vipfx_text_*`, `se_text*`, `poori_text_*`) and tuned to match font, tracking, skew, gradient, 3D smooth bevel, stroke, shadow, luminous Deep Glow, moving textures, and entry animations.

Every style is stored as a standalone JSON file (`deagzzz_<name>.json`) read by **both**:
- Python CLI renderer: `tools/textstyles/render_text.py` (outputs transparent `.png`, transparent ProRes 4444 `.mov`, transparent VP9 `.webm`, or composited `.jpg`)
- Remotion React component: `src/textstyles/DeagzzzText.tsx`

## Style Catalog

| Style File | Base Preset | Used For in deagzzz Edits | Motion / Texture | CLI Usage Example |
|---|---|---|---|---|
| `deagzzz_yellow_shine.json` | `vipfx_text` | **Caption** (questions / hooks) | Per-word fade-in, creamy white→yellow gradient, luminous yellow bloom | `python3 tools/textstyles/render_text.py --style deagzzz_yellow_shine --text "GAYLORD JORHO" --out out.png --w 1440 --h 340 --dur 2.0` |
| `deagzzz_pink_italic.json` | `vipfx_text_money` | **Caption** (playful / punchy line) | BoldItalic `-2.5°` skew, subtle diagonal glint sweep, heavy drop shadow + magenta bloom | `python3 tools/textstyles/render_text.py --style deagzzz_pink_italic --text "GAYLORD JORHO" --out out.mov --w 1440 --h 340 --dur 2.0` |
| `deagzzz_split_green_red.json` | `se_text1` | **Accent word** (2-color / flag split) | Two-color green/red split with matching per-color Deep Glow bloom, fade-in/out | `python3 tools/textstyles/render_text.py --style deagzzz_split_green_red --text "GAYLORD JORHO" --out out.png --w 1440 --h 340 --dur 2.0` |
| `deagzzz_flag_tricolor.json` | `se_text1` | **Caption + accent word** (2-line flag tricolor) | Yellow top line + green/white/red tricolor accent word + white text, per-word fade-in | `python3 tools/textstyles/render_text.py --style deagzzz_flag_tricolor --text "GAYLORD JORHO" --out out.png --w 1440 --h 340 --dur 2.0` |
| `deagzzz_cyan_italic.json` | `se_text3` | **Caption** (side comment / realization) | BoldItalic `-5.0°` skew, electric cyan gradient, strong cyan Deep Glow, per-word fade-in | `python3 tools/textstyles/render_text.py --style deagzzz_cyan_italic --text "GAYLORD JORHO" --out out.mov --w 1440 --h 340 --dur 2.0` |
| `deagzzz_white_yellow_accent.json` | `vipfx_text` | **Caption + accent word** (house speech caption) | Upright crisp white base words + vivid yellow highlight on accent word, per-word fade-in | `python3 tools/textstyles/render_text.py --style deagzzz_white_yellow_accent --text "GAYLORD JORHO" --out out.png --w 1440 --h 340 --dur 2.0` |
| `deagzzz_red_stroke_lime.json` | `se_text4` | **Caption + accent word** (2-line emphasis) | Coral-red + crisp white outer stroke on top; **moving diagonal lime-yellow shine sweep** (0.68s cycle) over neon green on bottom | `python3 tools/textstyles/render_text.py --style deagzzz_red_stroke_lime --text "GAYLORD JORHO" --out out.mov --w 1440 --h 340 --dur 2.0` |
| `deagzzz_aura_crimson_bevel.json` | `vipfx_text_fade` | **Ending / \*asterisk\* realization** | Sculpted 3D crimson bevel + darker red outline, heavy shadow, fiery red Deep Glow, **flicker + subtle shine + ending float/slam** | `python3 tools/textstyles/render_text.py --style deagzzz_aura_crimson_bevel --text "*GAYLORD JORHO*" --out out.mov --w 1440 --h 320 --dur 2.0` |
| `deagzzz_money_lime.json` | `poori_text_gold_aura` | **\*Asterisk\* action popup** (money / win) | Neon lime-yellow→green gradient, lush green bloom, **snappy pop + continuous zoom-in** (`0.92→1.06`) | `python3 tools/textstyles/render_text.py --style deagzzz_money_lime --text "*GAYLORD JORHO*" --out out.mov --w 1440 --h 340 --dur 1.2` |
| `deagzzz_checking_orange_type.json` | `se_text5` | **\*Asterisk\* realization / action** (typed) | BoldItalic `-2.0°` skew, fiery red-orange with orange-gold bevel rim, **letter-by-letter typewriter reveal** | `python3 tools/textstyles/render_text.py --style deagzzz_checking_orange_type --text "*GAYLORD JORHO*" --out out.mov --w 1440 --h 320 --dur 1.5` |
| `deagzzz_ending_gold_sweep.json` | `poori_text_shine` | **Ending** (punchline callout) | Creamy lemon-yellow fill + **fast moving diagonal white shine stripe** (0.80s cycle) + deep crimson-red outer glow + **vertical blur slam-in & flicker** | `python3 tools/textstyles/render_text.py --style deagzzz_ending_gold_sweep --text "*GAYLORD JORHO*" --out out.mov --w 1440 --h 320 --dur 2.0` |

## CLI Reference (`render_text.py`)

```bash
# Transparent RGBA PNG (steady state)
python3 tools/textstyles/render_text.py \
  --style deagzzz_ending_gold_sweep \
  --text "*GAYLORD JORHO*" \
  --out /tmp/out.png --w 1440 --h 320 --dur 2.0 --no-entry

# Transparent ProRes 4444 video with alpha (for Premiere / AE / DaVinci / ffmpeg)
python3 tools/textstyles/render_text.py \
  --style deagzzz_ending_gold_sweep \
  --text "*GAYLORD JORHO*" \
  --out /tmp/out.mov --w 1440 --h 320 --dur 2.0

# Transparent WebM (VP9 + alpha, yuva420p)
python3 tools/textstyles/render_text.py \
  --style deagzzz_red_stroke_lime \
  --text "GAYLORD JORHO" \
  --out /tmp/out.webm --w 1440 --h 340 --dur 2.0
```

### Flags
- `--style`: Style slug (`deagzzz_yellow_shine` or `yellow_shine`) or explicit path to a `.json` file
- `--text`: Text string to render (supports `\n` for manual multi-line breaks; 2-line styles auto-split 2+ words cleanly)
- `--out`: `.png` (RGBA), `.mov` (ProRes 4444 `yuva444p10le`), `.webm` (VP9 `yuva420p`), or `.jpg`
- `--w`, `--h`: Output resolution (all pixel metrics scale automatically from `reference_width: 1440`)
- `--dur`: Duration in seconds (default `2.0`), `--fps` (default `60`), `--t` (still timestamp in seconds)
- `--bg`: Optional background image path to composite over
- `--no-entry`: Render full-opacity steady state at timestamp `--t`

## Remotion Component (`src/textstyles/DeagzzzText.tsx`)

```tsx
import {DeagzzzText} from '../textstyles/DeagzzzText';

<DeagzzzText
  style="deagzzz_ending_gold_sweep"
  text="*GAYLORD JORHO*"
  y={1200}
  durationInSeconds={2.0}
/>
```

`DeagzzzText` imports the exact same `tools/textstyles/deagzzz_*.json` files (or accepts a custom `DeagzzzStyleJson` object) and automatically scales from `reference_width: 1440` to the active Remotion composition width.
