"""DeagzGaming -> gm29 (Reach: $15K Jynxzi, Dec 11 stream: POST MALONE locker + FIRST-PERSON mode screen on screen).
FUNNY_RUBRIC 26/30: chat roast #1 (quote card) -> "same weight as last year you PSYCHO" -> *HYDRATES AGGRESSIVELY*
-> "I swear I queued squad fill" -> chat roast #2 (quote card) -> "I'm getting random teammates anyways, IDIOT".
End (non-obvious, ironic): *STILL NO TEAMMATES THO*."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
def quote(text, dur): return dict(kind='r3text', dur=dur, text=text, r3='S06', y=1260)
_jy.make(globals(), 'gm29', 'j19',
         [(67.6, 71.2, 'keep'), (71.45, 74.15), (76.8, 78.9, 'keep'), (82.6, 84.85),
          (87.3, 89.7, 'keep'), (89.75, 91.75)],
         'chat tried to {#ff1f1f:ROAST} Jynxzi… big {#ffb300:MISTAKE} 😭', '*STILL NO TEAMMATES THO*', '1f480.png', 91.6,
         sfx=[(67.7, VP + 'twitch_alert.mp3', 0.30, 0.9, None),
              (73.85, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06),
              (87.35, VP + 'twitch_alert.mp3', 0.30, 0.9, None),
              (91.45, VP + 'wtf_boom.mp3', 0.30, 0.8, None)],
         flashes=[(73.85, '#ff1f1f'), (91.45, '#ffb300')],
         fx=[(67.7, quote('"YOU KEEP ASKING FOR|CLOTHES CUZ YOU KEEP|GETTING FATTER"', 3.3)),
             (73.85, dict(kind='vipfx_shake2', dur=0.55, intensity=0.4)),
             (77.0, act('*HYDRATES AGGRESSIVELY*', dur=1.8)),
             (87.35, quote('"NOBODY WANTS TO BE|ON YOUR TEAM BRO"', 2.2)),
             (91.45, dict(kind='vipfx_shake1', dur=0.45, intensity=0.4))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'PSYCHO': 'red', 'WEIGHT': 'yellow', 'SAME': 'yellow', 'BUDDY': 'cyan', 'SWEAR': 'cyan',
                   'SQUAD': 'cyan', 'FILL': 'cyan', 'RANDOM': 'green', 'TEAMMATES': 'green', 'IDIOT': 'red',
                   'ANYWAYS': 'green'}),
         face=(250, 880), end_zoom=1.8,
         bot=dict(x0=380, y0=60, x1=1505, y1=960, zoom=1.0, push=0.02))
