"""iShowSpeed DEFEATS The Prowler | JAMAL GREEN APPLE -> prowler (Neon Task 12 full deagzzz clone).
Style: measured 1:1 from 13 deagzzz references (footage/deag3/* + footage/deagzzz2/*, spec analysis/neon12/STYLE.md):
- Zero white top bar (no BarHook), zero random pack optical flares, zero empty frames, zero stream chat/UI visible.
- Clean upright LEMON MILK Bold captions (se_text1) centered at y=50%, with mouth/side-tracked quotes for 2nd speaker,
  se_text4 red+white stroke on big scream, top-center Bold Italic typewriter *ACTION* text, glowing callout circles,
  floating red '???' alert, colour washes (red/green/magenta), white flashes, B&W dip, anime speedlines on final scream,
  and the exact deagzzz ending (flash + blur-in + sepia CC + vignette + flicker + shake + zoom + snow + 😭 + red text + phonk drop + fade).
"""
NAME = 'prowler'
SRC = 'footage/prowler/src.mp4'
SRC_STATIC = 'xs/prowler_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1015                      # crops out bottom YouTube sub badge (y >= 1020)
FPS = 30
CROP_PAD = 240                 # 1080x1440 3:4 visible frame inside 1080x1920 canvas
TRACK = 'shots'
HEAD_FOLLOW = False            # explicit measured framing so we never show stream chat (x>=1600) or empty sidewalk
# Nighttime outdoor Speed grade calibrated against twice_weight.mp4 (crisp lifted faces, clean shadows, natural color)
GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0.015 0.12/0.115 0.45/0.51 0.80/0.89 1/1',eq=contrast=1.08:saturation=1.10:gamma=1.06,unsharp=7:7:0.65:5:5:0.0"
GRADE_AUTO = False
ALLOW_EARLY_FX = True

STEMS = [('footage/prowler/prowler_stem.wav', 0.0, 66.0)]
WORDS = [('footage/prowler/prowler.words.json', 0.0)]
CENSOR = {}
FIX = {}

COLORS = {
    'KILLED': '#EE0006',
    'DAD.': '#FFFF24',
    'WHY?': '#FFFF24',
    'DEAD.': '#EE0006',
    'WHAT': '#FFFF24',
    'DO?': '#FFFF24',
    'GUY,': '#29FFFD',
    'MAN?': '#29FFFD',
    'SORRY.': '#FFFF24',
    'UNCLE AARON?': '#EE21D7',
    'UNCLE AARON!!': '#EE0006',
    'SOME HELP!': '#FFFF24',
    'HELP?': '#FFFF24',
    'PLEASE!': '#EE0006',
    'UNCLE AARON,': '#EE0006',
    'THE WHOLE TIME!': '#EE21D7',
    'YOU?': '#EE0006',
    'GREEN APPLES.': '#24FF18',
}

LINE_CHARS = 16
MAX_WORDS = 4
BREAK_BEFORE = ['UNCLE', 'IT WAS', 'THE WHOLE', 'SOMEBODY', "I'M HERE", 'COME ON', 'GREEN']
CAP_Y = 945                    # visible y = 705 (49% of 1080x1440 3:4 frame)
CAP_STYLE = dict(preset='se_text1', size=66, shine=0.0)
CAP_TRACK = False              # explicit clean placement + CAP_OVERRIDES for off-center 2nd speaker

MUSIC = dict(
    src='public/music/joyful-chess-slowed.mp3',
    start=10.0, rate=1.0, rel_db=-8.5, fade_out=0.05,
    cut=dict(seg=13, off=0.0),
)
DUCK = True
SFX_NORM = True

G, R, Y, C, PK = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD', '#EE21D7'
TOPY = 384                     # visible y = 144 (10.0% of 1440h — exact ref *PERFORMING TRICKS* / *WAIT FOR IT*)
ENTER = [None]

