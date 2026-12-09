"""TJR Vegas vlog -> tjr13 (NEON TASK 20):
"My Top Clipper Made More Than $50,000 Last Month" — Vegas penthouse cash flex + marble bathtub cash rain MV,
edited in deagzzz style to "chess (slowed)" by joyful.

Timeline (v1):
  - Seg 0 (0.00-3.48s): HOOK — TJR "My top clipper made 50 — more than $50,000 last month." (word-1 hook, no dead air)
  - Seg 1 (3.48-4.43s): UNIQUE MOMENT — Freeze-frame Spotlight + Red Ring + Curved Sticker Arrow on the $50,000 cash brick (441.65s)
  - Seg 2 (4.43-11.53s): "Clippers, get f*cking ready, because you guys always post the clips of me throwing money. Well, guess what baby, I'm going to give you a whole lot more." (fans giant $100 stacks)
  - Seg 3 (11.53-12.43s): Crisp visual cash-fan thrust toward lens (417.65-418.55s)
  - Seg 4 (12.43-14.50s): "That alone was an edit in itself." (first 0.25s crisp cash fan, then sharp sync smile)
  - Seg 5 (14.50-17.00s): "So, this could be you. Cue the music video." (clean cut before source fade-to-black)
  - Seg 6 (17.00-19.80s): deagend slow-mo marble bathtub cash rain (471.05s); chess (slowed) +21.3dB beat drop (91.95s) hits on frame 0
"""
NAME = 'tjr13'
SRC = 'footage/tjr/vegas1080.mp4'
SRC_STATIC = 'xs/tjr13_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False            # explicit YuNet-measured cx keyframes per shot (zero drift / cut heads)
GRADE = 'clearnn'              # Neon Task 14 fast neural CLEAR CC
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'freeze spotlight + red ring + curved sticker arrow: freezes on TJR holding the $50,000 cash brick (441.65s), dims room with circular spotlight, pops glowing red ellipse and curved red sticker arrow straight onto the stack'

STEMS = [('footage/tjr/tjr13_stem.wav', 408.0, 43.0)]
WORDS = [('footage/tjr/tjr13.words.json', 0.0)]
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}                    # 100% deagzzz_* JSON text style palettes
LINE_CHARS = 20
MAX_WORDS = 5
BREAK_BEFORE = [
    'MY TOP', 'MORE THAN', 'CLIPPERS', 'BECAUSE YOU',
    'ALWAYS POST', 'THE CLIPS', 'THROWING', 'WELL', "I'M GOING",
    'A WHOLE', 'THAT ALONE', 'AN EDIT', 'SO,', 'CUE THE',
]

CAP_Y = 1040                   # middle of 3:4 frame (user rule: 1000-1060)
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False
CAP_TRACK_GAP = 42
CAP_TRACK_RANGE = (440, 1480)

# ONE song for the whole video: public/music/joyful-chess-slowed.mp3 (150.2s)
# Spectrogram + 10ms RMS onset verified: massive +21.3dB full-spectrum beat drop at 91.950s (after 90.8-91.94s dip).
# Ending Seg 6 starts at t = 17.00s -> start = 91.95 - 17.00 = 74.95s so the drop hits on Seg 6 frame 0!
MUSIC = dict(
    src='public/music/joyful-chess-slowed.mp3',
    start=75.02,               # verified exact drop (91.95s) lands on ending Seg 6 frame 0 (t=16.933s)
    rate=1.0,
    rel_db=-3.5,
    fade_out=0.55,
    boost=dict(seg=6, off=0.0, db=1.5, bass_db=1.0),
)
DUCK = False                   # user rule: song heard the whole video
SFX_NORM = True

G, Y, C, R = '#24FF18', '#FFFF24', '#29FFFD', '#FF1F1F'
Z_FULL = 0.75                  # full-bleed 3:4 (1080*1.3333=1440px, vw=810px, ZERO blur borders)
TOPY = 365
ENTER = [None]                 # zero default clip-entry blur flashes (100% sharp cuts!)

