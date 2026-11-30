"""Marlon clip 1: the helicopter surprise (xstariix style). Source: Whop Originals x Marlon (MgXKzk8u6ng)."""
NAME = 'm1'
SRC_STATIC = 'xs/marlon.mp4'
STEMS = [('footage/marlon/sep/htdemucs/heli/vocals.wav', 1340.0, 225.0),
         ('footage/marlon/sep/htdemucs/surp/vocals.wav', 570.0, 20.0)]
WORDS = [('footage/marlon/heli_v.words.json', 1340.0), ('footage/marlon/surp_v.words.json', 570.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'BACKGROUND': 'BACKYARD?', 'SILVER SERVER': 'SILVER SURFER', 'GUY EVER': 'GIFT I EVER'}
COLORS = {'BACKYARD': 'yellow', 'SCARED': 'red', 'SURPRISES': 'yellow', 'SURPRISE': 'yellow', 'MID': 'red',
          'GOOD': 'green', 'EVER': 'green', 'HEAR': 'cyan', 'SOMETHING': 'cyan', 'F*CK': 'red', 'HOLY': 'yellow',
          'SH*T': 'yellow', 'WAY': 'red', 'ONE-OF-ONE': 'yellow', 'SURFER': 'cyan', 'LITERALLY': 'green',
          'BEST': 'green', 'GIFT': 'green', 'LIFE': 'green', 'BRO': 'white'}
LINE_CHARS = 22
BREAK_BEFORE = ['A GOOD SURPRISE', 'I EVER GOT']
MUSIC = dict(src='footage/xstariix/songs/blue.mp3', start=81.6, rate=0.84, vol=0.52)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'

SEGS = [
  # 0 hook: Marlon hears the helicopter; bottom already shows the statue hanging from it
  dict(aud=[(1357.74, 1360.20)],
       top=[(1357.74, 1150, 520, 1.15)],
       bot=[(1436.0, 900, 560, 1.0, 1.95), (1417.6, 960, 540, 1.0)],
       fx=[dict(kind='circle', pane='bot', at=0.0, dur=1.95, keys=[[0, 790, 645], [0.25, 791, 628], [0.5, 831, 664], [0.75, 891, 633], [1.0, 899, 533], [1.25, 908, 533], [1.5, 949, 576], [1.75, 955, 504], [1.95, 958, 495]], rx=150, ry=110),
           dict(kind='flash', at=1.28, dur=0.22, color=R)]),
  # 1 rewind: earlier that day he said nobody ever gave him a good surprise (bottom: the statue hidden under a blanket)
  dict(aud=[(575.66, 578.60), (579.79, 580.42), (581.44, 583.48)],
       top=[(575.66, 960, 470, 1.1, 2.94), (578.70, 960, 470, 1.1, 0.63), (581.44, 960, 470, 1.1)],
       bot=[(1311.5, 960, 560, 1.0, 1.4), (1317.0, 620, 600, 1.0, 2.4), (1313.0, 960, 560, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=1.15, text='*EARLIER THAT DAY...*', color=Y, y='seam'),
           dict(kind='rewind', at=0.0, dur=1.15),
           dict(kind='circle', pane='bot', at=1.4, dur=1.25, keys=[[0, 470, 800]], rx=290, ry=200)]),
  # 2 the tease (Austin) while Marlon listens; bottom: the helicopter coming over the hill
  dict(aud=[(1350.62, 1353.04)],
       top=[(1350.62, 960, 470, 1.1)],
       bot=[(1404.25, 960, 330, 1.15)],
       fx=[dict(kind='circle', pane='bot', at=0.0, dur=2.42, keys=[[0, 936, 306], [1.0, 939, 297], [2.0, 960, 289], [2.42, 965, 286]], rx=105, ry=68)]),
  # 3 "oh what the f*ck is that?"
  dict(aud=[(1403.25, 1404.32)],
       top=[(1402.9, 1150, 470, 1.15)],
       bot=[(1457.5, 960, 520, 1.0)],
       fx=[dict(kind='flash', at=0.08, dur=0.2, color=Y)]),
  # 4 "holy sh*t... there's no f*cking way"
  dict(aud=[(1407.62, 1408.80), (1409.40, 1411.95)],
       top=[(1406.55, 850, 500, 1.1)],
       bot=[(1438.0, 960, 540, 1.0, 1.9), (1483.5, 960, 540, 1.0)],
       fx=[dict(kind='flash', at=1.45, dur=0.22, color=R)]),
  # 5 hands on head
  dict(aud=[(1433.0, 1434.9)], nocaps=True,
       top=[(1433.0, 960, 470, 1.0)],
       bot=[(1459.0, 960, 540, 1.0, 0.95), (1430.0, 960, 540, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=1.9, text='*MARLON LOSES IT*', color=R, y='seam'),
           dict(kind='flash', at=0.0, dur=0.2, color=PK)]),
  # 6 the statue lands
  dict(aud=[(1496.52, 1500.0)],
       top=[(1496.0, 500, 450, 1.1, 1.45), (1501.95, 500, 470, 1.1, 0.5), (1460.0, 960, 470, 1.0, 0.9), (1455.6, 900, 470, 1.05)],
       bot=[(1497.5, 960, 560, 1.0, 2.9), (1503.5, 960, 540, 1.0)],
       fx=[dict(kind='flash', at=0.0, dur=0.25, color=G)]),
  # 7 "this is literally me"
  dict(aud=[(1505.48, 1506.48)],
       top=[(1505.48, 760, 500, 1.1)],
       bot=[(1504.1, 960, 540, 1.0)],
       fx=[dict(kind='flash', at=0.05, dur=0.2, color=G)]),
  # 8 "this is the best gift I ever got in my life"
  dict(aud=[(1526.32, 1528.10)],
       top=[(1526.32, 730, 470, 1.5)],
       bot=[(1519.0, 700, 560, 1.0)]),
  # 9 "it's literally me, bro"
  dict(aud=[(1558.10, 1559.92)],
       top=[(1558.10, 700, 520, 1.1)],
       bot=[(1556.5, 800, 560, 1.0)]),
  # 10 outro
  dict(aud=[(1559.92, 1561.20)], nocaps=True,
       top=[(1559.92, 700, 520, 1.1, 0.55), (1557.30, 700, 520, 1.1)],
       bot=[(1525.0, 1100, 560, 1.0)],
       fx=[dict(kind='emoji', at=0.0, src='xs/emoji/face-holding-back-tears_1f979.png', size=165),
           dict(kind='action', at=0.05, text="*MARLON'S BEST GIFT EVER*", color=G, y='below')]),
]
BW = [dict(seg=1, at=0.0, dur=1.15)]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'),
             dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
SFX = [dict(src='public/xs/camflash.mp3', seg=0, off=1.28, vol=0.45),
       dict(src='public/xs/camflash.mp3', seg=3, off=0.08, vol=0.45),
       dict(src='public/xs/camflash.mp3', seg=4, off=1.45, vol=0.45),
       dict(src='public/xs/camflash.mp3', seg=5, off=0.0, vol=0.45),
       dict(src='public/xs/camflash.mp3', seg=6, off=0.0, vol=0.45),
       dict(src='public/xs/camflash.mp3', seg=7, off=0.05, vol=0.45)]
AMBI = [dict(seg=4, stem='footage/marlon/sep/htdemucs/heli/no_vocals.wav', off=1340.0, src=1407.62, lp=160, vol=0.7),
        dict(seg=5, stem='footage/marlon/sep/htdemucs/heli/no_vocals.wav', off=1340.0, src=1433.0, lp=160, vol=0.7)]
