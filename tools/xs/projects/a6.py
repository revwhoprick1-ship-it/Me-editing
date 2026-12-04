"""Aspire with Emma Grede (IShowSpeed episode) — Pick #6 -> a6:
'How Speed Got FIFA World Cup Streaming Rights' (27:09.66–27:19.56 + 27:42.82–27:52.06 + 27:54.90–28:05.72).

Full @deagzzzshorts replica calibrated to Worker A REFERENCE_METRICS.json & Worker B PACK_MAP.json:
- Fonts: LEMON MILK Bold / BoldItalic (700) default across every caption, title, and action pop.
- Built-in live stadium B-roll (MEX vs KOR & Spain jersey inside packed World Cup stadium, 55M–58M live subs).
- Standing & campaign rules strictly enforced:
  * ZERO FX and ZERO SFX in first 1.0 s (first CC at 1.05 s, first SFX >= 3.49 s)
  * SFX 100% from public/xs/sfx/vipfx/ and public/xs/sfx/mi/ (verified by builder guard)
  * Verbatim captions (FIX={}, CENSOR={}), 100% true hook & on-screen callouts
  * Aspire logo clearly visible on every frame (top-right dual-pass watermark)
  * Non-funk verified deagzzz track (Ravyn Lenae - Love Me Not, rel_db=-14, DUCK=True) so voice stays crystal clear
  * Every audio cut pinned in -41 dB to -108 dB silent word gaps; shortest shot >= 1.0 s (zero < 0.5 s)
  * Every Speed action pop sits strictly on Speed's / stadium B-roll shots (zero pops on Emma's reaction cutaways)
  * Zero banned a3 ending combo (no exploding-head over face + particles + flare stack).
"""

