"""VVER1 (dialogue): the surgeon reveals what the robot really is. Film audio throughout. No ad / ending footage."""
NAME = 'body'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
MUSIC = dict(src='bg/sybau.mp3', drop_src=49.34, vol=0.20, vol_after=0.14)
FIXES = {'ENSURE INTERACTIONS': 'SHOWS EMOTIONS'}
DROP = {}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'
SHOTS = [
    dict(a=297.25, b=303.00),                         # 0  "Atlas was working on a project. Ironically, something they couldn't trust machines to operate on."
    dict(a=309.20, b=310.60),                         # 1  "They built a body,"
    dict(a=310.60, b=312.80, zoom=[1.0, 1.12], rot=[0, -2.7], nosubs=True, duck=True),   # 2  TITLE (the white eyes)
    dict(a=312.75, b=315.95),                         # 3  "not a machine that looks like a body. A real body."
    dict(a=316.00, b=318.60),                         # 4  "One that bleeds,"  (chip in the forehead)
    dict(a=323.80, b=325.20, look='butthen', nosubs=True, duck=True),   # 5  BUT THEN (green eye in the dark)
    dict(a=332.90, b=338.60),                         # 6  "But never real enough to fake those little emotions that take place during the conversation."
    dict(a=338.60, b=339.10, nosubs=True),            # 7  ?!
    dict(a=339.30, b=344.20, look='payoff'),          # 8  "If you were pretending to be one of us, you'd avoid this altogether"
    dict(a=348.60, b=350.95, look='final'),           # 9  "by hiding your face."
]
TYPE = 'res/typing 2 sfx.mp3'; KEYS = 'res/keyboard-typing.mp3'; BELL = 'res/jorho-ting.mp3'; DING = 'res/ding sfx.mp3'
RISER = 'res/riser sfx.mp3'; RING = 'res/akward sfx.mp3'; SWOOSH = 'res/swoosh-sound-effects (1).mp3'; WHOOSH = 'res/fast-whoosh.mp3'; POP = 'res/jorho-pop.mp3'
def cap(shot, label, parts, at=0.0, y=0.52):
    """context label + one line, with the typing burst and the high bell it always comes with"""
    return [dict(kind='caption', shot=shot, at=at, to=(shot, None), y=y, label=label, parts=parts),
            dict(kind='sfx', shot=shot, at=at, src=KEYS, vol=0.35, dur=0.45),
            dict(kind='sfx', shot=shot, at=at + 0.02, src=BELL, vol=0.22, dur=1.0)]
EVENTS = [
    *cap(0, 'SURGEON:', [['*WORKED FOR', W], ['ATLAS*', C]]),
    dict(kind='sfx', shot=1, at=0.0, src=WHOOSH, vol=0.35, dur=0.5),
    dict(kind='flash', shot=2, at=0, dur=0.30, color='#F5B800'),
    dict(kind='type', shot=2, at=0.0, to=(2, None), y=0.58, size=92, rows=[[['*THE ROBOT', W]], [['BLEEDS*', R]]]),
    dict(kind='arrow', shot=2, at=0.04, to=(2, None)),
    dict(kind='sfx', shot=2, at=-1.75, src=RISER, vol=0.5, dur=1.8),
    dict(kind='sfx', shot=2, at=0.0, src=TYPE, vol=0.6, dur=0.55),
    dict(kind='sfx', shot=2, at=0.06, src=RING, vol=0.45, dur=1.5),
    dict(kind='sfx', shot=2, at=0.0, src='res/camera flash sfx.mp3', vol=0.35, dur=0.6),
    *cap(3, 'SURGEON:', [['*A REAL', W], ['BODY*', R]]),
    dict(kind='type', shot=5, at=0.03, to=(5, None), y=0.53, size=88, rows=[[['BUT THEN...', C]]]),
    dict(kind='sfx', shot=5, at=-1.2, src=RISER, vol=0.45, dur=1.25),
    dict(kind='sfx', shot=5, at=0.0, src=DING, vol=0.45, dur=1.3),
    dict(kind='sfx', shot=5, at=0.03, src=TYPE, vol=0.6, dur=0.5),
    *cap(6, 'SURGEON:', [['*ITS ONE', W], ['WEAKNESS*', Y]]),
    dict(kind='pop', shot=7, at=0.0, dur=0.7, text='?!', color=G),
    dict(kind='sfx', shot=7, at=0.0, src=POP, vol=0.5, dur=0.3),
    dict(kind='sfx', shot=7, at=0.0, src=RING, vol=0.45, dur=1.5),
    dict(kind='sfx', shot=8, at=-0.65, src=RISER, vol=0.45, dur=0.7),
    dict(kind='overlay', shot=8, at=0.0, dur=0.85, emoji='1f628'),
    dict(kind='sfx', shot=8, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),
    dict(kind='label', shot=9, at=0.0, to=(9, None), text='*HIDING HER FACE*', color=R),
    dict(kind='sfx', shot=9, at=0.0, src=KEYS, vol=0.35, dur=0.45),
    dict(kind='sfx', shot=9, at=0.02, src=BELL, vol=0.22, dur=1.0),
]
