"""Aspire with Emma Grede (IShowSpeed episode) -> a13: 'Why Speed left his mom's house at 15'
(14:30.10-16:03.84, tight cuts, 29 s). Clean version like a12: head tracking + caption text presets only
(no fx, no sfx, no b-roll, no asterisk text, no ending part). 9:16 letterbox bars, hook on the top bar,
black flashing 15%, White HDR CC 1. The hook's question is answered by the last lines.
"""
import os
NAME = 'a13'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a13_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 60
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 760                   # face in the upper part of the square picture
GRADE = os.environ.get('A13_GRADE', 'py:whdr1')
CC_MIX = 0.9      # a bit less white
ZOOM_MUL = 0.95
GRADE_AUTO = True
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a13_stem.wav', 865.0, 100.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}


COLORS = {
    'SECRET': 'red_outline:lemon',
    '15': 'yellow:lemon',
    'MOM': 'green:italic:poppins',
    'SHOCKED AND SCARED': 'red_outline:lemon',
    '$20': 'green:lemon',
    'PAYCHECK': 'yellow:montblack',
    'LOVE MY MOM': 'green:italic:poppins',
    "DOESN'T UNDERSTAND": 'red_outline:lemon',
    'I LEFT': 'red_outline:lemon',
    'MY DAD': 'yellow:italic:poppins',
    'I GOT HERE': 'green:lemon',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ['I WAS DOING', 'BECAUSE LIKE', 'IT WASN', 'BUT LONG', 'MY MOM DID', 'AND SHE', 'SHE WAS', 'WHAT IS', "WHAT'S", 'AND WAS', 'LIKE, LOOK', 'LIKE, LOOK, LOOK', 'BUT IT', 'AND I LOVE', 'MY MOM IS', 'BUT SHE', 'AND I LEFT', 'BECAUSE SHE', 'AND I WAS', "I'M GOING", 'SO AT THE', 'I MOVED', 'CONTINUED', 'AND I GOT']
CAP_Y = 1180                   # inside the square picture (420..1500), chest level
CAP_STYLE = dict(preset='vipfx_text', size=76, font='montserrat')
CAP_TRACK = False
CAP_PRESETS = [
    'vipfx_text', 'vipfx_text_popup', 'se_text4', 'vipfx_text_scale', 'poori_text_shine', 'vipfx_text_money',
    'se_text1', 'vipfx_text_colorchange', 'se_text3', 'vipfx_text_fade', 'poori_text', 'se_text3',
    'vipfx_text_popup', 'se_text1', 'vipfx_text_fade', 'poori_text_green_stroke', 'vipfx_text',
    'vipfx_text_realization', 'vipfx_text_scale', 'vipfx_text_texture', 'poori_text_blue_pop', 'vipfx_text_stroke', 'se_text2',
]

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Impostor Syndrome.mp3',
    start=30.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
G, R, Y, C = '#16f014', '#ff1f14', '#fdf418', '#24eeff'
ENTER = [None]
TOPY = 330
SP, EM = 1020, 900

HOOK = [
    dict(kind='action', at=0.0, dur=28.4, text='WHY DID SPEED LEAVE', color='white', font='montserrat', anim='fade', size=76, y=215, italic=False),
    dict(kind='action', at=0.0, dur=28.4, text="HIS MOM'S HOUSE AT 15?", color='yellow', font='montserrat', anim='fade', size=76, y=305, italic=False),
]

SEGS = [
    dict(aud=[(872.84, 877.22, 'pin_in', 'pin_out')],   # "I didn't tell them. I was doing it as secret at first because like I was just 15" (one continuous take)
         # source cuts to Emma 873.58-876.04 -> keep Speed on screen (his next talking shot) so the open is all Speed
         v=[('sync', 'face', 420, 1.10, 0.74, SP), (877.30, 'face', 420, 1.10, 2.46), ('sync', 'face', 420, 1.10, None, SP)],
         enter=[None, None, None], float=False, fx=HOOK),
    dict(aud=[(882.06, 885.72, 'pin_in', 'pin_out')],   # "But long story short, my mom did find out I was doing YouTube"
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(908.22, 911.72, 'pin_in', 'pin_out')],   # "like, look, mom, this is my $20 Google AdSense paycheck."
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(942.12, 947.30, 'pin_in', 'pin_out')],   # "My mom is a reason why I'm me. But she doesn't understand this part."
         v=[('sync', 'face', 420, 1.10, None, SP)], enter=[None], float=False, fx=[]),
    dict(aud=[(947.82, 952.92, 'pin_in', 'pin_out'), (957.40, 961.54, 'pin_in', 'pin_out'), (961.54, 963.84, 'pin_in', 'pin_out')],   # "And I left because she didn't want that going on around her house." + "So at the age of around 15, I moved in with my dad, continued my streaming career" + "and I got here."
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
