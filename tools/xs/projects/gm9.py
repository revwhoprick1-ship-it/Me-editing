"""DeagzGaming -> gm9 (Reach: Ohnepixel x Caedrel): Caedrel finds the INFINITE Last Gasp Pistol in the Infinity Tower and asks Ohnepixel for it.
"""
NAME = 'gm9'
SRC = 'footage/gaming/pistol.mp4'
SRC_STATIC = 'xs/gm9_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'unsharp=7:7:1.0:5:5:0'   # no colour grade; light sharpen only
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'freeze on the INFINITE pistol (fixed on screen in a still frame -> ring sits exactly on it) + white flash + shutter, right after he screams INFINITY'

STEMS = [('footage/gaming/pistol_stem.wav', 0.0, 33.0)]
WORDS = [('footage/gaming/pistol_hand.words.json', 0.0)]   # hand-timed from loudness peaks
CENSOR = {'FUCK': 'F*CK', 'FUCK?': 'F*CK?', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {'INFINITY TOWER': 'pink', 'GOLD': 'pink', 'PURPLE': 'pink', 'NEVER': 'pink', 'INFINITY': 'pink',
          'REVOLVER': 'pink', 'OHNEPIXEL': 'pink', 'USE': 'pink', 'IT': 'pink'}   # accent words (r3 presets colour them)
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ['OH', 'WAIT', 'GOLD', "I'VE", 'INFINITY', 'POWERFUL', 'OHNEPIXEL', 'USE']

CAP_Y = 930
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

MUSIC = dict(src='public/music/joyful-chess-slowed.mp3', start=0.0, rate=1.0, rel_db=-9.0, fade_out=0.40,
             boost=dict(seg=0, off=0.0, db=1.5, bass_db=1.0))
DUCK = False
SFX_NORM = True

Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74
ENTER = [None]

# pistol.mp4 facecam is smaller: [0..450]x[430..736]; gameplay right of it
SPLIT_T = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=610, y0=120, x1=2290, y1=1240, zoom=1.0, push=0.02),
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
    # 0 HOOK: "Wait, I'm in the infinity tower, oh wait,"
    T(11.80, 14.10, fx=[
        dict(kind='action', at=0.0, dur=3.00, text='*WHAT IS INSIDE THE INFINITY TOWER??*',
             color='#ffffff', font='rubik', anim='pop', size=54, y=1535),
    ]),
    T(14.25, 17.25, fx=[              # 1 "gold, gold, gold, oh my god" -> gold flash + cha-ching on the 3rd gold
        dict(kind='wash', at=1.95, dur=0.45, color='#ffd21f', intensity=0.75),
    ]),
    T(17.55, 19.20, fx=[              # 2 "wait, PURPLE? I've never seen that." -> purple flash + "wait a minute"
        dict(kind='wash', at=0.25, dur=0.45, color='#b026ff', intensity=0.75),
    ]),
    T(20.80, 21.80),                  # 3 "INFINITY!"
    # 4 UNIQUE: freeze on the pistol (still frame -> ring exactly on it), white flash + shutter
    dict(aud=[], tail=1.30, v=[(21.30, 1450, 720, Z_FULL_GAME, None, 1450)], slowmo=45.0, nocaps=True, float=False, zoom=0.03, fx=[
        dict(kind='whiteflash', at=0.0, dur=0.15),
        dict(kind='circle', at=0.06, dur=1.24, okeys=[[0.0, 395, 860], [1.24, 395, 860]], rx=230, ry=140, color='#ff1f1f'),
    ]),
    T(22.05, 24.80),                  # 5 "Powerful revolver, oh my god, Ohnepixel, can I have it?" -> riser
    T(26.10, 27.30, fx=[              # 6 "Yeah, yeah, yeah, yeah, use it." -> green flash + yessir
        dict(kind='wash', at=0.05, dur=0.45, color='#24ff18', intensity=0.75),
    ]),
    END(27.30, 290, 620, '1f62d.png', '*OHNEPIXEL IS THE GOAT*'),
]
END_SEG = len(SEGS) - 1
FACE_SEG = -1


def _dur(S):
    return sum(b - a for a, b in S.get('aud', [])) + S.get('tail', 0.0)


_T0 = [0.0]
for _S in SEGS: _T0.append(_T0[-1] + _dur(_S))
END_T = _T0[END_SEG]
MUSIC['start'] = round(91.95 - END_T, 3)        # song drop on the ending's first frame
MUSIC['boost']['seg'] = END_SEG

# caption colours rotate per line (not all yellow)
_P = ['deagzzz_r3_white_pink', 'deagzzz_r3_red_orange', 'deagzzz_r3_white_cyan', 'deagzzz_r3_red_outline',
      'deagzzz_r3_red_outline', 'deagzzz_r3_white_pink', 'deagzzz_r3_pink_cyan']   # ref3 caption family   # never split_green_red / flag_tricolor (user: looks like the Italy flag)
CAP_OVERRIDES = [dict(t0=round(_T0[i], 3), t1=round(_T0[i + 1], 3), preset=_P[i % len(_P)], track=False)
                 for i in range(END_SEG)]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=MI + 'awkward_moment.mp3', seg=0, off=0.00, len=1.49, vol=0.30),            # awkward SFX at the start (every video)
    dict(src=VP + 'cha_ching_money.mp3', seg=1, off=1.95, len=1.00, vol=0.28),          # 3rd gold
    dict(src=VP + 'wait_a_minute_who_are_you.mp3', seg=2, off=0.05, len=1.40, vol=0.30),# "wait, purple?"
    dict(src=MI + 'camera_shutter.mp3', seg=4, off=0.00, len=0.46, vol=0.34),           # freeze on the pistol
    dict(src=MI + 'riser.mp3', seg=5, off=0.60, len=2.10, vol=0.22),                    # build to "can I have it?"
    dict(src=VP + 'yessir.mp3', seg=6, off=0.80, len=1.00, vol=0.28),                   # "use it"
    dict(src=MI + 'camera_flash.mp3', seg=END_SEG, off=0.00, len=0.45, vol=0.24),
]
AUTO_FX = False
AUTO_SFX = False
