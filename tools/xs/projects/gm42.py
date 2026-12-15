"""DeagzGaming -> gm42 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
Something gold moving on the map -> "some sort of creature moving" -> "there's a DEMOGORGON" -> "so fun".
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm42', '../core/c3',
         [(5.15, 11.3, 'keep'), (26.85, 30.05, 'keep'), (31.75, 34.55, 'keep'), (36.35, 38.5, 'keep')],
         "there's a {#ff1f1f:DEMOGORGON} in Fortnite?? 😭", '*THE UPSIDE DOWN IS HERE*', '1f480.png', 38.2,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(5.15, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (26.85, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (31.75, MI + 'whoosh_deep.mp3', 0.22, 0.6, None),
              (36.35, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (6.0, MI + 'shock.mp3', 0.24, 0.8, None),
              (29.0, VP + 'warning.mp3', 0.16, 1.2, None),
              (32.7, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (33.8, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06)],
         flashes=[(26.85, '#ffffff'), (31.75, '#ffffff'), (36.35, '#ffffff'), (6.0, '#ffb300'), (32.7, '#ff1f1f'), (33.8, '#ff1f1f')],
         fx=[(5.15, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (26.85, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (31.75, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (36.35, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (6.0, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (32.7, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (33.8, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (10.2, act('*CHECKS THE MAP*', dur=1.0)),
             (37.300000000000004, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'GOLD': 'yellow', 'MAP': 'yellow', 'CREATURE': 'red', 'DEMOGORGON': 'red', 'DEMOGORGON,': 'red', 'FUN': 'cyan'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
