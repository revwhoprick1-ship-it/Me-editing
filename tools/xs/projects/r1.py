"""Kill The Robot To Survive (VVER2): Walter begs before his turn with the gun. No ending / twist / climax. @MackHopkins campaign."""
NAME = 'r1'
SRC = 'footage/vver1/film.mp4'
SRC_STATIC = 'xs/robot.mp4'
VH = 1080
GRADE = "hqdn3d=1.2:1.2:2.5:2.5,curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.08:saturation=1.08:gamma=0.98,vibrance=intensity=0.16,cas=strength=0.85,unsharp=5:5:0.95:5:5:0"
STEMS = [('footage/vver1/sep/htdemucs/wl/vocals.wav', 1400.0, 130.0)]
WORDS = [('footage/vver1/wl_v.words.json', 1400.0)]
CENSOR = {}
FIX = {'SHANNA': 'TIANA', 'SHANNA!': 'TIANA!', 'SHANNA,': 'TIANA,'}
COLORS = {'64': 'yellow', 'TEACHER': 'yellow', 'WIFE': 'green', 'GRANDKIDS': 'green', 'ANYTHING': 'red', 'DINNER.': 'cyan', 'TIANA': 'pink', 'HIM!': 'red',
          'HIM': 'red', 'ROULETTE': 'red', 'BULLETPROOF': 'yellow', 'INSIST': 'red', 'GUN': 'red', 'HEAD?': 'red', 'OLD': 'yellow', 'MAN.': 'red', 'PROBLEM': 'yellow'}
LINE_CHARS = 24
CAP_Y = 1330
MUSIC = dict(src='footage/xstariix/songs/impostor.mp3', start=20.0, rate=1.0, vol=0.15)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1205
E_ = 'xs/emoji/'; M_ = 'xs/meme/'
SEGS = [
  dict(aud=[(1406.97, 1412.40, 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.6, text='*IS THE OLD MAN THE AI?*', color=Y, y=AY), dict(kind='flash', at=2.05, dur=0.55, color=Y)]),
  dict(aud=[(1419.83, 1424.05, 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='emoji', at=1.0, src=E_ + 'loudly-crying-face_1f62d.png', size=180, y=820, x=840)]),
  dict(aud=[(1433.33, 1437.60)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=0.0, dur=0.55, color=PK), dict(kind='action', at=0.0, dur=2.2, text='*HE BEGS FOR HELP*', color=PK, y=AY)]),
  dict(aud=[(1451.46, 1452.62), (1457.69, 1462.90)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=5.6, dur=0.75, color=R), dict(kind='action', at=1.2, dur=3.0, text='*SHE THINKS IT\'S HIM*', color=R, y=AY),
           dict(kind='emoji', at=5.6, src=E_ + 'face-screaming-in-fear_1f631.png', size=180, y=820, x=840)]),
  dict(aud=[(1480.74, 1482.95)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.2, text='*1 BULLET. 6 CHAMBERS.*', color=R, y=AY)]),
  dict(aud=[(1497.22, 1503.00)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=4.6, dur=0.55, color=Y), dict(kind='emoji', at=4.6, src=E_ + 'exploding-head_1f92f.png', size=180, y=820, x=840)]),
  dict(aud=[(1505.58, 1509.90)], v=[('sync', 'face', 480, 1.0)], tail=0.6,
       fx=[dict(kind='punch', at=0.0, dur=2 / 23.976), dict(kind='flash', at=2 / 23.976, dur=0.75, color=R),
           dict(kind='action', at=2.4, text='*WOULD YOU PULL IT?*', color=R, y=AY)]),
]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'), dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'fire_whoosh.mp3', at=0.0, ss=0.30, len=1.3, vol=0.55),
       dict(src=X + 'shock.mp3', seg=3, off=5.5, len=1.0, vol=0.5),
       dict(src=X + 'crowdshock.mp3', seg=5, off=4.6, len=1.4, vol=0.45),
       dict(src=X + 'vineboom.mp3', seg=6, off=0.0, len=1.2, vol=0.55),
       dict(src=X + 'fire_whoosh.mp3', fromEnd=0.45, ss=0.0, len=0.45, vol=0.55)]
SFX += [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.45) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = True
