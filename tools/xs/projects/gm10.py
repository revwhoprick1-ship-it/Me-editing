"""DeagzGaming -> gm10 (Thor re-edit, 40/60 split, boxed seam hook, r3 approved captions)
Based on gm3 (Claude): Caedrel tries to lift Thor's hammer ("You're not yet worthy!").
Two POVs of the same moment: thor.mp4 (Caedrel) + marvel.mp4 (friend). marvel_t = thor_t + 4.94 (audio cross-correlation).
Audio = thor stem the whole time; the picture SWITCHES between both POVs on every "Huts!" / "come on".
Near-lift lightning -> freeze + "ahhh almost almost" meme SFX -> "no no no" -> deagend.
"""
NAME = 'gm10'
SRC = 'footage/gaming/thor.mp4'
SRC_STATIC = 'xs/gm10_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: no colour grade
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'switch switch: the split screen flips between Caedrel\'s POV and his friend\'s POV on every "Huts!" and "come on", then the near-lift freezes with the "ahhh almost almost" meme'

M = 'footage/gaming/marvel.mp4'
OFF = 4.94                      # marvel_t = thor_t + OFF
STEMS = [('footage/gaming/thor_stem.wav', 0.0, 45.0)]
WORDS = [('footage/gaming/thor_hand.words.json', 0.0)]   # hand-timed from thor's own audio
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ["YOU'RE NOT", 'IT HAS', 'WATCH', 'DO IT', 'COME ON', "I CAN'T", 'ALMOST', 'HARDER']

CAP_Y = 1250                    # middle of the footage panel (816..1680)
CAP_R3 = ['S01', 'S06', 'S20', 'S03', 'S08', 'S13', 'S17', 'S18']   # approved only
CAP_R3_SCALE = 1.10
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

# chess (deagzz-style). Beat drop 91.95 s lands on the ending's first frame (18.60 s).
MUSIC = dict(
    src='public/music/joyful-chess-slowed.mp3',
    start=73.35,
    rate=1.0,
    rel_db=-9.0,
    fade_out=0.40,
    boost=dict(seg=13, off=0.0, db=1.5, bass_db=1.0),
)
DUCK = False
SFX_NORM = True

Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74              # full-bleed thor facecam inside [0..602]x[414..819]
ENTER = [None]

# thor.mp4: facecam [0..602]x[414..819]; gameplay right of it, Caedrel's character ~ (1360, 710)
SPLIT_T = dict(
    top=dict(x0=2, y0=440, x1=596, y1=757, zoom=1.0, push=0.03),          # 1.875:1
    bot=dict(x0=613, y0=120, x1=2147, y1=1347, cx=1380, cy=720, zoom=1.0, push=0.02),   # 1.25:1
    ratio=0.40, bar=10, barColor='#ffffff',
)
# marvel.mp4: small facecam [0..350]x[0..390]; burned-in subtitles near y 1380, so crop stays above 1350
SPLIT_M = dict(   # friend's cam is too tall for 3:2: show ALL of it, centred over a blurred copy (fit='contain')
    top=dict(x0=2, y0=2, x1=346, y1=386, fit='contain', zoom=1.0, push=0.0),
    bot=dict(x0=620, y0=150, x1=2020, y1=1270, zoom=1.0, push=0.02),     # 1.25:1
    ratio=0.40, bar=10, barColor='#ffffff',
)

E = 'xs/emoji/'


def T(a, b, fx=None, **kw):     # thor POV split (Caedrel)
    return dict(aud=[(a, b)], nosnap=True, v=[('sync', 1280, 720, Z_FULL_GAME, None)],
                split=SPLIT_T, float=False, zoom=0.0, fx=fx or [], **kw)


def MV(a, b, fx=None, **kw):    # friend's POV split, same moment, same (thor) audio
    return dict(aud=[(a, b)], nosnap=True, src=M, v=[(a + OFF, 1280, 720, Z_FULL_GAME, b - a)],
                split=SPLIT_M, float=False, zoom=0.0, fx=fx or [], **kw)


def PZ(at):   # punch zoom: ONLY real key words (WORTHY, HUSS #3, ALMOST)
    return dict(kind='poori_zoom', at=at, dur=0.40, mode='elastic', fromScale=1.10, toScale=1.0, intensity=0.50)


def SH(at, d=0.45):
    return dict(kind='poori_shake', at=at, dur=d, intensity=0.50)


