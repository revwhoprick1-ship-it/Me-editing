"""TJR Vegas vlog -> tjr4: 'Lost $150K in Vegas, came back for a fan's car' (full deagzzz kit).
HOOK  (0-5s): bar 'TJR LOST $150K IN VEGAS | SO HE CAME BACK' + first line 'Not only once did I lose $50,000...'
              -> open loop: did he win it back?
BUILD: 'that I'm due!' -> stakes ($50K = a fan's car) -> 'literally to beat it' -> slow card reveal '10... 10...'
PAYOFF: 'DUB' -> 'one of you guys is getting a car' -> short freeze ending. ~21 s (target 20).
Campaign: NO logos/watermark, #TJR in caption, TJR shown positively. Pop-ups = real photo cut-outs (rembg), not emoji.
"""
import os
NAME = 'tjr4'
SRC = 'footage/tjr/vegas1080.mp4'
SRC_STATIC = 'xs/tjr4_g/00.mp4'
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
STEMS = [('footage/tjr/tjr4a_stem.wav', 60.0, 130.0), ('footage/tjr/tjr3_stem.wav', 930.0, 55.0),
         ('footage/tjr/tjr2_stem.wav', 1265.0, 210.0), ('footage/tjr/tjr4b_stem.wav', 1476.0, 20.0)]
WORDS = [('footage/tjr/vegas.words.json', 0.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'$15 ,000': '$15,000', '$8 ,000': '$8,000', '$50 ,000': '$50,000', '$100 ,000': '$100,000'}

COLORS = {
    '$50,000': 'green:italic', '$100,000': 'red_outline', "I'M DUE!": 'yellow:italic', 'DUE!': 'yellow:italic',
    'A CAR': 'cyan:italic', 'CAR': 'cyan:italic', 'RINSE EVERYTHING': 'red_outline', 'SO FAST?': 'red_outline',
    "WE'RE DOWN": 'red_outline', 'LOCK IN': 'yellow:italic', 'DOUBLE IT': 'yellow:italic', 'OH, NO': 'red_outline',
    '20K.': 'green:italic', "WE'RE BACK": 'green:italic', '$15,000': 'green:italic', 'ONE HAND': 'yellow:italic',
    '$8,000': 'green:italic', 'BEAT IT.': 'red_outline', 'DUB.': 'green:italic', 'DOUBLED IT': 'green:italic',
    '45 MINUTES': 'yellow:italic',
}
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['BUT I', 'SO THAT', 'NOT THAT', "THAT I'M", "I'M GOING", 'ONE OF', 'HOW DID', 'WE NEED', 'AGAINST',
                'AND WE', 'JUST LIKE', 'AWAY', "LET'S", 'ONE HAND', 'THIS IS', 'AND MORE', 'IN THE', 'ONE OF YOU']
CAP_Y = 960                    # captions in the MIDDLE
CAP_STYLE = dict(preset='vipfx_text', size=70)
CAP_TRACK = False

MUSIC = dict(src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
             start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9)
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
    # 0 HOOK — 'Not only once did I lose $50,000. But I also went ahead and lost $100,000. ... That I'm due!'
    S([(67.00, 69.00, 'pin_in', 'pin_out'), (69.68, 74.04, 'pin_in', 'pin_out'), (78.10, 79.27, 'pin_in', 'pin_out')], [
        pop(2.25, 'cash', dur=1.4),
        dict(kind='flash', at=2.22, dur=0.30, color=G, intensity=0.55),
        dict(kind='vipfx_shake1', at=5.05, dur=0.5, intensity=0.45),
        dict(kind='flash', at=5.05, dur=0.34, color=R, intensity=0.6),
        dict(kind='action', at=5.08, dur=1.4, text='*-$150,000*', preset='vipfx_text_stroke', anim='vipfx', size=70, y=AY),
        dict(kind='whiteflash', at=6.56, dur=0.2),
        dict(kind='vipfx_shake2', at=6.58, dur=0.6, intensity=0.5),
        dict(kind='action', at=6.60, dur=1.1, text="*HE'S DUE*", preset='vipfx_text_realization', anim='vipfx', size=72, y=AY),
    ]),
    # 1 STAKES — 'If we could make $50,000, I'm going to be buying one of you guys a car.'
    S([(179.38, 184.91, 'pin_in', 'pin_out')], [
        dict(kind='vipfx_trans', at=0.0, pack='purplegold', n=4, opacity=0.9),
        dict(kind='action', at=0.62, dur=1.9, text='*THE GOAL: $50K*', preset='vipfx_text_money', anim='vipfx', size=64, y=AY),
        dict(kind='flash', at=4.88, dur=0.30, color=C, intensity=0.6),
        pop(4.90, 'lambo', size=520, dur=1.15),
    ]),
    # 2 TENSION — 'This is literally to beat it' / '10' / '10' / 'Dub. Yo'
    S([(1446.55, 1448.15, 'pin_in', 'pin_out'), (1448.85, 1449.45, 'pin_in', 'pin_out'), (1450.88, 1451.45, 'pin_in', 'pin_out'),
       (1452.63, 1454.05, 'pin_in', 'pin_out')], [
        dict(kind='whipblur', at=0.0, dur=0.2),
        pop(0.10, 'blackjack', size=400, dur=1.2),
        dict(kind='vipfx_shake1', at=1.42, dur=0.35, intensity=0.4),
        dict(kind='action', at=1.44, dur=0.58, text='*10...*', preset='vipfx_text_scale', anim='vipfx', size=82, y=AY),
        dict(kind='vipfx_shake1', at=2.03, dur=0.35, intensity=0.5),
        dict(kind='action', at=2.05, dur=0.55, text='*10...*', preset='vipfx_text_scale', anim='vipfx', size=92, y=AY),
        dict(kind='whiteflash', at=2.60, dur=0.22),
        dict(kind='vipfx_shake2', at=2.62, dur=0.7, intensity=0.65),
        dict(kind='flash', at=2.62, dur=0.40, color=G, intensity=0.8),
        dict(kind='action', at=2.65, dur=1.3, text='*DUB*', preset='vipfx_text_money', anim='vipfx', size=100, y=AY),
    ]),
    # 3 PAYOFF — 'But boys, one of you guys is getting a f*cking car now'
    S([(1486.67, 1490.41, 'pin_in', 'pin_out')], [
        dict(kind='vipfx_trans', at=0.0, pack='bluegreen', n=6, opacity=0.9),
        dict(kind='flash', at=3.0, dur=0.34, color=C, intensity=0.7),
        dict(kind='vipfx_shake2', at=3.0, dur=0.6, intensity=0.55),
        pop(3.02, 'lambo', size=560, dur=2.3),
    ]),
    # ENDING: short freeze + fade outro + *ACTION* text
    dict(aud=[], tail=1.6, v=[(1490.20, 'face', 420, Z, None, SP)], freeze='first', nocaps=True, fx=[
        dict(kind='outro', at=0.0, dur=1.6, mode='fade', flicker=0.0),
        dict(kind='action', at=0.0, dur=1.55, text='*A FAN GETS A CAR*', preset='vipfx_text_money', anim='vipfx', size=66, y=960),
    ]),
]

