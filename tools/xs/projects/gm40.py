"""DeagzGaming -> gm40 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
First Infinite Invasion: "wait wait, infinite invasion?" -> "what is happening?" -> "my screen is shaking" -> "it's like an alien".
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm40', '../core/c2',
         [(53.25, 57.6, 'keep'), (57.95, 64.2, 'keep'), (68.35, 79.4, 'keep')],
         'Fortnite just got {#ff1f1f:INVADED} 😭', '*WE ARE NOT ALONE*', '1f480.png', 79.0,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(53.25, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (57.95, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (68.35, MI + 'whoosh_deep.mp3', 0.22, 0.6, None),
              (56.6, VP + 'warning.mp3', 0.16, 1.2, None),
              (60.0, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (69.6, MI + 'shock.mp3', 0.24, 0.8, None),
              (78.6, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06)],
         flashes=[(57.95, '#ffffff'), (68.35, '#ffffff'), (56.6, '#ff1f1f'), (60.0, '#ff1f1f'), (69.6, '#ffffff'), (78.6, '#ff1f1f')],
         fx=[(53.25, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (57.95, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (68.35, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (56.6, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (60.0, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (69.6, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (78.6, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (62.8, act('*PANICS*', dur=1.0)),
             (73.6, act('*SPRITES EVERYWHERE*', dur=1.0)),
             (78.1, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'INFINITE': 'cyan', 'INVASION': 'red', 'HAPPENING': 'yellow', 'SHAKING': 'red', 'ALIEN': 'yellow'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
