"""DeagzGaming SUSSY MEME edit -> gm2 (NEON TASK 22, v3):
"F*ck Me In The Ass, Please!" (Caedrel) — REAL sussy meme edit in DeagzGaming
(50/50 split screen + full-screen crash-zoom freezes, GRADE='null', 100% deagzzz_* styles).

Music: Monkeys_Spinning_Monkeys.mp3 across body (with brief record-scratch stop on Seg 1)
       -> drops straight into Curb_Credits.mp3 (0.65s beat 1) on ending frame 0!

Timeline (11.17 s):
  - Seg 0 (0.00-1.42s): HOOK (SPLIT 50/50) — Top text "WHAT DID BRO SAY 💀" from frame 0 + "F*ck me in the ass, please!"
  - Seg 1 (1.42-3.42s): UNIQUE MOMENT — Record-scratch stop -> B&W freeze on Caedrel's yelling face -> "WHAT THE F--BOOM" (wtf_boom + vine boom) + HARD CRASH ZOOM + 🤨 / 😳 pops + *WAIT A SECOND*
  - Seg 2 (3.42-4.22s): INSTANT KARMA WALL FACEPLANT (SPLIT 50/50) — flies headfirst into wall -> exact SMACK with bonk.mp3 + shake + 💀 + *INSTANT KARMA*
  - Seg 3 (4.22-5.22s): SPLIT 50/50 B&W WALL-SPLAT FREEZE — bottom wall splat frozen in B&W while facecam zooms in on top
  - Seg 4 (5.22-6.12s): FULL-SCREEN FACECAM — silent head-down shame + uh_oh + 👀 + *ZERO EYE CONTACT*
  - Seg 5 (6.12-8.17s): SPLIT 50/50 — crawling on all fours "I'm down in the vault!" -> "Is that you?"
  - Seg 6 (8.17-11.17s): SPLIT 50/50 FREEZE ENDING — Curb_Credits.mp3 drop on frame 0 + BIG 🤣 emoji + *CHAT HEARD EVERYTHING*
"""
NAME = 'gm2'
SRC = 'footage/gaming/faceplant.mp4'
SRC_STATIC = 'xs/gm2_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: NO colour grade (user rule); 'null' = pass-through filter
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'record-scratch B&W freeze + wtf_boom crash zoom + instant-karma bonk replay: cuts music dead on "PLEASE!" with a record-scratch screech, freezes Caedrel yelling in B&W, slams a hard crash zoom + 🤨/😳 pops on the wtf_boom drop, then replays the exact wall faceplant with a cartoon bonk as instant karma'

STEMS = [('footage/gaming/faceplant_stem.wav', 0.0, 11.46)]
WORDS = [('footage/gaming/faceplant.words.json', 0.0)]
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}                    # 100% deagzzz_* JSON text styles
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = [
    'F*CK ME', 'IN THE', "I'M DOWN", 'IS THAT',
]

CAP_Y = 930                    # centered right across the 50/50 white divider seam (y=960)
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False

# Meme music: Monkeys_Spinning_Monkeys.mp3 across body (brief record-scratch stop at Seg 1 0.00-0.28s)
# -> drops straight into Curb_Credits.mp3 (0.65s beat 1) on Seg 6 frame 0!
MUSIC = dict(
    src='public/music/Monkeys_Spinning_Monkeys.mp3',
    start=0.0,
    rate=1.0,
    rel_db=-3.5,
    fade_out=0.35,
    mutes=[(1, 0.0, 0.28)],    # crisp record-scratch silence stop on Seg 1 entry
    end=dict(
        src='public/music/Curb_Credits.mp3',
        seg=6,
        off=0.0,
        start=0.65,            # exact beat 1 of Curb_Credits (0.00-0.64s is leading silence)
        rel_db=-1.5,           # +2.0 dB punchy drop on ending frame 0
        fade_out=0.30,
    ),
)
DUCK = False
SFX_NORM = True

Y, C, R = '#FFFF24', '#29FFFD', '#FF1F1F'
Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74              # full-bleed 3:4 facecam strictly inside measured box [0..602]x[414..819]
ENTER = [None]                 # sharp cuts, zero blur flashes

