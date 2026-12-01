"""Marlon clip 5 (VVER2): his first job at a retirement home (humbling story) -> now. Source: Whop Originals x Marlon."""
NAME = 'm5'
SRC = 'footage/marlon/src.mp4'
SRC_STATIC = 'xs/marlon.mp4'
GRADE = "hqdn3d=1.2:1.2:2.5:2.5,curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.08:saturation=1.08:gamma=0.98,vibrance=intensity=0.16,cas=strength=0.85,unsharp=5:5:0.95:5:5:0"
STEMS = [('footage/marlon/sep/htdemucs/job/vocals.wav', 720.0, 70.0)]
WORDS = [('footage/marlon/job_v.words.json', 720.0)]
CENSOR = {'FUCKING': 'F*CKING', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {'NINE TO FIVE.': '9 TO 5.', 'NASTY': 'NASTY,'}
COLORS = {'SH*T': 'yellow', 'BED': 'red', 'FLOOR': 'red', 'WALLS.': 'red', 'FIRST': 'yellow', 'JOB': 'yellow', 'ELDERLY': 'cyan', 'RETIREMENT': 'cyan',
          'TALK': 'cyan', 'FUNCTION': 'cyan', 'HUMBLING': 'green', 'NASTY': 'red', 'MOM': 'pink', 'CONTROL': 'yellow', 'RISKS.': 'green', 'LOT': 'green'}
LINE_CHARS = 24
CAP_Y = 1330
MUSIC = dict(src='footage/xstariix/songs/blue.mp3', start=81.6, rate=0.84, vol=0.15)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1205
E_ = 'xs/emoji/'; M_ = 'xs/meme/'
SEGS = [
  # 0 HOOK
  dict(aud=[(754.50, 761.95, 'pin_in', 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.9, text="*MARLON'S FIRST JOB*", color=Y, y=AY),
           dict(kind='punch', at=3.12 - 2 / 23.976, dur=2 / 23.976), dict(kind='flash', at=3.12, dur=0.75, color=R),
           dict(kind='emoji', at=3.12, src=E_ + 'nauseated-face_1f922.png', size=190, y=820, x=840)]),
  # 1 what the job was
  dict(aud=[(725.70, 732.00, 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=0.0, dur=2.5, text='*BEFORE THE FAME*', color=C, y=AY), dict(kind='flash', at=4.3, dur=0.55, color=C)]),
  # 2 who he looked after
  dict(aud=[(738.55, 742.75, 'pin_in', 'pin_out')], v=[('sync', 'face', 480, 1.0)]),
  # 3 humbling
  dict(aud=[(762.24, 766.75, 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='flash', at=0.6, dur=0.55, color=G), dict(kind='emoji', at=2.9, src=M_ + 'laugh.png', size=180, y=820, x=840)]),
  # 4 the respect moment
  dict(aud=[(766.95, 772.30, 'pin_in', 'pin_out')], v=[('sync', 'face', 480, 1.0)],
       fx=[dict(kind='action', at=2.4, dur=2.6, text='*RESPECT*', color=PK, y=AY), dict(kind='flash', at=2.4, dur=0.55, color=PK),
           dict(kind='emoji', at=2.4, src=E_ + 'folded-hands_1f64f.png', size=180, y=820, x=840)]),
  # 5 it taught him
  dict(aud=[(773.85, 778.40, 'pin_out')], v=[('sync', 'face', 480, 1.0)], fx=[dict(kind='flash', at=3.6, dur=0.55, color=G)]),
  # 6 NOW: the Brabus
  dict(aud=[(782.0, 784.6)], nocaps=True, nosnap=True, v=[(782.0, 960, 480, 1.0)], tail=0.0,
       fx=[dict(kind='punch', at=0.0, dur=2 / 23.976), dict(kind='flash', at=2 / 23.976, dur=0.75, color=G),
           dict(kind='overlay', at=0.1, src=M_ + 'moneyfall_a.webm', from_=4.0),
           dict(kind='action', at=0.1, text='*NOW HE DRIVES THIS*', color=G, y=AY)]),
]
GLOBAL_FX = [dict(kind='fire', f0=0, f1=12, from_=2.6, mode='out'), dict(kind='fire', fromEnd=7, from_=0.80, mode='in')]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'fire_whoosh.mp3', at=0.0, ss=0.30, len=1.3, vol=0.55),
       dict(src=X + 'vineboom.mp3', seg=0, off=3.12, len=1.2, vol=0.55),
       dict(src=X + 'bruh.mp3', seg=0, off=5.3, len=0.85, vol=0.5),
       dict(src=X + 'aww.mp3', seg=4, off=2.4, len=2.2, vol=0.4),
       dict(src=X + 'cash.mp3', seg=6, off=0.1, len=1.6, vol=0.55),
       dict(src=X + 'fire_whoosh.mp3', fromEnd=0.45, ss=0.0, len=0.45, vol=0.55)]
SFX += [dict(src=X + 'keys.mp3', seg=i, off=e['at'], len=min(0.9, 0.04 * len(e['text'])), vol=0.45) for i, S in enumerate(SEGS) for e in S.get('fx', []) if e['kind'] == 'action']
AUTO_SFX = True
