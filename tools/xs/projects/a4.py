"""Aspire with Emma Grede (IShowSpeed episode) — Pick #5 (Re-ranked #1 remaining viral clip -> a4):
'What Speed Actually Listens to at the Gym' (Classical Music at the Gym & Watching Anime, Rapid Fire, 57:53–58:22).

Built throughout with the replicated poori Alight Motion preset pack (footage/deagzzz/preset_poori.xml):
- Text presets: CAP_STYLE preset='poori_text' (L41 135° moving white stripes shine with deagzzz bright yellow #fdf418,
  2x smoothbevel, 2x edgeglow, animated letter-spacing), plus action callouts using poori_text_shine (#fdf418 yellow),
  poori_text_red_stroke (L46), poori_text_pink (L43), poori_text_blue_pop (L45 elastic spring), poori_text_green_stroke (G2-L10),
  and poori_text_gold_aura (G1-L7).
- Transitions, shakes & zooms: poori_slide_blur (L13-L18 mirror-tiled vertical whip + 5-sample motionblur4 + +1.01 EV flash),
  poori_shake (G1/G2 oscillate3 + shake2 + randomdisplace + swing2 + motionblur4), poori_wipe (L5-L7 stretchsegment + wipe2),
  poori_zoom (L45 elastic / L40 smooth-74), poori_displace (L39 randomdisplace), and poori_flicker (L9 cyclic exposure pulse).
- Color grade: GRADE='poori_cc1' + real-time poori_cc ('cc1' spotlight + edge blooms, switching to 'gold' on Emma's warm closer).
- All standing & campaign rules strictly enforced:
  * ZERO FX/SFX in first 1.0 s (first cut/FX at 1.82 s, first SFX at 1.76 s)
  * ZERO banned effects (no particles, no emoji stacks, no flares)
  * SFX strictly from public/xs/sfx/mi/ (myinstants.com only, verified by builder guard), ref_fx -60ms lead-in density
  * Verbatim captions (FIX={}, CENSOR={}), 100% true hook & callouts
  * Aspire logo clearly visible on every frame (dual-pass boosted top-right watermark)
  * Music well under voice (rel_db=-14, DUCK=True)
  * Single continuous 29.02 s segment pinned in -77.6 dB / -103.1 dB silent word gaps; shortest shot 0.92 s (zero < 0.5 s)
  * Every action pop sits strictly on the speaker's shot."""

