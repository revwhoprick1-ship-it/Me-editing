"""Marlon clip 1: the helicopter surprise. xstariix editing style on the FULL vertical frame (no split screen).
Source: Whop Originals x Marlon (MgXKzk8u6ng). SFX downloaded from Mixkit (matched against the refs, see analysis/XSTARIIX_STYLE.md)."""
NAME = 'm1'
SRC = 'footage/marlon/src.mp4'
SRC_STATIC = 'xs/marlon.mp4'
STEMS = [('footage/marlon/sep/htdemucs/heli/vocals.wav', 1340.0, 225.0),
         ('footage/marlon/sep/htdemucs/surp/vocals.wav', 570.0, 20.0)]
WORDS = [('footage/marlon/heli_v.words.json', 1340.0), ('footage/marlon/surp_v.words.json', 570.0)]
DROP_RANGES = [(1357.40, 1357.745)]   # whisper hallucinated 'what is that?' x8 here
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'BACKGROUND?': 'BACKYARD?', 'SILVER SERVER': 'SILVER SURFER', 'GUY EVER': 'GIFT I EVER'}
COLORS = {'BACKYARD': 'yellow', 'SCARED': 'red', 'SURPRISES': 'yellow', 'SURPRISE': 'yellow', 'MID': 'red',
          'GOOD': 'green', 'EVER': 'green', 'HEAR': 'cyan', 'SOMETHING': 'cyan', 'F*CK': 'red', 'HOLY': 'yellow',
          'SH*T': 'yellow', 'WAY': 'red', 'ONE-OF-ONE': 'yellow', 'SURFER': 'cyan', 'LITERALLY': 'green',
          'BEST': 'green', 'GIFT': 'green', 'LIFE': 'green'}
LINE_CHARS = 24
BREAK_BEFORE = ['A GOOD SURPRISE', 'I EVER GOT']
CAP_Y = 1330
MUFFLE = [((2, 0.0), (4, 0.10))]   # kitchen talk + the tease, opens on 'what the f*ck is that'
MUSIC = dict(src='footage/xstariix/songs/blue.mp3', start=81.6, rate=0.84, vol=0.52)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'  # R must start with #ff2 (slow red decay)
STATUE = [[0, 790, 658], [0.25, 831, 694], [0.5, 891, 663], [0.75, 899, 563], [1.0, 908, 563], [1.25, 949, 606], [1.5, 955, 534], [1.7, 958, 525]]
HELI1 = [[0, 940, 306], [1.0, 945, 299], [2.0, 962, 292], [2.5, 970, 288]]
HELI2 = [[0, 1090, 312], [0.5, 1089, 323], [1.0, 1081, 323], [1.5, 1078, 332]]

