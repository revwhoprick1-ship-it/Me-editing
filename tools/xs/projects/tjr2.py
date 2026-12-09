"""TJR Vegas vlog -> tjr2: one hand away from winning a fan a car (21:10 + 23:58-24:31).
TJR campaign (Reach): NO logos/watermark, caption must use #TJR. Same edit style as a20-a26.
"""
import os
NAME = 'tjr2'
SRC = 'footage/tjr/vegas1080.mp4'
SRC_STATIC = 'xs/tjr2_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('TJR2_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/tjr/tjr2_stem.wav', 1265.0, 210.0)]
WORDS = [('footage/tjr/vegas.words.json', 0.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'$15 ,000': '$15,000', '$8 ,000': '$8,000', '$50 ,000': '$50,000', ",000 LET'S": "LET'S"}

COLORS = {
    '$15,000': 'yellow', '$8,000': 'yellow', 'CAR': 'red', 'SOMEONE': 'cyan', 'ONE HAND': 'red', 'PAINT IT': 'green', 'BEAT IT': 'red', 'DUB': 'green',
    'EXCITED': 'yellow', 'COLLEGE DROPOUT': 'cyan', 'MATH': 'yellow', 'BRAIN': 'yellow', 'COMPLETED': 'green', '$50,000': 'green', 'DOUBLED': 'red', 'MINUTES': 'cyan', '45': 'yellow', 'LITERALLY': 'cyan', 'AWAY': 'cyan', 'TRY': 'green'
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['FROM GETTING', "LET'S JUST", 'ONE HAND', 'THIS IS', 'I SHOULD', 'I WAS', 'SORRY', 'TRYING', 'WE JUST', 'WE LITERALLY', 'AND MORE', 'HOW LONG', '30 SOMETHING']
CAP_Y = 960                    # exact centre of the 3:4 frame (visible 240..1680), centred horizontally
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=78, shine=0.95)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # L3 Color Change + moving Shine (both Lemon Milk), alternating

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/X-COOL 2! (Official Visualizer).mp3',
    start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900
Z = 0.92                       # still wider than a13-a19 (1.10), but enough frame height left to centre faces

SEGS = [
    dict(aud=[(1270.27, 1273.87, 'pin_in', 'pin_out')],   # OPENER: 'I'm $15,000 away from getting someone a car.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(1438.58, 1471.03, 'pin_in', 'pin_out')],   # 'Let's just try and do it in one hand ... we just took $50,000 and more than doubled it ... 45 minutes'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=5.0, flicker=0.9,
         text="TJR NEEDED ONE HAND|TO WIN A FAN A {orange:CAR}"),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
