"""Marlon x Natural Diamonds (Botswana trip, Reach campaign) -> mb1:
'Marlon finds out why students in Botswana get free education' (vlog 17:58.00-18:26.06, University of Botswana radio studio).

Campaign rules (reachclipping.com/Marlon + IMPORTANT INFO doc):
- Priority moment 17:30 (university interview on diamond-funded education); Marlon on screen and in the hook text.
- NO logos of any kind (no watermark), no lab-grown mentions, no sensational/misleading hook: the hook restates what the student says.
- Verbatim captions (wording cross-checked with whisper small/medium/large-v3).
- No added copyrighted music (campaign flags uncleared audio): MUSIC = None, voice only + pack SFX.
- B-roll on "really nice campus" = the same vlog's campus walk (1:54-1:57), no third-party branding.
- deagzzz kit (LEMON MILK Bold captions, vipfx CC/transitions/shakes, pack SFX), zero FX/SFX in the first second.
"""

NAME = 'mb1'
SRC = 'footage/marlon_bw/vlog.mp4'
SRC_STATIC = 'xs/mb1_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'deagzzz'
GRADE_AUTO = True
GRADE_EXTRA = 'vibrance=intensity=0.45,eq=saturation=1.35'  # grey foam studio reads under the deagzzz sat range
STEMS = [('footage/marlon_bw/mb1_stem.wav', 1070.0, 42.0)]
WORDS = [('footage/marlon_bw/mb1.words.json', 0.0)]
CENSOR = {}
FIX = {}
MUSIC = None

COLORS = {
    'FUN FACT': 'yellow:italic',
    'GOOD MAJORITY': 'yellow:italic',
    'FREE EDUCATION': 'green:italic',
    'DIAMOND SALES': 'cyan:italic',
    'BECAUSE OF THAT': 'yellow:italic',
    'CRAZY': 'red_outline',
    'COMPUTER ROOM': 'cyan:italic',
    'MACBOOKS': 'green:italic',
    'NICE CAMPUS': 'green:italic',
    'NICE UNIVERSITY': 'yellow:italic',
    'DIAMONDS FUNDING': 'cyan:italic',
    'SICK': 'red_outline',
}
LINE_CHARS = 18
MAX_WORDS = 6
BREAK_BEFORE = ['LIKE, I', "LIKE I DON'T", 'BUT A', 'AND ESPECIALLY', 'WE GET', 'MAINLY', "I'M HERE", "THAT'S CRAZY", 'AND ALSO', 'AND IT WAS', 'SO I DID']
CAP_Y = 1400
CAP_STYLE = dict(preset='vipfx_text', size=72)

DUCK = False
SFX_NORM = True
G, R, Y, C = '#16f014', '#ff1f14', '#fdf418', '#24eeff'
AY = 1230
ENTER = [None]

STU = (400, 440)    # student host (left, headphones) — source px
MAR = (1720, 430)   # Marlon (right, blue jersey) — source px

