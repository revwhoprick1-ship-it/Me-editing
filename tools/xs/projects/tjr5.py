"""TJR Vegas vlog -> tjr5: '$1,000 short of a fan's car' (full deagzzz kit, ~20 s).
HOOK: bar 'TJR WAS $1,000 SHORT | OF A FAN'S CAR' + 'Wait, no, we're $1,000 short.'
BUILD: 'please don't lose this' -> 'did we win that?' -> 'do we keep going?' -> 'last chance' -> 'I had to double it' -> 'NO!'
PAYOFF: 'I can't dig myself a hole here' -> 'You guys are going to get a car. Congratulations.'
Campaign: NO logos/watermark, #TJR in caption. Pop-ups = real photo cut-outs that slide up from the bottom.
"""
import os
NAME = 'tjr5'
SRC = 'footage/tjr/vegas1080.mp4'
SRC_STATIC = 'xs/tjr5_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
TRACK = 'shots'                # shot-aware head tracking (no pans across camera cuts, locked when head is still)
HEAD_FOLLOW = True
HEAD_Y = 820
GRADE = 'eq=contrast=1.05:saturation=1.04:gamma=1.02,unsharp=5:5:0.6'   # natural skin (clearfast LUT turned skin red)
CC_MIX = 1.0
ZOOM_MUL = 0.95
GRADE_AUTO = False
ALLOW_EARLY_FX = False
STEMS = [('footage/tjr/tjr5_stem.wav', 1515.0, 90.0)]
WORDS = [('footage/tjr/vegas.words.json', 0.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'$1 ,000': '$1,000', '2 ,000': '2,000', '4 ,000': '4,000', '$2 ,000': '$2,000'}

COLORS = {
    '$1,000 SHORT': 'red_outline', "DON'T LOSE THIS": 'red_outline', 'IF THIS LOSES': 'red_outline', 'WIN THAT?': 'green:italic',
    'KEEP GOING?': 'yellow:italic', '1K': 'green:italic', '2,000': 'yellow:italic', '4,000': 'red_outline',
    'CHEAPER CAR': 'cyan:italic', 'LAST CHANCE': 'red_outline', 'DOUBLE IT': 'yellow:italic', 'NO!': 'red_outline',
    'HORRIBLE': 'red_outline', 'A HOLE': 'red_outline', 'COMPLETED': 'green:italic', 'A CAR': 'cyan:italic',
    'CONGRATULATIONS': 'yellow:italic',
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ["WE'RE $1", 'DO WE', 'FOR THE', 'PLEASE', 'YO, IF', 'WAIT, DID', 'THIS IS', 'IT STARTS', 'AND THEN', "LIKE I'M",
                'THEN 4', 'ONE OF', 'OKAY, THIS', 'LAST', 'YOU KNOW', 'WHAT IS', 'NOW THIS', 'WAIT, I', 'I LOVE', 'CHALLENGE',
                'YOU GUYS', 'CONGRATULATIONS']
CAP_Y = 960                    # captions in the MIDDLE
CAP_STYLE = dict(preset='vipfx_text', size=70)
CAP_TRACK = False

MUSIC = dict(src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
             start=60.0, rate=1.0, rel_db=-14.0, fade_out=0.9)
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#16f014', '#ff1f14', '#fdf418', '#24eeff', '#ff48ec'
AY = 1250
Z = 0.84
SP = 900
ENTER = [None]
PH = 'xs/pop/ph_'
def pop(at, img, x=540, y=1270, size=440, dur=1.3, angle=0):
    return dict(kind='emoji', mode='photo', at=at, dur=dur, src=PH + img + '.png', x=x, y=y, size=size)

def S(aud, fx, **kw):
    return dict(aud=aud, v=[('sync', 'face', 420, Z, None, SP)], float=False, fx=fx, **kw)

SEGS = [
    S([(1520.06, 1523.87, 'pin_in', 'pin_out')], [                      # 'Wait, no, we're $1,000 short.'
        pop(2.15, 'cash', dur=1.3),
        dict(kind='vipfx_shake1', at=3.08, dur=0.45, intensity=0.45),
        dict(kind='flash', at=3.08, dur=0.32, color=R, intensity=0.6),
    ]),
    S([(1529.53, 1531.33, 'pin_in', 'pin_out')], [                      # 'Please don't lose this'
        dict(kind='whipblur', at=0.0, dur=0.2),
        pop(0.08, 'blackjack', size=400, dur=1.6),
    ]),
    S([(1536.60, 1538.36, 'pin_in', 'pin_out')], [                      # 'Wait, did we win that?'
        dict(kind='whiteflash', at=0.0, dur=0.2),
        dict(kind='vipfx_shake2', at=0.02, dur=0.6, intensity=0.55),
        dict(kind='action', at=0.05, dur=1.65, text='*DID WE WIN?*', preset='vipfx_text_realization', anim='vipfx', size=68, y=AY),
    ]),
    S([(1540.58, 1542.80, 'pin_in', 'pin_out')], [                      # 'Do we keep going?'
        dict(kind='vipfx_trans', at=0.0, pack='purplegold', n=5, opacity=0.9),
        pop(0.85, 'chips', size=400, dur=1.3),
    ]),
    S([(1562.75, 1564.92, 'pin_in', 'pin_out')], [                      # 'Okay, this is the last chance. Last chance.'
        dict(kind='whipblur', at=0.0, dur=0.2),
        dict(kind='vipfx_shake1', at=0.75, dur=0.4, intensity=0.45),
        dict(kind='flash', at=0.75, dur=0.3, color=R, intensity=0.6),
        dict(kind='action', at=0.78, dur=1.35, text='*LAST CHANCE*', preset='vipfx_text_stroke', anim='vipfx', size=68, y=AY),
        dict(kind='vipfx_shake1', at=1.40, dur=0.4, intensity=0.55),
    ]),
    S([(1570.23, 1572.06, 'pin_in', 'pin_out')], [                      # 'You know I had to double it'
        dict(kind='vipfx_trans', at=0.0, pack='bluegreen', n=4, opacity=0.9),
        dict(kind='action', at=0.95, dur=0.85, text='*DOUBLE IT*', preset='vipfx_text_scale', anim='vipfx', size=72, y=AY),
    ]),
    S([(1575.25, 1576.12, 'pin_in', 'pin_out')], [                      # 'No!'
        dict(kind='whiteflash', at=0.0, dur=0.18),
        dict(kind='vipfx_shake2', at=0.02, dur=0.7, intensity=0.75),
        dict(kind='flash', at=0.02, dur=0.4, color=R, intensity=0.8),
        dict(kind='action', at=0.05, dur=0.8, text='*-$4,000*', preset='vipfx_text_texture', anim='vipfx', size=80, y=AY),
    ]),
    S([(1587.00, 1589.01, 'pin_in', 'pin_out')], [                      # 'I can't dig myself a hole here'
        dict(kind='whipblur', at=0.0, dur=0.2),
        dict(kind='action', at=0.2, dur=1.75, text='*TIME TO STOP*', preset='vipfx_text_realization', anim='vipfx', size=68, y=AY),
    ]),
    S([(1597.71, 1600.26, 'pin_in', 'pin_out')], [                      # 'You guys are going to get a car. Congratulations.'
        dict(kind='vipfx_trans', at=0.0, pack='purplegold', n=7, opacity=0.9),
        dict(kind='whiteflash', at=1.10, dur=0.22),
        dict(kind='vipfx_shake2', at=1.12, dur=0.6, intensity=0.55),
        dict(kind='flash', at=1.12, dur=0.36, color=G, intensity=0.7),
        pop(1.14, 'lambo', size=560, dur=1.4),
    ]),
    dict(aud=[], tail=1.6, v=[(1600.10, 'face', 420, Z, None, SP)], freeze='first', nocaps=True, fx=[
        dict(kind='outro', at=0.0, dur=1.6, mode='fade', flicker=0.0),
        dict(kind='action', at=0.0, dur=1.55, text='*FAN STILL GETS A CAR*', preset='vipfx_text_money', anim='vipfx', size=62, y=960),
    ]),
]

GLOBAL_FX = [
    dict(kind='barhook', mode='top', f0=0, y=240, size=200, width=70, from_=4.5, flicker=0.8,
         text="TJR WAS {red:$1,000 SHORT}|OF A FAN'S {blue:CAR}"),
]

VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=VP + 'whoosh.mp3', seg=0, off=2.08, len=0.45, vol=0.28),
    dict(src=VP + 'wtf_boom.mp3', seg=0, off=3.02, len=0.8, vol=0.32),
    dict(src=VP + 'swoosh.mp3', seg=1, off=0.0, ss=0.14, len=0.5, vol=0.30),
    dict(src=VP + 'suspense_1.mp3', seg=1, off=0.2, len=1.6, vol=0.18),
    dict(src=VP + 'taco_bell_bong_sfx.mp3', seg=2, off=0.0, ss=0.04, len=0.7, vol=0.30),
    dict(src=VP + 'swoosh_2.mp3', seg=3, off=0.0, ss=0.12, len=0.5, vol=0.30),
    dict(src=VP + 'cha_ching_money.mp3', seg=3, off=0.8, ss=2.88, len=0.72, vol=0.26),
    dict(src=VP + 'whoosh_wind.mp3', seg=4, off=0.0, ss=0.05, len=0.5, vol=0.30),
    dict(src=VP + 'warning.mp3', seg=4, off=0.7, len=1.3, vol=0.16),
    dict(src=VP + 'swoosh_2.mp3', seg=5, off=0.0, ss=0.12, len=0.5, vol=0.30),
    dict(src=VP + 'explosion.mp3', seg=6, off=0.0, ss=0.26, len=0.75, vol=0.36),
    dict(src=VP + 'whoosh.mp3', seg=7, off=0.0, len=0.45, vol=0.28),
    dict(src=VP + 'riser.mp3', seg=7, off=0.3, len=1.6, vol=0.16),
    dict(src=VP + 'swoosh_2.mp3', seg=8, off=0.0, ss=0.12, len=0.5, vol=0.30),
    dict(src=VP + 'correct_ding.mp3', seg=8, off=1.06, ss=1.88, len=0.62, vol=0.30),
    dict(src=VP + 'kids_cheering.mp3', seg=8, off=1.2, len=1.2, vol=0.16),
    dict(src=VP + 'camera_flash.mp3', seg=9, off=0.0, ss=0.06, len=0.5, vol=0.28),
]
AUTO_FX = False
AUTO_SFX = False
CAP_OVERRIDES = []
