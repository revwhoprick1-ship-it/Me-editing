"""TJR Miami vlog -> tjr7: van debate, Adin Ross says cigs boost testosterone, TJR: 'I'd rather boost my test and get lung cancer.
I'll be jacked.' (Neon11 rank #3). Same deagzzz build as tjr6. Two-shots framed wide (z=0.75) so TJR stays in frame.
"""
NAME = 'tjr7'
SRC = 'footage/miami/miami1080.mp4'
SRC_STATIC = 'xs/tjr7_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = True
HEAD_Y = 700                   # eyes ~ y 24-34% of the 3:4 frame (neon10 SPEC 8)
GRADE = 'eq=contrast=1.05:saturation=1.06:gamma=1.02,unsharp=5:5:0.6'
GRADE_AUTO = False
ALLOW_EARLY_FX = True
STEMS = [('footage/miami/tjr7_stem.wav', 218.0, 30.0)]
WORDS = [('footage/miami/tjr7.words.json', 0.0)]
CENSOR = {'FUCK?': 'F*CK?', 'FUCK': 'F*CK'}
FIX = {}
COLORS = {'HEALTHY': '#24FF18', 'RED 40,': '#EE0006', 'CRUMBL COOKIES,': '#FFFF24', 'CIGARETTES!': '#EE0006', 'CIGS?': '#EE0006',
          'EDGE OFF!': '#29FFFD', 'SO SIMPLE.': '#29FFFD', 'TESTOSTERONE!': '#EE21D7', 'LUNG CANCER!': '#EE0006', "DOESN'T!": '#EE0006',
          'BOOST MY TEST': '#24FF18', 'LUNG CANCER.': '#EE0006', 'JACKED.': '#24FF18'}
LINE_CHARS = 16
MAX_WORDS = 3
BREAK_BEFORE = ['WE DID', 'AND AS', 'THEY HAD', 'CRUMBL', 'CIGARETTES', 'WE HAD', 'WHAT,', 'NO, WELL', 'OH, REALLY', 'YEAH, PERFECT', "IT'S SO", 'WHY?',
                'IT BOOSTS', 'TESTOSTERONE', 'YOU GET', "IT DOESN'T", 'OH,', "I'D RATHER", 'BOOST', 'AND GET', "I'LL BE"]
CAP_Y = 945
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=74, shine=0.95)
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # user's caption presets (L3 Color Change + moving Shine)
CAP_TRACK = 'deagzzz'
CAP_TRACK_GAP = 40
CAP_TRACK_RANGE = (420, 1560)

MUSIC = dict(src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
             start=40.0, rate=1.0, rel_db=-8.0, fade_out=0.05, cut=dict(seg=1, off=0.0))
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD', '#EE21D7'
Z = 0.84
TOPY = 390                     # top narrative *ACTION* (ref y=150 @1080x1440)
MIDY = 1080                    # mid reaction *ACTION* (kept clear of the centred captions)
ENTER = [None]

