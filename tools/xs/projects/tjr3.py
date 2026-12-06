"""TJR Vegas vlog -> tjr3: down bad, then a $20K double for the comeback (15:33-16:14).
TJR campaign (Reach): NO logos/watermark, caption must use #TJR. Same edit style as a20-a26.
"""
import os
NAME = 'tjr3'
SRC = 'footage/tjr/vegas1080.mp4'
SRC_STATIC = 'xs/tjr3_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('TJR3_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/tjr/tjr3_stem.wav', 930.0, 55.0)]
WORDS = [('footage/tjr/vegas.words.json', 0.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'20 DUDE,': 'DUDE,'}

COLORS = {
    'RINSE': 'red', 'EVERYTHING': 'red', 'SO FAST': 'yellow', 'DOWN': 'red', 'LOCK IN': 'green', '10K': 'yellow', 'DOUBLE IT': 'red', 'BUS CARD': 'cyan',
    '20K': 'green', 'BACK': 'green', 'JUST LIKE THAT': 'yellow', 'GOODNESS': 'yellow', 'YES': 'green', 'PROCESS': 'cyan', '20 GRAND': 'red', 'WAIT': 'cyan', 'NO': 'red', '30': 'yellow', '11': 'yellow', 'TEN': 'yellow', 'THREE': 'yellow'
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['HOW DID', 'SO WE', 'OKAY, YEAH', 'WE NEED', 'YO, DOUBLE', 'AGAINST', 'AND WE', 'JUST LIKE', 'OH MY', 'THAT WAS', 'I DIDN', 'I WENT', 'OKAY, SO', "WE'RE BACK"]
CAP_Y = 960                    # exact centre of the 3:4 frame (visible 240..1680), centred horizontally
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=78, shine=0.95)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # L3 Color Change + moving Shine (both Lemon Milk), alternating

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
    start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900
Z = 0.92                       # still wider than a13-a19 (1.10), but enough frame height left to centre faces

SEGS = [
    dict(aud=[(933.36, 945.11, 'pin_in', 'pin_out')],   # OPENER: 'Dude, wait, how did we rinse everything so fast?' ... 'We need to lock in.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(949.76, 973.93, 'pin_in', 'pin_out')],   # 'Double it against the bust card' ... '20K, and we're back' ... 'I went in with 20 grand there' ... 'We're back.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=5.0, flicker=0.9,
         text="TJR WAS DOWN BAD|THEN BET {orange:$20,000}"),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
