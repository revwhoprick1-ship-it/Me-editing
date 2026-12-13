"""DeagzGaming -> gm23 (Reach: $15K Jynxzi, Dec 11 stream, Post Malone skin).
First sentence: "Oh, there's so many people here, guys need help" -> stream snipers swarm him -> knocked + eliminated, he screams
-> "I'm adding a delay bro, there's like 16 people on me" -> "Yo chat, BRB" -> the stream cuts to "Connection lost, be back soon!".
Desktop/OBS frames (app logos) skipped. Asterisk = typewriter + keyboard clicks."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.3, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
_jy.make(globals(), 'gm23', 'j11',
         [(13.15, 16.1), (24.0, 29.0, 'keep'), (30.6, 34.0), (36.4, 37.95), (41.2, 42.6, 'full')],
         'stream snipers made Jynxzi {#ff1f1f:PULL THE PLUG} 😭', '*CHAT WON*', '1f480.png', 42.3,
         sfx=[(24.1, MI + 'vine_boom.mp3', 0.34, 0.9, 0.06),
              (31.8, VP + 'pop.mp3', 0.35, 0.4, None)],
         flashes=[(24.1, '#ff1f1f'), (27.0, '#ffb300'), (36.45, '#24eeff')],
         fx=[(24.12, act('*GETS KNOCKED*', dur=1.0)),
             (24.12, dict(kind='vipfx_shake1', dur=0.5, intensity=0.45)),
             (26.0, dict(kind='vipfx_shake2', dur=0.9, intensity=0.45)),
             (41.25, act('*STREAM GOES DOWN*', dur=1.3, y=1100))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'PEOPLE': 'yellow', 'HELP': 'red', 'DELAY': 'cyan', '16': 'red', 'BRB': 'yellow', 'DYING': 'red'}),
         face=(960, 540), end_zoom=0.5)
