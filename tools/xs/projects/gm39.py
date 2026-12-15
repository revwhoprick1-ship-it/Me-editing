"""DeagzGaming -> gm39 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
Thor's hammer part 2: "you got Thor's hammer! can I get it? they said you could... I'm flying!" -> "how are you doing that?"
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm39', '../core/c8',
         [(17.45, 24.35, 'keep'), (27.45, 34.8, 'keep')],
         "Thor's hammer in Fortnite lets you do {#ffb300:WHAT}?? 😭", '*FINALLY WORTHY*', '1f480.png', 34.5,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(17.45, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (27.45, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (18.0, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (23.2, VP + 'fast_rocket_whoosh_1714.mp3', 0.22, 1.0, None),
              (30.5, VP + 'wow_2.mp3', 0.22, 1.0, None),
              (33.3, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06)],
         flashes=[(27.45, '#ffffff'), (18.0, '#ffb300'), (23.2, '#ffffff'), (30.5, '#ffb300'), (33.3, '#ffb300')],
         fx=[(17.45, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (27.45, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (18.0, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (23.2, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (30.5, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (33.3, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (22.6, act('*TAKES OFF*', dur=1.4)),
             (33.6, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'HAMMER': 'yellow', 'FLYING': 'cyan', 'HOW': 'red', 'DOING': 'red'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
