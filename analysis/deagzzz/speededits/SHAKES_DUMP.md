# Alight Motion Preset Dump: `Speed Edits Shakes`

- **Source XML:** `footage/packs/speededits/shakes.xml` (gitignored; do not commit XML)
- **Canvas:** `970×1069` @ `60 fps` | **Duration:** `7.666s` (`7666 ms`) | **BG:** `#ff000000`
- **Alight Motion Version:** `com.alightcreative.motion/5.0.273.1028417`
- **Bookmarks (ms):** `[3425, 5091]`
- **Totals:** `9` layers (`{'media': 6, 'text': 3}`), `74` effects, `225` keyframes
- **Fonts:** `{'googlefonts?name=Mirza&weight=400': 3}`

## Effect Counts

| Effect (`short`) | Count |
|---|---:|
| `randomdisplace` | 14 |
| `oscillate3` | 10 |
| `shake2` | 8 |
| `shake` | 5 |
| `tile` | 4 |
| `exposure` | 4 |
| `motionblur4` | 4 |
| `oscillate` | 4 |
| `chromakey` | 3 |
| `dblur` | 3 |
| `deepglow2` | 3 |
| `motionblur3` | 2 |
| `swing2` | 2 |
| `oscillate2` | 2 |
| `innerblur` | 1 |
| `pinchbulge2` | 1 |
| `hexarray` | 1 |
| `satvib` | 1 |
| `pixelate2` | 1 |
| `flicker2` | 1 |

## Media References

- `content://media/external/images/media/1000008930` -> `40cf48717ed9caada847d783ae962fb6.jpg` (`736×899`, `image/jpeg`)
- `content://media/external/images/media/1000008943` -> `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` (`736×981`, `image/jpeg`)

## Timeline Overview (Sorted by Start Time)

| # | Start | End | Dur | Type | Name | Effects |
|---:|---:|---:|---:|---|---|---|
| 0 | 0.000s | 3.433s | 3.433s | media | `40cf48717ed9caada847d783ae962fb6.jpg` | tile, motionblur3, swing2, oscillate3, oscillate3, randomdisplace, randomdisplace, shake, shake, shake, exposure, tile(hidden), randomdisplace, oscillate2, motionblur3, innerblur, pinchbulge2, hexarray, satvib |
| 1 | 0.000s | 3.432s | 3.432s | media | `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` | chromakey |
| 6 | 0.000s | 3.416s | 3.416s | text | `Text: SHAKE 1` | deepglow2 |
| 7 | 3.416s | 5.083s | 1.667s | text | `Text: SHAKE 2` | deepglow2 |
| 2 | 3.433s | 5.098s | 1.665s | media | `AirBrushVideo1758886194533.png` | motionblur4, tile, exposure, dblur, dblur, pixelate2, shake2(hidden), oscillate3, oscillate3, randomdisplace, shake(hidden), randomdisplace, randomdisplace, oscillate, oscillate, shake(hidden), shake2(hidden), randomdisplace, oscillate3, shake2(hidden), oscillate3, shake2(hidden), oscillate, oscillate3, shake2(hidden), randomdisplace, randomdisplace, randomdisplace, oscillate3, oscillate2, randomdisplace, oscillate, oscillate3, oscillate3, swing2, shake2(hidden), shake2(hidden), randomdisplace, flicker2, exposure |
| 3 | 3.433s | 5.098s | 1.665s | media | `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` | chromakey |
| 8 | 5.083s | 7.665s | 2.582s | text | `Text: SHAKE 3` | deepglow2 |
| 4 | 5.100s | 7.666s | 2.566s | media | `40cf48717ed9caada847d783ae962fb6.jpg` | tile, motionblur4, exposure, randomdisplace, randomdisplace, shake2, dblur, motionblur4 |
| 5 | 5.100s | 7.665s | 2.565s | media | `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` | chromakey, motionblur4 |

## Full Layer & Effect Dump (XML Stacking Order: Bottom to Top)

### Layer 0: `40cf48717ed9caada847d783ae962fb6.jpg` (media, id=`102410857`)

- **Time:** `0.000s – 3.433s` (dur `3.433s`, ms `0–3433`) | shape=`.rect`, fillType=`media`
- **Media:** `40cf48717ed9caada847d783ae962fb6.jpg` (736×899, type=`image/jpeg`)
- **Shape Properties:** size(vec2)=`437.500000,534.500000`
- **Transform:**
  - `location`: `475.000000,534.500000,0.000000`
  - `scale`: `1.138447,1.138447`
