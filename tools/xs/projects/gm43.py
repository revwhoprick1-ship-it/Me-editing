"""DeagzGaming -> gm43 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
Thor's hammer part 1.5: after the first win they ARE worthy: "get the hammer! I'm worthy!" -> "you got the hammer" -> "so he took the hammer bro".
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm43', '../core/c6',
         [(7.45, 16.6, 'keep'), (19.25, 21.3, 'keep'), (25.25, 31.3, 'keep')],
         "finally {#ffb300:WORTHY} of Thor's hammer… 😭", '*HAMMER HEIST*', '1f480.png', 31.0,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(7.45, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (19.25, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (25.25, MI + 'whoosh_deep.mp3', 0.22, 0.6, None),
              (10.1, MI + 'impact_thud.mp3', 0.26, 0.5, None),
              (14.8, VP + 'sheeeeeesh.mp3', 0.18, 0.9, None),
              (20.4, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (28.6, VP + 'wrong_crowd_gasp.mp3', 0.24, 1.2, None),
              (30.4, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06)],
         flashes=[(19.25, '#ffffff'), (25.25, '#ffffff'), (14.8, '#ffb300'), (20.4, '#ffb300'), (28.6, '#ff1f1f'), (30.4, '#ff1f1f')],
         fx=[(7.45, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (19.25, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (25.25, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (14.8, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (20.4, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (28.6, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (30.4, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (15.0, act('*FINALLY WORTHY*', dur=1.4)),
             (30.0, act('*HAMMER GONE*', dur=1.0)),
             (30.1, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'HAMMER': 'yellow', 'WORTHY': 'cyan', 'TOOK': 'red'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
