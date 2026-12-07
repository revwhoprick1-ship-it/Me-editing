"""TJR Vegas vlog -> tjr11 v2 (NEON TASK 17):
TJR gives away free cash in Vegas (elevator -> skeptical couple -> stranger casually turns down $500).

v2 fixes after 0.25s contact-sheet review:
  1. 100% full-bleed 3:4 across EVERY clip (Z >= 0.75 everywhere, zoom=0.0 on two-shots): ZERO blur borders or fill bands.
  2. Seg 0 split into crisp 0a (TJR offering cash, centered) -> 0b (bald guy "Sure." + both hands exchanging cash): ZERO cut faces at 0.0-0.5s or 1.5-3.6s.
  3. Seg 2a/2b/2c/2d & Seg 3a/3b recentered from exact YuNet + visual preview crops at Z=0.75: ZERO cut heads at 9.0-9.25s or 14.5-15.5s.
  4. Removed motion-blur shake/flash CamFX blur (noCamFx=True on flashes, no vipfx_shake1, low-shutter poori_zoom) + sharper Seg 3d start (636.12s): ZERO soft frames at 15.25s, 21.0-21.25s, or 22.5s.
"""
NAME = 'tjr11'
SRC = 'footage/tjr/vegas1080.mp4'
SRC_STATIC = 'xs/tjr11_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False            # explicit YuNet-measured cx/cy keyframes per shot
GRADE = 'clearnn'              # Neon Task 14 fast neural CLEAR CC
GRADE_AUTO = False
ALLOW_EARLY_FX = True

STEMS = [('footage/tjr/tjr11_stem.wav', 584.0, 56.0)]
WORDS = [('footage/tjr/tjr11.words.json', 0.0)]
CENSOR = {'FUCK?': 'F*CK?', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}                    # colors come 100% from deagzzz_* JSON style palettes/slots
LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = [
    'WANT SOME', 'TO GAMBLE', 'THERE WE', "YOU'RE OUR", "WE'RE GIVING",
    'FOR PEOPLE', 'YOU GUYS', 'A COUPLE', 'NO', 'I SWEAR', "I'M SERIOUS",
    "I'M GIVING", 'THE PROFITS', 'THERE YOU', 'CONGRATULATIONS',
    "I'M GOOD", "YOU'RE SURE", 'OKAY', 'HE JUST', 'WAIT',
    'ONE', 'THAT WAS', 'YO',
]

CAP_Y = 935                    # optical center of 3:4 frame (y=240..1680 -> ~48% height)
CAP_STYLE = dict(preset='deagzzz_white_yellow_accent', size=68)
CAP_TRACK = False              # explicit per-speaker overrides below (moving text stays on ONE person)
CAP_TRACK_GAP = 42
CAP_TRACK_RANGE = (440, 1480)

# ONE background song for the WHOLE video including the ending:
# FUNK ABNORMAL (Slowed) breakdown at 81.0-82.8s -> massive +52 dB beat drop at 83.00s.
# Dialogue total = 3.67 + 3.50 + 6.92 + 9.26 = 23.35s -> start = 83.00 - 23.35 = 59.65s!
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
    start=59.65,
    rate=1.0,
    rel_db=-7.5,
    fade_out=0.45,
    boost=dict(seg=4, off=0.0, db=4.5, bass_db=2.5),
)
DUCK = True
SFX_NORM = True

G, R, Y, C = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD'
Z_FULL = 0.75                  # exact full-bleed 3:4 (1080*1.3333=1440px, vw=810px, ZERO blur borders!)
Z_SOLO = 0.76                  # full-bleed 3:4 medium close-up (vw=800px, ZERO blur borders!)
TOPY = 360                     # cleanly above heads & captions inside 3:4 frame (240..1680)
ENTER = [None]

