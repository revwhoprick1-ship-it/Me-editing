"""DeagzGaming -> gm46 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
Lobby banter: "who's bottom fragging in the squad?" "definitely you" -> "I'm the best player in this lobby" "now you're getting way ahead of yourself" -> "wow look at the new map" -> going for Thor's hammer.
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm46', '../core/c7',
         [(7.85, 13.0, 'keep'), (14.45, 26.8, 'keep'), (37.8, 40.25, 'keep')],
         "who's the {#ff1f1f:BOTTOM FRAGGER} in this squad? 😭", "*WE'LL SEE ABOUT THAT*", '1f480.png', 40.0,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(7.85, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (14.45, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (37.8, MI + 'whoosh_deep.mp3', 0.22, 0.6, None),
              (11.6, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (18.0, VP + 'sheeeeeesh.mp3', 0.18, 0.9, None),
              (21.2, VP + 'sitcom_laughter_applause.mp3', 0.14, 1.4, None),
              (23.9, VP + 'wow_2.mp3', 0.22, 1.0, None),
              (39.6, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06)],
         flashes=[(14.45, '#ffffff'), (37.8, '#ffffff'), (11.6, '#ff1f1f'), (23.9, '#ffffff'), (39.6, '#ffb300')],
         fx=[(7.85, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (14.45, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (37.8, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (11.6, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (23.9, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (39.6, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (12.0, act('*OFFENDED*', dur=1.0)),
             (39.1, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'BOTTOM': 'red', 'FRAGGING': 'red', 'BEST': 'yellow', 'PLAYER': 'yellow', 'NEW': 'cyan', 'MAP': 'cyan', 'HAMMER': 'yellow'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
