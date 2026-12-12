"""DeagzGaming -> gm15 v2 (Reach: $15K Jynxzi, Dec 11 stream, First Person): random kid flexes his Siege rank on Jynxzi (1.9 KD champ) -> you are probably just cheating
v2: short + fast (hook -> build -> payoff), tight jump cuts, VVER2 paldo captions, r3 ending text."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
_jy.make(globals(), 'gm15', 'j4', [(10.6, 12.15), (12.7, 13.95), (39.1, 40.2), (41.9, 45.3), (59.7, 62.45), (63.35, 64.45)], 'this kid flexed his Siege rank on Jynxzi 💀', '*1.9 KD CHAMP*', '1f480.png', 64.4,
         sfx=[(11.3, VP + 'punch.mp3', 0.4, 0.55, 2.02), (60.0, MI + 'riser.mp3', 0.2, 2.1, None), (62.2, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06)], flashes=[(42.7, '#ffd21f'), (62.2, '#ff1f1f')], gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'SIEGE': 'cyan', 'PRO': 'green', 'CHAMP': 'yellow', 'KD': 'yellow', 'NINE': 'yellow', 'CHEATING': 'red'}))
