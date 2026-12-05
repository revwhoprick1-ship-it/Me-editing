"""Marlon clip 4 (VVER2): Junior yells from the balcony, throws a ball in the pool, then denies it. Source: Whop Originals x Marlon."""
NAME = 'm4'
SRC = 'footage/marlon/src.mp4'
SRC_STATIC = 'xs/marlon.mp4'
GRADE = "hqdn3d=1.2:1.2:2.5:2.5,curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.08:saturation=1.08:gamma=0.98,vibrance=intensity=0.16,cas=strength=0.85,unsharp=5:5:0.95:5:5:0"
STEMS = [('footage/marlon/sep/htdemucs/jr/vocals.wav', 295.0, 140.0)]
WORDS = [('footage/marlon/jr_m.words.json', 0.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'F**KER.': 'F*CKER.', "WHO'S IN THE BALL": 'WHO THREW THE BALL', 'HARD TO SLAP': 'HARD SLAP'}
COLORS = {'WORK.': 'red', 'GOD': 'red', 'DAMN': 'red', 'JUNIORS': 'yellow', 'JUNIOR.': 'yellow', 'SENIOR.': 'green', 'SH*T.': 'yellow', 'SLAP': 'red',
          'STRANGLE': 'red', 'LUCKY.': 'yellow', 'BALL': 'cyan', 'OUTSIDE?': 'cyan', 'NO': 'red', 'NO.': 'red', 'WORKING.': 'yellow', 'WORKING': 'yellow',
          'STREAMS': 'cyan', 'GROUND': 'yellow', 'SURE.': 'green'}
LINE_CHARS = 24
CAP_Y = 1330
MUSIC = dict(src='footage/xstariix/songs/funkab.mp3', start=58.5, rate=0.95, vol=0.16)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1205
E_ = 'xs/emoji/'; M_ = 'xs/meme/'
SEGS = [
  # 0 HOOK: Junior yelling from the balcony
  dict(aud=[(316.20, 318.95)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=0.05, dur=0.75, color=R), dict(kind='action', at=0.05, dur=2.6, text='*JUNIOR IS NOT HAPPY*', color=R, y=AY)]),
  # 1 who is Junior
  dict(aud=[(322.57, 326.05)], v=[('sync', 1040, 480, 1.0)],
       fx=[dict(kind='emoji', at=2.9, src=E_ + 'skull-and-crossbones_2620-fe0f.png', size=180, y=820, x=840)]),
  # 2 ...then the ball lands in the pool
  dict(aud=[(329.30, 331.90)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='punch', at=0.45 - 2 / 23.976, dur=2 / 23.976), dict(kind='flash', at=0.45, dur=0.55, color=Y),
           dict(kind='action', at=0.45, dur=2.15, text='*HE THREW THE BALL*', color=C, y=AY)]),
  # 3 "go up there and strangle him, he's lucky"
  dict(aud=[(332.05, 336.0)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='emoji', at=2.9, src=M_ + 'laugh.png', size=190, y=820, x=840)]),
  # 4 a few moments later...
  dict(raw=dict(video='xs/m2_fm.mp4', audio='footage/xs_m2/fm.wav', dur=1.58), v=[(0, 960, 487, 1.0)], noenter=True),
  # 5 "are you the one who threw the ball?" "no no no... as you can see, I'm working"
  dict(aud=[(407.55, 413.20)], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.4, text='*TIME TO CONFRONT HIM*', color=Y, y=AY), dict(kind='flash', at=2.45, dur=0.55, color=PK), dict(kind='emoji', at=3.6, src=M_ + 'think.png', size=200, y=820, x=840),
           dict(kind='action', at=2.45, dur=3.1, text='*HE DENIED IT*', color=PK, y=AY)]),
  # 6 "so you got two streams up"
  dict(aud=[(413.49, 416.20)], v=[('sync', 'face', 480, 1.0)]),
  # 7 "he's on the ground right now for sure"
  dict(aud=[(421.81, 423.45)], v=[('sync', 'face', 480, 1.0)], tail=0.6,
       fx=[dict(kind='emoji', at=0.4, src=M_ + 'laugh.png', size=200, y=820, x=840),
           dict(kind='action', at=0.4, text='*JUNIOR GOT EXPOSED*', color=G, y=AY)]),
]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'), dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'fire_whoosh.mp3', at=0.0, ss=0.30, len=1.3, vol=0.55),
       dict(src=X + 'bruh.mp3', seg=1, off=2.9, len=0.85, vol=0.5),
       dict(src=X + 'vineboom.mp3', seg=2, off=0.45, len=1.2, vol=0.55),
       dict(src=X + 'mogged.mp3', seg=3, off=2.9, len=1.0, vol=0.4),
       dict(src=X + 'huh.mp3', seg=5, off=2.45, len=1.0, vol=0.5),
       dict(src=X + 'glitch.mp3', seg=5, off=3.6, len=1.2, vol=0.5),
       dict(src=X + 'bruh.mp3', seg=7, off=0.4, len=0.85, vol=0.5),
       dict(src=X + 'fire_whoosh.mp3', fromEnd=0.45, ss=0.0, len=0.45, vol=0.55)]
SFX += [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.45) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = True
