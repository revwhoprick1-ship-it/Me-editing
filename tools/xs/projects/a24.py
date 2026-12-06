"""Aspire (IShowSpeed) -> a24: 200M followers, he can't slow down (30:06-30:22).
Same style as a20-a23.
"""
import os
NAME = 'a24'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a24_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('A24_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a24_stem.wav', 1800.0, 30.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {
    '200 MILLION': 'red', 'FOLLOWERS': 'yellow', 'MAINTAIN': 'cyan', 'GROW': 'green', "CAN'T": 'red', 'SLOW DOWN': 'yellow', 'SLOW': 'yellow', 'DOWN': 'yellow',
    'PERSONAL': 'cyan', 'THING': 'cyan', 'GUESS': 'green', 'HAPPENS': 'green', 'WHOLE BUSINESS': 'red', 'SLOWS DOWN': 'yellow', 'KNOW': 'cyan', 'EVEN': 'green', 'OVER': 'cyan'
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['AND I HAVE', 'I HAVE TO EVEN', 'YOU KNOW', 'THAT\'S A', 'BUT IF', 'GUESS', 'THE WHOLE']
CAP_Y = 960                    # exact centre of the 3:4 frame (visible 240..1680), centred horizontally
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=78, shine=0.95)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # L3 Color Change + moving Shine (both Lemon Milk), alternating

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Brevis Sa Ha Ha - Brazilian Phonk - TikTok Remix (slowed reverbed)LOFI SONGSO.mp3',
    start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900
Z = 0.92                       # still wider than a13-a19 (1.10), but enough frame height left to centre faces

SEGS = [
    dict(aud=[(1806.28, 1812.26, 'pin_in', 'pin_out')],   # OPENER: 'I got over 200 million followers and I have to maintain it. I have to even grow.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(1812.84, 1822.0, 'pin_in', 'pin_out')],   # 'You know, I can't, I can't slow down ... The whole business slows down.'
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=5.0, flicker=0.9,
         text="WHAT HAPPENS IF|{red:SPEED} {orange:SLOWS DOWN}?"),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1500, width=280, opacity=0.95, boost=True),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
