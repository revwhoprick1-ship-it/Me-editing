"""Aspire with Emma Grede (IShowSpeed episode) -> a15: 'What fame took from Speed' (18:04-18:31)
Opens on 'I can't even go to the deli and buy a pack of gum'; ends on 'I genuinely can't go anywhere on this earth'.
Clean style like a14: head tracking + vipfx caption presets, letterbox bars, hook on the top bar,
black flashing 15%, CLEAR CC (tools/xs/clear_cc.py), 30 fps. No fx / sfx / b-roll / ending.
"""
import os
NAME = 'a15'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a15_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 760
GRADE = os.environ.get('A15_GRADE', 'py:clear')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a15_stem.wav', 1070.0, 60.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {"LIKE I CAN'T EVEN": "I CAN'T EVEN"}


COLORS = {   # colour only, the vipfx preset keeps its own font
    'DELI': 'yellow',
    'PACK OF GUM': 'yellow',
    'MALL': 'yellow',
    'RESTAURANT': 'yellow',
    'RELAX': 'red',
    'ONE PERSON': 'red',
    'SPEED': 'yellow',
    'ASKED FOR': 'green',
    'ANYWHERE': 'red',
    'THIS EARTH': 'red',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ["I CAN'T GO", 'AND JUST', 'ALL IT TAKES', "IT'S LIKE", 'BOOM', 'OH MY GOD', 'BUT IT', 'I GENUINELY']
CAP_Y = 1180
CAP_STYLE = dict(preset='vipfx_text', size=76)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text', 'vipfx_text_popup', 'vipfx_text_scale', 'vipfx_text_fade', 'vipfx_text_colorchange', 'vipfx_text_realization', 'vipfx_text_texture', 'vipfx_text_stroke']

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/🌸1nonly🌸 Stay with me - 1nonly - (Stay With Me) (instrumental){Taseen} {Miki Matsubara-}.mp3',
    start=8.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900

HOOK = [
    dict(kind='action', at=0.0, dur=24.3, text='WHAT FAME TOOK AWAY', color='white', font='montserrat', anim='fade', size=72, y=215, italic=False),
    dict(kind='action', at=0.0, dur=24.3, text='FROM SPEED...', color='yellow', font='montserrat', anim='fade', size=72, y=305, italic=False),
]

SEGS = [
    dict(aud=[(1084.50, 1095.50, 'pin_in', 'pin_out')],   # I can't even go to the deli and buy a pack of gum. ... mall ... restaurant with my family and just relax.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=HOOK),
    dict(aud=[(1096.80, 1105.90, 'pin_in', 'pin_out')],   # Everywhere I go... all it takes is one person. Domino effect. Boom boom... Oh my God, speed speed speed.
         v=[('sync', 'face', 420, 1.10, 5.84, SP), ('sync', 1540, 430, 2.0, None)], enter=[None]*2, float=False, fx=[]),
    dict(aud=[(1107.18, 1111.10, 'pin_in', 'pin_out')],   # I mean, this is what I asked for. But it's just like, I genuinely can't go anywhere on this earth.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='letterbox', f0=0, size=420),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1380, width=280, opacity=0.95, boost=True),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
