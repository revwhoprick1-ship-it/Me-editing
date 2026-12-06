"""TJR Miami vlog -> tjr6: Brez boxing 'they try to come in on me... pause' + TJR losing it (Neon11 rank #2).
Style: deagzzz refs (footage/deagzzz2, spec analysis/neon10/SPEC.md): se_text1 Lemon Milk captions (centre, head-tracked on short
off-centre lines), colour washes, flashes, *ACTION* text (top typewriter / mid pop / follows the head), vine boom / bell / fahh /
awkward / camera shutter, and the deagzzz ending (flash + blur-in + sepia CC + vignette + flicker + shake + zoom + 😭 + red text + fade).
TJR campaign: no logos, #TJR in caption. No pop-up images. Every shot shows a person. Cuts only in silent gaps.
"""
NAME = 'tjr6'
SRC = 'footage/miami/miami1080.mp4'
SRC_STATIC = 'xs/tjr6_g/00.mp4'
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
STEMS = [('footage/miami/tjr6_stem.wav', 2470.0, 30.0)]
WORDS = [('footage/miami/tjr6.words.json', 0.0)]
CENSOR = {'FUCK?': 'F*CK?', 'FUCK': 'F*CK'}
FIX = {}
COLORS = {'WEIGHT CLASS.': '#FFFF24', 'LONGER,': '#29FFFD', 'OUTSIDE': '#29FFFD', 'COME IN ON ME.': '#EE21D7', 'PAUSE.': '#EE0006',
          'CRAZY!': '#FFFF24', 'F*CK?': '#EE0006', 'COME IN ON YOU': '#EE21D7', 'INSANE!': '#EE0006', 'SMALLER GUYS?': '#EE0006', 'HOLY SMOKES!': '#24FF18'}
LINE_CHARS = 16
MAX_WORDS = 3
BREAK_BEFORE = ["I'M WAY", 'SO LIKE', 'AND THEY', 'COME IN', 'PAUSE', 'YO,', 'WHAT THE', 'COME IN ON YOU', 'IS INSANE', 'YEAH, JEEZ', 'THE SMALLER', 'HOLY']
CAP_Y = 945
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=74, shine=0.95)
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # user's caption presets (L3 Color Change + moving Shine)
CAP_TRACK = 'deagzzz'
CAP_TRACK_GAP = 40
CAP_TRACK_RANGE = (420, 1560)

MUSIC = dict(src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
             start=8.0, rate=1.0, rel_db=-8.0, fade_out=0.05, cut=dict(seg=1, off=0.0))
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD', '#EE21D7'
Z = 0.84
TOPY = 390                     # top narrative *ACTION* (ref y=150 @1080x1440)
MIDY = 1080                    # mid reaction *ACTION* (kept clear of the centred captions)
ENTER = [None]

# whip pans: measured head x (YuNet, every 0.1 s src) so the frame never lands on an empty wall
WA = [862, 837, 697, 487, 1435, 1229, 1114, 1037, 420, 400, 459, 611]                       # src 2482.3-2483.5
WB = [1124, 1108, 994, 957, 917, 880, 914, 945, 983, 1036, 1131, 1201, 1346, 1460, 1587, 362, 362, 362, 435, 557]  # 2490.6-2492.6
def WHIP(xs):
    return [('sync', min(1558, max(362, x)), 420, Z, 0.1, min(1558, max(362, x))) for x in xs]

