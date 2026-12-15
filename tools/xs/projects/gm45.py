"""DeagzGaming -> gm45 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
Chapter 8 opener: "we're playing with bots" -> "it's bots bro" -> "he just started looking around" -> "THERE'S A REAL PERSON".
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm45', '../core/c2',
         [(5.75, 9.4, 'keep'), (28.35, 34.8, 'keep'), (36.05, 40.4, 'keep'), (85.5, 94.1, 'keep')],
         'they thought the lobby was all {#ffb300:BOTS}… 😭', '*NOT A BOT*', '1f480.png', 93.8,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(5.75, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (28.35, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (36.05, MI + 'whoosh_deep.mp3', 0.22, 0.6, None),
              (85.5, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (8.8, MI + 'impact_thud.mp3', 0.26, 0.5, None),
              (30.9, VP + 'woah_roblox.mp3', 0.22, 0.9, None),
              (39.7, VP + 'sitcom_laughter_applause.mp3', 0.14, 1.4, None),
              (86.3, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (90.4, VP + 'wrong_crowd_gasp.mp3', 0.24, 1.2, None),
              (93.2, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06)],
         flashes=[(28.35, '#ffffff'), (36.05, '#ffffff'), (85.5, '#ffffff'), (86.3, '#ff1f1f'), (90.4, '#ff1f1f'), (93.2, '#ffb300')],
         fx=[(5.75, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (28.35, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (36.05, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (85.5, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (86.3, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (90.4, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (93.2, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (38.9, act('*SUSPICIOUS*', dur=1.0)),
             (92.89999999999999, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'BOTS': 'yellow', 'BOTS.': 'yellow', 'REAL': 'red', 'PERSON': 'red'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
