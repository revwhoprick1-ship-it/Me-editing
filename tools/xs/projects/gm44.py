"""DeagzGaming -> gm44 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
"I left the hammer in the storm bro" -> HELP HELP HELP -> "NO! THIS CAN'T BE!" -> "Jason's dead... it's all on us now".
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm44', '../core/c11',
         [(3.35, 19.8, 'keep')],
         "he left Thor's hammer in the {#ff1f1f:STORM} 😭", '*MJOLNIR IS IN A BETTER PLACE*', '1f62d.png', 19.5,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(3.35, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (5.4, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (7.2, VP + 'warning.mp3', 0.16, 1.2, None),
              (11.6, VP + 'nooo.mp3', 0.20, 1.0, None),
              (13.3, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (17.3, VP + 'sad_trombone.mp3', 0.20, 1.6, None)],
         flashes=[(5.4, '#ff1f1f'), (11.6, '#ff1f1f'), (13.3, '#ff1f1f')],
         fx=[(3.35, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (5.4, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (11.6, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (13.3, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (8.9, act('*PANICS*', dur=1.2)),
             (18.6, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'HAMMER': 'yellow', 'STORM': 'red', 'HELP!': 'red', "CAN'T": 'red', 'DEAD': 'red'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
