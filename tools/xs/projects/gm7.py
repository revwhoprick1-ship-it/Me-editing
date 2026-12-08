"""DeagzGaming -> gm7 (Reach: Ohnepixel x Caedrel, Fortnite Dec 7): Ohnepixel gets struck by lightning and can suddenly FLY -> "slam the ground" x3 -> BANG.
"""
NAME = 'gm7'
SRC = 'footage/gaming/flying.mp4'
SRC_STATIC = 'xs/gm7_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: no colour grade
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'deagzz moments: count pops 1-2-3 on each "slam the ground" + *INSTANT REPLAY* of the slam at half speed'

STEMS = [('footage/gaming/flying_stem.wav', 0.0, 19.8)]
WORDS = [('footage/gaming/flying_hand.words.json', 0.0)]   # hand-timed from loudness peaks
CENSOR = {'FUCK': 'F*CK', 'FUCK?': 'F*CK?', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ['WELL', "THAT'S", 'SLAM', 'BANG', 'OH MY']

CAP_Y = 930
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

MUSIC = dict(src='public/music/joyful-chess-slowed.mp3', start=0.0, rate=1.0, rel_db=-9.0, fade_out=0.40,
             boost=dict(seg=0, off=0.0, db=1.5, bass_db=1.0))
DUCK = False
SFX_NORM = True

Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.80             # smaller cam box -> more zoom for the full-face ending
ENTER = [None]

# flying.mp4 facecam is smaller: [0..450]x[430..736]; gameplay right of it
SPLIT_T = dict(
    top=dict(x0=2, y0=432, x1=448, y1=734, zoom=1.0, push=0.03),
    bot=dict(x0=560, y0=120, x1=2400, y1=1347, cx=1380, cy=720, zoom=1.0, push=0.02),
    ratio=0.50, bar=10, barColor='#ffffff',
)
E = 'xs/emoji/'


def T(a, b, fx=None, **kw):
    return dict(aud=[(a, b)], nosnap=True, v=[('sync', 1280, 720, Z_FULL_GAME, None)],
                split=SPLIT_T, float=False, zoom=0.0, fx=fx or [], **kw)


def PZ(at):   # punch zoom: ONLY on real key words (user: don't spam every last word)
    return dict(kind='poori_zoom', at=at, dur=0.40, mode='elastic', fromScale=1.10, toScale=1.0, intensity=0.70)


def SH(at, d=0.45):
    return dict(kind='poori_shake', at=at, dur=d, intensity=0.50)


def END(t, cx, cy, emo, text, dur=2.80):
    return dict(aud=[], tail=dur, v=[(t, cx, cy, Z_FULL_CAM, None, cx)], slowmo=60.0, nocaps=True, fx=[
        dict(kind='deagend', at=0.0, dur=dur),
        dict(kind='overlay', at=0.0, dur=dur, src='xs/overlays/snow.mp4', opacity=0.22, mode='deagend'),
        dict(kind='deagend_text', at=0.0, dur=dur, src=E + emo, text=text,
             preset='deagzzz_ending_gold_sweep', size=68, y=960, echo=True)])

SEGS = [
    # 0 HOOK: lightning hits -> "Oh crap, well I can F*CKING FLY."
    T(8.05, 12.10, fx=[
        dict(kind='title', at=0.0, dur=3.20, text='HE HAD NO IDEA WHAT THIS DOES',
             src=E + '1f633.png', preset='deagzzz_yellow_shine', size=44, y=264),
    ]),
    T(12.10, 16.10),                  # 1 flying -> "What the?" -> "That's me, Caedrel! That's me!"
    T(16.10, 17.55, fx=[              # 2 "Slam the ground" x3 -> count 1-2-3
        dict(kind='count', at=0.05, dur=1.50, x=835, y=1240, size=86,
             items=[[0.00, '1', 'deagzzz_money_lime'], [0.55, '2', 'deagzzz_pink_italic'], [0.94, '3', 'deagzzz_cyan_italic']]),
    ]),
    T(17.55, 19.50),                  # 3 "BANG!" slam -> "Oh my god."
    # 4 INSTANT REPLAY of the slam, half speed, no game audio
    dict(aud=[], tail=2.00, v=[(17.30, 1280, 720, Z_FULL_GAME, None)], slowmo=2.0, split=SPLIT_T, float=False, zoom=0.0,
         nocaps=True, fx=[dict(kind='action', at=0.0, dur=2.00, text='*INSTANT REPLAY*', color='#ff3b3b', font='rubik', anim='pop', y=1260)]),
    END(19.50, 268, 585, '1f480.png', 'THIS IS TOO OP!!'),
]
END_SEG = len(SEGS) - 1


def _dur(S):
    return sum(b - a for a, b in S.get('aud', [])) + S.get('tail', 0.0)


_T0 = [0.0]
for _S in SEGS: _T0.append(_T0[-1] + _dur(_S))
END_T = _T0[END_SEG]
MUSIC['start'] = round(91.95 - END_T, 3)        # song drop on the ending's first frame
MUSIC['boost']['seg'] = END_SEG

# caption colours rotate per line (not all yellow)
_P = ['deagzzz_white_yellow_accent', 'deagzzz_red_stroke_lime', 'deagzzz_cyan_italic', 'deagzzz_pink_italic',
      'deagzzz_money_lime']   # never split_green_red / flag_tricolor (user: looks like the Italy flag)
CAP_OVERRIDES = [dict(t0=round(_T0[i], 3), t1=round(_T0[i + 1], 3), preset=_P[i % len(_P)], track=False)
                 for i in range(END_SEG)]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=MI + 'vine_boom.mp3', seg=3, off=0.06, ss=0.06, len=0.90, vol=0.28),   # BANG (slam)
    dict(src=MI + 'camera_flash.mp3', seg=END_SEG, off=0.00, len=0.45, vol=0.24),
]
AUTO_FX = False
AUTO_SFX = False
