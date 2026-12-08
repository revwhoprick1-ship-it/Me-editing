"""DeagzGaming SUSSY edit -> gm1 (NEON TASK 21):
"Come In My Bubble" — Fortnite stream clip edited in DeagzGaming (50/50 split screen + full-screen breakouts)
to "blue" by yung kai (slowed + reverb), playing up the accidental out-of-context callouts.

Timeline:
  - Seg 0 (0.00-1.35s): HOOK (SPLIT 50/50) — "Come in my bubble, come in my bubble." (word-1 hook, zero dead air)
  - Seg 1 (1.35-3.25s): FULL-SCREEN FACECAM FREEZE + SLOW ZOOM — *NO CONTEXT* + among_us_sus + vine_boom
  - Seg 2 (3.25-6.27s): SPLIT 50/50 — "I'm getting shot. Come in my bubble. Nice, I have one more bubble." + SUS #1
  - Seg 3 (6.27-8.37s): UNIQUE MOMENT — FULL-SCREEN GAMEPLAY SPOTLIGHT FREEZE on the literal Shield Bubble + red arrow + *HE MEANT THIS*
  - Seg 4 (8.37-10.55s): SPLIT 50/50 — "Inside, inside. He's inside, come here. Inside, inside." + SUS #2/#3/#4
  - Seg 5 (10.55-11.70s): SPLIT 50/50 — "On top, on top." + SUS #5 + vine_boom
  - Seg 6 (11.70-13.40s): SPLIT 50/50 — "On top, on top!" (throws hands up, #11) + SUS #6 + rizz
  - Seg 7 (13.40-16.20s): FULL-SCREEN FACECAM deagend ending (hands behind head sheepish grin); blue chorus "I'd" (58.28s) lands on frame 0
"""
NAME = 'gm1'
SRC = 'footage/gaming/bubble.mp4'
SRC_STATIC = 'xs/gm1_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: NO colour grade (user rule); 'null' = pass-through filter
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'sus counter (SUS #1-#6) + Shield Bubble spotlight freeze: tracks every out-of-context callout in top-right wall space, then freezes full-screen gameplay on the literal Fortnite Shield Bubble (3.40s) with spotlight, glowing cyan ring, curved red arrow and *HE MEANT THIS*'

STEMS = [('footage/gaming/bubble_stem.wav', 0.0, 32.35)]
WORDS = [('footage/gaming/bubble.words.json', 0.0)]
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}                    # 100% deagzzz_* JSON text styles
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = [
    'COME IN', "I'M GETTING", 'NICE,', 'I HAVE', 'INSIDE,', "HE'S INSIDE",
    'COME HERE', 'ON TOP',
]

CAP_Y = 930                    # centered right across the 50/50 white divider seam (y=960) & middle of 3:4 frame
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

# ONE song for the whole video: public/music/blue-yung-kai.mp3 (slowed + reverb)
# Romantic chorus drop ("I'll imagine we fell in love...") is at 58.28s (after 57.30-58.20s breath silence).
# Ending Seg 7 starts at t = 13.40s -> start = 58.28 - 13.40 = 44.88s so the romantic drop lands on frame 0!
MUSIC = dict(
    src='public/music/blue-yung-kai.mp3',
    start=44.88,
    rate=1.0,
    rel_db=-3.5,
    fade_out=0.55,
    boost=dict(seg=7, off=0.0, db=1.5, bass_db=1.0),
)
DUCK = False
SFX_NORM = True

G, Y, C, R, PK = '#24FF18', '#FFFF24', '#29FFFD', '#FF1F1F', '#FF28C8'
Z_FULL_GAME = 0.75             # full-bleed 3:4 gameplay (s=1.0, vw=1080, vh=1440)
Z_FULL_CAM = 2.74              # full-bleed 3:4 facecam strictly inside measured box [0..602]x[414..819]
ENTER = [None]                 # sharp cuts, zero default clip-entry blur flashes

