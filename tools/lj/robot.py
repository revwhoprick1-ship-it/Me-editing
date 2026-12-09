"""Previous house style (LJClip: flash-forward freeze hook, word-fade captions, action captions, washes, punch-ins)
on Kill The Robot To Survive. SRC is a selects file built with:
  python3 tools/selects.py footage/vver1/film.mp4 footage/vver1/film.words.json footage/robot/rr.mp4 \
    935.75:943.70 954.50:957.55 966.60:968.05 1004.05:1007.30 1012.00:1022.65 1029.95:1035.05
All times below are seconds inside that selects file."""
SRC = 'footage/robot/rr.mp4'
WORDS = 'footage/robot/rr.words.json'
FPS = 24
LAYOUT = '169'
MUSIC = dict(src='bg/impostor.mp3', muffled='bg/impostor-muffled.mp3', start=38.0, vol=0.10)
CLIPS = [
    dict(id='r1', slot='r1', hook=(29.45, 31.42), main=(0.0, 26.375),
         title=[['*ONE BULLET.'], ['ONE IN SIX*', 'red']],
         actions=[(8.9, 1.7, '*LOADS ONE BULLET*'), (11.05, 1.35, '*SPINS IT*'), (15.95, 2.2, '*GUN TO HIS OWN HEAD*')],
         washes=[(5.6, 'yellow'), (8.82, 'red'), (11.56, 'magenta'), (15.89, 'red'), (24.15, 'red')],
         punches=[(3.31, 1.12), (8.82, 1.12), (15.89, 1.15), (24.15, 1.15)], shakes=[15.89], tension=[(12.5, 15.85)],
         red=['ROBOT', 'GUN', 'BULLETS', 'DEATH', 'HEAD', 'TRIGGER'], green=[], magenta=['CYLINDER', 'HYPOTHETICALLY'], yellow=['NEVER', 'SIX']),
]