# Measured pixel crop boxes from faceplant.mp4 (2560x1440):
# Facecam box = [0..602] x [414..819] -> inset [2..594] x [416..812] (592x396 = 3:2)
# Wall-slam gameplay box = [610..2350] x [40..1200] (1740x1160 = 3:2, zero facecam duplicate, purple head + wall sparks)
# Crawling gameplay box = [610..2350] x [280..1440] (1740x1160 = 3:2, crawling cat centered in vault)
SPLIT_SLAM = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=610, y0=40, x1=2350, y1=1200, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)
SPLIT_FREEZE_KARMA = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.06, push=0.16, bw=False),
    bot=dict(x0=610, y0=40, x1=2350, y1=1200, zoom=1.02, push=0.02, bw=True),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)
SPLIT_CRAWL = dict(
    top=dict(x0=2, y0=416, x1=594, y1=812, zoom=1.0, push=0.03),
    bot=dict(x0=610, y0=280, x1=2350, y1=1440, zoom=1.0, push=0.02),
    ratio=0.50,
    bar=10,
    barColor='#ffffff',
)

E = 'xs/emoji/'

SEGS = [
    # Seg 0 (0.00 - 1.42s): HOOK (SPLIT 50/50) — Top text "WHAT DID BRO SAY 💀" from frame 0 + "F*ck me in the ass, please!"
    dict(
        aud=[(2.90, 4.32)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_SLAM, float=False, zoom=0.0,
        fx=[
            dict(kind='title', at=0.0, dur=1.42, text='WHAT DID BRO SAY',
                 src=E + '1f480.png', preset='deagzzz_yellow_shine', size=52, y=264),
        ],
    ),
    # Seg 1 (1.42 - 3.42s): UNIQUE MOMENT — Record-scratch stop -> B&W freeze on Caedrel yelling -> wtf_boom + HARD CRASH ZOOM + 🤨/😳
    dict(
        aud=[], tail=2.00,
        v=[(4.10, 265, 615, Z_FULL_CAM, None, 265)],
        slowmo=60.0, bw=True, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='glitch', at=0.00, dur=0.16),
            dict(kind='emoji', at=0.26, dur=1.72, src=E + '1f928.png', size=215, x=855, y=640,
                 glowColor='rgba(255,220,90,0.85)', noCamFx=True),
            dict(kind='crashzoom', at=0.90, dur=1.10, fromScale=1.0, toScale=1.38, intensity=1.1),
            dict(kind='meme_shake', at=0.90, dur=0.48, intensity=1.45),
            dict(kind='flash', at=0.90, dur=0.22, color=R, intensity=0.34, noCamFx=True),
            dict(kind='emoji', at=0.90, dur=1.08, src=E + '1f633.png', size=215, x=195, y=640,
                 glowColor='rgba(255,70,70,0.85)', noCamFx=True),
            dict(kind='action', at=0.90, dur=1.08, text='*WAIT A SECOND*',
                 preset='deagzzz_aura_crimson_bevel', size=72, y=1285),
        ],
    ),
    # Seg 2 (3.42 - 4.22s): CONSEQUENCE (SPLIT 50/50) — flies headfirst into wall -> exact SMACK at 0.35s (4.10s) with BONK!
    dict(
        aud=[], tail=0.80,
        v=[(3.75, 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_SLAM, nocaps=True, float=False, zoom=0.0,
        fx=[
            dict(kind='meme_shake', at=0.34, dur=0.38, intensity=1.40),
            dict(kind='flash', at=0.34, dur=0.20, color=Y, intensity=0.32, noCamFx=True),
            dict(kind='emoji', at=0.34, dur=0.46, src=E + '1f480.png', size=185, x=880, y=725,
                 glowColor='rgba(255,235,90,0.85)', noCamFx=True),
            dict(kind='action', at=0.34, dur=0.46, text='*INSTANT KARMA*',
                 preset='deagzzz_red_stroke_lime', size=68, y=920),
        ],
    ),
    # Seg 3 (4.22 - 5.22s): SPLIT 50/50 B&W WALL-SPLAT FREEZE — bottom wall splat frozen in B&W while facecam pushes in on top
    dict(
        aud=[], tail=1.00,
        v=[(4.10, 1280, 720, Z_FULL_GAME, None, 1280)],
        split=SPLIT_FREEZE_KARMA, slowmo=60.0, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='action', at=0.00, dur=0.98, text='*INSTANT KARMA*',
                 preset='deagzzz_red_stroke_lime', size=68, y=920),
        ],
    ),
    # Seg 4 (5.22 - 6.12s): FULL-SCREEN FACECAM — silent head-down shame + uh_oh + 👀
    dict(
        aud=[(5.10, 6.00)], nosnap=True,
        v=[('sync', 265, 615, Z_FULL_CAM, None)],
        nocaps=True, float=False, zoom=0.08,
        fx=[
            dict(kind='emoji', at=0.08, dur=0.80, src=E + '1f440.png', size=195, x=865, y=645,
                 glowColor='rgba(255,235,90,0.75)', noCamFx=True),
            dict(kind='action', at=0.06, dur=0.82, text='*ZERO EYE CONTACT*',
                 preset='deagzzz_checking_orange_type', size=64, y=1285),
        ],
    ),
    # Seg 5 (6.12 - 8.17s): SPLIT 50/50 — crawling on all fours "I'm down in the vault!" -> "Is that you?"
    dict(
        aud=[(7.25, 8.25), (9.15, 10.20)], nosnap=True,
        v=[('sync', 1280, 720, Z_FULL_GAME, None)],
        split=SPLIT_CRAWL, float=False, zoom=0.0,
        fx=[],
    ),
    # Seg 6 (8.17 - 11.17s): SPLIT 50/50 FREEZE ENDING — Curb_Credits drop on frame 0 + BIG 🤣 + *CHAT HEARD EVERYTHING*
    dict(
        aud=[], tail=3.00,
        v=[(4.10, 1280, 720, Z_FULL_GAME, None, 1280)],
        split=SPLIT_SLAM, slowmo=60.0, nocaps=True,
        float=False, zoom=0.0,
        fx=[
            dict(kind='deagend', at=0.0, dur=3.00, mode='meme'),
            dict(kind='deagend_text', at=0.0, dur=3.00, mode='meme',
                 src=E + '1f923.png', emojiSize=250,
                 text='*CHAT HEARD EVERYTHING*',
                 preset='deagzzz_yellow_shine', size=58, y=960, echo=True),
        ],
    ),
]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
]