- **Effects (19):**
  1. **`tile`** (`com.alightcreative.effects.tile`)
     - `mirror` (bool): `true`
     - `scale` (float): `1.000000`
     - `phase` (float): `0.000000`
     - `vertoffs` (bool): `false`
     - `angle` (float): `0.000000`
  2. **`motionblur3`** (`com.alightcreative.effects.motionblur3`)
     - `tune` (float): `0.300000`
     - `useScale` (bool): `false`
     - `usePos` (bool): `true`
     - `useAngle` (bool): `true`
  3. **`swing2`** (`com.alightcreative.effects.swing2`) (local)
     - `a1` (float): [t=0.0000 / +0.000s / @0.000s -> `-17.000000`] -> [t=0.4961 / +1.703s / @1.703s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.008571404 1.0`]
     - `a2` (float): [t=0.0000 / +0.000s / @0.000s -> `17.000000`] -> [t=0.4961 / +1.703s / @1.703s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.008571404 1.0`]
     - `freq` (float): [t=0.0000 / +0.000s / @0.000s -> `8.880000`] -> [t=0.6065 / +2.082s / @2.082s -> `0.100000`]
     - `phase` (float): `0.000000`
     - `type` (int): `0`
  4. **`oscillate3`** (`com.alightcreative.effects.oscillate3`) (local)
     - `angle` (float): `0.000000`
     - `freq` (float): [t=0.0000 / +0.000s / @0.000s -> `8.000000`] -> [t=0.6065 / +2.082s / @2.082s -> `0.000000`]
     - `mag` (float): [t=0.0061 / +0.021s / @0.021s -> `400.000000`] -> [t=0.3868 / +1.328s / @1.328s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0042016828 1.0`]
     - `direction` (int): `0`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  5. **`oscillate3`** (`com.alightcreative.effects.oscillate3`)
     - `angle` (float): `90.000000`
     - `freq` (float): [t=0.0090 / +0.031s / @0.031s -> `6.000000`] -> [t=0.5966 / +2.048s / @2.048s -> `2.000000` ease=`cubicBezier 0.0 0.48863637 0.6316425 1.0`]
     - `mag` (float): [t=0.0090 / +0.031s / @0.031s -> `230.000000`] -> [t=0.3233 / +1.110s / @1.110s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.03994641 1.0`]
     - `direction` (int): `0`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  6. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`) (local)
     - `evolution` (float): [t=0.0195 / +0.067s / @0.067s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.19974788 0.9227273`] -> [t=0.6065 / +2.082s / @2.082s -> `0.000000`]
     - `mag` (float): [t=0.0061 / +0.021s / @0.021s -> `300.000000`] -> [t=0.5916 / +2.031s / @2.031s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.07999998 1.0`]
     - `scatter` (float): `2.000000`
     - `seed` (float): [t=0.0041 / +0.014s / @0.014s -> `0.030000`] -> [t=0.5916 / +2.031s / @2.031s -> `0.000000` ease=`cubicBezier 0.17857143 0.59090906 0.2690756 0.8`]
  7. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`) (local)
     - `evolution` (float): [t=0.0061 / +0.021s / @0.021s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.19974788 0.9227273`] -> [t=0.6065 / +2.082s / @2.082s -> `0.000000`]
     - `mag` (float): [t=0.0009 / +0.003s / @0.003s -> `24.000000`] -> [t=0.5916 / +2.031s / @2.031s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.24159664 0.87655497`]
     - `scatter` (float): `2.000000`
     - `seed` (float): [t=0.0041 / +0.014s / @0.014s -> `0.500000`] -> [t=0.5916 / +2.031s / @2.031s -> `0.000000` ease=`cubicBezier 0.10714286 0.5486842 0.21235293 0.70394737`]
  8. **`shake`** (`com.alightcreative.effects.shake`) (local)
     - `angle` (float): `90.000000`
     - `evolution` (float): [t=-0.0015 / +-0.005s / @-0.005s -> `10.000000`] -> [t=0.5922 / +2.033s / @2.033s -> `0.000000` ease=`cubicBezier 0.0 0.0 0.58 1.0`]
     - `mag` (float): [t=0.0009 / +0.003s / @0.003s -> `100.000000`] -> [t=0.5931 / +2.036s / @2.036s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.08403362 0.85394734`]
     - `seed` (float): [t=0.0000 / +0.000s / @0.000s -> `0.030000`] -> [t=0.5931 / +2.036s / @2.036s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.59890753 0.9818182`]
     - `slack` (float): `1.000000`
     - `speed` (float): [t=-0.0015 / +-0.005s / @-0.005s -> `8.000000`] -> [t=0.5998 / +2.059s / @2.059s -> `0.000000`]
  9. **`shake`** (`com.alightcreative.effects.shake`)
     - `angle` (float): `90.000000`
     - `evolution` (float): [t=0.0073 / +0.025s / @0.025s -> `10.000000`] -> [t=0.5922 / +2.033s / @2.033s -> `0.000000` ease=`cubicBezier 0.13655463 0.045454558 0.82579833 0.79090905`]
     - `mag` (float): [t=0.0009 / +0.003s / @0.003s -> `15.000000`] -> [t=0.5931 / +2.036s / @2.036s -> `0.000000` ease=`cubicBezier 0.0 0.0 1.0 1.0`]
     - `seed` (float): [t=0.0000 / +0.000s / @0.000s -> `0.100000`] -> [t=0.5931 / +2.036s / @2.036s -> `0.000000` ease=`cubicBezier 0.021008404 0.90909094 0.59890753 0.9818182`]
     - `slack` (float): `1.000000`
     - `speed` (float): [t=0.0131 / +0.045s / @0.045s -> `7.500000`] -> [t=0.5998 / +2.059s / @2.059s -> `3.000000` ease=`cubicBezier 0.23739497 0.44545454 0.79831934 0.9136363`]
  10. **`shake`** (`com.alightcreative.effects.shake`) (local)
     - `angle` (float): `0.000000`
     - `evolution` (float): [t=0.3711 / +1.274s / @1.274s -> `0.000000` ease=`cubicBezier 0.0 0.0 0.58 1.0`] -> [t=0.5931 / +2.036s / @2.036s -> `10.000000` ease=`cubicBezier 0.30025208 0.0 1.0 0.89342105`]
     - `mag` (float): [t=0.4664 / +1.601s / @1.601s -> `0.000000` ease=`cubicBezier 0.0 0.8894737 0.079831935 0.85394734`] -> [t=0.5931 / +2.036s / @2.036s -> `0.000000`]
     - `slack` (float): `1.000000`
     - `speed` (float): [t=0.4186 / +1.437s / @1.437s -> `3.000000` ease=`cubicBezier 0.12184875 0.4426435 1.0 1.0`] -> [t=0.5931 / +2.036s / @2.036s -> `0.000000`]
     - `seed` (float): `0.000000`
  11. **`exposure`** (`com.alightcreative.effects.exposure`)
     - `exposure` (float): [t=0.0000 / +0.000s / @0.000s -> `0.900000`] -> [t=0.5785 / +1.986s / @1.986s -> `0.000000` ease=`cubicBezier 0.0 0.93289477 0.5842017 0.757177`]
     - `offset` (float): [t=0.0000 / +0.000s / @0.000s -> `0.130000`] -> [t=0.5785 / +1.986s / @1.986s -> `0.000000` ease=`cubicBezier 0.0 0.93289477 0.5842017 0.757177`]
     - `gamma` (float): `1.000000`
  12. **`tile`** (`com.alightcreative.effects.tile`) **[HIDDEN]**
     - `mirror` (bool): `true`
     - `scale` (float): `1.000000`
     - `phase` (float): `0.000000`
     - `vertoffs` (bool): `false`
     - `angle` (float): `0.000000`
  13. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `evolution` (float): [t=0.0000 / +0.000s / @0.000s -> `0.000000`] -> [t=0.5869 / +2.015s / @2.015s -> `1.710000`]
     - `mag` (float): [t=0.0000 / +0.000s / @0.000s -> `50.000000`] -> [t=0.5869 / +2.015s / @2.015s -> `0.000000` ease=`cubicBezier 0.14806321 0.592707 0.2327652 0.7029617`]
     - `scatter` (float): `0.760000`
     - `seed` (float): `1.160000`
  14. **`oscillate2`** (`com.alightcreative.effects.oscillate2`)
     - `angle` (float): [t=0.0000 / +0.000s / @0.000s -> `0.000000`] -> [t=0.2747 / +0.943s / @0.943s -> `180.000000`] -> [t=0.5869 / +2.015s / @2.015s -> `0.000000`]
     - `freq` (float): `5.088000`
     - `mag` (float): [t=0.0000 / +0.000s / @0.000s -> `124.749992`] -> [t=0.5869 / +2.015s / @2.015s -> `1.000000` ease=`cubicBezier 0.110308856 0.7674202 0.200674 0.91463363`]
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  15. **`motionblur3`** (`com.alightcreative.effects.motionblur3`)
     - `tune` (float): `1.000000`
     - `usePos` (bool): `true`
     - `useScale` (bool): `true`
     - `useAngle` (bool): `true`
  16. **`innerblur`** (`com.alightcreative.effects.innerblur`)
     - `iter` (float): [t=0.3126 / +1.073s / @1.073s -> `1.000000`]
     - `strength` (float): [t=0.0000 / +0.000s / @0.000s -> `0.150000`] -> [t=0.5869 / +2.015s / @2.015s -> `0.000000` ease=`cubicBezier 0.12352288 0.6296654 0.3554669 0.90119445`]
  17. **`pinchbulge2`** (`com.alightcreative.effects.pinchbulge2`)
     - `radius` (float): `2.500000`
     - `strength` (float): [t=0.0000 / +0.000s / @0.000s -> `1.000000`] -> [t=0.5869 / +2.015s / @2.015s -> `0.000000` ease=`cubicBezier 0.080105335 0.73046136 0.14970553 0.8575163`]
  18. **`hexarray`** (`com.alightcreative.effects.hexarray`) (local)
     - `size` (float): `1.600000`
     - `stretch` (float): `1.000000`
     - `colorMode` (int): `1`
     - `color1` (color): `#ff000000` (rgba(0,0,0,1.000))
     - `color2` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color3` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `alpha` (float): `1.000000`
     - `blendMode` (int): `0`
     - `alphaScale` (bool): `false`
     - `copyAlpha` (bool): `false`
     - `lineWidth` (float): [t=0.0000 / +0.000s / @0.000s -> `0.480000`] -> [t=0.1771 / +0.608s / @0.608s -> `1.000000`]
     - `feather` (float): `0.360000`
     - `angle` (float): `135.000000`
     - `screenSpace` (bool): `false`
  19. **`satvib`** (`com.alightcreative.effects.satvib`) (local)
     - `saturation` (float): `-0.440000`
     - `vib` (float): `1.000000`

### Layer 1: `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` (media, id=`102410859`)

- **Time:** `0.000s – 3.432s` (dur `3.432s`, ms `0–3432`) | shape=`.rect`, fillType=`media`, parent=`102410857`
- **Media:** `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` (736×981, type=`image/jpeg`)
- **Shape Properties:** size(vec2)=`401.000000,534.500000`
- **Transform:**
  - `scale`: `0.878389,0.878389`
- **Effects (1):**
  1. **`chromakey`** (`com.alightcreative.effects.chromakey`) (local)
     - `keyColor` (color): `#ff3bff09` (rgba(59,255,9,1.000))
     - `threshold` (float): `0.365000`
     - `feather` (float): `0.239000`
     - `defringe` (bool): `false`
     - `invert` (bool): `false`

