"""Aspire (IShowSpeed) -> a22: the moment Speed realised he was famous (8:31-9:07).
Same style as a20: 3:4, centred faces + captions, Color Change + Shine (Lemon Milk), white-bar hook, clearfast, 30 fps.
"""
import os
NAME = 'a22'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a22_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('A22_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a22_stem.wav', 505.0, 50.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {'REMEMBER': 'I REMEMBER', 'HUNDRED THOUSANDS': 'HUNDRED THOUSANDS'}

COLORS = {   # colour only (shine runs inside coloured words)
    'BACK': 'cyan', 'YO': 'red', 'ME': 'green',
    'AROUND 19': 'yellow', '19': 'yellow', 'REMEMBER': 'cyan', 'COUNTRIES': 'green', 'EUROPE': 'blue',
    'REALLY': 'cyan', 'IMPACTING': 'yellow', 'PEOPLE': 'green', 'PULLING CROWDS': 'red', 'BIG FAN': 'yellow', 'SPEED': 'red',
    'THOUSANDS': 'yellow', 'HUNDRED THOUSANDS': 'red', 'OUTSIDE': 'green', 'STREAMING': 'cyan', 'WHOA': 'yellow', 'SOMETHING HERE': 'green',
    'MAYBE': 'cyan', 'SAY': 'green', 'TRAVELING': 'green', 'COMING UP': 'cyan', 'WHILE': 'cyan'
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['WHEN I', 'BACK WHEN', 'I WENT', "AND I'M", "I'M PULLING", "THERE'S PEOPLE", 'LIKE SPEED', "AND IT'S", 'HUNDRED', 'OUTSIDE', 'WHILE', "I'M LIKE", 'LIKE I HAVE']
CAP_Y = 960                    # exact centre of the 3:4 frame (visible 240..1680), centred horizontally
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=78, shine=0.95)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # L3 Color Change + moving Shine (both Lemon Milk), alternating

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/SEMPERO (Ultra Slowed) - QMIIR.mp3',
    start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900
Z = 0.92                       # still wider than a13-a19 (1.10), but enough frame height left to centre faces

SEGS = [
    dict(aud=[(541.56, 544.30, 'pin_in', 'pin_out')],   # OPENER: 'Thousands, hundred thousands of people outside while I'm streaming.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(531.86, 541.06, 'pin_in', 'pin_out')],   # 'I remember traveling to countries back when I was 19 ... Speed, I'm a big fan.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(544.30, 547.34, 'pin_in', 'pin_out')],   # 'I'm like, whoa, like I have something here.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=5.0, flicker=0.9,
         text='WHEN {red:SPEED} REALIZED|HE WAS {orange:FAMOUS}'),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1500, width=280, opacity=0.95, boost=True),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
