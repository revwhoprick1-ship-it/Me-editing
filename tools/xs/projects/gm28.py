"""DeagzGaming -> gm28 (Reach: $15K Jynxzi, Dec 11 stream, POST MALONE skin on screen). "Muted" saga part 2.
FUNNY_RUBRIC 25/30: a random muted Jynxzi for no reason -> he begs for peace -> gets roasted for his PIMPLE PATCH
(red circle tracked on the patch) -> "somebody pissed in this guy's cereal" -> "if I'm not wanted I'll just leave"
-> *WIPES A TEAR* -> leaves. End *HE LEFT HIS OWN SQUAD* (user pick)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '?"')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
PATCH = [[0.0, 397.8, 645.0], [0.15, 426.6, 636.0], [0.35, 439.2, 634.2], [0.55, 455.4, 645.0], [0.75, 460.8, 618.0],
         [0.95, 473.4, 639.6], [1.35, 482.4, 607.2], [1.55, 478.8, 610.8], [1.75, 462.6, 609.0], [1.95, 455.4, 600.0],
         [2.15, 471.6, 610.8], [2.35, 469.8, 609.0]]
_jy.make(globals(), 'gm28', 'j18',
         [(6.2, 9.45), (17.75, 20.5), (35.3, 39.7), (42.0, 45.35), (53.45, 59.4, 'keep'), (96.0, 98.6),
          (130.9, 136.0, 'keep'), (136.25, 138.35), (141.25, 142.75, 'keep')],
         'a random {#ff1f1f:MUTED} Jynxzi and he took it {#ffb300:PERSONALLY} 😭', '*HE LEFT HIS OWN SQUAD*', '1f62d.png', 142.6,
         sfx=[(20.1, VP + 'punch.mp3', 0.40, 0.55, None),
              (44.4, VP + 'awkward_anime.mp3', 0.26, 1.0, None),
              (55.1, MI + 'camera_shutter.mp3', 0.40, 0.5, None),
              (55.15, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06),
              (98.3, VP + 'badum_tss.mp3', 0.30, 1.0, None),
              (131.3, VP + 'sad_violin.mp3', 0.18, 4.6, None),
              (142.45, VP + 'roblox_bye.mp3', 0.35, 0.8, None)],
         flashes=[(20.1, '#ffb300'), (55.15, '#ff1f1f'), (131.3, '#24eeff')],
         fx=[(20.1, dict(kind='vipfx_shake1', dur=0.45, intensity=0.4)),
             (55.05, dict(kind='circle', dur=2.4, okeys=PATCH, rx=70, ry=58, color='#ff1f1f')),
             (55.15, dict(kind='vipfx_shake2', dur=0.5, intensity=0.35)),
             (135.0, act('*WIPES A TEAR*', dur=1.0)),
             (53.55, dict(kind='r3text', dur=2.0, text='"GROWN A*S MAN|WEARING A PIMPLE PATCH?"', r3='S06', y=1260))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'HATE': 'red', 'PUNCH': 'red', 'JAW': 'red', 'UNMUTE': 'yellow', 'DIFFERENCES': 'yellow',
                   'ANGRY': 'red', 'PIMPLE': 'red', 'PATCH': 'red', 'ROAST': 'yellow', 'FACE': 'cyan',
                   'CEREAL': 'yellow', 'WANTED': 'cyan', 'LEAVE': 'red', 'SORRY': 'cyan'}),
         face=(250, 870), end_zoom=1.8,
         bot=dict(x0=380, y0=60, x1=1505, y1=960, zoom=1.0, push=0.02))