### Layer 2: `AirBrushVideo1758886194533.png` (media, id=`102411124`)

- **Time:** `3.433s – 5.098s` (dur `1.665s`, ms `3433–5098`) | shape=`.rect`, fillType=`media`
- **Media:** `40cf48717ed9caada847d783ae962fb6.jpg` (736×899, type=`image/jpeg`)
- **Shape Properties:** size(vec2)=`540.000000,540.000000`
- **Transform:**
  - `location`: `478.625549,534.500000,0.000000`
- **Effects (40):**
  1. **`motionblur4`** (`com.alightcreative.effects.motionblur4`)
     - `tune` (float): `0.600000`
     - `usePos` (bool): `true`
     - `useScale` (bool): `true`
     - `useAngle` (bool): `true`
  2. **`tile`** (`com.alightcreative.effects.tile`)
     - `mirror` (bool): `true`
     - `scale` (float): `1.000000`
     - `phase` (float): `0.000000`
     - `vertoffs` (bool): `false`
     - `angle` (float): `0.000000`
  3. **`exposure`** (`com.alightcreative.effects.exposure`)
     - `exposure` (float): [t=0.0000 / +0.000s / @3.433s -> `2.000000`] -> [t=0.3451 / +0.575s / @4.008s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.58 1.0`] -> [t=1.1632 / +1.937s / @5.370s -> `0.000000` ease=`cubicBezier 0.2486226 0.7621107 0.6939853 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `2.000000` ease=`cubicBezier 0.42000002 0.0 1.0 0.0`]
     - `gamma` (float): `1.000000`
     - `offset` (float): `0.000000`
  4. **`dblur`** (`com.alightcreative.effects.dblur`) (local)
     - `angle` (float): `90.000000`
     - `strength` (float): [t=0.0000 / +0.000s / @3.433s -> `1.000000`] -> [t=0.4623 / +0.770s / @4.203s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.28475708 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `0.000000`]
  5. **`dblur`** (`com.alightcreative.effects.dblur`)
     - `angle` (float): `90.000000`
     - `strength` (float): [t=0.0000 / +0.000s / @3.433s -> `1.000000`] -> [t=0.4520 / +0.753s / @4.186s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.28475708 1.0`] -> [t=1.0626 / +1.769s / @5.202s -> `0.000000`]
  6. **`pixelate2`** (`com.alightcreative.effects.pixelate2`)
     - `saturation` (float): `1.000000`
     - `size` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `angle` (float): `0.000000`
     - `vignette` (float): `0.000000`
     - `screenSpace` (bool): `false`
     - `threshold` (float): `0.000000`
  7. **`shake2`** (`com.alightcreative.effects.shake2`) **[HIDDEN]**
     - `angle` (float): `135.000000`
     - `freq` (float): `5.000000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `306.000000`] -> [t=0.1670 / +0.278s / @3.711s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.3628 / +2.269s / @5.702s -> `0.000000` ease=`cubicBezier 0.25 0.76 0.69 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `306.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `seed` (float): `0.600000`
     - `slack` (float): `0.500000`
     - `evolution` (float): `0.130000`
     - `zshake` (float): `0.000000`
  8. **`oscillate3`** (`com.alightcreative.effects.oscillate3`) (local)
     - `angle` (float): `270.000000`
     - `freq` (float): [t=0.0000 / +0.000s / @3.433s -> `2.670000`] -> [t=0.5238 / +0.872s / @4.305s -> `1.570000` ease=`cubicBezier 0.0 0.0 0.3842553 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `0.000000`]
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `505.000000`] -> [t=0.2226 / +0.371s / @3.804s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.3133 / +2.187s / @5.620s -> `0.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `505.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `direction` (int): `0`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  9. **`oscillate3`** (`com.alightcreative.effects.oscillate3`)
     - `angle` (float): `270.000000`
     - `freq` (float): `2.400000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `250.000000`] -> [t=0.3971 / +0.661s / @4.094s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.16865245 1.0`] -> [t=1.1377 / +1.894s / @5.327s -> `0.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `250.000000` ease=`cubicBezier 0.83 0.0 1.0 0.0`]
     - `direction` (int): `0`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  10. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `evolution` (float): `0.000000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `60.000000`] -> [t=0.5238 / +0.872s / @4.305s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.36317724 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `25.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `scatter` (float): `0.000000`
     - `seed` (float): `0.000000`
  11. **`shake`** (`com.alightcreative.effects.shake`) **[HIDDEN]**
     - `angle` (float): `0.000000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `500.000000`] -> [t=0.2623 / +0.437s / @3.870s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.2623 / +2.102s / @5.535s -> `0.000000` ease=`cubicBezier 0.2509183 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `500.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `seed` (float): `0.000000`
     - `slack` (float): `1.000000`
     - `speed` (float): `200.000000`
     - `evolution` (float): `0.320000`
  12. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `evolution` (float): `7.100000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `105.000000`] -> [t=0.3721 / +0.620s / @4.053s -> `0.000000` ease=`cubicBezier 0.0 0.0 0.0 1.0`] -> [t=1.1632 / +1.937s / @5.370s -> `0.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `105.000000` ease=`cubicBezier 1.0 0.0 1.0 1.0`]
     - `scatter` (float): `0.750000`
     - `seed` (float): `0.000000`
  13. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`) (local)
     - `evolution` (float): `1.510000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `50.000000`] -> [t=0.2652 / +0.442s / @3.875s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.2623 / +2.102s / @5.535s -> `0.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `0.000000`]
     - `scatter` (float): `0.760000`
     - `seed` (float): `1.160000`
  14. **`oscillate`** (`com.alightcreative.effects.oscillate`) (local)
     - `angle` (float): `180.000000`
     - `freq` (float): `6.837000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `499.000000`] -> [t=0.3635 / +0.605s / @4.038s -> `1.000000` ease=`cubicBezier 0.0 0.88188785 0.0 1.0`] -> [t=1.1632 / +1.937s / @5.370s -> `1.000000` ease=`cubicBezier 0.42 0.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `1.000000`]
     - `type` (int): `0`
  15. **`oscillate`** (`com.alightcreative.effects.oscillate`)
     - `angle` (float): `180.000000`
     - `freq` (float): `16.000000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `499.000000`] -> [t=0.2322 / +0.387s / @3.820s -> `1.000000` ease=`cubicBezier 0.0 0.9978751 0.0 1.0`] -> [t=1.2878 / +2.144s / @5.577s -> `1.000000` ease=`cubicBezier 0.42 0.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `499.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `type` (int): `0`
  16. **`shake`** (`com.alightcreative.effects.shake`) **[HIDDEN]**
     - `angle` (float): `0.000000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `470.000000`] -> [t=0.2373 / +0.395s / @3.828s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.273617 1.0`] -> [t=1.2878 / +2.144s / @5.577s -> `0.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `470.000000` ease=`cubicBezier 0.73 0.0 1.0 0.0`]
     - `seed` (float): `0.040000`
     - `slack` (float): `1.000000`
     - `speed` (float): `200.000000`
     - `evolution` (float): `0.320000`
  17. **`shake2`** (`com.alightcreative.effects.shake2`) **[HIDDEN]**
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `300.000000`] -> [t=0.5238 / +0.872s / @4.305s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `0.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `300.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `freq` (float): `10.000000`
     - `evolution` (float): `1.970000`
     - `seed` (float): `0.200000`
     - `angle` (float): `135.000000`
     - `slack` (float): `1.000000`
     - `zshake` (float): `0.000000`
  18. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `500.000000`] -> [t=0.5238 / +0.872s / @4.305s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `0.000000` ease=`cubicBezier 0.42 0.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `500.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `evolution` (float): `3.070000`
     - `seed` (float): `0.050000`
     - `scatter` (float): `1.500000`
  19. **`oscillate3`** (`com.alightcreative.effects.oscillate3`)
     - `direction` (int): `0`
     - `angle` (float): `90.000000`
     - `freq` (float): [t=0.0000 / +0.000s / @3.433s -> `4.000000`] -> [t=0.2622 / +0.436s / @3.869s -> `1.500000` ease=`cubicBezier 0.0 0.87 0.0 1.0`] -> [t=1.2623 / +2.102s / @5.535s -> `1.500000` ease=`cubicBezier 0.0 1.0 0.23829204 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `4.000000` ease=`cubicBezier 1.0 0.0 1.0 0.13`]
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `250.000000`] -> [t=0.5238 / +0.872s / @4.305s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.2934752 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `0.000000` ease=`cubicBezier 0.25 0.76 0.69 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `250.000000` ease=`cubicBezier 0.71000004 0.0 1.0 0.0`]
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  20. **`shake2`** (`com.alightcreative.effects.shake2`) **[HIDDEN]**
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `250.000000`] -> [t=0.3964 / +0.660s / @4.093s -> `0.000000` ease=`cubicBezier 0.0 0.89915967 0.0 1.0`] -> [t=1.1377 / +1.894s / @5.327s -> `0.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `250.000000` ease=`cubicBezier 1.0 0.0 1.0 0.100000024`]
     - `freq` (float): [t=0.0000 / +0.000s / @3.433s -> `5.000000`] -> [t=0.5238 / +0.872s / @4.305s -> `1.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `1.000000` ease=`cubicBezier 0.0 1.0 0.36570248 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `5.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `evolution` (float): `0.000000`
     - `seed` (float): `0.000000`
     - `angle` (float): `45.000000`
     - `slack` (float): `0.250000`
     - `zshake` (float): `0.000000`
  21. **`oscillate3`** (`com.alightcreative.effects.oscillate3`)
     - `angle` (float): `270.000000`
     - `freq` (float): [t=0.0000 / +0.000s / @3.433s -> `4.810000`] -> [t=0.1575 / +0.262s / @3.695s -> `3.310000` ease=`cubicBezier 0.0 0.0 0.4126241 1.0`] -> [t=1.3628 / +2.269s / @5.702s -> `3.310000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `4.810000` ease=`cubicBezier 0.59000003 0.0 1.0 1.0`]
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `270.000000`] -> [t=0.3317 / +0.552s / @3.985s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.1872 / +1.977s / @5.410s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.25780532 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `270.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `direction` (int): `0`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  22. **`shake2`** (`com.alightcreative.effects.shake2`) **[HIDDEN]**
     - `freq` (float): `4.760000`
     - `mag` (float): `4.000000`
     - `evolution` (float): `0.000000`
     - `seed` (float): `0.000000`
     - `angle` (float): `45.000000`
     - `slack` (float): `0.250000`
     - `zshake` (float): `0.000000`
  23. **`oscillate`** (`com.alightcreative.effects.oscillate`)
     - `angle` (float): `180.000000`
     - `freq` (float): [t=0.0000 / +0.000s / @3.433s -> `16.000000`] -> [t=0.2744 / +0.457s / @3.890s -> `0.100000` ease=`cubicBezier 0.0 0.0 0.58 1.0`] -> [t=1.2623 / +2.102s / @5.535s -> `0.100000` ease=`cubicBezier 0.25 0.76 0.69 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `16.000000` ease=`cubicBezier 0.42 0.0 1.0 1.0`]
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `499.000000`] -> [t=0.2336 / +0.389s / @3.822s -> `1.000000` ease=`cubicBezier 0.0 0.96717507 0.13656628 1.0125728`] -> [t=1.2878 / +2.144s / @5.577s -> `1.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `499.000000` ease=`cubicBezier 0.86 -0.00999999 1.0 0.029999971`]
     - `type` (int): `0`
  24. **`oscillate3`** (`com.alightcreative.effects.oscillate3`)
     - `angle` (float): `90.000000`
     - `freq` (float): `3.790000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `300.000000`] -> [t=0.1218 / +0.203s / @3.636s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.08111286 1.0`] -> [t=1.4123 / +2.352s / @5.785s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.64646465 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `300.000000` ease=`cubicBezier 0.92 0.0 1.0 0.0`]
     - `direction` (int): `0`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  25. **`shake2`** (`com.alightcreative.effects.shake2`) **[HIDDEN]**
     - `freq` (float): `5.000000`
     - `mag` (float): `6.000000`
     - `evolution` (float): [t=0.0000 / +0.000s / @3.433s -> `0.000000`] -> [t=0.5238 / +0.872s / @4.305s -> `5.000000` ease=`cubicBezier 0.6455463 0.0 1.0 0.066176474`]
     - `seed` (float): `0.000000`
     - `angle` (float): [t=0.0000 / +0.000s / @3.433s -> `0.000000`] -> [t=0.5238 / +0.872s / @4.305s -> `360.000000` ease=`cubicBezier 0.42 0.0 1.0 1.0`]
     - `slack` (float): `1.000000`
     - `zshake` (float): `0.000000`
  26. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `mag` (float): `2.000000`
     - `evolution` (float): [t=0.0000 / +0.000s / @3.433s -> `0.000000`] -> [t=0.5238 / +0.872s / @4.305s -> `10.000000` ease=`cubicBezier 0.0 1.0 0.31795228 1.0`]
     - `seed` (float): `0.000000`
     - `scatter` (float): `0.500000`
  27. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `evolution` (float): `0.000000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `80.000000`] -> [t=0.5164 / +0.860s / @4.293s -> `0.000000` ease=`cubicBezier 0.0 0.0 0.0 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `0.000000`] -> [t=1.5009 / +2.499s / @5.932s -> `80.000000` ease=`cubicBezier 1.0 0.0 1.0 1.0`]
     - `scatter` (float): `0.000000`
     - `seed` (float): `0.000000`
  28. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `evolution` (float): `9.870000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `105.000000`] -> [t=0.3721 / +0.620s / @4.053s -> `0.000000` ease=`cubicBezier 0.0 0.0 0.0 1.0`] -> [t=1.1632 / +1.937s / @5.370s -> `0.000000` ease=`cubicBezier 0.0 0.0 0.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `105.000000` ease=`cubicBezier 1.0 0.0 1.0 1.0`]
     - `scatter` (float): `0.750000`
     - `seed` (float): `0.000000`
  29. **`oscillate3`** (`com.alightcreative.effects.oscillate3`)
     - `angle` (float): `90.000000`
     - `freq` (float): `1.380000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `155.000000`] -> [t=0.5074 / +0.845s / @4.278s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.17028984 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `0.000000`] -> [t=1.5009 / +2.499s / @5.932s -> `155.000000` ease=`cubicBezier 0.83 0.0 1.0 0.0`]
     - `direction` (int): `0`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  30. **`oscillate2`** (`com.alightcreative.effects.oscillate2`) (local)
     - `angle` (float): `180.000000`
     - `freq` (float): `16.000000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `500.000000`] -> [t=0.5074 / +0.845s / @4.278s -> `1.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `1.000000`] -> [t=1.5009 / +2.499s / @5.932s -> `1.000000`]
     - `type` (int): `1`
     - `phase` (float): `0.000000`
  31. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `evolution` (float): `8.260000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `85.000000`] -> [t=0.1716 / +0.286s / @3.719s -> `0.000000` ease=`cubicBezier 0.0 0.0 0.0 1.0`] -> [t=1.3628 / +2.269s / @5.702s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.75 0.75`] -> [t=1.5009 / +2.499s / @5.932s -> `85.000000` ease=`cubicBezier 1.0 0.0 1.0 1.0`]
     - `seed` (float): `0.540000`
     - `scatter` (float): `0.500000`
  32. **`oscillate`** (`com.alightcreative.effects.oscillate`)
     - `angle` (float): `180.000000`
     - `freq` (float): `16.000000`
     - `mag` (float): [t=0.0000 / +0.000s / @3.433s -> `499.000000`] -> [t=0.5118 / +0.852s / @4.285s -> `1.000000` ease=`cubicBezier 0.0 0.9978751 0.0 1.0`] -> [t=1.0131 / +1.687s / @5.120s -> `1.000000` ease=`cubicBezier 0.42 0.0 1.0 1.0`] -> [t=1.5009 / +2.499s / @5.932s -> `499.000000` ease=`cubicBezier 1.0 0.0 1.0 0.0`]
     - `type` (int): `0`
  33. **`oscillate3`** (`com.alightcreative.effects.oscillate3`)
     - `direction` (int): `0`
     - `angle` (float): `90.000000`
     - `freq` (float): `0.700000`
     - `mag` (float): `10.000000`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  34. **`oscillate3`** (`com.alightcreative.effects.oscillate3`)
     - `angle` (float): [t=0.0000 / +0.000s / @3.433s -> `0.000000`] -> [t=1.5009 / +2.499s / @5.932s -> `720.000000` ease=`cubicBezier 0.5529201 1.0 1.0 0.93252593`]
     - `freq` (float): `3.000000`
     - `mag` (float): `4.000000`
     - `direction` (int): `0`
     - `type` (int): `0`
     - `phase` (float): `0.000000`
  35. **`swing2`** (`com.alightcreative.effects.swing2`)
     - `a1` (float): `-0.400000`
     - `a2` (float): `0.400000`
     - `freq` (float): `1.000000`
     - `phase` (float): `0.000000`
     - `type` (int): `0`
  36. **`shake2`** (`com.alightcreative.effects.shake2`) **[HIDDEN]**
     - `freq` (float): `3.200000`
     - `mag` (float): `4.000000`
     - `evolution` (float): [t=0.0000 / +0.000s / @3.433s -> `3.200000`] -> [t=1.7519 / +2.917s / @6.350s -> `0.000000` ease=`cubicBezier 1.0 0.0 1.0 1.0`]
     - `seed` (float): `0.000000`
     - `angle` (float): `45.000000`
     - `slack` (float): `0.250000`
     - `zshake` (float): `0.000000`
  37. **`shake2`** (`com.alightcreative.effects.shake2`) **[HIDDEN]**
     - `freq` (float): `3.500000`
     - `mag` (float): `5.000000`
     - `evolution` (float): [t=0.0000 / +0.000s / @3.433s -> `0.000000`] -> [t=1.7519 / +2.917s / @6.350s -> `3.500000` ease=`cubicBezier 0.0 0.0 0.58 1.0`]
     - `seed` (float): `0.000000`
     - `angle` (float): [t=0.0000 / +0.000s / @3.433s -> `0.000000`] -> [t=1.7519 / +2.917s / @6.350s -> `360.000000` ease=`cubicBezier 0.0 1.0 1.0 1.0`]
     - `slack` (float): `1.000000`
     - `zshake` (float): `0.000000`
  38. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`)
     - `mag` (float): `6.000000`
     - `evolution` (float): [t=0.0000 / +0.000s / @3.433s -> `0.000000`] -> [t=1.7519 / +2.917s / @6.350s -> `5.000000` ease=`cubicBezier 0.42 0.0 1.0 1.0`]
     - `seed` (float): `0.000000`
     - `scatter` (float): `0.500000`
  39. **`flicker2`** (`com.alightcreative.effects.flicker2`)
     - `freq` (float): `7.000000`
     - `mag` (float): `0.150000`
     - `seed` (float): `0.000000`
     - `basis` (int): `0`
  40. **`exposure`** (`com.alightcreative.effects.exposure`)
     - `exposure` (float): `0.000000`
     - `gamma` (float): `1.000000`
     - `offset` (float): `0.020000`

