"""Aspire with Emma Grede (IShowSpeed episode) -> a20: 'Speed wants to be in a real movie' (55:44-56:20, ~23 s).
3:4 (rendered 9:16 then cropped 1080x1440), zoomed out, captions in the middle of the frame (like the refs),
caption presets only SE_TEXT3 / SE_TEXT1 / SE_TEXT4 / L0 (vipfx Pop Up). Hook = 'barhook': white bars + hook in
Sports Sans (Montserrat Black fallback) with coloured keywords; the bars slide out and fade, the hook stays.
Fast colour-only CLEAR (clearfast), black flashing 15%, 30 fps. No fx / sfx / b-roll / ending.
Opens on Speed's line "I want to start acting a little bit."; the hook's question is answered by "a real movie".
"""
import os
NAME = 'a20'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a20_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 960                   # face centred in the 3:4 frame (and between the white bars)
GRADE = os.environ.get('A20_GRADE', 'clearfast')
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a20_stem.wav', 3335.0, 55.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {'I SHOW SPEED SPEED,': 'ISHOWSPEED SPEED,', 'I SHOW SPEED SPEED.': 'ISHOWSPEED SPEED.'}

COLORS = {   # colour only (shine runs inside coloured words)
    'START ACTING': 'yellow', 'ACTING': 'yellow', 'LITTLE BIT': 'green',
    'FIVE YEARS': 'yellow', 'PLAN': 'green', 'LOOK LIKE': 'cyan',
    'ACTOR': 'yellow', 'YEAH': 'green',
    'DO THAT': 'green', 'MOVIE': 'red', 'REAL MOVIE': 'red',
    'ME BEING ME': 'green', 'SUPER': 'yellow', 'ISHOWSPEED': 'red', 'SPEED': 'red',
    'SO GOOD': 'green', 'TWICE': 'yellow',
    'A PERSON': 'cyan', 'FIRST STEP': 'green',
    'HAPPENS': 'cyan', 'EVERYTHING': 'yellow', 'LOOK': 'cyan', 'START': 'yellow', 'KIND': 'cyan', 'IT': 'yellow',
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['A LITTLE', 'IF EVERYTHING', 'WHAT DOES', 'LIKE IN', 'YEAH, IN', 'LIKE A', "IT'S KIND", 'BUT JUST', 'I SHOW',
                "YEAH, IT'S", 'YOU HAVE', 'WHO JUST', 'THAT FIRST']
CAP_Y = 960                    # exact centre of the 3:4 frame (visible 240..1680), centred horizontally
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=78, shine=0.95)
CAP_TRACK = False
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # L3 Color Change + moving Shine (both Lemon Milk), alternating

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Ogryzek - EMPIRE Slowed (Official Visualiser).mp3',
    start=30.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
ENTER = [None]
SP, EM = 1020, 900
Z = 0.92                       # still wider than a13-a19 (1.10), but enough frame height left to centre faces

SEGS = [
    dict(aud=[(3356.36, 3358.18, 'pin_in', 'pin_out')],   # "I want to start acting a little bit."
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(3344.74, 3348.25, 'pin_in', 'pin_out')],   # Emma: "What happens in the next five years? If everything goes to plan for you, what does it look like?"
         v=[('sync', 'face', 420, Z, None, EM)], enter=[None], float=False, fx=[]),
    dict(aud=[(3354.70, 3356.32, 'pin_in', 'pin_out')],   # Emma: "Did you say actor?"  Speed: "Yeah."
         v=[('sync', 'face', 420, Z, None, EM)], enter=[None], float=False, fx=[]),
    dict(aud=[(3358.20, 3372.45, 'pin_in', 'pin_out')],   # "You could do that." "Like in a movie?" "Yeah, in a movie. Like a real movie. It's kind of just still me being me, but just like super. Like I'm IShowSpeed speed, you know? IShowSpeed speed." "Yeah, it's so good you have to say it twice."
         # Emma's shot 3362.90-3364.03 lands on Speed's line -> stay on Speed
         v=[('sync', 'face', 420, Z, 4.70, SP), (3361.10, 'face', 420, Z, 1.13), ('sync', 'face', 420, Z, None, SP)],
         enter=[None, None, None], float=False, fx=[]),
    dict(aud=[(3377.72, 3380.02, 'pin_in', 'pin_out')],   # "I want to be a person who just always takes that first step."
         v=[('sync', 'face', 420, Z, None, SP)], enter=[None], float=False, fx=[]),
]

GLOBAL_FX = [
    dict(kind='barhook', f0=0, y=240, minY=1680, size=250, width=74, from_=2.2, flicker=0.9,
         text='{red:SPEED} IS GOING TO BE|IN A {blue:REAL MOVIE}?'),
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1500, width=280, opacity=0.95, boost=True),
]

SFX = []
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = []
