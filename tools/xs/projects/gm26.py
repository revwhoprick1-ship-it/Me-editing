"""DeagzGaming -> gm26 (Reach: $15K Jynxzi, Dec 11 stream, POST MALONE skin as main focus).
Jynxzi challenges a wholesome random ("Brian") to a dance-off with the new Post Malone emotes:
fire-pillar emote -> guitar smash -> Brian's turn ("bye bye bye") -> "Brian ready?" finisher ->
"Brian, I'm gonna be honest, I'm gonna give that one to you."  No added BGM (emote music is the bed)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
def pop(img, dur=1.4, x=810, y=1480, size=300): return dict(kind='emoji', mode='photo', dur=dur, src='xs/pop/ph_' + img + '.png', x=x, y=y, size=size)
_jy.make(globals(), 'gm26', 'j16',
         [(29.85, 32.5, 'keep'), (34.6, 40.2, 'keep'), (48.2, 54.0, 'keep'), (63.3, 65.1, 'keep'),
          (76.9, 82.0, 'keep'), (85.75, 89.25, 'keep'), (92.4, 97.9, 'keep'), (104.8, 107.15, 'keep')],
         'Jynxzi challenged a random: {#ff48ec:POST MALONE} {#ffb300:DANCE OFF} 😭', '*BRIAN WON*', '1f480.png', 106.95,
         sfx=[(36.3, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (51.8, VP + 'bonk.mp3', 0.40, 0.6, None),
              (94.9, MI + 'riser.mp3', 0.18, 1.9, None),
              (96.8, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (105.95, VP + 'kids_cheering.mp3', 0.20, 1.2, None)],
         flashes=[(36.3, '#ff8a1f'), (51.8, '#ffb300'), (96.8, '#24eeff')],
         fx=[(36.3, act('*BRINGS THE FIRE*', dur=1.6, y=560)),
             (36.3, dict(kind='vipfx_shake2', dur=0.6, intensity=0.35)),
             (51.3, act('*SMASHES GUITAR*', dur=1.6)),
             (51.8, dict(kind='vipfx_shake1', dur=0.45, intensity=0.4)),
             (92.6, act('*GOES ALL OUT*', dur=1.6)),
             (105.95, pop('trophy', dur=1.2, x=880, y=1545, size=230))],
         gap=0.5, pad=(0.06, 0.15), style='vver', music=False,
         colors=C({'BRIAN': 'yellow', 'DANCE': 'pink', '-OFF': 'pink', 'OFF': 'pink', 'DANCE-OFF': 'pink',
                   'READY': 'cyan', 'HONEST': 'yellow', 'BYE': 'cyan', 'GO': 'green'}),
         face=(230, 840), end_zoom=1.8,
         bot=dict(x0=380, y0=60, x1=1505, y1=960, zoom=1.0, push=0.02))
