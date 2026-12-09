"""ExtraEmily x Emiru (Fortnite Creative horror map): Emily gets attacked by the painting monster. VVER2 + feedback.
Split screen (face cam top, gameplay bottom) prebuilt into footage/emiru/stack.mov (720p60 VOD -> 1080x1920 @30)."""
NAME = 'e1'
SRC = 'footage/emiru/stack.mov'
SRC_STATIC = 'xs/emily_stack.mov'
SRC_W, SRC_H = 1080, 1920
VH = 1920
GRADE = "eq=contrast=1.05:saturation=1.08,cas=strength=0.7,unsharp=5:5:0.7:5:5:0"
STEMS = [('footage/emiru/stack.wav', 0.0, 28.0)]
WORDS = [('footage/emiru/emily.words.json', -979.0)]
CENSOR = {}
FIX = {}
COLORS = {'GOD': 'red', 'GOD.': 'red', 'INTENSE.': 'yellow', 'GONE.': 'cyan', 'SIR.': 'yellow', 'ALONE': 'red', 'PLEASE.': 'red', 'GOOD.': 'green'}
LINE_CHARS = 20
CAP_Y = 1440
MUSIC = dict(src='footage/xstariix/songs/funkab.mp3', start=58.5, rate=0.95, vol=0.0)
G, R, Y, C, PK = '#22ff3a', '#ff2020', '#ffe600', '#2ee6ff', '#ff3df2'
AY = 1315
SEGS = [
  dict(aud=[(5.90, 25.10, 'pin_in', 'pin_out')], v=[(5.90, 540, 960, 1.0)],
       fx=[dict(kind='action', at=7.1, dur=3.4, text='*IT CAME OUT OF THE PAINTING*', color=PK, y=AY),
           dict(kind='flash', at=10.6, dur=0.75, color=R)]),
]
GLOBAL_FX = [dict(kind='title', f0=0, text='EXTRAEMILY GOT | ~JUMPSCARED IN FORTNITE', color='red', y=70)]
X = 'public/xs/sfx/'
SFX = [dict(src=X + 'keys.mp3', seg=0, off=7.1, len=0.9, vol=0.3),
       dict(src=X + 'vineboom.mp3', seg=0, off=10.6, len=1.2, vol=0.35)]
AUTO_SFX = False
ENTER = []
