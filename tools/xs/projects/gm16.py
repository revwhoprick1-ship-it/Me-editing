"""DeagzGaming -> gm16 v2 (Reach: $15K Jynxzi, Dec 11 stream, Post Malone skin): final fight as Post Malone, dies in 2nd: Yo dummy I got 1v4, would you have clutched that?
v2: short + fast (hook -> build -> payoff), tight jump cuts, VVER2 paldo captions, r3 ending text."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
_jy.make(globals(), 'gm16', 'j5', [(36.5, 47.0, 'keep'), (55.5, 57.55, 'keep'), (59.35, 60.45, 'keep')], 'Jynxzi 1v4 for the dub as Post Malone 😳', '*WOULD YOU CLUTCH THAT?*', '1f62d.png', 63.0,
         sfx=[(42.8, MI + 'riser.mp3', 0.2, 2.4, None), (45.3, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06)], flashes=[(45.3, '#ff1f1f'), (56.9, '#ffd21f')], gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'1V4': 'yellow', 'CLUTCHED': 'green', 'DUMMY': 'red'}))
