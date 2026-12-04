"""Aspire with Emma Grede (IShowSpeed episode) — Pick #3: 'When Does YouTube's CEO Actually Call You?'
Built with the Pass 4 ref_fx-calibrated high-density deagzzzshorts kit:
- Matches ref_fx.mp4 VFX density (~1.35 VFX/s) and SFX density (~1.05 SFX/s) with -60ms SFX lead-in & 2-tier voice-safe loudness
- Showcases ALL new Pass 4 effects: blockglitch (horizontal slice displacement), filmburn (35mm orange->whiteout),
  dipblur, brightcut, Emoji shockwave echo pulse (echo=True), standalone particles, floating '???' Alert, :rainbow word hue-shift,
  phantom caption exit blur, and AUTO_SFX='deagzzz' (including rapid type_tick.mp3 keystrokes on typing callouts)
- All campaign & standing rules strictly enforced: zero FX/SFX in 0.0-1.0s, Aspire watermark clearly visible, music under voice
  (DUCK=True, rel_db=-14), verbatim captions (FIX={}), 100% true hook/text, cuts pinned in -102.6/-99.3 dB word gaps,
  shortest shot 1.29 s (zero shots < 0.5 s), every action pop on the speaker's shot."""
NAME = 'a3'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a3_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'deagzzz'
STEMS = [('footage/aspire/a3_stem.wav', 2058.0, 32.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}
# Vivid ref_fx-density multi-word phrase coloring + :rainbow + hollow (white_outline)
COLORS = {
    'GOLD MEDAL': 'yellow:italic',
    'REALLY IMPORTANT': 'pink',
    '10 MILLION': 'red_outline',
    'THE CALL': 'yellow',
    'THE CEO': 'cyan:italic',
    'HANG OUT': 'yellow',
    '40 MILLION': 'green:italic',
    '40 50 MILLION': 'green:rainbow:italic',
    '50 MILLION': 'green:rainbow:italic',
    'HAD THE CALL': 'pink:italic',
    'MORE SUBS': 'hollow',
    'NAH': 'red_outline',
    'SUBSCRIBERS': 'yellow',
    'YEAH': 'green:italic',
    '40': 'green:rainbow:italic',
}
LINE_CHARS = 18
MAX_WORDS = 6
BREAK_BEFORE = ['AND SAY', "HERE'S A", "LIKE YOU'RE", 'NOT AT', 'WHEN DOES', 'HEY', 'I THINK', 'YOU HAD', 'YOU NEED LIKE']
CAP_Y = 1390
# Verified deagzzzshorts short5 track (Love Me Not), leveled -14 dB under voice + gentle sidechain ducking + 40ms seamless loop
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Ravyn Lenae - Love Me Not (Lyrics).mp3',
    start=27.1,
    rate=1.0,
    rel_db=-14,
    fade_out=0.04,
)
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#16f014', '#ff1f14', '#f6e00e', '#24eeff', '#ff48ec'
AY = 1230
ENTER = [None]