### Layer 3: `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` (media, id=`102411125`)

- **Time:** `3.433s – 5.098s` (dur `1.665s`, ms `3433–5098`) | shape=`.rect`, fillType=`media`, parent=`102411124`
- **Media:** `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` (736×981, type=`image/jpeg`)
- **Shape Properties:** size(vec2)=`401.000000,534.500000`
- **Transform:**
  - `location`: `0.000000,-11.810059,0.000000`
  - `scale`: `0.999999,0.999999`
- **Effects (1):**
  1. **`chromakey`** (`com.alightcreative.effects.chromakey`) (local)
     - `keyColor` (color): `#ff3bff09` (rgba(59,255,9,1.000))
     - `threshold` (float): `0.365000`
     - `feather` (float): `0.239000`
     - `defringe` (bool): `false`
     - `invert` (bool): `false`

### Layer 4: `40cf48717ed9caada847d783ae962fb6.jpg` (media, id=`102411126`)

- **Time:** `5.100s – 7.666s` (dur `2.566s`, ms `5100–7666`) | shape=`.rect`, fillType=`media`
- **Media:** `40cf48717ed9caada847d783ae962fb6.jpg` (736×899, type=`image/jpeg`)
- **Shape Properties:** size(vec2)=`437.500000,534.500000`
- **Transform:**
  - `location`: `485.000000,534.500000,0.000000`
  - `scale`: `1.108571,1.108571`
