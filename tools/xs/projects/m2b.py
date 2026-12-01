"""Marlon 1v1 (VVER2), new structure: flash-forward hook on the result -> rewind -> the bet -> 3 baskets -> roast -> comment question."""
NAME = 'm2b'
SRC = 'footage/marlon/src.mp4'
SRC_STATIC = 'xs/marlon.mp4'
GRADE = "hqdn3d=1.2:1.2:2.5:2.5,curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.08:saturation=1.08:gamma=0.98,vibrance=intensity=0.16,cas=strength=0.85,unsharp=5:5:0.95:5:5:0"
STEMS = [('footage/marlon/sep/htdemucs/bb/vocals.wav', 1155.0, 100.0)]
WORDS = [('footage/marlon/bb_v.words.json', 1155.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'BUZZCAT': 'BUZZCUT', 'ORDER AWAY': 'AIRBALL AWAY', '3 -0': '3-0'}
COLORS = {'SAD': 'red', 'KNEES.': 'red', '3-0': 'yellow', 'BEAT': 'red', 'BUZZ': 'yellow', 'HEAD.': 'yellow', 'SHOT.': 'red', 'HEAD': 'yellow',
          'HAIRCUT': 'yellow', 'BUZZCUT': 'yellow', 'GIRL': 'pink', 'PLAYING.': 'red'}
LINE_CHARS = 20
CAP_Y = 1330
MUSIC = dict(src='footage/xstariix/songs/funkab.mp3', start=58.5, rate=0.95, vol=0.16)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1205
SHOT1 = [[0, 760], [0.4, 680], [0.6, 690], [0.8, 790], [1.0, 920], [1.2, 960], [1.8, 960]]
SHOT2 = [[0, 1550], [0.4, 1300], [0.8, 1060], [1.2, 1100], [1.5, 1150], [1.7, 1000], [1.9, 700], [2.05, 600], [2.2, 900], [2.4, 1000], [2.7, 1080], [3.15, 960]]
SHOT3 = [[0, 800], [0.3, 780], [0.6, 520], [0.8, 980], [1.0, 850], [1.4, 880], [1.6, 960], [1.8, 880], [2.0, 880], [3.4, 900]]
SEGS = [
  # 0 HOOK: the result first
  dict(aud=[(1224.22, 1227.0, 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.8, text='*HE BET HIS HAIR ON A 1V1*', color=R, y=AY), dict(kind='flash', at=0.0, dur=0.75, color=R)]),
  # 1 rewind
  dict(raw=dict(video='xs/m2b_rw.mp4', audio='footage/xs_m2b/rw.wav', dur=0.94), v=[(0, 960, 480, 1.0)], bw=True,
       fx=[dict(kind='rewind', at=0.0), dict(kind='action', at=0.0, text='*5 MINUTES EARLIER*', color=Y, y=AY)]),
  # 2 the bet
  dict(aud=[(1163.02, 1168.19)], v=[('sync', 'face', 480, 1.0)], fx=[dict(kind='flash', at=3.54, dur=0.55, color=Y)]),
  # 3 trash talk
  dict(aud=[(1181.0, 1183.8)], v=[('sync', 'face', 480, 1.0, None, 960)],
       fx=[dict(kind='action', at=0.0, dur=1.4, text='*GAME TO 3*', color=C, y=AY)]),
  # 4-6 the three baskets, the frame follows the ball into the rim
  dict(aud=[(1194.2, 1196.0)], nocaps=True, nosnap=True, v=[(1194.2, SHOT1, 480, 1.0)],
       fx=[dict(kind='flash', at=1.22, dur=0.55, color=G), dict(kind='action', at=1.22, dur=0.58, text='*1-0*', color=G, y=AY)]),
  dict(aud=[(1199.6, 1202.75)], nocaps=True, nosnap=True, v=[(1199.6, SHOT2, 480, 1.0)],
       fx=[dict(kind='flash', at=2.98, dur=0.17, color=Y), dict(kind='action', at=2.98, dur=0.17, text='*2-0*', color=Y, y=AY)]),
  dict(aud=[(1220.8, 1224.2)], nocaps=True, nosnap=True, v=[(1220.8, SHOT3, 480, 1.0)],
       fx=[dict(kind='punch', at=1.95 - 2 / 23.976, dur=2 / 23.976), dict(kind='flash', at=1.95, dur=0.75, color=R),
           dict(kind='action', at=1.95, dur=1.45, text='*3-0. GAME.*', color=R, y=AY)]),
  # 7 the roast
  dict(aud=[(1232.08, 1234.10)], v=[('sync', 'face', 480, 1.0)], fx=[dict(kind='flash', at=1.25, dur=0.55, color=PK)]),
  # 8 his comeback
  dict(aud=[(1235.28, 1238.40)], v=[('sync', 'face', 480, 1.0)]),
  # 9 comment question
  dict(aud=[(1238.48, 1240.10, 'pin_out')], v=[('sync', 'face', 480, 1.0)], tail=0.5,
       fx=[dict(kind='action', at=0.0, text='*SHOULD HE SHAVE IT?*', color=Y, y=AY)]),
]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'), dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'fire_whoosh.mp3', at=0.0, ss=0.30, len=1.3, vol=0.55),
       dict(src=X + 'boom.mp3', seg=0, off=0.0, len=1.2, vol=0.5),
       dict(src=X + 'shock.mp3', seg=2, off=3.44, len=1.0, vol=0.45),
       dict(src=X + 'vineboom.mp3', seg=4, off=1.22, len=1.2, vol=0.5),
       dict(src=X + 'vineboom.mp3', seg=5, off=2.98, len=1.2, vol=0.5),
       dict(src=X + 'crowdshock.mp3', seg=6, off=1.95, len=1.4, vol=0.5),
       dict(src=X + 'mogged.mp3', seg=7, off=1.25, len=1.0, vol=0.45),
       dict(src=X + 'huh.mp3', seg=8, off=2.2, len=1.0, vol=0.45),
       dict(src=X + 'fire_whoosh.mp3', fromEnd=0.45, ss=0.0, len=0.45, vol=0.55)]
SFX += [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.45) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = True
AMBI = [dict(seg=i, stem='footage/marlon/sep/htdemucs/bb/no_vocals.wav', off=1155.0, src=a, lp=6000, vol=0.35) for i, a in ((4, 1194.2), (5, 1199.6), (6, 1220.8))]
