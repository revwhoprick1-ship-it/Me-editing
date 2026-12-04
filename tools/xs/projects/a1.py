"""Aspire with Emma Grede (IShowSpeed episode) — Pick #1: 'How Speed Hit 1 Million Subscribers in Literally 1 Week'.
Built with the Pass 2 deagzzzshorts kit: LEMON MILK / Rubik / Luckiest Guy fonts, moving white shine inside colored letters,
calibrated GRADE='deagzzz', exact word-gap aud pins, archival 16yo bedroom B-roll pan, curated deagzzz SFX, non-funk music
(Ravyn Lenae - Love Me Not at -15 dB under voice), and required clearly-visible Aspire logo watermark."""
NAME = 'a1'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a1_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'deagzzz'
STEMS = [('footage/aspire/a1_stem.wav', 1995.0, 55.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {
    '300 ,000': '300,000',
    'LITERALLY ONE': 'IN LITERALLY ONE',
}
COLORS = {
    'MILLION': 'green:italic',
    'MILLION?': 'green:italic',
    'MILLION.': 'green:italic',
    '16.': 'yellow',
    'SUBSCRIBERS.': 'yellow',
    'LITERALLY': 'yellow',
    'ONE': 'red_outline',
    'WEEK.': 'red_outline',
    'CRAZY.': 'pink',
    'FAST.': 'yellow',
    '300,000': 'cyan',
    'BACKFLIP.': 'yellow:italic',
    'SHUT': 'red_outline',
    'UP.': 'red_outline',
    'MONTH': 'cyan',
    '2': 'green:italic',
}
LINE_CHARS = 20
BREAK_BEFORE = ['LIKE THE', 'WITH 300,000']
CAP_Y = 1440
# Non-funk track verified in deagzzzshorts short5.mp4, leveled -15 dB below voice so music never drowns dialogue
MUSIC = dict(src='public/resources/EDITING RESOURCES/BGSONGS/Ravyn Lenae - Love Me Not (Lyrics).mp3', start=27.1, rate=1.0, rel_db=-15)
G, R, Y, C, PK = '#1cfb14', '#ff2e16', '#fdf418', '#2cf2ff', '#ff4df0'
AY = 1290
ENTER = [None]

SEGS = [
    # Segment 0 (26.84 s): Emma asks about the first million -> Speed at 16 -> archival 976,022 B-roll -> "literally one week"
    # -> Emma's hilarious 300k + backflip reaction! Exact aud pins verified in -97 dB / -102 dB silent studio word gaps.
    dict(
        aud=[(1998.08, 2024.92, 'pin_in', 'pin_out')],
        v=[
            (1998.22, 830, 500, 1.04, 3.04),                                              # 0.00-3.04s: Emma close-up (clean frame 0, zero stray frames)
            ('sync', 915, 500, 1.04, 2.01),                                               # 3.04-5.05s: Speed close-up ("I remember it. I was 16.")
            ('sync', [[0.0, 304], [1.4, 304], [2.4, 1140], [4.13, 1140]], 520, 1.00, 4.13),  # 5.05-9.18s: 16yo bedroom B-roll (full 975,891 counter -> pan to Speed)
            ('sync', 950, 490, 1.08, 1.50),                                               # 9.18-10.68s: Speed close-up ("I hit it in literally ONE WEEK.")
            ('sync', 535, 500, 1.25, 1.15),                                               # 10.68-11.83s: Wide shot punched on Emma ("That's crazy.")
            ('sync', 1340, 500, 1.25, 2.85),                                              # 11.83-14.68s: Wide shot punched on Speed ("Yeah, I hit it in one week...")
            ('sync', 560, 490, 1.05, 4.38),                                               # 14.68-19.06s: Emma close-up ("Here's me with 300,000 slogging away!")
            ('sync', 950, 490, 1.06, 1.42),                                               # 19.06-20.48s: Speed grinning close-up ("I need to do a backflip!")
            ('sync', 630, 490, 1.05, 3.42),                                               # 20.48-23.90s: Emma close-up ("What is happening? A million in like a week.")
            ('sync', 400, 500, 1.20, 1.90),                                               # 23.90-25.80s: Wide shot punched on Emma ("Shut up.")
            ('sync', 1360, 500, 1.22),                                                    # 25.80-26.84s: Wide shot punched on Speed ("Really?" / nods)
        ],
        noenter=True,
        float=True,
        fx=[
            # Flashback cut into 16yo Speed bedroom B-roll (5.05 s)
            dict(kind='whiteflash', at=5.05, dur=0.26),
            dict(kind='action', at=5.12, dur=2.20, text='*16 YEARS OLD*', color='white', font='luckiest', anim='pop', italic=False, size=62, y=1260),
            # Punchline hit on "ONE WEEK" (9.72 s)
            dict(kind='flash', at=9.72, dur=0.40, color=R),
            dict(kind='action', at=9.75, dur=1.45, text='*IN 7 DAYS*', color=Y, font='rubik', anim='pop', shake=True, y=AY),
            # Emma's hilarious backflip joke (19.06 s)
            dict(kind='lightleak', at=19.06, dur=0.38, color='gold'),
            dict(kind='action', at=19.12, dur=1.75, text='*NEEDS A BACKFLIP*', color=Y, font='rubik', anim='pop', y=AY),
        ],
    ),
    # Segment 1 (2.70 s): Kicker punchline ("One month later, I hit 2 million.") — loops cleanly back to frame 0!
    # Exact aud pins verified in -102 dB / -96 dB silent studio word gaps.
    dict(
        aud=[(2040.48, 2043.18, 'pin_in', 'pin_out')],
        v=[('sync', 925, 490, 1.10)],
        noenter=True,
        float=True,
        fx=[
            dict(kind='whipblur', at=0.0, dur=0.22),
            dict(kind='flash', at=1.78, dur=0.45, color=G),
            dict(kind='action', at=1.78, dur=0.92, text='*1 MONTH LATER: 2M*', color=G, font='rubik', anim='pop', hueShift=65, y=AY),
        ],
    ),
]

GLOBAL_FX = [
    # Clean fixed top hook on frame 0 (casual, 100% true, zero hype/exaggeration)
    dict(kind='title', f0=0, text='HOW SPEED HIT | ^1 ^MILLION IN ~1 ~WEEK', color='yellow', size=58, y=195),
    # Required Aspire with Emma Grede logo watermark — dual-pass boosted white PNG with contrast shadow in unobstructed top-right safe corner
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=755, y=56, width=280, opacity=0.95, boost=True),
]

D = 'public/xs/sfx/deagzzz/'
SFX = [
    dict(src=D + 'camera_shutter.mp3', seg=0, off=5.00, len=0.55, vol=0.40),
    dict(src=D + 'vineboom_mi.mp3',    seg=0, off=9.70, len=1.00, vol=0.45),
    dict(src=D + 'ding_mi.mp3',        seg=0, off=19.08, len=0.60, vol=0.38),
    dict(src=D + 'whoosh_fast.mp3',    seg=1, off=0.00, len=0.50, vol=0.42),
    dict(src=D + 'bell_ding.mp3',      seg=1, off=1.78, len=0.60, vol=0.40),
]
AUTO_SFX = False
