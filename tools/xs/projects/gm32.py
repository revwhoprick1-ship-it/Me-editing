"""DeagzGaming -> gm32 (Reach: $15K Jynxzi, Dec 11 stream, window 1080+: POST MALONE skin, pirate token grief).
FUNNY 25/30, VISUAL 21/30 (46/60). Payoff in one line: Jynxzi gives a eulogy for the pirate token,
says "enjoy life in the moments", then a mushroom bounces him and he forgets it ever existed.
Hook = callback to the viral "pirate token" meme + a question (is he over it?). End = twist answer (*PIRATE TOKEN WHO?*).
All cuts checked on the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
CHEST = [[0.1, 535, 1060], [0.5, 515, 1260], [0.9, 515, 1450], [1.3, 555, 1390], [1.7, 575, 1390]]
_jy.make(globals(), 'gm32', 'j22',
         [(4.3, 6.35, 'keep'),      # 0 "Pirate token, come..."
          (7.7, 10.55, 'keep'),     # 1 "...inside of my chest. Sorry"
          (13.85, 17.6, 'keep'),    # 2 "Chat it doesn't hit the same anymore because you can't get the pirate token"
          (23.6, 28.8, 'keep'),     # 3 "daily reminder that life bro. All things come to an end bro, right?"
          (40.45, 45.35, 'keep'),   # 4 "There's a last time for everything. So enjoy life while you're in the moments bro"
          (47.6, 50.9, 'keep'),     # 5 mushroom bounce "Whoa I did not think that was gonna bounce me, pause"
          (52.75, 56.1, 'keep')],   # 6 "pause. I like bouncing on that thing from time to time though"
         'Jynxzi STILL isn\'t over the {#ffb300:PIRATE TOKEN} 😭', '*PIRATE TOKEN WHO?*', '1f480.png', 55.75,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(4.3, MI + 'whoosh_fast.mp3', 0.26, 0.5, None),
              (4.35, VP + 'drumroll.mp3', 0.14, 1.8, None),
              (7.75, MI + 'whoosh_deep.mp3', 0.24, 0.6, None),
              (9.4, VP + 'sad_trombone.mp3', 0.22, 1.3, None),
              (13.85, MI + 'whoosh_fast.mp3', 0.22, 0.45, None),
              (17.0, MI + 'vine_boom.mp3', 0.26, 0.9, 0.06),
              (23.6, VP + 'sad_violin.mp3', 0.16, 5.2, None),
              (27.0, MI + 'impact_thud.mp3', 0.22, 0.5, None),
              (40.45, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (40.5, VP + 'sad_violin.mp3', 0.12, 4.8, 5.0),
              (42.7, MI + 'chime_sparkle.mp3', 0.20, 1.0, None),
              (47.6, MI + 'glitch_static.mp3', 0.20, 0.3, None),
              (47.65, MI + 'boing.mp3', 0.30, 0.8, None),
              (47.9, VP + 'weeeee.mp3', 0.24, 1.4, None),
              (49.7, VP + 'mario_jump_small.mp3', 0.20, 0.6, None),
              (50.25, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (52.85, VP + 'among_us_sus.mp3', 0.26, 1.2, None),
              (54.0, MI + 'boing.mp3', 0.20, 0.7, None),
              (55.6, VP + 'sitcom_laughter_applause.mp3', 0.14, 1.4, None)],
         flashes=[(7.75, '#ffffff'), (17.0, '#ffb300'), (47.6, '#ffffff'), (50.25, '#ff1f1f'), (52.85, '#ff4fd8')],
         fx=[(4.3, dict(kind='crashzoom', dur=0.6, fromScale=1.12, toScale=1.0, intensity=0.6)),
             (4.4, dict(kind='circle', dur=1.9, okeys=CHEST, rx=120, ry=90, color="#ffb300")),
             (7.75, dict(kind='crashzoom', dur=1.7, fromScale=1.0, toScale=1.12, intensity=0.8)),
             (9.45, act('*PIRATE TOKEN DIDN\'T COME*', dur=1.05)),
             (13.85, dict(kind='crashzoom', dur=0.5, fromScale=1.1, toScale=1.0, intensity=0.6)),
             (17.0, dict(kind='meme_shake', dur=0.45, intensity=0.7, f=0.9)),
             (23.6, dict(kind='crashzoom', dur=5.2, fromScale=1.0, toScale=1.15, intensity=0.5)),
             (24.0, act('*GRIEVING*', dur=2.0)),
             (27.0, dict(kind='meme_shake', dur=0.4, intensity=0.5, f=0.9)),
             (40.45, dict(kind='crashzoom', dur=0.5, fromScale=1.12, toScale=1.0, intensity=0.6)),
             (41.0, act('*STARES INTO THE DISTANCE*', dur=1.6)),
             (47.6, dict(kind='blockglitch', dur=0.2, intensity=0.7)),
             (47.6, dict(kind='crashzoom', dur=0.6, fromScale=1.2, toScale=1.0, intensity=1.0)),
             (47.9, act('*HEALED*', dur=1.5)),
             (50.25, dict(kind='meme_shake', dur=0.5, intensity=0.8, f=0.9)),
             (52.8, dict(kind='crashzoom', dur=1.2, fromScale=1.0, toScale=1.15, intensity=0.9)),
             (54.0, dict(kind='meme_shake', dur=0.4, intensity=0.5, f=1.0))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'PIRATE': 'yellow', 'TOKEN': 'yellow', 'END': 'red', 'LAST': 'red', 'BOUNCE': 'cyan',
                   'BOUNCING': 'cyan', 'PAUSE': 'red', 'LIFE': 'cyan'}),
         face=(220, 790),
         bot=dict(x0=520, y0=330, x1=1420, y1=1050, zoom=1.0, push=0.02))