# 100% deagzzz_* styles cycling cleanly across every spoken beat
CAP_OVERRIDES = [
    dict(t0=0.00, t1=0.82, preset='deagzzz_red_stroke_lime', track=False),        # "F*CK ME"
    dict(t0=0.82, t1=1.42, preset='deagzzz_yellow_shine', track=False),           # "IN THE ASS, PLEASE!"
    dict(t0=6.12, t1=7.20, preset='deagzzz_cyan_italic', track=False),            # "I'M DOWN IN THE VAULT!"
    dict(t0=7.20, t1=8.17, preset='deagzzz_pink_italic', track=False),            # "IS THAT YOU?"
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
# SFX ONLY on gags (reasons): record-scratch stop, wtf_boom + vine boom, instant-karma bonk, silent shame uh_oh
SFX = [
    dict(src=VP + 'cartoon_tire_screech.mp3', seg=1, off=0.00, ss=0.14, len=0.28, vol=0.46),
    dict(src=VP + 'wtf_boom.mp3', seg=1, off=0.26, ss=1.40, len=1.65, vol=0.48),
    dict(src=MI + 'vine_boom.mp3', seg=1, off=0.88, ss=0.06, len=1.00, vol=0.46),
    dict(src=VP + 'bonk.mp3', seg=2, off=0.33, ss=0.10, len=0.45, vol=0.62),
    dict(src=VP + 'uh_oh.mp3', seg=4, off=0.06, ss=0.50, len=0.85, vol=0.42),
]
AUTO_FX = False
AUTO_SFX = False
