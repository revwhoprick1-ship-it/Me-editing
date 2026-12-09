"""TJR Miami vlog -> tjr10: the go-kart date. His date T-boned him on the track, he drove off embarrassed,
she never talked to him again... and he still misses her. deagzzz style, GRADE clearnn."""
NAME = 'tjr10'
SRC = 'footage/miami/miami1080.mp4'
SRC_STATIC = 'xs/tjr10_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False            # manual keyframes only (auto head-follow jumped between people)
GRADE = 'clearnn'
GRADE_AUTO = False
ALLOW_EARLY_FX = True

STEMS = [('footage/miami/tjr10_stem.wav', 1900.0, 80.0)]
WORDS = [('footage/miami/miami.words.json', 0.0)]
CENSOR = {'FUCK?': 'F*CK?', 'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {'T -BONE': 'T-BONED.', 'THE EGG.': 'THE ICK.'}
COLORS = {
    'RAN': '#EE0006', 'OVER': '#EE0006', 'PTSD': '#FFFF24', 'SPUN': '#29FFFD', 'T-BONED.': '#EE0006', 'ICK.': '#24FF18',
    'FULL': '#EE0006', 'SPEED': '#EE0006', 'EMBARRASSED.': '#EE21D7', 'AWKWARD,': '#29FFFD', 'AWKWARD.': '#29FFFD',
    'GISELLE,': '#EE21D7', 'MISS': '#EE21D7',
}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = ['I LITERALLY', 'I REALLY', 'SHE CAME', 'IT LITERALLY', 'I WAS', 'I DIDN', 'SO I', 'SO HOW', 'IT WAS', "IT'S LIKE", 'SHE DOESN', 'YOU KNOW', 'I REALLY MISS']

CAP_Y = 915
CAP_STYLE = dict(preset='vipfx_text', size=72, shine=0.95)
CAP_TRACK = 'deagzzz'
CAP_TRACK_GAP = 42
CAP_TRACK_RANGE = (420, 1540)

# ONE song for the whole video incl. ending: "Miss You" - drop at 39.63 s lands on frame 0 of the ending.
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Oliver Tree & Robin Schulz - Miss You [Official Music Video].mp3',
    start=17.89,               # set so 39.63 = ending start (recomputed after build)
    rate=1.0,
    rel_db=-8.0,
    fade_out=0.45,
    boost=dict(seg=5, off=0.0, db=4.0, bass_db=2.0),
)
DUCK = True
SFX_NORM = True

G, R, Y, C, PK = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD', '#EE21D7'
Z = 0.76
TOPY = 395
MIDY = 895
ENTER = [None]

