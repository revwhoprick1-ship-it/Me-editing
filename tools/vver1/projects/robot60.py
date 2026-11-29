"""VVER1 project: Kill The Robot To Survive (Mack Hopkins). 30-second full mini-story, whole sentences only:
"you'd shoot a little girl" -> 60 seconds -> ONE OF THEM IS A ROBOT -> the easiest question -> she can't answer -> payoff: "She's human then."
Mid-film resolution (no ending spoiler). Never use 838-909 (ad) or 1790+ (ending). Cuts sit in pauses (word timings: film.words.json)."""
NAME = 'robot60'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
MUSIC = dict(src='bg/sybau.mp3', drop_src=49.34, vol=0.20, vol_after=0.14)
FIXES = {}
DROP = {}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'

SHOTS = [
    dict(a=466.00, b=468.25),                       # 0  "you'd shoot a little girl!" / "This is not a little girl!"
    dict(a=487.45, b=489.45),                       # 1  "60 seconds go by, she gets a gun."
    dict(a=496.51, b=498.43, zoom=[1.0, 1.12], rot=[0, -2.7], duck=True, nosubs=True),   # 2  TITLE (gun on her)
    dict(a=533.64, b=534.84, look='butthen', x=960, nosubs=True, duck=True),             # 3  BUT THEN... (the clock)
    dict(a=581.55, b=587.85),                       # 4  "30 seconds. Do you remember anything you had to eat before you got here? ..." / "Two nights ago, we had for dinner..."
    dict(a=587.85, b=588.95, nosubs=True),          # 5  ?!  (her, silent)
    dict(a=590.65, b=592.15, nosubs=True),          # 6  *CAN'T REMEMBER* (her, silent)
    dict(a=603.50, b=605.00, nosubs=True),          # 7  *WAIT FOR IT* (stranger, silent stare)
    dict(a=607.55, b=616.20, look='payoff'),        # 8  "An AI can think of anything... Not having an answer to the easiest question ever? That's more human than AI."
    dict(a=622.70, b=625.25, look='final'),         # 9  "That's that. She's human then."
]

TYPE = 'res/typing 2 sfx.mp3'; KEYS = 'res/keyboard-typing.mp3'; BELL = 'res/jorho-ting.mp3'; DING = 'res/ding sfx.mp3'
RISER = 'res/riser sfx.mp3'; RING = 'res/akward sfx.mp3'; SWOOSH = 'res/swoosh-sound-effects (1).mp3'; WHOOSH = 'res/fast-whoosh.mp3'; POP = 'res/jorho-pop.mp3'
def cap(shot, label, parts, at=0.0, y=0.52):
    """context label + one line, with the typing burst and the high bell it always comes with"""
    return [dict(kind='caption', shot=shot, at=at, to=(shot, None), y=y, label=label, parts=parts),
            dict(kind='sfx', shot=shot, at=at, src=KEYS, vol=0.35, dur=0.45),
            dict(kind='sfx', shot=shot, at=at + 0.02, src=BELL, vol=0.22, dur=1.0)]

EVENTS = [
    *cap(0, 'OLD MAN:', [['*DEFENDING', W], ['HER*', G]]),
    dict(kind='sfx', shot=1, at=0.0, src=SWOOSH, vol=0.4, dur=0.4),
    *cap(1, 'COP:', [['*GIVES HER', W], ['60 SECONDS*', R]]),
    # title
    dict(kind='flash', shot=2, at=0, dur=0.30, color='#F5B800'),
    dict(kind='type', shot=2, at=0.0, to=(2, None), y=0.58, size=92, rows=[[['*ONE OF', R], ['THEM IS', W]], [['A ROBOT*', Y]]]),
    dict(kind='arrow', shot=2, at=0.04, to=(2, None)),
    dict(kind='sfx', shot=2, at=-1.75, src=RISER, vol=0.5, dur=1.8),
    dict(kind='sfx', shot=2, at=0.0, src=TYPE, vol=0.6, dur=0.55),
    dict(kind='sfx', shot=2, at=0.06, src=RING, vol=0.5, dur=1.5),
    dict(kind='sfx', shot=2, at=0.0, src='res/camera flash sfx.mp3', vol=0.35, dur=0.6),
    # BUT THEN
    dict(kind='type', shot=3, at=0.03, to=(3, None), y=0.53, size=88, rows=[[['BUT THEN...', C]]]),
    dict(kind='sfx', shot=3, at=-1.2, src=RISER, vol=0.45, dur=1.25),
    dict(kind='sfx', shot=3, at=0.0, src=DING, vol=0.45, dur=1.3),
    dict(kind='sfx', shot=3, at=0.03, src=TYPE, vol=0.6, dur=0.5),
    *cap(4, 'STRANGER:', [['*THE EASIEST', W], ['QUESTION*', Y]]),
    # reaction block
    dict(kind='pop', shot=5, at=0.05, dur=1.0, text='?!', color=G),
    dict(kind='sfx', shot=5, at=0.05, src=POP, vol=0.5, dur=0.3),
    dict(kind='sfx', shot=5, at=0.05, src=RING, vol=0.5, dur=1.5),
    dict(kind='label', shot=6, at=0.0, to=(6, None), text="*CAN'T REMEMBER*", color=Y),
    dict(kind='sfx', shot=6, at=0.0, src=KEYS, vol=0.35, dur=0.45),
    dict(kind='sfx', shot=6, at=0.02, src=BELL, vol=0.22, dur=1.0),
    dict(kind='sfx', shot=7, at=-0.6, src=RISER, vol=0.3, dur=0.65),
    dict(kind='type', shot=7, at=0.05, to=(7, None), y=0.58, size=78, rows=[[['*WAIT FOR IT*', P]]]),
    dict(kind='sfx', shot=7, at=0.0, src=TYPE, vol=0.6, dur=0.6),
    dict(kind='sfx', shot=8, at=-1.45, src=RISER, vol=0.5, dur=1.5),
    # payoff
    dict(kind='overlay', shot=8, at=0.0, dur=0.85, emoji='heart'),
    dict(kind='sfx', shot=8, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),
    *cap(9, 'OLD MAN:', [['*SHE', W], ['PASSED*', G]]),
    dict(kind='sfx', shot=9, at=1.3, src=DING, vol=0.35, dur=1.2),
]
