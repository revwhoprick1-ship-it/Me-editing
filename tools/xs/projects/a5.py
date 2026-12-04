"""Aspire with Emma Grede (IShowSpeed episode) — Pick #4 -> a5:
'What Speed Bought With His First Big Purchase' (Bought My Mom a House First — Money Doesn't Turn Me On, 39:45–40:27).

Built entirely with the decoded @vipfxofficial IshowSpeed Editing Pack (analysis/deagzzz/vipfx/VIPFX_PACK.md):
- Text presets: CAP_STYLE preset='vipfx_text' (LEMON MILK MediumItalic + bright deagzzz yellow #fdf418 135° stripes),
  plus action callouts showcasing vipfx_text_money, vipfx_text_popup, vipfx_text_scale (#fdf418), vipfx_text_colorchange,
  vipfx_text_stroke (#f00 + 2.5px white), vipfx_text_realization (blue wavewarp), vipfx_text_texture (turbulence2),
  and vipfx_circle (23-ray sunburst accent in negative space).
- Transitions, shakes & overlays: ready-made pack optical prism transitions (kind='vipfx_trans', packs 'purplegold' & 'bluegreen')
  auto-centered on every camera/segment cut via TRANSITIONS_CATALOG.json peak_s, vipfx_shake1 & vipfx_shake2 on major beats,
  and tasteful screen-blended xs/vipfx/snow.mp4 overlay on the warm emotional payoff.
- Color grade: GRADE='vipfx_cc1' + real-time vipfx_cc ('cc1' -> 'cc2' -> 'cc2_dark' -> 'cc1_aura' warm glow closer).
- All standing & campaign rules strictly enforced:
  * ZERO FX and ZERO SFX in first 1.0 s (first CC at 1.05 s, first SFX at 1.98 s)
  * SFX 100% from public/xs/sfx/vipfx/ (verified by builder guard) with measured acoustic-onset ss trims
  * Verbatim captions (FIX={}, CENSOR={}), 100% true hook & on-screen callouts (zero embellishment)
  * Aspire logo clearly visible on every frame (dual-pass boosted top-right watermark)
  * Non-funk music well under voice (yung kai - blue slowed 0.86x, rel_db=-14, DUCK=True)
  * Every audio cut pinned in -77 dB to -101 dB silent word gaps; shortest shot 1.33 s (zero < 0.5 s)
  * Every action pop sits strictly on Speed's shot (never during Emma's reaction cutaways)
  * Zero exploding-head + particles + flare ending stack."""

