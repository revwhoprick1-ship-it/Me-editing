# Alight Motion Preset Dump: `Speed Edits CC`

- **Source XML:** `footage/packs/speededits/cc.xml` (gitignored; do not commit XML)
- **Canvas:** `1080×1080` @ `60 fps` | **Duration:** `18.998s` (`18998 ms`) | **BG:** `#ff000000`
- **Alight Motion Version:** `com.alightcreative.motion/5.0.273.1028417`
- **Bookmarks (ms):** `[6341, 12658]`
- **Totals:** `23` layers (`{'media': 3, 'shape': 17, 'text': 3}`), `57` effects, `0` keyframes
- **Fonts:** `{'googlefonts?name=Mirza&weight=400': 3}`

## Effect Counts

| Effect (`short`) | Count |
|---|---:|
| `lift` | 16 |
| `gaussianblur` | 9 |
| `stretchsegment` | 6 |
| `wipe2` | 6 |
| `satvib` | 4 |
| `gradientoverlay2` | 3 |
| `highlightshadow` | 3 |
| `colorize` | 3 |
| `exposure` | 3 |
| `deepglow2` | 3 |
| `flicker2` | 1 |

## Media References

- `content://media/external/video/media/1000008907` -> `AirBrushVideo1780335296673.mp4` (`1080×1080`, `video/mp4`)

## Timeline Overview (Sorted by Start Time)

| # | Start | End | Dur | Type | Name | Effects |
|---:|---:|---:|---:|---|---|---|
| 0 | 0.000s | 6.332s | 6.332s | media | `AirBrushVideo1780335296673.mp4` |  |
| 1 | 0.000s | 6.332s | 6.332s | shape | `Rectangle 1` | lift, gradientoverlay2, highlightshadow |
| 2 | 0.000s | 6.332s | 6.332s | shape | `Rectangle 2` | lift, colorize, satvib |
| 3 | 0.000s | 6.332s | 6.332s | shape | `Circle 1` | gaussianblur, lift, exposure |
| 4 | 0.000s | 6.332s | 6.332s | shape | `Rectangle 3` | lift, stretchsegment, wipe2, gaussianblur |
| 5 | 0.000s | 6.332s | 6.332s | shape | `Rectangle 4` | lift, stretchsegment, wipe2, gaussianblur |
| 6 | 0.000s | 6.332s | 6.332s | shape | `Rectangle 5` | flicker2 |
| 7 | 0.000s | 6.332s | 6.332s | text | `Text: CC 1` | deepglow2 |
| 8 | 6.333s | 12.665s | 6.332s | media | `AirBrushVideo1780335296673.mp4` |  |
| 9 | 6.333s | 12.665s | 6.332s | shape | `Rectangle 1` | lift, gradientoverlay2, highlightshadow |
| 10 | 6.333s | 12.665s | 6.332s | shape | `Rectangle 2` | lift, colorize, satvib |
| 11 | 6.333s | 12.665s | 6.332s | shape | `Circle 1` | gaussianblur, lift, exposure |
| 12 | 6.333s | 12.665s | 6.332s | shape | `Rectangle 3` | lift, stretchsegment, wipe2, gaussianblur |
| 13 | 6.333s | 12.665s | 6.332s | shape | `Rectangle 4` | lift, stretchsegment, wipe2, gaussianblur |
| 21 | 6.333s | 12.650s | 6.317s | text | `Text: CC 2` | deepglow2 |
| 14 | 12.650s | 18.982s | 6.332s | media | `AirBrushVideo1780335296673.mp4` |  |
| 22 | 12.650s | 18.982s | 6.332s | text | `Text: CC 3` | deepglow2 |
| 15 | 12.666s | 18.998s | 6.332s | shape | `Rectangle 1` | lift, gradientoverlay2, highlightshadow |
| 16 | 12.666s | 18.998s | 6.332s | shape | `Rectangle 2` | lift, colorize, satvib |
| 17 | 12.666s | 18.998s | 6.332s | shape | `Circle 1` | gaussianblur, lift, exposure |
| 18 | 12.666s | 18.998s | 6.332s | shape | `Rectangle 3` | lift, stretchsegment, wipe2, gaussianblur |
| 19 | 12.666s | 18.998s | 6.332s | shape | `Rectangle 4` | lift, stretchsegment, wipe2, gaussianblur |
| 20 | 12.666s | 18.998s | 6.332s | shape | `Rectangle 5` | lift, satvib |

