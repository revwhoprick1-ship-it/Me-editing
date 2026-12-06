"""TJR Vegas vlog -> tjr1: people refuse TJR's free $500 (10:54-11:20).
TJR campaign (Reach): NO logos/watermark, caption must use #TJR. Same edit style as a20-a26.
"""
import os
NAME = 'tjr1'
SRC = 'footage/tjr/vegas1080.mp4'
SRC_STATIC = 'xs/tjr1_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('TJR1_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/tjr/tjr1_stem.wav', 640.0, 50.0)]
WORDS = [('footage/tjr/vegas.words.json', 0.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {"THERE'S NO CASH": "THERE'S NO CATCH"}

COLORS = {
    'FREE MONEY': 'green', 'FREE $500': 'green', '$500': 'green', 'MONEY': 'green', 'WOW': 'yellow', 'BRO': 'cyan', 'CATCH': 'red', 'NOTHING': 'red',
    'LITERALLY': 'cyan', 'TAKE IT': 'yellow', 'HANDS': 'yellow', 'RIGHT NOW': 'yellow', 'UNBELIEVABLE': 'red', 'INSANE': 'red', 'SAID NO': 'red', 'YES': 'green', 'MORE PEOPLE': 'cyan', 'WANT': 'cyan'
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ["IT'S LITERALLY", 'YO, BRO', 'YOU DON', "THERE'S NO", 'YOU CAN', 'OUT OF', 'THAT IS', 'MORE PEOPLE', 'THAN']
CAP_Y = 960                    # exact centre of the 3:4 frame (visible 240..1680), centred horizontally
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=78, shine=0.95)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # L3 Color Change + moving Shine (both Lemon Milk), alternating

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Get Out (Trap Remix) [7L9pNg5BYHA].mp3',
    start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900
Z = 0.92                       # still wider than a13-a19 (1.10), but enough frame height left to centre faces

SEGS = [
    dict(aud=[(653.88, 666.58, 'pin_in', 'pin_out')],   # OPENER: 'It's free money. It's literally a free $500.' ... 'That is unbelievable.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(675.62, 680.34, 'pin_in', 'pin_out')],   # 'Yo, this is insane. More people have said no than yes.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=5.0, flicker=0.9,
         text="PEOPLE REFUSED|TJR'S {orange:FREE $500}"),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
