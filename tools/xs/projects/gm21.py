"""DeagzGaming -> gm21 (Reach: $15K Jynxzi, Dec 11 stream, Post Malone skin on screen the whole time).
A random squadmate (Ulo) mutes Jynxzi, not knowing who he is. Jynxzi begs to be unmuted through a teammate;
Ulo: "I'm good, dawg." Teammate relays it; Jynxzi: "I heard him, bro."
Ref-learned (Speed 2026 edit): asterisk text only on silent ACTIONS (*COVERS MOUTH*, *CRINGES*, *LAUGHING*),
real photo pop-up on the keyword (muted mic on "muted", corgi on "dawg"), colour wash + boom on reaction beats."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
FACE = (250, 850)
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.1, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y)
def pop(img, dur=1.4, x=810, y=1495, size=340): return dict(kind='emoji', mode='photo', dur=dur, src='xs/pop/ph_' + img + '.png', x=x, y=y, size=size)
_jy.make(globals(), 'gm21', 'j10',
         [(10.3, 12.95), (14.45, 18.0, 'keep'), (19.8, 21.3), (23.15, 24.3, 'keep'), (34.2, 37.25),
          (42.6, 45.4), (46.15, 51.0, 'keep'), (51.3, 52.8)],
         'bro had no idea who he just muted 😭', '*HE HEARD EVERYTHING*', '1f62d.png', 52.7,
         sfx=[(10.45, VP + 'pop.mp3', 0.45, 0.5, None),
              (16.45, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (23.3, VP + 'awkward_anime.mp3', 0.30, 1.1, None),
              (46.3, VP + 'pop.mp3', 0.45, 0.5, None),
              (47.6, VP + 'sitcom_laughter_applause.mp3', 0.22, 2.4, None),
              (51.35, MI + 'vine_boom.mp3', 0.34, 0.9, 0.06)],
         flashes=[(16.45, '#ff1f1f'), (23.3, '#24eeff'), (51.35, '#16f014')],
         fx=[(10.45, pop('mic_muted', dur=1.6)),
             (16.5, act('*COVERS MOUTH*', dur=0.85)),
             (23.3, act('*CRINGES*', dur=1.0)),
             (46.3, pop('corgi_glasses', dur=1.6, size=360, y=1480)),
             (47.6, act('*LAUGHING*', dur=1.6, y=560)),
             (47.6, dict(kind='vipfx_shake1', dur=0.5, intensity=0.35))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'MUTED': 'red', 'F**K': 'red', 'UNMUTE': 'yellow', 'SORRY': 'cyan', 'DAWG': 'yellow',
                   'GOOD': 'yellow', 'HEARD': 'green', 'KNOWS': 'cyan', 'ULO': 'red'}),
         face=(250, 900), end_zoom=1.8)