SEGS = [
    # 0: 0.85-2.28 (1.43s, t=0.00-1.43) "You killed my dad." — Speed walks out over knocked-out Prowler
    dict(aud=[(0.85, 2.28, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 680], [1.43, 780]], 505, 0.78, None)],
         zoom=0.06, fx=[
             dict(kind='flash', at=0.31, dur=0.30, color=R, intensity=0.38),
         ]),
    # 1: 5.10-5.85 (0.75s, t=1.43-2.18) "Why?" — punch-in on Speed standing over Prowler
    dict(aud=[(5.10, 5.85, 'pin_in', 'pin_out')],
         v=[('sync', 795, 480, 0.84, None)],
         zoom=0.05, fx=[]),
    # 2: 7.20-8.38 (1.18s, t=2.18-3.36) "Now you're dead." — side angle Speed + Prowler
    dict(aud=[(7.20, 8.38, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 720], [1.18, 820]], 500, 0.78, None)],
         zoom=0.05, fx=[
             dict(kind='wash', at=0.78, dur=0.38, color=R, intensity=0.68),
             dict(kind='vipfx_shake1', at=0.78, dur=0.35, intensity=0.32),
         ]),
    # 3: 9.25-10.30 (1.05s, t=3.36-4.41) "What do I do?"
    dict(aud=[(9.25, 10.30, 'pin_in', 'pin_out')],
         v=[('sync', 780, 490, 0.82, None)],
         zoom=0.05, fx=[]),
    # 4: 15.10-16.85 (1.75s, t=4.41-6.16) "Who is this guy, man?" — Speed confused, red ??? above head
    dict(aud=[(15.10, 16.85, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 710], [1.75, 760]], 485, 0.84, None)],
         zoom=0.06, fx=[
             dict(kind='alert', at=0.20, dur=1.40, text='???', color=R, size=66, x=540, y=410, rot=4),
         ]),
    # 5: 21.40-22.70 (1.30s, t=6.16-7.46) "Sorry." — dramatic overhead crane shot
    dict(aud=[(21.40, 22.70, 'pin_in', 'pin_out')],
         v=[('sync', 1070, 500, 0.82, None)],
         zoom=0.06, fx=[
             dict(kind='whiteflash', at=0.0, dur=0.16),
         ]),
    # 6: 24.60-28.35 (3.75s, t=7.46-11.21) Unmasks Prowler -> close-up on stunned Uncle Aaron -> "Uncle Aaron?"
    dict(aud=[(24.60, 28.35, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 1020], [2.20, 900]], 520, 0.82, 2.20),
            ('sync', [[0.0, 900], [1.55, 790]], 540, 0.86, None)],
         zoom=0.05, fx=[
             dict(kind='action', at=0.15, dur=1.75, text='*UNMASKS HIM*', color=Y, anim='type', italic=True, size=62, y=TOPY),
             dict(kind='whiteflash', at=2.65, dur=0.16),
             dict(kind='circle', at=2.72, dur=1.00, keys=[[0.0, 880, 620], [0.55, 865, 585], [1.0, 790, 540]], rx=108, ry=116, color='#ff1f1f'),
         ]),
    # 7: 30.85-32.45 (1.60s, t=11.21-12.81) "UNCLE AARON!!" — huge scream
    dict(aud=[(30.85, 32.45, 'pin_in', 'pin_out')],
         v=[('sync', 1075, 475, 0.86, None)],
         zoom=0.06, fx=[
             dict(kind='wash', at=0.47, dur=0.48, color=R, intensity=0.80),
             dict(kind='vipfx_shake1', at=0.47, dur=0.45, intensity=0.45),
         ]),
    # 8: 44.65-46.12 (1.47s, t=12.81-14.28) "Somebody get some help!"
    dict(aud=[(44.65, 46.12, 'pin_in', 'pin_out')],
         v=[('sync', 965, 480, 0.82, None)],
         zoom=0.05, fx=[]),
    # 9: 46.85-54.60 (7.75s, t=14.28-22.03) Overhead ("Is there help?" / "I'm here!") -> Ground cut -> "Uncle Aaron, it was you the whole time!"
    dict(aud=[(46.85, 54.60, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 1060], [2.05, 1140]], 500, 0.78, 2.05),   # exact source cut at 48.90s
            ('sync', [[0.0, 990], [2.5, 955], [5.70, 945]], 490, 0.76, None)],
         zoom=0.04, fx=[
             dict(kind='flash', at=0.95, dur=0.30, color=G, intensity=0.45),
             dict(kind='whiteflash', at=2.05, dur=0.14),
             dict(kind='wash', at=5.67, dur=0.44, color=PK, intensity=0.72),
             dict(kind='vipfx_shake1', at=5.67, dur=0.38, intensity=0.35),
         ]),
    # 10: 55.60-56.35 (0.75s, t=22.03-22.78) "How?" — dramatic B&W reaction dip
    dict(aud=[(55.60, 56.35, 'pin_in', 'pin_out')],
         v=[('sync', 1030, 470, 0.84, None)],
         bw=True, zoom=0.05, fx=[]),
    # 11: 57.45-58.55 (1.10s, t=22.78-23.88) "How could you?"
    dict(aud=[(57.45, 58.55, 'pin_in', 'pin_out')],
         v=[('sync', 1030, 470, 0.86, None)],
         zoom=0.06, fx=[
             dict(kind='whiteflash', at=0.0, dur=0.14),
         ]),
    # 12: 60.65-64.55 (3.90s, t=23.88-27.78) Green Apple Reveal -> "Green apples." -> "AAAAAHHH!!"
    dict(aud=[(60.65, 64.55, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 830], [1.95, 810]], 545, 0.86, 1.95),     # tight on hands revealing green apple
            ('sync', [[0.0, 935], [1.95, 930]], 455, 0.88, None)],    # tight on Speed face (deadpan -> scream)
         zoom=0.04, fx=[
             dict(kind='action', at=0.10, dur=1.75, text='*WAIT WHAT IS THAT*', color=Y, anim='type', italic=True, size=60, y=TOPY),
             dict(kind='circle', at=0.65, dur=1.20, keys=[[0.0, 855, 700], [0.55, 845, 710], [1.20, 745, 810]], rx=82, ry=82, color='#24FF18'),
             dict(kind='wash', at=2.37, dur=0.45, color=G, intensity=0.82),
             dict(kind='poori_zoom', at=2.37, dur=0.35, fromScale=1.0, toScale=1.10, mode='snap'),
             dict(kind='wash', at=3.30, dur=0.58, color=R, intensity=0.78),
             dict(kind='speedlines', at=3.30, dur=0.58, intensity=0.95),
             dict(kind='se_shake', at=3.30, dur=0.58, n=1, intensity=0.55),
         ]),
    # 13: ENDING (2.25s, t=27.78-30.03) — 10% ultra slow-mo of Speed's peak scream face + full deagzzz ending preset
    dict(aud=[], tail=2.25,
         v=[(64.42, 922, 445, 0.88, None)],
         slowmo=10.0, nocaps=True, zoom=0.0, fx=[
             dict(kind='deagend', at=0.0, dur=2.25),
             dict(kind='overlay', at=0.0, dur=2.25, src='xs/overlays/snow.mp4', opacity=0.30, mode='deagend'),
             dict(kind='deagend_text', at=0.0, dur=2.25, src='xs/emoji/loudly-crying-face_1f62d.png',
                  text='*NOT THE GREEN APPLES*', size=64, y=952, echo=True),
         ]),
]

