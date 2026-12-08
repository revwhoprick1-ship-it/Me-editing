"""DeagzGaming SUSSY edit -> gm2 (v4, Claude): Caedrel "F*ck me in the ass, please!" then faceplants into a wall.
Clean deagzz style: split screen, B&W freeze on the line + karma freeze, 2 SFX, no emoji pops, funk-sigilo, normal deagend with 🤣.
Timeline 11.97 s, funk drop 36.88 s on the ending (9.17 s).
"""
NAME = 'gm2'
SRC = 'footage/gaming/faceplant.mp4'
SRC_STATIC = 'xs/gm2_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: NO colour grade (user rule); 'null' = pass-through filter
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'karma freeze: B&W freeze + zoom on his face right after the line, then the wall faceplant frozen in B&W under the facecam (*INSTANT KARMA*)'

STEMS = [('footage/gaming/faceplant_stem.wav', 0.0, 11.46)]
WORDS = [('footage/gaming/faceplant.words.json', 0.0)]
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}                    # 100% deagzzz_* JSON text styles
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = [
    'F*CK ME', 'IN THE', "I'M DOWN", 'IS THAT',
]

CAP_Y = 930                    # centered right across the 50/50 white divider seam (y=960)
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

# deagzz-style funk song. Beat drop 36.88s lands on the ending's first frame (9.17s).
MUSIC = dict(
    src='public/music/funk-sigilo.mp3',
    start=27.71,
    rate=1.0,
    rel_db=-3.5,
    fade_out=0.40,
    boost=dict(seg=6, off=0.0, db=1.5, bass_db=1.0),
)
DUCK = False
SFX_NORM = True

Y, C, R = '#FFFF24', '#29FFFD', '#FF1F1F'
Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74              # full-bleed 3:4 facecam strictly inside measured box [0..602]x[414..819]
ENTER = [None]                 # sharp cuts, zero blur flashes

# Measured pixel crop boxes from faceplant.mp4 (2560x1440):
# Facecam box = [0..602] x [414..819] -> inset [2..594] x [416..812] (592x396 = 3:2)
# Wall-slam gameplay box = [610..2350] x [40..1200] (1740x1160 = 3:2, zero facecam duplicate, purple head + wall sparks)
# Crawling gameplay box = [610..2350] x [280..1440] (1740x1160 = 3:2, crawling cat centered in vault)
SPLIT_SLAM = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=610, y0=40, x1=2350, y1=1200, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)
SPLIT_FREEZE_KARMA = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.06, push=0.16, bw=False),
    bot=dict(x0=610, y0=40, x1=2350, y1=1200, zoom=1.02, push=0.02, bw=True),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)
SPLIT_CRAWL = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=610, y0=280, x1=2350, y1=1440, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)

E = 'xs/emoji/'

SEGS = [
    # Seg 0 (0.00-1.42s): HOOK split — "WHAT DID BRO SAY" + "F*ck me in the ass, please!"
    dict(
        aud=[(2.90, 4.32)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_SLAM, float=False, zoom=0.0,
        fx=[
            dict(kind='title', at=0.0, dur=1.42, text='WHAT DID BRO SAY',
                 src=E + '1f480.png', preset='deagzzz_yellow_shine', size=48, y=264),
        ],
    ),
    # Seg 1 (1.42-3.42s): UNIQUE pt 1 — B&W freeze + slow zoom on his face, vine boom, *WAIT A SECOND*
    dict(
        aud=[], tail=2.00,
        v=[(4.10, 265, 615, Z_FULL_CAM, None, 265)],
        slowmo=60.0, bw=True, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='crashzoom', at=0.0, dur=2.00, fromScale=1.0, toScale=1.16, intensity=0.8),
            dict(kind='action', at=0.0, dur=2.00, text='*WAIT A SECOND*',
                 preset='deagzzz_checking_orange_type', size=68, y=1000),
        ],
    ),
    # Seg 2 (3.42-4.22s): split — he flies head first into the wall (bonk)
    dict(
        aud=[], tail=0.80,
        v=[(3.75, 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_SLAM, nocaps=True, float=False, zoom=0.0, fx=[],
    ),
    # Seg 3 (4.22-5.82s): UNIQUE pt 2 — wall splat frozen B&W under the live facecam, *INSTANT KARMA*
    dict(
        aud=[], tail=1.60,
        v=[(4.10, 1280, 720, Z_FULL_GAME, None, 1280)],
        split=SPLIT_FREEZE_KARMA, slowmo=60.0, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='action', at=0.0, dur=1.60, text='*INSTANT KARMA*',
                 preset='deagzzz_red_stroke_lime', size=68, y=930),
        ],
    ),
    # Seg 4 (5.82-7.12s): facecam — head down, quiet
    dict(
        aud=[(4.85, 6.15)], nosnap=True,
        v=[('sync', 265, 615, Z_FULL_CAM, None)],
        float=False, zoom=0.0, fx=[],
    ),
    # Seg 5 (7.12-9.17s): split — "I'm down in the vault!" -> "Is that you?"
    dict(
        aud=[(7.25, 8.25), (9.15, 10.20)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_CRAWL, float=False, zoom=0.0, fx=[],
    ),
    # Seg 6 (9.17-11.97s): deagend ending on his face, funk drop on frame 0
    dict(
        aud=[], tail=2.80,
        v=[(4.10, 265, 615, Z_FULL_CAM, None, 265)],
        slowmo=60.0, nocaps=True,
        fx=[
            dict(kind='deagend', at=0.0, dur=2.80),
            dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.22, mode='deagend'),
            dict(kind='deagend_text', at=0.0, dur=2.80, src=E + '1f923.png',
                 text='*CHAT HEARD EVERYTHING*', preset='deagzzz_ending_gold_sweep', size=64, y=1250, echo=True),
        ],
    ),
]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=MI + 'vine_boom.mp3', seg=1, off=0.02, ss=0.06, len=1.00, vol=0.42),   # freeze on the line
    dict(src=VP + 'bonk.mp3', seg=2, off=0.33, ss=0.10, len=0.45, vol=0.50),        # head hits the wall
    dict(src=MI + 'camera_flash.mp3', seg=6, off=0.00, len=0.45, vol=0.24),         # deagend ending
]
AUTO_FX = False
AUTO_SFX = False
