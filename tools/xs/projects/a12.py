"""Aspire with Emma Grede (IShowSpeed episode) -> a12: 'Speed hates losing' (3:00.20-3:28.60).
Clean version: head tracking + caption text presets only (no fx, no sfx, no b-roll, no asterisk text, no ending part).
9:16 with 420 px black bars (letterbox), text hook on the top bar, black flashing at 15%. White HDR CC 1.
"""
import os
NAME = 'a12'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a12_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 60
CROP_PAD = 240
HEAD_FOLLOW = True
HEAD_Y = 760                   # face in the upper part of the square picture
GRADE = os.environ.get('A12_GRADE', 'py:whdr1')
CC_MIX = 0.9      # a bit less white
ZOOM_MUL = 0.95
GRADE_AUTO = True
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a12_stem.wav', 175.0, 40.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}


COLORS = {
    'FOLLOW MYSELF': 'green:italic:poppins',
    'SELF-AWARE': 'yellow:lemon',
    'SOMEBODY ELSE': 'red_outline:lemon',
    'SIMPLE PERSON': 'yellow:italic:poppins',
    '100%': 'green:lemon',
    '99': 'red_outline:lemon',
    'REGRESSION': 'yellow:montblack',
    'FAILING': 'red_outline:lemon',
    'LOSING': 'red_outline:lemon',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ['I FEEL', "I'M VERY", 'AND WHO', 'AND I NEVER', 'THIS IS', 'AND THIS', "I'M A SIMPLE", 'I KNOW', 'AND I KNOW', 'AND I GO', "I DON'T", 'BECAUSE', 'I HATE']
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
    src='public/resources/EDITING RESOURCES/BGSONGS/Ogryzek - EMPIRE Slowed (Official Visualiser).mp3',
    start=30.0, rate=1.0, rel_db=-8.5, fade_out=0.9,
)
DUCK = False
SFX_NORM = True
G, R, Y, C = '#16f014', '#ff1f14', '#fdf418', '#24eeff'
ENTER = [None]
TOPY = 330
SP, EM = 1020, 900

HOOK = [
    dict(kind='action', at=0.0, dur=28.4, text='WHAT DOES SPEED', color='white', font='montserrat', anim='fade', size=78, y=215, italic=False),
    dict(kind='action', at=0.0, dur=28.4, text='HATE THE MOST?', color='yellow', font='montserrat', anim='fade', size=78, y=305, italic=False),
]

SEGS = [
    dict(aud=[(180.20, 208.62, 'pin_in', 'pin_out')],   # "I really just follow myself... I go 100%. I don't go 99 because I hate regression. I hate failing. I hate losing overall."
         v=[(180.70, 'face', 420, 1.10, 0.46),            # first 0.46 s: the source is on Emma -> hold Speed's shot instead
            ('sync', 'face', 420, 1.10, None, SP)], enter=[None, None], float=False,
         fx=HOOK),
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
