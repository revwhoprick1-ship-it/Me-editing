"""Marlon x Botswana (natural diamonds) clip b1, VVER2 + feedback: no effect in the first second, fixed title hook on top,
captions at the bottom, true 1080p (4K square source), few SFX. Source: campaign clips (students studio + boat safari)."""
NAME = 'b1'
SRC = 'footage/marlon2/combo.mp4'
SRC_STATIC = 'xs/botswana.mp4'
SRC_W, SRC_H = 2160, 2160
VH = 2160
GRADE = "curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.06:saturation=1.08:gamma=0.98,vibrance=intensity=0.14,cas=strength=0.6,unsharp=5:5:0.6:5:5:0"
STEMS = [('footage/marlon2/combo_vocals.wav', 0.0, 63.7)]
WORDS = [('footage/marlon2/combo.words.json', 0.0)]
CENSOR = {}
FIX = {'MAC BOOKS': 'MACBOOKS', 'MAC BOOKS AND': 'MACBOOKS AND'}
COLORS = {'FREE': 'green', 'EDUCATION': 'cyan', 'DIAMOND': 'cyan', 'DIAMONDS.': 'cyan', 'DIAMONDS': 'cyan', 'DIAMOND,': 'cyan',
          'SCHOLARSHIPS': 'green', 'MACBOOKS': 'yellow', 'COUNTRY': 'yellow', 'WILDLIFE': 'green', 'GOOD': 'green', 'HELPED': 'green'}
LINE_CHARS = 20
CAP_Y = 1420
MUSIC = dict(src='footage/xstariix/songs/blue.mp3', start=81.6, rate=0.84, vol=0.13)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1295
SEGS = [
  dict(aud=[(11.27, 21.30, 'pin_in', 'pin_out')], v=[('sync', 'face', 1080, 1.0)],
       fx=[dict(kind='flash', at=14.68 - 11.27, dur=0.55, color=G)]),
  dict(aud=[(22.94, 27.95, 'pin_in', 'pin_out')], v=[('sync', 'face', 1080, 1.0)]),
  dict(aud=[(33.29, 36.85, 'pin_in', 'pin_out')], v=[('sync', 'face', 1080, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=3.1, text='*THE SAFARI GUIDE SAID IT TOO*', color=C, y=AY)]),
  dict(aud=[(38.01, 42.40, 'pin_in', 'pin_out')], v=[('sync', 'face', 1080, 1.0)]),
  dict(aud=[(46.38, 50.95, 'pin_in', 'pin_out')], v=[('sync', 'face', 1080, 1.0)],
       fx=[dict(kind='action', at=2.4, dur=1.9, text='*SCHOLARSHIPS FROM DIAMONDS*', color=G, y=AY)]),
  dict(aud=[(61.10, 63.70, 'pin_in', 'pin_out')], v=[('sync', 'face', 1080, 1.0)], tail=0.4,
       fx=[dict(kind='flash', at=0.4, dur=0.55, color=G)]),
]
GLOBAL_FX = [dict(kind='title', f0=0, fromEnd=None, text='MARLON FOUND OUT WHY | COLLEGE IS ~FREE HERE', color='green', y=200),
             dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'ding.mp3', seg=0, off=14.68 - 11.27, len=0.55, vol=0.4),
       dict(src=X + 'swoosh.mp3', seg=2, off=-0.05, len=0.4, vol=0.3),
       dict(src=X + 'ding.mp3', seg=4, off=2.4, len=0.55, vol=0.35),
       dict(src=X + 'fire_whoosh.mp3', fromEnd=0.45, ss=0.0, len=0.45, vol=0.45)]
SFX += [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.35) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = False
ENTER = ['bw', 'white']
