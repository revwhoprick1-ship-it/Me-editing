"""Marlon Botswana b5: the guide drinks the delta water -> 'can I drink it?' 'NO' -> 'I wanna taste it' -> 'tastes funky'"""
NAME = 'b5'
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
STEMS = [('footage/marlon2/sep/htdemucs/reed/vocals.wav', 2160.0, 90.0)]
FIX = {'BODY TO EAT?': 'BODY USED TO IT?', 'TREAT': 'TREAT'}
COLORS = {'WATER': 'cyan', 'SOIL.': 'yellow', 'NO': 'red', 'NO,': 'red', 'SYSTEM': 'red', 'THIRSTY': 'cyan', 'TELLING': 'yellow', 'TASTE': 'yellow',
          'FLORIDA.': 'yellow', 'FUNKY': 'green', 'FUNKY?': 'green', 'SLOWLY': 'yellow'}
MUSIC = dict(src='footage/xstariix/songs/cheer.mp3', start=30.0, rate=1.0, rel_db=-10)
SEGS = [
  dict(aud=[(2170.65, 2176.45, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)], fx=[dict(kind='flash', at=4.6, dur=0.55, color=R)]),
  dict(aud=[(2178.65, 2183.05, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)]),
  dict(aud=[(2184.85, 2195.2, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)],
       fx=[dict(kind='action', at=7.4, dur=2.9, text='*HE REALLY WANTED A SIP*', color=Y, y=AY)]),
  dict(aud=[(2229.0, 2239.9, 'pin_in', 'pin_out')], v=[('sync', 'face', 540, 1.0)],
       fx=[dict(kind='action', at=6.8, dur=4.1, text='*DIAMONDS HELP PROTECT THE DELTA*', color=C, y=AY)]),
]
GLOBAL_FX = [dict(kind='title', f0=0, text='MARLON WANTED TO DRINK | THE ~SWAMP WATER', color='cyan', y=200)]
SFX = [dict(src=X + 'huh.mp3', seg=0, off=4.6, len=1.0, vol=0.35), dict(src=X + 'bruh.mp3', seg=2, off=8.9, len=0.85, vol=0.35)] + keys(SEGS)
