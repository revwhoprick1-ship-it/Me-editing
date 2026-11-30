"""Marlon clip 2: the 1v1 buzzcut bet. xstariix style + meme overlays (only where they fit). Source: Whop Originals x Marlon."""
NAME = 'm2'
SRC = 'footage/marlon/src.mp4'
SRC_STATIC = 'xs/marlon.mp4'
GRADE = "hqdn3d=1.2:1.2:2.5:2.5,curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.08:saturation=1.08:gamma=0.98,vibrance=intensity=0.16,cas=strength=0.85,unsharp=5:5:0.95:5:5:0"
STEMS = [('footage/marlon/sep/htdemucs/bb/vocals.wav', 1155.0, 100.0)]
WORDS = [('footage/marlon/bb_v.words.json', 1155.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'BUZZCAT': 'BUZZCUT', 'ORDER AWAY': 'AIRBALL AWAY', '3 -0': '3-0'}
COLORS = {'BEAT': 'red', 'BUZZ': 'yellow', 'HEAD.': 'yellow', 'HEAD': 'yellow', 'THOUSAND': 'green', 'BUCKS': 'green', 'DOLLARS.': 'green', 'DOLLARS': 'green',
          'EASY.': 'green', 'TRIMMER': 'cyan', 'SAD': 'red', 'KNEES.': 'red', '3-0': 'yellow', 'HAIRCUT': 'yellow', 'BUZZCUT': 'yellow', 'HEAD?': 'cyan', 'SHOT.': 'red'}
LINE_CHARS = 24
CAP_Y = 1330
MUSIC = dict(src='footage/xstariix/songs/funkab.mp3', start=58.5, rate=0.95, vol=0.16)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1205   # action captions sit above the speech captions
E_ = 'xs/emoji/'; M_ = 'xs/meme/'

SEGS = [
  # 0 the bet
  dict(aud=[(1163.02, 1168.16)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.3, text='*1V1: LOSER GETS A BUZZCUT*', color=Y, y=AY),
           dict(kind='flash', at=3.54, dur=0.55, color=Y)]),
  # 1 the stakes: $1000 to the audience
  dict(aud=[(1168.54, 1173.2, 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='overlay', at=1.85, dur=2.3, src=M_ + 'moneyfall_a.webm', from_=1.0),
           dict(kind='flash', at=1.88, dur=0.55, color=G),
           dict(kind='action', at=1.9, dur=2.2, text='*$1,000 ON THE LINE*', color=G, y=AY)]),
  # 2 "you got a trimmer to buzz my head or?" -> thinking meme
  dict(aud=[(1173.40, 1175.10)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='emoji', at=0.45, src=M_ + 'think.png', size=200, y=820, x=840)]),
  # 3 a few moments later (meme card, its own narrator audio)
  dict(raw=dict(video='xs/m2_fm.mp4', audio='footage/xs_m2/fm.wav', dur=1.58), v=[(0, 960, 487, 1.0)], noenter=True),
  # 4 game on: "Oh! I'm in your head."
  dict(aud=[(1181.0, 1183.8)], v=[('sync', 'face', 480, 1.0, None, 960)],
       fx=[dict(kind='action', at=0.0, dur=1.6, text='*GAME ON*', color=C, y=AY)]),
  # 5 Marlon scores (score bug flips to 1)
  dict(aud=[(1194.2, 1196.0)], nocaps=True, nosnap=True, v=[(1194.2, [[0, 760], [0.4, 680], [0.6, 690], [0.8, 790], [1.0, 920], [1.2, 960], [1.8, 960]], 480, 1.0)],
       fx=[dict(kind='flash', at=1.22, dur=0.55, color=G), dict(kind='action', at=1.22, dur=0.58, text='*1-0*', color=G, y=AY)]),
  # 6 2-0
  dict(aud=[(1199.6, 1202.75)], nocaps=True, nosnap=True,
       v=[(1199.6, [[0, 1550], [0.4, 1300], [0.8, 1060], [1.2, 1100], [1.5, 1150], [1.7, 1000], [1.9, 700], [2.05, 600], [2.2, 900], [2.4, 1000], [2.7, 1080], [3.15, 960]], 480, 1.0)],
       fx=[dict(kind='flash', at=2.98, dur=0.17, color=Y), dict(kind='action', at=2.98, dur=0.17, text='*2-0*', color=Y, y=AY)]),
  # 7 game point
  dict(aud=[(1220.8, 1224.2)], nocaps=True, nosnap=True, v=[(1220.8, [[0, 800], [0.3, 780], [0.6, 520], [0.8, 980], [1.0, 850], [1.4, 880], [1.6, 960], [1.8, 880], [2.0, 880], [3.4, 900]], 480, 1.0)],
       fx=[dict(kind='punch', at=1.95 - 2 / 23.976, dur=2 / 23.976), dict(kind='flash', at=1.95, dur=0.75, color=R),
           dict(kind='action', at=1.95, dur=1.45, text='*3-0 GAME OVER*', color=R, y=AY)]),
  # 8 "it's a sad day for him, he's on his knees, 3-0 him"
  dict(aud=[(1224.26, 1226.95)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='emoji', at=1.1, src=M_ + 'laugh.png', size=200, y=820, x=840)]),
  # 9 "say hey girl, you had a good haircut for a while"
  dict(aud=[(1232.08, 1234.10)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='emoji', at=1.0, src=E_ + 'skull-and-crossbones_2620-fe0f.png', size=200, y=820, x=840)]),
  # 10 "you don't want me with a buzzcut standing next to you"
  dict(aud=[(1235.28, 1238.40)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=1.95, dur=0.55, color=PK), dict(kind='emoji', at=2.0, src=M_ + 'rizz.png', size=200, y=820, x=840)]),
  # 11 outro: still pays the $1000
  dict(aud=[(1240.36, 1242.05, 'pin_out')], v=[('sync', 'face', 480, 1.0)], tail=0.6,
       fx=[dict(kind='overlay', at=0.2, src=M_ + 'moneyfall_a.webm', from_=6.0), dict(kind='flash', at=1.25, dur=0.55, color=G),
           dict(kind='action', at=0.3, text='*MARLON STILL PAYS UP*', color=G, y=AY)]),
]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'), dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'fire_whoosh.mp3', at=0.0, ss=0.30, len=1.3, vol=0.55),
       dict(src=X + 'cash.mp3', seg=1, off=1.85, len=1.6, vol=0.55),
       dict(src=X + 'glitch.mp3', seg=2, off=0.45, len=1.2, vol=0.5),            # thinking meme + computer glitch
       dict(src=X + 'vineboom.mp3', seg=5, off=1.22, len=1.2, vol=0.5),
       dict(src=X + 'vineboom.mp3', seg=6, off=2.98, len=1.2, vol=0.5),
       dict(src=X + 'crowdshock.mp3', seg=7, off=1.95, len=1.4, vol=0.5),
       dict(src=X + 'bruh.mp3', seg=8, off=1.1, len=0.85, vol=0.55),
       dict(src=X + 'mogged.mp3', seg=9, off=1.0, len=1.0, vol=0.45),
       dict(src=X + 'huh.mp3', seg=10, off=2.0, len=1.0, vol=0.5),
       dict(src=X + 'cash.mp3', seg=11, off=0.2, len=1.6, vol=0.55),
       dict(src=X + 'fire_whoosh.mp3', fromEnd=0.45, ss=0.0, len=0.45, vol=0.55)]
KEYS = X + 'keys.mp3'
SFX += [dict(src=KEYS, seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.45) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = True
AMBI = [dict(seg=i, stem='footage/marlon/sep/htdemucs/bb/no_vocals.wav', off=1155.0, src=a, lp=6000, vol=0.35) for i, a in ((5, 1194.2), (6, 1199.6), (7, 1220.8))]
