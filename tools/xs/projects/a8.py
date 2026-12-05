"""Aspire with Emma Grede (IShowSpeed episode) -> a8: 'Speed wants a family at 26'
(55:07.70-55:43.45, four tight cuts).

Same deagzzz style as a7 (3:4, 60 fps, head-follow camera, per-caption pack text presets, per-word fonts,
*ASTERISK* action text, Speed Edits ending), graded with WHITE HDR CC 1 (tools/xs/whdr_cc.py).
Plain text hook at the top asks the question the clip answers ("WHEN DOES SPEED WANT TO START A FAMILY?").
Black flash/flicker on the open, on the answer and on the ending.
Campaign: episode footage only, Aspire logo visible, verbatim captions, true text, music under the voice.
"""
import os
NAME = 'a8'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a8_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 60
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 700
GRADE = os.environ.get('A8_GRADE', 'py:whdr1')
CC_MIX = 0.9      # a bit less white
ZOOM_MUL = 0.95
GRADE_AUTO = True
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a8_stem.wav', 3300.0, 50.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {
    'GOOD MAN': 'green:italic:poppins',
    'FAMILY': 'yellow:lemon',
    'SO FAST': 'yellow:italic:poppins',
    'NO TELLING': 'red_outline:lemon',
    '26': 'green:lemon',
    'AROUND THE CORNER': 'yellow:italic:poppins',
    'FIVE YEARS': 'yellow:montblack',
    'READY': 'green:italic:poppins',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = [
    'HOW FAR', 'A GOOD MAN', 'I WANT TO HAVE', 'BECAUSE MY', "I'LL PROBABLY", 'NO TELLING', 'AGAIN,',
    'THAT\'S AROUND', 'A LOT OF', 'IN FIVE', 'SO IT\'S LIKE', 'I\'M GOING TO BE',
]
CAP_Y = 850
CAP_STYLE = dict(preset='vipfx_text', size=76, font='montserrat')
CAP_TRACK = False
CAP_PRESETS = [
    'vipfx_text', 'vipfx_text_popup', 'se_text4', 'vipfx_text_scale', 'poori_text_shine', 'vipfx_text_money',
    'se_text1', 'vipfx_text_colorchange', 'se_text3', 'vipfx_text_fade', 'poori_text', 'se_text3',
    'vipfx_text_popup', 'se_text1', 'vipfx_text_fade', 'poori_text_green_stroke', 'vipfx_text',
    'vipfx_text_realization', 'vipfx_text_scale', 'vipfx_text_texture', 'poori_text_blue_pop', 'vipfx_text_stroke', 'se_text2',
]

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/I Wonder.mp3',
    start=30.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
    boost=dict(seg=5, off=0.0, db=5.5),
)
DUCK = False
SFX_NORM = True
G, R, Y, C = '#16f014', '#ff1f14', '#fdf418', '#24eeff'
ENTER = [None]
TOPY = 330
SP, EM = 1020, 900

# text hook: plain, big, no effects, readable; a question the clip answers at the end
HOOK = [
    dict(kind='action', at=0.0, dur=3.6, text='WHEN DOES SPEED WANT', color='white', font='montserrat', anim='fade', size=82, y=372, italic=False),
    dict(kind='action', at=0.0, dur=3.6, text='TO START A FAMILY?', color='yellow', font='montserrat', anim='fade', size=82, y=468, italic=False),
]

