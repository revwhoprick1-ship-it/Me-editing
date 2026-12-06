"""Aspire with Emma Grede (IShowSpeed episode) -> a19: 'What Speed thought when FIFA called' (27:09-28:45)
Opens on 'I got this far by not thinking about the money'; ends on rule number one: producing good content.
Clean style like a14: head tracking + vipfx caption presets, letterbox bars, hook on the top bar,
black flashing 15%, CLEAR CC (tools/xs/clear_cc.py), 30 fps. No fx / sfx / b-roll / ending.
"""
import os
NAME = 'a19'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a19_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 760
GRADE = os.environ.get('A19_GRADE', 'py:clear')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a19_stem.wav', 1620.0, 110.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}


COLORS = {   # colour only, the vipfx preset keeps its own font
    'MONEY': 'green',
    'FIFA': 'yellow',
    'STREAM GAMES': 'yellow',
    'CRAZY': 'red',
    'THE STREAMS': 'yellow',
    'CONTENT': 'green',
    'SATISFYING PEOPLE': 'yellow',
    'NUMBER ONE RULE': 'red',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ['BY NOT', 'BECAUSE YOU', 'FOX AND', 'I WAS CRAZY', 'I WAS LIKE', 'I CAN STREAM', 'WERE YOU', 'IMAGINING', 'NO, I WAS', 'LIKE THE', 'JUST THE', "I'M THINKING", 'SATISFYING', 'MAKING GOOD', "THAT'S THE", 'PRODUCING']
CAP_Y = 1180
CAP_STYLE = dict(preset='vipfx_text', size=76)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text', 'vipfx_text_popup', 'vipfx_text_scale', 'vipfx_text_fade', 'vipfx_text_colorchange', 'vipfx_text_realization', 'vipfx_text_texture', 'vipfx_text_stroke']

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Ogryzek - EMPIRE Slowed (Official Visualiser).mp3',
    start=30.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900

HOOK = [
    dict(kind='action', at=0.0, dur=28.5, text='WHAT SPEED THOUGHT', color='white', font='montserrat', anim='fade', size=72, y=215, italic=False),
    dict(kind='action', at=0.0, dur=28.5, text='WHEN FIFA CALLED HIM...', color='yellow', font='montserrat', anim='fade', size=72, y=305, italic=False),
]

SEGS = [
    dict(aud=[(1711.87, 1713.92, 'pin_in', 'pin_out')],   # I got this far by not thinking about the money.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=HOOK),
    dict(aud=[(1629.70, 1634.05, 'pin_in', 'pin_out')],   # Emma: But talk me through this deal, because you've done an extraordinary partnership with FIFA, Fox and YouTube,
         v=[('sync', 'face', 420, 1.10, None, EM)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(1677.25, 1681.20, 'pin_in', 'pin_out')],   # I was, nah, I ain't gonna lie. I was crazy. I was like, yo, what? I can stream games? What?
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(1694.75, 1696.75, 'pin_in', 'pin_out')],   # Emma: Were you sitting there like imagining all the money?
         v=[('sync', 'face', 420, 1.10, None, EM)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(1698.79, 1699.95, 'pin_in', 'pin_out')],   # No, I was thinking about the streams.
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None]*1, float=False, fx=[]),
    dict(aud=[(1705.35, 1708.95, 'pin_in', 'pin_out')],   # Like the content. Just the content that I can produce.
         v=[('sync', 1140, 470, 2.0, 1.1), ('sync', 'face', 420, 1.10, None, SP)], enter=[None]*2, float=False, fx=[]),
    dict(aud=[(1714.05, 1725.15, 'pin_in', 'pin_out')],   # I'm thinking about satisfying people ... making good content. That's the number one rule of being IShowSpeed, producing good content.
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
