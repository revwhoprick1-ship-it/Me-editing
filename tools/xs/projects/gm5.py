"""DeagzGaming -> gm5: "Where?" two campers on the highest floor, "LAN party with chicken nuggets from mom"."""
NAME = 'gm5'
SRC = 'footage/gaming/where.mp4'
SRC_STATIC = 'xs/gm5_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: no colour grade
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'nuggets line: "chicken NUGGETS from mom!" gets the only hit (punch zoom + bonk), the payoff of the climb'

STEMS = [('footage/gaming/where_stem.wav', 0.0, 14.7)]
WORDS = [('footage/gaming/where_hand.words.json', 0.0)]   # hand-timed from loudness peaks
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ['PING', 'UPSTAIRS', 'LIKE', "THEY'RE", 'AND THEY', 'YO']

CAP_Y = 930
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

MUSIC = dict(src='public/music/eclipser.mp3', start=0.0, rate=1.0, rel_db=-3.5, fade_out=0.40,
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
    # 0 HOOK: "There's two people up there. Ping it! Ping it!"
    T(2.20, 4.15, fx=[
        dict(kind='title', at=0.0, dur=2.90, text='THEY WERE CAMPING THE HIGHEST FLOOR',
             src=E + '1f440.png', preset='deagzzz_yellow_shine', size=44, y=264),
    ]),
    T(4.88, 7.10, fx=[PZ(1.79)]),     # 1 "Upstairs!" x4 (hit only on the 4th)
    T(8.05, 10.25),                   # 2 "Like highest floor! They're literally camping!"
    T(10.40, 12.80, fx=[PZ(1.70), SH(1.70, 0.40)]),   # 3 LAN party ... chicken NUGGETS from mom!
    T(12.88, 13.95),                  # 4 "Yo, be careful up there!"
    END(13.95, 234, 626, '1f62d.png', '*NUGGETS FROM MOM*'),
]
END_SEG = len(SEGS) - 1


def _dur(S):
    return sum(b - a for a, b in S.get('aud', [])) + S.get('tail', 0.0)


_T0 = [0.0]
for _S in SEGS: _T0.append(_T0[-1] + _dur(_S))
END_T = _T0[END_SEG]
MUSIC['start'] = round(12.6 - END_T, 3)        # song drop on the ending's first frame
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
    dict(src=VP + 'bonk.mp3', seg=3, off=1.70, ss=0.0, len=0.60, vol=0.35),
    dict(src=MI + 'camera_flash.mp3', seg=END_SEG, off=0.00, len=0.45, vol=0.24),
]
AUTO_FX = False
AUTO_SFX = False
