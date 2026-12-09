# Alight Motion Preset Dump: `Speed Edits Text Animation`

- **Source XML:** `footage/packs/speededits/text_anim.xml` (gitignored; do not commit XML)
- **Canvas:** `970×1069` @ `60 fps` | **Duration:** `15.683s` (`15683 ms`) | **BG:** `#ff000000`
- **Alight Motion Version:** `com.alightcreative.motion/5.0.273.1028417`
- **Bookmarks (ms):** `[2391, 11925]`
- **Totals:** `34` layers (`{'media': 1, 'embedScene': 7, 'text': 25, 'shape': 1}`), `90` effects, `72` keyframes
- **Fonts:** `{'imported?name=LEMONMILK-BoldItalic.otf': 25}`

## Effect Counts

| Effect (`short`) | Count |
|---|---:|
| `deepglow2` | 42 |
| `textspacing` | 25 |
| `ridges2` | 8 |
| `smoothbevel` | 6 |
| `dropshadow` | 6 |
| `wavewarp2` | 2 |
| `wipe2` | 1 |

## Media References


## Timeline Overview (Sorted by Start Time)

| # | Start | End | Dur | Type | Name | Effects |
|---:|---:|---:|---:|---|---|---|
| 0 | 0.000s | 15.682s | 15.682s | media | `AirBrushVideo1780826636217.png` |  |
| 1 | 0.000s | 2.415s | 2.415s | embedScene | `Group 1` | smoothbevel, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2(hidden), dropshadow |
| 2 | 2.383s | 5.483s | 3.100s | embedScene | `Group and Mask 1` | smoothbevel, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2(hidden), dropshadow, wavewarp2 |
| 3 | 5.483s | 8.016s | 2.533s | embedScene | `Group 2` | smoothbevel, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2(hidden), dropshadow |
| 4 | 8.016s | 10.549s | 2.533s | embedScene | `Group 2` | smoothbevel, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2(hidden), dropshadow, wavewarp2 |
| 5 | 10.550s | 12.965s | 2.415s | embedScene | `Group 1` | smoothbevel, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2(hidden), dropshadow |
| 6 | 12.966s | 15.683s | 2.717s | text | `Text: *Text FOR ISHOWSPEED EDITS*` | textspacing, wipe2, smoothbevel, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2, deepglow2(hidden), dropshadow |

## Full Layer & Effect Dump (XML Stacking Order: Bottom to Top)

### Layer 0: `AirBrushVideo1780826636217.png` (media, id=`102410942`)

- **Time:** `0.000s – 15.682s` (dur `15.682s`, ms `0–15682`) | shape=`.rect`, fillType=`media`
- **Media:** `content://media/external/images/media/1000009413` (?×?, type=`?`)
- **Shape Properties:** size(vec2)=`484.500000,534.500000`
- **Transform:**
  - `location`: `485.000000,534.500000,0.000000`
- **Effects:** none

### Layer 1: `Group 1` (embedScene, id=`102410757`)

- **Time:** `0.000s – 2.415s` (dur `2.415s`, ms `0–2415`) | speed=`0.650000`, fillType=`intrinsic`
- **Fill Color:** `#ff000000` (rgba(0,0,0,1.000))
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `825.449707,534.500000,0.000000`
  - `pivot`: `15.185181,19.602356`
  - `opacity`: [t=0.9143 / +2.208s / @2.208s -> `1.000000`] -> [t=0.9971 / +2.408s / @2.408s -> `0.000000`]
- **Effects (9):**
  1. **`smoothbevel`** (`com.alightcreative.internal.smoothbevel`) (local)
     - `radius` (float): `6.000000`
     - `angle_d` (float): `360.000000`
     - `angle_s` (float): `259.000000`
     - `color_d` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color_s` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `intensity_d` (float): `0.500000`
     - `intensity_s` (float): `1.000000`
     - `elevation_d` (float): `0.000000`
     - `elevation_s` (float): `2.200000`
     - `spec` (float): `35.000000`
  2. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.060000`
     - `oalpha` (float): `0.250000`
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
  3. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): [t=0.5147 / +1.243s / @1.243s -> `0.425000`]
     - `oalpha` (float): `0.250000`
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
  4. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.490000`
     - `oalpha` (float): `0.090000`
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
  5. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.530000`
     - `oalpha` (float): `0.300000`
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
  6. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.000000`
     - `oalpha` (float): `0.400000`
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
  7. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.550000`
     - `oalpha` (float): `0.300000`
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
  8. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local) **[HIDDEN]**
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `2.000000`
     - `oalpha` (float): `0.350000`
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
  9. **`dropshadow`** (`com.alightcreative.effects.dropshadow`) (local)
     - `colorshadow` (color): `#ba000000` (rgba(0,0,0,0.729))
     - `strength` (float): `0.155000`
     - `alpha` (float): `0.410000`
     - `alphac` (float): `1.000000`