- **Effects (8):**
  1. **`tile`** (`com.alightcreative.effects.tile`) (local)
     - `scale` (float): `1.000000`
     - `phase` (float): `0.000000`
     - `mirror` (bool): `true`
     - `vertoffs` (bool): `false`
     - `angle` (float): `0.000000`
  2. **`motionblur4`** (`com.alightcreative.effects.motionblur4`) (local)
     - `tune` (float): [t=0.0000 / +0.000s / @5.100s -> `4.000000`] -> [t=0.1721 / +0.442s / @5.542s -> `0.000000` ease=`cubicBezier 0.0 0.7292172 0.13057351 1.0`]
     - `usePos` (bool): `true`
     - `useScale` (bool): `true`
     - `useAngle` (bool): `true`
  3. **`exposure`** (`com.alightcreative.effects.exposure`) (local)
     - `exposure` (float): [t=0.0000 / +0.000s / @5.100s -> `0.650000`] -> [t=0.1721 / +0.442s / @5.542s -> `0.000000` ease=`cubicBezier 0.0 0.51459885 0.61901027 1.0`]
     - `gamma` (float): `1.000000`
     - `offset` (float): `0.000000`
  4. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`) (local)
     - `mag` (float): [t=0.0000 / +0.000s / @5.100s -> `350.000000`] -> [t=0.1721 / +0.442s / @5.542s -> `0.000000` ease=`cubicBezier 0.0 0.86151624 0.10406609 1.0`]
     - `evolution` (float): [t=0.0000 / +0.000s / @5.100s -> `10.000000`] -> [t=0.1721 / +0.442s / @5.542s -> `0.000000` ease=`cubicBezier 0.0 0.86 0.09796482 1.0`]
     - `seed` (float): `0.000000`
     - `scatter` (float): `1.000000`
  5. **`randomdisplace`** (`com.alightcreative.effects.randomdisplace`) (local)
     - `mag` (float): [t=0.0000 / +0.000s / @5.100s -> `350.000000`] -> [t=0.3441 / +0.883s / @5.983s -> `0.000000` ease=`cubicBezier 0.0 0.86151624 0.26169777 1.0`]
     - `evolution` (float): [t=0.0000 / +0.000s / @5.100s -> `10.000000`] -> [t=0.3441 / +0.883s / @5.983s -> `0.000000` ease=`cubicBezier 0.0 0.86 0.21119331 1.0`]
     - `seed` (float): `0.000000`
     - `scatter` (float): `1.000000`
  6. **`shake2`** (`com.alightcreative.effects.shake2`) (local)
     - `mag` (float): [t=0.0000 / +0.000s / @5.100s -> `200.000000`] -> [t=0.3441 / +0.883s / @5.983s -> `0.000000` ease=`cubicBezier 0.0 0.86 0.28667903 1.0`]
     - `freq` (float): [t=0.0000 / +0.000s / @5.100s -> `10.000000`] -> [t=0.3441 / +0.883s / @5.983s -> `0.000000` ease=`cubicBezier 0.0 0.86 0.15568916 1.0`]
     - `evolution` (float): [t=0.0000 / +0.000s / @5.100s -> `5.000000`] -> [t=0.3441 / +0.883s / @5.983s -> `0.000000` ease=`cubicBezier 0.0 0.86 0.23117487 1.0`]
     - `seed` (float): `0.000000`
     - `angle` (float): `90.000000`
     - `slack` (float): `0.250000`
     - `zshake` (float): `0.000000`
  7. **`dblur`** (`com.alightcreative.effects.dblur`) (local)
     - `strength` (float): [t=0.0000 / +0.000s / @5.100s -> `0.200000`] -> [t=0.1721 / +0.442s / @5.542s -> `0.000000` ease=`cubicBezier 0.0 1.0 0.0 1.0`]
     - `angle` (float): `90.000000`
  8. **`motionblur4`** (`com.alightcreative.effects.motionblur4`) (local)
     - `tune` (float): `2.000000`
     - `usePos` (bool): `true`
     - `useScale` (bool): `true`
     - `useAngle` (bool): `true`

### Layer 5: `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` (media, id=`102411127`)

- **Time:** `5.100s – 7.665s` (dur `2.565s`, ms `5100–7665`) | shape=`.rect`, fillType=`media`, parent=`102411126`
- **Media:** `fca33c28802a2bee1a66fa6a0a7aefa8.jpg` (736×981, type=`image/jpeg`)
- **Shape Properties:** size(vec2)=`401.000000,534.500000`
- **Transform:**
  - `location`: `16.473282,-0.089203,0.000000`
  - `scale`: `0.902061,0.902061`
  - `rotation`: `0.010052`
- **Effects (2):**
  1. **`chromakey`** (`com.alightcreative.effects.chromakey`) (local)
     - `keyColor` (color): `#ff3bff09` (rgba(59,255,9,1.000))
     - `threshold` (float): `0.365000`
     - `feather` (float): `0.239000`
     - `defringe` (bool): `false`
     - `invert` (bool): `false`
  2. **`motionblur4`** (`com.alightcreative.effects.motionblur4`) (local)
     - `tune` (float): `2.400000`
     - `usePos` (bool): `true`
     - `useScale` (bool): `true`
     - `useAngle` (bool): `true`

