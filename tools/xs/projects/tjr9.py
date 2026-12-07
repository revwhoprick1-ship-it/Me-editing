"""TJR Miami vlog -> tjr9: go-kart bet. They bet 10k on who wins the race, pick a track worker,
then the reveal: "I already hired him for 50 bucks." Same hard rules as tjr8 (NEON_TASK_15)."""
NAME = 'tjr9'
SRC = 'footage/miami/miami1080.mp4'
SRC_STATIC = 'xs/tjr9_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = True
HEAD_Y = 710                   # eyes ~32% of 3:4 frame (matches limes.mp4 32.0%)
GRADE = 'clearnn'              # Neon Task 14 fast neural CLEAR CC (MAE 2.22/255)
GRADE_AUTO = False
ALLOW_EARLY_FX = True

STEMS = [('footage/miami/tjr9_stem.wav', 2296.0, 164.0)]
WORDS = [('footage/miami/miami.words.json', 0.0)]
CENSOR = {'FUCK?': 'F*CK?', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {
    'BETS': '#FFFF24', 'WIN': '#FFFF24', 'TRUST': '#29FFFD', 'MONEY': '#24FF18',
    '10K.': '#EE0006', 'SHOOK': '#FFFF24', 'PROFESSIONAL': '#FFFF24', 'DRIVER': '#FFFF24',
    '50': '#24FF18', 'BUCKS.': '#24FF18', 'EVERYWHERE': '#24FF18',
}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ['WE WANT', 'ON WHO', 'YOU GUYS', 'CAN I', 'WE ALREADY', 'TO THE', 'THAT YOU', 'I ALREADY', "THAT'S ALL", 'WOW', 'MONEY CAN']

CAP_Y = 915                    # optical vertical center of 1080x1440 (y_norm ~ 0.49-0.50, exact ref match)
CAP_STYLE = dict(preset='vipfx_text', size=72, shine=0.95)
CAP_TRACK = 'deagzzz'
CAP_TRACK_GAP = 42
CAP_TRACK_RANGE = (420, 1540)

# ONE background song for the WHOLE video including the ending (Rule 6):
# FUNK ABNORMAL (Slowed) has a natural breakdown at 81.0-82.8s and massive +52 dB beat drop at 83.00s.
# Dialogue ends at t = 26.35s -> start = 83.00 - 26.35 = 56.65s so the exact same song drops on frame 0 of seg 7!
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
    start=65.48,
    rate=1.0,
    rel_db=-7.5,
    fade_out=0.45,
    boost=dict(seg=4, off=0.0, db=4.5, bass_db=2.5),
)
DUCK = True
SFX_NORM = True

G, R, Y, C, PK = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD', '#EE21D7'
Z = 0.76                       # natural medium close-up (faceH ~28-33% of 3:4 frame, shoulders & bleach hair framed cleanly)
TOPY = 395                     # cleanly above TJR's bleach-white hair (never touches forehead!)
MIDY = 895                     # optically centered mid-frame *ASTERISK* (captions auto-hide cleanly)
ENTER = [None]

K0 = [[0.0, 1500], [0.25, 1600], [0.55, 1245], [0.85, 1019], [1.15, 938], [1.5, 925], [2.35, 921], [2.65, 989], [2.95, 1066], [3.25, 1150], [3.8, 1000]]
K4 = [[0.0, 1010], [0.3, 944], [0.6, 920], [0.9, 1019], [1.2, 1019], [1.5, 1124], [1.8, 902], [2.1, 931], [2.4, 901], [2.7, 873], [3.0, 900],
      [3.3, 943], [3.6, 978], [3.9, 1031], [4.2, 1048], [4.8, 1036], [5.1, 877], [5.4, 993], [5.7, 928], [6.0, 963], [6.3, 1029], [6.6, 1084],
      [6.9, 1116], [7.5, 1136], [7.8, 1300], [8.1, 1128], [8.4, 1012], [8.7, 919], [9.0, 882], [9.3, 869], [9.6, 882], [9.9, 906], [10.4, 925]]

def KS(K, a, b):
    import numpy as np
    ts = [q[0] for q in K]; xs = [q[1] for q in K]
    out = [[0.0, float(np.interp(a, ts, xs))]] + [[q[0] - a, q[1]] for q in K if a < q[0] < b] + [[b - a, float(np.interp(b, ts, xs))]]
    return out

