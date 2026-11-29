"""VVER1 project: Kill The Robot To Survive (Mack Hopkins). Clip: 60 seconds to prove she's human (cut before the answer).
Shot-for-shot mapping onto the reference (ref times in brackets). Source times = seconds in the film.
Never use 838-909 (ad) or 1790+ (ending)."""
NAME = 'robot60'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
# bed = quiet pre-drop part of the song; its drop (drop_src) lands on the payoff cut, like the reference
MUSIC = dict(src='bg/sybau.mp3', drop_src=49.34, vol=0.22, vol_after=0.32)
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'

SHOTS = [
    dict(a=465.30, b=467.24),                                   # 0 [0.00-0.87]  opening line, dialogue captions
    dict(a=467.24, b=467.86),                                   # 1 [1.87-2.33]  answer
    dict(a=496.51, b=498.43, zoom=[1.0, 1.12], rot=[0, -2.7], duck=True),   # 2 [2.33-4.33] TITLE: flash + typewriter + arrow
    dict(a=487.30, b=489.26, zoom=[1.0, 0.973], rot=[0, -2.2], duck=True),  # 3 [4.33-6.23] narration label
    dict(a=515.15, b=518.00, zoom=[1.0, 1.229], ease='linear'),             # 4 [6.23-8.97] slow push-in, dialogue
    dict(a=533.64, b=534.84, look='butthen', x=960),                         # 5 [8.97-10.63] BUT THEN...
    dict(a=581.60, b=584.85),                                   # 6 [10.63-14.63] narration over dialogue
    dict(a=586.00, b=587.19),                                   # 7 [14.63-19.13] reaction block: ?!  /  *LABEL*  /  *WAIT FOR IT*
    dict(a=587.69, b=589.82),                                   # 8
    dict(a=619.00, b=620.30, duck=True),                        # 9
    dict(a=595.57, b=596.66, look='payoff', x=960),             # 10 [19.13-20.08] whip + overlay + music drop
    dict(a=596.70, b=597.72, look='final'),                     # 11 [20.08-21.06] dissolve into warm close push-in
]

EVENTS = [
    # opening dialogue captions (speaker label + two-tone line, green half alternates like the reference)
    dict(kind='caption', dialogue=True, shot=0, at=0.00, to=(0, 0.75), label='OLD MAN:', parts=[["YOU'RE A", W], ['DAMN ANIMAL', G]]),
    dict(kind='caption', dialogue=True, shot=0, at=0.77, to=(0, None), label='OLD MAN:', parts=[["YOU'D SHOOT", G], ['A LITTLE GIRL', W]]),
    dict(kind='caption', dialogue=True, shot=1, at=0.00, to=(1, None), label='COP:', parts=[['NOT A', G], ['LITTLE GIRL', W]]),
    # title
    dict(kind='flash', shot=2, at=0, dur=0.30, color='#F5B800'),
    dict(kind='type', shot=2, at=0.0, to=(2, None), y=0.60, size=92, rows=[[['*ONE OF', R], ['THEM IS', W]], [['A ROBOT*', Y]]]),
    dict(kind='arrow', shot=2, at=0.04, to=(2, None)),
    dict(kind='sfx', shot=2, at=-1.75, src='res/riser sfx.mp3', vol=0.5, dur=1.8),
    dict(kind='sfx', shot=2, at=0.0, src='res/typing 2 sfx.mp3', vol=0.55, dur=0.55),
    dict(kind='sfx', shot=2, at=0.06, src='res/akward sfx.mp3', vol=0.55, dur=1.5),
    # narration labels
    dict(kind='caption', shot=3, at=0.05, to=(3, None), label='COP:', parts=[['*GIVES HER 60 SECONDS*', Y]]),
    dict(kind='caption', shot=4, at=0.02, to=(4, None), label='STRANGER:', parts=[['*TESTING', P], ['HER*', W]]),
    # BUT THEN
    dict(kind='type', shot=5, at=0.03, to=(5, None), y=0.47, size=88, rows=[[['BUT THEN...', C]]]),
    dict(kind='sfx', shot=5, at=-1.75, src='res/riser sfx.mp3', vol=0.5, dur=1.8),
    dict(kind='sfx', shot=5, at=0.0, src='res/ding sfx.mp3', vol=0.45, dur=1.6),
    dict(kind='sfx', shot=5, at=0.03, src='res/typing 2 sfx.mp3', vol=0.55, dur=0.5),
    dict(kind='caption', shot=6, at=0.03, to=(6, None), label='STRANGER:', parts=[['*ASKS THE', W], ['EASIEST QUESTION*', Y]]),
    # reaction block
    dict(kind='pop', shot=7, at=0.10, dur=0.90, text='?!', color=G),
    dict(kind='sfx', shot=7, at=0.34, src='res/akward sfx.mp3', vol=0.55, dur=1.5),
    dict(kind='label', shot=8, at=0.00, dur=1.55, text='*FREEZING UP*', color=Y),
    dict(kind='type', shot=9, at=0.05, to=(9, None), y=0.62, size=78, rows=[[['*WAIT FOR IT*', P]]]),
    dict(kind='sfx', shot=9, at=0.0, src='res/typing 2 sfx.mp3', vol=0.55, dur=0.6),
    # payoff + final
    dict(kind='overlay', shot=10, at=0.0, dur=0.85, emoji='1f494'),
    dict(kind='sfx', shot=10, at=0.0, src='res/swoosh-sound-effects (1).mp3', vol=0.7, dur=0.5),
    dict(kind='sfx', shot=11, at=0.59, src='res/swoosh-sound-effects (1).mp3', vol=0.6, dur=0.4),
]
