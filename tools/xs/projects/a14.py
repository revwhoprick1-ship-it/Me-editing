"""Aspire with Emma Grede (IShowSpeed episode) -> a14: 'Speed on being lonely' (19:11-19:41, 4 cuts, ~26 s).
Clean version like a13 (head tracking + vipfx caption presets, letterbox bars, hook on the top bar, black flashing 15%,
no fx / sfx / b-roll / ending) with the CLEAR CC (model of the user's own After Effects render, tools/xs/clear_cc.py).
Opens on Speed's strongest line ("You go back to your hotel room and it's just me"); the hook's question
(what happens when the stream ends) is answered by the last line.
"""
import os
NAME = 'a14'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a14_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 760
GRADE = os.environ.get('A14_GRADE', 'py:clear')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a14_stem.wav', 1140.0, 50.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}


COLORS = {   # colour only, the vipfx preset keeps its own font
    'HOTEL ROOM': 'yellow',
    "IT'S JUST ME": 'red',
    'MIRROR': 'yellow',
    'LONELY': 'red',
    'MILLIONS': 'green',
    'INDONESIA': 'green',
    'HUMAN': 'yellow',
    'REGULAR EMOTIONS': 'red',
    'EVERYBODY ELSE': 'yellow',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ["AND IT'S", "I'M JUST LOOKING", 'LIKE, AND', 'OF PEOPLE', 'LIKE, YEAH', 'HAVE ALL', 'IN LIKE', 'AND HAVE',
                "I'M A HUMAN", "IT'S ONLY", 'AT THE END', "I'M JUST LIKE", 'I FEEL', 'JUST LIKE EVERYBODY']
CAP_Y = 1180
CAP_STYLE = dict(preset='vipfx_text', size=76)
CAP_TRACK = False
CAP_PRESETS = [   # vipfx text presets only
    'vipfx_text', 'vipfx_text_popup', 'vipfx_text_scale', 'vipfx_text_fade', 'vipfx_text_colorchange',
    'vipfx_text_realization', 'vipfx_text_texture', 'vipfx_text_stroke',
]

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/🌸1nonly🌸 Stay with me - 1nonly - (Stay With Me) (instrumental){Taseen} {Miki Matsubara-}.mp3',
    start=8.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900

HOOK = [
    dict(kind='action', at=0.0, dur=26.0, text='WHAT HAPPENS TO SPEED', color='white', font='montserrat', anim='fade', size=72, y=215, italic=False),
    dict(kind='action', at=0.0, dur=26.0, text='WHEN THE STREAM ENDS...', color='yellow', font='montserrat', anim='fade', size=72, y=305, italic=False),
]

SEGS = [
    dict(aud=[(1165.40, 1170.50, 'pin_in', 'pin_out')],   # "You go back to your hotel room and it's just me. I'm just looking at myself in the mirror like, whoa."
         # source cuts to Emma at 1167.88 -> stay on Speed (his next shot) so the whole first sentence is Speed
         v=[('sync', 'face', 420, 1.10, 2.46, SP), (1169.80, 'face', 420, 1.10, None)],
         enter=[None, None], float=False, fx=HOOK),
    dict(aud=[(1151.10, 1156.30, 'pin_in', 'pin_out')],   # Emma: "But you have spoken about being lonely, despite having millions and millions of people following you."
         v=[('sync', 560, 470, 2.0, 2.28), ('sync', 'face', 420, 1.10, None, EM)], enter=[None, None], float=False, fx=[]),
    dict(aud=[(1156.48, 1163.62, 'pin_in', 'pin_out')],   # "Yeah, a hundred percent. Like, yeah, I could do a stream, have all these people, I could do a stream in like Indonesia and have all these people follow me,"
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(1172.22, 1180.70, 'pin_in', 'pin_out')],   # "Yeah, I mean, I'm a human. It's only natural for me to feel lonely sometimes. At the end of the day, I'm just like everybody else. I feel regular emotions just like everybody else."
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None], float=False, fx=[]),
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
