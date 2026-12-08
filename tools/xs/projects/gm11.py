"""DeagzGaming SUSSY edit -> gm11 (re-edit of gm2 in the new format: 40/60 split, boxed seam hook, r3 approved captions, face-centred ending)
Old gm2 notes (NEON TASK 21):
"F*ck Me In The Ass, Please!" — Fortnite faceplant clip (Caedrel duo) edited in DeagzGaming
(50/50 split screen + full-screen facecam deadpan regret) to "chess (slowed)" by joyful.

Timeline:
  - Seg 0 (0.00-1.55s): HOOK (SPLIT 50/50) — mid-air drop into "F*ck me in the ass, please!" + exact wall faceplant
  - Seg 1 (1.55-3.85s): UNIQUE MOMENT — Split-screen GTA-style freeze (B&W wall faceplant below, slow color zoom on face above) + draining Minecraft hearts HUD + *NO CONTEXT*
  - Seg 2 (3.85-6.15s): FULL-SCREEN FACECAM — silent deadpan head-down regret + crickets + *BRO FORGOT STREAM WAS LIVE*
  - Seg 3 (6.15-8.55s): SPLIT 50/50 — crawling on all fours "I'm down in the vault!" -> "Is that you?"
  - Seg 4 (8.55-11.35s): SPLIT 50/50 deagend ending on slow-mo wall faceplant; chess (slowed) +21.3dB beat drop (91.95s) lands on frame 0
"""
NAME = 'gm11'
SRC = 'footage/gaming/faceplant.mp4'
SRC_STATIC = 'xs/gm11_g/00.mp4'
SRC_W, SRC_H = 2560, 1440
VH = 1440
FPS = 30
CROP_PAD = 240
TRACK = 'shots'
HEAD_FOLLOW = False
GRADE = 'null'                 # DeagzGaming: NO colour grade (user rule); 'null' = pass-through filter
GRADE_AUTO = False
ALLOW_EARLY_FX = True

UNIQUE = 'split-screen GTA-style freeze + draining Minecraft hearts HUD: freezes the exact wall-faceplant frame (4.10s) in B&W on the bottom panel while slowly zooming in full color on the screaming facecam above, with 4 pixelated Minecraft hearts draining to zero for emotional damage'