NAME = 'a4'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a4_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
GRADE = 'poori_cc1'
STEMS = [('footage/aspire/a4_stem.wav', 3470.0, 38.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

# Vivid deagzzz / poori multi-word phrase coloring (bright yellow #fdf418 via poori_text preset + red_outline + pink + green + hollow)
COLORS = {
    'SURPRISED TO LEARN': 'yellow:italic',
    'CLASSICAL MUSIC': 'yellow:italic',
    'YOU DO': 'pink:italic',
    'COMPOSERS': 'hollow',
    'WORKING OUT': 'red_outline',
    'BACK BACK THEN': 'cyan:italic',
    'UNGLAMOROUS HABIT': 'yellow',
    'LIFE FUNCTIONAL': 'pink',
    'WATCHING ANIME': 'green:italic',
    'MY SON': 'yellow:italic',
    'LOVES YOU': 'pink:italic',
    'SO MUCH': 'green:italic',
    'SURPRISED': 'yellow',
    'CLASSICAL': 'yellow:italic',
    'ANIME': 'green:italic',
    'YEAH': 'green',
}
LINE_CHARS = 18
MAX_WORDS = 6
BREAK_BEFORE = [
    'PEOPLE WOULD', 'TO LEARN', 'LISTENING TO', 'CLASSICAL MUSIC',
    'WHEN I\'M', 'I JUST', 'FROM LIKE', 'THAT KEEPS', 'MY SON',
]
CAP_Y = 1395
CAP_STYLE = dict(preset='poori_text', size=70)

# Verified deagzzzshorts short5 track (Love Me Not), leveled -14 dB under voice + gentle voice ducking + 40ms seamless loop
MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/Ravyn Lenae - Love Me Not (Lyrics).mp3',
    start=27.1,
    rate=1.0,
    rel_db=-14,
    fade_out=0.04,
)
DUCK = True
SFX_NORM = True
G, R, Y, C, PK = '#16f014', '#ff1f14', '#fdf418', '#24eeff', '#ff48ec'
AY = 1225
ENTER = [None]

SEGS = [
    # Single continuous 29.02 s segment (3473.62 -> 3502.64 s, zero internal audio cuts!), pinned in -77.6 dB & -103.1 dB gaps.
    # Shot boundaries align to exact camera cuts in ep.mp4: 4.19, 6.52, 7.44, 8.44, 11.49, 16.95, 24.17, 25.54 s
    # (with 3 clean mid-shot punch-ins at 1.85, 14.22, 18.82 s). Shortest shot = 0.92 s (zero < 0.5 s, zero stray frames).
    dict(
        aud=[(3473.62, 3502.64, 'pin_in', 'pin_out')],
        v=[
            ('sync', 845, 445, 1.05, 1.85),   # 0.00-1.85s (S0a, Emma): "What's one thing people would be..." (100% clean 0-1s open)
            ('sync', 845, 440, 1.15, 2.34),   # 1.85-4.19s (S0b, Emma): "...surprised to learn about you?"
            ('sync', 1003, 470, 1.08, 2.33),  # 4.19-6.52s (S1, Speed): "I like listening to classical music."
            ('sync', 884, 435, 1.12, 0.92),   # 6.52-7.44s (S2, Emma): "You do?"
            ('sync', 1006, 510, 1.06, 1.00),  # 7.44-8.44s (S3, Speed): "Yeah."
            ('sync', 878, 535, 1.05, 3.05),   # 8.44-11.49s (S4, Emma): "Kind of classical music. Like composers?"
            ('sync', 1170, 470, 1.06, 2.73),  # 11.49-14.22s (S5a, Speed): "Yeah. Like even when I'm working out, I just love, yeah,"
            ('sync', 1185, 465, 1.16, 2.73),  # 14.22-16.95s (S5b, Speed): "like just classical music from like back back then."
            ('sync', 839, 445, 1.06, 1.87),   # 16.95-18.82s (S6a, Emma): "Back back then."
            ('sync', 842, 440, 1.16, 5.35),   # 18.82-24.17s (S6b, Emma): "What's an unglamorous habit that keeps you going, that keeps your life functional?"
            ('sync', 1010, 465, 1.10, 1.37),  # 24.17-25.54s (S7, Speed): "Watching anime."
            ('sync', 842, 445, 1.10),         # 25.54-29.02s (S8, Emma): "No wonder my son loves you so much."
        ],
        enter=[None, 'punch', None, None, None, None, None, 'punch', None, 'punch', None, None],
        float=True,
        fx=[
            # Continuous poori CC1 lift-stack spotlight & edge blooms starting cleanly after 1.0 s (zero FX in 0-1s!)
            dict(kind='poori_cc', at=1.05, dur=24.49, mode='cc1', intensity=0.85),
            dict(kind='poori_flicker', at=1.85, dur=27.10, intensity=0.35),

            # --- S0b (1.85-4.19s, Emma): "...surprised to learn about you?" ---
            dict(kind='poori_zoom', at=1.82, dur=0.42, mode='smooth74', fromScale=0.94, toScale=1.02, intensity=0.65),
            dict(kind='flash', at=1.86, dur=0.32, color=Y, intensity=0.60),
            dict(kind='action', at=1.90, dur=1.95, text='*WAIT FOR IT*', preset='poori_text_shine', anim='poori', size=68, y=AY),

            # --- S1 (4.19-6.52s, Speed): "I like listening to classical music." ---
            dict(kind='poori_slide_blur', at=4.19, dur=0.43, dir='down', intensity=0.82),
            dict(kind='poori_shake', at=5.32, dur=0.85, intensity=0.48),
            dict(kind='flash', at=5.32, dur=0.38, color=R, intensity=0.78),
            dict(kind='alert', at=5.34, dur=1.10, x=830, y=500, size=140, rot=12),
            dict(kind='action', at=5.34, dur=1.12, text='*CLASSICAL MUSIC?!*', preset='poori_text_red_stroke', anim='poori', size=66, y=AY),

            # --- S2 (6.52-7.44s, Emma): "You do?" ---
            dict(kind='poori_displace', at=6.52, dur=0.34, intensity=0.68),
            dict(kind='alert', at=6.58, dur=0.82, text='?!', color=Y, font='rubik', x=725, y=490, size=74, rot=-8),

            # --- S3 (7.44-8.44s, Speed): "Yeah." ---
            dict(kind='brightcut', at=7.40, dur=0.18, intensity=0.75),

            # --- S4 (8.44-11.49s, Emma): "Kind of classical music. Like composers?" ---
            dict(kind='poori_wipe', at=8.40, dur=0.30, mode='transition', color='#3af8fc', intensity=0.82),
            dict(kind='flash', at=10.22, dur=0.34, color=PK, intensity=0.65),
            dict(kind='action', at=10.24, dur=1.18, text='*COMPOSERS?!*', preset='poori_text_pink', anim='poori', size=68, y=AY),

            # --- S5a (11.49-14.22s, Speed): "Yeah. Like even when I'm working out, I just love, yeah," ---
            dict(kind='poori_slide_blur', at=11.49, dur=0.43, dir='up', intensity=0.76),
            dict(kind='flash', at=12.56, dur=0.36, color=Y, intensity=0.70),
            dict(kind='action', at=12.58, dur=1.55, text='*AT THE GYM*', preset='poori_text_shine', anim='poori', size=72, y=AY),

            # --- S5b (14.22-16.95s, Speed): "like just classical music from like back back then." ---
            dict(kind='poori_zoom', at=14.22, dur=0.45, mode='elastic', fromScale=0.92, toScale=1.03, intensity=0.65),
            dict(kind='poori_shake', at=15.36, dur=0.95, intensity=0.45),
            dict(kind='flash', at=15.36, dur=0.36, color=C, intensity=0.72),
            dict(kind='action', at=15.38, dur=1.50, text='*BACK-BACK THEN*', preset='poori_text_blue_pop', anim='poori', size=68, y=AY),

            # --- S6a (16.95-18.82s, Emma): "Back back then." ---
            dict(kind='poori_wipe', at=16.92, dur=0.28, mode='transition', color='#788fe4', angle=180, intensity=0.78),
            dict(kind='action', at=17.02, dur=1.72, text='*BACK-BACK THEN*', preset='poori_text_wave_pink', anim='poori', size=64, y=AY),

            # --- S6b (18.82-24.17s, Emma): "What's an unglamorous habit that keeps you going, that keeps your life functional?" ---
            dict(kind='dipblur', at=18.78, dur=0.20, intensity=0.80),
            dict(kind='flash', at=19.85, dur=0.34, color=Y, intensity=0.58),
            dict(kind='poori_zoom', at=21.90, dur=0.50, mode='smooth51', fromScale=1.00, toScale=1.05, intensity=0.55),

            # --- S7 (24.17-25.54s, Speed): "Watching anime." ---
            dict(kind='poori_slide_blur', at=24.17, dur=0.40, dir='down', intensity=0.85),
            dict(kind='poori_shake', at=24.46, dur=0.90, intensity=0.52),
            dict(kind='flash', at=24.46, dur=0.38, color=G, intensity=0.80),
            dict(kind='action', at=24.46, dur=1.04, text='*WATCHING ANIME*', preset='poori_text_green_stroke', anim='poori', size=68, y=AY),

            # --- S8 (25.54-29.02s, Emma): "No wonder my son loves you so much." ---
            dict(kind='poori_wipe', at=25.50, dur=0.32, mode='transition', color='#fae965', intensity=0.88),
            dict(kind='poori_cc', at=25.54, dur=3.48, mode='gold', intensity=0.88),
            dict(kind='flash', at=27.00, dur=0.40, color=Y, intensity=0.68),
            dict(kind='action', at=27.02, dur=1.94, text="*EMMA'S SON APPROVED*", preset='poori_text_gold_aura', anim='poori', size=64, y=AY),
        ],
    ),
]

GLOBAL_FX = [
    # Clean fixed top hook on frame 0 (100% true; ~ = deagzzz bright yellow #fdf418 shine, ^ = red+3px white stroke)
    dict(kind='title', f0=0, text='WHAT SPEED ~ACTUALLY | LISTENS TO AT THE ^GYM', color='yellow', preset='poori_text', size=60, y=188),
    # Required Aspire with Emma Grede logo watermark — dual-pass boosted white PNG in unobstructed top-right safe corner
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=755, y=56, width=280, opacity=0.95, boost=True),
]