# YuNet-measured camera cx keyframes (verified on vegas1080.mp4):
# Seg 0 (442.16-445.64, 3.48s): TJR holding $50K brick (cx 795->996->1070->880->793->925)
K_SEG0 = [[0.00, 920], [0.59, 950], [1.09, 990], [1.59, 1025], [2.09, 885], [2.84, 810], [3.48, 900]]
# Seg 2 (409.82-416.92, 7.10s): TJR talking & fanning giant $100 stacks (cx 845->1130->920->1100->905->1090->960->1140)
K_SEG2 = [
    [0.00, 845], [0.68, 990], [1.18, 1130], [1.93, 985], [2.43, 920],
    [2.93, 1100], [3.68, 905], [4.43, 920], [5.18, 1090], [5.68, 960],
    [6.43, 1140], [7.10, 1115],
]
# Seg 3 (417.65-418.55, 0.90s): Razor-sharp fanned $100 stack thrust at lens (cx 905->975->1045)
K_SEG3 = [[0.00, 905], [0.45, 975], [0.90, 1045]]
# Seg 4 (420.20-422.02, 1.82s after 0.25s crisp cash fan): TJR smiling "That alone was an edit in itself"
K_SEG4 = [[0.00, 1130], [0.55, 950], [1.05, 835], [1.55, 1070], [1.82, 1130]]
# Seg 5 (445.82-448.24, 2.42s): TJR "So, this could be you. Cue the music video." (cx 985->952->967, zero fade-to-black)
K_SEG5 = [[0.00, 985], [0.68, 955], [1.43, 955], [2.42, 967]]
# Seg 6 (471.05-471.55 slowmo 5.6x = 2.80s): TJR in marble bathtub tossing cash, face 100% clear (cx 765->910)
K_SEG6 = [[0.00, 770], [1.40, 835], [2.80, 905]]

SEGS = [
    # Seg 0 (0.00 - 3.48s): HOOK — "My top clipper made 50 — more than $50,000 last month."
    dict(
        aud=[(442.16, 445.64)], nosnap=True,
        v=[('sync', K_SEG0, 400, Z_FULL, None)],
        float=False, zoom=0.025,
        fx=[],
    ),
    # Seg 1 (3.48 - 4.43s): UNIQUE MOMENT — Freeze-Frame Spotlight + Red Ring + Curved Sticker Arrow on the $50K brick (441.65s, sharp=52!)
    dict(
        aud=[], tail=0.95,
        v=[(441.65, 930, 400, Z_FULL, None, 930)],
        slowmo=30.0, nocaps=True,
        float=False, zoom=0.02,
        fx=[
            dict(kind='whiteflash', at=0.0, dur=0.16),
            dict(kind='spotlight', at=0.04, dur=0.91, x=710, y=920, rx=315, ry=245, dim=0.54, feather=16),
            dict(kind='circle', at=0.08, dur=0.87, okeys=[[0.0, 710, 920], [0.87, 710, 920]], rx=285, ry=215, color=R),
            dict(kind='arrow', at=0.14, dur=0.81, x=670, y=555, size=230, rot=78, color='#ee1b24'),
        ],
    ),
    # Seg 2 (4.43 - 11.53s): "Clippers, get f*cking ready... I'm going to give you a whole lot more."
    dict(
        aud=[(409.82, 416.92)], nosnap=True,
        v=[('sync', K_SEG2, 400, Z_FULL, None)],
        float=False, zoom=0.0,
        fx=[
            # Subtle green flash right as TJR fans out both giant cash stacks at 414.47s (at=4.65s)
            dict(kind='flash', at=4.65, dur=0.30, color=G, intensity=0.26),
        ],
    ),
    # Seg 3 (11.53 - 12.43s): Razor-sharp cash-fan thrust right at camera (417.65-418.55s, sharp=22-35)
    dict(
        aud=[], tail=0.90,
        v=[(417.65, K_SEG3, 380, Z_FULL, None)],
        nocaps=True, float=False, zoom=0.03,
        fx=[],
    ),
    # Seg 4 (12.43 - 14.50s): "That alone was an edit in itself." (0.25s crisp cash fan bridges 419.95-420.20s -> sharp sync smile)
    dict(
        aud=[(419.95, 422.02)], nosnap=True,
        v=[(418.30, 1020, 380, Z_FULL, 0.25, 1020), ('sync', K_SEG4, 380, Z_FULL, None)],
        float=False, zoom=0.0,
        fx=[],
    ),
    # Seg 5 (14.50 - 16.92s): "So, this could be you. Cue the music video." (ends at 448.24s before source fade-to-black!)
    dict(
        aud=[(445.82, 448.24)], nosnap=True,
        v=[('sync', K_SEG5, 380, Z_FULL, None)],
        float=False, zoom=0.02,
        fx=[],
    ),
    # Seg 6 (17.00 - 19.80s): deagend ending on slow-mo bathtub cash rain (471.05-471.55s); chess (slowed) beat drop hits on frame 0!
    dict(
        aud=[], tail=2.80,
        v=[(471.05, K_SEG6, 360, Z_FULL, None)],
        slowmo=5.6, nocaps=True,
        fx=[
            dict(kind='deagend', at=0.0, dur=2.80),
            dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.22, mode='deagend'),
            dict(kind='deagend_text', at=0.0, dur=2.80,
                 src='xs/emoji/money-bag_1f4b0.png',
                 text='*PURE MOTION*',
                 preset='deagzzz_ending_gold_sweep', size=72, y=950, echo=True),
        ],
    ),
]