SEGS = [
    dict(aud=[(221.68, 244.95, 'pin_in', 'pin_out')], v=[
        ('sync', 1150, 420, Z, 2.72, 1150),                 # Santa Cruz talking (TJR behind)
        ('sync', 820, 420, Z, 2.00, 820),                   # cutaway: TJR behind the Crumbl box
        ('sync', 1035, 470, 0.75, 7.00, 1035),              # Adin (chef hat) + TJR two-shot
        ('sync', 1200, 420, Z, 5.60, 1200),                 # Santa Cruz 'it's so simple' / Adin off-screen 'testosterone'
        ('sync', 1030, 440, 0.75, None, 1030),              # Adin + TJR two-shot -> 'I'll be jacked'
    ], float=False, fx=[
        dict(kind='vipfx_cc', at=1.0, dur=22.2, mode='cc1', intensity=0.55),
        dict(kind='vipfx_trans', at=2.72, pack='bluegreen', n=4, opacity=0.9),
        dict(kind='action', at=2.78, dur=1.6, text='*CAUGHT*', preset='vipfx_text_stroke', anim='vipfx', size=62, follow=True, y=MIDY),
        dict(kind='wash', at=4.13, dur=0.4, color=R, intensity=0.75),
        dict(kind='flash', at=6.90, dur=0.34, color=C, intensity=0.55),
        dict(kind='action', at=8.0, dur=1.7, text='*THE VAN DEBATE*', preset='vipfx_text_popup', anim='vipfx', size=56, y=TOPY),
        dict(kind='vipfx_trans', at=11.72, pack='purplegold', n=5, opacity=0.9),
        dict(kind='vipfx_trans', at=17.32, pack='bluegreen', n=6, opacity=0.9),
        dict(kind='wash', at=17.37, dur=0.45, color=PK, intensity=0.8),
        dict(kind='poori_zoom', at=17.37, dur=0.4, fromScale=1.0, toScale=1.10, mode='snap'),
        dict(kind='action', at=17.42, dur=1.0, text='*BRO SCIENCE*', preset='vipfx_text_texture', anim='vipfx', size=60, y=MIDY),
        dict(kind='wash', at=18.47, dur=0.4, color=R, intensity=0.8),
        dict(kind='vipfx_shake1', at=18.47, dur=0.4, intensity=0.4),
        dict(kind='flash', at=20.56, dur=0.34, color=G, intensity=0.6),
        dict(kind='wash', at=21.97, dur=0.45, color=R, intensity=0.85),
        dict(kind='vipfx_shake2', at=21.97, dur=0.45, intensity=0.45),
        dict(kind='flash', at=22.98, dur=0.34, color=G, intensity=0.7),
    ]),
    # ENDING: freeze on TJR after 'I'll be jacked' + deagzzz ending preset
    dict(aud=[], tail=2.25, v=[(244.85, 1030, 440, 0.75, None, 1030)], freeze='first', nocaps=True, fx=[
        dict(kind='deagend', at=0.0, dur=2.25),
        dict(kind='overlay', at=0.0, dur=2.25, src='xs/overlays/snow.mp4', opacity=0.32),
        dict(kind='deagend_text', at=0.0, dur=2.25, src='xs/emoji/skull-and-crossbones_2620-fe0f.png', text='*PRIORITIES LOCKED IN*', size=60, y=952),
    ]),
]

GLOBAL_FX = [
    dict(kind='barhook', mode='top', f0=0, y=240, size=200, width=70, from_=4.5, flicker=0.8,
         text="TJR CHOSE {green:MUSCLE}|OVER HIS {red:LUNGS}"),
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=MI + 'camera_shutter.mp3', seg=0, off=2.70, len=0.5, vol=0.50),
    dict(src=MI + 'vine_boom.mp3', seg=0, off=4.10, len=1.0, vol=0.50),
    dict(src=MI + 'bell.mp3', seg=0, off=6.88, len=0.9, vol=0.40),
    dict(src=MI + 'typing_se.mp3', seg=0, off=8.0, len=0.9, vol=0.28),
    dict(src=MI + 'whoosh_fast.mp3', seg=0, off=11.62, len=0.45, vol=0.36),
    dict(src=MI + 'vine_boom.mp3', seg=0, off=17.33, len=1.0, vol=0.55),
    dict(src=MI + 'wrong.mp3', seg=0, off=18.45, len=0.7, vol=0.40),
    dict(src=VP + 'awkward_anime.mp3', seg=0, off=20.56, len=1.4, vol=0.42),
    dict(src=MI + 'vine_boom.mp3', seg=0, off=21.93, len=1.0, vol=0.55),
    dict(src=MI + 'fahh.mp3', seg=0, off=22.98, len=1.0, vol=0.50),
    dict(src=MI + 'end_phonk_drop.mp3', seg=1, off=0.0, len=2.25, vol=0.80),
    dict(src=MI + 'camera_flash.mp3', seg=1, off=0.0, len=0.5, vol=0.45),
    dict(src=MI + 'vine_boom.mp3', seg=1, off=0.0, len=1.0, vol=0.45),
]
AUTO_FX = False
AUTO_SFX = False
CAP_OVERRIDES = []
