"""Aspire with Emma Grede (IShowSpeed episode) -> a16: '$250,000 if you find Speed' (4:56-5:17)
Opens on 'I just did a stream ... if a fan finds me, you win $250,000'.
Clean style like a14: head tracking + vipfx caption presets, letterbox bars, hook on the top bar,
black flashing 15%, CLEAR CC (tools/xs/clear_cc.py), 30 fps. No fx / sfx / b-roll / ending.
"""
import os
NAME = 'a16'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a16_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 760
GRADE = os.environ.get('A16_GRADE', 'py:clear')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a16_stem.wav', 280.0, 60.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}


COLORS = {   # colour only, the vipfx preset keeps its own font
    '$250,000': 'green',
    '$250': 'green',
    'FINDS ME': 'yellow',
    'FIND ME': 'yellow',
    'CLUES': 'yellow',
    'ALL MY FANS': 'red',
    'DECIDE': 'yellow',
    'INTERACT': 'green',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ['WHERE LIKE', 'YOU WIN', 'AND I WAS', 'OH NO', 'AND THERE', 'THERE WERE', 'THEY DECIDE', 'AND I INTERACT', 'I JUST INTERACT']
CAP_Y = 1180
CAP_STYLE = dict(preset='vipfx_text', size=76)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text', 'vipfx_text_popup', 'vipfx_text_scale', 'vipfx_text_fade', 'vipfx_text_colorchange', 'vipfx_text_realization', 'vipfx_text_texture', 'vipfx_text_stroke']

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/yung kai - blue (Lyrics).mp3',
    start=30.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900

HOOK = [
    dict(kind='action', at=0.0, dur=19.5, text='WOULD YOU FIND SPEED', color='white', font='montserrat', anim='fade', size=72, y=215, italic=False),
    dict(kind='action', at=0.0, dur=19.5, text='FOR $250,000?', color='yellow', font='montserrat', anim='fade', size=72, y=305, italic=False),
]

SEGS = [
    dict(aud=[(296.26, 303.72, 'pin_in', 'pin_out')],   # I just did a stream with Dr. Squatch recently where if a fan finds me, you win $250,000 and I was giving them clues.
         v=[('sync', 'face', 420, 1.10, 2.41, SP), (300.3, 'face', 420, 1.10, 1.5), ('sync', 'face', 420, 1.10, None, SP)], enter=[None]*3, float=False, fx=HOOK),
    dict(aud=[(304.10, 305.95, 'pin_in', 'pin_out')],   # Emma: Is it still going?  Speed: Oh no, no.
         v=[('sync', 'face', 420, 1.10, 1.0, EM), ('sync', 'face', 420, 1.10, None, SP)], enter=[None]*2, float=False, fx=[]),
    dict(aud=[(311.42, 314.95, 'pin_in', 'pin_out')],   # And there was just fans, there were all my fans just trying to find me.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(291.08, 295.92, 'pin_in', 'pin_out')],   # They decide what I do on my stream, they decide where I go and I interact with them.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(315.32, 316.85, 'pin_in', 'pin_out')],   # I just interact with them so much.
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
