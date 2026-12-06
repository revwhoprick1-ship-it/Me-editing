"""Marlon x Botswana b2 (VVER2 + feedback): hippo comes at the boat, elephant stares him down, guide: diamonds fund wildlife and
education. No opening effect, title on top, captions bottom, few SFX, no end card (ends mid-moment so it loops)."""
NAME = 'b2'
SRC = 'footage/marlon2/vlog.mp4'
SRC_STATIC = 'xs/botsvlog.mp4'
VH = 1080
GRADE = "curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.06:saturation=1.08:gamma=0.98,vibrance=intensity=0.14,cas=strength=0.85,unsharp=5:5:0.9:5:5:0"
STEMS = [('footage/marlon2/sep/htdemucs/boat/vocals.wav', 2268.0, 150.0)]
WORDS = [('footage/marlon2/vlog.words.json', 0.0)]
CENSOR = {'SHIT': 'SH*T'}
FIX = {'SEE YOUR HIP-BALL': 'SEE THE HIPPO', 'FREELY': 'REALLY', 'CONVERSATION': 'CONSERVATION', 'CONVERSATION,': 'CONSERVATION,'}
COLORS = {'HIPPO': 'yellow', 'CLIMB': 'red', 'BOAT.': 'red', 'GG': 'red', 'DISAPPEARED.': 'cyan', 'ME': 'yellow', 'RESPECT': 'green',
          'DIAMOND': 'cyan', 'DIAMONDS.': 'cyan', 'DIAMONDS': 'cyan', 'EDUCATION': 'green', 'WILDLIFE': 'green', 'CONSERVATION': 'green',
          'GOOD': 'green', 'CROCODILE': 'yellow'}
LINE_CHARS = 20
CAP_Y = 1420
MUSIC = dict(src='footage/xstariix/songs/funkab.mp3', start=58.5, rate=0.95, vol=0.12)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1295
HIPPO = [[0, 870, 495], [1, 810, 660], [2, 810, 675], [3, 765, 645], [4, 745, 636], [5, 714, 645], [7, 675, 675], [7.8, 670, 675]]
HIPPO_X = [[t, x] for t, x, _ in HIPPO]
SEGS = [
  dict(aud=[(2274.97, 2282.75, 'pin_in', 'pin_out')], v=[(2291.6, HIPPO_X, 620, 1.5)],
       fx=[dict(kind='circle', at=0.0, dur=7.78, keys=HIPPO, rx=95, ry=60),
           dict(kind='action', at=2.6, dur=2.8, text='*HIPPO INCOMING*', color=R, y=AY), dict(kind='flash', at=6.7, dur=0.75, color=R)]),
  dict(aud=[(2342.60, 2350.55, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=3.2, text='*THE ELEPHANT LOCKED IN*', color=Y, y=AY), dict(kind='flash', at=5.4, dur=0.55, color=G)]),
  dict(aud=[(2364.15, 2374.45, 'pin_in', 'pin_out')], v=[(2364.30, 'face', 540, 1.0)],  # start on the camera cut (no 4-frame Marlon flash)
       fx=[dict(kind='action', at=5.6, dur=4.6, text='*DIAMONDS PROTECT ALL THIS*', color=C, y=AY)]),
  dict(aud=[(2406.80, 2410.95, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)]),
]
GLOBAL_FX = [dict(kind='title', f0=0, text='MARLON VS A HIPPO | IN ~BOTSWANA', color='yellow', y=200)]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'vineboom.mp3', seg=0, off=6.7, len=1.2, vol=0.4),
       dict(src=X + 'ding.mp3', seg=2, off=5.4, len=0.55, vol=0.35)]
SFX += [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.3) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = False
ENTER = ['bw', 'white']
