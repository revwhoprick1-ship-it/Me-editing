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

UNIQUE = 'colour flashes + meme SFX on the real beats: white flash on the lightning, green flash + "to infinity and beyond" on FLY, riser into the slams, red flash + explosion on BANG, full-face cut on "Oh my god"'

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
        dict(kind='title', at=0.0, dur=3.20, text='THE NEW ITEM IN FORTNITE CAN DO THIS?',
             src=E + '1f633.png', preset='deagzzz_yellow_shine', size=44, y=264),
        dict(kind='whiteflash', at=0.12, dur=0.30),                       # [A] lightning hit: white flash + shock
        dict(kind='wash', at=3.57, dur=0.50, color='#24ff18', intensity=0.80),   # [B] "FLY!" green flash + to infinity and beyond
    ]),
    T(12.10, 16.10),                  # 1 flying -> "What the?" -> "That's me, Caedrel! That's me!"
    T(16.10, 17.55),                  # 2 "Slam the ground" x3  [C] riser builds under it
    T(17.55, 18.65, fx=[              # 3 "BANG!"  [D] red flash + explosion + one real shake on the impact
        dict(kind='wash', at=0.06, dur=0.50, color='#ff1f1f', intensity=0.85),
        dict(kind='poori_shake', at=0.06, dur=0.45, intensity=0.55),
    ]),
    # 4 [E] "Oh my god." -> cut to his face full screen, slow push-in, vine boom
    dict(aud=[(18.65, 19.50)], nosnap=True, v=[(18.65, 268, 585, Z_FULL_CAM, None)], float=False, zoom=0.06, fx=[]),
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
    dict(src=MI + 'shock.mp3', seg=0, off=0.12, len=1.00, vol=0.30),                    # [A] lightning hit
    dict(src=VP + 'to_infinity_and_beyond.mp3', seg=0, off=3.45, len=1.60, vol=0.32),   # [B] takes off
    dict(src=MI + 'riser.mp3', seg=2, off=0.00, len=1.45, vol=0.22),                    # [C] slam build-up
    dict(src=VP + 'explosion.mp3', seg=3, off=0.06, len=1.00, vol=0.35),                # [D] BANG
    dict(src=MI + 'vine_boom.mp3', seg=4, off=0.05, ss=0.06, len=0.80, vol=0.28),       # [E] face cut
    dict(src=MI + 'camera_flash.mp3', seg=END_SEG, off=0.00, len=0.45, vol=0.24),
]
AUTO_FX = False
AUTO_SFX = False
