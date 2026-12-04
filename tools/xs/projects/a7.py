"""Aspire with Emma Grede (IShowSpeed episode) -> a7: 'Speed has been barking since he was a kid'
(13:35.35-13:53.70 + 13:23.45-13:28.70 + 13:28.72-13:31.45 outro).

Neon Task 9 — New deagzzz / Speed Edits style built from scratch (analysis/neon9/STYLE_SPEC.md):
- Speed Edits CC 1 (`GRADE='se_cc1'`, `GRADE_AUTO=True`, `kind='se_cc', mode='cc1'`) incl. 4.37 Hz black flashing (`flicker2`)
- Head-tracked compact captions (`CAP_TRACK=True`, `size=54`, `se_text1` 6x deepglow2 + smoothbevel, no stripes)
- Multi-font: LEMON MILK Bold default, Montserrat ExtraBold on declarative lines & outro, Fredoka on '???'
- Per-speaker styling: Speed white w/ semantic red/green/yellow accents; Emma quoted cyan
- Speed Edits shakes (`se_shake` n=1..3), text animations (`se_text1..5`), native `public/xs/sfx/se/` SFX
- Campaign rules: Aspire episode footage only, Aspire logo clearly visible, music -14.5 dB + ducking, verbatim captions, true text, no AI voices.
"""

NAME = 'a7'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a7_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'se_cc1'
GRADE_AUTO = True
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a7_stem.wav', 800.0, 40.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {
    'BARKING': 'red_outline',
    'SINCE I WAS A KID': 'green',
    'VIDEOS': 'yellow',
    '11 12 YEARS OLD': 'yellow',
    '11': 'yellow',
    '12': 'yellow',
    'YEARS OLD': 'yellow',
    'WHO I WAS': 'green',
    'EXPRESSIVE KID': 'green',
    'EXPRESSIVE': 'green',
    'DANCING': 'yellow',
    'LAUGHING': 'yellow',
    'SPEED': 'yellow',
    'PERSONALITY': 'red_outline',
    "IT'S JUST ME": 'green',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = [
    "I'VE BEEN BARKING", 'SINCE I WAS', 'I HAVE VIDEOS', 'WHEN I WAS', '11',
    'ARE YOU KIDDING', 'DID YOUR', 'WHAT ARE', 'NO, IT', "IT'S JUST LIKE",
    'WHO I WAS', 'I WAS JUST', 'AN EXPRESSIVE', 'ALWAYS', "IT'S JUST ME",
]
CAP_Y = 1020
CAP_STYLE = dict(preset='se_text1', size=54)
CAP_TRACK = True
CAP_TRACK_GAP = 28
CAP_TRACK_H = 140
CAP_TRACK_RANGE = (420, 1460)

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/lil peep - nuts Slowed to perfection [most wanted vibe].mp3',
    start=30.0, rate=1.0, rel_db=-14.5, fade_out=0.6,
)
DUCK = True
SFX_NORM = True
G, R, Y, C = '#16f014', '#ff1f14', '#fdf418', '#24eeff'
ENTER = [None]

SP, EM, CU = 1020, 900, 960   # face fallbacks: Speed medium, Emma, Speed close-up (source px)