### Layer 6: `Text: SHAKE 1` (text, id=`102411128`)

- **Time:** `0.000s – 3.416s` (dur `3.416s`, ms `0–3416`) | fillType=`color`
- **Text:** `"SHAKE 1"` | font=`googlefonts?name=Mirza&weight=400` | size=`18.0` | align=`left` | wrapWidth=`512`
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `725.500000,554.000000,0.000000`
  - `scale`: `1.322266,1.322266`
- **Effects (1):**
  1. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.150000`
     - `oalpha` (float): `0.750000`
     - `lowThreshold` (float): `0.100000`
     - `highThreshold` (float): `1.000000`
     - `feather` (float): `0.300000`
     - `satvib` (vec2): `0.000000,1.000000`
     - `hue` (float): `360.000000`
     - `calpha` (float): `1.000000`
     - `GCE` (bool): `false`
     - `CHROM` (bool): `false`
     - `strengthhh` (float): `0.150000`
     - `angleee` (float): `0.000000`
     - `centerChannel` (int): `1`
     - `cblend` (bool): `false`
     - `cmode` (int): `0`
     - `colblend` (color): `#ffffa800` (rgba(255,168,0,1.000))
     - `alpb` (float): `0.500000`
     - `iter` (float): `1.000000`

### Layer 7: `Text: SHAKE 2` (text, id=`102411129`)

