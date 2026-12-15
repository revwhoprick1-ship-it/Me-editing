"""DeagzGaming -> gm47 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
First person: enemy has Thor's hammer -> "hit him for 118, he's one shot" -> "he keeps running" -> eliminated -> "he thought he was a superhero".
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm47', '../core/c13',
         [(5.95, 10.9, 'keep'), (15.35, 18.8, 'keep'), (20.5, 23.65, 'keep'), (33.05, 35.8, 'keep')],
         "never trust a guy with {#ffb300:THOR'S HAMMER} 😭", '*SUPERHERO DIFF*', '1f480.png', 35.6,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(5.95, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (15.35, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (20.5, MI + 'whoosh_deep.mp3', 0.22, 0.6, None),
              (33.05, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (7.6, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (10.0, MI + 'impact_thud.mp3', 0.26, 0.5, None),
              (17.9, MI + 'impact_thud.mp3', 0.26, 0.5, None),
              (22.0, MI + 'boing.mp3', 0.24, 0.7, None),
              (33.3, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (35.3, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06)],
         flashes=[(15.35, '#ffffff'), (20.5, '#ffffff'), (33.05, '#ffffff'), (7.6, '#ffb300'), (33.3, '#ff1f1f'), (35.3, '#ffb300')],
         fx=[(5.95, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (15.35, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (20.5, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (33.05, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (7.6, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (33.3, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (35.3, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (22.4, act('*CHASES*', dur=1.0)),
             (34.7, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'HAMMER': 'yellow', '118': 'yellow', 'SHOT': 'red', 'RUNNING': 'cyan', 'SUPERHERO': 'yellow'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
