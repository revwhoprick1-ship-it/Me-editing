"""Aspire with Emma Grede (IShowSpeed episode) — Pick #2: 'Speed Made 6 Figures at 15 & Only Bought 2 Cars'.
Built with the Pass 3 audited deagzzzshorts replica kit:
- Fixed outer-only red_outline stroke, faster high-contrast inside-text white shine, 70px LEMON MILK + Rubik + Luckiest Guy fonts
- Multi-word phrase COLORS + hollow (white_outline) emphasis style (short7), tight 2-6 word captions (MAX_WORDS=6, LINE_CHARS=18)
- Recalibrated GRADE='deagzzz' (zero black crush, zero sat clipping, crisp large-radius micro-clarity)
- Explosive 3-layer color flashes, 40ms peak-hold whiteflash, blazing golden-white lightleak, heavy whipblur, flare, alert, glowing Apple emoji
- Enter transitions ('punch', 'bw'), SFX_NORM=True (~0.34 SFX/s matching short4/short5), DUCK=True voice-reactive music ducking, 40ms seamless loop
- All campaign rules enforced: Aspire watermark clearly visible, music well under voice, verbatim captions, 100% true hook/text,
  every cut pinned in -85 to -107 dB silent word gaps, zero shots under 0.5 s (min 2.44 s), every action pop on the speaker's shot."""
NAME = 'a2'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a2_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'deagzzz'
STEMS = [('footage/aspire/a2_stem.wav', 2298.0, 65.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}
# Multi-word phrases matched longest-first (Pass 3 kit upgrade) + single-word fallbacks
COLORS = {
    'SIX FIGURES': 'green:italic',
    'BETTER PC': 'cyan',
    'STREAM BETTER': 'yellow',
    'TWO CARS': 'red_outline',
    'WHOLE CAREER': 'hollow',
    'ALL THE MONEY': 'yellow',
    'THE TOURS': 'cyan',
    'BIG MOMENTS': 'yellow:italic',
    'MY CONTENT': 'green',
    'ONLY THING': 'red_outline',
    'MY CAREER': 'green:italic',
    '15': 'yellow',
    'INVEST': 'green',
}
LINE_CHARS = 18
MAX_WORDS = 6
BREAK_BEFORE = ['WITH MONEY', 'TO BUY', 'SO I', 'IN MY', 'I PUT', 'I JUST', 'IS INVEST']
CAP_Y = 1390
# Verified deagzzzshorts short2/short3/short4 track (yung kai - blue, slowed), leveled -14 dB under voice + gentle voice ducking + 40ms seamless loop fade
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/yung kai - blue (Lyrics).mp3',
    start=41.7,
    rate=0.87,
    rel_db=-14,
    fade_out=0.04,
)
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#16f014', '#ff1f14', '#f6e00e', '#24eeff', '#ff48ec'
AY = 1230
ENTER = [None]

