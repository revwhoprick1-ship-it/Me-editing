"""DeagzGaming -> gm17 (Reach: $15K Jynxzi, Dec 11 stream, Post Malone skin): Jynxzi builds his Post Malone fit: shirtless, backwards hat, yellow -> I look swagged out
Short + fast (hook -> build -> payoff), tight jump cuts, VVER2 paldo captions, r3 ending text."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
FACE = (150, 850)
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
_jy.make(globals(), 'gm17', 'j6', [(11.5, 13.1), (16.0, 17.8, 'keep'), (25.7, 26.8), (34.3, 35.25), (38.0, 40.1), (41.3, 43.6)], 'Jynxzi found the best Post Malone combo 🔥', '*SWAGGED OUT*', '1f633.png', 43.0,
         sfx=[(12.7, VP + 'punch.mp3', 0.4, 0.55, 2.02), (38.0, MI + 'riser.mp3', 0.2, 1.6, None), (41.8, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06)], flashes=[(12.7, '#ff4fd8'), (41.8, '#ffd21f')], gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'SHIRTLESS': 'red', 'BACKWARDS': 'cyan', 'HAT': 'cyan', 'YELLOW': 'yellow', 'SWAGGY': 'green', 'SWAGGED': 'green', 'OUT': 'green'}), bot=dict(x0=380, y0=20, x1=1220, y1=692, zoom=1.0, push=0.02), face=FACE)