# Measured pixel crop boxes from bubble.mp4 (2560x1440):
# Facecam box = [0..602] x [414..819] -> inset [2..594] x [416..812] (592x396 = 3:2, zero border bleed, full headroom)
# Gameplay box = [610..2290] x [120..1240] (1680x1120 = 3:2, zero facecam duplicate, crosshair + gun + #11 centered)
SPLIT_STD = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=610, y0=120, x1=2290, y1=1240, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)

SEGS = [
    # Seg 0 (0.00 - 1.35s): HOOK (SPLIT 50/50) — "Come in my bubble, come in my bubble."
    dict(
        aud=[(7.20, 8.55)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[],
    ),
    # Seg 1 (1.35 - 3.25s): FULL-SCREEN FACECAM FREEZE + SLOW ZOOM — *NO CONTEXT*
    dict(
        aud=[], tail=1.90,
        v=[(8.22, 265, 615, Z_FULL_CAM, None, 265)],
        slowmo=45.0, nocaps=True,
        float=False, zoom=0.07,
        fx=[
            dict(kind='whiteflash', at=0.0, dur=0.14),
            dict(kind='action', at=0.08, dur=1.80, text='*NO CONTEXT*',
                 preset='deagzzz_checking_orange_type', size=72, y=1260),
        ],
    ),
    # Seg 2 (3.25 - 6.27s): SPLIT 50/50 — "I'm getting shot. Come in my bubble. Nice, I have one more bubble."
    dict(
        aud=[(8.70, 11.72)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[
            dict(kind='flash', at=1.12, dur=0.28, color=Y, intensity=0.26),
            dict(kind='count', at=1.10, dur=1.90, x=835, y=385, size=62,
                 items=[[0.0, 'SUS #1', 'deagzzz_money_lime']]),
        ],
    ),
    # Seg 3 (6.27 - 8.37s): UNIQUE MOMENT — FULL-SCREEN GAMEPLAY SPOTLIGHT FREEZE on actual Shield Bubble (3.40s)
    dict(
        aud=[], tail=2.10,
        v=[(3.40, 1780, 720, Z_FULL_GAME, None, 1780)],
        slowmo=45.0, nocaps=True,
        float=False, zoom=0.03,
        fx=[
            dict(kind='whiteflash', at=0.0, dur=0.15),
            dict(kind='spotlight', at=0.04, dur=2.04, x=460, y=620, rx=385, ry=195, dim=0.56, feather=18),
            dict(kind='circle', at=0.08, dur=2.00, okeys=[[0.0, 460, 620], [2.00, 460, 620]], rx=345, ry=175, color=C),
            dict(kind='arrow', at=0.14, dur=1.94, x=520, y=935, size=215, rot=-95, color='#ee1b24'),
            dict(kind='action', at=0.16, dur=1.92, text='*HE MEANT THIS*',
                 preset='deagzzz_money_lime', size=68, y=1145),
        ],
    ),
    # Seg 4 (8.37 - 10.55s): SPLIT 50/50 — "Inside, inside. He's inside, come here. Inside, inside."
    dict(
        aud=[(15.00, 17.18)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[
            dict(kind='count', at=0.08, dur=2.08, x=835, y=385, size=62,
                 items=[
                     [0.00, 'SUS #2', 'deagzzz_pink_italic'],
                     [0.46, 'SUS #3', 'deagzzz_cyan_italic'],
                     [1.34, 'SUS #4', 'deagzzz_yellow_shine'],
                 ]),
            dict(kind='flash', at=1.42, dur=0.25, color=PK, intensity=0.24),
        ],
    ),
    # Seg 5 (10.55 - 11.70s): SPLIT 50/50 — "On top, on top."
    dict(
        aud=[(26.15, 27.30)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[
            dict(kind='flash', at=0.09, dur=0.25, color=Y, intensity=0.24),
            dict(kind='count', at=0.09, dur=1.04, x=835, y=385, size=62,
                 items=[[0.0, 'SUS #5', 'deagzzz_money_lime']]),
        ],
    ),
    # Seg 6 (11.70 - 13.40s): SPLIT 50/50 — "On top, on top!" (throws hands up, #11)
    dict(
        aud=[(29.08, 30.78)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[
            dict(kind='count', at=0.08, dur=1.60, x=835, y=385, size=62,
                 items=[[0.0, 'SUS #6', 'deagzzz_aura_crimson_bevel']]),
        ],
    ),
    # Seg 7 (13.40 - 16.20s): FULL-SCREEN FACECAM deagend ending (hands behind head grinning sheepishly, measured nose cx=152)
    dict(
        aud=[], tail=2.80,
        v=[(31.12, 152, 615, Z_FULL_CAM, None, 152)],
        slowmo=5.2, nocaps=True,
        fx=[
            dict(kind='deagend', at=0.0, dur=2.80),
            dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.20, mode='deagend'),
            dict(kind='deagend_text', at=0.0, dur=2.80,
                 src='xs/emoji/mending-heart_2764-fe0f-200d-1fa79.png',
                 text='*HE MEANT THE GAME*',
                 preset='deagzzz_ending_gold_sweep', size=64, y=950, echo=True),
        ],
    ),
]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.13, freq=4.37, mag=0.75),
]

# 100% deagzzz_* styles cycling cleanly across every callout beat
CAP_OVERRIDES = [
    dict(t0=0.00, t1=0.68, preset='deagzzz_yellow_shine', track=False),           # "COME IN MY BUBBLE"
    dict(t0=0.68, t1=1.35, preset='deagzzz_red_stroke_lime', track=False),        # "COME IN MY BUBBLE"
    dict(t0=3.25, t1=4.20, preset='deagzzz_white_yellow_accent', track=False),    # "I'M GETTING SHOT"
    dict(t0=4.20, t1=5.30, preset='deagzzz_pink_italic', track=False),            # "COME IN MY BUBBLE"
    dict(t0=5.30, t1=6.27, preset='deagzzz_cyan_italic', track=False),            # "NICE, I HAVE ONE MORE BUBBLE"
    dict(t0=8.37, t1=8.90, preset='deagzzz_yellow_shine', track=False),           # "INSIDE, INSIDE"
    dict(t0=8.90, t1=9.70, preset='deagzzz_pink_italic', track=False),            # "HE'S INSIDE, COME HERE"
    dict(t0=9.70, t1=10.55, preset='deagzzz_red_stroke_lime', track=False),       # "INSIDE, INSIDE"
    dict(t0=10.55, t1=11.70, preset='deagzzz_cyan_italic', track=False),          # "ON TOP, ON TOP"
    dict(t0=11.70, t1=13.40, preset='deagzzz_yellow_shine', track=False),         # "ON TOP, ON TOP!"
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=MI + 'vine_boom.mp3', seg=1, off=0.00, len=0.95, vol=0.40),
    dict(src=VP + 'among_us_sus.mp3', seg=1, off=0.10, ss=0.02, len=1.70, vol=0.30),
    dict(src=MI + 'typing_se.mp3', seg=1, off=0.08, len=0.95, vol=0.22),
    dict(src=VP + 'minecraft_hit_sfx.mp3', seg=2, off=1.10, ss=0.12, len=0.45, vol=0.32),
    dict(src=MI + 'camera_shutter.mp3', seg=3, off=0.00, len=0.46, vol=0.38),
    dict(src=MI + 'pop_bubble.mp3', seg=3, off=0.12, len=0.35, vol=0.30),
    dict(src=MI + 'typing_se.mp3', seg=3, off=0.16, len=0.90, vol=0.22),
    dict(src=VP + 'minecraft_hit_sfx.mp3', seg=4, off=0.08, ss=0.12, len=0.40, vol=0.28),
    dict(src=VP + 'minecraft_hit_sfx.mp3', seg=4, off=0.54, ss=0.12, len=0.40, vol=0.28),
    dict(src=VP + 'minecraft_hit_sfx.mp3', seg=4, off=1.42, ss=0.12, len=0.40, vol=0.30),
    dict(src=MI + 'vine_boom.mp3', seg=5, off=0.09, len=0.80, vol=0.34),
    dict(src=VP + 'rizz.mp3', seg=6, off=0.75, ss=0.09, len=0.90, vol=0.28),
    dict(src=MI + 'camera_flash.mp3', seg=7, off=0.00, len=0.50, vol=0.30),
]
AUTO_FX = False
AUTO_SFX = False
