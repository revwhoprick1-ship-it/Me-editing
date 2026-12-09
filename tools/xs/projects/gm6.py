"""DeagzGaming -> gm6 (Reach: Ohnepixel x Caedrel, Fortnite Dec 7 co-stream): "You have a grenade?" -> first kill -> "where's the other guy?" -> cannon up -> ENEMY TEAM WIPED, "Nice Caedrel! Teamwork!"
Hook = open question (is the last guy safe on top?), answered only by the team wipe at the end.
"""
NAME = 'gm6'
SRC = 'footage/gaming/granade.mp4'
SRC_STATIC = 'xs/gm6_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: no colour grade
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'deagzz moments: *FIRES HIMSELF UP* on the cannon, tracked red ring on the last guy on top, *INSTANT REPLAY* of the team wipe at half speed'

STEMS = [('footage/gaming/granade_stem.wav', 0.0, 49.1)]
WORDS = [('footage/gaming/granade_hand.words.json', 0.0)]   # hand-timed from loudness peaks
CENSOR = {'FUCK': 'F*CK', 'FUCK?': 'F*CK?', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ['YOU HAVE', "I'M", 'I HAVE', 'BUT', 'HIS', 'WE ONLY', 'HERE', 'NICE', 'TEAMWORK', 'WE NEED', 'I CAN']

CAP_Y = 930
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

MUSIC = dict(src='public/music/funk-do-balkan.mp3', start=0.0, rate=1.0, rel_db=-9.0, fade_out=0.40,
             boost=dict(seg=0, off=0.0, db=1.5, bass_db=1.0))
DUCK = False
SFX_NORM = True

Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74
ENTER = [None]

# facecam [0..602]x[414..819] (same layout as Caedrel); gameplay right of it
SPLIT_T = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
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
    # 0 HOOK: "Caedrel, what do we do? You have a grenade? I'm gonna fire us up."
    T(0.80, 4.55, fx=[
        dict(kind='title', at=0.0, dur=3.20, text='THE LAST TEAM THOUGHT THEY WERE SAFE UP THERE',
             src=E + '1f440.png', preset='deagzzz_yellow_shine', size=42, y=264),
    ]),
    T(6.30, 8.70),                    # 2 "We can't go up there." / "I have a bubble, calm down."
    T(9.10, 16.90),                   # 3 launch "What the F*CK?" -> bubble, knock -> "Nice, he's dead. But his teammate is gonna come."
    T(23.50, 24.35),                  # 4 "Where's the other guy?"
    T(25.55, 26.65),                  # 5 "We only killed one, right?"
    T(31.90, 32.85),                  # 6 "Let's find the other guy, bro."
    T(34.10, 38.05, fx=[              # 7 "Maybe he's still on top." -> cannon -> "Here he is!" (red ring on him)
        dict(kind='action', at=0.0, dur=1.00, text='*FIRES HIMSELF UP*', color='#ffe14d', font='rubik', anim='pop', y=1260),
        dict(kind='circle', at=1.067, dur=0.61, okeys=[[0.0, 96.9, 1265.1], [0.017, 86.2, 1256.8], [0.033, 75.4, 1247.9], [0.05, 64.7, 1232.4], [0.067, 52.7, 1205.6], [0.083, 42.6, 1178.8], [0.1, 30.0, 1146.7], [0.117, 16.3, 1126.4], [0.133, 12.0, 1124.6], [0.15, 15.6, 1126.4], [0.167, 36.9, 1135.3], [0.183, 80.4, 1150.7], [0.2, 171.4, 1180.5], [0.217, 226.2, 1200.1], [0.233, 332.7, 1246.6], [0.25, 401.8, 1287.1], [0.267, 450.7, 1325.2], [0.283, 475.1, 1358.0], [0.3, 475.1, 1384.8], [0.317, 460.2, 1406.2], [0.333, 454.8, 1415.2], [0.35, 456.6, 1422.3], [0.367, 465.5, 1427.7], [0.383, 479.8, 1430.1], [0.4, 495.3, 1430.7], [0.417, 503.0, 1428.3], [0.433, 503.0, 1428.3], [0.45, 510.2, 1418.8], [0.467, 513.8, 1411.7], [0.483, 517.3, 1406.3], [0.5, 518.5, 1392.6], [0.517, 510.2, 1376.5], [0.533, 485.1, 1356.2], [0.55, 429.1, 1335.9]],  # template-tracked on source frames
             rx=70, ry=90, color='#ff1f1f'),
    ]),
    T(38.05, 39.90),                  # 8 ENEMY TEAM WIPED: "130! Nice Caedrel! Teamwork!"
    # 9 INSTANT REPLAY of the wipe, half speed, no game audio
    dict(aud=[], tail=2.00, v=[(37.70, 1280, 720, Z_FULL_GAME, None)], slowmo=2.0, split=SPLIT_T, float=False, zoom=0.0,
         nocaps=True, fx=[dict(kind='action', at=0.0, dur=2.00, text='*INSTANT REPLAY*', color='#ff3b3b', font='rubik', anim='pop', y=1260)]),
    T(40.95, 44.45),                  # 10 "Heal, heal, heal! We need heals!" (standing in fire) "I can heal you."
    END(44.45, 252, 626, '1f480.png', '*CASUAL TEAMWORK*'),
]
END_SEG = len(SEGS) - 1


def _dur(S):
    return sum(b - a for a, b in S.get('aud', [])) + S.get('tail', 0.0)


_T0 = [0.0]
for _S in SEGS: _T0.append(_T0[-1] + _dur(_S))
END_T = _T0[END_SEG]
MUSIC['start'] = round(41.3 - END_T, 3)        # song drop on the ending's first frame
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
    dict(src=MI + 'vine_boom.mp3', seg=7, off=1.42, ss=0.06, len=0.90, vol=0.28),   # TEAMWORK (payoff)
    dict(src=MI + 'camera_flash.mp3', seg=END_SEG, off=0.00, len=0.45, vol=0.24),
]
AUTO_FX = False
AUTO_SFX = False
