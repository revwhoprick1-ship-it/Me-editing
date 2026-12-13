"""DeagzGaming -> gm24 (Reach: $15K Jynxzi, Dec 11 stream). Comment-bait misunderstanding:
a 13-year-old says his dad is "a founder" -> Jynxzi thinks the dad FOUNDED Fortnite ("your dad's name is Ryan and he founded Fortnite")
-> kid: Founder's edition (Save the World pack) -> "Oh, you have the OG game." OG players will flood comments explaining.
NOTE: Jynxzi is dead/spectating here -> Post Malone skin not on screen (campaign-focus risk, told user)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.3, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
def pop(img, dur=1.6, x=810, y=1480, size=380): return dict(kind='emoji', mode='photo', dur=dur, src='xs/pop/ph_' + img + '.png', x=x, y=y, size=size)
_jy.make(globals(), 'gm24', 'j14',
         [(27.05, 29.4), (30.0, 34.75), (40.75, 42.9), (55.4, 56.9), (60.75, 64.0), (65.75, 68.1), (69.6, 72.9),
          (79.85, 83.95), (84.85, 88.95, 'keep'), (89.0, 92.45)],
         'this kid said his dad {#ffb300:FOUNDED} Fortnite 💀', '*CEO RYAN*', '1f480.png', 92.3,
         sfx=[(62.9, VP + 'pop.mp3', 0.42, 0.5, None),
              (65.8, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06),
              (89.05, VP + 'correct_ding.mp3', 0.32, 0.8, None)],
         flashes=[(65.8, '#ff1f1f'), (89.05, '#16f014')],
         fx=[(62.9, pop('ceo_thumbs')),
             (88.0, act('*JYNXZI LOADING...*', dur=0.95))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'FOUNDER': 'yellow', 'FOUNDED': 'yellow', 'RYAN': 'cyan', 'FORTNITE': 'cyan', 'OG': 'green',
                   'UNDERSTANDING': 'red', 'EDITION': 'yellow', "FOUNDER'S": 'yellow', 'NO': 'red'}),
         face=(200, 870), end_zoom=1.8)
