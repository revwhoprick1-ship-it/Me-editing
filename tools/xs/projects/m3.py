"""Marlon clip 3 (VVER2 style): homeless outside Madison Square Garden -> streaming from a shed -> made it. Source: Whop Originals x Marlon."""
NAME = 'm3'
SRC = 'footage/marlon/src.mp4'
SRC_STATIC = 'xs/marlon.mp4'
GRADE = "hqdn3d=1.2:1.2:2.5:2.5,curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.08:saturation=1.08:gamma=0.98,vibrance=intensity=0.16,cas=strength=0.85,unsharp=5:5:0.95:5:5:0"
STEMS = [('footage/marlon/sep/htdemucs/s1/vocals.wav', 660.0, 70.0), ('footage/marlon/sep/htdemucs/s2/vocals.wav', 935.0, 55.0),
         ('footage/marlon/sep/htdemucs/s3/vocals.wav', 1015.0, 95.0), ('footage/marlon/sep/htdemucs/s5/vocals.wav', 805.0, 40.0)]
WORDS = [('footage/marlon/s1_v.words.json', 660.0), ('footage/marlon/s2_v.words.json', 935.0), ('footage/marlon/s3_v.words.json', 1015.0), ('footage/marlon/s5_v.words.json', 805.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'$2 ,000': '$2,000', '$1 ,000': '$1,000', '12 A .M': '12 A.M.', 'A .M': 'A.M.', "CAN'T GIVE": 'GAVE', 'THEN': 'THEN HE', 'SEEN THE SH*T': 'SAW THE SHED', 'WHOLE SH*T': 'WHOLE SHED', 'C3S': 'AMG', '-ON -ONE.': '-ON-ONE.'}
COLORS = {'MADISON': 'yellow', 'SQUARE': 'yellow', 'GARDEN': 'yellow', 'SUITCASE': 'red', '$2,000': 'green', 'YEAR': 'red', 'DOOR': 'cyan', 'SHOCKED': 'red',
          'HUGS': 'green', 'COUCH': 'yellow', 'STREAM': 'cyan', 'STREAMING': 'cyan', 'SHED': 'yellow', '$1,000': 'green', 'MONEY': 'green', 'CAR': 'green',
          'FIRST': 'yellow', 'FAR': 'green', 'COME.': 'green', 'WEEK': 'yellow'}
LINE_CHARS = 24
CAP_Y = 1330
MUSIC = dict(src='footage/xstariix/songs/blue.mp3', start=81.6, rate=0.84, vol=0.16)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1205
E_ = 'xs/emoji/'; M_ = 'xs/meme/'
SEGS = [
  # 0 HOOK: slept on the stairs outside Madison Square Garden
  dict(aud=[(713.50, 719.30, 'pin_in')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.2, text='*MARLON WAS HOMELESS*', color=R, y=AY),
           dict(kind='flash', at=1.22, dur=0.75, color=R), dict(kind='emoji', at=4.1, src=E_ + 'loudly-crying-face_1f62d.png', size=190, y=820, x=840)]),
  # 1 $2,000 saved up for a whole year
  dict(aud=[(964.34, 967.98)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=0.0, dur=0.55, color=G), dict(kind='emoji', at=0.05, src=E_ + 'money-bag_1f4b0.png', size=180, y=820, x=840),
           dict(kind='action', at=1.6, dur=2.0, text='*1 YEAR TO MAKE IT*', color=Y, y=AY)]),
  # 2 knocks on Nick's door at 12am
  dict(aud=[(1063.72, 1065.17, 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=1.4, text='*12 AM, NO WARNING*', color=C, y=AY)]),
  # 3 he was so shocked
  dict(aud=[(1072.10, 1074.70, 'pin_in')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=1.95, dur=0.55, color=PK), dict(kind='emoji', at=1.95, src=M_ + 'rizz.png', size=180, y=820, x=840)]),
  # 4 big hugs, crashed on the couch
  dict(aud=[(1079.12, 1081.76, 'pin_out')], v=[('sync', 'face', 480, 1.0)], fx=[dict(kind='flash', at=0.8, dur=0.55, color=G)]),
  # 5 the shed streams (archive footage plays over his voice)
  dict(aud=[(1085.0, 1089.50)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=1.9, dur=2.6, text='*THE SHED STREAMS*', color=Y, y=AY), dict(kind='flash', at=1.9, dur=0.55, color=Y)]),
  # 6 first $1,000
  dict(aud=[(973.0, 975.45), (978.38, 980.40)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='overlay', at=0.9, dur=2.6, src=M_ + 'moneyfall_a.webm', from_=2.0), dict(kind='flash', at=1.15, dur=0.55, color=G),
           dict(kind='action', at=1.15, dur=1.6, text='*FIRST $1,000*', color=G, y=AY)]),
  # 7 NOW: his first car
  dict(aud=[(809.28, 811.0), (813.88, 814.95)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='punch', at=0.0, dur=2 / 23.976), dict(kind='flash', at=2 / 23.976, dur=0.75, color=R),
           dict(kind='action', at=0.08, dur=2.7, text='*NOW LOOK AT HIM*', color=G, y=AY)]),
  # 8 "I just can't believe how far you've come"
  dict(aud=[(1098.36, 1102.65)], v=[('sync', 'face', 480, 1.0, 3.6), (1440.0, 960, 480, 1.0)], tail=0.5,
       fx=[dict(kind='emoji', at=3.6, src=E_ + 'face-holding-back-tears_1f979.png', size=210, y=1150),
           dict(kind='action', at=3.6, text='*FROM A SHED TO THIS*', color=G, y=AY)]),
]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'), dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'fire_whoosh.mp3', at=0.0, ss=0.30, len=1.3, vol=0.55),
       dict(src=X + 'cash.mp3', seg=1, off=0.0, len=1.6, vol=0.5),
       dict(src=X + 'huh.mp3', seg=1, off=1.6, len=1.0, vol=0.45),
       dict(src=X + 'animewow.mp3', seg=3, off=1.95, len=1.3, vol=0.4),
       dict(src=X + 'aww.mp3', seg=4, off=0.8, len=2.0, vol=0.4),
       dict(src=X + 'cash.mp3', seg=6, off=1.15, len=1.6, vol=0.5),
       dict(src=X + 'crowdshock.mp3', seg=7, off=0.1, len=1.4, vol=0.45),
       dict(src=X + 'aww.mp3', seg=8, off=3.6, len=2.2, vol=0.4),
       dict(src=X + 'fire_whoosh.mp3', fromEnd=0.45, ss=0.0, len=0.45, vol=0.55)]
SFX += [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.45) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = True