SEGS = [
    dict(
        aud=[(1078.00, 1106.06, 'pin_in', 'pin_out')],
        v=[
            ('sync', STU[0], STU[1], 1.05, 2.10),        # 0.00 student: "And I actually just wanted to throw in a fun fact for you."
            ('sync', STU[0], STU[1], 1.16, 1.20),        # 2.10 punch: "Like, I don't know if you know this,"
            ('sync', MAR[0], MAR[1], 1.08, 1.80),        # 3.30 Marlon listening: "but a good majority of the students here,"
            ('sync', STU[0], STU[1], 1.15, 1.52),        # 5.10 student: "and especially students in general,"
            ('sync', STU[0], STU[1], 1.20, 1.28),        # 6.62 punch: "we get free education here."
            ('sync', MAR[0], MAR[1], 1.12, 0.85),        # 7.90 Marlon: "I heard it, bro."
            ('sync', STU[0], STU[1], 1.10, 0.87),        # 8.75 student: "Mainly because of"
            ('sync', STU[0], STU[1], 1.18, 1.73),        # 9.62 punch: "the diamond sales the country has going on."
            ('sync', STU[0], STU[1], 1.12, 1.80),        # 11.35 "Yeah, but they're really getting us right, man."
            ('sync', STU[0], STU[1], 1.22, 1.15),        # 13.15 punch: "I'm here because of that."
            ('sync', MAR[0], MAR[1], 1.10, 1.55),        # 14.30 Marlon: "That's crazy. Yeah, I heard about it bro."
            ('sync', MAR[0], MAR[1], 1.25, 1.55),        # 15.85 punch: "And also like I walked by the"
            ('sync', MAR[0], MAR[1], 1.10, 2.00),        # 17.40 "was it the computer room?"
            ('sync', MAR[0], MAR[1], 1.28, 2.40),        # 19.40 punch: "and it was like full of MacBooks and everything. Yeah,"
            (117.10, 1130, 540, 1.00, 1.18),             # 21.80 B-roll: Marlon walking past the dorms — "like it's a nice university,"
            (115.55, 860, 540, 1.00, 1.17),             # 22.98 B-roll: campus lawn walk — "like a really nice campus."
            ('sync', MAR[0], MAR[1], 1.10, 1.45),        # 24.15 Marlon: "You know what I mean? So I did hear about"
            ('sync', MAR[0], MAR[1], 1.30, 1.08),        # 25.60 punch: "the diamonds funding all that."
            ('sync', MAR[0], MAR[1], 1.16, None),        # 26.68 "That's sick. Yeah, it's very, very sick."
        ],
        enter=[None, 'punch', None, None, 'punch', None, None, 'punch', None, 'punch', None, 'punch', None, 'punch', None, None, None, 'punch', None],
        float=True,
        fx=[
            dict(kind='vipfx_cc', at=1.05, dur=27.0, mode='cc1', intensity=0.35),

            dict(kind='vipfx_trans', at=3.30, pack='bluegreen', n=6, opacity=0.90),

            # "we get FREE EDUCATION here" (student's shot)
            dict(kind='vipfx_shake2', at=6.90, dur=0.55, intensity=0.45),
            dict(kind='flash', at=6.90, dur=0.32, color=G, intensity=0.58),
            dict(kind='action', at=6.92, dur=0.95, text='*FREE EDUCATION*', color='green', preset='vipfx_text_scale', anim='vipfx', size=66, y=AY),

            dict(kind='vipfx_trans', at=7.90, pack='bluegreen', n=3, opacity=0.88),

            # "because of the DIAMOND SALES" (student's shot)
            dict(kind='vipfx_shake1', at=9.66, dur=0.65, intensity=0.48),
            dict(kind='flash', at=9.66, dur=0.34, color=C, intensity=0.60),
            dict(kind='action', at=9.68, dur=1.55, text='*DIAMOND SALES*', preset='vipfx_text_popup', anim='vipfx', size=66, y=AY),

            # "I'm here BECAUSE OF THAT" (student's shot)
            dict(kind='vipfx_shake2', at=13.20, dur=0.55, intensity=0.46),
            dict(kind='flash', at=13.20, dur=0.32, color=Y, intensity=0.60),
            dict(kind='action', at=13.22, dur=1.02, text="*I'M HERE BECAUSE OF THAT*", preset='vipfx_text_scale', anim='vipfx', size=56, y=AY),

            dict(kind='vipfx_trans', at=14.30, pack='bluegreen', n=8, opacity=0.90),
            dict(kind='vipfx_trans', at=21.80, pack='purplegold', n=5, opacity=0.88),

            # "the DIAMONDS FUNDING all that" (Marlon's shot)
            dict(kind='vipfx_shake1', at=25.72, dur=0.60, intensity=0.48),
            dict(kind='flash', at=25.72, dur=0.32, color=C, intensity=0.60),
            dict(kind='action', at=25.74, dur=0.90, text='*DIAMONDS FUNDING*', preset='vipfx_text_popup', anim='vipfx', size=62, y=AY),
        ],
    ),
]

GLOBAL_FX = [
    # Hook restates the student's words (good majority / free education / diamond sales); Marlon named on screen (campaign rule)
    dict(kind='title', f0=0, text='MARLON FINDS OUT WHY | STUDENTS IN ~BOTSWANA | GET ^FREE ^EDUCATION', color='yellow', preset='vipfx_text', size=58, y=188),
]

VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=VP + 'swoosh.mp3',        seg=0, off=3.25, ss=0.17, len=0.50, vol=0.34),
    dict(src=VP + 'swoosh_2.mp3',      seg=0, off=5.05, ss=0.16, len=0.48, vol=0.34),
    dict(src=VP + 'punch.mp3',         seg=0, off=6.86, ss=2.06, len=0.60, vol=0.34),
    dict(src=VP + 'whoosh_wind.mp3',   seg=0, off=7.85, ss=0.08, len=0.48, vol=0.32),
    dict(src=VP + 'swoosh.mp3',        seg=0, off=8.70, ss=0.17, len=0.46, vol=0.32),
    dict(src=VP + 'pop.mp3',           seg=0, off=9.62, ss=2.96, len=0.45, vol=0.32),
    dict(src=VP + 'camera_flash.mp3',  seg=0, off=13.16, ss=0.10, len=0.48, vol=0.30),
    dict(src=VP + 'swoosh_2.mp3',      seg=0, off=14.25, ss=0.16, len=0.48, vol=0.34),
    dict(src=VP + 'whoosh_wind.mp3',   seg=0, off=21.75, ss=0.08, len=0.50, vol=0.34),
    dict(src=VP + 'swoosh.mp3',        seg=0, off=24.10, ss=0.17, len=0.48, vol=0.32),
    dict(src=VP + 'correct_ding.mp3',  seg=0, off=25.68, ss=1.90, len=0.60, vol=0.32),
]
AUTO_FX = False
AUTO_SFX = 'deagzzz'
SFX_T2_GAP = 0.40
