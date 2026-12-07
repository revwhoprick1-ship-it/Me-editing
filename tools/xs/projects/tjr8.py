"""TJR Miami vlog -> tjr8: TJR reveals -$1.5M gambling P&L (bleach-white hair in salon chair)
then calls turning $800K -> $0 in two minutes "a positive... like a lesson." (Neon11 Rank #1).

Hard Rules (NEON_TASK_15 + USER UPDATE):
  1. Look & CC: GRADE='clearnn' + blackflash (4.37 Hz, opacity 0.15), 1080x1440 (3:4), zero white bars.
  2. Text presets: ONLY se_text3, se_text4, and non-rainbow vipfx_text_*; Lemon Milk font ONLY; NO rainbow/color-change.
  3. Moving text: ID-locked face tracking (never jumps between people; holds cleanly if locked person exits).
  4. *ASTERISK* realizations: centered optically (MIDY=895, TOPY=575), paired with public/xs/sfx/mi/typing_se.mp3.
  5. Purposeful SFX (no spam): vine boom, fahh, awkward, bell, camera shutter, keyboard typing.
  6. ONE background song (FUNK ABNORMAL) for the WHOLE video including ending, beat-drop synced at seg 7 (t=26.35s).
  7. Centered smooth medium close-up framing (Z=0.76, HEAD_Y=710), zero blurry pan/empty frames.
  8. Clean silent-trough cuts (nosnap=True on 10ms-RMS-verified boundaries), zero cut-off words, zero dead air.
  9. High-quality single-pass final encode via /tmp/neon15/render_hq.sh.
 10. Creative deagzzz-motivated FX/realizations only from refs. TJR campaign: features TJR, English, no logos, positive/funny.
"""
NAME = 'tjr8'
SRC = 'footage/miami/miami1080.mp4'
SRC_STATIC = 'xs/tjr8_g/00.mp4'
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

STEMS = [('footage/miami/tjr8_stem.wav', 2609.0, 83.0)]
WORDS = [('footage/miami/tjr8.words.json', 0.0)]
CENSOR = {'FUCK?': 'F*CK?', 'FUCK': 'F*CK', 'SHIT': 'SH*T'}
FIX = {}
COLORS = {
    'GAMBLING': '#FFFF24',
    'P&L': '#FFFF24',
    'MINUS': '#EE0006',
    '$1.5M.': '#EE0006',
    'NO.': '#EE0006',
    'CRAZY.': '#FFFF24',
    'POSITIVE': '#24FF18',
    'WHY IS THAT?': '#29FFFD',
    '$800K': '#FFFF24',
    'ZERO': '#EE0006',
    'TWO MINUTES.': '#EE0006',
    '$800,000': '#FFFF24',
    'BENEFICIAL.': '#24FF18',
    'LESSON.': '#EE0006',
    "THAT'S ALL.": '#FFFF24',
}
LINE_CHARS = 18
MAX_WORDS = 4
BREAK_BEFORE = [
    'YOUR TOTAL', 'GAMBLING', 'MINUS', 'NO.', 'THIS IS', 'SOUND CRAZY',
    'I THINK', 'OVERALL', 'A POSITIVE', 'WHY IS', 'I CAN', '$800K', 'INTO ZERO',
    'IN TWO', 'OH DAMN', 'I REALLY', 'ALL THE', 'I COULD', '$800,000',
    'AND I\'M', 'OH YEAH', 'THAT COULD', 'TOWARDS', 'A LITTLE', 'MORE BENEFICIAL',
    'IT\'S LIKE', 'THAT\'S ALL',
]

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
    start=57.09,
    rate=1.0,
    rel_db=-7.5,
    fade_out=0.45,
    boost=dict(seg=7, off=0.0, db=4.5, bass_db=2.5),
)
DUCK = True
SFX_NORM = True

G, R, Y, C, PK = '#24FF18', '#EE1520', '#FFFF24', '#29FFFD', '#EE21D7'
Z = 0.76                       # natural medium close-up (faceH ~28-33% of 3:4 frame, shoulders & bleach hair framed cleanly)
TOPY = 395                     # cleanly above TJR's bleach-white hair (never touches forehead!)
MIDY = 895                     # optically centered mid-frame *ASTERISK* (captions auto-hide cleanly)
ENTER = [None]

