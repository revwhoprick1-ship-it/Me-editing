"""AI-narrated (voice "Jax"): Jenna's turn at Russian roulette. Narration first ~17 s over the scene (source muted),
then the film's real audio for the payoff. No ad / ending footage, no bloody shots."""
NAME = 'hernarr'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
VO = dict(words='footage/robot/vo_her.words.json', shot=0, at=0.0)
MUSIC = dict(src='bg/sybau.mp3', drop_src=49.34, vol=0.18, vol_after=0.14)
FIXES = {}
DROP = {}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'
M = dict(mute=True, nosubs=True)
SHOTS = [
    dict(a=1179.00, b=1181.60, **M),                # 0  0.0 "She knew one of them was a machine,"  (her face)
    dict(a=1181.60, b=1182.80, **M),                # 1  2.6 Mac watching
    dict(a=1183.50, b=1187.20, **M),                # 2  3.8 "...willing to bet her own life to prove it wasn't her." (her face)
    dict(a=1199.50, b=1202.10, zoom=[1.0, 1.12], rot=[0, -2.7], **M),   # 3  7.4 "One bullet, six chambers." TITLE (gun up)
    dict(a=1203.00, b=1205.00, look='butthen', **M),                     # 4 10.0 "Nobody said a word." BUT THEN
    dict(a=1207.50, b=1210.50, **M),                # 5 12.0 "She pressed it against her own head, closed her eyes."
    dict(a=1213.50, b=1215.90, **M),                # 6 15.0 "Would a robot ever take that chance?"  WAIT
    dict(a=1216.00, b=1219.40, look='payoff', **M), # 7 17.4 the trigger (cylinder close-up)
    dict(a=1220.00, b=1224.40, look='final'),       # 8 20.8 her face after
]
TYPE = 'res/typing 2 sfx.mp3'; KEYS = 'res/keyboard-typing.mp3'; BELL = 'res/jorho-ting.mp3'; DING = 'res/ding sfx.mp3'
RISER = 'res/riser sfx.mp3'; RING = 'res/akward sfx.mp3'; SWOOSH = 'res/swoosh-sound-effects (1).mp3'; WHOOSH = 'res/fast-whoosh.mp3'; POP = 'res/jorho-pop.mp3'
def cap(shot, label, parts, at=0.0, y=0.52):
    """context label + one line, with the typing burst and the high bell it always comes with"""
    return [dict(kind='caption', shot=shot, at=at, to=(shot, None), y=y, label=label, parts=parts),
            dict(kind='sfx', shot=shot, at=at, src=KEYS, vol=0.35, dur=0.45),
            dict(kind='sfx', shot=shot, at=at + 0.02, src=BELL, vol=0.22, dur=1.0)]
EVENTS = [
    dict(kind='sfx', shot=0, at=0.0, src='vo/her.mp3', vol=1.0, dur=17.4),
    *cap(2, 'JENNA:', [['*VOLUNTEERS*', R]]),
    dict(kind='sfx', shot=2, at=0.0, src=WHOOSH, vol=0.35, dur=0.5),
    dict(kind='flash', shot=3, at=0, dur=0.30, color='#F5B800'),
    dict(kind='type', shot=3, at=0.0, to=(3, None), y=0.58, size=92, rows=[[['*SHE BET', W], ['HER LIFE*', R]]]),
    dict(kind='arrow', shot=3, at=0.04, to=(3, None)),
    dict(kind='sfx', shot=3, at=-1.75, src=RISER, vol=0.5, dur=1.8),
    dict(kind='sfx', shot=3, at=0.0, src=TYPE, vol=0.6, dur=0.55),
    dict(kind='sfx', shot=3, at=0.06, src=RING, vol=0.45, dur=1.5),
    dict(kind='sfx', shot=3, at=0.0, src='res/camera flash sfx.mp3', vol=0.35, dur=0.6),
    dict(kind='type', shot=4, at=0.03, to=(4, None), y=0.53, size=88, rows=[[['BUT THEN...', C]]]),
    dict(kind='sfx', shot=4, at=-1.2, src=RISER, vol=0.45, dur=1.25),
    dict(kind='sfx', shot=4, at=0.0, src=DING, vol=0.45, dur=1.3),
    dict(kind='sfx', shot=4, at=0.03, src=TYPE, vol=0.6, dur=0.5),
    dict(kind='pop', shot=5, at=0.05, dur=0.9, text='?!', color=G),
    dict(kind='sfx', shot=5, at=0.05, src=POP, vol=0.5, dur=0.3),
    dict(kind='sfx', shot=5, at=0.05, src=RING, vol=0.45, dur=1.5),
    dict(kind='label', shot=5, at=1.0, to=(5, None), text='*EYES CLOSED*', color=Y),
    dict(kind='sfx', shot=5, at=1.0, src=KEYS, vol=0.35, dur=0.45),
    dict(kind='sfx', shot=5, at=1.02, src=BELL, vol=0.22, dur=1.0),
    dict(kind='type', shot=6, at=0.05, to=(6, None), y=0.58, size=78, rows=[[['*WAIT FOR IT*', P]]]),
    dict(kind='sfx', shot=6, at=0.0, src=TYPE, vol=0.6, dur=0.6),
    dict(kind='sfx', shot=6, at=0.6, src='res/heartbeat.mp3', vol=0.55, dur=1.8),
    dict(kind='sfx', shot=7, at=-1.45, src=RISER, vol=0.5, dur=1.5),
    dict(kind='overlay', shot=7, at=0.0, dur=0.85, emoji='1f628'),
    dict(kind='sfx', shot=7, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),
    dict(kind='sfx', shot=7, at=1.4, src='res/808-boom.mp3', vol=0.6, dur=1.2),
]