SEGS = [
    # Single continuous 20.62 s segment (zero internal audio cuts!), pinned in -102.6 dB and -99.3 dB silent word gaps!
    # Visual shots follow exact camera cuts (2065.98, 2068.48, 2074.61, 2078.45, 2079.74) with 3 tasteful mid-shot punch-ins.
    # Shortest shot = 1.29 s (zero shots under 0.5 s, zero stray frames; finishes at 2082.62 < 2082.956 cut to Emma).
    dict(
        aud=[(2062.00, 2082.62, 'pin_in', 'pin_out')],
        v=[
            ('sync', 835, 505, 1.04, 1.72),   # 0.00-1.72s: Emma close-up ("Do they like call you and say like,") — clean 0-1s open
            ('sync', 835, 500, 1.15, 2.26),   # 1.72-3.98s: Emma punch-in ("here's a gold medal, babe. Like you're really important to us.")
            ('sync', 890, 510, 1.06, 2.50),   # 3.98-6.48s: Speed close-up ("Nah, not at 10 million subscribers.")
            ('sync', 910, 455, 1.08, 2.34),   # 6.48-8.82s: Emma medium ("When do you get the call?")
            ('sync', 915, 450, 1.20, 3.79),   # 8.82-12.61s: Emma punch-in ("When does the CEO of the company say, Hey, come and hang out?")
            ('sync', 925, 465, 1.10, 1.91),   # 12.61-14.52s: Speed medium ("I think you need like 40 million.")
            ('sync', 925, 460, 1.22, 1.93),   # 14.52-16.45s: Speed punch-in ("You need a little, you need like 40, 50 million.")
            ('sync', 910, 445, 1.16, 1.29),   # 16.45-17.74s: Emma laughing ("You had the call then?")
            ('sync', 880, 480, 1.14),         # 17.74-20.62s: Speed grinning ("Yeah. You need, you need a little bit more subs.")
        ],
        enter=[None, 'punch', None, None, 'punch', None, 'punch', None, 'bw'],
        float=True,
        fx=[
            # --- Shot 0b (1.72-3.98s, Emma): "here's a gold medal, babe. Like you're really important to us." ---
            dict(kind='brightcut', at=1.68, dur=0.18, intensity=0.80),
            dict(kind='flash', at=1.75, dur=0.34, color=Y, intensity=0.68),
            dict(kind='action', at=1.78, dur=1.45, text='*GOLD MEDAL?*', color=Y, font='luckiest', anim='pop', italic=False, size=66, y=AY),

            # --- Shot 1 (3.98-6.48s, Speed): "Nah, not at 10 million subscribers." ---
            dict(kind='flash', at=4.05, dur=0.38, color=R, intensity=0.85),
            dict(kind='alert', at=4.08, dur=1.20, x=835, y=545, size=145, rot=14),
            dict(kind='flash', at=5.25, dur=0.36, color=Y, intensity=0.72),
            dict(kind='action', at=5.25, dur=1.18, text='*NOT AT 10M*', color=Y, font='rubik', anim='pop', shake=True, y=AY),

            # --- Shot 2a (6.48-8.82s, Emma): "When do you get the call?" ---
            dict(kind='dipblur', at=6.42, dur=0.22, intensity=0.95),
            dict(kind='alert', at=7.42, dur=1.32, text='???', color=Y, font='rubik', x=690, y=515, size=68, rot=-6),

            # --- Shot 2b (8.82-12.61s, Emma): "When does the CEO of the company say, Hey, come and hang out?" ---
            dict(kind='brightcut', at=8.78, dur=0.18, intensity=0.85),
            dict(kind='flash', at=9.32, dur=0.38, color=C, intensity=0.75),
            dict(kind='action', at=9.34, dur=2.20, text='*YOUTUBE CEO*', color=C, font='rubik', anim='type', y=AY),
            dict(kind='lightleak', at=10.65, dur=0.38, color='gold', opacity=0.78),

            # --- Shot 3a (12.61-14.52s, Speed): "I think you need like 40 million." ---
            dict(kind='filmburn', at=12.50, dur=0.28),
            dict(kind='flash', at=13.50, dur=0.36, color=G, intensity=0.76),

            # --- Shot 3b (14.52-16.45s, Speed): "You need a little, you need like 40, 50 million." ---
            dict(kind='blockglitch', at=15.42, dur=0.26, intensity=0.92),
            dict(kind='flash', at=15.48, dur=0.40, color=R, intensity=0.85),
            dict(kind='action', at=15.48, dur=0.95, text='*40-50 MILLION*', color=Y, font='rubik', anim='pop', shake=True, y=AY),

            # --- Shot 4 (16.45-17.74s, Emma): "You had the call then?" ---
            dict(kind='whipblur', at=16.40, dur=0.22, intensity=0.90),
            dict(kind='flash', at=16.85, dur=0.34, color=PK, intensity=0.70),

            # --- Shot 5 (17.74-20.62s, Speed): "Yeah. You need, you need a little bit more subs." ---
            dict(kind='flash', at=17.74, dur=0.42, color=G, intensity=0.90),
            dict(kind='particles', at=17.74, dur=2.88, count=30, color='#98ffbb', opacity=0.88),
            dict(kind='emoji', at=17.76, dur=2.76, src='xs/emoji/exploding-head_1f92f.png', size=168, x=540, y=1215, glowColor='rgba(40,255,110,0.95)', echo=True),
            dict(kind='action', at=17.76, dur=2.76, text='*HE GOT THE CALL*', color=G, font='rubik', anim='pop', hueShift=75, y=AY),
            dict(kind='flare', at=19.55, dur=0.75, color='#9ceeff', y=410, opacity=0.85),
        ],
    ),
]

GLOBAL_FX = [
    # Clean fixed top hook on frame 0 (100% true, zero exaggeration; ~ = gold accent, ^ = outer-white red_outline)
    dict(kind='title', f0=0, text="WHEN DOES YOUTUBE'S ~CEO | ACTUALLY ^CALL ^YOU?", color='yellow', size=60, y=190),
    # Required Aspire with Emma Grede logo watermark — dual-pass boosted white PNG in unobstructed top-right safe corner
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=755, y=56, width=280, opacity=0.95, boost=True),
]

D = 'public/xs/sfx/deagzzz/'
# Curated primary hits with ref_fx -60ms lead-in; AUTO_SFX='deagzzz' automatically layers typing ticks & Tier-2 word pops cleanly!
SFX = [
    dict(src=D + 'bell_ding.mp3',      seg=0, off=1.68, len=0.55, vol=0.32),
    dict(src=D + 'vineboom_mi.mp3',    seg=0, off=3.99, len=0.90, vol=0.42),
    dict(src=D + 'bubble_pop.mp3',     seg=0, off=5.19, len=0.45, vol=0.32),
    dict(src=D + 'sub_drop.mp3',       seg=0, off=6.38, len=0.75, vol=0.40),
    dict(src=D + 'boing_pop.mp3',      seg=0, off=7.38, len=0.50, vol=0.30),
    dict(src=D + 'swoosh_air.mp3',     seg=0, off=8.74, len=0.42, vol=0.32),
    dict(src=D + 'sparkle_chime.mp3',  seg=0, off=9.26, len=0.65, vol=0.30),
    dict(src=D + 'camera_shutter.mp3', seg=0, off=10.60, len=0.45, vol=0.32),
    dict(src=D + 'film_burn.mp3',      seg=0, off=12.42, len=0.80, vol=0.42),
    dict(src=D + 'chime_bright.mp3',   seg=0, off=13.44, len=0.60, vol=0.34),
    dict(src=D + 'glitch_static.mp3',  seg=0, off=15.38, len=0.38, vol=0.36),
    dict(src=D + 'vineboom_mi.mp3',    seg=0, off=15.46, len=0.85, vol=0.42),
    dict(src=D + 'whoosh_fast.mp3',    seg=0, off=16.34, len=0.50, vol=0.38),
    dict(src=D + 'bubble_pop.mp3',     seg=0, off=16.80, len=0.45, vol=0.30),
    dict(src=D + 'sub_drop.mp3',       seg=0, off=17.68, len=0.85, vol=0.44),
    dict(src=D + 'chime_bright.mp3',   seg=0, off=17.74, len=0.70, vol=0.38),
    dict(src=D + 'sparkle_chime.mp3',  seg=0, off=19.50, len=0.70, vol=0.30),
]
AUTO_FX = False
AUTO_SFX = 'deagzzz'