SEGS = [
    # Seg 0 (0.00 - 2.21s): Brez asks O.S. "What do you think your total gambling P&L is?"
    # Video: 100% razor-sharp TJR listening in salon chair (2610.02..2612.23, sharpness 45-52, ZERO blurry pan/Brez frames!)
    dict(
        aud=[(2611.35, 2613.56)], nosnap=True,
        v=[(2610.02, 'face', 410, Z, None, 1000)],
        float=False,
        fx=[],
    ),
    # Seg 1 (2.21 - 4.41s): TJR deadpans "Minus 1.5."
    dict(
        aud=[(2622.10, 2624.30)], nosnap=True,
        v=[('sync', 'face', 395, Z, None, 1014)],
        float=False,
        fx=[
            dict(kind='wash', at=0.52, dur=0.34, color=R, intensity=0.52),
            dict(kind='poori_zoom', at=0.52, dur=0.36, fromScale=1.0, toScale=1.09, mode='snap'),
        ],
    ),
    # Seg 2 (4.41 - 5.45s): Brez stunned "No." + 0.70s deadpan stare (razor-sharp locked Brez 2625.88..2626.92, sharpness 50+, NO blurry shake!)
    dict(
        aud=[(2624.84, 2625.88)], nosnap=True,
        v=[(2625.88, 1055, 385, Z, None, 1055)],
        float=False,
        fx=[
            dict(kind='poori_zoom', at=0.04, dur=0.32, fromScale=1.0, toScale=1.07, mode='snap'),
            dict(kind='action', at=0.34, dur=0.70, text='*SPEECHLESS*', preset='vipfx_text_realization', anim='se', size=62, y=MIDY),
        ],
    ),
    # Seg 3 (5.45 - 11.11s): TJR "This is going to sound crazy. I think gambling overall has been a positive in my life." / Brez: "Why is that?"
    # Trimmed internal gap between "life." (2647.74) and "Why" (2647.94) to 200ms (zero dead air!)
    dict(
        aud=[(2642.80, 2647.76), (2647.96, 2648.66)], nosnap=True,
        v=[('sync', 'face', 402, Z, None, 1004)],
        float=False,
        fx=[
            dict(kind='flash', at=1.05, dur=0.28, color=Y, intensity=0.45),
            dict(kind='wash', at=3.78, dur=0.32, color=G, intensity=0.42),
            dict(kind='action', at=3.85, dur=1.45, text='*DIFFERENT MINDSET*', preset='se_text3', anim='se', color=Y, size=56, y=TOPY),
        ],
    ),
    # Seg 4 (11.11 - 14.84s): TJR "I can turn 800 into zero in two minutes."
    dict(
        aud=[(2665.55, 2669.28)], nosnap=True,
        v=[('sync', 'face', 405, Z, None, 1003)],
        float=False,
        fx=[
            dict(kind='wash', at=1.62, dur=0.36, color=R, intensity=0.52),
            dict(kind='poori_zoom', at=1.62, dur=0.36, fromScale=1.0, toScale=1.08, mode='snap'),
        ],
    ),
    # Seg 5 (14.84 - 24.19s): TJR "Oh damn, I really think about all the things that I could have spent 800,000 on. [laughs] And I'm like, oh yeah, that could have been towards something a little bit more beneficial."
    dict(
        aud=[(2671.65, 2681.00)], nosnap=True,
        v=[('sync', 'face', 399, Z, None, 1005)],
        float=False,
        fx=[
            dict(kind='flash', at=3.15, dur=0.28, color=Y, intensity=0.42),
            dict(kind='poori_zoom', at=4.22, dur=0.34, fromScale=1.0, toScale=1.07, mode='snap'),
            dict(kind='action', at=4.22, dur=1.25, text='*PURE PERSPECTIVE*', preset='vipfx_text_realization', anim='se', size=56, y=TOPY),
            dict(kind='wash', at=8.70, dur=0.30, color=G, intensity=0.40),
        ],
    ),
    # Seg 6 (24.19 - 25.91s): TJR "It's like a lesson." (180ms tight gap) "That's all."
    dict(
        aud=[(2686.72, 2687.58), (2687.98, 2688.84)], nosnap=True,
        v=[('sync', 'face', 405, Z, None, 996)],
        float=False,
        fx=[
            dict(kind='wash', at=0.32, dur=0.32, color=R, intensity=0.48),
            dict(kind='flash', at=1.28, dur=0.28, color=Y, intensity=0.42),
        ],
    ),
    # Seg 7 (25.91 - 28.26s): deagzzz ENDING (SAME song hits its natural +52 dB beat drop at 83.00s!)
    # Slow-mo on TJR's calm deadpan nod + warm sepia-bronze CC + snow + 6.7/7.5Hz shake + 🤯 + bold se_text4 *ELITE MINDSET* + clean final 0.38s fade to black
    dict(
        aud=[], tail=2.35,
        v=[(2688.58, 'face', 405, Z, None, 992)],
        slowmo=6.2, nocaps=True,
        fx=[
            dict(kind='deagend', at=0.0, dur=2.35),
            dict(kind='overlay', at=0.0, dur=2.35, src='xs/overlays/snow.mp4', opacity=0.28, mode='deagend'),
            dict(kind='deagend_text', at=0.0, dur=2.35,
                 src='xs/emoji/exploding-head_1f92f.png',
                 text='*ELITE MINDSET*',
                 preset='se_text4', color='#be000a', italic=True, size=72, y=925, echo=True),
        ],
    ),
]

