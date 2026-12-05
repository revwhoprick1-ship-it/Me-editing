"""Aspire with Emma Grede (IShowSpeed episode) -> a11: 'Speed isn't scared of anything'
(53:46.00-53:57.80 + 53:58.20-54:06.35 + 54:07.00-54:18.55).
Same style as a8 + internet photo b-rolls of Speed (Wikimedia Commons, credits in footage/broll_speed/CREDITS.txt).
"""
import os
NAME = 'a11'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a11_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 60
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 700
GRADE = os.environ.get('A11_GRADE', 'py:whdr1')
CC_MIX = 0.9      # a bit less white
ZOOM_MUL = 0.95
GRADE_AUTO = True
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a11_stem.wav', 3220.0, 45.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}


COLORS = {
    'NOTHING': 'red_outline:lemon',
    'CONSISTENT': 'green:italic:poppins',
    'PERSISTENT': 'yellow:italic:poppins',
    'SUCCESSFUL': 'green:lemon',
    'YEARS': 'yellow:montblack',
    'FAILING STREAMS': 'red_outline:lemon',
    'KEEP GOING': 'green:italic:poppins',
    'SCARED': 'red_outline:lemon',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ['BECAUSE EVEN', 'THE THING', "I'M SO PERSISTENT", "IT'S GOING", 'I KNOW', "I'M PREPARED", 'ESPECIALLY WITH', 'FAILING', 'BUT AS LONG', 'SOMETHING GOOD', "THAT'S JUST", "SO I'M NOT", 'ESPECIALLY FOR']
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
    src='public/resources/EDITING RESOURCES/BGSONGS/Ogryzek - EMPIRE Slowed (Official Visualiser).mp3',
    start=30.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
    boost=dict(seg=3, off=0.0, db=5.5),
)
DUCK = False
SFX_NORM = True
G, R, Y, C = '#16f014', '#ff1f14', '#fdf418', '#24eeff'
ENTER = [None]
TOPY = 330
SP, EM = 1020, 900

HOOK = [
    dict(kind='action', at=0.0, dur=3.6, text='WHAT IS SPEED', color='white', font='montserrat', anim='fade', size=82, y=372, italic=False),
    dict(kind='action', at=0.0, dur=3.6, text='ACTUALLY SCARED OF?', color='yellow', font='montserrat', anim='fade', size=82, y=468, italic=False),
]

SEGS = [
    dict(aud=[(3226.00, 3237.80, 'pin_in', 'pin_out')],   # "I'm not really concerned about nothing... successful no matter what. I know it may take years. I'm prepared for that."
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None], float=True,
         fx=HOOK + [dict(kind='photo', at=4.05, dur=1.3, src='xs/broll_speed/06.jpg', objPos='55% 40%'),
                    dict(kind='se_shake', at=7.48, dur=0.42, n=2, intensity=0.38),
                    dict(kind='wash', at=7.60, dur=0.50, color=G, intensity=0.80)]),
    dict(aud=[(3238.22, 3246.35, 'pin_in', 'pin_out')],   # "I've been through so much mental stuff, especially with streaming and content of failing streams. That bad happened."
         v=[('sync', 'face', 420, 1.14, None, SP)], enter=['punch'], float=True,
         fx=[dict(kind='whipblur', at=0.0, dur=0.20),
             dict(kind='blackflash', at=5.78, dur=0.45, opacity=0.62, freq=7.0, mag=0.75),
             dict(kind='wash', at=5.80, dur=0.50, color=R, intensity=0.85),
             dict(kind='se_shake', at=5.80, dur=0.45, n=2, intensity=0.42)]),
    dict(aud=[(3247.00, 3258.55, 'pin_in', 'pin_out')],   # "But as long as you just keep going... something good is going to happen... I'm not really scared of nothing... I'm just not."
         v=[('sync', 'face', 420, 1.12, None, SP)], enter=[None], float=True,
         fx=[dict(kind='whipblur', at=0.0, dur=0.18),
             dict(kind='photo', at=4.1, dur=1.35, src='xs/broll_speed/10.jpg', objPos='50% 40%'),
             dict(kind='se_shake', at=8.60, dur=0.42, n=2, intensity=0.40),
             dict(kind='wash', at=8.62, dur=0.50, color=R, intensity=0.80)]),
    dict(aud=[], tail=3.20, grade='se_cc1',
         v=[(3258.3, 1000, 470, 1.3, None)], freeze='first', nocaps=True,
         fx=[dict(kind='whipblur', at=0.0, dur=0.24),
             dict(kind='se_cc', at=0.0, dur=3.20, mode='cc1', intensity=1.0, opacity=0.615, freq=4.37, mag=0.75),
             dict(kind='outro', at=0.0, dur=3.20, mode='fade', flicker=0.0),
             dict(kind='overlay', at=0.10, dur=3.05, src='xs/overlays/snow.mp4', opacity=0.55),
             dict(kind='emoji', at=0.24, dur=2.70, src='xs/emoji/mending-heart_2764-fe0f-200d-1fa79.png', size=230, x=540, y=830, mode='end', opacity=0.86, echo=True),
             dict(kind='action', at=0.42, dur=2.55, text='*SCARED OF NOTHING*', color='green', preset='vipfx_text', font='poppins', anim='type', size=66, y=860, italic=True)]),
]

GLOBAL_FX = [
    # Speed Edits CC1 black flashing (Rectangle 5 #000 flicker2 4.37 Hz) over the whole talk part; the ending has its own (se_cc)
    dict(kind='blackflash', f0=0, f1=1888, opacity=0.37, freq=4.37, mag=0.75),
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1400, width=280, opacity=0.95, boost=True),
]

SE = 'public/xs/sfx/se/'
SFX = [
    dict(src=SE + 'camera_flash.mp3', seg=0, off=0.00, len=0.40, vol=0.34),
    dict(src=SE + 'camera_shutter.mp3', seg=0, off=4.03, len=0.46, vol=0.36),
    dict(src=SE + 'punch.mp3',        seg=0, off=7.46, len=0.41, vol=0.33),
    dict(src=SE + 'whoosh.mp3',       seg=1, off=-0.05, len=0.17, vol=0.38),
    dict(src=SE + 'boom.mp3',         seg=1, off=5.80, len=1.20, vol=0.40),
    dict(src=SE + 'whoosh.mp3',       seg=2, off=-0.05, len=0.17, vol=0.36),
    dict(src=SE + 'camera_shutter.mp3', seg=2, off=4.08, len=0.46, vol=0.36),
    dict(src=SE + 'punch.mp3',        seg=2, off=8.58, len=0.41, vol=0.35),
    dict(src=SE + 'whoosh.mp3',       seg=3, off=-0.04, len=0.17, vol=0.40),
    dict(src=SE + 'pop.mp3',          seg=3, off=0.24, len=0.21, vol=0.40),
    dict(src=SE + 'typing.mp3',       seg=3, off=0.42, len=0.70, vol=0.34),
]
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = [
]