SEGS = [
    dict(aud=[(2475.53, 2493.80, 'pin_in', 'pin_out')], v=([('sync', 'face', 420, Z, 6.77, 960)] + WHIP(WA) + [('sync', 'face', 420, Z, 2.70, 960), ('sync', 520, 420, Z, 0.28, 520),
       ('sync', 1250, 420, Z, 0.45, 1250), ('sync', 'face', 420, Z, 3.67, 960)] + WHIP(WB) + [('sync', 'face', 420, Z, None, 960)]), float=False, fx=[
        dict(kind='vipfx_cc', at=1.0, dur=17.2, mode='cc1', intensity=0.55),
        dict(kind='flash', at=1.78, dur=0.32, color=Y, intensity=0.45),
        dict(kind='wash', at=8.30, dur=0.42, color=PK, intensity=0.75),
        dict(kind='poori_zoom', at=8.30, dur=0.4, fromScale=1.0, toScale=1.12, mode='snap'),
        dict(kind='vipfx_shake1', at=9.30, dur=0.4, intensity=0.35),
        dict(kind='action', at=9.32, dur=1.0, text='*INSTANT REGRET*', preset='vipfx_text_realization', anim='vipfx', size=58, follow=True, y=MIDY),
        dict(kind='vipfx_trans', at=10.27, pack='purplegold', n=4, opacity=0.9),
        dict(kind='whiteflash', at=10.45, dur=0.12),
        dict(kind='wash', at=10.90, dur=0.38, color=Y, intensity=0.7),
        dict(kind='action', at=11.0, dur=1.05, text='*TJR LOST IT*', preset='vipfx_text_money', anim='vipfx', size=60, y=MIDY),
        dict(kind='wash', at=12.85, dur=0.4, color=PK, intensity=0.65),
        dict(kind='action', at=15.55, dur=1.6, text='*IT GOT WORSE*', preset='vipfx_text_scale', anim='vipfx', size=58, y=TOPY),
        dict(kind='wash', at=16.30, dur=0.45, color=R, intensity=0.85),
        dict(kind='vipfx_shake2', at=16.30, dur=0.45, intensity=0.45),
        dict(kind='flash', at=17.40, dur=0.34, color=G, intensity=0.55),
    ]),
    # ENDING (ref_leaked): ~6.4x slow-mo of the laughing beat + deagzzz ending preset
    dict(aud=[], tail=2.25, v=[(2493.45, 'face', 420, Z, None, 960)], slowmo=6.4, nocaps=True, fx=[
        dict(kind='deagend', at=0.0, dur=2.25),
        dict(kind='overlay', at=0.0, dur=2.25, src='xs/overlays/snow.mp4', opacity=0.32),
        dict(kind='deagend_text', at=0.0, dur=2.25, src='xs/emoji/loudly-crying-face_1f62d.png', text='*NO COMING BACK FROM THAT*', size=58, y=952),
    ]),
]

GLOBAL_FX = [
    dict(kind='barhook', mode='top', f0=0, y=240, size=200, width=70, from_=4.5, flicker=0.8,
         text="HE REGRETTED THIS|IN FRONT OF {red:TJR}"),
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=MI + 'vine_boom.mp3', seg=0, off=8.26, len=1.0, vol=0.55),
    dict(src=VP + 'awkward_anime.mp3', seg=0, off=9.30, len=1.5, vol=0.45),
    dict(src=MI + 'whoosh_fast.mp3', seg=0, off=10.16, len=0.45, vol=0.40),
    dict(src=MI + 'camera_shutter.mp3', seg=0, off=10.42, len=0.5, vol=0.50),
    dict(src=MI + 'bell.mp3', seg=0, off=12.86, len=0.9, vol=0.42),
    dict(src=MI + 'typing_se.mp3', seg=0, off=15.55, len=0.8, vol=0.30),
    dict(src=MI + 'vine_boom.mp3', seg=0, off=16.26, len=1.0, vol=0.55),
    dict(src=MI + 'fahh.mp3', seg=0, off=17.40, len=1.0, vol=0.50),
    dict(src=MI + 'end_phonk_drop.mp3', seg=1, off=0.0, len=2.25, vol=0.80),
    dict(src=MI + 'camera_flash.mp3', seg=1, off=0.0, len=0.5, vol=0.45),
    dict(src=MI + 'vine_boom.mp3', seg=1, off=0.0, len=1.0, vol=0.45),
]
AUTO_FX = False
AUTO_SFX = False
CAP_OVERRIDES = []
