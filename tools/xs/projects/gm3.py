"""DeagzGaming -> gm3 (Claude): Caedrel tries to lift Thor's hammer ("You're not yet worthy!").
Two POVs of the same moment: thor.mp4 (Caedrel) + marvel.mp4 (friend). marvel_t = thor_t + 4.94 (audio cross-correlation).
Audio = thor stem the whole time; the picture SWITCHES between both POVs on every "Huts!" / "come on".
Near-lift lightning -> freeze + "ahhh almost almost" meme SFX -> "no no no" -> deagend.
"""
NAME = 'gm3'
SRC = 'footage/gaming/thor.mp4'
SRC_STATIC = 'xs/gm3_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: no colour grade
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'switch switch: the split screen flips between Caedrel\'s POV and his friend\'s POV on every "Huts!" and "come on", then the near-lift freezes with the "ahhh almost almost" meme'

M = 'footage/gaming/marvel.mp4'
OFF = 4.94                      # marvel_t = thor_t + OFF
STEMS = [('footage/gaming/thor_stem.wav', 0.0, 45.0)]
WORDS = [('footage/gaming/thor_merged.words.json', 0.0)]
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {'US': 'HUTS!'}
COLORS = {}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ["YOU'RE NOT", 'IT HAS', 'HEY,', 'DO IT', 'COME ON', "I CAN'T", 'ALMOST']

CAP_Y = 930
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

# chess (deagzz-style). Beat drop 91.95 s lands on the ending's first frame (18.60 s).
MUSIC = dict(
    src='public/music/joyful-chess-slowed.mp3',
    start=73.35,
    rate=1.0,
    rel_db=-3.5,
    fade_out=0.40,
    boost=dict(seg=13, off=0.0, db=1.5, bass_db=1.0),
)
DUCK = False
SFX_NORM = True

Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74              # full-bleed thor facecam inside [0..602]x[414..819]
ENTER = [None]

# thor.mp4: facecam [0..602]x[414..819]; gameplay right of it, Caedrel's character ~ (1360, 710)
SPLIT_T = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=560, y0=120, x1=2400, y1=1347, cx=1380, cy=720, zoom=1.0, push=0.02),
    ratio=0.50, bar=10, barColor='#ffffff',
)
# marvel.mp4: small facecam [0..350]x[0..390]; burned-in subtitles near y 1380, so crop stays above 1350
SPLIT_M = dict(
    top=dict(x0=2, y0=2, x1=346, y1=386, cy=160, zoom=1.0, push=0.03),
    bot=dict(x0=420, y0=150, x1=2220, y1=1350, zoom=1.0, push=0.02),
    ratio=0.50, bar=10, barColor='#ffffff',
)

E = 'xs/emoji/'


def T(a, b, fx=None, **kw):     # thor POV split (Caedrel)
    return dict(aud=[(a, b)], nosnap=True, v=[('sync', 1280, 720, Z_FULL_GAME, None)],
                split=SPLIT_T, float=False, zoom=0.0, fx=fx or [], **kw)


def MV(a, b, fx=None, **kw):    # friend's POV split, same moment, same (thor) audio
    return dict(aud=[(a, b)], nosnap=True, src=M, v=[(a + OFF, 1280, 720, Z_FULL_GAME, b - a)],
                split=SPLIT_M, float=False, zoom=0.0, fx=fx or [], **kw)


SEGS = [
    # 0 (0.00-4.30) HOOK: "Pick it up." / game: "You're not yet worthy!" / "It has called me a random!"
    T(3.00, 7.30, fx=[
        dict(kind='title', at=0.0, dur=4.30, text='HE REALLY THOUGHT HE WAS WORTHY',
             src=E + '1f480.png', preset='deagzzz_yellow_shine', size=44, y=264),
    ]),
    # 1 (4.30-6.90) SWITCH -> friend's POV: "Hey, watch this, watch this. Do it."
    MV(7.55, 10.15),
    # 2-4 "Huts!" x3 — switch POV on every one
    T(11.80, 12.45),
    MV(13.05, 13.70),
    T(15.20, 15.85),
    # 5-8 "Come on, come on, come on..." — switch switch
    MV(16.35, 16.80),
    T(16.80, 17.25),
    MV(17.25, 17.70),
    T(17.70, 18.15),
    # 9 "Ah! ... I can't do it, I can't do it"
    T(21.20, 24.25),
    # 10 lightning build-up ("faster...")
    T(35.40, 36.20),
    # 11 FREEZE on the near-lift + "ahhh almost almost"
    dict(aud=[], tail=3.00, v=[(36.20, 1280, 720, Z_FULL_GAME, None, 1280)],
         split=SPLIT_T, slowmo=60.0, nocaps=True, float=False, zoom=0.0,
         fx=[dict(kind='crashzoom', at=0.0, dur=3.00, fromScale=1.0, toScale=1.10, intensity=0.6)]),
    # 12 "No, no, no... no."
    T(37.10, 38.20),
    # 13 (18.60-21.40) deagend on Caedrel's face, chess drop on frame 0
    dict(aud=[], tail=2.80, v=[(38.40, 265, 615, Z_FULL_CAM, None, 265)], slowmo=60.0, nocaps=True,
         fx=[
             dict(kind='deagend', at=0.0, dur=2.80),
             dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.22, mode='deagend'),
             dict(kind='deagend_text', at=0.0, dur=2.80, src=E + '1f62d.png',
                  text='*NOT YET WORTHY*', preset='deagzzz_ending_gold_sweep', size=68, y=1250, echo=True),
         ]),
]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
]

MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src='public/xs/sfx/meme/ahhh-almost-almost.mp3', seg=11, off=0.00, len=3.00, vol=0.70),  # the near-lift
    dict(src=MI + 'camera_flash.mp3', seg=13, off=0.00, len=0.45, vol=0.24),                       # deagend
]
AUTO_FX = False
AUTO_SFX = False