SEGS = [
  # 0 hook: the statue hanging under the helicopter -> Marlon, scared
  dict(aud=[(1357.74, 1360.20)],
       v=[(1436.25, [[t, x] for t, x, _ in STATUE], 600, 1.3, 1.0), (1358.74, 'face', 480, 1.0)],
       fx=[dict(kind='circle', at=0.0, dur=1.0, keys=STATUE, rx=100, ry=72),
           dict(kind='tag', at=0.0, dur=2.46, text='(WHOP SURPRISED MARLON)'),
           dict(kind='flash', at=1.30, dur=0.75, color=R)]),
  # 1 rewind (reversed, speed-ramped, B&W) -> earlier that day
  dict(raw=dict(video='xs/m1_rw.mp4', audio='footage/xs_m1/rw.wav', dur=1.0),
       v=[(0, 960, 480, 1.0)], bw=True,
       fx=[dict(kind='rewind', at=0.0), dict(kind='action', at=0.0, text='*EARLIER THAT DAY...*', color=Y)]),
  # 2 "not a big surprise guy" (bottom of it: the statue already hidden under a blanket)
  dict(aud=[(575.66, 578.60), (579.79, 580.42), (581.44, 583.48)],
       v=[(575.66, 'face', 480, 1.0, 0.74), (577.85, 'face', 480, 1.0, 1.4), (581.5, 'face', 480, 1.0, 0.8), (578.70, 'face', 480, 1.0, 0.63), (581.44, 'face', 480, 1.0, 0.95), (1317.5, 470, 600, 1.0)],
       fx=[dict(kind='circle', at=4.52, dur=1.05, keys=[[0, 470, 860]], rx=240, ry=118)]),
  # 3 the tease, then the helicopter coming over the hill
  dict(aud=[(1350.62, 1353.04)],
       v=[(1350.62, 'face', 480, 1.0, 1.2), (1404.25, [[0, 956], [1.25, 966]], 300, 1.0)],
       fx=[dict(kind='circle', at=1.2, dur=1.22, keys=[[0, 900, 300], [0.5, 900, 293], [1.0, 907, 289], [1.25, 910, 288]], rx=120, ry=62)]),
  # 4 "oh what the f*ck is that?"
  dict(aud=[(1403.25, 1404.32)],
       v=[(1402.9, 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=0.10, dur=0.55, color=Y)]),
  # 5 "holy sh*t... there's no f*cking way" -> statue flying over the mansion
  dict(aud=[(1407.62, 1408.80), (1409.40, 1411.95)],
       v=[(1407.40, 800, 480, 1.0, 1.85), (1438.25, [[t, x] for t, x, _ in HELI2], 320, 1.0)],
       fx=[dict(kind='circle', at=1.85, dur=1.88, keys=HELI2, rx=110, ry=80), dict(kind='flash', at=1.85, dur=0.75, color=R)]),
  # 6 hands on head
  dict(aud=[(1433.0, 1434.55)], nocaps=True,
       v=[(1433.0, 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, text='*MARLON LOSES IT*', color=R), dict(kind='flash', at=0.0, dur=0.55, color=PK)]),
  # 7 the statue lands
  dict(aud=[(1496.52, 1500.0)],
       v=[(1496.52, 'face', 480, 1.0, 0.98), (1497.56, 980, 560, 1.0, 1.55), (1503.5, 960, 480, 1.0)],
       fx=[dict(kind='punch', at=0.98 - 2 / 23.976, dur=2 / 23.976), dict(kind='flash', at=0.98, dur=0.55, color=G)]),
  # 8 "this is literally me"
  dict(aud=[(1505.48, 1506.48)], v=[(1505.48, 'face', 480, 1.0)], fx=[dict(kind='flash', at=0.05, dur=0.55, color=G)]),
  # 9 "this is the best gift I ever got in my life"
  dict(aud=[(1526.44, 1528.10, 'pin_in')], v=[(1526.32, 'face', 480, 1.0, None, 780)]),
  # 10 "it's literally me, bro"
  dict(aud=[(1558.10, 1559.92)], v=[(1558.10, 'face', 480, 1.0)]),
  # 11 outro
  dict(aud=[(1559.92, 1560.46)], nocaps=True, nosnap=True, tail=0.75,
       v=[(1559.92, 'face', 480, 1.0, 0.55), (1557.30, 'face', 480, 1.0)],
       fx=[dict(kind='emoji', at=0.0, src='xs/emoji/face-holding-back-tears_1f979.png', size=170),
           dict(kind='action', at=0.05, text="*MARLON'S BEST GIFT EVER*", color=G)]),
]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'),
             dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
FW, WH, DG, IM = 'public/xs/sfx/fire_whoosh.mp3', 'public/xs/sfx/whoosh.mp3', 'public/xs/sfx/ding.mp3', 'public/xs/sfx/impact.mp3'
SFX = [dict(src=FW, at=0.0, ss=0.30, len=1.3, vol=0.55),                # intro fire burst
       dict(src=WH, seg=0, off=1.30 - 0.42, ss=0.6, len=0.9, vol=0.5),  # red flash
       dict(src=WH, seg=1, off=-0.40, ss=0.6, len=0.9, vol=0.45),       # into the rewind
       dict(src=WH, seg=4, off=0.10 - 0.42, ss=0.6, len=0.9, vol=0.5),  # yellow flash
       dict(src=IM, seg=5, off=1.85 - 0.10, len=0.6, vol=0.6),          # red flash / statue in the sky
       dict(src=WH, seg=6, off=-0.42, ss=0.6, len=0.9, vol=0.5),        # pink flash
       dict(src=IM, seg=6, off=-0.10, len=0.6, vol=0.5),
       dict(src=DG, seg=7, off=0.98, len=0.55, vol=0.5),                # green flash: the statue
       dict(src=IM, seg=7, off=0.98 - 0.10, len=0.6, vol=0.45),
       dict(src=DG, seg=8, off=0.05, len=0.55, vol=0.5),
       dict(src=DG, seg=11, off=0.0, len=0.55, vol=0.55),               # emoji pop
       dict(src=FW, fromEnd=0.45, ss=0.0, len=0.45, vol=0.55)]          # outro fire burst (loops into the intro)
AMBI = [dict(seg=5, stem='footage/marlon/sep/htdemucs/heli/no_vocals.wav', off=1340.0, src=1407.62, lp=160, vol=0.7),
        dict(seg=6, stem='footage/marlon/sep/htdemucs/heli/no_vocals.wav', off=1340.0, src=1433.0, lp=160, vol=0.7)]
