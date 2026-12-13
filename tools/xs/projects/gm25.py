"""DeagzGaming -> gm25 (Reach: $15K Jynxzi, Dec 11 stream, FIRST-PERSON mode + POST MALONE song).
In first person, Post Malone's "Circles" comes on: "Best part. Right here." -> he sings, leans back on "LET IT GO",
rips his shirt off, throws the headset, arms up -> "Chat, sorry if that made you cry" -> "Your Post Malone has bangers."
No added BGM (the Post Malone song is the bed). Asterisk = typewriter + keyboard clicks."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
_jy.make(globals(), 'gm25', 'j15',
         [(21.1, 24.6, 'keep'), (37.0, 51.3, 'keep'), (99.4, 102.1, 'cam'), (105.05, 107.9)],
         'a {#ff48ec:POST MALONE} song came on and Jynxzi {#ff1f1f:LOST IT} 😭', '*CHAT IS CRYING*', '1f62d.png', 107.7,
         sfx=[(41.7, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (99.45, MI + 'awkward_moment.mp3', 0.26, 1.4, None)],
         flashes=[(41.7, '#ff48ec'), (45.4, '#ffb300'), (99.45, '#24eeff')],
         fx=[(45.4, act('*TAKES SHIRT OFF*', dur=1.5)),
             (45.4, dict(kind='vipfx_shake1', dur=0.5, intensity=0.4)),
             (47.2, act('*THROWS HEADSET*', dur=1.3)),
             (41.7, dict(kind='vipfx_shake2', dur=0.6, intensity=0.35))],
         gap=0.5, pad=(0.06, 0.15), style='vver', music=False,
         colors=C({'GO': 'pink', 'LET': 'pink', 'COLD': 'cyan', 'CRY': 'cyan', 'BANGERS': 'yellow', 'BANGER': 'yellow',
                   'MALONE': 'pink', 'POST': 'pink', 'BEST': 'yellow', 'PART': 'yellow', 'FLAME': 'red'}),
         face=(230, 820), end_zoom=1.8)