## Full Layer & Effect Dump (XML Stacking Order: Bottom to Top)

### Layer 0: `AirBrushVideo1780335296673.mp4` (media, id=`102410827`)

- **Time:** `0.000s – 6.332s` (dur `6.332s`, ms `0–6332`) | shape=`.rect`, fillType=`media`
- **Media:** `` (?×?, type=`?`)
- **Shape Properties:** size(vec2)=`540.000000,540.000000`
- **Transform:**
  - `location`: `540.000000,540.000000,0.000000`
- **Effects:** none

### Layer 1: `Rectangle 1` (shape, id=`102410828`)

- **Time:** `0.000s – 6.332s` (dur `6.332s`, ms `0–6332`) | shape=`.rect`, fillType=`color`
- **Fill Color:** `#ffef5dbf` (rgba(239,93,191,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (3):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`gradientoverlay2`** (`com.alightcreative.gradientoverlay2`)
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ff000000` (rgba(0,0,0,1.000))
     - `angle` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `alpha` (float): `0.250000`
     - `gradType` (int): `0`
     - `blendMode` (int): `1`
  3. **`highlightshadow`** (`com.alightcreative.effects.highlightshadow`) (local)
     - `highlights` (float): `1.190000`
     - `shadows` (float): `0.880000`

### Layer 2: `Rectangle 2` (shape, id=`102410829`)

- **Time:** `0.000s – 6.332s` (dur `6.332s`, ms `0–6332`) | blend=`soft-light`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ffd493f8` (rgba(212,147,248,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (3):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`colorize`** (`com.alightcreative.effects.colorize`) (local)
     - `tint` (vec3): `62.327587,0.399664,0.000000`
  3. **`satvib`** (`com.alightcreative.effects.satvib`) (local)
     - `saturation` (float): `-1.000000`
     - `vib` (float): `1.000000`

### Layer 3: `Circle 1` (shape, id=`102410830`)

- **Time:** `0.000s – 6.332s` (dur `6.332s`, ms `0–6332`) | shape=`.circle`, fillType=`color`
- **Fill Color:** `#ffde83d5` (rgba(222,131,213,1.000))
- **Shape Properties:** size(vec2)=`526.979492,632.081360`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
- **Effects (3):**
  1. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `2.000000`
  2. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  3. **`exposure`** (`com.alightcreative.effects.exposure`) (local)
     - `exposure` (float): `0.500000`
     - `gamma` (float): `1.000000`
     - `offset` (float): `0.000000`

### Layer 4: `Rectangle 3` (shape, id=`102410831`)

- **Time:** `0.000s – 6.332s` (dur `6.332s`, ms `0–6332`) | blend=`linear-dodge`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ff3af8fc` (rgba(58,248,252,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `245.200500,720.000000,0.000000`
  - `scale`: `5.400000,6.500000`
  - `opacity`: `0.445313`
- **Effects (4):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`stretchsegment`** (`com.alightcreative.effects.stretchsegment`)
     - `angle` (float): `0.000000`
     - `stretch` (float): `900.000000`
     - `offset` (float): `0.000000`
     - `smooth` (float): `1.000000`
  3. **`wipe2`** (`com.alightcreative.effects.wipe2`)
     - `start` (float): `0.000000`
     - `end` (float): `0.000000`
     - `angle` (float): `0.000000`
     - `feather` (float): `100.000000`
  4. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `0.190000`

### Layer 5: `Rectangle 4` (shape, id=`102410832`)

- **Time:** `0.000s – 6.332s` (dur `6.332s`, ms `0–6332`) | blend=`linear-dodge`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ff788fe4` (rgba(120,143,228,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `1082.200439,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (4):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`stretchsegment`** (`com.alightcreative.effects.stretchsegment`)
     - `angle` (float): `0.000000`
     - `stretch` (float): `900.000000`
     - `offset` (float): `0.000000`
     - `smooth` (float): `1.000000`
  3. **`wipe2`** (`com.alightcreative.effects.wipe2`)
     - `start` (float): `1.000000`
     - `end` (float): `0.578000`
     - `angle` (float): `0.000000`
     - `feather` (float): `100.000000`
  4. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `0.190000`

### Layer 6: `Rectangle 5` (shape, id=`102410833`)

- **Time:** `0.000s – 6.332s` (dur `6.332s`, ms `0–6332`) | shape=`.rect`, fillType=`color`
- **Fill Color:** `#ff000000` (rgba(0,0,0,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
  - `scale`: `6.500000,6.500000`
  - `opacity`: `0.615234`
- **Effects (1):**
  1. **`flicker2`** (`com.alightcreative.effects.flicker2`) (local)
     - `freq` (float): `4.370000`
     - `mag` (float): `0.750000`
     - `seed` (float): `0.000000`
     - `basis` (int): `0`

### Layer 7: `Text: CC 1` (text, id=`102411108`)

- **Time:** `0.000s – 6.332s` (dur `6.332s`, ms `0–6332`) | fillType=`color`
- **Text:** `"CC 1"` | font=`googlefonts?name=Mirza&weight=400` | size=`18.0` | align=`left` | wrapWidth=`512`
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `945.500000,540.000000,0.000000`
  - `scale`: `2.050781,2.050781`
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

### Layer 8: `AirBrushVideo1780335296673.mp4` (media, id=`102411109`)

- **Time:** `6.333s – 12.665s` (dur `6.332s`, ms `6333–12665`) | shape=`.rect`, fillType=`media`
- **Media:** `` (?×?, type=`?`)
- **Shape Properties:** size(vec2)=`540.000000,540.000000`
- **Transform:**
  - `location`: `540.000000,540.000000,0.000000`
- **Effects:** none

### Layer 9: `Rectangle 1` (shape, id=`102411110`)

- **Time:** `6.333s – 12.665s` (dur `6.332s`, ms `6333–12665`) | shape=`.rect`, fillType=`color`
- **Fill Color:** `#ffef5dbf` (rgba(239,93,191,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (3):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`gradientoverlay2`** (`com.alightcreative.gradientoverlay2`) (local)
     - `color1` (color): `#ff00b9ff` (rgba(0,185,255,1.000))
     - `color2` (color): `#ff000000` (rgba(0,0,0,1.000))
     - `angle` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `alpha` (float): `0.250000`
     - `gradType` (int): `0`
     - `blendMode` (int): `1`
  3. **`highlightshadow`** (`com.alightcreative.effects.highlightshadow`)
     - `highlights` (float): `1.100000`
     - `shadows` (float): `0.880000`

### Layer 10: `Rectangle 2` (shape, id=`102411111`)

- **Time:** `6.333s – 12.665s` (dur `6.332s`, ms `6333–12665`) | blend=`soft-light`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ffd493f8` (rgba(212,147,248,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (3):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`colorize`** (`com.alightcreative.effects.colorize`) (local)
     - `tint` (vec3): `-123.163643,0.416941,0.000000`
  3. **`satvib`** (`com.alightcreative.effects.satvib`) (local)
     - `saturation` (float): `0.155000`
     - `vib` (float): `1.000000`

### Layer 11: `Circle 1` (shape, id=`102411112`)

- **Time:** `6.333s – 12.665s` (dur `6.332s`, ms `6333–12665`) | shape=`.circle`, fillType=`color`
- **Fill Color:** `#ffde83d5` (rgba(222,131,213,1.000))
- **Shape Properties:** size(vec2)=`526.979492,632.081360`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
- **Effects (3):**
  1. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `2.000000`
  2. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  3. **`exposure`** (`com.alightcreative.effects.exposure`) (local)
     - `exposure` (float): `0.500000`
     - `gamma` (float): `1.000000`
     - `offset` (float): `0.000000`

### Layer 12: `Rectangle 3` (shape, id=`102411113`)

- **Time:** `6.333s – 12.665s` (dur `6.332s`, ms `6333–12665`) | blend=`linear-dodge`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ff3af8fc` (rgba(58,248,252,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `2.200500,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
  - `opacity`: `0.800781`
- **Effects (4):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`stretchsegment`** (`com.alightcreative.effects.stretchsegment`)
     - `angle` (float): `0.000000`
     - `stretch` (float): `900.000000`
     - `offset` (float): `0.000000`
     - `smooth` (float): `1.000000`
  3. **`wipe2`** (`com.alightcreative.effects.wipe2`)
     - `start` (float): `0.000000`
     - `end` (float): `0.000000`
     - `angle` (float): `0.000000`
     - `feather` (float): `100.000000`
  4. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `0.190000`

### Layer 13: `Rectangle 4` (shape, id=`102411114`)

- **Time:** `6.333s – 12.665s` (dur `6.332s`, ms `6333–12665`) | blend=`linear-dodge`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ff788fe4` (rgba(120,143,228,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `1082.200439,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (4):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`stretchsegment`** (`com.alightcreative.effects.stretchsegment`)
     - `angle` (float): `0.000000`
     - `stretch` (float): `900.000000`
     - `offset` (float): `0.000000`
     - `smooth` (float): `1.000000`
  3. **`wipe2`** (`com.alightcreative.effects.wipe2`)
     - `start` (float): `1.000000`
     - `end` (float): `0.578000`
     - `angle` (float): `0.000000`
     - `feather` (float): `100.000000`
  4. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `0.190000`

### Layer 14: `AirBrushVideo1780335296673.mp4` (media, id=`102411121`)

- **Time:** `12.650s – 18.982s` (dur `6.332s`, ms `12650–18982`) | shape=`.rect`, fillType=`media`
- **Media:** `` (?×?, type=`?`)
- **Shape Properties:** size(vec2)=`540.000000,540.000000`
- **Transform:**
  - `location`: `540.000000,540.000000,0.000000`
- **Effects:** none

### Layer 15: `Rectangle 1` (shape, id=`102411115`)

- **Time:** `12.666s – 18.998s` (dur `6.332s`, ms `12666–18998`) | shape=`.rect`, fillType=`color`
- **Fill Color:** `#ffef5dbf` (rgba(239,93,191,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (3):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`gradientoverlay2`** (`com.alightcreative.gradientoverlay2`)
     - `color1` (color): `#ffffffff` (rgba(255,255,255,1.000))
     - `color2` (color): `#ff000000` (rgba(0,0,0,1.000))
     - `angle` (float): `0.000000`
     - `scale` (float): `1.000000`
     - `alpha` (float): `0.250000`
     - `gradType` (int): `0`
     - `blendMode` (int): `1`
  3. **`highlightshadow`** (`com.alightcreative.effects.highlightshadow`)
     - `highlights` (float): `1.100000`
     - `shadows` (float): `0.880000`

### Layer 16: `Rectangle 2` (shape, id=`102411116`)

- **Time:** `12.666s – 18.998s` (dur `6.332s`, ms `12666–18998`) | blend=`soft-light`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ffd493f8` (rgba(212,147,248,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (3):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`colorize`** (`com.alightcreative.effects.colorize`) (local)
     - `tint` (vec3): `5.224974,0.017230,0.000000`
  3. **`satvib`** (`com.alightcreative.effects.satvib`) (local)
     - `saturation` (float): `-1.000000`
     - `vib` (float): `1.000000`

### Layer 17: `Circle 1` (shape, id=`102411117`)

- **Time:** `12.666s – 18.998s` (dur `6.332s`, ms `12666–18998`) | shape=`.circle`, fillType=`color`
- **Fill Color:** `#ffde83d5` (rgba(222,131,213,1.000))
- **Shape Properties:** size(vec2)=`526.979492,632.081360`
- **Transform:**
  - `location`: `540.000000,650.000000,0.000000`
- **Effects (3):**
  1. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `2.000000`
  2. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  3. **`exposure`** (`com.alightcreative.effects.exposure`) (local)
     - `exposure` (float): `0.500000`
     - `gamma` (float): `1.000000`
     - `offset` (float): `0.000000`

### Layer 18: `Rectangle 3` (shape, id=`102411118`)

- **Time:** `12.666s – 18.998s` (dur `6.332s`, ms `12666–18998`) | blend=`linear-dodge`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ff3af8fc` (rgba(58,248,252,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `2.200500,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
  - `opacity`: `0.800781`
- **Effects (4):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`stretchsegment`** (`com.alightcreative.effects.stretchsegment`)
     - `angle` (float): `0.000000`
     - `stretch` (float): `900.000000`
     - `offset` (float): `0.000000`
     - `smooth` (float): `1.000000`
  3. **`wipe2`** (`com.alightcreative.effects.wipe2`)
     - `start` (float): `0.000000`
     - `end` (float): `0.000000`
     - `angle` (float): `0.000000`
     - `feather` (float): `100.000000`
  4. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `0.190000`

### Layer 19: `Rectangle 4` (shape, id=`102411119`)

- **Time:** `12.666s – 18.998s` (dur `6.332s`, ms `12666–18998`) | blend=`linear-dodge`, shape=`.rect`, fillType=`color`
- **Fill Color:** `#ff788fe4` (rgba(120,143,228,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `1082.200439,650.000000,0.000000`
  - `scale`: `5.400000,6.500000`
- **Effects (4):**
  1. **`lift`** (`com.alightcreative.effects.lift`)
     - `fill` (float): `0.000000`
  2. **`stretchsegment`** (`com.alightcreative.effects.stretchsegment`)
     - `angle` (float): `0.000000`
     - `stretch` (float): `900.000000`
     - `offset` (float): `0.000000`
     - `smooth` (float): `1.000000`
  3. **`wipe2`** (`com.alightcreative.effects.wipe2`)
     - `start` (float): `1.000000`
     - `end` (float): `0.578000`
     - `angle` (float): `0.000000`
     - `feather` (float): `100.000000`
  4. **`gaussianblur`** (`com.alightcreative.effects.gaussianblur`)
     - `strength` (float): `0.190000`

### Layer 20: `Rectangle 5` (shape, id=`102411120`)

- **Time:** `12.666s – 18.998s` (dur `6.332s`, ms `12666–18998`) | shape=`.rect`, fillType=`color`
- **Fill Color:** `#ff733cec` (rgba(115,60,236,1.000))
- **Shape Properties:** size(vec2)=`100.000000,100.000000`
- **Transform:**
  - `location`: `540.000000,540.000000,0.000000`
  - `scale`: `5.400000,5.400000`
- **Effects (2):**
  1. **`lift`** (`com.alightcreative.effects.lift`) (local)
     - `fill` (float): `0.000000`
  2. **`satvib`** (`com.alightcreative.effects.satvib`) (local)
     - `saturation` (float): `-0.330000`
     - `vib` (float): `1.000000`

### Layer 21: `Text: CC 2` (text, id=`102411122`)

- **Time:** `6.333s – 12.650s` (dur `6.317s`, ms `6333–12650`) | fillType=`color`
- **Text:** `"CC 2"` | font=`googlefonts?name=Mirza&weight=400` | size=`18.0` | align=`left` | wrapWidth=`512`
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `945.500000,540.000000,0.000000`
  - `scale`: `2.050781,2.050781`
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

### Layer 22: `Text: CC 3` (text, id=`102411123`)

- **Time:** `12.650s – 18.982s` (dur `6.332s`, ms `12650–18982`) | fillType=`color`
- **Text:** `"CC 3"` | font=`googlefonts?name=Mirza&weight=400` | size=`18.0` | align=`left` | wrapWidth=`512`
- **Layer Shadow:** enabled=`true`, dir=`outside`, color=`None` (), size=none, offset=none
- **Transform:**
  - `location`: `945.500000,540.000000,0.000000`
  - `scale`: `2.050781,2.050781`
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