SEGS = [
    # 0 HOOK (0-4.4): "This is the shit I wore when I got ran over bro. I literally have PTSD bro."
    dict(aud=[(1918.50, 1922.90)], nosnap=True, v=[('sync', [[0.0, 1130], [0.5, 1010], [1.0, 975], [1.5, 970], [2.25, 1030], [2.75, 1120], [3.5, 1120], [4.4, 1120]], 400, Z, None)], float=False, fx=[
        dict(kind='action', at=0.05, dur=2.30, text='HIS DATE RAN HIM OVER', preset='se_text3', anim='se', color=R, size=56, y=TOPY),
        dict(kind='poori_zoom', at=1.74, dur=0.34, fromScale=1.0, toScale=1.07, mode='snap'),
        dict(kind='action', at=3.10, dur=1.30, text='*PTSD ACTIVATED*', preset='vipfx_text_realization', anim='se', size=58, y=TOPY - 20),
    ]),
    # 1 BUILD (4.4-~10.7): "So I spun out in the middle of the road" / "I really got T-boned. She came at me full speed and it literally hit me right here on the quad"
    dict(aud=[(1926.58, 1928.32), (1929.50, 1934.10)], nosnap=True, v=[('sync', [[0.0, 1000], [0.5, 900], [1.0, 1030], [1.74, 1100]], 400, Z, 1.74), ('sync', [[0.0, 1100], [1.1, 1100], [2.0, 1080], [2.35, 1000], [3.2, 960]], 400, Z, 3.20), (1936.00, [[0.0, 1060], [0.85, 1000], [1.4, 950]], 400, Z, None)], float=False, fx=[
        dict(kind='wash', at=2.40, dur=0.36, color=R, intensity=0.55),
        dict(kind='poori_zoom', at=2.40, dur=0.36, fromScale=1.0, toScale=1.09, mode='snap'),
        dict(kind='vipfx_shake1', at=2.40, dur=0.40, intensity=0.35),
        dict(kind='action', at=2.80, dur=1.30, text='*GOT T-BONED*', preset='vipfx_text_realization', anim='se', size=60, y=TOPY - 20),
    ]),
    # 2 BUILD (~10.7-14.1): "I just took off. I was so embarrassed. I didn't want her to get the egg. So I just kept going"
    dict(aud=[(1944.16, 1945.00), (1945.20, 1948.00)], nosnap=True, v=[('sync', [[0.0, 1170], [0.84, 1200]], 400, Z, 0.84), ('sync', [[0.0, 1250], [0.4, 1370], [0.65, 1470], [0.9, 1520], [2.15, 1520], [2.4, 1430], [2.65, 1180], [2.8, 1120]], 400, Z, None)], float=False, fx=[
        dict(kind='action', at=0.05, dur=1.20, text='*HIT AND RUN*', preset='vipfx_text_realization', anim='se', size=60, y=TOPY - 20),
        dict(kind='wash', at=1.00, dur=0.32, color=PK, intensity=0.40),
    ]),
    # 3 (~14.1-18.8): "So how did the date end up?" / "It was awkward bro. It's like super awkward. She doesn't ever talk again after that"
    dict(aud=[(1948.94, 1953.66)], nosnap=True, v=[('sync', [[0.0, 1150], [0.21, 1100], [0.5, 700], [0.71, 580], [0.96, 772], [1.21, 902], [1.46, 970], [1.71, 980], [1.96, 885], [2.71, 880], [2.96, 700]], 400, Z, 2.96), (1952.40, [[0.0, 860], [0.35, 720]], 400, Z, 0.35), (1954.80, [[0.0, 990], [0.5, 935], [1.0, 1010], [1.36, 1150]], 400, Z, None)], float=False, fx=[
        dict(kind='flash', at=1.50, dur=0.26, color=C, intensity=0.40),
    ]),
    # 4 PAYOFF (~18.8-21.4): "Shout out to Giselle, you know I miss you. I really miss you."
    dict(aud=[(1960.64, 1963.28)], nosnap=True, v=[('sync', [[0.0, 1290], [0.21, 1160], [0.46, 1130], [0.71, 1030], [0.96, 900], [1.21, 760], [1.71, 750], [1.96, 690], [2.2, 690]], 400, Z, 2.20), (1961.85, [[0.0, 752], [0.44, 764]], 400, Z, None)], float=False, fx=[
        dict(kind='wash', at=0.60, dur=0.36, color=PK, intensity=0.45),
        dict(kind='poori_zoom', at=1.98, dur=0.34, fromScale=1.0, toScale=1.08, mode='snap'),
    ]),
    # 5 ENDING: slow-mo on Tim grinning + deagend, SAME song drops here
    dict(aud=[], tail=2.35, v=[(1961.00, [[0.0, 1140], [2.35, 1040]], 560, Z, None)], slowmo=6.2, nocaps=True, fx=[
        dict(kind='deagend', at=0.0, dur=2.35),
        dict(kind='overlay', at=0.0, dur=2.35, src='xs/overlays/snow.mp4', opacity=0.28, mode='deagend'),
        dict(kind='deagend_text', at=0.0, dur=2.35, text='*STILL MISSES HER*',
             preset='se_text4', color='#be000a', italic=True, size=72, y=1060),
    ]),
]

GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
]

CAP_OVERRIDES = [
    dict(t0=0.00, t1=4.40, preset='vipfx_text_popup'),
    dict(t0=4.40, t1=10.70, preset='se_text3'),
    dict(t0=10.70, t1=14.10, preset='se_text4'),
    dict(t0=14.10, t1=18.80, preset='vipfx_text_popup'),
    dict(t0=18.80, t1=21.50, preset='se_text4'),
]

MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src=MI + 'impact_thud.mp3', seg=0, off=1.72, len=0.8, vol=0.45),       # "ran over"
    dict(src=MI + 'typing_se.mp3', seg=0, off=3.10, len=0.95, vol=0.34),        # *PTSD ACTIVATED*
    dict(src=MI + 'vine_boom.mp3', seg=1, off=2.38, len=1.0, vol=0.55),         # "T-bone"
    dict(src=MI + 'typing_se.mp3', seg=1, off=2.80, len=0.90, vol=0.34),        # *GOT T-BONED*
    dict(src=MI + 'typing_se.mp3', seg=2, off=0.05, len=0.90, vol=0.34),        # *HIT AND RUN*
    dict(src=MI + 'awkward-cricket-sound-effect.mp3', seg=3, off=1.55, len=1.20, vol=0.36),  # "super awkward"
    dict(src=MI + 'camera_flash.mp3', seg=5, off=0.0, len=0.45, vol=0.35),      # ending flash
]
AUTO_FX = False
AUTO_SFX = False
