"""Aspire (IShowSpeed) -> a21: Speed's 3 boxes before any brand deal (35:58-36:25).
Same style as a20: 3:4, centred faces + captions, Color Change + Shine (Lemon Milk), white-bar hook, clearfast, 30 fps.
"""
import os
NAME = 'a21'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a21_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('A21_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a21_stem.wav', 2150.0, 45.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {   # colour only (shine runs inside coloured words)
    'DO': 'green', 'AM': 'cyan', 'FITS': 'green', 'IS': 'cyan', 'IT': 'red',
    'THREE BOXES': 'yellow', 'BOXES': 'yellow', 'ALWAYS': 'cyan', 'LOVE YOU': 'red', 'NOW': 'green',
    'FIRST': 'green', 'WHO I AM': 'cyan', 'SECOND': 'green', 'MOST IMPORTANT': 'red', 'FANS': 'cyan', 'LOVE IT': 'red',
    'FORCE': 'red', 'RIGHT THROUGH': 'yellow', 'FAKE': 'red', 'THIRD': 'green', 'SUSTAINABLE': 'yellow', 'LONG LASTING': 'cyan',
    'GIVE IT A GO': 'green', 'KNOW': 'cyan', 'SO SMART': 'yellow', 'GIVE': 'green', 'THESE': 'yellow'
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['AND THAT', 'I LOVE', 'GIVE ME', 'OKAY, THE', 'IS IT', 'THE SECOND', 'MOST IMPORTANT', 'WOULD MY', 'BECAUSE YOU', 'YOUR FANS', 'THIS IS', 'THE THIRD', 'IS IT LONG', 'AND IF', 'THEN I', 'SO SMART']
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
    dict(aud=[(2158.59, 2185.18, 'pin_in', 'pin_out')],   # 'I kind of check out three boxes...' -> Emma 'So smart.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=5.0, flicker=0.9,
         text="{red:SPEED}'S {orange:3 RULES}|BEFORE ANY {blue:DEAL}"),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1500, width=280, opacity=0.95, boost=True),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
