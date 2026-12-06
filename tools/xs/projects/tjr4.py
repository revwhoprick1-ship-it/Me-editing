"""TJR Vegas vlog -> tjr4: 'Lost $150K in Vegas, came back for a fan's car' (full deagzzz kit).
HOOK  (0-5s): bar 'TJR LOST $150K IN VEGAS | SO HE CAME BACK' + first line 'Not only once did I lose $50,000...'
              -> open loop: did he win it back?
BUILD: stakes ($50K = a fan's car) -> instant collapse ('how did we rinse everything?') -> lock in -> double down
       -> '20K, we're back' -> '$15K away' -> one hand for $8K -> slow card reveal '10... 10...'
PAYOFF: 'DUB' -> doubled $50K in 45 min -> 'one of you guys is getting a car' -> deagzzz freeze ending.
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
HEAD_Y = 900
GRADE = 'clearfast'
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
CAP_Y = 1395
CAP_STYLE = dict(preset='vipfx_text', size=70)
CAP_TRACK = False

MUSIC = dict(src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
             start=20.0, rate=1.0, rel_db=-14.0, fade_out=0.9)
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#16f014', '#ff1f14', '#fdf418', '#24eeff', '#ff48ec'
AY = 1225
Z = 0.92
SP = 900
ENTER = [None]
PH = 'xs/pop/ph_'
def pop(at, img, x, y=1090, size=470, dur=1.4, angle=-6):
    return dict(kind='emoji', mode='photo', at=at, dur=dur, src=PH + img + '.png', x=x, y=y, size=size, angle=angle)

def S(aud, fx, **kw):
    return dict(aud=aud, v=[('sync', 'face', 420, Z, None, SP)], float=False, fx=fx, **kw)

SEGS = [
    # 0 HOOK — 'Not only once did I lose $50,000. But I also went ahead and lost $100,000. So that means... that I'm due!'
    S([(66.92, 69.00, 'pin_in', 'pin_out'), (69.74, 79.30, 'pin_in')], [
        pop(2.15, 'cash', 280, angle=-7),
        dict(kind='flash', at=2.12, dur=0.34, color=G, intensity=0.7),
        dict(kind='vipfx_shake1', at=5.02, dur=0.55, intensity=0.5),
        dict(kind='flash', at=5.02, dur=0.40, color=R, intensity=0.85),
        dict(kind='action', at=5.05, dur=1.7, text='*-$150,000*', preset='vipfx_text_stroke', anim='vipfx', size=70, y=AY),
        dict(kind='vipfx_cc', at=8.0, dur=2.4, mode='cc2_dark', intensity=0.8),
        dict(kind='vipfx_shake2', at=10.42, dur=0.7, intensity=0.55),
        dict(kind='whiteflash', at=10.40, dur=0.22),
        dict(kind='action', at=10.45, dur=1.5, text="*HE'S DUE*", preset='vipfx_text_realization', anim='vipfx', size=72, y=AY),
    ]),
    # 1 STAKES — 'If we could make $50,000, I'm going to be buying one of you guys a car.'
    S([(179.30, 184.62, 'pin_in')], [
        dict(kind='vipfx_trans', at=0.0, pack='purplegold', n=4, opacity=0.9),
        dict(kind='action', at=0.70, dur=1.8, text='*THE GOAL: $50K*', preset='vipfx_text_money', anim='vipfx', size=64, y=AY),
        dict(kind='flash', at=4.92, dur=0.36, color=C, intensity=0.75),
        pop(4.95, 'lambo', 760, size=540, angle=5),
    ]),
    # 2 COLLAPSE — 'Dude, wait, how did we rinse everything so fast?'
    S([(933.52, 937.62, 'pin_in')], [
        dict(kind='whipblur', at=0.0, dur=0.22),
        dict(kind='vipfx_shake2', at=1.88, dur=0.6, intensity=0.6),
        dict(kind='flash', at=1.88, dur=0.40, color=R, intensity=0.9),
        dict(kind='action', at=1.92, dur=1.9, text='*ALL GONE*', preset='vipfx_text_texture', anim='vipfx', size=70, y=AY),
        pop(2.30, 'chips', 290, size=420, angle=-8, dur=1.3),
    ]),
    # 3 'Yeah, we're down. We need to lock in. 10K'
    S([(941.95, 945.45)], [
        dict(kind='vipfx_trans', at=0.0, pack='bluegreen', n=3, opacity=0.9),
        dict(kind='vipfx_cc', at=0.0, dur=3.5, mode='cc2_dark', intensity=0.75),
        dict(kind='action', at=2.45, dur=1.0, text='*LOCK IN*', preset='vipfx_text_scale', anim='vipfx', size=70, y=AY),
    ]),
    # 4 'Yo, double it against the bust card. Oh, no'
    S([(949.78, 953.62, 'pin_in')], [
        dict(kind='whipblur', at=0.0, dur=0.22),
        pop(1.00, 'blackjack', 780, size=430, angle=7, dur=1.6),
        dict(kind='action', at=1.02, dur=1.6, text='*DOUBLE DOWN*', preset='vipfx_text_stroke', anim='vipfx', size=66, y=AY),
        dict(kind='flash', at=3.28, dur=0.34, color=R, intensity=0.7),
    ]),
    # 5 '20K. And we're back, and we're back, just like that'
    S([(958.42, 961.50)], [
        dict(kind='whiteflash', at=0.0, dur=0.2),
        dict(kind='flash', at=0.05, dur=0.40, color=G, intensity=0.9),
        dict(kind='vipfx_shake1', at=1.12, dur=0.5, intensity=0.5),
        dict(kind='action', at=1.15, dur=1.8, text="*WE'RE BACK*", preset='vipfx_text_money', anim='vipfx', size=70, y=AY),
    ]),
    # 6 "I'm $15,000 away from getting someone a car"
    S([(1270.36, 1273.62, 'pin_in')], [
        dict(kind='vipfx_trans', at=0.0, pack='purplegold', n=6, opacity=0.9),
        dict(kind='action', at=0.25, dur=2.3, text='*$15K AWAY*', preset='vipfx_text_popup', anim='vipfx', size=70, y=AY),
        pop(2.80, 'lambo', 300, size=460, angle=-5, dur=0.9),
    ]),
    # 7 "Let's just try and do it in one hand. One hand, $8,000. Let's just paint it. Whoo"
    S([(1438.86, 1443.95, 'pin_in')], [
        dict(kind='whipblur', at=0.0, dur=0.22),
        dict(kind='action', at=1.35, dur=1.5, text='*ONE HAND*', preset='vipfx_text_scale', anim='vipfx', size=72, y=AY),
        pop(2.95, 'chips', 780, size=430, angle=6, dur=1.2),
        dict(kind='flash', at=2.95, dur=0.34, color=Y, intensity=0.7),
    ]),
    # 8 TENSION — 'This is to beat it. This is literally to beat it. 10 ... 10 ... Dub. Yo'
    S([(1445.30, 1454.00)], [
        dict(kind='vipfx_cc', at=0.0, dur=7.4, mode='cc2_dark', intensity=0.85),
        dict(kind='action', at=1.62, dur=1.5, text='*TO BEAT IT*', preset='vipfx_text_stroke', anim='vipfx', size=66, y=AY),
        dict(kind='vipfx_shake1', at=3.60, dur=0.4, intensity=0.35),
        dict(kind='action', at=3.62, dur=1.6, text='*10...*', preset='vipfx_text_scale', anim='vipfx', size=80, y=AY),
        dict(kind='vipfx_shake1', at=5.66, dur=0.4, intensity=0.45),
        dict(kind='action', at=5.68, dur=1.6, text='*10...*', preset='vipfx_text_scale', anim='vipfx', size=88, y=AY),
        dict(kind='whiteflash', at=7.40, dur=0.24),
        dict(kind='vipfx_shake2', at=7.42, dur=0.8, intensity=0.7),
        dict(kind='flash', at=7.42, dur=0.45, color=G, intensity=1.0),
        dict(kind='action', at=7.45, dur=1.2, text='*DUB*', preset='vipfx_text_money', anim='vipfx', size=96, y=AY),
        dict(kind='vipfx_cc', at=7.42, dur=1.3, mode='cc1_aura', intensity=0.85),
    ]),
    # 9 PAYOFF — 'We just took $50,000 and more than doubled it in the span of ... 45 minutes'
    S([(1462.52, 1467.62, 'pin_in', 'pin_out'), (1470.12, 1470.78, 'pin_in')], [
        dict(kind='vipfx_trans', at=0.0, pack='bluegreen', n=6, opacity=0.9),
        pop(1.55, 'cash', 760, size=500, angle=6, dur=1.6),
        dict(kind='flash', at=3.85, dur=0.36, color=G, intensity=0.75),
        dict(kind='action', at=5.12, dur=1.0, text='*45 MINUTES*', preset='vipfx_text_colorchange', anim='vipfx', size=70, y=AY),
    ]),
    # 10 'But boys, one of you guys is getting a f*cking car now'
    S([(1486.72, 1490.40, 'pin_in', 'pin_out')], [
        dict(kind='whipblur', at=0.0, dur=0.22),
        dict(kind='flash', at=3.00, dur=0.40, color=C, intensity=0.9),
        dict(kind='vipfx_shake2', at=3.0, dur=0.6, intensity=0.6),
    ]),
    # ENDING (deagzzz): freeze + fade outro + snow + photo + *ACTION* text
    dict(aud=[], tail=2.8, v=[(1490.20, 'face', 420, 1.05, None, SP)], freeze='first', nocaps=True, fx=[
        dict(kind='outro', at=0.0, dur=2.8, mode='fade', flicker=0.0),
        dict(kind='overlay', at=0.08, dur=2.65, src='xs/vipfx/snow.mp4', from_=2.0, opacity=0.5),
        pop(0.22, 'lambo', 540, y=1060, size=640, dur=2.5, angle=-4),
        dict(kind='action', at=0.40, dur=2.35, text='*A FAN GETS A CAR*', preset='vipfx_text_money', anim='vipfx', size=66, y=AY + 60),
    ]),
]

GLOBAL_FX = [
    dict(kind='barhook', mode='top', f0=0, y=240, size=200, width=70, from_=5.0, flicker=0.9,
         text="TJR LOST {red:$150K} IN VEGAS|SO HE CAME {green:BACK}"),
]

VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=VP + 'cha_ching_money.mp3', seg=0, off=2.08, ss=2.88, len=0.72, vol=0.34),
    dict(src=VP + 'explosion.mp3', seg=0, off=4.96, ss=0.26, len=0.75, vol=0.36),
    dict(src=VP + 'riser.mp3', seg=0, off=8.6, len=1.8, vol=0.22),
    dict(src=VP + 'taco_bell_bong_sfx.mp3', seg=0, off=10.36, ss=0.04, len=0.7, vol=0.32),
    dict(src=VP + 'swoosh_2.mp3', seg=1, off=0.0, ss=0.12, len=0.5, vol=0.34),
    dict(src=VP + 'cash_money.mp3', seg=1, off=0.64, ss=1.22, len=0.62, vol=0.30),
    dict(src=VP + 'pop.mp3', seg=1, off=4.88, ss=2.92, len=0.45, vol=0.32),
    dict(src=VP + 'whoosh.mp3', seg=2, off=0.0, len=0.45, vol=0.32),
    dict(src=VP + 'wtf_boom.mp3', seg=2, off=1.84, len=0.8, vol=0.34),
    dict(src=VP + 'pop.mp3', seg=2, off=2.24, ss=2.92, len=0.45, vol=0.28),
    dict(src=VP + 'swoosh.mp3', seg=3, off=0.0, ss=0.14, len=0.5, vol=0.32),
    dict(src=VP + 'clock_ticking.mp3', seg=3, off=1.2, len=2.2, vol=0.16),
    dict(src=VP + 'whoosh_wind.mp3', seg=4, off=0.0, ss=0.05, len=0.5, vol=0.32),
    dict(src=VP + 'pop.mp3', seg=4, off=0.94, ss=2.92, len=0.45, vol=0.30),
    dict(src=VP + 'uh_oh.mp3', seg=4, off=3.30, len=0.6, vol=0.26),
    dict(src=VP + 'camera_flash.mp3', seg=5, off=0.0, ss=0.06, len=0.5, vol=0.30),
    dict(src=VP + 'cha_ching_money.mp3', seg=5, off=1.08, ss=2.88, len=0.72, vol=0.32),
    dict(src=VP + 'swoosh_2.mp3', seg=6, off=0.0, ss=0.12, len=0.5, vol=0.34),
    dict(src=VP + 'pop.mp3', seg=6, off=2.74, ss=2.92, len=0.45, vol=0.30),
    dict(src=VP + 'whoosh.mp3', seg=7, off=0.0, len=0.45, vol=0.32),
    dict(src=VP + 'correct_ding.mp3', seg=7, off=2.90, ss=1.88, len=0.62, vol=0.28),
    dict(src=VP + 'suspense_1.mp3', seg=8, off=2.6, len=4.8, vol=0.20),
    dict(src=VP + 'explosion.mp3', seg=8, off=7.36, ss=0.26, len=0.75, vol=0.40),
    dict(src=VP + 'kids_cheering.mp3', seg=8, off=7.5, len=1.2, vol=0.18),
    dict(src=VP + 'swoosh_2.mp3', seg=9, off=0.0, ss=0.12, len=0.5, vol=0.32),
    dict(src=VP + 'cash_money.mp3', seg=9, off=1.5, ss=1.22, len=0.62, vol=0.30),
    dict(src=VP + 'ta_da.mp3', seg=9, off=5.06, ss=0.20, len=0.75, vol=0.30),
    dict(src=VP + 'whoosh_wind.mp3', seg=10, off=0.0, ss=0.05, len=0.5, vol=0.30),
    dict(src=VP + 'sheeeeeesh.mp3', seg=10, off=2.96, len=1.0, vol=0.26),
    dict(src=VP + 'camera_flash.mp3', seg=11, off=0.0, ss=0.06, len=0.5, vol=0.30),
    dict(src=VP + 'pop.mp3', seg=11, off=0.18, ss=2.92, len=0.45, vol=0.30),
]
AUTO_FX = False
AUTO_SFX = False
CAP_OVERRIDES = []
