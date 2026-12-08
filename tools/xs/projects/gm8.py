"""DeagzGaming -> gm8 (re-edit of gm1 "Come in my bubble", SUSSY): every callout sounds wrong out of context.
"""
NAME = 'gm8'
SRC = 'footage/gaming/bubble.mp4'
SRC_STATIC = 'xs/gm8_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: no colour grade
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'freeze on the literal Shield Bubble with a ring + *HE MEANT THIS* (proves the innocent meaning right after the sus hook)'

STEMS = [('footage/gaming/bubble_stem.wav', 0.0, 32.35)]
WORDS = [('footage/gaming/bubble_hand.words.json', 0.0)]   # hand-timed from loudness peaks
CENSOR = {'FUCK': 'F*CK', 'FUCK?': 'F*CK?', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ['COME IN', "I'M", 'NICE', "HE'S", 'ONE', 'WHERE', 'ON TOP']

CAP_Y = 930
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

MUSIC = dict(src='public/music/blue-yung-kai.mp3', start=0.0, rate=1.0, rel_db=-9.0, fade_out=0.40,
             boost=dict(seg=0, off=0.0, db=1.5, bass_db=1.0))
DUCK = False
SFX_NORM = True

Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74
ENTER = [None]

# bubble.mp4 facecam is smaller: [0..450]x[430..736]; gameplay right of it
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
    # 0 HOOK: "Come in my bubble, come in my bubble."
    T(7.28, 8.42, fx=[
        dict(kind='action', at=0.0, dur=3.00, text="*HE DIDN'T HEAR HOW THIS SOUNDED*",
             color='#ffffff', font='rubik', anim='pop', size=58, y=1535),
        dict(kind='wash', at=0.86, dur=0.45, color='#ff28c8', intensity=0.75),      # 2nd "bubble": pink flash + sus
    ]),
    # 1 UNIQUE: freeze on the actual Shield Bubble, ring + *HE MEANT THIS*
    dict(aud=[], tail=1.80, v=[(3.40, 1780, 720, Z_FULL_GAME, None, 1780)], slowmo=45.0, nocaps=True, float=False, zoom=0.03, fx=[
        dict(kind='whiteflash', at=0.0, dur=0.15),
        dict(kind='spotlight', at=0.04, dur=1.74, x=460, y=620, rx=385, ry=195, dim=0.56, feather=18),
        dict(kind='circle', at=0.08, dur=1.70, okeys=[[0.0, 460, 620], [1.70, 460, 620]], rx=345, ry=175, color='#29FFFD'),
        dict(kind='action', at=0.12, dur=1.66, text='*HE MEANT THIS*', color='#24ff18', font='rubik', anim='pop', size=68, y=1145),
    ]),
    T(8.62, 10.48),                   # 2 "I'm getting shot. Come in my bubble."
    T(10.85, 11.70),                  # 3 "Nice, I have one more bubble."
    T(14.95, 17.30, fx=[              # 4 "Inside, inside. He's INSIDE, come here. Inside, inside."
        dict(kind='wash', at=0.67, dur=0.45, color='#ff1f1f', intensity=0.80),     # red flash + vine boom on "He's INSIDE"
    ]),
    T(19.40, 20.82, fx=[              # 5 "One dead, one more, one more." (green flash + ding on the kill)
        dict(kind='wash', at=0.24, dur=0.45, color='#24ff18', intensity=0.75),
    ]),
    T(22.00, 22.62),                  # 6 "Caitlyn, please."
    T(25.25, 26.70),                  # 7 "Where, where, where, where?" -> "On top,"
    # 8 "...on top." -> cut to his face full screen, slow push-in, vine boom + among us sus
    dict(aud=[(26.70, 27.12)], nosnap=True, v=[(26.70, 265, 615, Z_FULL_CAM, None)], float=False, zoom=0.06, fx=[]),
    T(29.10, 30.60),                  # 9 "On top, ON TOP!" (spectating) -> riser into the ending
    END(31.12, 152, 615, '1f62d.png', '*HE MEANT THE GAME*'),
]
END_SEG = len(SEGS) - 1


def _dur(S):
    return sum(b - a for a, b in S.get('aud', [])) + S.get('tail', 0.0)


_T0 = [0.0]
for _S in SEGS: _T0.append(_T0[-1] + _dur(_S))
END_T = _T0[END_SEG]
MUSIC['start'] = round(58.28 - END_T, 3)        # song drop on the ending's first frame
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
    dict(src=MI + 'awkward_moment.mp3', seg=0, off=0.00, len=1.49, vol=0.30),            # awkward SFX at the start (every video)
    dict(src=VP + 'among_us_sus.mp3', seg=0, off=0.86, ss=0.02, len=1.20, vol=0.28),    # 2nd "bubble"
    dict(src=MI + 'camera_shutter.mp3', seg=1, off=0.00, len=0.46, vol=0.34),           # freeze
    dict(src=MI + 'pop_bubble.mp3', seg=1, off=0.12, len=0.35, vol=0.30),               # ring pops on the bubble
    dict(src=MI + 'vine_boom.mp3', seg=4, off=0.67, ss=0.06, len=0.90, vol=0.30),       # "He's INSIDE"
    dict(src=VP + 'correct_ding.mp3', seg=5, off=0.24, len=0.60, vol=0.26),             # kill
    dict(src=MI + 'vine_boom.mp3', seg=8, off=0.00, ss=0.06, len=0.90, vol=0.30),       # face cut "on top"
    dict(src=MI + 'riser.mp3', seg=9, off=0.00, len=1.50, vol=0.22),                    # riser into the ending
    dict(src=MI + 'camera_flash.mp3', seg=END_SEG, off=0.00, len=0.45, vol=0.24),
]
AUTO_FX = False
AUTO_SFX = False
