"""DeagzGaming -> gm18 (Reach: $15K Jynxzi, Dec 11 stream, Post Malone skin): is this Post Malone skin the most customizable skin ever? 30 options
Short + fast (hook -> build -> payoff), tight jump cuts, VVER2 paldo captions, r3 ending text."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
FACE = (165, 820)
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
_jy.make(globals(), 'gm18', 'j7', [(12.85, 17.7), (23.4, 26.4), (29.2, 31.3)], 'Post Malone got the craziest Fortnite skin 😳', '*30 OPTIONS*', '1f633.png', 31.0,
         sfx=[(16.8, VP + 'punch.mp3', 0.4, 0.55, 2.02), (29.3, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06)], flashes=[(16.8, '#ffd21f'), (29.3, '#3fa9ff')], gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'CUSTOMIZABLE': 'yellow', '30': 'yellow', 'OPTIONS': 'yellow', 'NFL': 'cyan', 'OG': 'cyan', 'POST': 'red', 'MALONE': 'red'}), face=FACE)