# ZERO BarHook! Clean deagzzz frame only.
GLOBAL_FX = []

# Per-speaker overrides: quotes + side tracking for helper, red+white stroke on big scream
CAP_OVERRIDES = [
    # "UNCLE AARON!!" scream -> se_text4 crimson + white stroke
    dict(t0=11.50, t1=12.80, preset='se_text4', color='#EE0006'),
    # Helper's "I'M HERE! I'M HERE!" -> cyan in quotes
    dict(t0=15.15, t1=16.65, color='#29FFFD', quote=True),
    # Helper's "COME ON, COME ON!" -> cyan in quotes, mouth/side-tracked slightly left near helper
    dict(t0=18.00, t1=19.65, color='#29FFFD', quote=True, x=-110, y=985),
    # "GREEN APPLES." -> keep crisp centered below Speed's mouth
    dict(t0=26.15, t1=27.25, color='#24FF18', y=985),
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    # Seg 0: "killed" hit
    dict(src=MI + 'vine_boom.mp3', seg=0, off=0.28, len=1.0, vol=0.48),
    # Seg 1: punch-in cut whoosh
    dict(src=MI + 'whoosh_fast.mp3', seg=1, off=0.0, len=0.40, vol=0.36),
    # Seg 2: "dead." red wash boom
    dict(src=MI + 'vine_boom.mp3', seg=2, off=0.75, len=1.0, vol=0.52),
    # Seg 4: "Who is this guy, man?" + ??? awkward sting
    dict(src=VP + 'awkward_anime.mp3', seg=4, off=0.20, len=1.5, vol=0.44),
    # Seg 5: overhead cut white flash
    dict(src=MI + 'camera_flash.mp3', seg=5, off=0.0, len=0.45, vol=0.42),
    # Seg 6: *UNMASKS HIM* typing + Uncle Aaron face reveal shutter + boom
    dict(src=MI + 'typing_se.mp3', seg=6, off=0.15, len=0.85, vol=0.30),
    dict(src=MI + 'camera_shutter.mp3', seg=6, off=2.64, len=0.48, vol=0.52),
    dict(src=MI + 'vine_boom.mp3', seg=6, off=2.72, len=1.0, vol=0.54),
    # Seg 7: "UNCLE AARON!!" scream boom
    dict(src=MI + 'vine_boom.mp3', seg=7, off=0.45, len=1.0, vol=0.58),
    # Seg 8: cut whoosh
    dict(src=MI + 'whoosh_fast.mp3', seg=8, off=0.0, len=0.40, vol=0.36),
    # Seg 9: helper arrives bell, ground cut whoosh, "Uncle Aaron it was you" boom
    dict(src=MI + 'bell.mp3', seg=9, off=0.95, len=0.85, vol=0.38),
    dict(src=MI + 'whoosh_fast.mp3', seg=9, off=2.00, len=0.42, vol=0.38),
    dict(src=MI + 'vine_boom.mp3', seg=9, off=5.64, len=1.0, vol=0.52),
    # Seg 10: B&W "How?" awkward sting
    dict(src=VP + 'awkward_anime.mp3', seg=10, off=0.02, len=0.85, vol=0.42),
    # Seg 11: "How could you?" shutter flash
    dict(src=MI + 'camera_shutter.mp3', seg=11, off=0.0, len=0.48, vol=0.46),
    # Seg 12: *WAIT WHAT IS THAT* typing, green apple circle bell, "Green apples." boom+bell
    dict(src=MI + 'typing_se.mp3', seg=12, off=0.10, len=0.90, vol=0.30),
    dict(src=MI + 'bell.mp3', seg=12, off=0.68, len=0.85, vol=0.40),
    dict(src=MI + 'vine_boom.mp3', seg=12, off=2.34, len=1.0, vol=0.56),
    dict(src=MI + 'bell.mp3', seg=12, off=2.38, len=0.95, vol=0.46),
    # Seg 13: DEAGZZZ ENDING drop
    dict(src=MI + 'end_phonk_drop.mp3', seg=13, off=0.0, len=2.25, vol=0.82),
    dict(src=MI + 'camera_flash.mp3', seg=13, off=0.0, len=0.45, vol=0.45),
    dict(src=MI + 'vine_boom.mp3', seg=13, off=0.0, len=1.0, vol=0.50),
]

AUTO_FX = False
AUTO_SFX = False