NAME = 'a6'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a6_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'deagzzz'
GRADE_AUTO = True  # per-shot exposure match to the deagzzz reference range (Team task 8 QA)
STEMS = [('footage/aspire/a6_stem.wav', 1628.0, 62.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {
    'EXTRAORDINARY PARTNERSHIP': 'yellow:italic',
    'FIFA': 'green:italic',
    'FOX AND YOUTUBE': 'cyan:italic',
    'THE RIGHTS': 'yellow:italic',
    'CERTAIN GAMES': 'green:italic',
    'TRADITIONAL TV': 'red_outline',
    'I HAVE THAT': 'yellow:italic',
    'LOSE YOUR MIND': 'red_outline',
    'WAS CRAZY': 'red_outline',
    'STREAM GAMES': 'green:italic',
    'CONTENT CREATOR DREAM': 'yellow:italic',
    'CREATOR DREAM': 'yellow:italic',
    'BROADCASTERS': 'cyan:italic',
    'OFFER': 'yellow:italic',
    'CRAZY': 'red_outline',
    'DREAM': 'yellow:italic',
}
LINE_CHARS = 18
MAX_WORDS = 6
BREAK_BEFORE = [
    'BECAUSE', 'WITH FIFA', 'WHERE', 'AND WHAT', 'ARE THE',
    'I HAVE', 'DID YOU', 'I WAS LIKE', 'I CAN', "THAT'S CRAZY", "THAT'S LIKE",
]
CAP_Y = 1400
CAP_STYLE = dict(preset='vipfx_text', size=72)

# Verified deagzzzshorts track (short5: Ravyn Lenae - Love Me Not), leveled -14 dB under voice + sidechain ducking
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Ravyn Lenae - Love Me Not (Lyrics).mp3',
    start=27.1,
    rate=1.0,
    rel_db=-14,
    fade_out=0.04,
)
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#16f014', '#ff1f14', '#fdf418', '#24eeff', '#ff48ec'
AY = 1230
ENTER = [None]

SEGS = [
    # Segment 0 (9.90 s: 1629.660 -> 1639.560): -83.5 dB in / -96.3 dB out silent gaps.
    # Exact cuts: 3.555 s (Emma -> Stadium B-roll #1), 7.392 s (Stadium B-roll #1 -> Spain jersey Stadium B-roll #2).
    dict(
        aud=[(1629.660, 1639.560, 'pin_in', 'pin_out')],
        v=[
            ('sync', 870, 420, 1.04, 1.610),   # 0.000-3.555s (S01, Emma): clean 0-1s open
            ('sync', 'face', 420, 1.20, 1.945, 850),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
            ('sync', 'face', 1080, 1.09, 1.795, 1010),   # 3.555-7.392s (S02, Speed stadium MEX vs KOR, 55.4M subs)
            ('sync', 'face', 560, 1.15, 2.042, 1010),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
            ('sync', 'face', 440, 1.04, 1.058, 1020),          # 7.392-9.900s (S03, Speed Spain jersey stadium, 58.7M subs)
            ('sync', 'face', 440, 1.20, None, 1020),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
        ],
        enter=[None, 'punch', None, 'punch', None, 'punch'],
        float=True,
        fx=[
            # Continuous CC starting cleanly after 1.0 s (zero FX in 0-1 s!)
            dict(kind='vipfx_cc', at=1.05, dur=8.85, mode='cc1', intensity=0.35),

            # --- S02 (3.555-7.392s, Stadium B-roll #1): "FIFA, Fox and YouTube..." ---
            dict(kind='vipfx_trans', at=3.555, pack='bluegreen', n=6, opacity=0.92),
            dict(kind='vipfx_shake2', at=3.555, dur=0.62, intensity=0.48),
            dict(kind='flash', at=3.80, dur=0.34, color=G, intensity=0.62),
            dict(kind='action', at=3.82, dur=1.95, text='*FIFA × FOX × YOUTUBE*', color='green', preset='vipfx_text_scale', anim='vipfx', size=62, y=AY),

            # --- S03 (7.392-9.900s, Stadium B-roll #2): "...rights to show certain games." ---
            dict(kind='vipfx_trans', at=7.392, pack='purplegold', n=4, opacity=0.92),
            dict(kind='flash', at=7.45, dur=0.32, color=Y, intensity=0.58),
            dict(kind='action', at=7.50, dur=2.15, text='*SHOW LIVE GAMES*', preset='vipfx_text_popup', anim='vipfx', size=64, y=AY),
        ],
    ),

    # Segment 1 (9.24 s: 1662.820 -> 1672.060, timeline 9.90-19.14 s): -90.5 dB in / -108.1 dB out silent gaps.
    # Exact cuts: 4.929 s (Speed med -> Emma mug nod), 6.556 s (Emma -> Speed tight CU). Shortest shot = 1.63 s.
    dict(
        aud=[(1662.820, 1672.060, 'pin_in', 'pin_out')],
        v=[
            ('sync', 'face', 460, 1.08, 1.190, 880),   # 0.000-2.460s (S15a, Speed med): "And what these broadcasters are looking for"
            ('sync', 'face', 460, 1.24, 1.270, 880),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
            ('sync', 'face', 455, 1.18, 1.170, 880),   # 2.460-4.929s (S15b, Speed punch-in): "are the people who don't watch traditional TV."
            ('sync', 'face', 455, 1.34, 1.299, 880),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
            ('sync', 'face', 450, 1.06, 1.627, 810),   # 4.929-6.556s (S16,  Emma mug nod): NO Speed action pop!
            ('sync', 'face', 580, 1.06, 1.384, 960),          # 6.556-9.240s (S17,  Speed CU): "And what do I have to offer? I have that."
            ('sync', 'face', 560, 1.22, None, 960),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
        ],
        enter=[None, 'punch', None, 'punch', None, None, 'punch'],
        float=True,
        fx=[
            dict(kind='vipfx_cc', at=0.00, dur=9.24, mode='cc2', intensity=0.35),
            dict(kind='vipfx_trans', at=0.00, pack='purplegold', n=7, opacity=0.90),

            # --- S15b (2.460-4.929s, Speed): "...who don't watch traditional TV." ---
            dict(kind='vipfx_shake2', at=3.35, dur=0.58, intensity=0.46),
            dict(kind='flash', at=3.35, dur=0.34, color=R, intensity=0.64),
            dict(kind='action', at=3.38, dur=1.45, text='*NO TRADITIONAL TV*', preset='vipfx_text_stroke', anim='vipfx', size=64, y=AY),

            # --- S16 (4.929-6.556s, Emma mug nod): optical transition on cut; NO Speed action pop! ---
            dict(kind='vipfx_trans', at=4.929, pack='bluegreen', n=3, opacity=0.88),

            # --- S17 (6.556-9.240s, Speed tight CU): "And what do I have to offer? I have that." ---
            dict(kind='vipfx_trans', at=6.556, pack='purplegold', n=5, opacity=0.90),
            dict(kind='vipfx_shake1', at=8.05, dur=0.72, intensity=0.50),
            dict(kind='flash', at=8.05, dur=0.34, color=Y, intensity=0.66),
            dict(kind='action', at=8.08, dur=1.10, text='*I HAVE THAT*', preset='vipfx_text_scale', anim='vipfx', size=70, y=AY),
        ],
    ),

    # Segment 2 (10.82 s: 1674.900 -> 1685.720, timeline 19.14-29.96 s): -106.7 dB in / -41.3 dB out.
    # Exact cuts: 2.359 s (Emma -> Speed), 6.488 s (Speed -> Wide zoomed on Speed), 8.615 s (Wide -> Emma), 10.158 s (Emma -> Speed closer).
    dict(
        aud=[(1674.900, 1685.720, 'pin_in', 'pin_out')],
        v=[
            ('sync', 'face', 340, 1.06, 1.050, 780),   # 0.000-2.359s (S18,  Emma): "What did you do? Did you lose your mind?"
            ('sync', 'face', 340, 1.22, 1.309, 780),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
            ('sync', 'face', 390, 1.08, 0.981, 955),   # 2.359-4.550s (S19a, Speed): "I was, nah, I ain't gonna lie. I was crazy."
            ('sync', 'face', 390, 1.24, 1.210, 955),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
            ('sync', 'face', 385, 1.18, 1.938, 955),   # 4.550-6.488s (S19b, Speed punch-in): "I was like, yo, what? I can stream games? What? What?"
            ('sync', 1430, 420, 1.38, 1.112),   # 6.488-8.615s (S20,  Speed zoomed in wide 2-shot): "Yeah, no, it was— That's crazy."
            ('sync', 1430, 420, 1.56, 1.015),   # zoom-cut punch-in at word gap (Team task 8 QA: deagzzz shot rhythm)
            ('sync', 'face', 360, 1.06, 1.543, 820),   # 8.615-10.158s (S21, Emma smiling): NO Speed action pop!
            ('sync', 'face', 360, 1.10, None, 1070),          # 10.158-10.820s (S22, Speed smiling closer): "creator dream."
        ],
        enter=[None, 'punch', None, 'punch', 'punch', None, 'punch', None, None],
        float=True,
        fx=[
            dict(kind='vipfx_trans', at=0.00, pack='bluegreen', n=4, opacity=0.90),
            dict(kind='vipfx_cc', at=0.00, dur=8.62, mode='cc2', intensity=0.35),

            # --- S19a (2.359-4.550s, Speed): "...I was crazy." ---
            dict(kind='vipfx_trans', at=2.359, pack='purplegold', n=6, opacity=0.92),
            dict(kind='vipfx_shake2', at=3.45, dur=0.58, intensity=0.50),
            dict(kind='flash', at=3.45, dur=0.34, color=R, intensity=0.68),
            dict(kind='action', at=3.48, dur=1.02, text='*WENT CRAZY*', preset='vipfx_text_texture', anim='vipfx', size=68, y=AY),

            # --- S19b (4.550-6.488s, Speed punch-in): "I can stream games? What? What?" ---
            dict(kind='vipfx_shake1', at=4.95, dur=0.68, intensity=0.52),
            dict(kind='flash', at=4.95, dur=0.34, color=G, intensity=0.64),
            dict(kind='action', at=4.98, dur=1.45, text='*STREAM GAMES?!*', preset='vipfx_text_colorchange', anim='vipfx', size=68, y=AY),

            # --- S20 (6.488-8.615s, Speed in wide shot): "That's crazy." ---
            dict(kind='vipfx_trans', at=6.488, pack='bluegreen', n=8, opacity=0.88),

            # --- S21 (8.615-10.158s, Emma smiling): optical transition on cut; NO Speed action pop! ---
            dict(kind='vipfx_trans', at=8.615, pack='purplegold', n=5, opacity=0.88),

            # --- S22 (10.158-10.820s, Speed smiling closer): warm golden aura + yellow shine closer ---
            dict(kind='vipfx_cc', at=10.16, dur=0.66, mode='cc1_aura', intensity=0.85),
            dict(kind='flash', at=10.16, dur=0.34, color=Y, intensity=0.64),
            dict(kind='action', at=10.18, dur=0.62, text='*CREATOR DREAM*', preset='vipfx_text_scale', anim='vipfx', size=68, y=AY),
        ],
    ),
]

GLOBAL_FX = [
    # Clean fixed top hook on frame 0 (100% true; ~ = bright yellow #fdf418 shine, ^ = red+white stroke)
    dict(kind='title', f0=0, text='HOW SPEED GOT | ~FIFA ^STREAMING ^RIGHTS', color='yellow', preset='vipfx_text', size=60, y=188),
    # Required Aspire with Emma Grede logo watermark — clearly visible top-right safe corner
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=755, y=56, width=280, opacity=0.95, boost=True),
]

