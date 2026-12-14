"""DeagzGaming -> gm33 (Reach: $15K Jynxzi, Dec 11 stream, window 2030+: POST MALONE skin, random kid teammate).
FUNNY 25/30, VISUAL 21/30 (46/60). Payoff in one line: a kid says something Jynxzi has to shut down ("keep it family
friendly"), then asks the odds his first game is with Jynxzi: "one in a hundred thousand".
All cuts checked on the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + ".", k + ",", k + "?", k + "!", k + "...")}
def act(text, dur=1.4, y=1250): return dict(kind="r3text", dur=dur, text=text, r3="S21", y=y, type=True)
S = lambda i, o: ("S", i, o)
_jy.make(globals(), 'gm33', 'j23',
         [(86.85, 90.3, 'keep'),    # 0 "Yo wait, what did you just say? I didn't know you meant to say that"
          (93.85, 97.62, 'keep'),   # 1 "Bro chill out bro. Keep it family friendly. Keep it family friendly."
          (7.85, 10.55, 'keep'),    # 2 "How long you been playing Fortnite for?"
          (13.8, 15.2, 'keep'),     # 3 kid: "Three, four years."
          (114.5, 117.75, 'keep'),  # 4 kid: "So what are the chances my first game is Jynxzi?"
          (118.3, 120.7, 'keep'),   # 5 "Dude, probably one in like a couple thousand"
          (123.65, 124.95, 'keep')],# 6 "One in a hundred thousand."
         'this kid said {#ff1f1f:WHAT} to Jynxzi?? 😭', '*1 IN 100K AND HE CHOSE VIOLENCE*', '1f480.png', 124.75,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(86.85, MI + 'whoosh_fast.mp3', 0.26, 0.5, None),
              (87.9, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (89.45, VP + 'wrong_crowd_gasp.mp3', 0.26, 1.1, None),
              (93.9, MI + 'glitch_static.mp3', 0.18, 0.3, None),
              (94.2, MI + 'impact_thud.mp3', 0.26, 0.5, None),
              (95.1, VP + 'warning.mp3', 0.16, 1.2, None),
              (7.85, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (13.85, VP + 'squeak.mp3', 0.22, 0.5, None),
              (114.5, MI + 'whoosh_deep.mp3', 0.24, 0.6, None),
              (116.95, MI + 'vine_boom.mp3', 0.26, 0.9, 0.06),
              (118.3, VP + 'drumroll.mp3', 0.12, 2.3, None),
              (123.7, MI + 'impact_thud.mp3', 0.28, 0.5, None),
              (124.1, VP + 'sheeeeeesh.mp3', 0.18, 0.9, None)],
         flashes=[(87.9, '#ff1f1f'), (94.2, '#ffffff'), (116.95, '#ffb300'), (123.7, '#ffb300')],
         fx=[(86.85, dict(kind='crashzoom', dur=0.6, fromScale=1.15, toScale=1.0, intensity=0.7)),
             (87.9, dict(kind='meme_shake', dur=0.45, intensity=0.8, f=0.9)),
             (88.3, act('*IN SHOCK*', dur=1.9)),
             (94.2, dict(kind='meme_shake', dur=0.4, intensity=0.6, f=1.0)),
             (95.1, dict(kind='crashzoom', dur=2.5, fromScale=1.0, toScale=1.12, intensity=0.6)),
             (95.8, act('*PROTECTS THE STREAM*', dur=1.8)),
             (7.85, dict(kind='crashzoom', dur=0.5, fromScale=1.1, toScale=1.0, intensity=0.6)),
             (13.8, dict(kind='poori_zoom', dur=1.4)),
             (114.5, dict(kind='crashzoom', dur=3.2, fromScale=1.0, toScale=1.12, intensity=0.6)),
             (116.95, dict(kind='meme_shake', dur=0.4, intensity=0.6, f=1.0)),
             (123.7, dict(kind='meme_shake', dur=0.5, intensity=0.8, f=0.9)),
             (123.7, dict(kind='crashzoom', dur=1.2, fromScale=1.0, toScale=1.15, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'SAY': 'red', 'FAMILY': 'yellow', 'FRIENDLY': 'yellow', 'JYNXZI': 'cyan', 'CHANCES': 'cyan',
                   'HUNDRED': 'yellow', 'THOUSAND': 'yellow', 'YEARS': 'yellow'}),
         face=(200, 800),
         bot=dict(x0=440, y0=300, x1=1340, y1=1020, zoom=1.0, push=0.02))
