"""TJR Miami vlog -> tjr12 (NEON TASK 18 Part 2):
"My Goal Is To Change This Kid's Life" — purple-lit arena interview with Tim smiling behind TJR,
edited warmly to "blue" by yung kai (slowed + reverb).

Chorus sync:
  - Seg 0 (0.00-2.20s): Interviewer asks "What is your subathon about? What's your goal, what you working towards?"
  - Seg 1 (2.20-6.97s): TJR setup "Yeah, so I'm not really a full-time streamer... make money in other ways."
  - Seg 2 (6.97-11.51s): TJR turns & points at Tim at src 1378.50s (timeline t=8.38s) -> EXACT 58.20s Chorus 1 drop!
  - Seg 3 (11.51-16.20s): "Hopefully change his life for the better and help him turn profitable. So that's how it's been going."
  - Seg 4 (16.20-17.50s): Interviewer "That's what's up, bro. I appreciate you." over dreamy purple-lights TJR+Tim shot (1397.6-1398.9s).
  - Seg 5 (17.50-20.30s): deagend ending on slow-mo TJR+Tim smiling (1399.0-1399.6s) synced to Chorus 1 bar 5 swell (67.3s)!
"""
NAME = 'tjr12'
SRC = 'footage/miami/miami1080.mp4'
SRC_STATIC = 'xs/tjr12_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False            # explicit YuNet-measured cx keyframes per shot (zero drift / cut heads)
GRADE = 'clearnn'              # Neon Task 14 fast neural CLEAR CC
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'label + snapshot: glowing green TIM tag tracks Tim as TJR points back, then white-flash snapshot freezes smiling Tim with a glowing green ring on the blue chorus swell'

STEMS = [('footage/miami/tjr12_stem.wav', 1364.0, 38.0)]
WORDS = [('footage/miami/tjr12.words.json', 0.0)]
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}                    # 100% deagzzz_* JSON text style palettes
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = [
    'SUBATHON', "WHAT'S YOUR", 'WHAT YOU', "I'M NOT", 'A FULL-TIME',
    'YOU KNOW', 'SO I MAKE', 'IN OTHER', 'SO THE GOAL', 'TO HELP',
    'RIGHT BEHIND', 'CHANGE HIS', 'AND HELP', 'MAKE A WHOLE',
    'HOPEFULLY', 'FOR THE', 'TURN PROFITABLE', "SO THAT'S",
    "THAT'S WHAT'S", 'I APPRECIATE',
]

CAP_Y = 1040                   # near middle (user: subs in the middle, slightly lower OK)
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=66)
CAP_TRACK = False
CAP_TRACK_GAP = 42
CAP_TRACK_RANGE = (440, 1480)

# ONE song for the whole video: public/music/blue-yung-kai.mp3 (slowed + reverb, 258.43s)
# Chorus 1 drop ("I'll imagine we fell in love...") is at 58.20s (after 57.30-58.20s silence breath).
# TJR turns & points back at Tim at src 1378.50s -> timeline t = 2.20 + 4.77 + 1.41 = 8.38s.
# start = 58.20 - 8.38 = 49.82s -> 57.3-58.2s breath lands on "help this kid...", 58.2s chorus hits RIGHT on the point!
MUSIC = dict(
    src='public/music/blue-yung-kai.mp3',
    start=40.88,               # 'I'd' (chorus, 58.28s) lands on the ending's first frame (seg 5 = 17.40s); 57.3-58.2 silence = breath right before
    rate=1.0,
    rel_db=-3.5,
    fade_out=0.55,
    boost=dict(seg=5, off=0.0, db=1.5, bass_db=1.0),
)
DUCK = False                   # user: BGM must be heard the whole video
SFX_NORM = True

G, Y, C = '#24FF18', '#FFFF24', '#29FFFD'
Z_FULL = 0.75                  # full-bleed 3:4 (1080*1.3333=1440px, vw=810px, ZERO blur borders)
Z_SOLO = 0.76                  # full-bleed 3:4 medium close-up (vw=800px)
TOPY = 365                     # upper safe band inside 3:4 (240..1680), cleanly above heads
ENTER = [None]                 # zero default clip-entry blur/yellow/bw flashes (100% sharp cuts!)

