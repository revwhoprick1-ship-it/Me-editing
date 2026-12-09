"""VVER1 project #2: Walter begs (Kill The Robot To Survive). Was: 30-second full mini-story, whole sentences only:
"you'd shoot a little girl" -> 60 seconds -> ONE OF THEM IS A ROBOT -> the easiest question -> she can't answer -> payoff: "She's human then."
Mid-film resolution (no ending spoiler). Never use 838-909 (ad) or 1790+ (ending). Cuts sit in pauses (word timings: film.words.json)."""
NAME = 'walter'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
MUSIC = dict(src='bg/sybau.mp3', drop_src=49.34, vol=0.20, vol_after=0.14)
FIXES = {}
DROP = {}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'

SHOTS = [
    dict(a=1406.90, b=1411.22),                     # 0  "I'm 64 years old, I'm a teacher, I've got a wife,"
    dict(a=1413.00, b=1415.60, zoom=[1.0, 1.12], rot=[0, -2.7], duck=True, nosubs=True),   # 1  TITLE (Walter crying, silent)
    dict(a=1421.60, b=1428.40),                     # 2  "I'll tell you what I have for dinner. I'll tell you my mother's name, anything, please."
    dict(a=1449.00, b=1450.20, look='butthen', nosubs=True, duck=True),                     # 3  BUT THEN... (the timer)
    dict(a=1457.55, b=1462.60),                     # 4  "If your Russian roulette game is a bulletproof measure, then yes, it's him."
    dict(a=1478.50, b=1480.50, nosubs=True),        # 5  ?! / *HE'S NEXT* (Walter, silent)
    dict(a=1488.20, b=1489.80, nosubs=True),        # 6  WAIT FOR IT (Walter, silent)
    dict(a=1499.62, b=1502.95, look='payoff'),      # 7  "you'd force an old man to point a loaded gun at his own head."
    dict(a=1508.20, b=1509.95, look='final'),       # 8  "You don't know if you really are a man."
]

TYPE = 'res/typing 2 sfx.mp3'; KEYS = 'res/keyboard-typing.mp3'; BELL = 'res/jorho-ting.mp3'; DING = 'res/ding sfx.mp3'
RISER = 'res/riser sfx.mp3'; RING = 'res/akward sfx.mp3'; SWOOSH = 'res/swoosh-sound-effects (1).mp3'; WHOOSH = 'res/fast-whoosh.mp3'; POP = 'res/jorho-pop.mp3'
def cap(shot, label, parts, at=0.0, y=0.52):
    """context label + one line, with the typing burst and the high bell it always comes with"""
    return [dict(kind='caption', shot=shot, at=at, to=(shot, None), y=y, label=label, parts=parts),
            dict(kind='sfx', shot=shot, at=at, src=KEYS, vol=0.35, dur=0.45),
            dict(kind='sfx', shot=shot, at=at + 0.02, src=BELL, vol=0.22, dur=1.0)]

EVENTS = [
    *cap(0, 'OLD MAN:', [['*BEGGING FOR', W], ['HIS LIFE*', R]]),
    dict(kind='flash', shot=1, at=0, dur=0.30, color='#F5B800'),
    dict(kind='type', shot=1, at=0.0, to=(1, None), y=0.58, size=92, rows=[[['*THEY THINK', W], ["HE'S", W]], [['THE ROBOT*', R]]]),
    dict(kind='arrow', shot=1, at=0.04, to=(1, None)),
    dict(kind='sfx', shot=1, at=-1.75, src=RISER, vol=0.5, dur=1.8),
    dict(kind='sfx', shot=1, at=0.0, src=TYPE, vol=0.6, dur=0.55),
    dict(kind='sfx', shot=1, at=0.06, src=RING, vol=0.5, dur=1.5),
    dict(kind='sfx', shot=1, at=0.0, src='res/camera flash sfx.mp3', vol=0.35, dur=0.6),
    *cap(2, 'OLD MAN:', [['*WILL SAY', W], ['ANYTHING*', Y]]),
    dict(kind='type', shot=3, at=0.03, to=(3, None), y=0.53, size=88, rows=[[['BUT THEN...', C]]]),
    dict(kind='sfx', shot=3, at=-1.2, src=RISER, vol=0.45, dur=1.25),
    dict(kind='sfx', shot=3, at=0.0, src=DING, vol=0.45, dur=1.3),
    dict(kind='sfx', shot=3, at=0.03, src=TYPE, vol=0.6, dur=0.5),
    *cap(4, 'SURGEON:', [['*POINTS AT', W], ['HIM*', R]]),
    dict(kind='pop', shot=5, at=0.05, dur=0.8, text='?!', color=G),
    dict(kind='sfx', shot=5, at=0.05, src=POP, vol=0.5, dur=0.3),
    dict(kind='sfx', shot=5, at=0.05, src=RING, vol=0.5, dur=1.5),
    dict(kind='label', shot=5, at=0.85, to=(5, None), text="*HE'S NEXT*", color=Y),
    dict(kind='sfx', shot=5, at=0.85, src=KEYS, vol=0.35, dur=0.45),
    dict(kind='sfx', shot=5, at=0.87, src=BELL, vol=0.22, dur=1.0),
    dict(kind='sfx', shot=6, at=-0.6, src=RISER, vol=0.3, dur=0.65),
    dict(kind='type', shot=6, at=0.05, to=(6, None), y=0.58, size=78, rows=[[['*WAIT FOR IT*', P]]]),
    dict(kind='sfx', shot=6, at=0.0, src=TYPE, vol=0.6, dur=0.6),
    dict(kind='sfx', shot=7, at=-1.45, src=RISER, vol=0.5, dur=1.5),
    dict(kind='overlay', shot=7, at=0.0, dur=0.85, emoji='1f494'),
    dict(kind='sfx', shot=7, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),
    *cap(8, 'STRANGER:', [['*NO', W], ['MERCY*', R]]),
    dict(kind='sfx', shot=8, at=0.0, src=SWOOSH, vol=0.55, dur=0.4),
]