SEGS = [
    # 0 HOOK "Pick it up."
    T(3.20, 3.85),
    # 1 game: "You're not yet worthy!" / "It has called me a random!"
    T(6.05, 8.30, fx=[PZ(0.55), dict(kind='wash', at=0.55, dur=0.45, color='#ffd21f', intensity=0.50)]),
    # 2 SWITCH after "random!" -> friend's POV: "Watch this, watch this."
    MV(8.30, 9.45),
    # 3 "Do it."
    T(10.40, 10.85),
    # 4-6 "Huss!" x3, POV switch on every one
    T(11.95, 12.50),
    MV(13.25, 13.80),
    T(15.30, 15.92, fx=[PZ(0.10), SH(0.10), dict(kind='wash', at=0.10, dur=0.40, color='#3fa9ff', intensity=0.55)]),
    # 7-10 "Come on, come on..." switch switch
    MV(15.95, 16.55),
    T(16.65, 17.27),
    MV(17.27, 17.72),
    T(17.72, 18.10),
    # 11 "Ah!"
    T(21.15, 21.90, fx=[dict(kind='r3text', at=0.0, dur=0.75, text='*HE FELT IT*', r3='S21', r3scale=1.10, y=1250)]),
    # 12 friend's POV: "I can't do it, I can't do it."
    MV(22.95, 24.15),
    # 13 "Faster, harder? ... No, no, no, almost!" — plays live
    T(35.05, 38.40, fx=[PZ(2.59), SH(2.59), dict(kind='wash', at=2.59, dur=0.45, color='#ff1f1f', intensity=0.55)]),
    # 16 deagend on Caedrel's face (centred), chess drop on frame 0
    dict(aud=[], tail=2.80, v=[(38.40, 184, 618, Z_FULL_CAM, None, 184)], slowmo=60.0, nocaps=True,
         fx=[
             dict(kind='deagend', at=0.0, dur=2.80),
             dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.22, mode='deagend'),
             dict(kind='deagend_text', at=0.0, dur=2.80, src=E + '1f62d.png',
                  text='*NOT YET WORTHY*', r3='S23', r3scale=1.15, preset='deagzzz_ending_gold_sweep', size=68, y=960, echo=True),
         ]),
]
END_SEG = len(SEGS) - 1


def _dur(S):
    return sum(b - a for a, b in S.get('aud', [])) + S.get('tail', 0.0)


_T0 = [0.0]
for _S in SEGS: _T0.append(_T0[-1] + _dur(_S))
END_T = _T0[END_SEG]
MUSIC['start'] = round(91.95 - END_T, 3)        # chess beat drop on the ending's first frame
MUSIC['boost']['seg'] = END_SEG

# caption colours rotate per line (not all yellow)
_P = ['deagzzz_white_yellow_accent', 'deagzzz_red_stroke_lime', 'deagzzz_cyan_italic', 'deagzzz_pink_italic',
      'deagzzz_money_lime']   # never split_green_red / flag_tricolor (user: looks like the Italy flag)
CAP_OVERRIDES = [dict(t0=round(_T0[i], 3), t1=round(_T0[i + 1], 3), preset=_P[i % len(_P)], track=False)
                 for i in range(END_SEG)]

HOOK = 'bro really thought|he was {#e8170e:WORTHY} 💀'
GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
    dict(kind='seamhook', f0=0, f1=int(round(END_T * FPS)), text=HOOK, y=816, size=56),   # gone on the ending     # boxed hook on the seam, whole video
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=MI + 'awkward_moment.mp3', seg=0, off=0.00, len=1.49, vol=0.30),   # every video
    dict(src=MI + 'whoosh_fast.mp3', seg=1, off=0.50, len=0.50, vol=0.22),      # WORTHY gold flash
    dict(src=MI + 'riser.mp3', seg=13, off=0.50, len=2.10, vol=0.22),          # build into "almost!"
    dict(src=VP + 'punch.mp3', seg=4, off=0.11, ss=2.02, len=0.55, vol=0.40),   # HUSS 1
    dict(src=VP + 'punch.mp3', seg=5, off=0.11, ss=2.02, len=0.55, vol=0.45),   # HUSS 2
    dict(src=VP + 'punch.mp3', seg=6, off=0.08, ss=2.02, len=0.55, vol=0.50),   # HUSS 3
    dict(src=MI + 'vine_boom.mp3', seg=6, off=0.10, ss=0.06, len=0.90, vol=0.30),   # last HUSS
    dict(src=MI + 'impact_thud.mp3', seg=13, off=2.59, len=0.70, vol=0.30),          # ALMOST red flash
    dict(src=MI + 'camera_flash.mp3', seg=END_SEG, off=0.00, len=0.45, vol=0.24),
]
AUTO_FX = False
AUTO_SFX = False