SEGS = [
    # SEG 0: 13:35.35-13:53.70 (18.35s)
    # Source cuts: +5.63 Emma, +7.11 Speed, +8.57 Emma, +11.53 Speed, +17.62 Speed close-up
    dict(
        aud=[(815.35, 833.70, 'pin_in', 'pin_out')],
        v=[
            ('sync', 'face', 420, 1.06, 2.09, SP),   # 0.00 "I've been the same ever since I was a kid."
            ('sync', 'face', 420, 1.24, 1.30, SP),   # 2.09 "I've been barking since I was a kid."
            ('sync', 'face', 420, 1.12, 1.02, SP),   # 3.39 "I have videos of me barking"
            ('sync', 'face', 420, 1.28, 1.22, SP),   # 4.41 "when I was 11, 12 years old." (B&W glitch flashback)
            ('sync', 'face', 380, 1.08, 1.48, EM),   # 5.63 Emma laughing: "Are you kidding me?"
            ('sync', 'face', 420, 1.12, 1.46, SP),   # 7.11 "Yeah. It's just like-"
            ('sync', 'face', 380, 1.06, 1.48, EM),   # 8.57 Emma: "Did your parents go like,"
            ('sync', 'face', 380, 1.24, 1.48, EM),   # 10.05 Emma: "what are you doing?"
            ('sync', 'face', 420, 1.08, 1.56, SP),   # 11.53 "No, it was just not, it's just like who I was."
            ('sync', 'face', 420, 1.22, 2.28, SP),   # 13.09 "I was just an expressive kid,"
            ('sync', 'face', 420, 1.30, 1.00, SP),   # 15.37 "always dancing,"
            ('sync', 'face', 420, 1.12, 1.25, SP),   # 16.37 "always was just laughing,"
            ('sync', 'face', 400, 1.06, None, CU),   # 17.62 close-up
        ],
        enter=[None, 'punch', None, 'bw', None, None, None, 'punch', None, None, 'punch', None, None],
        float=True,
        fx=[
            # Speed Edits CC 1 continuous (radial spotlight, linear-dodge bloom, 4.37 Hz black flashing)
            dict(kind='se_cc', at=0.0, dur=18.35, mode='cc1', intensity=0.92, opacity=0.22, freq=4.37, mag=0.75),

            # +2.33s "BARKING": Limes 'HEY!' peak hit -> red wash + anime speed lines + se_shake 1 + dog emoji
            dict(kind='wash', at=2.30, dur=0.48, color=R, intensity=0.95),
            dict(kind='speedlines', at=2.30, dur=0.45, intensity=1.0),
            dict(kind='se_shake', at=2.30, dur=0.55, n=1, intensity=0.52),
            dict(kind='emoji', at=2.38, dur=0.98, src='xs/emoji/dog-face_1f436.png', size=210, x=790, y=760, glowColor='rgba(255,55,40,0.92)'),

            # +4.41s "when I was 11, 12 years old": Limes 9.73s B&W glitch flashback + se_shake 3 + wiped *11 YEARS OLD*
            dict(kind='glitch', at=4.41, dur=0.26),
            dict(kind='whiteflash', at=4.41, dur=0.16),
            dict(kind='se_shake', at=4.41, dur=0.42, n=3, intensity=0.42),
            dict(kind='action', at=4.55, dur=1.05, text='*11 YEARS OLD*', color='yellow', preset='se_text5', size=54, y=420, italic=True),

            # +5.63s cut to Emma -> +6.35s "Are you kidding me?": whipblur + red wash + Fredoka '???' + crying emoji
            dict(kind='whipblur', at=5.60, dur=0.20),
            dict(kind='wash', at=6.35, dur=0.44, color=R, intensity=0.82),
            dict(kind='action', at=6.35, dur=0.82, text='???', color='yellow', font='fredoka', anim='pop', size=88, x=320, y=450, italic=False),
            dict(kind='emoji', at=6.42, dur=0.80, src='xs/emoji/loudly-crying-face_1f62d.png', size=195, x=790, y=560),

            # +10.05s Emma "what are you doing?": se_shake 2 vertical bounce punch
            dict(kind='se_shake', at=10.05, dur=0.45, n=2, intensity=0.40),
            dict(kind='whipblur', at=11.50, dur=0.20),

            # +14.09s "expressive kid" & +15.37s "always dancing": wiped *EXPRESSIVE KID* + se_shake 3 + dancing emoji
            dict(kind='action', at=14.08, dur=0.95, text='*EXPRESSIVE KID*', color='green', preset='se_text5', size=50, y=420, italic=True),
            dict(kind='se_shake', at=15.35, dur=0.38, n=3, intensity=0.36),
            dict(kind='emoji', at=15.37, dur=0.95, src='xs/emoji/man-dancing_1f57a.png', size=210, x=790, y=700, glowColor='rgba(255,240,80,0.90)'),
            dict(kind='whipblur', at=17.60, dur=0.18),
        ],
    ),
    # SEG 1: 13:23.45-13:28.70 (5.25s) "I would just say Speed is just my personality. It's just me."
    dict(
        aud=[(803.45, 808.70, 'pin_in', 'pin_out')],
        v=[
            ('sync', 'face', 420, 1.08, 2.55, SP),   # 0.00 "I would just say Speed is just my"
            ('sync', 'face', 420, 1.26, 1.06, SP),   # 2.55 "personality."
            ('sync', 'face', 420, 1.16, None, SP),   # 3.61 "It's just me."
        ],
        enter=[None, 'punch', 'punch'],
        float=True,
        fx=[
            dict(kind='whipblur', at=0.0, dur=0.20),
            dict(kind='se_cc', at=0.0, dur=5.25, mode='cc1', intensity=0.92, opacity=0.22, freq=4.37, mag=0.75),
            # +2.55s "personality": se_shake 2 hit
            dict(kind='se_shake', at=2.55, dur=0.42, n=2, intensity=0.40),
            # +3.61s "It's just me": Limes green wash payoff
            dict(kind='wash', at=3.61, dur=0.52, color=G, intensity=0.88),
        ],
    ),
    # SEG 2: 13:28.72-13:31.45 (2.73s) "They're like the same person." -> Limes outro card (blur/dim + CC1 black flicker + emojis + *TEXT* -> fade to black)
    dict(
        aud=[(808.72, 811.45, 'pin_in', 'pin_out')],
        v=[(833.10, 'face', 400, 1.10, None, CU)],
        nocaps=True,
        fx=[
            dict(kind='whipblur', at=0.0, dur=0.20),
            dict(kind='outro', at=0.0, dur=2.73, flicker=1.0, opacity=0.25, freq=4.37, mag=0.75),
            dict(kind='emoji', at=0.22, dur=2.25, src='xs/emoji/loudly-crying-face_1f62d.png', size=190, x=435, y=900, glowColor='rgba(255,220,120,0.85)'),
            dict(kind='emoji', at=0.28, dur=2.19, src='xs/emoji/dog-face_1f436.png', size=190, x=645, y=900, glowColor='rgba(255,140,80,0.85)'),
            dict(kind='action', at=0.25, dur=2.22, text='*SAME PERSON*', color='#fff3a0', glowColor='#ff1f14', font='montserrat', preset='se_text1', anim='pop', size=72, y=935, italic=False),
        ],
    ),
]

