"""Aspire with Emma Grede (IShowSpeed episode) -> a17: 'Would Speed show his girlfriend on stream?' (17:18-17:51)
Opens on 'It has to be a relationship where I'm like, this is my actual girl'; the answer (ask her first, fans will be eyeing you) closes it.
Clean style like a14: head tracking + vipfx caption presets, letterbox bars, hook on the top bar,
black flashing 15%, CLEAR CC (tools/xs/clear_cc.py), 30 fps. No fx / sfx / b-roll / ending.
"""
import os
NAME = 'a17'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a17_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 760
GRADE = os.environ.get('A17_GRADE', 'py:clear')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a17_stem.wav', 1030.0, 60.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}


COLORS = {   # colour only, the vipfx preset keeps its own font
    'ACTUAL GIRL': 'red',
    'RELATIONSHIP': 'yellow',
    'ROMANTICALLY': 'red',
    'IT DEPENDS': 'yellow',
    'ASK THE GIRL': 'green',
    'PUBLIC': 'red',
    'EYEING YOU': 'red',
    'MY FANS': 'yellow',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ['THIS IS MY', 'NOT A GIRL', 'OH GUYS', 'I JUST MET', 'LIKE, WOULD', 'LIKE, THAT', 'IT JUST', 'PLUS I', 'THINGS HAPPEN', 'MY FANS', 'AND THEY']
CAP_Y = 1180
CAP_STYLE = dict(preset='vipfx_text', size=76)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text', 'vipfx_text_popup', 'vipfx_text_scale', 'vipfx_text_fade', 'vipfx_text_colorchange', 'vipfx_text_realization', 'vipfx_text_texture', 'vipfx_text_stroke']

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Ravyn Lenae - Love Me Not (Lyrics).mp3',
    start=27.1, rate=1.0, rel_db=-8.5, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900

HOOK = [
    dict(kind='action', at=0.0, dur=26.1, text='WOULD SPEED SHOW HIS', color='white', font='montserrat', anim='fade', size=72, y=215, italic=False),
    dict(kind='action', at=0.0, dur=26.1, text='GIRLFRIEND ON STREAM?', color='yellow', font='montserrat', anim='fade', size=72, y=305, italic=False),
]

SEGS = [
    dict(aud=[(1054.26, 1061.60, 'pin_in', 'pin_out')],   # It has to be a relationship where I'm like, this is my actual girl. Not a girl ... oh guys, look guys, I just met this girl the other day.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=HOOK),
    dict(aud=[(1038.14, 1042.45, 'pin_in', 'pin_out')],   # Emma: And what about like, romantically? Would you share that type of stuff on the stream?
         v=[('sync', 'face', 420, 1.10, None, EM)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(1043.12, 1047.85, 'pin_in', 'pin_out')],   # Mm, it depends. Like, that one, it just generally depends on who.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(1061.92, 1071.30, 'pin_in', 'pin_out')],   # Plus I would ask the girl first, like, hey, things happen when relationships are public, my fans are going to say something, they're going to just be eyeing you.
         v=[(1050.2, 'face', 420, 1.10, 2.07), ('sync', 'face', 420, 1.10, 6.17, SP), (1058.0, 'face', 420, 1.10, None)], enter=[None]*3, float=False, fx=[]),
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