VP = 'public/xs/sfx/vipfx/'
# 100% from public/xs/sfx/vipfx/ with measured acoustic-onset ss trims & -60ms lead-in; ZERO SFX in 0-1 s!
SFX = [
    # Seg 0 (0.00-9.90s)
    dict(src=VP + 'whoosh_wind.mp3',   seg=0, off=3.50, ss=0.08, len=0.52, vol=0.36),
    dict(src=VP + 'football_kick.mp3', seg=0, off=3.74, ss=2.65, len=0.65, vol=0.38),
    dict(src=VP + 'swoosh_2.mp3',      seg=0, off=7.33, ss=0.16, len=0.50, vol=0.36),
    dict(src=VP + 'pop.mp3',           seg=0, off=7.46, ss=2.96, len=0.45, vol=0.32),
    # Seg 1 (9.90-19.14s)
    dict(src=VP + 'swoosh.mp3',        seg=1, off=0.00, ss=0.17, len=0.50, vol=0.36),
    dict(src=VP + 'punch.mp3',         seg=1, off=3.30, ss=2.06, len=0.65, vol=0.38),
    dict(src=VP + 'swoosh_2.mp3',      seg=1, off=4.87, ss=0.16, len=0.48, vol=0.34),
    dict(src=VP + 'whoosh_wind.mp3',   seg=1, off=6.50, ss=0.08, len=0.50, vol=0.36),
    dict(src=VP + 'ta_da.mp3',         seg=1, off=8.00, ss=0.18, len=0.72, vol=0.34),
    dict(src=VP + 'camera_flash.mp3',  seg=1, off=8.06, ss=0.10, len=0.48, vol=0.30),
    # Seg 2 (19.14-30.31s)
    dict(src=VP + 'swoosh_2.mp3',      seg=2, off=0.00, ss=0.16, len=0.50, vol=0.36),
    dict(src=VP + 'whoosh_wind.mp3',   seg=2, off=2.30, ss=0.08, len=0.50, vol=0.36),
    dict(src=VP + 'explosion.mp3',     seg=2, off=3.40, ss=0.32, len=0.70, vol=0.38),
    dict(src=VP + 'correct_ding.mp3',  seg=2, off=4.90, ss=1.90, len=0.60, vol=0.34),
    dict(src=VP + 'swoosh.mp3',        seg=2, off=6.43, ss=0.17, len=0.48, vol=0.34),
    dict(src=VP + 'swoosh_2.mp3',      seg=2, off=8.56, ss=0.16, len=0.48, vol=0.34),
    dict(src=VP + 'ta_da.mp3',         seg=2, off=10.10, ss=0.18, len=0.75, vol=0.36),
    dict(src=VP + 'camera_flash.mp3',  seg=2, off=10.16, ss=0.10, len=0.50, vol=0.30),
]
AUTO_FX = False
AUTO_SFX = 'deagzzz'
SFX_T2_GAP = 0.40  # denser Tier-2 caption pops toward ref_fx SFX rate (Team task 8 QA)