SEGS = [
    dict(aud=[(3307.70, 3311.95, 'pin_in', 'pin_out')],          # Emma: "you want to be a good man with a family. How far off does that feel to you?"
         v=[('sync', 'face', 380, 1.08, None, EM)], enter=[None], float=True,
         fx=HOOK + [dict(kind='blackflash', at=0.0, dur=0.55, opacity=0.62, freq=7.0, mag=0.75)]),
    dict(aud=[(3313.38, 3314.56, 'pin_in', 'pin_out')],          # Speed: "A good man to have a family."
         v=[('sync', 'face', 420, 1.20, None, SP)], enter=['punch'], float=True,
         fx=[dict(kind='whipblur', at=0.0, dur=0.20)]),
    dict(aud=[(3319.40, 3331.45, 'pin_in', 'pin_out')],          # Speed: "I want to have a family when I'm like... 26."
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None], float=True,
         fx=[dict(kind='se_shake', at=6.60, dur=0.40, n=2, intensity=0.38),   # "no telling"
             dict(kind='blackflash', at=11.55, dur=0.45, opacity=0.62, freq=7.0, mag=0.75),   # "26"
             dict(kind='wash', at=11.62, dur=0.50, color=G, intensity=0.85),
             dict(kind='se_shake', at=11.62, dur=0.45, n=2, intensity=0.42)]),
    dict(aud=[(3332.40, 3334.36, 'pin_in', 'pin_out')],          # Emma: "Really?" "Yeah." "That's around the corner."
         v=[('sync', 'face', 380, 1.14, None, EM)], enter=['punch'], float=True,
         fx=[dict(kind='whipblur', at=0.0, dur=0.20),
             dict(kind='action', at=0.0, dur=0.70, text='*EMMA SHOCKED*', color='pink', preset='vipfx_text', font='poppins', anim='type', size=60, y=TOPY, italic=True)]),
    dict(aud=[(3334.70, 3343.45, 'pin_in', 'pin_out')],          # Speed: "...I got a feeling I'm going to be ready when I'm like 26."
         v=[('sync', 'face', 420, 1.12, None, SP)], enter=[None], float=True,
         fx=[dict(kind='whipblur', at=0.0, dur=0.18),
             dict(kind='se_shake', at=5.10, dur=0.38, n=2, intensity=0.36)]),
    dict(aud=[], tail=3.20, grade='se_cc1',
         v=[(3343.10, 1450, 560, 1.55, None)], freeze='first', nocaps=True,
         fx=[dict(kind='whipblur', at=0.0, dur=0.24),
             dict(kind='se_cc', at=0.0, dur=3.20, mode='cc1', intensity=1.0, opacity=0.615, freq=4.37, mag=0.75),
             dict(kind='outro', at=0.0, dur=3.20, mode='fade', flicker=0.0),
             dict(kind='overlay', at=0.10, dur=3.05, src='xs/overlays/snow.mp4', opacity=0.55),
             dict(kind='emoji', at=0.24, dur=2.70, src='xs/emoji/mending-heart_2764-fe0f-200d-1fa79.png', size=230, x=540, y=830, mode='end', opacity=0.86, echo=True),
             dict(kind='action', at=0.42, dur=2.55, text='*FAMILY MAN AT 26*', color='green', preset='vipfx_text', font='poppins', anim='type', size=66, y=860, italic=True)]),
]

GLOBAL_FX = [
    # Speed Edits CC1 black flashing (Rectangle 5 #000 flicker2 4.37 Hz) over the whole talk part; the ending has its own (se_cc)
    dict(kind='blackflash', f0=0, f1=1691, opacity=0.55, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1400, width=280, opacity=0.95, boost=True),
]

SE = 'public/xs/sfx/se/'
SFX = [
    dict(src=SE + 'camera_flash.mp3', seg=0, off=0.00, len=0.40, vol=0.34),
    dict(src=SE + 'whoosh.mp3',       seg=1, off=-0.05, len=0.17, vol=0.38),
    dict(src=SE + 'whoosh.mp3',       seg=2, off=-0.05, len=0.17, vol=0.34),
    dict(src=SE + 'punch.mp3',        seg=2, off=6.58, len=0.41, vol=0.33),
    dict(src=SE + 'boom.mp3',         seg=2, off=11.60, len=1.20, vol=0.40),
    dict(src=SE + 'whoosh.mp3',       seg=3, off=-0.05, len=0.17, vol=0.38),
    dict(src=SE + 'typing.mp3',       seg=3, off=0.00, len=0.55, vol=0.32),
    dict(src=SE + 'whoosh.mp3',       seg=4, off=-0.05, len=0.17, vol=0.36),
    dict(src=SE + 'whoosh.mp3',       seg=5, off=-0.04, len=0.17, vol=0.40),
    dict(src=SE + 'pop.mp3',          seg=5, off=0.24, len=0.21, vol=0.40),
    dict(src=SE + 'typing.mp3',       seg=5, off=0.42, len=0.70, vol=0.34),
]
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = [
    dict(t0=0.0, t1=4.20, color='pink', quote=True),     # Emma quoted, coloured
    dict(t0=17.45, t1=18.02, color='cyan', quote=True),     # Emma: "Really?"
    dict(t0=18.40, t1=19.40, color='cyan', quote=True),     # Emma: "That's around the corner."
]
