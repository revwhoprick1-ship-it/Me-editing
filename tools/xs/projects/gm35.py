"""DeagzGaming -> gm35 (Reach: $15K Jynxzi, Dec 11 stream, window 2478+: POST MALONE skin, muted saga part 3).
FUNNY 24/30, VISUAL 20/30 (44/60). Payoff in one line: teammates keep muting him, he says hi to silence, leaves the
squad because "the guy hates me", then tells chat "I'm only 25-teen years old".
All cuts checked on the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + ".", k + ",", k + "?", k + "!", k + "...")}
def act(text, dur=1.4, y=1250): return dict(kind="r3text", dur=dur, text=text, r3="S21", y=y, type=True)
S = lambda i, o: ("S", i, o)
_jy.make(globals(), 'gm35', 'j25',
         [(6.6, 9.55, 'keep'),      # 0 "dude won't even have a conversation bro. Just instantly muted"
          (19.9, 21.25, 'keep'),    # 1 "Yo teammates, what's up guys?"
          (30.35, 32.45, 'keep'),   # 2 "So guys, how y'all doing?" (silence)
          (33.6, 38.36, 'keep'),    # 3 "25 year old man by the way. But no, it's not bro. It's not really 25 year old man bro"
          (40.45, 45.55, 'keep'),   # 4 "The guy hates me being in the squad. So bro I'll just leave..."
          (55.45, 58.05, 'keep'),   # 5 "In chat, I'm only 25-teen years old"
          (59.0, 60.42, 'keep')],   # 6 "I'm only 25-teen."
         'Jynxzi\'s teammates keep {#ff1f1f:MUTING} him 😭', '*25-TEEN AND STILL MUTED*', '1f62d.png', 60.2,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(6.6, MI + 'whoosh_fast.mp3', 0.26, 0.5, None),
              (8.95, VP + 'windows_error.mp3', 0.24, 0.8, None),
              (19.9, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (30.35, MI + 'whoosh_deep.mp3', 0.20, 0.6, None),
              (32.3, VP + 'crickets.mp3', 0.26, 1.3, None),
              (33.65, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (40.45, VP + 'sad_violin.mp3', 0.14, 5.1, None),
              (43.3, VP + 'roblox_bye.mp3', 0.20, 0.9, None),
              (55.45, MI + 'whoosh_fast.mp3', 0.22, 0.45, None),
              (56.85, MI + 'boing.mp3', 0.24, 0.7, None),
              (59.55, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06)],
         flashes=[(8.95, '#ff1f1f'), (33.65, '#ffb300'), (56.85, '#ff4fd8'), (59.55, '#ffb300')],
         fx=[(6.6, dict(kind='crashzoom', dur=0.6, fromScale=1.15, toScale=1.0, intensity=0.7)),
             (8.95, dict(kind='meme_shake', dur=0.45, intensity=0.8, f=0.9)),
             (19.9, dict(kind='crashzoom', dur=0.5, fromScale=1.1, toScale=1.0, intensity=0.6)),
             (31.9, act('*SILENCE*', dur=0.55)),
             (33.65, dict(kind='meme_shake', dur=0.4, intensity=0.6, f=1.0)),
             (40.45, dict(kind='crashzoom', dur=5.0, fromScale=1.0, toScale=1.12, intensity=0.5)),
             (43.3, act('*LEAVES THE SQUAD*', dur=2.2)),
             (55.45, dict(kind='crashzoom', dur=0.5, fromScale=1.12, toScale=1.0, intensity=0.6)),
             (56.85, dict(kind='meme_shake', dur=0.45, intensity=0.7, f=1.0)),
             (59.55, dict(kind='crashzoom', dur=0.9, fromScale=1.0, toScale=1.18, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'MUTED': 'red', 'HATES': 'red', 'LEAVE': 'yellow', '25': 'yellow', 'TEEN': 'yellow', 'OLD': 'yellow'}),
         face=(220, 810),
         bot=dict(x0=420, y0=300, x1=1320, y1=1020, zoom=1.0, push=0.02))