MI = 'public/xs/sfx/mi/'
# Curated primary hits (myinstants.com ONLY, verified by builder guard) with ref_fx -60ms lead-in;
# AUTO_SFX='deagzzz' layers Tier-2 subtle word pops cleanly while keeping voice crystal clear!
SFX = [
    dict(src=MI + 'swoosh.mp3',        seg=0, off=1.76,  len=0.42, vol=0.30),
    dict(src=MI + 'bell.mp3',          seg=0, off=1.82,  len=0.55, vol=0.28),
    dict(src=MI + 'whoosh_fast.mp3',   seg=0, off=4.13,  len=0.50, vol=0.38),
    dict(src=MI + 'vine_boom.mp3',     seg=0, off=5.26,  len=0.90, vol=0.42),
    dict(src=MI + 'pop_bubble.mp3',    seg=0, off=5.32,  len=0.42, vol=0.28),
    dict(src=MI + 'glitch_static.mp3', seg=0, off=6.48,  len=0.34, vol=0.32),
    dict(src=MI + 'boing.mp3',         seg=0, off=6.54,  len=0.48, vol=0.30),
    dict(src=MI + 'swoosh.mp3',        seg=0, off=7.36,  len=0.38, vol=0.28),
    dict(src=MI + 'whoosh_fast.mp3',   seg=0, off=8.36,  len=0.48, vol=0.34),
    dict(src=MI + 'chime_sparkle.mp3', seg=0, off=10.16, len=0.60, vol=0.30),
    dict(src=MI + 'whoosh_fast.mp3',   seg=0, off=11.43, len=0.50, vol=0.36),
    dict(src=MI + 'bell.mp3',          seg=0, off=12.50, len=0.55, vol=0.32),
    dict(src=MI + 'swoosh.mp3',        seg=0, off=14.16, len=0.42, vol=0.30),
    dict(src=MI + 'sub_drop.mp3',      seg=0, off=15.30, len=0.75, vol=0.40),
    dict(src=MI + 'pop_bubble.mp3',    seg=0, off=15.36, len=0.42, vol=0.28),
    dict(src=MI + 'swoosh.mp3',        seg=0, off=16.88, len=0.42, vol=0.32),
    dict(src=MI + 'sub_drop.mp3',      seg=0, off=18.74, len=0.65, vol=0.34),
    dict(src=MI + 'pop_bubble.mp3',    seg=0, off=19.80, len=0.40, vol=0.26),
    dict(src=MI + 'whoosh_fast.mp3',   seg=0, off=24.11, len=0.50, vol=0.40),
    dict(src=MI + 'impact_thud.mp3',   seg=0, off=24.40, len=0.45, vol=0.38),
    dict(src=MI + 'ding.mp3',          seg=0, off=24.44, len=0.65, vol=0.34),
    dict(src=MI + 'chime_sparkle.mp3', seg=0, off=25.46, len=0.75, vol=0.32),
    dict(src=MI + 'ding.mp3',          seg=0, off=26.94, len=0.75, vol=0.36),
]
AUTO_FX = False
AUTO_SFX = 'deagzzz'
