"""iShowSpeed DEFEATS The Prowler | JAMAL GREEN APPLE -> prowler v5 (Neon Task 13).
Enforces all 9 HARD USER RULES:
1. Main CC = GRADE = 'clearfast' (ending keeps deagend CC).
2. Black flash over ENTIRE video: dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75).
3. Video 3:4 (1080x1440, CROP_PAD=240), no white bar / hook-bar text box.
4. BG music louder (-5.5 dB vs voice, DUCK=False) matching deagzzz refs (-4 to -6 dB).
5. ONE funk/phonk song through whole edit: FUNK ABNORMAL (Slowed) - DJ V12.mp3 (start=15.0 steady groove) -> 100ms cut -> end_phonk_drop.mp3.
6. EVERY text type uses vipfx/poori text presets (captions: vipfx_text_colorchange + poori_text_shine;
   actions: vipfx_text_scale / vipfx_text_realization anim='vipfx'; alert ???: vipfx_text_stroke; ending: vipfx_text_money).
7. Middle-of-screen text placement (CAP_Y=945 = 49% visible) + face position & size tracking (CAP_TRACK='deagzzz', follow=True, track='face').
8. Ending SHAKES (6.7/7.5Hz S_Shake + slowmo=5.5 on peak wide-eyed scream 63.60->64.01s + vertical directional blur + flash + CC + zoom + emoji + vipfx text + fade).
9. Ref-backed elements only, zero cut-off words, zero empty space, flawless tracking.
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
GRADE = 'clearfast'            # Rule 1: fast CLEAR CC (LUT copy of user's AE CC)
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
CAP_Y = 945                    # visible y = 705 (49% of 1080x1440 3:4 frame — dead middle of screen)
CAP_STYLE = dict(preset='vipfx_text_colorchange', size=72, shine=0.95)
CAP_PRESETS = ['vipfx_text_colorchange', 'poori_text_shine']   # Rule 6: exact tjr6.py vipfx + poori_text_shine captions
CAP_TRACK = 'deagzzz'          # Rule 7: short off-center lines track face position + size; centered/multi-word lines stay fixed middle
CAP_TRACK_GAP = 44
CAP_TRACK_RANGE = (340, 1520)

# Rule 4 & 5: ONE steady Brazilian funk song matching deagzzz refs, clearly audible (-5.5 dB vs voice, no sidechain crush)
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/FUNK ABNORMAL (Slowed) - DJ V12.mp3',
    start=15.0, rate=1.0, rel_db=-5.5, fade_out=0.05,
    cut=dict(seg=15, off=0.0),
)
DUCK = False
SFX_NORM = True

G, R, Y, C, PK = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD', '#EE21D7'
TOPY = 384                     # visible y = 144 (10.0% of 1440h — exact ref *PERFORMING TRICKS* / *WAIT FOR IT*)
ENTER = [None]

SEGS = [
    # 0: 0.72-2.28 (1.56s, t=0.00-1.56) "You killed my dad." — immediate hook on "You", red wash on KILLED
    dict(aud=[(0.72, 2.28, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 660], [1.56, 775]], 430, 0.76, None)],
         zoom=0.06, fx=[
             dict(kind='wash', at=0.44, dur=0.36, color=R, intensity=0.58),
         ]),
    # 1: 5.10-5.85 (0.75s, t=1.56-2.31) "Why?" — clean jump cut punch-in
    dict(aud=[(5.10, 5.85, 'pin_in', 'pin_out')],
         v=[('sync', 795, 450, 0.82, None)],
         zoom=0.05, fx=[]),
    # 2: 7.20-8.38 (1.18s, t=2.31-3.49) "Now you're dead." — red wash + shake + boom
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
    # 4: 14.40-16.85 (2.45s, t=4.54-6.99) "Who is this guy, man?" — face-tracked (pos+size) vipfx red ??? above Speed's head
    dict(aud=[(14.40, 16.85, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 730], [1.2, 710], [2.45, 790]], 415, 0.78, None)],
         zoom=0.05, fx=[
             dict(kind='alert', at=0.25, dur=1.65, text='???', preset='vipfx_text_stroke', color=R, size=68,
                  track='face', offset=[20, -145], rot=4),
         ]),
    # 5: 21.40-22.70 (1.30s, t=6.99-8.29) "Sorry." — dramatic overhead crane shot + white flash
    dict(aud=[(21.40, 22.70, 'pin_in', 'pin_out')],
         v=[('sync', 1070, 500, 0.82, None)],
         zoom=0.06, fx=[
             dict(kind='whiteflash', at=0.0, dur=0.16),
         ]),
    # 6: 24.60-28.35 (3.75s, t=8.29-12.04) Unmasks Prowler -> close-up on Uncle Aaron -> "Uncle Aaron?"
    # Face-tracked (pos+size) vipfx *UNMASKS HIM* (every_sport 10.6-11.2s) + white flash + shutter + boom + red circle
    dict(aud=[(24.60, 28.35, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 1020], [2.20, 900]], 520, 0.82, 2.20),
            ('sync', [[0.0, 900], [1.55, 790]], 530, 0.86, None)],
         zoom=0.05, fx=[
             dict(kind='action', at=0.15, dur=1.75, text='*UNMASKS HIM*', preset='vipfx_text_scale', anim='vipfx',
                  color=Y, size=62, follow=True, y=TOPY),
             dict(kind='whiteflash', at=2.65, dur=0.16),
             dict(kind='circle', at=2.72, dur=1.00, keys=[[0.0, 880, 620], [0.55, 865, 585], [1.0, 790, 540]], rx=108, ry=116, color='#ff1f1f'),
         ]),
    # 7: 30.85-32.45 (1.60s, t=12.04-13.64) "UNCLE AARON!!" — vipfx_text_stroke + red wash + shake + boom
    dict(aud=[(30.85, 32.45, 'pin_in', 'pin_out')],
         v=[('sync', 1075, 475, 0.86, None)],
         zoom=0.06, fx=[
             dict(kind='wash', at=0.47, dur=0.48, color=R, intensity=0.80),
             dict(kind='vipfx_shake1', at=0.47, dur=0.45, intensity=0.45),
         ]),
    # 8: 44.65-46.12 (1.47s, t=13.64-15.11) "Somebody get some help!" — clean jump cut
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
    # 10: 55.60-56.35 (0.75s, t=22.86-23.61) "How?" — brief B&W reaction dip
    dict(aud=[(55.60, 56.35, 'pin_in', 'pin_out')],
         v=[('sync', 1030, 470, 0.84, None)],
         bw=True, zoom=0.05, fx=[]),
    # 11: 57.45-58.55 (1.10s, t=23.61-24.71) "How could you?" — whiteflash + shutter return to color
    dict(aud=[(57.45, 58.55, 'pin_in', 'pin_out')],
         v=[('sync', 1030, 470, 0.86, None)],
         zoom=0.06, fx=[
             dict(kind='whiteflash', at=0.0, dur=0.14),
         ]),
    # 12: 60.65-62.42 (1.77s, t=24.71-26.48) Green Apple Reveal — vipfx_text_realization + green callout circle
    dict(aud=[(60.65, 62.42, 'pin_in', 'pin_out')],
         v=[('sync', [[0.0, 835], [1.77, 805]], 545, 0.86, None)],
         zoom=0.04, fx=[
             dict(kind='action', at=0.08, dur=1.62, text='*WAIT WHAT IS THAT*', preset='vipfx_text_realization',
                  anim='vipfx', size=60, y=TOPY),
             dict(kind='circle', at=0.58, dur=1.12, keys=[[0.0, 855, 700], [0.55, 845, 710], [1.12, 745, 810]], rx=82, ry=82, color='#24FF18'),
         ]),
    # 13: 63.00-63.94 (0.94s, t=26.48-27.42) "Green apples." — wider framing (Z=0.78), green wash + snap zoom
    dict(aud=[(63.00, 63.94, 'pin_in', 'pin_out')],
         v=[('sync', 940, 560, 0.78, None)],
         zoom=0.04, fx=[
             dict(kind='wash', at=0.04, dur=0.42, color=G, intensity=0.80),
             dict(kind='poori_zoom', at=0.04, dur=0.35, fromScale=1.0, toScale=1.09, mode='snap'),
         ]),
    # 14: 63.94-64.60 (0.66s, t=27.42-28.08) "AAAAAHHH!!" — unobstructed scream + red wash + white radial speedlines
    dict(aud=[(63.94, 64.60, 'pin_in', 'pin_out')],
         v=[('sync', 935, 520, 0.80, None)],
         nocaps=True, zoom=0.05, fx=[
             dict(kind='wash', at=0.02, dur=0.62, color=R, intensity=0.78),
             dict(kind='speedlines', at=0.02, dur=0.62, intensity=1.0),
             dict(kind='se_shake', at=0.02, dur=0.62, n=1, intensity=0.58),
         ]),
    # 15: ENDING (2.25s, t=28.08-30.33) — Rule 8: SHAKING ultra-slow-mo (5.5x on 63.60->64.01s peak wide-eyed shock/scream)
    # + 6.7/7.5Hz S_Shake + vertical directional blur entry + 1-frame #FEFEF3 flash + sepia-bronze deagend CC + vignette
    # + S_Flicker + +4.8%/s zoom-in + snow.mp4 + 😭 (echo) below chin (y=1290) + vipfx_text_money red *NOT THE GREEN APPLES* + fade
    dict(aud=[], tail=2.25,
         v=[(63.60, 940, 610, 0.76, None)],
         slowmo=5.5, nocaps=True, zoom=0.0, fx=[
             dict(kind='deagend', at=0.0, dur=2.25),
             dict(kind='overlay', at=0.0, dur=2.25, src='xs/overlays/snow.mp4', opacity=0.30, mode='deagend'),
             dict(kind='deagend_text', at=0.0, dur=2.25, src='xs/emoji/loudly-crying-face_1f62d.png',
                  text='*NOT THE GREEN APPLES*', preset='vipfx_text_money', color='#EE0006', size=62, y=1290, echo=True),
         ]),
]

# Rule 2: Black flash over ENTIRE video (f0=0 .. total, incl. ending)
GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
]

CAP_OVERRIDES = [
    # "UNCLE AARON?" -> cleanly below Uncle Aaron's circled face
    dict(t0=10.80, t1=12.05, y=1215, track=False),
    # "UNCLE AARON!!" scream -> vipfx_text_stroke crimson + white stroke (Rule 6: vipfx preset, no se_text4)
    dict(t0=12.30, t1=13.65, preset='vipfx_text_stroke', color='#EE0006', track=False),
    # Helper's "I'M HERE! I'M HERE!" -> cyan in quotes with poori_text_shine (tracks arriving helper on 2nd line)
    dict(t0=15.95, t1=17.45, preset='poori_text_shine', color='#29FFFD', quote=True),
    # Speed's "SOMEBODY PLEASE!" -> dramatic centered plea (prevents right-edge crowding in two-shot)
    dict(t0=17.85, t1=18.85, track=False),
    # Helper's "COME ON, COME ON!" -> cyan in quotes, tracked (position + size) to left helper face (Rule 7)
    dict(t0=18.85, t1=20.48, preset='poori_text_shine', color='#29FFFD', quote=True, track='left'),
    # Climax "UNCLE AARON, IT WAS YOU THE WHOLE TIME!" -> centered middle-of-screen punchline
    dict(t0=20.65, t1=22.90, track=False),
    # B&W reaction "HOW?" -> centered on Speed (avoid locking onto kneeling bystander on left)
    dict(t0=22.90, t1=23.65, track=False),
    # "GREEN APPLES." -> neon green with poori_text_shine, cleanly on Speed's Spider-Man chest below chin
    dict(t0=26.40, t1=27.50, preset='poori_text_shine', color='#24FF18', y=1240, track=False),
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
    # Seg 6: *UNMASKS HIM* pop/whoosh + Uncle Aaron face reveal shutter + boom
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
    # Seg 12: green apple circle bell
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
