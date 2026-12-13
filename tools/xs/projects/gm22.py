"""DeagzGaming -> gm22 (Reach: $15K Jynxzi, Dec 11 stream, Post Malone skin + first-person scope).
Jynxzi brags about his new scoped gun, gets beamed from behind mid-scope, places #18, screams, then: "Almost. Almost."
Asterisk = silent actions, typewriter + keyboard clicks. Hook keywords coloured."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.3, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
_jy.make(globals(), 'gm22', 'j12',
         [(14.95, 16.85), (18.2, 19.75, 'keep'), (19.9, 24.85, 'keep')],
         'Jynxzi gets {#ff1f1f:BEAMED} and loses his {#ffb300:MIND} 😭', '*HE WAS NOT CLOSE*', '1f480.png', 24.7,
         sfx=[(7.8, VP + 'main_swoosh.mp3', 0.30, 0.5, None),
              (18.7, MI + 'vine_boom.mp3', 0.36, 0.9, 0.06),
              (19.75, VP + 'gta_v_wasted.mp3', 0.28, 1.4, None),
              (23.4, MI + 'awkward_moment.mp3', 0.28, 1.4, None)],
         flashes=[(18.7, '#ff1f1f'), (19.95, '#ffb300'), (23.4, '#24eeff')],
         fx=[(18.72, act('*GETS BEAMED*', dur=1.0)),
             (18.72, dict(kind='vipfx_shake1', dur=0.5, intensity=0.45)),
             (19.95, dict(kind='vipfx_shake2', dur=0.6, intensity=0.4)),
             (22.6, dict(kind='vipfx_shake1', dur=0.8, intensity=0.4))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'SCOPE': 'cyan', 'GOOD': 'green', 'BEHIND': 'red', 'SHOT': 'red', 'NO': 'red', 'GOD': 'yellow',
                   'BEAMED': 'red', 'ALMOST': 'yellow'}),
         face=(190, 830), end_zoom=1.8)