# YuNet-measured camera cx keyframes (verified on miami1080.mp4 1369.5-1401.0s):
# Seg 0 (1369.72-1371.92, 2.20s): Full-bleed 2-shot — TJR (cx 694->617) + Interviewer (cx 1125->1072), zero left-edge face clip!
K_SEG0 = [[0.00, 785], [1.10, 765], [2.20, 755]]
# Seg 1 (1372.32-1377.09, 4.77s): Solo hero TJR — TJR cx 716->812->865->846->871->890 (mic off-screen right)
K_SEG1 = [[0.00, 725], [0.70, 775], [1.45, 810], [2.65, 825], [3.70, 835], [4.77, 838]]
# Seg 2 (1377.09-1381.63, 4.54s): Smooth 2-shot pan to Tim (cx 322->475->610->517) + TJR (cx 857->916->916->848), mic 100% off-screen right
K_SEG2 = [[0.00, 838], [0.85, 790], [1.41, 705], [1.95, 695], [2.50, 705], [2.95, 695], [3.60, 715], [4.54, 725]]
# Seg 3 (1381.63-1386.32, 4.69s): Full-bleed 2-shot keeping Tim (cx 428->568->629->510) + TJR (cx 791->864->892->850), mic off-screen right
K_SEG3 = [[0.00, 725], [1.20, 730], [2.40, 745], [3.50, 755], [4.69, 735]]
# Seg 4 (1389.10-1390.30, 1.20s): Razor-sharp dap-up handshake (sharp=45-58) — TJR (cx~780) + Interviewer (cx~1180) + Tim behind
K_SEG4 = [[0.00, 780], [0.60, 830], [1.20, 835]]

SEGS = [
    # Seg 0 (0.00 - 2.20s): Instant hook — Interviewer 2-shot "What is your subathon about? What's your goal, what you working towards?"
    dict(
        aud=[(1369.72, 1371.92)], nosnap=True,
        v=[('sync', K_SEG0, 420, Z_FULL, None)],
        float=False, zoom=0.0,
        fx=[],
    ),
    # Seg 1 (2.20 - 6.97s): TJR humble setup — "Yeah, so I'm not really a full-time streamer, you know, so I make money in other ways."
    dict(
        aud=[(1372.32, 1377.09)], nosnap=True,
        v=[('sync', K_SEG1, 400, Z_SOLO, None)],
        float=False, zoom=0.025,
        fx=[],
    ),
    # Seg 2 (6.97 - 11.51s): CHORUS 1 DROP (58.20s @ t=8.38s / at=1.41s) + UNIQUE MOMENT (TIM ▼ tag + green-ring snapshot!)
    dict(
        aud=[(1377.09, 1381.63)], nosnap=True,
        v=[('sync', K_SEG2, 420, Z_FULL, None)],
        float=False, zoom=0.0,
        fx=[
            # Soft warm glow as "blue" chorus blooms right when TJR turns & points at Tim
            dict(kind='lightleak', at=1.40, dur=0.45, color='#ff9ce6', intensity=0.28),
            # UNIQUE PART 1: Tracked glowing green name tag ▼ "TIM" pinned right above Tim's head (YuNet measured)
            dict(kind='label', at=1.35, dur=1.65, text='TIM', color=G, size=50, italic=True, minY=430,
                 keys=[[0.00, 322, 310], [0.56, 475, 340], [1.06, 610, 330], [1.65, 520, 370]]),
            # UNIQUE PART 2: White-flash snapshot of Tim's unobstructed warm smile next to TJR (1380.00s) with glowing green ring!
            # At Z_FULL=0.75 (s=1.3333, top=240), snap_cx=695, Tim face=(517, 543) -> out=(303, 964), r=165; mic 100% off-screen
            dict(kind='snapshot', at=2.92, dur=1.22, snap_t=1380.00, snap_cx=695, snap_zoom=1.0, rot=-1.2,
                 rings=[[303, 964, 165, G, 0.14]]),
        ],
    ),
    # Seg 3 (11.51 - 16.20s): Heartfelt resolution — "Hopefully change his life for the better and help him turn profitable..."
    dict(
        aud=[(1381.63, 1386.32)], nosnap=True,
        v=[('sync', K_SEG3, 420, Z_FULL, None)],
        float=False, zoom=0.0,
        fx=[],
    ),
    # Seg 4 (16.20 - 17.40s): Interviewer "That's what's up, bro. I appreciate you." over razor-sharp dap-up handshake (1389.10-1390.30s, sharp=45-58)
    dict(
        aud=[(1386.38, 1387.58)], nosnap=True,
        v=[(1389.10, K_SEG4, 380, Z_FULL, None)],
        float=False, zoom=0.0,
        fx=[],
    ),
    # Seg 5 (17.40 - 20.20s): Heartfelt deagend ending on RAZOR-SHARP TJR beaming + Tim smiling behind him (1394.80-1395.35s, sharp=81-86!)
    dict(
        aud=[], tail=2.80,
        v=[(1394.80, 665, 380, Z_FULL, None, 665)],
        slowmo=5.2, nocaps=True,
        fx=[
            dict(kind='deagend', at=0.0, dur=2.80),
            dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.22, mode='deagend'),
            dict(kind='deagend_text', at=0.0, dur=2.80,
                 src='xs/emoji/mending-heart_2764-fe0f-200d-1fa79.png',
                 text='*REALEST FRIEND*',
                 preset='deagzzz_ending_gold_sweep', size=72, y=950, echo=True),
        ],
    ),
]

