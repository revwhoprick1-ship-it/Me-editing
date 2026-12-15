"""DeagzGaming -> gm38 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
First win of Chapter 8: team wipe -> #1 INFINITE ROYALE -> "do we continue to run?" -> "you keep your loot, it's infinite" -> "our infinity continues".
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm38', '../core/c5',
         [(7.65, 12.45, 'keep'), (16.45, 21.3, 'keep'), (44.35, 50.1, 'keep'), (53.25, 59.65, 'keep'), (92.7, 97.0, 'keep')],
         "they WON… but the game didn't {#ffb300:END} 😭", '*GG? NEVER HEARD OF HER*', '1f480.png', 96.8,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(7.65, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (16.45, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (44.35, MI + 'whoosh_deep.mp3', 0.22, 0.6, None),
              (53.25, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (92.7, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (9.5, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (17.8, VP + 'kids_cheering.mp3', 0.14, 1.4, None),
              (46.0, MI + 'shock.mp3', 0.24, 0.8, None),
              (55.3, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (95.5, VP + 'sheeeeeesh.mp3', 0.18, 0.9, None)],
         flashes=[(16.45, '#ffffff'), (44.35, '#ffffff'), (53.25, '#ffffff'), (92.7, '#ffffff'), (9.5, '#ffb300'), (17.8, '#ffb300'), (55.3, '#ff4fd8'), (95.5, '#ffb300')],
         fx=[(7.65, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (16.45, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (44.35, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (53.25, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (92.7, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (9.5, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (17.8, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (55.3, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (95.5, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (19.4, act('*INFINITE ROYALE*', dur=1.0)),
             (48.6, act('*CONFUSED*', dur=1.0)),
             (95.89999999999999, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'WIPE': 'red', 'CONTINUE': 'yellow', 'RUN': 'yellow', 'INFINITE': 'cyan', 'INFINITY': 'cyan', 'LOOT': 'yellow', 'CONTINUES': 'yellow'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