GLOBAL_FX = [
    dict(kind='barhook', mode='top', f0=0, y=240, size=200, width=70, from_=4.5, flicker=0.8,
         text="TJR LOST {red:$150K} IN VEGAS|SO HE CAME {green:BACK}"),
]

VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=VP + 'cha_ching_money.mp3', seg=0, off=2.18, ss=2.88, len=0.72, vol=0.32),
    dict(src=VP + 'explosion.mp3', seg=0, off=5.0, ss=0.26, len=0.75, vol=0.34),
    dict(src=VP + 'taco_bell_bong_sfx.mp3', seg=0, off=6.52, ss=0.04, len=0.7, vol=0.30),
    dict(src=VP + 'swoosh_2.mp3', seg=1, off=0.0, ss=0.12, len=0.5, vol=0.32),
    dict(src=VP + 'cash_money.mp3', seg=1, off=0.58, ss=1.22, len=0.62, vol=0.28),
    dict(src=VP + 'whoosh.mp3', seg=1, off=4.84, len=0.45, vol=0.30),
    dict(src=VP + 'whoosh.mp3', seg=2, off=0.0, len=0.45, vol=0.30),
    dict(src=VP + 'suspense_1.mp3', seg=2, off=0.3, len=2.3, vol=0.18),
    dict(src=VP + 'explosion.mp3', seg=2, off=2.56, ss=0.26, len=0.75, vol=0.38),
    dict(src=VP + 'kids_cheering.mp3', seg=2, off=2.7, len=1.1, vol=0.16),
    dict(src=VP + 'swoosh_2.mp3', seg=3, off=0.0, ss=0.12, len=0.5, vol=0.30),
    dict(src=VP + 'whoosh_wind.mp3', seg=3, off=2.96, ss=0.05, len=0.5, vol=0.30),
    dict(src=VP + 'camera_flash.mp3', seg=4, off=0.0, ss=0.06, len=0.5, vol=0.28),
]
AUTO_FX = False
AUTO_SFX = False
CAP_OVERRIDES = []
