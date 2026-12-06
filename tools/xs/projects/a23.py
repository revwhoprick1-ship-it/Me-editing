"""Aspire (IShowSpeed) -> a23: Speed brought his stream setup on a family trip (6:34-6:52).
Same style as a20: 3:4, centred faces + captions, Color Change + Shine (Lemon Milk), white-bar hook, clearfast, 30 fps.
"""
import os
NAME = 'a23'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a23_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('A23_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a23_stem.wav', 390.0, 30.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {   # colour only (shine runs inside coloured words)
    'DAY': 'green',
    'VERY DISCIPLINED': 'yellow', 'DISCIPLINED': 'yellow', 'A LOT': 'cyan', 'PEOPLE': 'cyan', 'FORGET': 'red', 'STREAMING': 'green',
    'INDUSTRY': 'cyan', 'EVERY DAY': 'green', 'EVERY SINGLE DAY': 'red', 'NO MATTER': 'yellow', 'MOM': 'cyan', 'OVER HERE': 'green',
    'TENNESSEE': 'blue', 'GATLINBURG': 'blue', 'FEW DAYS': 'yellow', 'FAMILY TRIP': 'green', 'SETUP': 'red', 'STILL STREAM': 'yellow',
    'WHERE': 'green', 'OKAY': 'yellow', 'GO': 'green', 'WENT': 'cyan', 'BROUGHT': 'yellow', 'STILL': 'yellow', 'HAVE TO': 'red'
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ["THAT'S WHAT", 'WHEN IT', 'YOU HAVE', 'I WAS STREAMING', 'EVERY SINGLE', 'NO MATTER', 'EVEN WHEN', 'OKAY, WE', 'I WENT', 'FOR A', 'I BROUGHT', 'AND I']
CAP_Y = 960                    # exact centre of the 3:4 frame (visible 240..1680), centred horizontally
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=78, shine=0.95)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # L3 Color Change + moving Shine (both Lemon Milk), alternating

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/TKANDZ - Now Or Never (heavenly audio) Official Audio.mp3',
    start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900
Z = 0.92                       # still wider than a13-a19 (1.10), but enough frame height left to centre faces

SEGS = [
    dict(aud=[(400.24, 411.56, 'pin_in', 'pin_out')],   # OPENER: 'I was streaming every day, every single day, no matter where I was at ... I brought my setup and I still stream.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(394.02, 395.72, 'pin_in', 'pin_out')],   # closer: 'I was very disciplined.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=5.0, flicker=0.9,
         text='{red:SPEED} STREAMED EVEN|ON A {orange:FAMILY TRIP}'),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1500, width=280, opacity=0.95, boost=True),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