#### Embedded Scene inside `Group 1` (`1650×1069`, `60 fps`, dur `2.582s`, 4 child layers)

### [Group 1] Layer 0: `Text: *Text` (text, id=`102410751`)

- **Time:** `0.000s – 2.582s` (dur `2.582s`, ms `0–2582`) | **Parent abs:** `0.000s – 2.582s` | fillType=`color`
- **Text:** `"*Text"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `486.370361,554.102356,0.000000`
  - `opacity`: [t=0.0031 / +0.008s / @0.008s -> `0.000000`] -> [t=0.0678 / +0.175s / @0.175s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group 1] Layer 1: `*Text Copy` (text, id=`102410754`)

- **Time:** `0.183s – 2.582s` (dur `2.399s`, ms `183–2582`) | **Parent abs:** `0.183s – 2.582s` | fillType=`color`
- **Text:** `"FOR"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `672.870361,554.102356,0.000000`
  - `opacity`: [t=0.0033 / +0.008s / @0.191s -> `0.000000`] -> [t=0.0729 / +0.175s / @0.358s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group 1] Layer 2: `*Text Copy 2` (text, id=`102410755`)

- **Time:** `0.383s – 2.582s` (dur `2.199s`, ms `383–2582`) | **Parent abs:** `0.383s – 2.582s` | fillType=`color`
- **Text:** `"ISHOWSPEED"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `804.870361,554.102356,0.000000`
  - `opacity`: [t=0.0036 / +0.008s / @0.391s -> `0.000000`] -> [t=0.0796 / +0.175s / @0.558s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group 1] Layer 3: `*Text Copy 3` (text, id=`102410756`)

- **Time:** `0.566s – 2.582s` (dur `2.016s`, ms `566–2582`) | **Parent abs:** `0.566s – 2.582s` | fillType=`color`
- **Text:** `"EDITS*"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `1194.899414,554.102356,0.000000`
  - `opacity`: [t=0.0040 / +0.008s / @0.574s -> `0.000000`] -> [t=0.0868 / +0.175s / @0.741s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`


### Layer 2: `Group and Mask 1` (embedScene, id=`102410762`)

- **Time:** `2.383s – 5.483s` (dur `3.100s`, ms `2383–5483`) | fillType=`intrinsic`
- **Fill Color:** `#ff000000` (rgba(0,0,0,1.000))
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `825.224854,534.500000,0.000000`
  - `pivot`: `15.410034,19.602356`
  - `opacity`: [t=0.9435 / +2.925s / @5.308s -> `1.000000`] -> [t=0.9974 / +3.092s / @5.475s -> `0.000000`]
- **Effects (10):**
  1. **`smoothbevel`** (`com.alightcreative.internal.smoothbevel`) (local)
     - `radius` (float): `6.000000`
     - `angle_d` (float): `360.000000`
     - `angle_s` (float): `262.000000`
     - `color_d` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color_s` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `intensity_d` (float): `0.500000`
     - `intensity_s` (float): `1.000000`
     - `elevation_d` (float): `0.000000`
     - `elevation_s` (float): `2.200000`
     - `spec` (float): `35.000000`
  2. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.060000`
     - `oalpha` (float): `0.250000`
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
  3. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): [t=0.4011 / +1.244s / @3.627s -> `0.425000`]
     - `oalpha` (float): `0.250000`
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
  4. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.490000`
     - `oalpha` (float): `0.090000`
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
  5. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.530000`
     - `oalpha` (float): `0.300000`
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
  6. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.000000`
     - `oalpha` (float): `0.400000`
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
  7. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.550000`
     - `oalpha` (float): `0.300000`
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
  8. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local) **[HIDDEN]**
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `2.000000`
     - `oalpha` (float): `0.350000`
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
  9. **`dropshadow`** (`com.alightcreative.effects.dropshadow`) (local)
     - `colorshadow` (color): `#ba000000` (rgba(0,0,0,0.729))
     - `strength` (float): `0.155000`
     - `alpha` (float): `0.410000`
     - `alphac` (float): `1.000000`
  10. **`wavewarp2`** (`com.alightcreative.effects.wavewarp2`) (local)
     - `phase` (float): [t=0.0026 / +0.008s / @2.391s -> `0.000000`] -> [t=1.0000 / +3.100s / @5.483s -> `0.810000`]
     - `a1d` (float): `0.000000`
     - `m1` (float): `20.000000`
     - `m2` (float): `0.600000`
     - `a2d` (float): `90.000000`
     - `damping` (float): `0.000000`
     - `dampingSpace` (float): `0.000000`
     - `dampingOrigin` (float): `0.500000`
     - `screenSpace` (bool): `false`