STEMS = [('footage/gaming/faceplant_stem.wav', 0.0, 11.46)]
WORDS = [('footage/gaming/faceplant.words.json', 0.0)]
CENSOR = {'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {}                    # 100% deagzzz_* JSON text styles
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = [
    'F*CK ME', 'IN THE', "I'M DOWN", 'IS THAT',
]

CAP_Y = 1250
# user: ONLY this video -> vipfx text styles (not r3)
#                   # centered right across the 50/50 white divider seam (y=960) & middle of 3:4 frame
CAP_STYLE = dict(preset='vipfx_text', size=76, font='montserrat')
CAP_TRACK = False

# ONE song for the whole video: public/music/joyful-chess-slowed.mp3 (150.23s)
# Massive +21.3dB beat drop at 91.95s (after 90.8-91.94s dip).
# Ending Seg 4 starts at t = 8.55s -> start = 91.95 - 8.55 = 83.40s so the drop hits on Seg 4 frame 0!
MUSIC = dict(
    src='public/music/joyful-chess-slowed.mp3',
    start=83.40,
    rate=1.0,
    rel_db=-9.0,
    fade_out=0.55,
    boost=dict(seg=4, off=0.0, db=1.5, bass_db=1.0),
)
DUCK = False
SFX_NORM = True

G, Y, C, R = '#24FF18', '#FFFF24', '#29FFFD', '#FF1F1F'
Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74              # full-bleed 3:4 facecam strictly inside measured box [0..602]x[414..819]
ENTER = [None]

# Measured pixel crop boxes from faceplant.mp4 (2560x1440):
# Facecam box = [0..602] x [414..819] -> inset [2..594] x [416..812] (592x396 = 3:2)
# Wall-slam gameplay box = [610..2350] x [40..1200] (1740x1160 = 3:2, zero facecam duplicate, full purple head + slam sparks)
# Crawling gameplay box = [610..2350] x [280..1440] (1740x1160 = 3:2, crawling cat centered in vault corridor)
SPLIT_SLAM = dict(
    top=dict(x0=2, y0=440, x1=596, y1=757, zoom=1.0, push=0.03),
    bot=dict(x0=755, y0=40, x1=2205, y1=1200, zoom=1.0, push=0.02),
    ratio=0.40,
    bar=10,
    barColor='#ffffff',
)
SPLIT_FREEZE_WASTED = dict(
    top=dict(x0=2, y0=440, x1=596, y1=757, zoom=1.04, push=0.14, bw=False),
    bot=dict(x0=755, y0=40, x1=2205, y1=1200, zoom=1.0, push=0.02, bw=True),
    ratio=0.40,
    bar=10,
    barColor='#ffffff',
)
SPLIT_CRAWL = dict(
    top=dict(x0=2, y0=440, x1=596, y1=757, zoom=1.0, push=0.03),
    bot=dict(x0=755, y0=280, x1=2205, y1=1440, zoom=1.0, push=0.02),
    ratio=0.40,
    bar=10,
    barColor='#ffffff',
)

SPLIT_CRAWL_BW = dict(SPLIT_CRAWL, top=dict(SPLIT_CRAWL['top'], bw=True), bot=dict(SPLIT_CRAWL['bot'], bw=True))
SEGS = [
    # 0 lead-in (~2.6 s) then "F*ck me in the ass, please!" + wall slam
    dict(aud=[(0.60, 4.35)], nosnap=True, v=[('sync', 1280, 720, Z_FULL_GAME, None)], split=SPLIT_SLAM, float=False, zoom=0.0, fx=[]),
    # 1 full-screen cam: silent regret (no text)
    dict(aud=[(4.65, 6.10)], nosnap=True, v=[('sync', 265, 615, Z_FULL_CAM, None)], nocaps=True, float=False, zoom=0.08, fx=[]),
    # 2 "I'm down in the vault!" -> dead teammate drops and FACEPLANTS on the ground (8.40)
    dict(aud=[(7.20, 8.85)], nosnap=True, v=[('sync', 1280, 720, Z_FULL_GAME, None)], split=SPLIT_CRAWL, float=False, zoom=0.0, fx=[]),
    # 3 REPLAY of the faceplant: greyscale, half speed, no text; fahh on impact (0.90 s in)
    dict(aud=[], tail=1.90, v=[(7.95, 1280, 720, Z_FULL_GAME, None, 1280)], split=SPLIT_CRAWL_BW, slowmo=2.0, nocaps=True,
         float=False, zoom=0.0, fx=[dict(kind='poori_zoom', at=0.90, dur=0.40, mode='elastic', fromScale=1.10, toScale=1.0, intensity=0.70),
                                   dict(kind='poori_shake', at=0.90, dur=0.45, intensity=0.50)]),
    # 4 "Is that you?"
    dict(aud=[(8.95, 10.20)], nosnap=True, v=[('sync', 1280, 720, Z_FULL_GAME, None)], split=SPLIT_CRAWL, float=False, zoom=0.0, fx=[]),
    # 5 deagend on his face, chess drop on frame 0
    dict(aud=[], tail=2.80, v=[(10.20, 265, 615, Z_FULL_CAM, None, 265)], slowmo=60.0, nocaps=True,
         fx=[
             dict(kind='deagend', at=0.0, dur=2.80),
             dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.20, mode='deagend'),
             dict(kind='deagend_text', at=0.0, dur=2.80, src='xs/emoji/1f923.png',
                  text='*CHAT HEARD EVERYTHING*', preset='vipfx_text_realization', color='#ff1f1f', size=72, y=950, echo=True),
         ]),
]
END_SEG = len(SEGS) - 1


def _dur(S):
    return sum(b - a for a, b in S.get('aud', [])) + S.get('tail', 0.0)


_T0 = [0.0]
for _S in SEGS: _T0.append(_T0[-1] + _dur(_S))
END_T = _T0[END_SEG]
MUSIC['start'] = round(91.95 - END_T, 3)
MUSIC['boost']['seg'] = END_SEG

HOOK = 'Ohnepixel is too {#e8170e:SUSSY} 😭🙏'
GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.14, freq=4.37, mag=0.75),
    # hook box: off on the full-frame face (seg 1) and the ending
    dict(kind='seamhook', f0=0, f1=int(round(_T0[1] * FPS)), text=HOOK, y=816, size=56),
    dict(kind='seamhook', f0=int(round(_T0[2] * FPS)), f1=int(round(END_T * FPS)), text=HOOK, y=816, size=56, from_=1),
]


MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'
SFX = [
    dict(src=MI + 'awkward_moment.mp3', seg=0, off=0.00, len=1.49, vol=0.30),       # every video
    dict(src=VP + 'punch.mp3', seg=0, off=3.40, ss=2.02, len=0.55, vol=0.45),       # wall slam
    dict(src=MI + 'awkward-cricket-sound-effect.mp3', seg=1, off=0.05, len=1.40, vol=0.26),
    dict(src=MI + 'riser.mp3', seg=2, off=0.00, len=1.65, vol=0.20),               # build into the faceplant
    dict(src=MI + 'fahh.mp3', seg=3, off=0.88, len=1.00, vol=0.40),                # FAHH on the replay faceplant
    dict(src=MI + 'camera_flash.mp3', seg=END_SEG, off=0.00, len=0.50, vol=0.32),
]
AUTO_FX = False
AUTO_SFX = False

_VP = ['vipfx_text_popup', 'vipfx_text_stroke', 'vipfx_text_colorchange', 'vipfx_text_scale', 'vipfx_text']
CAP_OVERRIDES = [dict(t0=round(_T0[i], 3), t1=round(_T0[i + 1], 3), preset=_VP[i % len(_VP)], track=False) for i in range(END_SEG)]