# YuNet-measured & preview-verified camera cx keyframes (full-bleed vw=810px at Z=0.75, zoom=0.0)
# Seg 0a (585.28-588.10, 2.82s): TJR centered with outstretched cash arm (zero cut face!)
K_SEG0A = [[0.00, 1020], [0.55, 1020], [1.22, 1080], [2.22, 1180], [2.82, 1200]]
# Seg 0b (588.10-588.95, 0.85s): bald guy full face left + both hands exchanging cash center
K_SEG0B = [[0.00, 740], [0.45, 760], [0.85, 780]]
# Seg 1 (591.68-595.18, 3.50s): solo TJR face center in elevator
K_SEG1 = [[0.00, 1138], [0.50, 1108], [1.30, 1060], [2.30, 1073], [3.50, 1110]]
# Seg 2a (618.22-619.58, 1.36s): full-bleed 3-shot (TJR profile left + couple approaching right)
K_SEG2A = [[0.00, 940], [0.58, 990], [0.98, 905], [1.36, 770]]
# Seg 2b (620.68-621.60, 0.92s): full-bleed 2-shot (dad left waving "No." + TJR right extending cash)
K_SEG2B = [[0.00, 1090], [0.46, 1060], [0.92, 980]]
# Seg 2c (621.60-624.90, 3.30s): full-bleed 2-shot (TJR left + couple right taking cash)
K_SEG2C = [[0.00, 485], [0.50, 600], [1.00, 780], [1.60, 890], [2.40, 975], [3.30, 970]]
# Seg 2d (624.92-626.26, 1.34s): full-bleed 2-shot (smiling dad holding cash left + TJR gesturing right, zero right-edge clip!)
K_SEG2D = [[0.00, 1210], [0.55, 1235], [1.05, 1255], [1.34, 1265]]
# Seg 3a (627.64-629.08, 1.44s): full-bleed 2-shot (TJR full head left with >120px margin + passerby waving right)
K_SEG3A = [[0.00, 960], [0.60, 990], [0.95, 1020], [1.18, 1060], [1.44, 960]]
# Seg 3b (629.38-630.95, 1.57s): full-bleed 2-shot (TJR smiling left + stranger walking straight past behind)
K_SEG3B = [[0.00, 560], [0.60, 700], [1.15, 920], [1.57, 940]]
# Seg 3c (630.65-635.68, 5.03s): solo TJR counting & fanning $500 bills
K_SEG3C = [[0.00, 760], [0.60, 880], [1.40, 838], [2.40, 900], [3.00, 945], [3.50, 855], [4.10, 1010], [4.50, 1085], [5.03, 1020]]
# Seg 3d (636.12-637.34, 1.22s): solo TJR close-up "Yo, what?!"
K_SEG3D = [[0.00, 855], [0.30, 770], [0.70, 1010], [1.22, 980]]