SEGS = [
    # 0 (0.00-3.80): TJR "We want to place bets on who's going to win out of all of you guys, you guys race each other"
    dict(aud=[(2300.62, 2302.56)], nosnap=True, v=[(2301.25, 1000, 400, Z, 0.60, 1000), ('sync', KS(K0, 0.6, 2.0), 400, Z, None)], float=False, fx=[
        dict(kind='poori_zoom', at=0.95, dur=0.34, fromScale=1.0, toScale=1.07, mode='snap'),
    ]),
    # 1 (3.80-6.48): Brez to the track worker "Do I take you? Can I trust my money in your hands?"
    dict(aud=[(2347.66, 2350.42)], nosnap=True, v=[('sync', [[0.0, 790], [0.6, 830], [1.2, 760], [1.8, 840], [2.7, 950]], 400, 0.76, None)], float=False, fx=[
        dict(kind='action', at=0.10, dur=1.40, text='*PICKS A RANDOM WORKER*', preset='se_text3', anim='se', color=Y, size=54, y=TOPY),
        dict(kind='wash', at=1.55, dur=0.32, color=C, intensity=0.40),
    ]),
    # 2 (6.48-8.74): "We already shook on it. 10k. Shit."
    dict(aud=[(2357.52, 2359.86)], nosnap=True, v=[(2358.05, 930, 400, Z, 0.45, 930), ('sync', KS([[0.0, 900], [0.5, 908], [0.8, 957], [1.1, 1040], [1.4, 1090], [1.7, 1145], [2.0, 900], [2.34, 994]], 0.45, 2.34), 400, Z, None)], float=False, fx=[
        dict(kind='wash', at=1.20, dur=0.36, color=R, intensity=0.55),
        dict(kind='poori_zoom', at=1.20, dur=0.36, fromScale=1.0, toScale=1.09, mode='snap'),
        dict(kind='vipfx_shake1', at=1.20, dur=0.40, intensity=0.35),
    ]),
    # 3 (8.74-19.14): the reveal "...the professional driver that you hired to win the race" / "I already hired him for 50 bucks" / "money can get you everywhere"
    dict(aud=[(2433.38, 2443.86)], nosnap=True, v=[('sync', KS(K4, 0, 0.95), 400, Z, 0.95), (2433.90, 940, 400, Z, 0.50, 940), ('sync', KS(K4, 1.45, 4.55), 400, Z, 3.10), (2438.55, 900, 430, Z, 0.40, 900), ('sync', KS(K4, 4.95, 7.20), 430, Z, 2.25), (2441.45, 1100, 400, Z, 0.80, 1100), ('sync', KS(K4, 8.00, 10.48), 400, Z, None)], float=False, fx=[
        dict(kind='flash', at=2.30, dur=0.28, color=Y, intensity=0.42),
        dict(kind='wash', at=4.62, dur=0.36, color=G, intensity=0.50),
        dict(kind='poori_zoom', at=4.62, dur=0.36, fromScale=1.0, toScale=1.08, mode='snap'),
        dict(kind='action', at=5.10, dur=1.50, text='*PLOT TWIST*', preset='vipfx_text_realization', anim='se', size=60, y=MIDY),
        dict(kind='flash', at=7.20, dur=0.28, color=G, intensity=0.40),
    ]),
    # 4 ENDING: slow-mo on TJR grinning + deagend CC/shake + 💰 + se_text4 (SAME song drops here)
    dict(aud=[], tail=2.35, v=[(2442.30, 880, 590, Z, None, 880)], slowmo=6.2, nocaps=True, fx=[
        dict(kind='deagend', at=0.0, dur=2.35),
        dict(kind='overlay', at=0.0, dur=2.35, src='xs/overlays/snow.mp4', opacity=0.28, mode='deagend'),
        dict(kind='deagend_text', at=0.0, dur=2.35, src='xs/emoji/money-bag_1f4b0.png', text='*BIG BRAIN MOVE*',
             preset='se_text4', color='#be000a', italic=True, size=72, y=1060, echo=True),
    ]),
]

# Rule 1: Speed Edits black flashing (4.37 Hz, opacity 0.15), ZERO white bars
GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
]

# Rule 2 + Rule 3: per-beat preset diversity (ONLY se_text3, se_text4, and non-rainbow vipfx_text_*; 100% Lemon Milk)
# + ID-locked tracking on Brez's "NO." (locked to center/left person so it never jumps to guy on right)
CAP_OVERRIDES = [
    dict(t0=0.00, t1=1.94, preset='vipfx_text_popup'),
    dict(t0=1.94, t1=4.70, preset='se_text3'),
    dict(t0=4.70, t1=7.04, preset='se_text4'),
    dict(t0=7.04, t1=11.60, preset='vipfx_text_popup'),
    dict(t0=11.60, t1=13.65, preset='se_text4'),
    dict(t0=13.65, t1=17.52, preset='se_text3'),
]

# Rule 5: Purposeful deagzzz SFX kit (zero spam, 1-to-1 comedic triggers + typing_se.mp3 on every *ASTERISK*)
MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src=MI + 'typing_se.mp3', seg=1, off=0.10, len=0.95, vol=0.34),        # *PICKS A RANDOM WORKER*
    dict(src=MI + 'awkward-cricket-sound-effect.mp3', seg=1, off=1.55, len=1.10, vol=0.38),  # "trust my money in your hands?"
    dict(src=MI + 'vine_boom.mp3', seg=2, off=1.18, len=1.0, vol=0.55),          # "10k"
    dict(src=MI + 'bell.mp3', seg=3, off=2.30, len=0.85, vol=0.40),              # "professional driver"
    dict(src=MI + 'vine_boom.mp3', seg=3, off=4.60, len=1.0, vol=0.55),          # "50 bucks"
    dict(src=MI + 'typing_se.mp3', seg=3, off=5.10, len=0.90, vol=0.34),         # *PLOT TWIST*
    dict(src=MI + 'camera_shutter.mp3', seg=3, off=7.20, len=0.45, vol=0.48),    # "Wow"
    dict(src=MI + 'camera_flash.mp3', seg=4, off=0.0, len=0.45, vol=0.35),       # ending flash
]
AUTO_FX = False
AUTO_SFX = False