- **Time:** `3.416s – 5.083s` (dur `1.667s`, ms `3416–5083`) | fillType=`color`
- **Text:** `"SHAKE 2"` | font=`googlefonts?name=Mirza&weight=400` | size=`18.0` | align=`left` | wrapWidth=`512`
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `725.500000,554.000000,0.000000`
  - `scale`: `1.322266,1.322266`
- **Effects (1):**
  1. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.150000`
     - `oalpha` (float): `0.750000`
     - `lowThreshold` (float): `0.100000`
     - `highThreshold` (float): `1.000000`
     - `feather` (float): `0.300000`
     - `satvib` (vec2): `0.000000,1.000000`
     - `hue` (float): `360.000000`
     - `calpha` (float): `1.000000`
     - `GCE` (bool): `false`
     - `CHROM` (bool): `false`
     - `strengthhh` (float): `0.150000`
     - `angleee` (float): `0.000000`
     - `centerChannel` (int): `1`
     - `cblend` (bool): `false`
     - `cmode` (int): `0`
     - `colblend` (color): `#ffffa800` (rgba(255,168,0,1.000))
     - `alpb` (float): `0.500000`
     - `iter` (float): `1.000000`

### Layer 8: `Text: SHAKE 3` (text, id=`102411130`)

- **Time:** `5.083s – 7.665s` (dur `2.582s`, ms `5083–7665`) | fillType=`color`
- **Text:** `"SHAKE 3"` | font=`googlefonts?name=Mirza&weight=400` | size=`18.0` | align=`left` | wrapWidth=`512`
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `725.500000,554.000000,0.000000`
  - `scale`: `1.322266,1.322266`
- **Effects (1):**
  1. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.150000`
     - `oalpha` (float): `0.750000`
     - `lowThreshold` (float): `0.100000`
     - `highThreshold` (float): `1.000000`
     - `feather` (float): `0.300000`
     - `satvib` (vec2): `0.000000,1.000000`
     - `hue` (float): `360.000000`
     - `calpha` (float): `1.000000`
     - `GCE` (bool): `false`
     - `CHROM` (bool): `false`
     - `strengthhh` (float): `0.150000`
     - `angleee` (float): `0.000000`
     - `centerChannel` (int): `1`
     - `cblend` (bool): `false`
     - `cmode` (int): `0`
     - `colblend` (color): `#ffffa800` (rgba(255,168,0,1.000))
     - `alpb` (float): `0.500000`
     - `iter` (float): `1.000000`