NAME = 'a5'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a5_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'vipfx_cc1'
STEMS = [('footage/aspire/a5_stem.wav', 2382.0, 48.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

# Multi-word phrase coloring (bright yellow #fdf418 via vipfx_text + green money + red_outline + pink + cyan)
COLORS = {
    'FIRST BIG PURCHASE': 'yellow:italic',
    'MOM A HOUSE': 'green:italic',
    'DAD A CAR': 'cyan:italic',
    'DAD A HOUSE': 'yellow:italic',
    'JUST A NERD': 'pink:italic',
    'LOVE THE GAME': 'cyan:italic',
    'WATCH ANIME': 'green:italic',
    'INTO JEWELRY': 'red_outline',
    'KEY FACTOR': 'yellow:italic',
    "DOESN'T TURN ME ON": 'red_outline',
    'DOES NOT TURN ME ON': 'red_outline',
    'MONEY': 'green:italic',
    'HOUSE': 'yellow:italic',
    'ANIME': 'green:italic',
    'NERD': 'pink:italic',
    'JEWELRY': 'red_outline',
}
LINE_CHARS = 18
MAX_WORDS = 6
BREAK_BEFORE = [
    'I BOUGHT', 'THEN I', 'THAT WAS', 'I WAS JUST', 'AT THE END',
    'I LOVE', 'I WAS NEVER', 'MONEY WAS', 'IT JUST', "AND I'M", 'BUT MONEY',
]
CAP_Y = 1395
CAP_STYLE = dict(preset='vipfx_text', size=70)

# Verified deagzzzshorts heartfelt track (yung kai - blue slowed 0.86x), leveled -14 dB under voice + ducking
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/yung kai - blue (Lyrics).mp3',
    start=41.7,
    rate=0.86,
    rel_db=-14,
    fade_out=0.04,
)
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#16f014', '#ff1f14', '#fdf418', '#24eeff', '#ff48ec'
AY = 1225
ENTER = [None]

SEGS = [
    # Segment 0 (9.62 s: 2385.73 -> 2395.35 s): -83.6 dB in / -101.0 dB out silent word gaps.
    # Exact ep.mp4 camera cuts: 4.49 s (Speed -> Emma), 6.16 s (Emma -> Speed). Shortest shot = 1.67 s.
    dict(
        aud=[(2385.73, 2395.35, 'pin_in', 'pin_out')],
        v=[
            ('sync', 1100, 440, 1.06, 2.05),   # 0.00-2.05s (S0a, Speed): "My first big purchase was" (100% clean 0-1s open)
            ('sync', 1100, 435, 1.16, 2.44),   # 2.05-4.49s (S0b, Speed): "I bought my mom a house. Then I bought my dad a car."
            ('sync', 860,  430, 1.08, 1.67),   # 4.49-6.16s (S1,  Emma):  "That was the first big purchase." (smiling reaction)
            ('sync', 1100, 440, 1.10),         # 6.16-9.62s (S2,  Speed): "Then I bought my dad a house again."
        ],
        enter=[None, 'punch', None, None],
        float=True,
        fx=[
            # Continuous vipfx CC1 lift stack starting cleanly after 1.0 s (zero FX in 0-1 s!)
            dict(kind='vipfx_cc', at=1.05, dur=8.57, mode='cc1', intensity=0.80),

            # --- S0b (2.05-4.49s, Speed): "I bought my mom a house. Then I bought my dad a car." ---
            dict(kind='vipfx_shake2', at=2.05, dur=0.65, intensity=0.52),
            dict(kind='flash', at=2.05, dur=0.34, color=G, intensity=0.62),
            dict(kind='vipfx_circle', at=2.08, dur=1.22, x=885, y=475, size=220, color='#ff7200', opacity=0.72),
            dict(kind='action', at=2.08, dur=1.28, text='*MOM A HOUSE*', color='green', preset='vipfx_text_money', anim='vipfx', size=68, y=AY),
            dict(kind='action', at=3.48, dur=0.96, text='*DAD A CAR*', preset='vipfx_text_popup', anim='vipfx', size=66, y=AY),

            # --- S1 (4.49-6.16s, Emma smiling reaction): pack optical transition centered on cut; NO Speed action pop! ---
            dict(kind='vipfx_trans', at=4.49, pack='purplegold', n=4, opacity=0.92),

            # --- S2 (6.16-9.62s, Speed): "Then I bought my dad a house again." ---
            dict(kind='vipfx_trans', at=6.16, pack='bluegreen', n=6, opacity=0.92),
            dict(kind='vipfx_shake1', at=7.55, dur=0.75, intensity=0.46),
            dict(kind='flash', at=7.55, dur=0.34, color=Y, intensity=0.64),
            dict(kind='action', at=7.62, dur=1.68, text='*DAD A HOUSE*', preset='vipfx_text_scale', anim='vipfx', size=68, y=AY),
        ],
    ),

    # Segment 1 (10.12 s: 2402.50 -> 2412.62 s, timeline 9.62-19.74 s): -100.0 dB in / -77.0 dB out silent gaps.
    # Exact ep.mp4 camera cuts: 4.20 s (Speed -> Emma laugh), 5.53 s (Emma -> Speed). Shortest shot = 1.33 s.
    dict(
        aud=[(2402.50, 2412.62, 'pin_in', 'pin_out')],
        v=[
            ('sync', 1100, 440, 1.12, 4.20),   # 0.00-4.20s (S2b, Speed): "I don't know, I was just a nerd at the end of the day."
            ('sync', 860,  430, 1.10, 1.33),   # 4.20-5.53s (S3,  Emma):  "I love the game," (Emma laughing)
            ('sync', 930,  470, 1.08, 2.12),   # 5.53-7.65s (S4a, Speed): "I love to watch anime."
            ('sync', 930,  465, 1.18),         # 7.65-10.12s (S4b, Speed): "I was never into jewelry or nothing."
        ],
        enter=[None, None, None, 'punch'],
        float=True,
        fx=[
            dict(kind='vipfx_cc', at=0.00, dur=10.12, mode='cc2', intensity=0.80),
            dict(kind='vipfx_trans', at=0.00, pack='purplegold', n=7, opacity=0.92),

            # --- S2b (0.00-4.20s, Speed): "...just a nerd at the end of the day." ---
            dict(kind='vipfx_shake2', at=3.18, dur=0.55, intensity=0.48),
            dict(kind='flash', at=3.18, dur=0.32, color=C, intensity=0.58),
            dict(kind='action', at=3.20, dur=0.96, text='*JUST A NERD*', preset='vipfx_text_popup', anim='vipfx', size=68, y=AY),

            # --- S3 (4.20-5.53s, Emma laughing): pack optical transition; NO Speed action pop! ---
            dict(kind='vipfx_trans', at=4.20, pack='bluegreen', n=3, opacity=0.90),

            # --- S4a (5.53-7.65s, Speed): "I love to watch anime." ---
            dict(kind='vipfx_trans', at=5.53, pack='purplegold', n=5, opacity=0.90),
            dict(kind='flash', at=6.42, dur=0.34, color=G, intensity=0.64),
            dict(kind='action', at=6.44, dur=1.18, text='*WATCH ANIME*', preset='vipfx_text_colorchange', anim='vipfx', size=68, y=AY),

            # --- S4b (7.65-10.12s, Speed): "I was never into jewelry or nothing." ---
            dict(kind='vipfx_shake2', at=7.65, dur=0.62, intensity=0.50),
            dict(kind='flash', at=8.65, dur=0.34, color=R, intensity=0.68),
            dict(kind='action', at=8.68, dur=1.35, text='*NO JEWELRY*', preset='vipfx_text_stroke', anim='vipfx', size=68, y=AY),
        ],
    ),

    # Segment 2 (10.03 s: 2417.05 -> 2427.08 s, timeline 19.74-29.77 s): -101.3 dB in / -95.9 dB out silent gaps.
    # Exact ep.mp4 camera cut: 2.37 s (Speed medium -> Speed tight close-up). Shortest shot = 2.37 s.
    dict(
        aud=[(2417.05, 2427.08, 'pin_in', 'pin_out')],
        v=[
            ('sync', 930, 470, 1.10, 2.37),    # 0.00-2.37s (S4c, Speed): "Money was never just a key"
            ('sync', 960, 560, 1.04, 3.48),    # 2.37-5.85s (S5a, Speed CU): "factor for me. It just doesn't turn me on."
            ('sync', 960, 555, 1.12),          # 5.85-10.03s (S5b, Speed CU): "And I'm glad it doesn't, but money does not turn me on."
        ],
        enter=[None, None, 'punch'],
        float=True,
        fx=[
            dict(kind='vipfx_trans', at=0.00, pack='bluegreen', n=4, opacity=0.92),
            dict(kind='vipfx_cc', at=0.00, dur=5.85, mode='cc2_dark', intensity=0.82),

            # --- S4c (0.00-2.37s, Speed): "Money was never just a key" ---
            dict(kind='action', at=0.28, dur=2.02, text='*MONEY WAS NEVER*', preset='vipfx_text_realization', anim='vipfx', size=64, y=AY),

            # --- S5a (2.37-5.85s, Speed CU): "factor for me. It just doesn't turn me on." ---
            dict(kind='vipfx_trans', at=2.37, pack='purplegold', n=6, opacity=0.92),
            dict(kind='vipfx_shake1', at=3.95, dur=0.72, intensity=0.52),
            dict(kind='flash', at=3.95, dur=0.36, color=R, intensity=0.72),
            dict(kind='action', at=3.98, dur=1.80, text="*DOESN'T TURN ME ON*", preset='vipfx_text_texture', anim='vipfx', size=60, y=AY),

            # --- S5b (5.85-10.03s, Speed CU): warm golden aura + tasteful pack falling snow + yellow shine closer ---
            dict(kind='vipfx_cc', at=5.85, dur=4.18, mode='cc1_aura', intensity=0.88),
            dict(kind='overlay', at=5.85, dur=4.18, src='xs/vipfx/snow.mp4', from_=2.0, opacity=0.45),
            dict(kind='vipfx_shake2', at=7.65, dur=0.75, intensity=0.48),
            dict(kind='flash', at=7.65, dur=0.36, color=Y, intensity=0.66),
            dict(kind='action', at=7.68, dur=2.25, text='*NOT ABOUT MONEY*', preset='vipfx_text_scale', anim='vipfx', size=66, y=AY),
        ],
    ),
]

GLOBAL_FX = [
    # Clean fixed top hook on frame 0 (100% true; ~ = deagzzz bright yellow #fdf418 shine, ^ = red+white stroke)
    dict(kind='title', f0=0, text='WHAT SPEED BOUGHT WITH | HIS ~FIRST ^BIG ^PURCHASE', color='yellow', preset='vipfx_text', size=58, y=188),
    # Required Aspire with Emma Grede logo watermark — dual-pass boosted white PNG in unobstructed top-right safe corner
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=755, y=56, width=280, opacity=0.95, boost=True),
]

