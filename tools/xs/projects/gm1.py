"""DeagzGaming SUSSY edit -> gm1 (v4, Claude): "Come in my bubble" -> "CUM in my bubble".
Clean deagzz style: split screen, ONE swap gag + one vine boom, no emoji pops, chess song, normal deagend.
Timeline 12.45 s: hook 0-1.25 | freeze swap 1.25-3.15 | split lines 3.15-9.65 | deagend 9.65-12.45 (chess drop 91.95 s).
"""
NAME = 'gm1'
SRC = 'footage/gaming/bubble.mp4'
SRC_STATIC = 'xs/gm1_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: NO colour grade (user rule); 'null' = pass-through filter
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'COME->CUM swap: on the freeze, his subtitle COME IN MY BUBBLE glitches once into a red CUM + crash zoom + vine boom'

STEMS = [('footage/gaming/bubble_stem.wav', 0.0, 32.35)]
WORDS = [('footage/gaming/bubble.words.json', 0.0)]
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}                    # 100% deagzzz_* JSON text styles
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = [
    'COME IN', "I'M GETTING", 'NICE,', 'I HAVE', 'INSIDE,', "HE'S INSIDE",
    'COME HERE', 'ON TOP',
]

CAP_Y = 930                    # centered right across the 50/50 white divider seam (y=960)
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

# deagzz-style song (user: chess or similar). Beat drop 91.95s lands on the ending's first frame (9.65s).
MUSIC = dict(
    src='public/music/joyful-chess-slowed.mp3',
    start=82.30,
    rate=1.0,
    rel_db=-3.5,
    fade_out=0.40,
    boost=dict(seg=6, off=0.0, db=1.5, bass_db=1.0),
)
DUCK = False
SFX_NORM = True

Y, C, R, PK = '#FFFF24', '#29FFFD', '#FF1F1F', '#FF28C8'
Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74              # full-bleed 3:4 facecam strictly inside measured box [0..602]x[414..819]
ENTER = [None]                 # sharp cuts, zero blur flashes

# Measured pixel crop boxes from bubble.mp4 (2560x1440):
# Facecam box = [0..602] x [414..819] -> inset [2..594] x [416..812] (592x396 = 3:2)
# Gameplay box = [610..2290] x [120..1240] (1680x1120 = 3:2, zero facecam duplicate)
SPLIT_STD = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=610, y0=120, x1=2290, y1=1240, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)
SPLIT_PUNCH = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.06, push=0.14),
    bot=dict(x0=610, y0=120, x1=2290, y1=1240, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)

E = 'xs/emoji/'

SEGS = [
    # Seg 0 (0.00-1.25s): HOOK split — "WHAT DID BRO JUST SAY" + "Come in my bubble, come in my bubble."
    dict(
        aud=[(7.28, 8.53)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[
            dict(kind='title', at=0.0, dur=1.25, text='WHAT DID BRO JUST SAY',
                 src=E + '1f480.png', preset='deagzzz_yellow_shine', size=48, y=264),
        ],
    ),
    # Seg 1 (1.25-3.15s): UNIQUE — facecam freeze, COME -> CUM swap once, crash zoom, vine boom
    dict(
        aud=[], tail=1.90,
        v=[(8.20, 265, 615, Z_FULL_CAM, None, 265)],
        slowmo=60.0, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='textswap', at=0.00, dur=1.88, swapAt=0.30,
                 before='COME IN MY BUBBLE', after='CUM', afterTail='IN MY BUBBLE',
                 beforePreset='deagzzz_white_yellow_accent', afterPreset='deagzzz_aura_crimson_bevel',
                 preset='deagzzz_yellow_shine', size=72, y=1040, shake=0.8),
            dict(kind='crashzoom', at=0.30, dur=1.58, fromScale=1.0, toScale=1.18, intensity=0.8),
            dict(kind='glitch', at=0.26, dur=0.12),
        ],
    ),
    # Seg 2 (3.15-5.05s): split — "I'm getting shot. Come in my bubble."
    dict(
        aud=[(8.72, 10.62)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0, fx=[],
    ),
    # Seg 3 (5.05-5.85s): split — "Nice, I have one more bubble."
    dict(
        aud=[(10.88, 11.68)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0, fx=[],
    ),
    # Seg 4 (5.85-7.95s): split — "Inside, inside. He's inside, come here. Inside, inside."
    dict(
        aud=[(15.02, 17.12)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_PUNCH, float=False, zoom=0.0, fx=[],
    ),
    # Seg 5 (7.95-9.65s): split — "On top, on top!"
    dict(
        aud=[(29.08, 30.78)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0, fx=[],
    ),
    # Seg 6 (9.65-12.45s): deagend ending on his face, chess beat drop on frame 0
    dict(
        aud=[], tail=2.80,
        v=[(31.90, 165, 615, Z_FULL_CAM, None, 165)],
        slowmo=60.0, nocaps=True,
        fx=[
            dict(kind='deagend', at=0.0, dur=2.80),
            dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.22, mode='deagend'),
            dict(kind='deagend_text', at=0.0, dur=2.80, src=E + '1f62d.png',
                 text='*NO CONTEXT*', preset='deagzzz_ending_gold_sweep', size=72, y=1250, echo=True),
        ],
    ),
]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
]

CAP_OVERRIDES = [
    dict(t0=0.00, t1=0.62, preset='deagzzz_white_yellow_accent', track=False),
    dict(t0=0.62, t1=1.25, preset='deagzzz_red_stroke_lime', track=False),
    dict(t0=3.15, t1=4.20, preset='deagzzz_white_yellow_accent', track=False),
    dict(t0=5.05, t1=5.85, preset='deagzzz_cyan_italic', track=False),
    dict(t0=5.85, t1=6.90, preset='deagzzz_yellow_shine', track=False),
    dict(t0=6.90, t1=7.95, preset='deagzzz_red_stroke_lime', track=False),
    dict(t0=7.95, t1=9.65, preset='deagzzz_pink_italic', track=False),
]

MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src=MI + 'vine_boom.mp3', seg=1, off=0.28, ss=0.06, len=1.05, vol=0.42),   # the COME -> CUM swap
    dict(src=MI + 'camera_flash.mp3', seg=6, off=0.00, len=0.45, vol=0.24),         # deagend ending
]
AUTO_FX = False
AUTO_SFX = False
