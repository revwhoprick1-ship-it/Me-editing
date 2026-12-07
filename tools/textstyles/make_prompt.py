"""Build DEAGZZZ_TEXT_STYLES_PROMPT.md: one self-contained paste-in spec of the 11 deagzzz text styles."""
import json,glob,os
D=os.path.dirname(os.path.abspath(__file__))
def rnd(x):
    if isinstance(x,float): return round(x,2)
    if isinstance(x,dict): return {k:rnd(v) for k,v in x.items() if k not in ('ref','calib','metrics','reference_width')}
    if isinstance(x,list): return [rnd(v) for v in x]
    return x
def drop_off(x):
    if isinstance(x,dict):
        if x.get('enabled') is False: return None
        o={k:drop_off(v) for k,v in x.items()}; return {k:v for k,v in o.items() if v is not None}
    if isinstance(x,list): return [drop_off(v) for v in x]
    return x
out=["""# deagzzzshorts TEXT STYLES — paste-in spec (11 styles)

You are given 11 text styles copied from @deagzzzshorts (IShowSpeed shorts editor), measured from his 1440x1920 frames. Rebuild them in whatever tool you use (After Effects, Alight Motion, CapCut, Remotion/React, CSS/Canvas, Python/PIL). Every number is in PIXELS AT 1440 px FRAME WIDTH. Scale linearly for other sizes (1080 wide = x0.75).

## Font
Lemon Milk (free font). Bold for upright, BoldItalic for italic styles. ALL CAPS. `tracking_em` = extra letter spacing in em. `skew_deg` = extra slant. `size` = font size in px. `stretch_x` = horizontal scale.

## How to draw a style (layer order, back to front)
1. **shadow** items with `layer:"back"`: blurred copy of the text in `color`, offset `dx,dy`, gaussian `blur` px, grown by `spread` px, at `opacity`.
2. **glow** items: blurred copies of the text (radius = blur px) in `color` (`"inherit"` = the slot's `glow_color`) at `opacity`, scaled by `glow_scale`. `blend:"add"` = additive/screen (bloom), `"normal"` = normal. Shadows with `layer:"mid"` go between glow 0 and glow 1.
3. **shadow** items with `layer:"under_fill"`: tight drop shadow right under the letters.
4. **stroke2**, then **stroke**: outline `width` px, `position` outside/center/inner, `softness` = edge blur.
5. **fill**: `solid` color, or `linear_gradient` (angle_deg 180 = top→bottom; `stops` = [position 0..1, hex] over the text box).
   - **turbulence** (moving texture) is mixed into the fill. It is fractal/cloud noise that EVOLVES IN PLACE (it does NOT slide across). Use `scale_px` = blob size, `evolution_hz` = how fast it churns, `strength` = mix amount, `color_hi`/`color_lo` = noise colors, `blend:"two_tone"` = lerp lo→hi by noise then mix into the fill by strength. AE: Fractal Noise with Evolution keyframed, colorized, clipped to the text.
   - **bevel** = inner 3D bevel. Light from `angle_deg`; `highlight_color/strength` on the lit edge, `shadow_color/strength` on the far edge, `radius` px depth, plus an optional `inner_rim` glow just inside the edge.
6. **finish**: `edge_soften_px` = slight blur on the whole text, `chroma_bleed` = colour blur (video softness).

## Multi-colour text (`slots`)
A style with `slots` colours parts of the text differently. Each slot overrides fill / glow_color / stroke / bevel / turbulence.
- `line0`/`line1` = first/second line.
- `accent` = the key word.
- `slot_a`/`slot_b` = first/second half of the text.
- `punct` = ? ! *

`color_mode` says how the slots are assigned.

## Animation (`animation`)
- **Entries:**
  - `word_fade` = each word fades in, `word_stagger_s` apart, over `word_fade_s`.
  - `typewriter` = each letter appears, `char_stagger_s` apart.
  - `pop_scale` = quick overshoot pop.
  - `ending_slam` = slams in with a vertical blur (`entry_blur_y` px, `entry_blur_dur_s`).
  - `fade` = plain fade in.
- **Over the text's life:** scale goes `scale_start` → `scale_end`. Gentle float: `float_amp_px` position wobble and `float_rot_deg` rotation wobble.
- **Exit:** fade out over `exit_fade_s`.

## When deagzzz uses which style
- **Normal speech captions:** yellow_shine, pink_italic, cyan_italic, white_yellow_accent (the accent word = the key word). The colour changes between captions to keep it fresh.
- **Two-colour word or name / flag joke:** split_green_red, flag_tricolor.
- **Two-line emphasis:** red_stroke_lime.
- ***ASTERISK* realizations / actions** (`*CHECKING*`, `*GIVES MONEY*`): checking_orange_type (typed in, with keyboard typing SFX), money_lime (pop). Placed a bit above centre.
- **Ending punchline:** aura_crimson_bevel, ending_gold_sweep (slam in, with the ending shake).
- **Position:** captions sit centred at about 42% of the frame height. One line, 1–4 words, Lemon Milk caps.

## The 11 styles (exact parameters)
"""]
for f in sorted(glob.glob(os.path.join(D,'deagzzz_*.json'))):
    d=json.load(open(f)); name=os.path.basename(f)[:-5]
    use=d.get('usage',''); desc=d.get('description','')
    c=drop_off(rnd({k:v for k,v in d.items() if k not in ('name','display_name','usage','description','base_preset')}))
    if 'font' in c: c['font']={k:v for k,v in c['font'].items() if k not in ('file','family','weight')}
    out.append(f"### {name}\nUse: {use}. {desc}\n```json\n{json.dumps(c,separators=(',',':'))}\n```\n")
open(os.path.join(D,'DEAGZZZ_TEXT_STYLES_PROMPT.md'),'w').write('\n'.join(out))
print(len('\n'.join(out)),'chars')
