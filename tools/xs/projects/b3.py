"""Marlon Botswana b3: the safari car dies in the hyena den at night -> they push -> it starts -> elephant. (hook/build/payoff)"""
NAME = 'b3'
SRC = 'footage/marlon2/vlog.mp4'
SRC_STATIC = 'xs/botsvlog.mp4'
VH = 1080
GRADE = "curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.06:saturation=1.08:gamma=0.98,vibrance=intensity=0.14,cas=strength=0.85,unsharp=5:5:0.9:5:5:0"
WORDS = [('footage/marlon2/vlog.words.json', 0.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
LINE_CHARS = 20
CAP_Y = 1420
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1295
X = 'public/xs/sfx/'
AUTO_SFX = False
ENTER = ['bw', 'white']
def keys(segs): return [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.3) for i, S in enumerate(segs) for e in S.get('fx', []) if e['kind'] == 'action']
STEMS = [('footage/marlon2/sep/htdemucs/night/vocals.wav', 2440.0, 170.0)]
FIX = {'HOPE OUT': 'HOP OUT'}
COLORS = {'CAR': 'yellow', 'HYENA.': 'red', 'PUSH': 'yellow', "GG'S": 'red', 'OVER.': 'red', 'FACE': 'red', 'MOM': 'yellow', 'BITE': 'red', 'HAND': 'red',
          'DEAD.': 'red', 'COOKED.': 'green', 'GOOD.': 'green', 'BUDDY.': 'green'}
MUSIC = dict(src='footage/xstariix/songs/impostor.mp3', start=20.0, rate=1.0, rel_db=-11)
SEGS = [
  dict(aud=[(2513.0, 2517.65, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)]),
  dict(aud=[(2458.75, 2462.75, 'pin_in', 'pin_out')], v=[(2472.0, 960, 540, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=3.9, text='*HYENAS EVERYWHERE*', color=R, y=AY)]),
  dict(aud=[(2475.95, 2477.75, 'pin_in', 'pin_out')], v=[(2478.0, 960, 540, 1.0)]),
  dict(aud=[(2519.45, 2524.05, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)], fx=[dict(kind='flash', at=3.1, dur=0.75, color=R)]),
  dict(aud=[(2531.2, 2532.95, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=1.75, text='*THE CAR IS DEAD*', color=R, y=AY)]),
  dict(aud=[(2538.5, 2548.75, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)], fx=[dict(kind='flash', at=9.3, dur=0.55, color=G)]),
  dict(aud=[(2549.6, 2553.2, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)],
       fx=[dict(kind='action', at=0.6, dur=3.0, text='*DIAMONDS HELP PROTECT THIS*', color=C, y=AY)]),
]
GLOBAL_FX = [dict(kind='title', f0=0, text="MARLON'S SAFARI CAR | ~DIED NEXT TO HYENAS", color='red', y=200)]
SFX = [dict(src=X + 'vineboom.mp3', seg=3, off=3.1, len=1.2, vol=0.35), dict(src=X + 'ding.mp3', seg=5, off=9.3, len=0.55, vol=0.35)] + keys(SEGS)
