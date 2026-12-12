"""DeagzGaming -> gm19 (Reach: $15K Jynxzi, Dec 11 stream, First Person): guy says he hates Jynxzi then runs it back -> holy switch up -> first person: you can get way closer to the skin
Short + fast (hook -> build -> payoff), tight jump cuts, VVER2 paldo captions, r3 ending text."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
FACE = (220, 800)
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
_jy.make(globals(), 'gm19', 'j8', [(12.15, 17.2), (19.1, 20.5), (41.8, 43.6), (46.3, 49.0)], 'this guy hated Jynxzi… then switched up 😭', '*HOLY SWITCH UP*', '1f62d.png', 20.0,
         sfx=[(13.1, VP + 'punch.mp3', 0.4, 0.55, 2.02), (17.0, MI + 'riser.mp3', 0.2, 2.0, None), (19.2, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06)], flashes=[(19.2, '#ff1f1f'), (47.8, '#3fa9ff')], gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'HATES': 'red', 'JYNXZI': 'red', 'RUN': 'green', 'BACK': 'green', 'SWITCH': 'yellow', 'UP': 'yellow', 'FIRST': 'cyan', 'PERSON': 'cyan', 'CLOSER': 'cyan'}), face=FACE)
