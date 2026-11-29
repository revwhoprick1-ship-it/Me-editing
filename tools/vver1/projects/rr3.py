"""Clip 3 final: VVER1 + full scary AI narration (ElevenLabs "Jack - Deep Dark Horror Narrator") over the Russian roulette test.
Every shot shows a face, no filler. Music: White Rabbit's Bells - Tomb Gazer (30 s preview). Payoff = Mac's real line."""
NAME = 'rr3'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
VO = dict(words='footage/robot/vo_rr3.words.json', shot=0, at=0.0)
MUSIC = dict(src='bg/whiterabbit.mp3', drop_src=21.0, vol=0.22, vol_after=0.14)
FIXES = {}
DROP = {}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'
M = dict(mute=True, nosubs=True)
SHOTS = [
    dict(a=927.30, b=931.75, **M),                  # 0  0.0  "They said a real AI would never put itself in danger."  Mac
    dict(a=1000.00, b=1001.55, **M),                # 1  4.45 "So he made a plan."  Jenna
    dict(a=1002.00, b=1003.00, **M),                # 2  6.0  "One bullet."  Walter
    dict(a=966.60, b=970.00, zoom=[1.0, 1.12], rot=[0, -2.7], **M),   # 3  7.0 "Spin the cylinder..."  TITLE  Jenna
    dict(a=1017.00, b=1018.40, look='butthen', **M),                   # 4 10.4 "And then..."  Walter
    dict(a=1012.00, b=1014.20, **M),                # 5 11.8  "he pressed the gun against his own head."  Mac
    dict(a=1020.00, b=1022.00, **M),                # 6 14.0  "One in six..."  Mac  ?!
    dict(a=1023.00, b=1024.30, **M),                # 7 16.0  "...last thing he ever feels."  Jenna  *1 IN 6*
    dict(a=1026.90, b=1029.90, **M),                # 8 17.3  "Because a machine would never take that risk... right?"  WAIT
    dict(a=1030.00, b=1035.05, look='payoff'),      # 9 20.3  film: "Would it ever make sense for an AI ... to pull this trigger?"
    dict(a=1037.35, b=1038.40, look='final'),       # 10      film: "It would, right?"
]
TYPE = 'res/typing 2 sfx.mp3'; KEYS = 'res/keyboard-typing.mp3'; BELL = 'res/jorho-ting.mp3'; DING = 'res/ding sfx.mp3'
RISER = 'res/riser sfx.mp3'; RING = 'res/akward sfx.mp3'; SWOOSH = 'res/swoosh-sound-effects (1).mp3'; WHOOSH = 'res/fast-whoosh.mp3'; POP = 'res/jorho-pop.mp3'
def cap(shot, label, parts, at=0.0, y=0.52):
    """context label + one line, with the typing burst and the high bell it always comes with"""
    return [dict(kind='caption', shot=shot, at=at, to=(shot, None), y=y, label=label, parts=parts),
            dict(kind='sfx', shot=shot, at=at, src=KEYS, vol=0.35, dur=0.45),
            dict(kind='sfx', shot=shot, at=at + 0.02, src=BELL, vol=0.22, dur=1.0)]
EVENTS = [
    dict(kind='sfx', shot=0, at=0.0, src='vo/rr3.mp3', vol=1.0, dur=20.7),
    *cap(1, 'MAC:', [['*HAS A', W], ['PLAN*', C]]),
    dict(kind='sfx', shot=2, at=0.0, src=WHOOSH, vol=0.35, dur=0.5),
    dict(kind='flash', shot=3, at=0, dur=0.30, color='#F5B800'),
    dict(kind='type', shot=3, at=0.0, to=(3, None), y=0.58, size=92, rows=[[['*ONE', W], ['BULLET.', R]], [['SIX CHAMBERS*', Y]]]),
    dict(kind='arrow', shot=3, at=0.04, to=(3, None)),
    dict(kind='sfx', shot=3, at=-1.0, src=RISER, vol=0.5, dur=1.05),
    dict(kind='sfx', shot=3, at=0.0, src=TYPE, vol=0.6, dur=0.55),
    dict(kind='sfx', shot=3, at=0.06, src=RING, vol=0.45, dur=1.5),
    dict(kind='sfx', shot=3, at=0.0, src='res/camera flash sfx.mp3', vol=0.35, dur=0.6),
    dict(kind='type', shot=4, at=0.03, to=(4, None), y=0.53, size=88, rows=[[['BUT THEN...', C]]]),
    dict(kind='sfx', shot=4, at=-1.2, src=RISER, vol=0.45, dur=1.25),
    dict(kind='sfx', shot=4, at=0.0, src=DING, vol=0.45, dur=1.3),
    dict(kind='sfx', shot=4, at=0.03, src=TYPE, vol=0.6, dur=0.5),
    dict(kind='sfx', shot=5, at=0.0, src='res/heartbeat.mp3', vol=0.5, dur=2.2),
    dict(kind='pop', shot=6, at=0.05, dur=0.9, text='?!', color=G),
    dict(kind='sfx', shot=6, at=0.05, src=POP, vol=0.5, dur=0.3),
    dict(kind='sfx', shot=6, at=0.05, src=RING, vol=0.45, dur=1.5),
    dict(kind='label', shot=7, at=0.0, to=(7, None), text='*1 IN 6*', color=R),
    dict(kind='sfx', shot=7, at=0.0, src=KEYS, vol=0.35, dur=0.45),
    dict(kind='sfx', shot=7, at=0.02, src=BELL, vol=0.22, dur=1.0),
    dict(kind='type', shot=8, at=0.05, to=(8, None), y=0.58, size=78, rows=[[['*WAIT FOR IT*', P]]]),
    dict(kind='sfx', shot=8, at=0.0, src=TYPE, vol=0.6, dur=0.6),
    dict(kind='sfx', shot=8, at=0.6, src='res/clock-tick.mp3', vol=0.4, dur=2.0),
    dict(kind='sfx', shot=9, at=-1.45, src=RISER, vol=0.5, dur=1.5),
    dict(kind='overlay', shot=9, at=0.0, dur=0.85, emoji='1f628'),
    dict(kind='sfx', shot=9, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),
    dict(kind='sfx', shot=10, at=0.0, src=SWOOSH, vol=0.55, dur=0.4),
]
