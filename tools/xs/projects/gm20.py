"""DeagzGaming -> gm20 (Reach: $15K Jynxzi, Dec 11 stream, First Person): Jynxzi finds a Jonesy statue in first person,
gets jumped right there (killer stands in front of the statue), then: "Long live Jonesy."
Hook -> build -> payoff, every cut stays on the same story; payoff line on the full-screen facecam (he says it)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
_jy.make(globals(), 'gm20', 'j9',
         [(13.85, 18.5), (31.0, 38.85, 'keep'), (57.9, 58.38, 'cam')],
         'rip jonesy you would’ve loved first person 🥀', '*LONG LIVE JONESY*', '1f62d.png', 58.3,
         sfx=[(14.4, VP + 'punch.mp3', 0.38, 0.55, 2.02), (35.0, MI + 'riser.mp3', 0.20, 2.4, None),
              (37.45, MI + 'vine_boom.mp3', 0.34, 0.9, 0.06)],
         flashes=[(37.45, '#ff1f1f')], gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'JONESY': 'yellow', 'STATUE': 'cyan', 'DRINK': 'red', 'IDIOT': 'red', 'LIVE': 'yellow', 'LONG': 'yellow'}),
         bot=dict(x0=470, y0=0, x1=1595, y1=900, zoom=1.0, push=0.02), face=(235, 870), end_zoom=1.8, cam_zoom=1.8, end_aud=(58.38, 58.72))
