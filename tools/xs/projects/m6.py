"""Marlon clip 6 (VVER2): merch sold out in 30 minutes, 40,000 units. Source: Whop Originals x Marlon."""
NAME = 'm6'
SRC = 'footage/marlon/src.mp4'
SRC_STATIC = 'xs/marlon.mp4'
GRADE = "hqdn3d=1.2:1.2:2.5:2.5,curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.08:saturation=1.08:gamma=0.98,vibrance=intensity=0.16,cas=strength=0.85,unsharp=5:5:0.95:5:5:0"
STEMS = [('footage/marlon/sep/htdemucs/merch/vocals.wav', 1100.0, 62.0)]
WORDS = [('footage/marlon/merch_v.words.json', 1100.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'40 ,000?': '40,000?', 'PRE-WARN': 'PRE-WORN'}
COLORS = {'30': 'yellow', 'MINUTES': 'yellow', 'MINUTES?': 'yellow', '40,000?': 'green', 'MATH': 'cyan', 'CRAZY': 'red', 'INSANE': 'red', 'NUTS': 'red',
          'PACK': 'green', '20': 'green', 'FAN': 'pink', 'PRE-WORN': 'pink', 'SOLD': 'green'}
LINE_CHARS = 20
CAP_Y = 1330
MUSIC = dict(src='footage/xstariix/songs/funkab.mp3', start=58.5, rate=0.95, vol=0.16)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1205
M_ = 'xs/meme/'
SEGS = [
  dict(aud=[(1137.58, 1140.00, 'pin_in')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.4, text="*MARLON'S MERCH DROP*", color=Y, y=AY), dict(kind='flash', at=1.98, dur=0.55, color=Y)]),
  dict(aud=[(1140.04, 1142.60, 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='punch', at=1.96 - 2 / 23.976, dur=2 / 23.976), dict(kind='flash', at=1.96, dur=0.75, color=G),
           dict(kind='overlay', at=1.96, src=M_ + 'moneyfall_a.webm', from_=1.0)]),
  dict(aud=[(1143.20, 1146.98, 'pin_in', 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=3.8, text='*SOLD OUT IN 30 MIN*', color=G, y=AY), dict(kind='flash', at=2.66, dur=0.75, color=R)]),
  dict(aud=[(1147.00, 1149.80, 'pin_in', 'pin_out')], v=[('sync', 'face', 480, 1.0)]),
  dict(aud=[(1152.74, 1156.30, 'pin_in', 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.9, dur=2.7, text='*20 HOODIES INCOMING*', color=G, y=AY), dict(kind='flash', at=2.65, dur=0.55, color=G)]),
  dict(aud=[(1156.36, 1159.10, 'pin_in')], v=[('sync', 'face', 480, 1.0)], tail=0.5,
       fx=[dict(kind='flash', at=0.85, dur=0.55, color=PK), dict(kind='action', at=0.85, text='*PRE-WORN?!*', color=PK, y=AY)]),
]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'), dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'fire_whoosh.mp3', at=0.0, ss=0.30, len=1.3, vol=0.55),
       dict(src=X + 'cash.mp3', seg=1, off=1.96, len=1.6, vol=0.55),
       dict(src=X + 'crowdshock.mp3', seg=2, off=2.66, len=1.4, vol=0.45),
       dict(src=X + 'cash.mp3', seg=4, off=2.65, len=1.6, vol=0.45),
       dict(src=X + 'huh.mp3', seg=5, off=0.85, len=1.0, vol=0.5),
       dict(src=X + 'fire_whoosh.mp3', fromEnd=0.45, ss=0.0, len=0.45, vol=0.55)]
SFX += [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.45) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = True