# Full-length Speed Edits black flash (softer opacity 0.12 for warm "blue" feel), ZERO white bars
GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.12, freq=4.37, mag=0.75),
]

# 100% new deagzzz_* styles — warm, soft rotation matching "blue" emotional beats
CAP_OVERRIDES = [
    dict(t0=0.00, t1=1.08, preset='deagzzz_cyan_italic', track=False),             # "WHAT IS YOUR SUBATHON ABOUT?"
    dict(t0=1.08, t1=2.20, preset='deagzzz_yellow_shine', track=False),            # "WHAT'S YOUR GOAL, WHAT YOU WORKING TOWARDS?"
    dict(t0=2.20, t1=5.25, preset='deagzzz_white_yellow_accent', track=False),     # "YEAH, SO I'M NOT REALLY A FULL-TIME STREAMER"
    dict(t0=5.25, t1=6.97, preset='deagzzz_pink_italic', track=False),             # "SO I MAKE MONEY IN OTHER WAYS."
    dict(t0=6.97, t1=8.35, preset='deagzzz_white_yellow_accent', track=False),     # "SO THE GOAL IS TO HELP THIS KID"
    dict(t0=8.35, t1=9.60, preset='deagzzz_yellow_shine', track=False),            # "RIGHT BEHIND ME, YOU KNOW,"
    dict(t0=9.60, t1=11.51, preset='deagzzz_red_stroke_lime', track=False),        # "CHANGE HIS LIFE / MAKE A WHOLE LOT OF MONEY"
    dict(t0=11.51, t1=13.70, preset='deagzzz_white_yellow_accent', track=False),   # "HOPEFULLY CHANGE HIS LIFE FOR THE BETTER"
    dict(t0=13.70, t1=14.95, preset='deagzzz_yellow_shine', track=False),          # "AND HELP HIM TURN PROFITABLE."
    dict(t0=14.95, t1=16.20, preset='deagzzz_cyan_italic', track=False),           # "SO THAT'S HOW IT'S BEEN GOING."
    dict(t0=16.20, t1=17.50, preset='deagzzz_pink_italic', track=False),           # "THAT'S WHAT'S UP, BRO. I APPRECIATE YOU."
]

# Soft, minimal purposeful SFX (warm & emotional — far fewer than tjr11)
MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src=MI + 'pop_bubble.mp3', seg=2, off=1.35, len=0.35, vol=0.24),          # TIM ▼ tag pops in
    dict(src=MI + 'camera_shutter.mp3', seg=2, off=2.92, len=0.45, vol=0.34),      # snapshot freeze of Tim smiling
    dict(src=MI + 'camera_flash.mp3', seg=5, off=0.00, len=0.45, vol=0.26),        # heartfelt deagend ending
]
AUTO_FX = False
AUTO_SFX = False
