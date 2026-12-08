"""DeagzGaming SUSSY MEME edit -> gm1 (NEON TASK 22, v3):
"Come In My Bubble" -> "CUM IN MY BUBBLE" — REAL sussy meme edit in DeagzGaming
(50/50 split screen + full-screen crash-zoom freezes, GRADE='null', 100% deagzzz_* styles).

Music: Sneaky_Snitch.mp3 across body -> drops straight into Curb_Credits.mp3 (0.65s beat 1) on ending frame 0!

Timeline (14.40 s):
  - Seg 0 (0.00-1.25s): HOOK (SPLIT 50/50) — Top text "WHAT DID BRO JUST SAY 💀" from frame 0 + "Come in my bubble, come in my bubble."
  - Seg 1 (1.25-3.15s): UNIQUE MOMENT — FULL-SCREEN FACECAM FREEZE + CRASH ZOOM + "COME -> CUM" red shaking glitch swap + vine boom + 🤨 pop
  - Seg 2 (3.15-5.05s): ESCALATION #2 (SPLIT 50/50) — "I'm getting shot. Come in my bubble." -> louder "COME -> CUM" swap + 💦/🫧 pops + vine boom + among_us_sus
  - Seg 3 (5.05-5.85s): SPLIT 50/50 — "Nice, I have one more bubble." (fast comedic connector)
  - Seg 4 (5.85-7.95s): ESCALATION #3 (SPLIT 50/50) — "Inside, inside. He's inside, come here. Inside, inside." -> loudest "COME -> CUM HERE" swap + 😳/💦/👀 + vineboom_mi + ohh_my_godd_what_da_helll
  - Seg 5 (7.95-9.65s): FULL-SCREEN FACECAM B&W FREEZE + CRASH ZOOM — *BRO DID NOT STOP* + 💀/🤨 while "what da helll" rings
  - Seg 6 (9.65-11.35s): SPLIT 50/50 — "On top, on top!" (throws hands up totally oblivious) + 👀 + rizz
  - Seg 7 (11.35-14.35s): FULL-SCREEN FACECAM FREEZE ENDING — Curb_Credits.mp3 drop on frame 0 + big 😭 emoji + *HE DID NOT THINK THAT THROUGH*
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

UNIQUE = 'escalating COME->CUM subtitle glitch swap: COME IN MY BUBBLE glitches into giant shaking crimson CUM with RGB split + crash zoom on his face + 🤨/💦/🫧/😳 pops + vine boom -> among_us_sus -> ohh_my_godd_what_da_helll escalation'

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

CAP_Y = 930                    # centered right across the 50/50 white divider seam (y=960)
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

# Meme music: Sneaky_Snitch.mp3 heard across the entire body -> drops straight into Curb_Credits.mp3 (0.65s beat 1) on Seg 7 frame 0!
MUSIC = dict(
    src='public/music/Sneaky_Snitch.mp3',
    start=0.0,
    rate=1.0,
    rel_db=-3.5,
    fade_out=0.35,
    end=dict(
        src='public/music/Curb_Credits.mp3',
        seg=7,
        off=0.0,
        start=0.65,            # exact beat 1 of Curb_Credits (0.00-0.64s is leading silence)
        rel_db=-1.5,           # +2.0 dB punchy drop on ending frame 0
        fade_out=0.30,
    ),
)
DUCK = False
SFX_NORM = True

Y, C, R, PK = '#FFFF24', '#29FFFD', '#FF1F1F', '#FF28C8'
Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74              # full-bleed 3:4 facecam strictly inside measured box [0..602]x[414..819]
ENTER = [None]                 # sharp cuts, zero blur flashes

# Measured pixel crop boxes from bubble.mp4 (2560x1440):
# Facecam box = [0..602] x [414..819] -> inset [2..594] x [416..812] (592x396 = 3:2)
# Gameplay box = [610..2290] x [120..1240] (1680x1120 = 3:2, zero facecam duplicate)
SPLIT_STD = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=610, y0=120, x1=2290, y1=1240, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)
SPLIT_PUNCH = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.06, push=0.14),
    bot=dict(x0=610, y0=120, x1=2290, y1=1240, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)

E = 'xs/emoji/'

SEGS = [
    # Seg 0 (0.00 - 1.25s): HOOK (SPLIT 50/50) — Top text "WHAT DID BRO JUST SAY 💀" + immediate "Come in my bubble, come in my bubble."
    dict(
        aud=[(7.28, 8.53)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[
            dict(kind='title', at=0.0, dur=1.25, text='WHAT DID BRO JUST SAY',
                 src=E + '1f480.png', preset='deagzzz_yellow_shine', size=48, y=264),
        ],
    ),
    # Seg 1 (1.25 - 3.15s): UNIQUE MOMENT — FULL-SCREEN FACECAM FREEZE + CRASH ZOOM + "COME -> CUM" glitch swap + vine boom + 🤨 pop
    dict(
        aud=[], tail=1.90,
        v=[(8.20, 265, 615, Z_FULL_CAM, None, 265)],
        slowmo=60.0, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='textswap', at=0.00, dur=1.88, swapAt=0.26,
                 before='COME IN MY BUBBLE', after='CUM', afterTail='IN MY BUBBLE',
                 beforePreset='deagzzz_white_yellow_accent', afterPreset='deagzzz_aura_crimson_bevel',
                 preset='deagzzz_yellow_shine', size=72, y=1260, shake=1.15),
            dict(kind='crashzoom', at=0.26, dur=1.64, fromScale=1.0, toScale=1.32, intensity=1.0),
            dict(kind='meme_shake', at=0.26, dur=0.45, intensity=1.05),
            dict(kind='glitch', at=0.22, dur=0.14),
            dict(kind='flash', at=0.26, dur=0.20, color=R, intensity=0.28, noCamFx=True),
            dict(kind='emoji', at=0.30, dur=1.58, src=E + '1f928.png', size=215, x=855, y=645,
                 glowColor='rgba(255,60,60,0.75)', noCamFx=True),
        ],
    ),
    # Seg 2 (3.15 - 5.05s): ESCALATION #2 (SPLIT 50/50) — "I'm getting shot. Come in my bubble." -> louder swap + 💦/🫧 + among_us_sus
    dict(
        aud=[(8.72, 10.62)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_PUNCH, float=False, zoom=0.0,
        fx=[
            dict(kind='textswap', at=1.06, dur=0.84, swapAt=0.20,
                 before='COME IN MY BUBBLE', after='CUM', afterTail='IN MY BUBBLE',
                 beforePreset='deagzzz_pink_italic', afterPreset='deagzzz_aura_crimson_bevel',
                 preset='deagzzz_cyan_italic', size=68, y=930, shake=1.35),
            dict(kind='meme_shake', at=1.26, dur=0.42, intensity=1.25),
            dict(kind='glitch', at=1.22, dur=0.12),
            dict(kind='flash', at=1.26, dur=0.20, color=R, intensity=0.30, noCamFx=True),
            dict(kind='emoji', at=1.26, dur=0.64, src=E + '1f4a6.png', size=175, x=175, y=735,
                 glowColor='rgba(60,210,255,0.85)', noCamFx=True),
            dict(kind='emoji', at=1.30, dur=0.60, src=E + '1fae7.png', size=175, x=905, y=735,
                 glowColor='rgba(120,235,255,0.85)', noCamFx=True),
        ],
    ),
    # Seg 3 (5.05 - 5.85s): SPLIT 50/50 — "Nice, I have one more bubble."
    dict(
        aud=[(10.88, 11.68)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[],
    ),
    # Seg 4 (5.85 - 7.95s): ESCALATION #3 (SPLIT 50/50) — "Inside, inside. He's inside, come here. Inside, inside." -> LOUDEST swap!
    dict(
        aud=[(15.02, 17.12)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_PUNCH, float=False, zoom=0.0,
        fx=[
            dict(kind='emoji', at=0.10, dur=0.65, src=E + '1f440.png', size=175, x=885, y=720,
                 glowColor='rgba(255,235,90,0.75)', noCamFx=True),
            dict(kind='textswap', at=0.72, dur=0.72, swapAt=0.18,
                 before='COME HERE', after='CUM', afterTail='HERE',
                 beforePreset='deagzzz_yellow_shine', afterPreset='deagzzz_aura_crimson_bevel',
                 preset='deagzzz_red_stroke_lime', size=72, y=930, shake=1.55),
            dict(kind='meme_shake', at=0.90, dur=0.48, intensity=1.45),
            dict(kind='glitch', at=0.86, dur=0.14),
            dict(kind='flash', at=0.90, dur=0.22, color=R, intensity=0.34, noCamFx=True),
            dict(kind='emoji', at=0.90, dur=1.18, src=E + '1f633.png', size=185, x=175, y=735,
                 glowColor='rgba(255,80,80,0.85)', noCamFx=True),
            dict(kind='emoji', at=0.94, dur=1.14, src=E + '1f4a6.png', size=185, x=905, y=735,
                 glowColor='rgba(60,210,255,0.85)', noCamFx=True),
        ],
    ),
    # Seg 5 (7.95 - 9.65s): FULL-SCREEN FACECAM B&W FREEZE + CRASH ZOOM — *BRO KEPT GOING* while "what da helll" rings!
    dict(
        aud=[], tail=1.70,
        v=[(16.50, 265, 615, Z_FULL_CAM, None, 265)],
        slowmo=60.0, bw=True, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='crashzoom', at=0.0, dur=1.70, fromScale=1.0, toScale=1.34, intensity=1.0),
            dict(kind='meme_shake', at=0.0, dur=0.38, intensity=1.15),
            dict(kind='emoji', at=0.06, dur=1.62, src=E + '1f480.png', size=195, x=195, y=625,
                 glowColor='rgba(255,255,255,0.70)', noCamFx=True),
            dict(kind='emoji', at=0.14, dur=1.54, src=E + '1f928.png', size=195, x=885, y=625,
                 glowColor='rgba(255,220,90,0.80)', noCamFx=True),
            dict(kind='action', at=0.08, dur=1.60, text='*BRO KEPT GOING*',
                 preset='deagzzz_checking_orange_type', size=68, y=1285),
        ],
    ),
    # Seg 6 (9.65 - 11.35s): SPLIT 50/50 — "On top, on top!" (throws hands up totally oblivious, #11)
    dict(
        aud=[(29.08, 30.78)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_STD, float=False, zoom=0.0,
        fx=[
            dict(kind='emoji', at=0.72, dur=0.96, src=E + '1f440.png', size=175, x=885, y=720,
                 glowColor='rgba(255,235,90,0.80)', noCamFx=True),
        ],
    ),
    # Seg 7 (11.35 - 14.35s): FULL-SCREEN FACECAM FREEZE ENDING — Curb_Credits drop on frame 0 + big 😭 + *HE DID NOT THINK THAT THROUGH*
    dict(
        aud=[], tail=3.00,
        v=[(31.90, 165, 615, Z_FULL_CAM, None, 165)],
        slowmo=60.0, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='deagend', at=0.0, dur=3.00, mode='meme'),
            dict(kind='deagend_text', at=0.0, dur=3.00, mode='meme',
                 src=E + '1f62d.png', emojiSize=225,
                 text='*HE DID NOT THINK THAT THROUGH*',
                 preset='deagzzz_yellow_shine', size=54, y=1265, echo=True),
        ],
    ),
]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
]

# 100% deagzzz_* styles cycling cleanly across spoken beats (auto-suppressed during textswap)
CAP_OVERRIDES = [
    dict(t0=0.00, t1=0.62, preset='deagzzz_white_yellow_accent', track=False),    # "COME IN MY BUBBLE"
    dict(t0=0.62, t1=1.25, preset='deagzzz_red_stroke_lime', track=False),        # "COME IN MY BUBBLE"
    dict(t0=3.15, t1=4.20, preset='deagzzz_white_yellow_accent', track=False),    # "I'M GETTING SHOT"
    dict(t0=5.05, t1=5.85, preset='deagzzz_cyan_italic', track=False),            # "NICE, I HAVE ONE MORE BUBBLE"
    dict(t0=5.85, t1=6.58, preset='deagzzz_yellow_shine', track=False),           # "INSIDE, INSIDE"
    dict(t0=7.28, t1=7.95, preset='deagzzz_red_stroke_lime', track=False),        # "INSIDE, INSIDE"
    dict(t0=9.65, t1=11.35, preset='deagzzz_yellow_shine', track=False),          # "ON TOP, ON TOP!"
]

MI = 'public/xs/sfx/mi/'
DG = 'public/xs/sfx/deagzzz/'
VP = 'public/xs/sfx/vipfx/'
# SFX ONLY on gags (reasons), escalating louder on each COME -> CUM swap!
SFX = [
    # Gag #1: COME -> CUM swap + crash zoom + 🤨
    dict(src=MI + 'vine_boom.mp3', seg=1, off=0.24, ss=0.06, len=1.05, vol=0.44),
    # Gag #2 (louder): COME -> CUM swap + 💦/🫧 + among_us_sus
    dict(src=MI + 'vine_boom.mp3', seg=2, off=1.24, ss=0.06, len=1.00, vol=0.54),
    dict(src=VP + 'among_us_sus.mp3', seg=2, off=1.34, ss=0.02, len=1.55, vol=0.38),
    # Gag #3 (loudest): COME HERE -> CUM HERE + 😳/💦 + ohh_my_godd_what_da_helll carrying into B&W freeze!
    dict(src=DG + 'vineboom_mi.mp3', seg=4, off=0.88, ss=0.06, len=1.05, vol=0.64),
    dict(src=VP + 'ohh_my_godd_what_da_helll.mp3', seg=4, off=1.18, ss=0.10, len=2.45, vol=0.44),
    # Hands-up oblivious victory beat
    dict(src=VP + 'rizz.mp3', seg=6, off=0.70, ss=0.09, len=0.95, vol=0.36),
]
AUTO_FX = False
AUTO_SFX = False
