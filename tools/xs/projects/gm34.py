"""DeagzGaming -> gm34 (Reach: $15K Jynxzi, Dec 11 stream, window 1588+: POST MALONE skin opening chests).
FUNNY 23/30, VISUAL 22/30 (45/60). Payoff in one line: "I'm gonna open this one with my wiener... wait that might be
hard. I'm flaccid. Sorry Brian." One-joke loop (~10 s) with an instant replay of "I'm flaccid".
All cuts checked on the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + ".", k + ",", k + "?", k + "!", k + "...")}
def act(text, dur=1.4, y=1250): return dict(kind="r3text", dur=dur, text=text, r3="S21", y=y, type=True)
S = lambda i, o: ("S", i, o)
CHEST = [[0.0, 530, 1010], [1.2, 530, 1010], [2.4, 530, 1010]]
_jy.make(globals(), 'gm34', 'j24',
         [(39.6, 43.3, 'keep'),     # 0 "Yo Brian, I'm gonna open this one with my wiener"
          (46.95, 50.55, 'keep'),   # 1 "Wait, that might be hard. I'm flaccid. Sorry Brian. I'm flaccid"
          (48.2, 49.35, 'keep')],   # 2 instant replay "I'm flaccid"
         'Post Malone just opened a chest with {#ff1f1f:WHAT}?? 😭', '*COULD NOT RISE TO THE OCCASION*', '1f480.png', 49.25,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(39.6, MI + 'whoosh_fast.mp3', 0.26, 0.5, None),
              (42.55, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (42.6, VP + 'among_us_sus.mp3', 0.24, 1.0, None),
              (46.95, MI + 'glitch_static.mp3', 0.18, 0.3, None),
              (47.8, VP + 'bonk.mp3', 0.24, 0.5, None),
              (48.85, VP + 'sad_trombone.mp3', 0.20, 1.6, None),
              (S(2, 0.0), MI + 'glitch_static.mp3', 0.22, 0.35, None),
              (S(2, 0.05), VP + 'transition_sfx.mp3', 0.24, 0.8, None),
              (S(2, 0.1), MI + 'camera_shutter.mp3', 0.26, 0.4, None),
              (S(2, 0.7), VP + 'sitcom_laughter_applause.mp3', 0.14, 1.4, None)],
         flashes=[(42.55, '#ff4fd8'), (47.8, '#ffffff'), (S(2, 0.0), '#ffffff')],
         fx=[(39.6, dict(kind='crashzoom', dur=0.6, fromScale=1.15, toScale=1.0, intensity=0.7)),
             (42.55, dict(kind='meme_shake', dur=0.5, intensity=0.8, f=0.9)),
             (42.7, act('*BRIAN IS CONCERNED*', dur=0.6)),
             (46.95, dict(kind='circle', dur=1.5, okeys=CHEST, rx=120, ry=90, color='#ffb300')),
             (47.8, dict(kind='meme_shake', dur=0.4, intensity=0.6, f=1.0)),
             (48.85, dict(kind='crashzoom', dur=1.7, fromScale=1.0, toScale=1.14, intensity=0.8)),
             (49.3, act('*SORRY BRIAN*', dur=1.25)),
             (S(2, 0.0), dict(kind='blockglitch', dur=0.25, intensity=0.8)),
             (S(2, 0.0), dict(kind='crashzoom', dur=1.15, fromScale=1.0, toScale=1.25, intensity=1.0))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'WIENER': 'red', 'HARD': 'yellow', 'FLACCID': 'red', 'BRIAN': 'cyan'}),
         face=(240, 800),
         bot=dict(x0=480, y0=330, x1=1380, y1=1050, zoom=1.0, push=0.02))