GLOBAL_FX = [
    # Required Aspire with Emma Grede logo — always clearly visible top-right (no cluttered permanent top title bar!)
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=755, y=56, width=280, opacity=0.95, boost=True),
]

SE = 'public/xs/sfx/se/'
SFX = [
    dict(src=SE + 'whoosh.mp3',         seg=0, off=2.24, len=0.17, vol=0.38),
    dict(src=SE + 'boom.mp3',           seg=0, off=2.30, len=1.20, vol=0.40),
    dict(src=SE + 'camera_shutter.mp3', seg=0, off=4.37, len=0.46, vol=0.40),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=5.55, len=0.17, vol=0.38),
    dict(src=SE + 'shocked.mp3',        seg=0, off=6.35, len=1.05, vol=0.28),
    dict(src=SE + 'punch.mp3',          seg=0, off=10.03, len=0.41, vol=0.35),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=11.45, len=0.17, vol=0.38),
    dict(src=SE + 'ding.mp3',           seg=0, off=15.35, len=0.86, vol=0.30),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=17.55, len=0.17, vol=0.36),
    dict(src=SE + 'whoosh.mp3',         seg=1, off=-0.05, len=0.17, vol=0.38),
    dict(src=SE + 'punch.mp3',          seg=1, off=2.53, len=0.41, vol=0.35),
    dict(src=SE + 'pop.mp3',            seg=1, off=3.60, len=0.21, vol=0.36),
    dict(src=SE + 'ding.mp3',           seg=1, off=3.64, len=0.86, vol=0.28),
    dict(src=SE + 'whoosh.mp3',         seg=2, off=-0.04, len=0.17, vol=0.38),
    dict(src=SE + 'boom.mp3',           seg=2, off=0.14, len=1.45, vol=0.38),
]
AUTO_FX = False
AUTO_SFX = 'speededits'
SFX_T2_GAP = 0.78

CAP_OVERRIDES = [
    # Declarative punchline in Montserrat ExtraBold (Limes "I NEED A GREEN APPLE")
    dict(t0=3.35, t1=4.40, font='montserrat'),
    # Emma's turns: quoted cyan (Limes vendor quoted color-per-speaker)
    dict(t0=6.25, t1=7.05, color='cyan', quote=True, preset='se_text3'),
    dict(t0=8.10, t1=11.05, color='cyan', quote=True),
    # Closing thesis line in Montserrat ExtraBold
    dict(t0=19.80, t1=22.00, font='montserrat'),
]
