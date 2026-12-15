"""DeagzGaming -> gm37 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream, VOD 7945+).
FUNNY 25/30, VISUAL 24/30 (49/60). Payoff in one line: they land right on Thor's hammer (new Chapter 8 Mjolnir),
"I got it!" -> "YOU ARE NOT YET WORTHY" -> try again, nope -> "you need a win".
New-chapter mechanic is the main focus. All cuts checked on the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
POP = [[0.0, 756, 1228], [2.5, 756, 1228]]
_jy.make(globals(), 'gm37', '../core/c1',
         [(14.1, 23.3, 'keep'),     # 0 "not seeing Thor's hammer anywhere -- I got it, I got it, oh my god! What? I'm not worthy. I'm not worthy"
          (35.6, 39.4, 'keep'),    # 1 "no I think I can... nope, not worthy bro. How do I get it?"
          (47.35, 53.3, 'keep')],   # 2 "grab Thor's hammer... oh, you need a win"
         'Thor\'s hammer is in Fortnite… but there\'s a {#ffb300:CATCH} 😭', '*STILL NOT WORTHY*', '1f480.png', 53.1,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(14.1, MI + 'whoosh_fast.mp3', 0.26, 0.5, None),
              (15.4, MI + 'riser.mp3', 0.14, 2.6, None),
              (17.1, VP + 'sword.mp3', 0.20, 0.7, None),
              (18.3, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (19.9, VP + 'windows_error.mp3', 0.24, 0.8, None),
              (20.6, VP + 'wrong_crowd_gasp.mp3', 0.24, 1.2, None),
              (21.75, MI + 'impact_thud.mp3', 0.26, 0.5, None),
              (35.6, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (37.6, VP + 'sad_trombone.mp3', 0.20, 1.6, None),
              (47.35, MI + 'whoosh_deep.mp3', 0.22, 0.6, None),
              (51.9, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06)],
         flashes=[(18.3, '#ffb300'), (19.9, '#ff1f1f'), (35.6, '#ffffff'), (51.9, '#ffb300')],
         fx=[(14.1, dict(kind='crashzoom', dur=0.6, fromScale=1.15, toScale=1.0, intensity=0.7)),
             (17.1, dict(kind='crashzoom', dur=1.3, fromScale=1.0, toScale=1.12, intensity=0.7)),
             (18.3, dict(kind='meme_shake', dur=0.45, intensity=0.8, f=0.9)),
             (19.9, dict(kind='meme_shake', dur=0.45, intensity=0.8, f=1.0)),
             (20.3, dict(kind='circle', dur=2.6, okeys=POP, rx=150, ry=75, color='#ff1f1f')),
             (22.9, act('*REJECTED BY THOR*', dur=0.4)),
             (35.6, dict(kind='crashzoom', dur=0.5, fromScale=1.1, toScale=1.0, intensity=0.6)),
             (37.6, dict(kind='meme_shake', dur=0.4, intensity=0.6, f=1.0)),
             (47.35, dict(kind='crashzoom', dur=4.5, fromScale=1.0, toScale=1.12, intensity=0.5)),
             (48.9, act('*ATTEMPT #3*', dur=2.6)),
             (51.9, dict(kind='crashzoom', dur=1.4, fromScale=1.0, toScale=1.18, intensity=0.9)),
             (51.9, dict(kind='meme_shake', dur=0.5, intensity=0.8, f=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'THOR\'S': 'yellow', 'HAMMER': 'yellow', 'WORTHY': 'red', 'WIN': 'cyan', 'GOT': 'cyan'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
