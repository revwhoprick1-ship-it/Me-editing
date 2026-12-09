"""Marlon Botswana b4: feeding a baby elephant -> 'no no I'm scared' -> 'swallowed my whole hand' -> 'Chunkas!'"""
NAME = 'b4'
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
STEMS = [('footage/marlon2/sep/htdemucs/orph/vocals.wav', 1495.0, 85.0)]
FIX = {}
COLORS = {'SCARED': 'red', 'SWALLOWED': 'red', 'HAND': 'yellow', 'HEAD': 'yellow', 'STRONG': 'green', 'CHUNKAS!': 'yellow', 'CRAZY': 'green', 'BABY': 'pink'}
MUSIC = dict(src='footage/xstariix/songs/lilboo.mp3', start=20.0, rate=1.0, rel_db=-10)
SEGS = [
  dict(aud=[(1536.8, 1546.05, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)], fx=[dict(kind='flash', at=5.6, dur=0.55, color=PK)]),
  dict(aud=[(1526.8, 1532.8, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.8, text='*HE ATE HIS WHOLE HAND*', color=Y, y=AY)]),
  dict(aud=[(1547.0, 1552.5, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)], fx=[dict(kind='flash', at=1.65, dur=0.55, color=Y)]),
  dict(aud=[(1562.2, 1568.25, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)],
       fx=[dict(kind='action', at=3.2, dur=3.6, text='*DIAMONDS HELP PROTECT THEM*', color=C, y=AY)]),
]
GLOBAL_FX = [dict(kind='title', f0=0, text='MARLON TRIED FEEDING | A ~BABY ELEPHANT', color='pink', y=200)]
SFX = [dict(src=X + 'bruh.mp3', seg=0, off=5.6, len=0.85, vol=0.35), dict(src=X + 'ding.mp3', seg=2, off=1.65, len=0.55, vol=0.35)] + keys(SEGS)
