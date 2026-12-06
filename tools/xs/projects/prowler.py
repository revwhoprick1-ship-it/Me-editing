"""iShowSpeed DEFEATS The Prowler | JAMAL GREEN APPLE -> prowler v4 (Neon Task 12 full deagzzz clone).
Every single element is strictly backed by a reference timestamp in analysis/neon12/PROOF_v4.md:
- Pruned all unproven elements (deleted plain-cut whooshes on Seg 1 & Seg 8, replaced Seg 0 opaque flash with wash,
  paired Seg 9 camera-cut whoosh with whipblur).
- Fixed ending framing & placement: hard cut to wider medium freeze frame (63.22s, Z=0.75, cy=600, freeze='first')
  so Speed's entire face sits cleanly in y=0-50%, 😭 sits 100% below his chin on his collar (y=1135 -> 62% vis),
  and *NOT THE GREEN APPLES* sits cleanly on his red Spider-Man chest (75% vis), matching ref_bird / npc / ref_mrbeast.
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
MAX_WORDS = 5
BREAK_BEFORE = ['UNCLE', 'IT WAS', 'THE WHOLE', 'SOMEBODY', "I'M HERE", 'COME ON', 'GREEN']
CAP_Y = 945                    # visible y = 705 (49% of 1080x1440 3:4 frame)
CAP_STYLE = dict(preset='se_text1', size=70, shine=0.0)
CAP_TRACK = False              # explicit clean placement + CAP_OVERRIDES for off-center 2nd speaker

MUSIC = dict(
    src='public/music/joyful-chess-slowed.mp3',
    start=10.0, rate=1.0, rel_db=-10.0, fade_out=0.05,
    cut=dict(seg=15, off=0.0),
)
DUCK = True
SFX_NORM = True

G, R, Y, C, PK = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD', '#EE21D7'
TOPY = 384                     # visible y = 144 (10.0% of 1440h — exact ref *PERFORMING TRICKS* / *WAIT FOR IT*)
ENTER = [None]

SEGS = [
    # 0: 0.72-2.28 (1.56s, t=0.00-1.56) "You killed my dad." — clean start on "You", red wash on KILLED (twice_weight 1.3s)
    dict(aud=[(0.72, 2.28, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 660], [1.56, 775]], 430, 0.76, None)],
         zoom=0.06, fx=[
             dict(kind='wash', at=0.44, dur=0.36, color=R, intensity=0.58),
         ]),
    # 1: 5.10-5.85 (0.75s, t=1.56-2.31) "Why?" — clean jump cut punch-in (no unmotivated whoosh)
    dict(aud=[(5.10, 5.85, 'pin_in', 'pin_out')],
         v=[('sync', 795, 450, 0.82, None)],
         zoom=0.05, fx=[]),
    # 2: 7.20-8.38 (1.18s, t=2.31-3.49) "Now you're dead." — red wash + shake + boom (twice_weight 22.8s, ref_mrbeast 17.2s)
    dict(aud=[(7.20, 8.38, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 720], [1.18, 820]], 425, 0.76, None)],
         zoom=0.05, fx=[
             dict(kind='wash', at=0.78, dur=0.38, color=R, intensity=0.68),
             dict(kind='vipfx_shake1', at=0.78, dur=0.35, intensity=0.32),
         ]),
    # 3: 9.25-10.30 (1.05s, t=3.49-4.54) "What do I do?" — clean jump cut
    dict(aud=[(9.25, 10.30, 'pin_in', 'pin_out')],
         v=[('sync', 780, 460, 0.80, None)],
         zoom=0.05, fx=[]),
    # 4: 14.40-16.85 (2.45s, t=4.54-6.99) "Who is this guy, man?" — floating red ??? above head (npc 4.8s & 26.4s)
    dict(aud=[(14.40, 16.85, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 730], [1.2, 710], [2.45, 790]], 415, 0.78, None)],
         zoom=0.05, fx=[
             dict(kind='alert', at=0.25, dur=1.65, text='???', color=R, size=68, x=560, y=380, rot=4),
         ]),
    # 5: 21.40-22.70 (1.30s, t=6.99-8.29) "Sorry." — dramatic overhead crane shot + white flash (ref_first_thought 6.4s)
    dict(aud=[(21.40, 22.70, 'pin_in', 'pin_out')],
         v=[('sync', 1070, 500, 0.82, None)],
         zoom=0.06, fx=[
             dict(kind='whiteflash', at=0.0, dur=0.16),
         ]),
    # 6: 24.60-28.35 (3.75s, t=8.29-12.04) Unmasks Prowler -> close-up on Uncle Aaron -> "Uncle Aaron?"
    # Top typewriter *UNMASKS HIM* (every_sport 4.0s) + white flash + shutter + boom + red circle (leaked 7.0-8.0s)
    dict(aud=[(24.60, 28.35, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 1020], [2.20, 900]], 520, 0.82, 2.20),
            ('sync', [[0.0, 900], [1.55, 790]], 530, 0.86, None)],
         zoom=0.05, fx=[
             dict(kind='action', at=0.15, dur=1.75, text='*UNMASKS HIM*', color=Y, anim='type', italic=True, size=68, y=TOPY),
             dict(kind='whiteflash', at=2.65, dur=0.16),
             dict(kind='circle', at=2.72, dur=1.00, keys=[[0.0, 880, 620], [0.55, 865, 585], [1.0, 790, 540]], rx=108, ry=116, color='#ff1f1f'),
         ]),
    # 7: 30.85-32.45 (1.60s, t=12.04-13.64) "UNCLE AARON!!" — se_text4 stroke + red wash + shake + boom (limes 1.2s/13.7s)
    dict(aud=[(30.85, 32.45, 'pin_in', 'pin_out')],
         v=[('sync', 1075, 475, 0.86, None)],
         zoom=0.06, fx=[
             dict(kind='wash', at=0.47, dur=0.48, color=R, intensity=0.80),
             dict(kind='vipfx_shake1', at=0.47, dur=0.45, intensity=0.45),
         ]),
    # 8: 44.65-46.12 (1.47s, t=13.64-15.11) "Somebody get some help!" — clean jump cut (no unmotivated whoosh)
    dict(aud=[(44.65, 46.12, 'pin_in', 'pin_out')],
         v=[('sync', 965, 480, 0.82, None)],
         zoom=0.05, fx=[]),
    # 9: 46.85-54.60 (7.75s, t=15.11-22.86) Overhead -> whipblur+whoosh on ground cut (48.90s) -> magenta wash on punchline
    dict(aud=[(46.85, 54.60, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 1060], [2.05, 1140]], 500, 0.78, 2.05),   # exact source cut at 48.90s
            ('sync', [[0.0, 990], [2.5, 955], [5.70, 945]], 490, 0.76, None)],
         zoom=0.04, fx=[
             dict(kind='wash', at=0.95, dur=0.32, color=G, intensity=0.45),
             dict(kind='whipblur', at=1.95, dur=0.22, intensity=0.85),
             dict(kind='wash', at=5.67, dur=0.44, color=PK, intensity=0.72),
             dict(kind='vipfx_shake1', at=5.67, dur=0.38, intensity=0.35),
         ]),
    # 10: 55.60-56.35 (0.75s, t=22.86-23.61) "How?" — brief B&W reaction dip (leaked 8.25s/16.8s, ref_mrbeast 11.2s)
    dict(aud=[(55.60, 56.35, 'pin_in', 'pin_out')],
         v=[('sync', 1030, 470, 0.84, None)],
         bw=True, zoom=0.05, fx=[]),
    # 11: 57.45-58.55 (1.10s, t=23.61-24.71) "How could you?" — whiteflash + shutter return to color
    dict(aud=[(57.45, 58.55, 'pin_in', 'pin_out')],
         v=[('sync', 1030, 470, 0.86, None)],
         zoom=0.06, fx=[
             dict(kind='whiteflash', at=0.0, dur=0.14),
         ]),
    # 12: 60.65-62.42 (1.77s, t=24.71-26.48) Green Apple Reveal — top typewriter + green callout circle (leaked 8.0s, ref_bird 31.5s)
    dict(aud=[(60.65, 62.42, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 835], [1.77, 805]], 545, 0.86, None)],
         zoom=0.04, fx=[
             dict(kind='action', at=0.08, dur=1.62, text='*WAIT WHAT IS THAT*', color=Y, anim='type', italic=True, size=66, y=TOPY),
             dict(kind='circle', at=0.58, dur=1.12, keys=[[0.0, 855, 700], [0.55, 845, 710], [1.12, 745, 810]], rx=82, ry=82, color='#24FF18'),
         ]),
    # 13: 63.00-63.94 (0.94s, t=26.48-27.42) "Green apples." — wider framing (Z=0.78), green wash + snap zoom (leaked 14.8s)
    dict(aud=[(63.00, 63.94, 'pin_in', 'pin_out')],
         v=[('sync', 940, 560, 0.78, None)],
         zoom=0.04, fx=[
             dict(kind='wash', at=0.04, dur=0.42, color=G, intensity=0.80),
             dict(kind='poori_zoom', at=0.04, dur=0.35, fromScale=1.0, toScale=1.09, mode='snap'),
         ]),
    # 14: 63.94-64.60 (0.66s, t=27.42-28.08) "AAAAAHHH!!" — unobstructed scream + red wash + white radial speedlines (limes 40.9s)
    dict(aud=[(63.94, 64.60, 'pin_in', 'pin_out')],
         v=[('sync', 935, 520, 0.80, None)],
         nocaps=True, zoom=0.05, fx=[
             dict(kind='wash', at=0.02, dur=0.62, color=R, intensity=0.78),
             dict(kind='speedlines', at=0.02, dur=0.62, intensity=1.0),
             dict(kind='se_shake', at=0.02, dur=0.62, n=1, intensity=0.58),
         ]),
    # 15: ENDING (2.25s, t=28.08-30.33) — hard cut to wider medium freeze frame (63.22s, Z=0.75, cy=600, freeze='first')
    # Matches ref_bird (40.5s), npc (37.5s), ref_mrbeast (25.2s), ref_first_thought (29.32s):
    # Speed's ENTIRE face fills y=0-50%, full red Spider-Man chest fills y=50-100%, 😭 sits 100% BELOW chin on collar (y=1135 -> 62%),
    # *NOT THE GREEN APPLES* sits cleanly across his chest (75%).
    dict(aud=[], tail=2.25,
         v=[(63.22, 940, 600, 0.75, None)],
         freeze='first', nocaps=True, zoom=0.0, fx=[
             dict(kind='deagend', at=0.0, dur=2.25),
             dict(kind='overlay', at=0.0, dur=2.25, src='xs/overlays/snow.mp4', opacity=0.30, mode='deagend'),
             dict(kind='deagend_text', at=0.0, dur=2.25, src='xs/emoji/loudly-crying-face_1f62d.png',
                  text='*NOT THE GREEN APPLES*', size=64, y=1135, echo=True),
         ]),
]

GLOBAL_FX = []

CAP_OVERRIDES = [
    # "UNCLE AARON?" -> cleanly below Uncle Aaron's circled face
    dict(t0=10.80, t1=12.05, y=1215),
    # "UNCLE AARON!!" scream -> se_text4 crimson + white stroke (limes 1.2s)
    dict(t0=12.30, t1=13.65, preset='se_text4', color='#EE0006'),
    # Helper's "I'M HERE! I'M HERE!" -> cyan in quotes (limes 19.2s/22.8s)
    dict(t0=15.95, t1=17.45, color='#29FFFD', quote=True),
    # Helper's "COME ON, COME ON!" -> cyan in quotes, side-tracked left near helper (leaked 3.4s, ref_bird 25.9s)
    dict(t0=18.80, t1=20.48, color='#29FFFD', quote=True, x=-110, y=985),
    # "GREEN APPLES." -> cleanly on Speed's Spider-Man chest below chin (100% off mouth/chin)
    dict(t0=26.40, t1=27.50, color='#24FF18', y=1240),
]

MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    # Seg 0: "killed" red wash boom
    dict(src=MI + 'vine_boom.mp3', seg=0, off=0.40, len=1.0, vol=0.48),
    # Seg 2: "dead." red wash boom
    dict(src=MI + 'vine_boom.mp3', seg=2, off=0.75, len=1.0, vol=0.52),
    # Seg 4: "Who is this guy, man?" + ??? awkward sting
    dict(src=VP + 'awkward_anime.mp3', seg=4, off=0.25, len=1.5, vol=0.44),
    # Seg 5: overhead cut white flash
    dict(src=MI + 'camera_flash.mp3', seg=5, off=0.0, len=0.45, vol=0.42),
    # Seg 6: *UNMASKS HIM* typing + Uncle Aaron face reveal shutter + boom
    dict(src=MI + 'typing_se.mp3', seg=6, off=0.15, len=0.85, vol=0.30),
    dict(src=MI + 'camera_shutter.mp3', seg=6, off=2.64, len=0.48, vol=0.52),
    dict(src=MI + 'vine_boom.mp3', seg=6, off=2.72, len=1.0, vol=0.54),
    # Seg 7: "UNCLE AARON!!" scream boom
    dict(src=MI + 'vine_boom.mp3', seg=7, off=0.45, len=1.0, vol=0.58),
    # Seg 9: helper arrives bell, whipblur ground cut whoosh, "Uncle Aaron it was you" magenta wash boom
    dict(src=MI + 'bell.mp3', seg=9, off=0.95, len=0.85, vol=0.38),
    dict(src=MI + 'whoosh_fast.mp3', seg=9, off=1.92, len=0.42, vol=0.40),
    dict(src=MI + 'vine_boom.mp3', seg=9, off=5.64, len=1.0, vol=0.52),
    # Seg 10: B&W "How?" awkward sting
    dict(src=VP + 'awkward_anime.mp3', seg=10, off=0.02, len=0.85, vol=0.42),
    # Seg 11: "How could you?" shutter flash
    dict(src=MI + 'camera_shutter.mp3', seg=11, off=0.0, len=0.48, vol=0.46),
    # Seg 12: *WAIT WHAT IS THAT* typing + green apple circle bell
    dict(src=MI + 'typing_se.mp3', seg=12, off=0.08, len=0.85, vol=0.30),
    dict(src=MI + 'bell.mp3', seg=12, off=0.60, len=0.85, vol=0.42),
    # Seg 13: "Green apples." green wash boom + bell
    dict(src=MI + 'vine_boom.mp3', seg=13, off=0.03, len=1.0, vol=0.58),
    dict(src=MI + 'bell.mp3', seg=13, off=0.06, len=0.95, vol=0.48),
    # Seg 15: DEAGZZZ ENDING heavy phonk + sub drop + flash + boom
    dict(src=MI + 'end_phonk_drop.mp3', seg=15, off=0.0, len=2.25, vol=1.18),
    dict(src=MI + 'sub_drop.mp3', seg=15, off=0.0, len=1.20, vol=0.72),
    dict(src=MI + 'camera_flash.mp3', seg=15, off=0.0, len=0.45, vol=0.48),
    dict(src=MI + 'vine_boom.mp3', seg=15, off=0.0, len=1.0, vol=0.55),
]

AUTO_FX = False
AUTO_SFX = False