# Full-length Speed Edits black flash, ZERO white bars
GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.14, freq=4.37, mag=0.75),
]

# 100% new deagzzz_* styles — energetic money/flex rotation
CAP_OVERRIDES = [
    dict(t0=0.00, t1=1.35, preset='deagzzz_white_yellow_accent', track=False),     # "MY TOP CLIPPER MADE 50"
    dict(t0=1.35, t1=3.48, preset='deagzzz_red_stroke_lime', track=False),         # "MORE THAN $50,000 LAST MONTH"
    dict(t0=4.40, t1=5.75, preset='deagzzz_yellow_shine', track=False),            # "CLIPPERS, GET F*CKING READY"
    dict(t0=5.75, t1=8.70, preset='deagzzz_white_yellow_accent', track=False),     # "BECAUSE YOU GUYS ALWAYS POST THE CLIPS OF ME THROWING MONEY"
    dict(t0=8.70, t1=9.95, preset='deagzzz_cyan_italic', track=False),             # "WELL, GUESS WHAT, BABY"
    dict(t0=9.95, t1=11.53, preset='deagzzz_pink_italic', track=False),            # "I'M GOING TO GIVE YOU A WHOLE LOT MORE"
    dict(t0=12.43, t1=14.50, preset='deagzzz_yellow_shine', track=False),          # "THAT ALONE WAS AN EDIT IN ITSELF"
    dict(t0=14.50, t1=15.90, preset='deagzzz_white_yellow_accent', track=False),   # "SO, THIS COULD BE YOU"
    dict(t0=15.90, t1=16.92, preset='deagzzz_cyan_italic', track=False),           # "CUE THE MUSIC VIDEO"
]

# Purposeful SFX from public/xs/sfx/mi/ only
MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src=MI + 'camera_shutter.mp3', seg=1, off=0.00, len=0.45, vol=0.38),      # freeze spotlight on $50K brick
    dict(src=MI + 'pop_bubble.mp3', seg=1, off=0.10, len=0.35, vol=0.30),          # red ring + curved sticker arrow pop
    dict(src=MI + 'ding.mp3', seg=2, off=4.65, len=0.45, vol=0.22),                # cash stacks fan open
    dict(src=MI + 'camera_flash.mp3', seg=6, off=0.00, len=0.45, vol=0.32),        # deagend slow-mo bathtub drop
]
AUTO_FX = False
AUTO_SFX = False