#### Embedded Scene inside `Group and Mask 1` (`1650×1069`, `60 fps`, dur `2.416s`, 3 child layers)

### [Group and Mask 1] Layer 0: `Group 1` (embedScene, id=`102410758`)

- **Time:** `0.000s – 2.415s` (dur `2.415s`, ms `0–2415`) | **Parent abs:** `2.383s – 4.798s` | speed=`0.650000`, fillType=`intrinsic`
- **Fill Color:** `#ff000000` (rgba(0,0,0,1.000))
- **Transform:**
  - `location`: `825.449707,534.500000,0.000000`
  - `pivot`: `15.185181,19.602356`
- **Effects:** none

#### [Group and Mask 1] Embedded Scene inside `Group 1` (`1650×1069`, `60 fps`, dur `2.582s`, 4 child layers)

### [Group and Mask 1] [Group 1] Layer 0: `Text: *Text` (text, id=`102410751`)

- **Time:** `0.000s – 2.582s` (dur `2.582s`, ms `0–2582`) | **Parent abs:** `2.383s – 4.965s` | fillType=`color`
- **Text:** `"*Text"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `486.370361,554.102356,0.000000`
  - `opacity`: [t=0.0031 / +0.008s / @0.008s -> `0.000000`] -> [t=0.0678 / +0.175s / @0.175s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group and Mask 1] [Group 1] Layer 1: `*Text Copy` (text, id=`102410754`)

- **Time:** `0.183s – 2.582s` (dur `2.399s`, ms `183–2582`) | **Parent abs:** `2.566s – 4.965s` | fillType=`color`
- **Text:** `"FOR"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `672.870361,554.102356,0.000000`
  - `opacity`: [t=0.0033 / +0.008s / @0.191s -> `0.000000`] -> [t=0.0729 / +0.175s / @0.358s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group and Mask 1] [Group 1] Layer 2: `*Text Copy 2` (text, id=`102410755`)