SEGS = [
    # Seg 0 (0.00 - 3.67s): Elevator hook — 0a TJR offering cash -> 0b bald guy "Sure." + handoff (full-bleed Z=0.75!)
    dict(
        aud=[(585.28, 588.95)], nosnap=True,
        v=[
            ('sync', K_SEG0A, 460, Z_FULL, 2.82),
            ('sync', K_SEG0B, 460, Z_FULL, None),
        ],
        float=False, zoom=0.0,
        fx=[
            dict(kind='flash', at=1.26, dur=0.26, color=Y, intensity=0.32, noCamFx=True),
            dict(kind='wash', at=2.82, dur=0.34, color=G, intensity=0.42),
            dict(kind='action', at=2.60, dur=2.40, text='*GIVES HIM CASH*',
                 preset='deagzzz_money_lime', size=58, y=TOPY),
        ],
    ),
    # Seg 1 (3.67 - 7.17s): Elevator SOLO TJR — "There we go. You're our first victim. We're giving out money for people to gamble with."
    dict(
        aud=[(591.68, 595.18)], nosnap=True,
        v=[('sync', K_SEG1, 395, Z_SOLO, None)],
        float=False,
        fx=[
            dict(kind='poori_zoom', at=0.04, dur=0.28, fromScale=1.0, toScale=1.05, mode='snap', intensity=0.08),
            dict(kind='flash', at=1.20, dur=0.26, color=Y, intensity=0.34, noCamFx=True),
        ],
    ),
    # Seg 2 (7.17 - 14.09s): Couple full-bleed two-shots / three-shots (Z=0.75 everywhere, ZERO blur borders!)
    dict(
        aud=[(618.14, 619.50), (620.68, 625.02), (625.96, 627.18)], nosnap=True,
        v=[
            (618.22, K_SEG2A, 480, Z_FULL, 1.36),      # 2a: full-bleed 3-shot (TJR + couple approaching)
            ('sync', K_SEG2B, 460, Z_FULL, 0.92),      # 2b: full-bleed 2-shot ("No." + TJR holding bills)
            ('sync', K_SEG2C, 420, Z_FULL, 3.30),      # 2c: full-bleed 2-shot (TJR + couple taking cash!)
            (624.92, K_SEG2D, 450, Z_FULL, None),      # 2d: sharp full-bleed 2-shot (624.92..626.26, zero pan blur!)
        ],
        float=False, zoom=0.0,
        fx=[
            dict(kind='wash', at=1.42, dur=0.32, color=R, intensity=0.42),
            dict(kind='poori_zoom', at=1.42, dur=0.28, fromScale=1.0, toScale=1.05, mode='snap', intensity=0.08),
            dict(kind='wash', at=5.58, dur=0.32, color=G, intensity=0.40),
        ],
    ),
    # Seg 3 (14.09 - 23.35s): Passerby full-bleed 2-shots -> Solo TJR $500 payoff (zero artificial blur!)
    dict(
        aud=[(627.64, 635.68), (636.04, 637.26)], nosnap=True,
        v=[
            ('sync', K_SEG3A, 580, Z_FULL, 1.44),      # 3a: full-bleed 2-shot ("Want some money?" / "I'm good.")
            (629.38, K_SEG3B, 520, Z_FULL, 1.57),      # 3b: full-bleed 2-shot ("You're sure?" + walks right past!)
            ('sync', K_SEG3C, 405, Z_SOLO, 5.03),      # 3c: solo TJR counting bills ("That was 500 bucks!")
            (636.12, K_SEG3D, 365, Z_SOLO, None),      # 3d: sharper solo TJR close-up ("Yo, what?!")
        ],
        float=False, zoom=0.0,
        fx=[
            dict(kind='flash', at=0.80, dur=0.28, color=R, intensity=0.42, noCamFx=True),
            dict(kind='action', at=1.80, dur=2.50, text='*WALKS RIGHT PAST*',
                 preset='deagzzz_checking_orange_type', size=58, y=TOPY),
            # UNIQUE MOMENT (Neon 19 'count' + 'objglow', ref_mrbeast juggle counter / ref_bird green ball):
            # TJR counts the refused bills -> $100..$500 pop by his hands, the cash flashes green on every count.
            dict(kind='objglow', at=5.45, dur=1.60, okeys=[[0.0, 520, 1020], [0.55, 560, 1060], [1.05, 520, 1180], [1.60, 520, 1180]],
                 rx=95, hold=0.16, hits=[[0.05, G], [0.27, G], [0.49, G], [0.71, G], [0.99, G]]),
            dict(kind='count', at=5.50, dur=1.80, okeys=[[0.0, 820, 1180], [1.8, 820, 1260]], size=92,
                 items=[[0.0, '$100'], [0.22, '$200'], [0.44, '$300'], [0.66, '$400'], [0.94, '$500!', 'deagzzz_money_lime']]),
            dict(kind='wash', at=6.44, dur=0.36, color=G, intensity=0.46),
            dict(kind='poori_zoom', at=6.44, dur=0.30, fromScale=1.0, toScale=1.06, mode='snap', intensity=0.08),
            dict(kind='flash', at=8.10, dur=0.26, color=Y, intensity=0.38, noCamFx=True),
        ],
    ),
    # Seg 4 (23.35 - 25.70s): deagzzz ENDING (ONE song drops at 83.00s on frame 0!)
    # Slow-mo on razor-sharp TJR fanning $500 bills in both hands in disbelief + deagend CC/shake + 😭 + deagzzz_aura_crimson_bevel
    dict(
        aud=[], tail=2.35,
        v=[(634.82, 1045, 420, Z_SOLO, None, 1045)],
        slowmo=6.2, nocaps=True,
        fx=[
            dict(kind='deagend', at=0.0, dur=2.35),
            dict(kind='overlay', at=0.0, dur=2.35, src='xs/overlays/snow.mp4', opacity=0.28, mode='deagend'),
            dict(kind='deagend_text', at=0.0, dur=2.35,
                 src='xs/emoji/loudly-crying-face_1f62d.png',
                 text='*TURNED DOWN $500*',
                 preset='deagzzz_aura_crimson_bevel', size=74, y=950, echo=True),
        ],
    ),
]

# Full-length Speed Edits black flash (4.37 Hz, opacity 0.15), ZERO white bars
GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
]

