"""VVER1 project #3 (AI-narrated hook): Kill The Robot To Survive.
0-8 s: AI voice-over (ElevenLabs, voice "Don - Movie Trailers") over fast glimpses from across the film, source audio muted.
Then the reveal scene in real time: "That can't be real... An AI robot?" -> "One of you in this room is an AI." -> "impossible to tell who's lived a real life or who's just pretending."
No ending footage (1790+), no ad (838-909)."""
NAME = 'reveal'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
VO = dict(words='footage/robot/vo.words.json', shot=0, at=0.0)
MUSIC = dict(src='bg/sybau.mp3', drop_src=49.34, vol=0.22, vol_after=0.14)
FIXES = {'AT US': 'LOOK AT US'}
DROP = {}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'
G_ = dict(mute=True, nosubs=True)
SHOTS = [
    # --- narrated glimpses (8.0 s, matched to the phrases) ---
    dict(a=24.00, b=24.75, **G_),       # 0  "Five strangers,"   (monitor: the five of them)
    dict(a=144.00, b=144.75, **G_),     # 1
    dict(a=96.00, b=96.80, **G_),       # 2  "one locked room,"
    dict(a=36.00, b=36.80, **G_),       # 3
    dict(a=0.50, b=1.50, **G_),         # 4  "one of them isn't human,"  (the eye)
    dict(a=1104.00, b=1105.00, x=960, **G_),   # 5
    dict(a=489.30, b=490.27, x=960, **G_),     # 6  "and they have one hour"  (the timer)
    dict(a=708.00, b=708.70, **G_),     # 7  "to find out who."  (the gun)
    dict(a=455.00, b=456.23, **G_),     # 8
    # --- the scene ---
    dict(a=180.00, b=182.60),           # 9  "That can't be real, can it? An AI robot?"
    dict(a=183.20, b=186.20),           # 10 "No, look at us, we're all human. It's not real."
    dict(a=186.55, b=189.10),           # 11 "Yes. ... It's real."
    dict(a=207.45, b=210.30),           # 12 "They build the most advanced AI models on Earth."
    dict(a=210.40, b=212.35, nosubs=True),     # 13 ?! (silent reaction)
    dict(a=212.95, b=216.20, look='payoff'),   # 14 "One of you in this room is an AI."
    dict(a=231.55, b=237.42, look='final'),    # 15 "Soon, it'll be impossible to tell who's lived a real life or who's just pretending."
]
TYPE = 'res/typing 2 sfx.mp3'; KEYS = 'res/keyboard-typing.mp3'; BELL = 'res/jorho-ting.mp3'; DING = 'res/ding sfx.mp3'
RISER = 'res/riser sfx.mp3'; RING = 'res/akward sfx.mp3'; SWOOSH = 'res/swoosh-sound-effects (1).mp3'; WHOOSH = 'res/fast-whoosh.mp3'; POP = 'res/jorho-pop.mp3'
def cap(shot, label, parts, at=0.0, y=0.52):
    return [dict(kind='caption', shot=shot, at=at, to=(shot, None), y=y, label=label, parts=parts),
            dict(kind='sfx', shot=shot, at=at, src=KEYS, vol=0.35, dur=0.45),
            dict(kind='sfx', shot=shot, at=at + 0.02, src=BELL, vol=0.22, dur=1.0)]
def glimpse(i):
    """every glimpse: 2-frame white flash + whoosh"""
    return [dict(kind='flash', shot=i, at=0, dur=0.09, color='#FFFFFF'), dict(kind='sfx', shot=i, at=0, src=WHOOSH, vol=0.3, dur=0.5)]
EVENTS = [
    dict(kind='sfx', shot=0, at=0.0, src='vo/hook.mp3', vol=1.0, dur=8.1),
    *[e for i in range(1, 9) for e in glimpse(i)],
    dict(kind='sfx', shot=4, at=0.0, src=RING, vol=0.45, dur=1.5),
    dict(kind='sfx', shot=6, at=0.0, src='res/clock-tick.mp3', vol=0.5, dur=1.4),
    dict(kind='sfx', shot=9, at=-1.75, src=RISER, vol=0.45, dur=1.8),
    dict(kind='flash', shot=9, at=0, dur=0.30, color='#F5B800'),
    dict(kind='sfx', shot=9, at=0.0, src='res/camera flash sfx.mp3', vol=0.35, dur=0.6),
    *cap(9, 'STRANGER:', [['*DOESN\'T', W], ['BELIEVE IT*', Y]]),
    *cap(11, 'SURGEON:', [['*KNOWS', W], ['SOMETHING*', R]]),
    dict(kind='pop', shot=13, at=0.05, dur=0.9, text='?!', color=G),
    dict(kind='sfx', shot=13, at=0.05, src=POP, vol=0.5, dur=0.3),
    dict(kind='sfx', shot=13, at=0.05, src=RING, vol=0.5, dur=1.5),
    dict(kind='label', shot=13, at=0.95, to=(13, None), text='*WAIT FOR IT*', color=P),
    dict(kind='sfx', shot=13, at=0.95, src=TYPE, vol=0.55, dur=0.55),
    dict(kind='sfx', shot=14, at=-1.45, src=RISER, vol=0.5, dur=1.5),
    dict(kind='overlay', shot=14, at=0.0, dur=0.85, emoji='1f628'),
    dict(kind='sfx', shot=14, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),
    dict(kind='sfx', shot=15, at=0.0, src=SWOOSH, vol=0.55, dur=0.4),
    dict(kind='sfx', shot=15, at=5.2, src=DING, vol=0.35, dur=0.8),
]