VP = 'public/xs/sfx/vipfx/'
# Curated primary hits 100% from public/xs/sfx/vipfx/ with measured acoustic-onset ss trims & ref_fx -60ms lead-in!
SFX = [
    # Seg 0 (0.00-9.62s) — ZERO SFX in 0-1 s!
    dict(src=VP + 'cha_ching_money.mp3',    seg=0, off=1.98, ss=2.88, len=0.72, vol=0.36),
    dict(src=VP + 'cash_money.mp3',         seg=0, off=3.42, ss=1.22, len=0.62, vol=0.32),
    dict(src=VP + 'swoosh_2.mp3',           seg=0, off=4.43, ss=0.12, len=0.52, vol=0.36),
    dict(src=VP + 'whoosh_wind.mp3',        seg=0, off=6.10, ss=0.05, len=0.50, vol=0.36),
    dict(src=VP + 'ta_da.mp3',              seg=0, off=7.50, ss=0.20, len=0.75, vol=0.34),
    dict(src=VP + 'camera_flash.mp3',       seg=0, off=7.56, ss=0.06, len=0.50, vol=0.30),
    # Seg 1 (9.62-19.74s)
    dict(src=VP + 'swoosh.mp3',             seg=1, off=0.00, ss=0.14, len=0.52, vol=0.38),
    dict(src=VP + 'pop.mp3',                seg=1, off=3.14, ss=2.92, len=0.45, vol=0.32),
    dict(src=VP + 'swoosh_2.mp3',           seg=1, off=4.14, ss=0.12, len=0.50, vol=0.34),
    dict(src=VP + 'whoosh_wind.mp3',        seg=1, off=5.47, ss=0.05, len=0.50, vol=0.36),
    dict(src=VP + 'correct_ding.mp3',       seg=1, off=6.38, ss=1.88, len=0.62, vol=0.32),
    dict(src=VP + 'swoosh.mp3',             seg=1, off=7.59, ss=0.14, len=0.48, vol=0.32),
    dict(src=VP + 'punch.mp3',              seg=1, off=8.60, ss=2.02, len=0.68, vol=0.40),
    # Seg 2 (19.74-29.77s)
    dict(src=VP + 'swoosh_2.mp3',           seg=2, off=0.00, ss=0.12, len=0.52, vol=0.38),
    dict(src=VP + 'taco_bell_bong_sfx.mp3', seg=2, off=0.22, ss=0.04, len=0.70, vol=0.30),
    dict(src=VP + 'whoosh_wind.mp3',        seg=2, off=2.31, ss=0.05, len=0.52, vol=0.38),
    dict(src=VP + 'explosion.mp3',          seg=2, off=3.89, ss=0.26, len=0.75, vol=0.40),
    dict(src=VP + 'camera_flash.mp3',       seg=2, off=5.79, ss=0.06, len=0.55, vol=0.32),
    dict(src=VP + 'cha_ching_money.mp3',    seg=2, off=7.59, ss=2.88, len=0.72, vol=0.34),
    dict(src=VP + 'correct_ding.mp3',       seg=2, off=7.65, ss=1.88, len=0.68, vol=0.32),
]
AUTO_FX = False
AUTO_SFX = 'deagzzz'