- **Time:** `0.383s – 2.582s` (dur `2.199s`, ms `383–2582`) | **Parent abs:** `2.766s – 4.965s` | fillType=`color`
- **Text:** `"ISHOWSPEED"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `804.870361,554.102356,0.000000`
  - `opacity`: [t=0.0036 / +0.008s / @0.391s -> `0.000000`] -> [t=0.0796 / +0.175s / @0.558s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group and Mask 1] [Group 1] Layer 3: `*Text Copy 3` (text, id=`102410756`)

- **Time:** `0.566s – 2.582s` (dur `2.016s`, ms `566–2582`) | **Parent abs:** `2.949s – 4.965s` | fillType=`color`
- **Text:** `"EDITS*"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `1194.899414,554.102356,0.000000`
  - `opacity`: [t=0.0040 / +0.008s / @0.574s -> `0.000000`] -> [t=0.0868 / +0.175s / @0.741s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`


### [Group and Mask 1] Layer 1: `Rectangle 1` (shape, id=`102410759`)

- **Time:** `0.000s – 2.416s` (dur `2.416s`, ms `0–2416`) | **Parent abs:** `2.383s – 4.799s` | shape=`.rect`, fillType=`color`
- **Fill Color:** `#ffbe000a` (rgba(190,0,10,1.000))
- **Shape Properties:** size(vec2)=`451.000000,100.000000`
- **Transform:**
  - `location`: `485.000000,534.500000,0.000000`
- **Effects:** none

### [Group and Mask 1] Layer 2: `Group 1 Copy` (embedScene, id=`102410760`)

- **Time:** `0.000s – 2.415s` (dur `2.415s`, ms `0–2415`) | **Parent abs:** `2.383s – 4.798s` | blend=`mask`, speed=`0.650000`, fillType=`intrinsic`
- **Fill Color:** `#ff000000` (rgba(0,0,0,1.000))
- **Transform:**
  - `location`: `825.449707,534.500000,0.000000`
  - `pivot`: `15.185181,19.602356`
- **Effects:** none

#### [Group and Mask 1] Embedded Scene inside `Group 1 Copy` (`1650×1069`, `60 fps`, dur `2.582s`, 4 child layers)

### [Group and Mask 1] [Group 1 Copy] Layer 0: `Text: *Text` (text, id=`102410751`)

- **Time:** `0.000s – 2.582s` (dur `2.582s`, ms `0–2582`) | **Parent abs:** `2.383s – 4.965s` | fillType=`color`
- **Text:** `"*Text"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `486.370361,554.102356,0.000000`
  - `opacity`: [t=0.0031 / +0.008s / @0.008s -> `0.000000`] -> [t=0.0678 / +0.175s / @0.175s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group and Mask 1] [Group 1 Copy] Layer 1: `*Text Copy` (text, id=`102410754`)

- **Time:** `0.183s – 2.582s` (dur `2.399s`, ms `183–2582`) | **Parent abs:** `2.566s – 4.965s` | fillType=`color`
- **Text:** `"FOR"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `672.870361,554.102356,0.000000`
  - `opacity`: [t=0.0033 / +0.008s / @0.191s -> `0.000000`] -> [t=0.0729 / +0.175s / @0.358s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group and Mask 1] [Group 1 Copy] Layer 2: `*Text Copy 2` (text, id=`102410755`)

- **Time:** `0.383s – 2.582s` (dur `2.199s`, ms `383–2582`) | **Parent abs:** `2.766s – 4.965s` | fillType=`color`
- **Text:** `"ISHOWSPEED"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `804.870361,554.102356,0.000000`
  - `opacity`: [t=0.0036 / +0.008s / @0.391s -> `0.000000`] -> [t=0.0796 / +0.175s / @0.558s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group and Mask 1] [Group 1 Copy] Layer 3: `*Text Copy 3` (text, id=`102410756`)

- **Time:** `0.566s – 2.582s` (dur `2.016s`, ms `566–2582`) | **Parent abs:** `2.949s – 4.965s` | fillType=`color`
- **Text:** `"EDITS*"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `1194.899414,554.102356,0.000000`
  - `opacity`: [t=0.0040 / +0.008s / @0.574s -> `0.000000`] -> [t=0.0868 / +0.175s / @0.741s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`



### Layer 3: `Group 2` (embedScene, id=`102410768`)

- **Time:** `5.483s – 8.016s` (dur `2.533s`, ms `5483–8016`) | fillType=`intrinsic`
- **Fill Color:** `#ff000000` (rgba(0,0,0,1.000))
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `825.674561,534.500000,0.000000`
  - `pivot`: `15.410034,19.602356`
  - `opacity`: [t=0.9309 / +2.358s / @7.841s -> `1.000000`] -> [t=0.9968 / +2.525s / @8.008s -> `0.000000`]
- **Effects (9):**
  1. **`smoothbevel`** (`com.alightcreative.internal.smoothbevel`) (local)
     - `radius` (float): `6.000000`
     - `angle_d` (float): `360.000000`
     - `angle_s` (float): `360.000000`
     - `color_d` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color_s` (color): `#ffdf9041` (rgba(223,144,65,1.000))
     - `intensity_d` (float): `0.500000`
     - `intensity_s` (float): `1.000000`
     - `elevation_d` (float): `0.000000`
     - `elevation_s` (float): `2.200000`
     - `spec` (float): `35.000000`
  2. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.060000`
     - `oalpha` (float): `0.250000`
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
  3. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): [t=0.4089 / +1.036s / @6.519s -> `0.425000`]
     - `oalpha` (float): `0.250000`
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
  4. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.490000`
     - `oalpha` (float): `0.090000`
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
  5. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.530000`
     - `oalpha` (float): `0.300000`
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
  6. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.000000`
     - `oalpha` (float): `0.400000`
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
  7. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.550000`
     - `oalpha` (float): `0.300000`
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
  8. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local) **[HIDDEN]**
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `2.000000`
     - `oalpha` (float): `0.350000`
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
  9. **`dropshadow`** (`com.alightcreative.effects.dropshadow`) (local)
     - `colorshadow` (color): `#ba000000` (rgba(0,0,0,0.729))
     - `strength` (float): `0.155000`
     - `alpha` (float): `0.410000`
     - `alphac` (float): `1.000000`

#### Embedded Scene inside `Group 2` (`1651×1069`, `60 fps`, dur `2.582s`, 4 child layers)

### [Group 2] Layer 0: `Text: *Text` (text, id=`102410764`)

- **Time:** `0.000s – 2.582s` (dur `2.582s`, ms `0–2582`) | **Parent abs:** `5.483s – 8.065s` | fillType=`color`
- **Text:** `"*Text"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `486.820068,554.102356,0.000000`
  - `opacity`: [t=0.0031 / +0.008s / @0.008s -> `0.000000`] -> [t=0.0678 / +0.175s / @0.175s -> `1.000000`]
- **Effects (2):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`ridges2`** (`com.alightcreative.effects.ridges2`) (local)
     - `evolution` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `intensity` (float): `1.400000`
     - `seed` (float): `0.000000`
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ffffd300` (rgba(255,211,0,1.000))
     - `octaves` (float): `6.000000`

### [Group 2] Layer 1: `*Text Copy` (text, id=`102410765`)

- **Time:** `0.183s – 2.582s` (dur `2.399s`, ms `183–2582`) | **Parent abs:** `5.666s – 8.065s` | fillType=`color`
- **Text:** `"FOR"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `673.320068,554.102356,0.000000`
  - `opacity`: [t=0.0033 / +0.008s / @0.191s -> `0.000000`] -> [t=0.0729 / +0.175s / @0.358s -> `1.000000`]
- **Effects (2):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`ridges2`** (`com.alightcreative.effects.ridges2`) (local)
     - `evolution` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `intensity` (float): `1.400000`
     - `seed` (float): `0.000000`
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ffffd300` (rgba(255,211,0,1.000))
     - `octaves` (float): `6.000000`

### [Group 2] Layer 2: `*Text Copy 2` (text, id=`102410766`)

- **Time:** `0.383s – 2.582s` (dur `2.199s`, ms `383–2582`) | **Parent abs:** `5.866s – 8.065s` | fillType=`color`
- **Text:** `"ISHOWSPEED"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `805.320068,554.102356,0.000000`
  - `opacity`: [t=0.0036 / +0.008s / @0.391s -> `0.000000`] -> [t=0.0796 / +0.175s / @0.558s -> `1.000000`]
- **Effects (2):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`ridges2`** (`com.alightcreative.effects.ridges2`) (local)
     - `evolution` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `intensity` (float): `1.400000`
     - `seed` (float): `0.000000`
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ffffd300` (rgba(255,211,0,1.000))
     - `octaves` (float): `6.000000`

### [Group 2] Layer 3: `*Text Copy 3` (text, id=`102410767`)

- **Time:** `0.566s – 2.582s` (dur `2.016s`, ms `566–2582`) | **Parent abs:** `6.049s – 8.065s` | fillType=`color`
- **Text:** `"EDITS*"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `1195.349121,554.102356,0.000000`
  - `opacity`: [t=0.0040 / +0.008s / @0.574s -> `0.000000`] -> [t=0.0868 / +0.175s / @0.741s -> `1.000000`]
- **Effects (2):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`ridges2`** (`com.alightcreative.effects.ridges2`) (local)
     - `evolution` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `intensity` (float): `1.400000`
     - `seed` (float): `0.000000`
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ffffd300` (rgba(255,211,0,1.000))
     - `octaves` (float): `6.000000`


### Layer 4: `Group 2` (embedScene, id=`102410769`)

- **Time:** `8.016s – 10.549s` (dur `2.533s`, ms `8016–10549`) | fillType=`intrinsic`
- **Fill Color:** `#ff000000` (rgba(0,0,0,1.000))
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `825.674561,534.500000,0.000000`
  - `pivot`: `15.410034,19.602356`
  - `opacity`: [t=0.9309 / +2.358s / @10.374s -> `1.000000`] -> [t=0.9968 / +2.525s / @10.541s -> `0.000000`]
- **Effects (10):**
  1. **`smoothbevel`** (`com.alightcreative.internal.smoothbevel`) (local)
     - `radius` (float): `6.000000`
     - `angle_d` (float): `360.000000`
     - `angle_s` (float): `360.000000`
     - `color_d` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color_s` (color): `#ffdf9041` (rgba(223,144,65,1.000))
     - `intensity_d` (float): `0.500000`
     - `intensity_s` (float): `1.000000`
     - `elevation_d` (float): `0.000000`
     - `elevation_s` (float): `2.200000`
     - `spec` (float): `35.000000`
  2. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.060000`
     - `oalpha` (float): `0.250000`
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
  3. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): [t=0.4089 / +1.036s / @9.052s -> `0.425000`]
     - `oalpha` (float): `0.250000`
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
  4. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.490000`
     - `oalpha` (float): `0.090000`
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
  5. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.530000`
     - `oalpha` (float): `0.300000`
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
  6. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.000000`
     - `oalpha` (float): `0.400000`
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
  7. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.550000`
     - `oalpha` (float): `0.300000`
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
  8. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local) **[HIDDEN]**
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `2.000000`
     - `oalpha` (float): `0.350000`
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
  9. **`dropshadow`** (`com.alightcreative.effects.dropshadow`) (local)
     - `colorshadow` (color): `#ba000000` (rgba(0,0,0,0.729))
     - `strength` (float): `0.155000`
     - `alpha` (float): `0.410000`
     - `alphac` (float): `1.000000`
  10. **`wavewarp2`** (`com.alightcreative.effects.wavewarp2`) (local)
     - `phase` (float): [t=0.0026 / +0.006s / @8.023s -> `0.000000`] -> [t=1.0000 / +2.533s / @10.549s -> `0.810000`]
     - `a1d` (float): `0.000000`
     - `m1` (float): `20.000000`
     - `m2` (float): `0.600000`
     - `a2d` (float): `90.000000`
     - `damping` (float): `0.000000`
     - `dampingSpace` (float): `0.000000`
     - `dampingOrigin` (float): `0.500000`
     - `screenSpace` (bool): `false`

#### Embedded Scene inside `Group 2` (`1651×1069`, `60 fps`, dur `2.533s`, 4 child layers)

### [Group 2] Layer 0: `Text: *Text` (text, id=`102410764`)

- **Time:** `0.000s – 2.533s` (dur `2.533s`, ms `0–2533`) | **Parent abs:** `8.016s – 10.549s` | fillType=`color`
- **Text:** `"*Text"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `486.820068,554.102356,0.000000`
  - `opacity`: [t=0.0032 / +0.008s / @0.008s -> `0.000000`] -> [t=0.0691 / +0.175s / @0.175s -> `1.000000`]
- **Effects (2):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`ridges2`** (`com.alightcreative.effects.ridges2`) (local)
     - `evolution` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `intensity` (float): `1.400000`
     - `seed` (float): `0.000000`
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ff00a5e3` (rgba(0,165,227,1.000))
     - `octaves` (float): `6.000000`

### [Group 2] Layer 1: `*Text Copy` (text, id=`102410765`)

- **Time:** `0.183s – 2.533s` (dur `2.350s`, ms `183–2533`) | **Parent abs:** `8.199s – 10.549s` | fillType=`color`
- **Text:** `"FOR"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `673.320068,554.102356,0.000000`
  - `opacity`: [t=0.0034 / +0.008s / @0.191s -> `0.000000`] -> [t=0.0745 / +0.175s / @0.358s -> `1.000000`]
- **Effects (2):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`ridges2`** (`com.alightcreative.effects.ridges2`) (local)
     - `evolution` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `intensity` (float): `1.400000`
     - `seed` (float): `0.000000`
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ff00a5e3` (rgba(0,165,227,1.000))
     - `octaves` (float): `6.000000`

### [Group 2] Layer 2: `*Text Copy 2` (text, id=`102410766`)

- **Time:** `0.383s – 2.533s` (dur `2.150s`, ms `383–2533`) | **Parent abs:** `8.399s – 10.549s` | fillType=`color`
- **Text:** `"ISHOWSPEED"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `805.320068,554.102356,0.000000`
  - `opacity`: [t=0.0037 / +0.008s / @0.391s -> `0.000000`] -> [t=0.0814 / +0.175s / @0.558s -> `1.000000`]
- **Effects (2):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`ridges2`** (`com.alightcreative.effects.ridges2`) (local)
     - `evolution` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `intensity` (float): `1.400000`
     - `seed` (float): `0.000000`
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ff00a5e3` (rgba(0,165,227,1.000))
     - `octaves` (float): `6.000000`

### [Group 2] Layer 3: `*Text Copy 3` (text, id=`102410767`)

- **Time:** `0.566s – 2.533s` (dur `1.967s`, ms `566–2533`) | **Parent abs:** `8.582s – 10.549s` | fillType=`color`
- **Text:** `"EDITS*"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `1195.349121,554.102356,0.000000`
  - `opacity`: [t=0.0041 / +0.008s / @0.574s -> `0.000000`] -> [t=0.0890 / +0.175s / @0.741s -> `1.000000`]
- **Effects (2):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`ridges2`** (`com.alightcreative.effects.ridges2`) (local)
     - `evolution` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `stretch` (vec2): `1.000000,1.000000`
     - `intensity` (float): `1.400000`
     - `seed` (float): `0.000000`
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ff00a5e3` (rgba(0,165,227,1.000))
     - `octaves` (float): `6.000000`


### Layer 5: `Group 1` (embedScene, id=`102410770`)

- **Time:** `10.550s – 12.965s` (dur `2.415s`, ms `10550–12965`) | speed=`0.650000`, fillType=`intrinsic`
- **Fill Color:** `#ff000000` (rgba(0,0,0,1.000))
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `825.449707,534.500000,0.000000`
  - `pivot`: `15.185181,19.602356`
  - `opacity`: [t=0.9143 / +2.208s / @12.758s -> `1.000000`] -> [t=0.9971 / +2.408s / @12.958s -> `0.000000`]
- **Effects (9):**
  1. **`smoothbevel`** (`com.alightcreative.internal.smoothbevel`) (local)
     - `radius` (float): `6.000000`
     - `angle_d` (float): `360.000000`
     - `angle_s` (float): `360.000000`
     - `color_d` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color_s` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `intensity_d` (float): `0.500000`
     - `intensity_s` (float): `1.000000`
     - `elevation_d` (float): `0.000000`
     - `elevation_s` (float): `2.200000`
     - `spec` (float): `35.000000`
  2. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `2.000000`
     - `oalpha` (float): `0.250000`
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
  3. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): [t=0.5147 / +1.243s / @11.793s -> `0.425000`]
     - `oalpha` (float): `0.250000`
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
  4. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.490000`
     - `oalpha` (float): `0.090000`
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
  5. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.530000`
     - `oalpha` (float): `0.300000`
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
  6. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.000000`
     - `oalpha` (float): `0.400000`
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
  7. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.550000`
     - `oalpha` (float): `0.300000`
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
  8. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local) **[HIDDEN]**
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `2.000000`
     - `oalpha` (float): `0.350000`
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
  9. **`dropshadow`** (`com.alightcreative.effects.dropshadow`) (local)
     - `colorshadow` (color): `#ba000000` (rgba(0,0,0,0.729))
     - `strength` (float): `0.155000`
     - `alpha` (float): `0.410000`
     - `alphac` (float): `1.000000`

#### Embedded Scene inside `Group 1` (`1650×1069`, `60 fps`, dur `1.570s`, 4 child layers)

### [Group 1] Layer 0: `Text: *Text` (text, id=`102410751`)

- **Time:** `0.000s – 1.570s` (dur `1.570s`, ms `0–1570`) | **Parent abs:** `10.550s – 12.120s` | fillType=`color`
- **Text:** `"*Text"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Fill Color:** `#ffffd300` (rgba(255,211,0,1.000))
- **Transform:**
  - `location`: `486.370361,554.102356,0.000000`
  - `opacity`: [t=0.0051 / +0.008s / @0.008s -> `0.000000`] -> [t=0.1115 / +0.175s / @0.175s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group 1] Layer 1: `*Text Copy` (text, id=`102410754`)

- **Time:** `0.183s – 1.570s` (dur `1.387s`, ms `183–1570`) | **Parent abs:** `10.733s – 12.120s` | fillType=`color`
- **Text:** `"FOR"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `672.870361,554.102356,0.000000`
  - `opacity`: [t=0.0058 / +0.008s / @0.191s -> `0.000000`] -> [t=0.1262 / +0.175s / @0.358s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group 1] Layer 2: `*Text Copy 2` (text, id=`102410755`)

- **Time:** `0.383s – 1.570s` (dur `1.187s`, ms `383–1570`) | **Parent abs:** `10.933s – 12.120s` | fillType=`color`
- **Text:** `"ISHOWSPEED"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Fill Color:** `#ffbe000a` (rgba(190,0,10,1.000))
- **Stroke (`path-stroke`):** enabled=`true`, dir=`centered`, cap=`None`, join=`None`, end-size=`1.500000`, color=`#ffffffff` (rgba(255,255,255,1.000)), size=`3.500000`
- **Transform:**
  - `location`: `804.870361,554.102356,0.000000`
  - `opacity`: [t=0.0067 / +0.008s / @0.391s -> `0.000000`] -> [t=0.1474 / +0.175s / @0.558s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`

### [Group 1] Layer 3: `*Text Copy 3` (text, id=`102410756`)

- **Time:** `0.566s – 1.570s` (dur `1.004s`, ms `566–1570`) | **Parent abs:** `11.116s – 12.120s` | fillType=`color`
- **Text:** `"EDITS*"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`912`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Transform:**
  - `location`: `1194.899414,554.102356,0.000000`
  - `opacity`: [t=0.0080 / +0.008s / @0.574s -> `0.000000`] -> [t=0.1743 / +0.175s / @0.741s -> `1.000000`]
- **Effects (1):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`


### Layer 6: `Text: *Text FOR ISHOWSPEED EDITS*` (text, id=`102410822`)

- **Time:** `12.966s – 15.683s` (dur `2.717s`, ms `12966–15683`) | fillType=`color`
- **Text:** `"*Text FOR ISHOWSPEED EDITS*"` | font=`imported?name=LEMONMILK-BoldItalic.otf` | size=`18.0` | align=`left` | wrapWidth=`1007`
  - tracking: letterspacing=`0.030000`, linespacing=`1.000000`
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `523.370361,554.102356,0.000000`
  - `opacity`: [t=0.9356 / +2.542s / @15.508s -> `1.000000`] -> [t=0.9971 / +2.709s / @15.675s -> `0.000000`]
- **Effects (11):**
  1. **`textspacing`** (`com.alightcreative.effects.textspacing`) (local)
     - `letterspacing` (float): `0.030000`
     - `linespacing` (float): `1.000000`
  2. **`wipe2`** (`com.alightcreative.effects.wipe2`) (local)
     - `start` (float): `0.000000`
     - `end` (float): [t=0.0000 / +0.000s / @12.966s -> `0.004000`] -> [t=0.7148 / +1.942s / @14.908s -> `1.000000`]
     - `angle` (float): `0.000000`
     - `feather` (float): `9.100000`
  3. **`smoothbevel`** (`com.alightcreative.internal.smoothbevel`) (local)
     - `radius` (float): `6.000000`
     - `angle_d` (float): `360.000000`
     - `angle_s` (float): `259.000000`
     - `color_d` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color_s` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `intensity_d` (float): `0.500000`
     - `intensity_s` (float): `1.000000`
     - `elevation_d` (float): `0.000000`
     - `elevation_s` (float): `2.200000`
     - `spec` (float): `35.000000`
  4. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.060000`
     - `oalpha` (float): `0.250000`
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
  5. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): [t=0.5147 / +1.398s / @14.364s -> `0.425000`]
     - `oalpha` (float): `0.250000`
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
  6. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.490000`
     - `oalpha` (float): `0.090000`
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
  7. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `0.530000`
     - `oalpha` (float): `0.300000`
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
  8. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.000000`
     - `oalpha` (float): `0.400000`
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
  9. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local)
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `1.550000`
     - `oalpha` (float): `0.300000`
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
  10. **`deepglow2`** (`com.alightcreative.effects.deepglow2`) (local) **[HIDDEN]**
     - `bmode` (int): `2`
     - `overd` (bool): `false`
     - `strength` (float): `2.000000`
     - `oalpha` (float): `0.350000`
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
  11. **`dropshadow`** (`com.alightcreative.effects.dropshadow`) (local)
     - `colorshadow` (color): `#ba000000` (rgba(0,0,0,0.729))
     - `strength` (float): `0.155000`
     - `alpha` (float): `0.410000`
     - `alphac` (float): `1.000000`