# 100% new deagzzz_* styles rotated purposefully the way deagzzz does
CAP_OVERRIDES = [
    dict(t0=0.00, t1=0.74, preset='deagzzz_yellow_shine', track=False),            # "EXCUSE ME."
    dict(t0=0.74, t1=2.90, preset='deagzzz_white_yellow_accent', track=False),     # "WANT SOME MONEY TO GAMBLE WITH?"
    dict(t0=2.90, t1=3.67, preset='deagzzz_cyan_italic', track='left'),            # Bald guy on left: "SURE."
    dict(t0=3.67, t1=5.37, preset='deagzzz_white_yellow_accent', track=False),     # "THERE WE GO. YOU'RE OUR FIRST VICTIM."
    dict(t0=5.37, t1=7.17, preset='deagzzz_yellow_shine', track=False),            # "WE'RE GIVING OUT MONEY FOR PEOPLE TO GAMBLE WITH."
    dict(t0=7.17, t1=8.53, preset='deagzzz_white_yellow_accent', track=False),     # "YOU GUYS WANT A COUPLE HUNDRED BUCKS?"
    dict(t0=8.53, t1=8.95, preset='deagzzz_pink_italic', track='left'),            # Dad on left: "NO."
    dict(t0=8.95, t1=10.05, preset='deagzzz_white_yellow_accent', track=False),    # "I SWEAR,"
    dict(t0=10.05, t1=11.45, preset='deagzzz_red_stroke_lime', track=False),       # "I'M SERIOUS / TAKE IT!" (2-line emphasis!)
    dict(t0=11.45, t1=12.87, preset='deagzzz_yellow_shine', track=False),          # "I'M GIVING AWAY THE PROFITS"
    dict(t0=12.87, t1=14.09, preset='deagzzz_cyan_italic', track=False),           # "THERE YOU GO, CONGRATULATIONS!"
    dict(t0=14.09, t1=14.85, preset='deagzzz_white_yellow_accent', track=False),   # "WANT SOME MONEY?"
    dict(t0=14.85, t1=15.48, preset='deagzzz_pink_italic', track=False),           # Passerby: "I'M GOOD."
    dict(t0=15.48, t1=17.90, preset='deagzzz_cyan_italic', track=False),           # "YOU'RE SURE?" / "OKAY!"
    dict(t0=17.90, t1=20.02, preset='deagzzz_white_yellow_accent', track=False),   # "HE JUST— WAIT, ONE, TWO..."
    dict(t0=20.02, t1=22.13, preset='deagzzz_red_stroke_lime', track=False),       # "THAT WAS / 500 BUCKS!" (2-line emphasis!)
    dict(t0=22.13, t1=23.35, preset='deagzzz_yellow_shine', track=False),          # "YO, WHAT?!"
]

UNIQUE = 'count + objglow: $100-$500 tally pops while TJR counts the refused cash, cash flashes green per count'
# Purposeful deagzzz SFX (every trigger has a clear comedic/visual reason + typing_se.mp3 on every mid-video *ASTERISK*)
MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src=MI + 'typing_se.mp3', seg=0, off=2.60, len=0.78, vol=0.34),           # *GIVES HIM CASH*
    dict(src=MI + 'ding.mp3', seg=0, off=2.85, len=0.55, vol=0.34),                # cash handoff green wash
    dict(src=MI + 'pop_bubble.mp3', seg=1, off=1.20, len=0.40, vol=0.32),          # "first victim"
    dict(src=MI + 'wrong.mp3', seg=2, off=1.42, len=0.55, vol=0.30),               # couple says "No."
    dict(src=MI + 'bell.mp3', seg=2, off=5.58, len=0.75, vol=0.34),                # couple takes cash & smiles
    dict(src=MI + 'fahh.mp3', seg=3, off=0.80, len=0.80, vol=0.40),                # passerby "I'm good."
    dict(src=MI + 'typing_se.mp3', seg=3, off=1.80, len=0.95, vol=0.34),           # *WALKS RIGHT PAST*
    dict(src=MI + 'pop_bubble.mp3', seg=3, off=5.50, len=0.30, vol=0.36),           # count $100
    dict(src=MI + 'pop_bubble.mp3', seg=3, off=5.72, len=0.30, vol=0.36),           # count $200
    dict(src=MI + 'pop_bubble.mp3', seg=3, off=5.94, len=0.30, vol=0.36),           # count $300
    dict(src=MI + 'pop_bubble.mp3', seg=3, off=6.16, len=0.30, vol=0.36),           # count $400
    dict(src=MI + 'vine_boom.mp3', seg=3, off=6.42, len=1.00, vol=0.54),           # "500 bucks!" reveal
    dict(src=MI + 'camera_shutter.mp3', seg=3, off=8.10, len=0.45, vol=0.44),      # "Yo, what?!"
    dict(src=MI + 'camera_flash.mp3', seg=4, off=0.00, len=0.45, vol=0.36),        # ending flash + ONE song drop
]
AUTO_FX = False
AUTO_SFX = False
