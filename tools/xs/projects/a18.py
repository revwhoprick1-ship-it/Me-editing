"""Aspire with Emma Grede (IShowSpeed episode) -> a18: 'Why you've never seen Speed's mom on stream' (16:43-17:17)
Opens on 'My mom has never been on stream'; answer: he keeps his family private.
Clean style like a14: head tracking + vipfx caption presets, letterbox bars, hook on the top bar,
black flashing 15%, CLEAR CC (tools/xs/clear_cc.py), 30 fps. No fx / sfx / b-roll / ending.
"""
import os
NAME = 'a18'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a18_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 760
GRADE = os.environ.get('A18_GRADE', 'py:clear')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a18_stem.wav', 995.0, 60.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}


COLORS = {   # colour only, the vipfx preset keeps its own font
    'MY MOM': 'red',
    'NEVER': 'red',
    'EVERYTHING': 'yellow',
    'PRIVATE': 'green',
    'MY FAMILY': 'yellow',
    'LITTLE SISTERS': 'yellow',
    'INTRODUCED': 'red',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ['BECAUSE MY', 'WELL, MY', 'ESPECIALLY', 'WELL, I', 'BUT MOST', 'MY STREAM', 'HAS NEVER', 'I NEVER', 'THEY MAY', 'SHE MAY', 'BUT I']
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
    dict(kind='action', at=0.0, dur=23.6, text="WHY YOU'VE NEVER SEEN", color='white', font='montserrat', anim='fade', size=72, y=215, italic=False),
    dict(kind='action', at=0.0, dur=23.6, text="SPEED'S MOM ON STREAM", color='yellow', font='montserrat', anim='fade', size=72, y=305, italic=False),
]

SEGS = [
    dict(aud=[(1031.38, 1032.95, 'pin_in', 'pin_out')],   # My mom has never been on stream.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=HOOK),
    dict(aud=[(1003.76, 1008.10, 'pin_in', 'pin_out')],   # It's kind of hard because my fans literally know everything about me.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(1017.56, 1030.95, 'pin_in', 'pin_out')],   # Well, my family, I keep my family private, especially my family. ... my stream has never really met my little sisters ... never really introduced them. They may be popped up.
         v=[('sync', 1140, 470, 2.0, 2.75), ('sync', 'face', 420, 1.10, None, SP)], enter=[None]*2, float=False, fx=[]),
    dict(aud=[(1033.36, 1037.35, 'pin_in', 'pin_out')],   # She may be popped up there and there, but I try to just keep my family private.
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