# Rule 1: Speed Edits black flashing (4.37 Hz, opacity 0.15), ZERO white bars
GLOBAL_FX = [
    dict(kind='blackflash', f0=0, opacity=0.15, freq=4.37, mag=0.75),
]

# Rule 2 + Rule 3: per-beat preset diversity (ONLY se_text3, se_text4, and non-rainbow vipfx_text_*; 100% Lemon Milk)
# + ID-locked tracking on Brez's "NO." (locked to center/left person so it never jumps to guy on right)
CAP_OVERRIDES = [
    dict(t0=0.00, t1=2.20, track=False),                               # clean centered hook
    dict(t0=2.20, t1=4.40, preset='vipfx_text_money'),                 # "MINUS $1.5M." slam-down elastic!
    dict(t0=4.40, t1=5.45, preset='se_text4', track='left'),           # Brez's "NO." crimson white-stroke, ID-locked to Brez!
    dict(t0=5.45, t1=6.90, preset='vipfx_text_popup'),                 # "THIS IS GOING TO SOUND CRAZY"
    dict(t0=8.60, t1=10.30, preset='se_text3'),                        # "A POSITIVE IN MY LIFE." metallic ridges shimmer
    dict(t0=10.30, t1=11.15, preset='se_text3', quote=True),           # Brez O.S. "WHY IS THAT?" cyan quotes
    dict(t0=11.15, t1=12.60, preset='vipfx_text_money'),               # "I CAN TURN $800K"
    dict(t0=12.60, t1=14.85, preset='se_text4'),                       # "INTO ZERO IN TWO MINUTES." crimson white-stroke!
    dict(t0=17.70, t1=19.40, preset='vipfx_text_money'),               # "$800,000 ON." slam-down elastic!
    dict(t0=22.90, t1=24.20, preset='se_text3'),                       # "MORE BENEFICIAL." metallic shimmer
    dict(t0=24.20, t1=25.15, preset='se_text4'),                       # "IT'S LIKE A LESSON." crimson white-stroke!
    dict(t0=25.15, t1=25.95, preset='se_text3'),                       # "THAT'S ALL." metallic shimmer
]

# Rule 5: Purposeful deagzzz SFX kit (zero spam, 1-to-1 comedic triggers + typing_se.mp3 on every *ASTERISK*)
MI = 'public/xs/sfx/mi/'
SFX = [
    dict(src=MI + 'vine_boom.mp3', seg=1, off=0.50, len=1.0, vol=0.55),                 # "Minus 1.5"
    dict(src=MI + 'fahh.mp3', seg=2, off=0.05, len=0.95, vol=0.46),                     # Brez "No."
    dict(src=MI + 'typing_se.mp3', seg=2, off=0.34, len=0.68, vol=0.34),                # *SPEECHLESS*
    dict(src=MI + 'awkward-cricket-sound-effect.mp3', seg=3, off=3.78, len=1.30, vol=0.40),  # "positive in my life"
    dict(src=MI + 'typing_se.mp3', seg=3, off=3.85, len=0.85, vol=0.32),                # *DIFFERENT MINDSET*
    dict(src=MI + 'vine_boom.mp3', seg=4, off=1.60, len=1.0, vol=0.55),                 # "into zero"
    dict(src=MI + 'bell.mp3', seg=5, off=3.15, len=0.85, vol=0.40),                     # "$800,000"
    dict(src=MI + 'camera_shutter.mp3', seg=5, off=4.20, len=0.45, vol=0.48),           # TJR cracks up laughing
    dict(src=MI + 'typing_se.mp3', seg=5, off=4.22, len=0.85, vol=0.32),                # *PURE PERSPECTIVE*
    dict(src=MI + 'fahh.mp3', seg=6, off=1.25, len=0.90, vol=0.48),                     # "That's all."
    dict(src=MI + 'camera_flash.mp3', seg=7, off=0.0, len=0.45, vol=0.35),              # ending 1-frame flash (SAME song drops!)
]
AUTO_FX = False
AUTO_SFX = False
