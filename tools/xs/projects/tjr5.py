"""TJR Vegas vlog -> tjr5: '$1,000 short of a fan's car' (full deagzzz kit).
HOOK  (0-5s): bar 'TJR WAS $1,000 SHORT | OF A FAN'S CAR' + first line 'Wait, no, we're $1,000 short.' -> does the fan get the car?
BUILD: one hand to close it ('please don't lose this') -> win -> greed ladder '1K -> 2K -> 4K' (foreshadow) -> 'last chance x3'
       -> 'you know I had to double it' -> 'NO!' (lost $4K)
PAYOFF: realises he has to stop ('can't dig myself a hole') -> challenges 1-2-3 completed -> 'you guys are getting a car'.
Campaign: NO logos/watermark, #TJR in caption, TJR shown positively. Pop-ups = real photo cut-outs (rembg), not emoji.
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
HEAD_Y = 900
GRADE = 'clearfast'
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
CAP_Y = 1395
CAP_STYLE = dict(preset='vipfx_text', size=70)
CAP_TRACK = False

MUSIC = dict(src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
             start=60.0, rate=1.0, rel_db=-14.0, fade_out=0.9)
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
    # 0 HOOK — "Wait, no, we're $1,000 short. Do we have to do this right now? For the sake of the video"
    S([(1520.02, 1528.62, 'pin_in')], [
        pop(2.25, 'cash', 280, size=430, angle=-7, dur=1.2),
        dict(kind='vipfx_shake1', at=3.10, dur=0.5, intensity=0.5),
        dict(kind='flash', at=3.10, dur=0.38, color=R, intensity=0.85),
        dict(kind='action', at=3.12, dur=1.8, text='*$1,000 SHORT*', preset='vipfx_text_stroke', anim='vipfx', size=66, y=AY),
        dict(kind='action', at=6.5, dur=2.0, text='*ONE MORE HAND*', preset='vipfx_text_scale', anim='vipfx', size=64, y=AY),
    ]),
    # 1 "Please don't lose this. Oh my god. Yo, if this loses... Oh my— Wait, did we win that?"
    S([(1529.58, 1538.02, 'pin_in')], [
        dict(kind='whipblur', at=0.0, dur=0.22),
        pop(0.15, 'blackjack', 780, size=430, angle=7, dur=1.5),
        dict(kind='vipfx_cc', at=0.0, dur=6.9, mode='cc2_dark', intensity=0.85),
        dict(kind='vipfx_shake1', at=1.78, dur=0.4, intensity=0.4),
        dict(kind='vipfx_shake1', at=4.30, dur=0.5, intensity=0.5),
        dict(kind='action', at=4.32, dur=1.8, text='*IF THIS LOSES...*', preset='vipfx_text_texture', anim='vipfx', size=62, y=AY),
        dict(kind='whiteflash', at=7.00, dur=0.22),
        dict(kind='vipfx_shake2', at=7.02, dur=0.7, intensity=0.6),
        dict(kind='action', at=7.05, dur=1.4, text='*DID WE WIN?*', preset='vipfx_text_realization', anim='vipfx', size=68, y=AY),
    ]),
    # 2 GREED LADDER — 'Do we keep going? ... starts with 1k and then they go nah, I'm gonna go 2,000 then 4,000'
    S([(1540.56, 1550.30, 'pin_in')], [
        dict(kind='vipfx_trans', at=0.0, pack='purplegold', n=5, opacity=0.9),
        dict(kind='vipfx_cc', at=0.0, dur=9.7, mode='cc1', intensity=0.75),
        dict(kind='action', at=0.82, dur=1.8, text='*KEEP GOING?*', preset='vipfx_text_popup', anim='vipfx', size=66, y=AY),
        dict(kind='action', at=5.66, dur=2.0, text='*1K*', preset='vipfx_text_money', anim='vipfx', size=74, y=AY),
        dict(kind='flash', at=7.70, dur=0.34, color=Y, intensity=0.7),
        dict(kind='action', at=7.70, dur=0.9, text='*2K*', preset='vipfx_text_money', anim='vipfx', size=86, y=AY),
        dict(kind='vipfx_shake1', at=8.60, dur=0.5, intensity=0.55),
        dict(kind='flash', at=8.60, dur=0.40, color=R, intensity=0.85),
        dict(kind='action', at=8.60, dur=1.1, text='*4K*', preset='vipfx_text_money', anim='vipfx', size=100, y=AY),
        pop(8.62, 'chips', 300, size=430, angle=-6, dur=1.1),
    ]),
    # 3 'One of you guys is going to get a cheaper car. Okay, this is the last chance. Last chance. Last chance.'
    S([(1560.86, 1565.95, 'pin_in')], [
        dict(kind='whipblur', at=0.0, dur=0.22),
        pop(1.30, 'lambo', 770, size=380, angle=6, dur=1.3),
        dict(kind='vipfx_shake1', at=2.68, dur=0.4, intensity=0.45),
        dict(kind='flash', at=2.68, dur=0.34, color=R, intensity=0.75),
        dict(kind='action', at=2.70, dur=2.4, text='*LAST CHANCE*', preset='vipfx_text_stroke', anim='vipfx', size=68, y=AY),
        dict(kind='vipfx_shake1', at=3.30, dur=0.4, intensity=0.55),
        dict(kind='vipfx_shake2', at=4.08, dur=0.6, intensity=0.65),
        dict(kind='flash', at=4.08, dur=0.36, color=R, intensity=0.9),
    ]),
    # 4 'You know I had to double it'
    S([(1570.28, 1571.78, 'pin_in')], [
        dict(kind='vipfx_trans', at=0.0, pack='bluegreen', n=4, opacity=0.9),
        dict(kind='action', at=0.95, dur=0.8, text='*DOUBLE IT*', preset='vipfx_text_scale', anim='vipfx', size=72, y=AY),
    ]),
    # 5 TWIST — 'No! Okay, 10. What is that? Oh my god' (he loses the double: -$4K)
    S([(1575.30, 1580.95, 'pin_in')], [
        dict(kind='whiteflash', at=0.0, dur=0.2),
        dict(kind='vipfx_shake2', at=0.02, dur=0.8, intensity=0.75),
        dict(kind='flash', at=0.02, dur=0.45, color=R, intensity=1.0),
        dict(kind='action', at=0.05, dur=1.4, text='*NOOO*', preset='vipfx_text_texture', anim='vipfx', size=84, y=AY),
        dict(kind='vipfx_cc', at=1.5, dur=4.1, mode='cc2_dark', intensity=0.9),
        dict(kind='action', at=4.78, dur=1.1, text='*LOST IT*', preset='vipfx_text_stroke', anim='vipfx', size=70, y=AY),
    ]),
    # 6 REALIZATION — 'Now this is actually horrible. Wait, I can't dig myself a hole here. I love where I'm at right now'
    S([(1584.55, 1590.50, 'pin_in')], [
        dict(kind='whipblur', at=0.0, dur=0.22),
        dict(kind='vipfx_cc', at=0.0, dur=3.0, mode='cc2_dark', intensity=0.8),
        dict(kind='flash', at=1.25, dur=0.34, color=R, intensity=0.6),
        dict(kind='vipfx_shake2', at=3.35, dur=0.6, intensity=0.5),
        dict(kind='action', at=3.38, dur=2.5, text='*TIME TO STOP*', preset='vipfx_text_realization', anim='vipfx', size=68, y=AY),
    ]),
    # 7 PAYOFF — 'Challenge one completed. Challenge two completed. Challenge three technically completed. You guys are going to get a car. Congratulations.'
    S([(1591.50, 1600.30, 'pin_in')], [
        dict(kind='vipfx_trans', at=0.0, pack='purplegold', n=7, opacity=0.9),
        dict(kind='vipfx_cc', at=0.0, dur=8.8, mode='cc1_aura', intensity=0.8),
        dict(kind='flash', at=1.10, dur=0.32, color=G, intensity=0.7),
        dict(kind='action', at=1.12, dur=1.4, text='*1/3 DONE*', preset='vipfx_text_popup', anim='vipfx', size=66, y=AY),
        dict(kind='flash', at=3.08, dur=0.32, color=G, intensity=0.75),
        dict(kind='action', at=3.10, dur=1.3, text='*2/3 DONE*', preset='vipfx_text_popup', anim='vipfx', size=70, y=AY),
        dict(kind='flash', at=5.40, dur=0.36, color=G, intensity=0.85),
        dict(kind='action', at=5.42, dur=1.6, text='*3/3 DONE*', preset='vipfx_text_money', anim='vipfx', size=76, y=AY),
        dict(kind='whiteflash', at=7.40, dur=0.24),
        dict(kind='vipfx_shake2', at=7.42, dur=0.7, intensity=0.6),
        pop(7.44, 'lambo', 540, y=1080, size=600, angle=-4, dur=1.35),
    ]),
    # ENDING (deagzzz): freeze + fade outro + snow + photo + *ACTION* text
    dict(aud=[], tail=2.8, v=[(1600.10, 'face', 420, 1.05, None, SP)], freeze='first', nocaps=True, fx=[
        dict(kind='outro', at=0.0, dur=2.8, mode='fade', flicker=0.0),
        dict(kind='overlay', at=0.08, dur=2.65, src='xs/vipfx/snow.mp4', from_=2.0, opacity=0.5),
        pop(0.22, 'cash', 540, y=1060, size=560, dur=2.5, angle=-4),
        dict(kind='action', at=0.40, dur=2.35, text='*FAN STILL GETS A CAR*', preset='vipfx_text_money', anim='vipfx', size=62, y=AY + 60),
    ]),
]

GLOBAL_FX = [
    dict(kind='barhook', mode='top', f0=0, y=240, size=200, width=70, from_=5.0, flicker=0.9,
         text="TJR WAS {red:$1,000 SHORT}|OF A FAN'S {blue:CAR}"),
]

VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=VP + 'pop.mp3', seg=0, off=2.18, ss=2.92, len=0.45, vol=0.30),
    dict(src=VP + 'wtf_boom.mp3', seg=0, off=3.04, len=0.8, vol=0.34),
    dict(src=VP + 'swoosh_2.mp3', seg=0, off=6.44, ss=0.12, len=0.5, vol=0.30),
    dict(src=VP + 'whoosh.mp3', seg=1, off=0.0, len=0.45, vol=0.32),
    dict(src=VP + 'pop.mp3', seg=1, off=0.10, ss=2.92, len=0.45, vol=0.28),
    dict(src=VP + 'suspense_1.mp3', seg=1, off=0.6, len=6.3, vol=0.18),
    dict(src=VP + 'taco_bell_bong_sfx.mp3', seg=1, off=6.96, ss=0.04, len=0.7, vol=0.32),
    dict(src=VP + 'swoosh.mp3', seg=2, off=0.0, ss=0.14, len=0.5, vol=0.32),
    dict(src=VP + 'cash_money.mp3', seg=2, off=5.6, ss=1.22, len=0.62, vol=0.28),
    dict(src=VP + 'cha_ching_money.mp3', seg=2, off=7.64, ss=2.88, len=0.72, vol=0.30),
    dict(src=VP + 'explosion.mp3', seg=2, off=8.54, ss=0.26, len=0.75, vol=0.34),
    dict(src=VP + 'whoosh_wind.mp3', seg=3, off=0.0, ss=0.05, len=0.5, vol=0.30),
    dict(src=VP + 'pop.mp3', seg=3, off=1.24, ss=2.92, len=0.45, vol=0.28),
    dict(src=VP + 'warning.mp3', seg=3, off=2.62, len=1.2, vol=0.18),
    dict(src=VP + 'swoosh_2.mp3', seg=4, off=0.0, ss=0.12, len=0.5, vol=0.32),
    dict(src=VP + 'drumroll.mp3', seg=4, off=0.3, len=1.2, vol=0.20),
    dict(src=VP + 'explosion.mp3', seg=5, off=0.0, ss=0.26, len=0.75, vol=0.38),
    dict(src=VP + 'sad_violin.mp3', seg=5, off=1.6, len=3.8, vol=0.16),
    dict(src=VP + 'whoosh.mp3', seg=6, off=0.0, len=0.45, vol=0.30),
    dict(src=VP + 'riser.mp3', seg=6, off=1.6, len=1.8, vol=0.20),
    dict(src=VP + 'taco_bell_bong_sfx.mp3', seg=6, off=3.32, ss=0.04, len=0.7, vol=0.30),
    dict(src=VP + 'swoosh_2.mp3', seg=7, off=0.0, ss=0.12, len=0.5, vol=0.32),
    dict(src=VP + 'correct_ding.mp3', seg=7, off=1.06, ss=1.88, len=0.62, vol=0.28),
    dict(src=VP + 'correct_ding.mp3', seg=7, off=3.04, ss=1.88, len=0.62, vol=0.30),
    dict(src=VP + 'correct_ding.mp3', seg=7, off=5.36, ss=1.88, len=0.62, vol=0.32),
    dict(src=VP + 'kids_cheering.mp3', seg=7, off=7.4, len=1.3, vol=0.18),
    dict(src=VP + 'camera_flash.mp3', seg=8, off=0.0, ss=0.06, len=0.5, vol=0.30),
    dict(src=VP + 'pop.mp3', seg=8, off=0.18, ss=2.92, len=0.45, vol=0.30),
]
AUTO_FX = False
AUTO_SFX = False
CAP_OVERRIDES = []
