"""DeagzGaming -> gm36 (Reach: $15K Jynxzi, Dec 11 stream, window 3400+: POST MALONE skin in the lobby).
FUNNY 23/30, VISUAL 20/30 (43/60). Payoff in one line: "my name is Nicholas and this is ridiculous, I got mad, got me
money and it is deliciousness" -- the worst freestyle ever, in front of shirtless... jersey Posty.
All cuts checked on the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + ".", k + ",", k + "?", k + "!", k + "...")}
def act(text, dur=1.4, y=1250): return dict(kind="r3text", dur=dur, text=text, r3="S21", y=y, type=True)
S = lambda i, o: ("S", i, o)
_jy.make(globals(), 'gm36', 'j26',
         [(3.0, 4.85, 'keep'),      # 0 laughing "Bro, oh my god!"
          (10.5, 12.15, 'keep'),    # 1 "It's frickin' ridiculous, dude."
          (12.95, 14.3, 'keep'),    # 2 "That's frickin' ridiculous."
          (17.95, 23.6, 'keep')],   # 3 "Yo my name is Nicholas and this is ridiculous. I got mad, got me money, and it is deliciousness"
         'Jynxzi dropped the {#ffb300:WORST} freestyle ever 💀', '*GRAMMY NOMINATED BTW*', '1f480.png', 23.3,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(3.0, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (10.5, VP + 'transition_sfx.mp3', 0.20, 0.7, None),
              (12.95, MI + 'impact_thud.mp3', 0.22, 0.5, None),
              (17.95, MI + 'riser.mp3', 0.14, 0.9, None),
              (18.95, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (20.2, MI + 'impact_thud.mp3', 0.26, 0.5, None),
              (21.4, VP + 'cash_money.mp3', 0.20, 0.8, None),
              (22.7, VP + 'sheeeeeesh.mp3', 0.18, 0.9, None),
              (23.2, VP + 'kids_cheering.mp3', 0.12, 1.4, None)],
         flashes=[(18.95, '#ffb300'), (20.2, '#ffffff'), (22.7, '#ffb300')],
         fx=[(3.0, dict(kind='crashzoom', dur=0.6, fromScale=1.15, toScale=1.0, intensity=0.7)),
             (3.3, act('*CANNOT BREATHE*', dur=1.5)),
             (12.95, dict(kind='meme_shake', dur=0.35, intensity=0.5, f=1.0)),
             (17.95, dict(kind='crashzoom', dur=1.0, fromScale=1.0, toScale=1.1, intensity=0.7)),
             (18.95, dict(kind='meme_shake', dur=0.4, intensity=0.7, f=0.9)),
             (20.2, dict(kind='meme_shake', dur=0.4, intensity=0.7, f=1.1)),
             (20.6, act('*SPITS FIRE*', dur=1.4)),
             (22.7, dict(kind='crashzoom', dur=0.9, fromScale=1.0, toScale=1.18, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'RIDICULOUS': 'yellow', 'NICHOLAS': 'cyan', 'MONEY': 'yellow', 'DELICIOUSNESS': 'red', 'MAD': 'red'}),
         face=(240, 900), top=dict(x0=20, y0=720, x1=620, y1=1040, zoom=1.0, push=0.03),
         bot=dict(x0=520, y0=0, x1=1320, y1=640, zoom=1.0, push=0.02))
