"""Aspire (IShowSpeed) -> a26: Speed runs a whole 2-hour stream in his head (12:06-12:28).
Same style as a20-a23.
"""
import os
NAME = 'a26'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a26_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('A26_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a26_stem.wav', 720.0, 35.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {
    'MY BRAIN': 'red', 'BRAIN': 'red', 'NOBODY': 'yellow', 'SO GOOD': 'green', 'LONG TIME': 'cyan', 'UNDERSTAND': 'cyan', 'NOBODY ELSE': 'yellow',
    'ITINERARY': 'green', 'SCRIPT': 'cyan', 'VISUALIZE': 'yellow', 'TWO HOUR STREAM': 'red', 'REPS': 'green', 'LITERALLY': 'cyan', 'WHOLE STREAM': 'red',
    'IN MY HEAD': 'yellow', 'READING LINES': 'green', 'OKAY': 'cyan', 'LISTEN': 'green', 'OBVIOUSLY': 'cyan', 'DONE IT': 'green', 'THIS': 'yellow'
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['LIKE, LISTEN', 'OBVIOUSLY', "I'VE BEEN", 'I JUST', 'AND THEN', 'I CAN LOOK', 'A SCRIPT', 'AND VISUALIZE', 'BECAUSE', 'I HAVE SO', 'I CAN LITERALLY', 'AS I\'M', 'LIKE, OKAY']
CAP_Y = 960                    # exact centre of the 3:4 frame (visible 240..1680), centred horizontally
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=78, shine=0.95)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # L3 Color Change + moving Shine (both Lemon Milk), alternating

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Ogryzek - AURA (PHONK).mp3',
    start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900
Z = 0.92                       # still wider than a13-a19 (1.10), but enough frame height left to centre faces

SEGS = [
    dict(aud=[(726.04, 748.4, 'pin_in', 'pin_out')],   # OPENER: 'Like, listen, me, my brain, can't nobody, obviously I'm so good ... I'm gonna do this.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=5.0, flicker=0.9,
         text="{red:SPEED} PLANS A 2-HOUR|STREAM IN HIS {orange:HEAD}"),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1500, width=280, opacity=0.95, boost=True),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