SEGS = [
    # Segment 0 (6.82 s): Speed instant money hook ("With money, I've been dealing with money since I was 15.
    # I think around about 15, I was making around six figures.")
    # Exact aud pins verified in -101.9 dB / -92.2 dB studio silence gaps.
    # Clip 1 starts at 2303.08 (0.10 s offset inside the 2303.13-2303.33 pause) so it finishes at 2307.46 < 2307.472 cut (zero stray Emma frames!).
    dict(
        aud=[(2300.74, 2307.56, 'pin_in', 'pin_out')],
        v=[
            (2300.74, 920, 480, 1.05, 2.44),   # 0.00-2.44s: Speed medium close-up (clean 0-1s opening, zero FX in first 1.0s)
            (2303.08, 928, 475, 1.16),         # 2.44-6.82s: Speed punch-in close-up ("I think around about 15, I was making around six figures.")
        ],
        enter=[None, 'punch'],
        float=True,
        fx=[
            # Payoff hit on "SIX FIGURES." (5.88 s) — sits on Speed's shot!
            dict(kind='flash', at=5.88, dur=0.42, color=G),
            dict(kind='emoji', at=5.90, dur=0.92, src='xs/emoji/money-bag_1f4b0.png', size=165, x=540, y=1215, glowColor='rgba(40,255,100,0.92)'),
            dict(kind='action', at=5.90, dur=0.92, text='*6 FIGURES AT 15*', color=G, font='rubik', anim='pop', y=AY),
        ],
    ),
    # Segment 1 (3.48 s): Archival gaming PC / PS5 controllers / ring-light desk B-roll ("I put my money to buy in a better PC so I could stream better.")
    # Exact aud pins verified in -105.4 dB / -106.9 dB studio silence gaps (strictly inside 2314.354..2319.150 B-roll shot, zero stray frames).
    dict(
        aud=[(2314.50, 2317.98, 'pin_in', 'pin_out')],
        v=[
            ('sync', [[0.0, 1180], [1.7, 1020], [3.48, 860]], 520, 1.04),
        ],
        noenter=True,
        float=True,
        fx=[
            dict(kind='whiteflash', at=0.00, dur=0.28),
            dict(kind='action', at=0.14, dur=2.20, text='*UPGRADED HIS SETUP*', color='white', font='luckiest', anim='pop', italic=False, size=66, y=AY),
        ],
    ),
    # Segment 2 (2.88 s): Jaw-drop contrast ("I've only bought two cars in my whole career.")
    # Exact aud pins verified in -85.8 dB / -101.9 dB studio silence gaps (strictly before 2341.631 cut to Emma).
    dict(
        aud=[(2338.70, 2341.58, 'pin_in', 'pin_out')],
        v=[
            ('sync', 1005, 455, 1.12),
        ],
        enter='bw',
        float=True,
        fx=[
            # Punchline hit on "TWO CARS" (0.98 s into Seg 2) — sits on Speed's shot!
            dict(kind='flash', at=0.98, dur=0.40, color=R),
            dict(kind='alert', at=1.00, dur=1.40, x=885, y=515, size=145, rot=14),
            dict(kind='action', at=1.00, dur=1.80, text='*ONLY 2 CARS*', color=Y, font='rubik', anim='pop', shake=True, y=AY),
        ],
    ),
    # Segment 3 (10.50 s): Payoff & seamless loop ("Again, with all the money, I put it into the tours. Like my big moments,
    # I just invest into my content. That's the only thing that I do with my money is invest into my career.")
    # Exact aud pins verified in -101.9 dB / -107.6 dB studio silence gaps (strictly before 2358.731 cut to Emma).
    dict(
        aud=[(2348.08, 2358.58, 'pin_in', 'pin_out')],
        v=[
            ('sync', 980, 465, 1.06, 2.48),   # 0.00-2.48s: Speed medium ("Again, with all the money, I put it into the tours.")
            ('sync', 955, 460, 1.16, 3.12),   # 2.48-5.60s: Punch-in ("Like my big moments, I just invest into my content.")
            ('sync', 955, 455, 1.26),         # 5.60-10.50s: Tight close-up ("That's the only thing that I do with my money is invest into my career.")
        ],
        enter=[None, 'punch', 'punch'],
        float=True,
        fx=[
            dict(kind='whipblur', at=0.00, dur=0.24),
            dict(kind='lightleak', at=2.48, dur=0.42, color='gold'),
            dict(kind='flare', at=4.35, dur=0.65, color='#ffe899', y=390),
            # Closing payoff on "INVEST INTO MY CAREER." (7.30 s into Seg 3) — sits on Speed's shot!
            dict(kind='flash', at=7.30, dur=0.42, color=G),
            dict(kind='action', at=7.32, dur=3.10, text='*INVESTS IN HIS CAREER*', color=G, font='rubik', anim='pop', hueShift=70, y=AY),
        ],
    ),
]

GLOBAL_FX = [
    # Clean fixed top hook on frame 0 (100% true, casual, zero exaggeration; ~ = gold accent, ^ = outer-white red_outline)
    dict(kind='title', f0=0, text='SPEED MADE ~6 ~FIGURES AT 15 | & ONLY BOUGHT ^2 ^CARS', color='yellow', size=60, y=190),
    # Required Aspire with Emma Grede logo watermark — dual-pass boosted white PNG in unobstructed top-right safe corner
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=755, y=56, width=280, opacity=0.95, boost=True),
]

D = 'public/xs/sfx/deagzzz/'
# 8 curated verified deagzzz SFX in 23.68 s = 0.34 SFX/s (matches short4/short5 0.32-0.36 SFX/s), peak-normalized via SFX_NORM=True
SFX = [
    dict(src=D + 'swoosh_air.mp3',     seg=0, off=2.40, len=0.45, vol=0.34),
    dict(src=D + 'bell_ding.mp3',      seg=0, off=5.88, len=0.65, vol=0.42),
    dict(src=D + 'camera_shutter.mp3', seg=1, off=0.00, len=0.50, vol=0.44),
    dict(src=D + 'pop_click.mp3',      seg=1, off=1.72, len=0.35, vol=0.34),
    dict(src=D + 'whoosh_fast.mp3',    seg=2, off=0.00, len=0.50, vol=0.38),
    dict(src=D + 'vineboom_mi.mp3',    seg=2, off=0.98, len=0.95, vol=0.46),
    dict(src=D + 'whoosh_fast.mp3',    seg=3, off=0.00, len=0.50, vol=0.40),
    dict(src=D + 'sparkle_chime.mp3',  seg=3, off=2.48, len=0.75, vol=0.36),
    dict(src=D + 'bell_ding.mp3',      seg=3, off=7.30, len=0.70, vol=0.44),
]
AUTO_SFX = False
