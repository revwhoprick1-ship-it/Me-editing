"""VVER1 project: Kill The Robot To Survive (Mack Hopkins). Full mini-story, whole sentences only:
setup (one of them is a robot, she's suspected) -> 60-second interrogation -> she can't remember dinner -> payoff: "She's human then."
This is a mid-film resolution (no ending spoiler). Never use 838-909 (ad) or 1790+ (ending).
Every cut sits in a pause: in = 0.1 s before the first word, out = 0.15-0.3 s after the last word (word timings: film.words.json)."""
NAME = 'robot60'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
MUSIC = dict(src='bg/sybau.mp3', drop_src=49.34, vol=0.20, vol_after=0.14)
FIXES = {'HELLO': 'BELLA', 'HER ON A': 'HER OWN'}
DROP = {10: ['purple']}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'

SHOTS = [
    dict(a=465.05, b=468.25),                       # 0  "You're a damn animal, you'd shoot a little girl." / "This is not a little girl."
    dict(a=475.35, b=479.95),                       # 1  "Can I try something? Just ask her a few questions. Give me a minute."
    dict(a=487.45, b=489.45),                       # 2  "60 seconds go by, she gets a gun."
    dict(a=496.51, b=498.43, zoom=[1.0, 1.12], rot=[0, -2.7], duck=True, nosubs=True),   # 3  TITLE (gun on her)
    dict(a=505.85, b=513.80),                       # 4  "Let's start with your name. What's your name?" ... "Nice to meet you, Bella."
    dict(a=515.10, b=519.55, zoom=[1.0, 1.15], ease='linear'),   # 5  "Can you tell me where you're from, where you grew up?"
    dict(a=526.05, b=527.70),                       # 6  "Georgia, outside of Atlanta."
    dict(a=549.20, b=554.45),                       # 7  "Did you have a pet when you were a kid? A dog or a cat or anything?"
    dict(a=555.85, b=556.75),                       # 8  "Biscuit."
    dict(a=565.40, b=570.50),                       # 9  "...anything about your room? Any details about your room?"
    dict(a=575.95, b=581.25),                       # 10 cop: "Why is it so damn hard for her to describe her own room?" / "I moved around a lot."
    dict(a=533.64, b=534.84, look='butthen', x=960, nosubs=True, duck=True),   # 11 BUT THEN... (the clock)
    dict(a=581.55, b=586.40),                       # 12 "30 seconds. Do you remember anything you had to eat before you got here?"
    dict(a=586.45, b=587.95),                       # 13 "Two nights ago, we had for dinner..."
    dict(a=587.95, b=589.80, nosubs=True),          # 14 silence: she can't remember
    dict(a=597.74, b=599.28, nosubs=True),          # 15 WAIT FOR IT
    dict(a=604.85, b=616.20, look='payoff'),        # 16 PAYOFF: "Not having an answer to the easiest question ever? That's more human than AI."
    dict(a=616.30, b=621.95),                       # 17 "It would have no reason to withhold an answer at gunpoint."
    dict(a=622.70, b=625.25),                       # 18 "That's that. She's human then."
    dict(a=625.25, b=627.10, look='final'),         # 19 "You're gonna be just fine."
]

EVENTS = [
    # context labels (speaker + what's happening), top band so they never cover a face
    dict(kind='caption', shot=0, at=0.0, to=(0, None), y=0.12, label='OLD MAN:', parts=[['*DEFENDING', W], ['HER*', G]]),
    dict(kind='caption', shot=2, at=0.0, to=(2, None), y=0.12, label='COP:', parts=[['*GIVES HER', W], ['60 SECONDS*', R]]),
    # title
    dict(kind='flash', shot=3, at=0, dur=0.30, color='#F5B800'),
    dict(kind='type', shot=3, at=0.0, to=(3, None), y=0.60, size=92, rows=[[['*ONE OF', R], ['THEM IS', W]], [['A ROBOT*', Y]]]),
    dict(kind='arrow', shot=3, at=0.04, to=(3, None)),
    dict(kind='sfx', shot=3, at=-1.75, src='res/riser sfx.mp3', vol=0.45, dur=1.8),
    dict(kind='sfx', shot=3, at=0.0, src='res/typing 2 sfx.mp3', vol=0.55, dur=0.55),
    dict(kind='sfx', shot=3, at=0.06, src='res/akward sfx.mp3', vol=0.5, dur=1.5),
    dict(kind='caption', shot=4, at=0.0, to=(6, None), y=0.12, label='STRANGER:', parts=[['*TESTING', P], ['HER*', W]]),
    dict(kind='caption', shot=10, at=0.0, to=(10, None), y=0.12, label='COP:', parts=[['*NOT', W], ['BUYING IT*', R]]),
    # BUT THEN
    dict(kind='type', shot=11, at=0.03, to=(11, None), y=0.47, size=88, rows=[[['BUT THEN...', C]]]),
    dict(kind='sfx', shot=11, at=-1.75, src='res/riser sfx.mp3', vol=0.45, dur=1.8),
    dict(kind='sfx', shot=11, at=0.0, src='res/ding sfx.mp3', vol=0.45, dur=1.6),
    dict(kind='sfx', shot=11, at=0.03, src='res/typing 2 sfx.mp3', vol=0.55, dur=0.5),
    dict(kind='caption', shot=12, at=0.0, to=(12, None), y=0.12, label='STRANGER:', parts=[['*THE EASIEST', W], ['QUESTION*', Y]]),
    # reaction block
    dict(kind='pop', shot=14, at=0.05, dur=0.80, text='?!', color=G),
    dict(kind='sfx', shot=14, at=0.05, src='res/akward sfx.mp3', vol=0.5, dur=1.5),
    dict(kind='label', shot=14, at=0.85, to=(14, None), text="*CAN'T REMEMBER*", color=Y),
    dict(kind='type', shot=15, at=0.05, to=(15, None), y=0.62, size=78, rows=[[['*WAIT FOR IT*', P]]]),
    dict(kind='sfx', shot=15, at=0.0, src='res/typing 2 sfx.mp3', vol=0.55, dur=0.6),
    # payoff
    dict(kind='overlay', shot=16, at=0.0, dur=0.85, emoji='heart'),
    dict(kind='sfx', shot=16, at=0.0, src='res/swoosh-sound-effects (1).mp3', vol=0.7, dur=0.5),
    dict(kind='caption', shot=18, at=0.0, to=(18, None), y=0.12, label='COP:', parts=[['*SHE', W], ['PASSED*', G]]),
    dict(kind='sfx', shot=18, at=0.75, src='res/ding sfx.mp3', vol=0.35, dur=1.6),
    dict(kind='sfx', shot=19, at=0.0, src='res/swoosh-sound-effects (1).mp3', vol=0.55, dur=0.4),
]
