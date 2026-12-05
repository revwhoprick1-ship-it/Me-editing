"""deagzzz-style test (Neon upgrade). CoCo Jones (ClipFarm, new vlog only): she tries a 'cool transition' -> it actually works -> 'it's gonna eat in the edit'.
VVER2 + feedback: no opening effect, title on top, captions bottom, few SFX, music auto-levelled under the voice."""
NAME = 'c2'
SRC = 'footage/coco/tr.mov'
SRC_STATIC = 'xs/coco_tr.mov'
SRC_W, SRC_H = 2560, 1440
VH = 1440
GRADE = "deagzzz"
STEMS = [('footage/coco/sep/htdemucs/tr/vocals.wav', 0.0, 24.0)]
WORDS = [('footage/coco/tr.words.json', 0.0)]
CENSOR = {}
FIX = {}
COLORS = {'TRANSITIONS': 'pink', 'TRANSITION.': 'pink', 'EAT': 'red_outline', 'EDIT.': 'red_outline', 'GLAM': 'yellow', 'CUTE.': 'pink', 'RHYMED.': 'cyan', 'READY?': 'yellow'}
LINE_CHARS = 20
CAP_Y = 1440
MUSIC = dict(src='footage/xstariix/songs/lilboo.mp3', start=20.0, rate=1.0, rel_db=-9)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1320
SEGS = [
  dict(aud=[(1.20, 12.40, 'pin_in', 'pin_out')], v=[('sync', 'face', 640, 1.0)],
       float=True,
       fx=[dict(kind='label', at=1.6, dur=1.8, track='face', offset=[0, -260], text='COCO JONES', color='pink'),
           dict(kind='whiteflash', at=8.40, dur=0.30),
           dict(kind='action', at=8.45, dur=1.4, text='*TRANSITION*', color=Y, anim='pop', shake=True, y=AY)]),
  dict(aud=[(14.50, 22.62, 'pin_in', 'pin_out')], v=[('sync', 'face', 640, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.3, text='*IT ACTUALLY ATE*', color=Y, anim='pop', hueShift=85, y=AY)]),
]
GLOBAL_FX = [dict(kind='title', f0=0, text='COCO JONES TRIED THE | ^TRANSITION ~TREND', color='pink', y=200)]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'swoosh.mp3', seg=0, off=8.3, len=0.4, vol=0.4),
       dict(src=X + 'camflash.mp3', seg=0, off=8.40, len=0.5, vol=0.4),
       dict(src=X + 'keys.mp3', seg=1, off=0.0, len=0.7, vol=0.3)]
AUTO_SFX = False
ENTER = ['white']
