"""Aspire with Emma Grede (IShowSpeed episode) -> a7: 'Speed has been barking since he was a kid'
(13:35.35-13:53.70 + 13:24.35-13:31.45). Unused moment (a1-a6 ranges excluded).

Full deagzzz "Limes Are Yellow" replica (user: copy the style fully, campaign rules still apply):
- head-tracked captions (CAP_TRACK): text sits under the speaker's face and follows it
- multi-font: LEMON MILK Bold for Speed, Montserrat ExtraBold (cyan) for Emma's lines, Fredoka for '???'
- red wash + anime speed lines on the hit word, B&W glitch flashback, emoji pops, whip cuts, blur-out outro card
- Speed Edits pack SFX (public/xs/sfx/se/: mouse_click, boom, whoosh, camera_shutter, shocked, ding)
Campaign: Aspire logo visible, verbatim captions, true hook, music under the voice.
"""

NAME = 'a7'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a7_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'deagzzz'
GRADE_AUTO = True
GRADE_EXTRA = 'rgbashift=rh=-2:bh=2,unsharp=5:5:1.0:5:5:0.0,curves=m=0/0 0.5/0.51 0.85/0.89 1/1'   # deagzzz edge fringe + extra clarity
STEMS = [('footage/aspire/a7_stem.wav', 800.0, 40.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {
    'BARKING': 'red_outline',
    'SINCE I WAS A KID': 'green:italic',
    'VIDEOS': 'yellow:italic',
    '11, 12 YEARS OLD': 'yellow:italic',
    '12 YEARS OLD': 'yellow:italic',
    'KIDDING ME': 'cyan',
    'WHO I WAS': 'green:italic',
    'EXPRESSIVE KID': 'green:italic',
    'DANCING': 'yellow:italic',
    'LAUGHING': 'yellow:italic',
    'PERSONALITY': 'red_outline',
    "IT'S JUST ME": 'green:italic',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = ["I'VE BEEN BARKING", 'I HAVE VIDEOS', 'WHEN I WAS', 'ARE YOU', 'DID YOUR', 'WHAT ARE', 'NO, IT', "IT'S JUST LIKE", 'I WAS JUST', 'ALWAYS', "IT'S JUST ME"]
CAP_Y = 1250
CAP_STYLE = dict(preset='vipfx_text', size=74)
CAP_TRACK = True
CAP_TRACK_RANGE = (400, 1500)

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/lil peep - nuts Slowed to perfection [most wanted vibe].mp3',
    start=30.0, rate=1.0, rel_db=-15, fade_out=0.6,
)
DUCK = True
SFX_NORM = True
G, R, Y, C = '#16f014', '#ff1f14', '#fdf418', '#24eeff'
ENTER = [None]

SP, EM, CU = 1020, 900, 960   # face fallbacks: Speed medium, Emma, Speed close-up (source px)

SEGS = [
    # 13:35.35-13:53.70 (source cuts at +5.63 Emma, +7.11 Speed, +8.57 Emma, +11.53 Speed, +17.62 Speed close-up)
    dict(
        aud=[(815.35, 833.70, 'pin_in', 'pin_out')],
        v=[
            ('sync', 'face', 420, 1.06, 2.05, SP),   # 0.00 "I've been the same ever since I was a kid."
            ('sync', 'face', 420, 1.26, 1.35, SP),   # 2.05 "I've been barking since I was a kid."
            ('sync', 'face', 420, 1.12, 1.00, SP),   # 3.40 "I have videos of me"
            ('sync', 'face', 420, 1.30, 1.23, SP),   # 4.40 "barking when I was 11, 12 years old." (B&W flashback)
            ('sync', 'face', 380, 1.08, 1.48, EM),   # 5.63 Emma laughing: "Are you kidding me?"
            ('sync', 'face', 420, 1.12, 1.46, SP),   # 7.11 "Yeah. It's just like-"
            ('sync', 'face', 380, 1.06, 1.40, EM),   # 8.57 Emma: "Did your parents go like,"
            ('sync', 'face', 380, 1.24, 1.56, EM),   # 9.97 Emma: "what are you doing?"
            ('sync', 'face', 420, 1.08, 1.27, SP),   # 11.53 "No, it was just not,"
            ('sync', 'face', 420, 1.22, 1.80, SP),   # 12.80 "it's just like who I was. I was just an expressive kid,"
            ('sync', 'face', 420, 1.30, 1.60, SP),   # 14.60 "always dancing,"
            ('sync', 'face', 420, 1.12, 1.42, SP),   # 16.20 "always was just laughing,"
            ('sync', 'face', 400, 1.04, None, CU),   # 17.62 close-up
        ],
        enter=[None, 'punch', None, 'bw', None, None, None, 'punch', None, 'punch', 'punch', None, None],
        float=True,
        fx=[
            dict(kind='vipfx_cc', at=1.05, dur=17.3, mode='cc1', intensity=0.30),
            # "BARKING": Limes 'HEY!' hit = red wash + anime speed lines + shake
            dict(kind='wash', at=2.05, dur=0.55, color=R, intensity=1.0),
            dict(kind='speedlines', at=2.05, dur=0.50, intensity=1.0),
            dict(kind='vipfx_shake2', at=2.05, dur=0.50, intensity=0.55),
            dict(kind='emoji', at=2.30, dur=1.05, src='xs/emoji/dog-face_1f436.png', size=240, x=800, y=600, glowColor='rgba(255,60,40,0.9)'),
            # "11, 12 years old": B&W glitch flashback (Limes 9.75 s)
            dict(kind='glitch', at=4.40, dur=0.30),
            dict(kind='whiteflash', at=4.40, dur=0.18),
            # Emma laughing: '???' Fredoka + crying-laughing emoji
            dict(kind='whipblur', at=5.63, dur=0.22),
            dict(kind='action', at=5.70, dur=1.35, text='???', color='yellow', font='fredoka', anim='pop', size=96, y=430, x=380, italic=False),
            dict(kind='emoji', at=6.05, dur=1.00, src='xs/emoji/loudly-crying-face_1f62d.png', size=210, x=790, y=560),
            # Emma: "what are you doing?" punch
            dict(kind='vipfx_shake1', at=9.97, dur=0.55, intensity=0.45),
            dict(kind='whipblur', at=11.53, dur=0.22),
            # "always dancing"
            dict(kind='flash', at=14.60, dur=0.30, color=Y, intensity=0.55),
            dict(kind='emoji', at=15.05, dur=1.10, src='xs/emoji/man-dancing_1f57a.png', size=240, x=790, y=600, glowColor='rgba(255,240,90,0.9)'),
            dict(kind='whipblur', at=17.62, dur=0.20),
        ],
    ),
    # 13:24.35-13:28.70 "I would just say Speed is just my personality. It's just me."
    dict(
        aud=[(803.45, 808.70, 'pin_in', 'pin_out')],
        v=[
            ('sync', 'face', 420, 1.08, 2.55, SP),
            ('sync', 'face', 420, 1.28, None, SP),
        ],
        enter=[None, 'punch'],
        float=True,
        fx=[
            dict(kind='whipblur', at=0.0, dur=0.22),
            dict(kind='vipfx_cc', at=0.0, dur=5.25, mode='cc1', intensity=0.30),
            dict(kind='wash', at=2.57, dur=0.55, color=G, intensity=0.9),
            dict(kind='vipfx_shake2', at=2.57, dur=0.45, intensity=0.45),
        ],
    ),
    # 13:28.72-13:31.45 "They're like the same person." -> deagzzz outro card (blur/dim, *TEXT* + emojis), no captions
    dict(
        aud=[(808.72, 811.45, 'pin_in', 'pin_out')],
        v=[(833.10, 'face', 400, 1.10, None, CU)],
        nocaps=True,
        fx=[
            dict(kind='outro', at=0.0, dur=2.73),
            dict(kind='emoji', at=0.25, dur=2.40, src='xs/emoji/loudly-crying-face_1f62d.png', size=200, x=420, y=880),
            dict(kind='emoji', at=0.32, dur=2.33, src='xs/emoji/dog-face_1f436.png', size=200, x=660, y=880),
            dict(kind='action', at=0.30, dur=2.35, text='*SAME PERSON*', color='yellow', font='montserrat', anim='pop', size=86, y=930, italic=False, glowColor='#ff1f14'),
        ],
    ),
]

GLOBAL_FX = [
    # Text hook (true: "I've been barking since I was a kid")
    dict(kind='title', f0=0, text='SPEED HAS BEEN ^BARKING | SINCE HE WAS A ~KID', color='yellow', preset='vipfx_text', size=62, y=188),
    # Required Aspire with Emma Grede logo
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=755, y=56, width=280, opacity=0.95, boost=True),
]

SE = 'public/xs/sfx/se/'
SFX = [
    dict(src=SE + 'boom.mp3',           seg=0, off=2.00, len=1.20, vol=0.42),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=1.96, len=0.17, vol=0.40),
    dict(src=SE + 'mouse_click.mp3',    seg=0, off=3.40, len=0.21, vol=0.45),
    dict(src=SE + 'camera_shutter.mp3', seg=0, off=4.36, len=0.46, vol=0.42),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=5.56, len=0.17, vol=0.40),
    dict(src=SE + 'shocked.mp3',        seg=0, off=5.70, len=1.10, vol=0.30),
    dict(src=SE + 'mouse_click.mp3',    seg=0, off=8.57, len=0.21, vol=0.45),
    dict(src=SE + 'punch.mp3',          seg=0, off=9.95, len=0.41, vol=0.36),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=11.48, len=0.17, vol=0.40),
    dict(src=SE + 'mouse_click.mp3',    seg=0, off=12.80, len=0.21, vol=0.45),
    dict(src=SE + 'ding.mp3',           seg=0, off=14.58, len=0.86, vol=0.32),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=17.56, len=0.17, vol=0.40),
    dict(src=SE + 'whoosh.mp3',         seg=1, off=-0.06, len=0.17, vol=0.40),
    dict(src=SE + 'mouse_click.mp3',    seg=1, off=2.55, len=0.21, vol=0.45),
    dict(src=SE + 'pop.mp3',            seg=1, off=2.57, len=0.21, vol=0.40),
    dict(src=SE + 'boom.mp3',           seg=2, off=0.20, len=1.50, vol=0.40),
]
AUTO_FX = False
AUTO_SFX = 'deagzzz'
SFX_T2_GAP = 0.70
CAP_OVERRIDES = [
    dict(t0=6.30, t1=7.05, font='montserrat', color='cyan'),     # Emma: "Are you kidding me?"
    dict(t0=7.95, t1=11.05, font='montserrat', color='cyan'),    # Emma: "Did your parents go like, what are you doing?"
]
