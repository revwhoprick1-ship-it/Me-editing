"""TJR Vegas vlog -> tjr11 (NEON TASK 17):
TJR gives away free cash in Vegas (elevator -> skeptical couple -> stranger casually turns down $500).

Pass-bar architecture:
  1. TJR is the main character in ~100% of screen time (positive, funny, generous IRL clip).
  2. 100% new deagzzz_* text styles (DeagzzzText.tsx, Lemon Milk ONLY, zero old presets).
  3. Zero-echo *ASTERISK* rules (Step 1): only unspoken physical actions (*GIVES HIM CASH*, *WALKS RIGHT PAST*)
     + outro verdict (*TURNED DOWN $500*), each with typing_se.mp3 and placed cleanly above captions.
  4. YuNet-measured two-shots / three-shots whenever 2+ people interact (Z=0.50-0.58 wide + Z=0.75 full-bleed);
     single-face close-ups (Z=0.76) when TJR carries a solo line or the $500 payoff.
  5. GRADE='clearnn', 3:4 (CROP_PAD=240), full-length blackflash, no white bars, no rainbow.
  6. ONE song (FUNK ABNORMAL Slowed) for the whole video, hitting its natural 83.00s drop on Seg 4 frame 0.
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
# Dialogue total = 3.67 + 3.50 + 7.25 + 9.26 = 23.68s -> start = 83.00 - 23.68 = 59.32s!
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
    start=59.32,
    rate=1.0,
    rel_db=-7.5,
    fade_out=0.45,
    boost=dict(seg=4, off=0.0, db=4.5, bass_db=2.5),
)
DUCK = True
SFX_NORM = True

G, R, Y, C = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD'
Z_SOLO = 0.76                  # full-bleed 3:4 medium close-up (vw=800px, zero blurred bars)
Z_TWO_FULL = 0.75              # full-bleed 3:4 tight two-shot (vw=810px, zero blurred bars)
TOPY = 385                     # cleanly above captions & heads in upper third of 3:4 frame (240..1680)
ENTER = [None]

# YuNet-measured camera cx keyframes (seconds from clip start -> source x px)
# Seg 0 (585.28-588.95, 3.67s): midpoint of bald guy (390->243->377->496->541) & TJR (1135->1143->1277->1370->1361)
K_SEG0 = [[0.00, 760], [0.72, 710], [1.72, 830], [2.72, 935], [3.67, 950]]
# Seg 1 (591.68-595.18, 3.50s): solo TJR face center in elevator
K_SEG1 = [[0.00, 1138], [0.50, 1108], [1.30, 1060], [2.30, 1073], [3.50, 1110]]
# Seg 2a (618.22-619.58, 1.36s): TJR profile (726->822->571) + approaching couple (1032..1600)
K_SEG2A = [[0.00, 1140], [0.60, 1180], [1.36, 1020]]
# Seg 2b (620.68-621.60, 0.92s): couple left (457..951) + TJR right (1237..1389)
K_SEG2B = [[0.00, 940], [0.46, 875], [0.92, 810]]
# Seg 2c (621.60-624.90, 3.30s): tight full-bleed 2-shot midpoint of TJR (384->596->718->872) & couple (573->750->910->1089)
K_SEG2C = [[0.00, 505], [0.50, 610], [1.00, 785], [1.60, 890], [2.40, 975], [3.30, 970]]
# Seg 3a (627.64-629.08, 1.44s): TJR left (870->711) + passerby right waving "I'm good" (1780->1492)
K_SEG3A = [[0.00, 1220], [0.70, 1240], [1.44, 1140]]
# Seg 3b (629.38-630.95, 1.57s): TJR smiling (326->767) + passerby walking right past (665->1272)
K_SEG3B = [[0.00, 560], [0.62, 740], [1.12, 820], [1.57, 860]]
# Seg 3c (630.65-635.68, 5.03s): solo TJR counting & fanning $500 bills
K_SEG3C = [[0.00, 760], [0.60, 880], [1.40, 838], [2.40, 900], [3.00, 945], [3.50, 855], [4.10, 1010], [4.50, 1085], [5.03, 1020]]
# Seg 3d (636.04-637.26, 1.22s): solo TJR close-up "Yo, what?!"
K_SEG3D = [[0.00, 885], [0.36, 770], [0.76, 1010], [1.22, 980]]

SEGS = [
    # Seg 0 (0.00 - 3.67s): Elevator TWO-SHOT hook — "Excuse me. Want some money to gamble with?" / "Sure."
    dict(
        aud=[(585.28, 588.95)], nosnap=True,
        v=[('sync', K_SEG0, 460, 0.52, None)],
        float=False,
        fx=[
            dict(kind='flash', at=1.26, dur=0.26, color=Y, intensity=0.32),
            dict(kind='wash', at=2.82, dur=0.34, color=G, intensity=0.42),
            dict(kind='action', at=2.82, dur=0.84, text='*GIVES HIM CASH*',
                 preset='deagzzz_money_lime', size=58, y=TOPY),
        ],
    ),
    # Seg 1 (3.67 - 7.17s): Elevator SOLO TJR — "There we go. You're our first victim. We're giving out money for people to gamble with."
    dict(
        aud=[(591.68, 595.18)], nosnap=True,
        v=[('sync', K_SEG1, 395, Z_SOLO, None)],
        float=False,
        fx=[
            dict(kind='poori_zoom', at=0.04, dur=0.30, fromScale=1.0, toScale=1.06, mode='snap'),
            dict(kind='flash', at=1.20, dur=0.26, color=Y, intensity=0.34),
        ],
    ),
    # Seg 2 (7.17 - 14.42s): Couple TWO-SHOT / THREE-SHOT — "You guys want a couple hundred bucks?" / "No." / "I swear, I'm serious, take it! I'm giving away the profits, yeah." / "There you go, congratulations!"
    dict(
        aud=[(618.14, 619.50), (620.68, 625.35), (625.96, 627.18)], nosnap=True,
        v=[
            (618.22, K_SEG2A, 480, 0.54, 1.36),        # 2a: wide 3-shot (TJR profile + couple approaching)
            ('sync', K_SEG2B, 460, 0.52, 0.92),        # 2b: wide 3-shot ("No." + TJR holding bills)
            ('sync', K_SEG2C, 420, Z_TWO_FULL, 3.30),  # 2c: full-bleed 2-shot (TJR + couple taking cash!)
            (624.92, 1085, 450, 0.50, None),           # 2d: sharp wide 3-shot (624.92..626.59, zero pan blur!)
        ],
        float=False,
        fx=[
            dict(kind='wash', at=1.42, dur=0.32, color=R, intensity=0.42),
            dict(kind='poori_zoom', at=1.42, dur=0.30, fromScale=1.0, toScale=1.07, mode='snap'),
            dict(kind='wash', at=5.58, dur=0.32, color=G, intensity=0.40),
        ],
    ),
    # Seg 3 (14.42 - 23.68s): Passerby TWO-SHOT -> Solo TJR $500 payoff
    dict(
        aud=[(627.64, 635.68), (636.04, 637.26)], nosnap=True,
        v=[
            ('sync', K_SEG3A, 580, 0.50, 1.44),        # 3a: wide 2-shot ("Want some money?" / "I'm good.")
            (629.38, K_SEG3B, 520, 0.58, 1.57),        # 3b: wide 2-shot ("You're sure?" + walks right past, skips 5-frame blur!)
            ('sync', K_SEG3C, 405, Z_SOLO, 5.03),      # 3c: solo TJR counting bills ("That was 500 bucks!")
            ('sync', K_SEG3D, 365, Z_SOLO, None),      # 3d: solo TJR close-up ("Yo, what?!")
        ],
        float=False,
        fx=[
            dict(kind='flash', at=0.80, dur=0.28, color=R, intensity=0.42),
            dict(kind='action', at=1.92, dur=1.08, text='*WALKS RIGHT PAST*',
                 preset='deagzzz_checking_orange_type', size=58, y=TOPY),
            dict(kind='wash', at=6.44, dur=0.38, color=G, intensity=0.48),
            dict(kind='poori_zoom', at=6.44, dur=0.36, fromScale=1.0, toScale=1.09, mode='snap'),
            dict(kind='vipfx_shake1', at=6.44, dur=0.38, intensity=0.30),
            dict(kind='flash', at=8.10, dur=0.26, color=Y, intensity=0.40),
        ],
    ),
    # Seg 4 (23.68 - 26.03s): deagzzz ENDING (ONE song drops at 83.00s on frame 0!)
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

# 100% new deagzzz_* styles rotated purposefully the way deagzzz does:
# hooks/normal speech: white_yellow_accent, yellow_shine, cyan_italic, pink_italic;
# high-impact 2-line emphasis: red_stroke_lime;
# moving text (track='left') strictly stays on ONE speaker.
CAP_OVERRIDES = [
    dict(t0=0.00, t1=0.74, preset='deagzzz_yellow_shine', track=False),            # "EXCUSE ME."
    dict(t0=0.74, t1=2.90, preset='deagzzz_white_yellow_accent', track=False),     # "WANT SOME MONEY TO GAMBLE WITH?"
    dict(t0=2.90, t1=3.67, preset='deagzzz_cyan_italic', track='left'),            # Bald guy on left: "SURE."
    dict(t0=3.67, t1=5.37, preset='deagzzz_white_yellow_accent', track=False),     # "THERE WE GO. YOU'RE OUR FIRST VICTIM."
    dict(t0=5.37, t1=7.17, preset='deagzzz_yellow_shine', track=False),            # "WE'RE GIVING OUT MONEY FOR PEOPLE TO GAMBLE WITH."
    dict(t0=7.17, t1=8.53, preset='deagzzz_white_yellow_accent', track=False),     # "YOU GUYS WANT A COUPLE HUNDRED BUCKS?"
    dict(t0=8.53, t1=8.95, preset='deagzzz_pink_italic', track='left'),            # Couple on left: "NO."
    dict(t0=8.95, t1=10.05, preset='deagzzz_white_yellow_accent', track=False),    # "I SWEAR,"
    dict(t0=10.05, t1=11.45, preset='deagzzz_red_stroke_lime', track=False),       # "I'M SERIOUS / TAKE IT!" (2-line emphasis!)
    dict(t0=11.45, t1=13.20, preset='deagzzz_yellow_shine', track=False),          # "I'M GIVING AWAY THE PROFITS, YEAH."
    dict(t0=13.20, t1=14.42, preset='deagzzz_cyan_italic', track=False),           # "THERE YOU GO, CONGRATULATIONS!"
    dict(t0=14.42, t1=15.18, preset='deagzzz_white_yellow_accent', track=False),   # "WANT SOME MONEY?"
    dict(t0=15.18, t1=15.80, preset='deagzzz_pink_italic', track=False),           # Passerby: "I'M GOOD."
    dict(t0=15.80, t1=18.20, preset='deagzzz_cyan_italic', track=False),           # "YOU'RE SURE?" / "OKAY!"
    dict(t0=18.20, t1=20.35, preset='deagzzz_white_yellow_accent', track=False),   # "HE JUST— WAIT, ONE, TWO..."
    dict(t0=20.35, t1=22.46, preset='deagzzz_red_stroke_lime', track=False),       # "THAT WAS 500 BUCKS!" (2-line emphasis!)
    dict(t0=22.46, t1=23.68, preset='deagzzz_yellow_shine', track=False),          # "YO, WHAT?!"
]

# Purposeful deagzzz SFX (every trigger has a clear comedic/visual reason + typing_se.mp3 on every mid-video *ASTERISK*)
MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src=MI + 'typing_se.mp3', seg=0, off=2.82, len=0.78, vol=0.34),           # *GIVES HIM CASH*
    dict(src=MI + 'ding.mp3', seg=0, off=2.85, len=0.55, vol=0.34),                # cash handoff green wash
    dict(src=MI + 'pop_bubble.mp3', seg=1, off=1.20, len=0.40, vol=0.32),          # "first victim"
    dict(src=MI + 'wrong.mp3', seg=2, off=1.42, len=0.55, vol=0.30),               # couple says "No."
    dict(src=MI + 'bell.mp3', seg=2, off=5.58, len=0.75, vol=0.34),                # couple takes cash & smiles
    dict(src=MI + 'fahh.mp3', seg=3, off=0.80, len=0.80, vol=0.40),                # passerby "I'm good."
    dict(src=MI + 'typing_se.mp3', seg=3, off=1.92, len=0.95, vol=0.34),           # *WALKS RIGHT PAST*
    dict(src=MI + 'vine_boom.mp3', seg=3, off=6.42, len=1.00, vol=0.54),           # "500 bucks!" reveal
    dict(src=MI + 'camera_shutter.mp3', seg=3, off=8.10, len=0.45, vol=0.44),      # "Yo, what?!"
    dict(src=MI + 'camera_flash.mp3', seg=4, off=0.00, len=0.45, vol=0.36),        # ending flash + ONE song drop
]
AUTO_FX = False
AUTO_SFX = False
