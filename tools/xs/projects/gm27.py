"""DeagzGaming -> gm27 (Reach: $15K Jynxzi, Dec 11 stream, POST MALONE skin on screen).
FUNNY_RUBRIC score 28/30: violation (grandma roast, "you're not the real Jynxzi") + benign (he plays along) +
twist (Jynxzi says "me too", then denies being himself: "voice changer, I hate Jynxzi") + comment bait.
Hook: first sentence "Hey Jynxzi, my 85 year old grandma is better than you" -> comeback -> doubt -> denial -> "second-guess myself"."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def pop(img, dur=1.4, x=820, y=1490, size=330): return dict(kind='emoji', mode='photo', dur=dur, src='xs/pop/ph_' + img + '.png', x=x, y=y, size=size)
_jy.make(globals(), 'gm27', 'j17',
         [(46.5, 50.5, 'keep'), (51.0, 53.55, 'keep'), (62.4, 65.5, 'keep'), (80.7, 87.5, 'keep'), (88.5, 89.75, 'keep'),
          (184.95, 186.85, 'keep'), (190.75, 194.55, 'keep'), (201.05, 204.35, 'keep'), (208.3, 209.6, 'keep')],
         'Jynxzi convinced a hater he\'s {#ff1f1f:NOT JYNXZI} 😭', '*IT WAS HIM THE WHOLE TIME*', '1f62d.png', 209.45,
         sfx=[(47.6, VP + 'pop.mp3', 0.45, 0.5, None),
              (64.8, MI + 'ding.mp3', 0.30, 0.8, None),
              (88.65, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06),
              (193.7, MI + 'glitch_static.mp3', 0.16, 0.5, None),
              (203.45, VP + 'punch.mp3', 0.40, 0.55, None)],
         flashes=[(88.65, '#ff1f1f'), (191.6, '#24eeff'), (203.45, '#ffb300')],
         fx=[(47.6, pop('grandma_gamer', dur=1.9, size=390, y=1470)),
             (88.65, dict(kind='vipfx_shake2', dur=0.6, intensity=0.35)),
             (203.45, dict(kind='vipfx_shake1', dur=0.45, intensity=0.4))],
         gap=0.5, pad=(0.06, 0.15), style='vver', music=True,
         colors=C({'GRANDMA': 'yellow', '85': 'yellow', 'PRODIGY': 'cyan', 'REAL': 'red', 'HATE': 'red',
                   'TOO': 'green', 'VOICE': 'yellow', 'CHANGER': 'yellow', 'PUNCH': 'red', 'JAW': 'red',
                   'SECOND-GUESS': 'cyan', 'STREAMING': 'cyan', 'NOT': 'red'}),
         face=(220, 880), end_zoom=1.8,
         bot=dict(x0=380, y0=60, x1=1505, y1=960, zoom=1.0, push=0.02))
