"""DeagzGaming -> gm31 (Reach: $15K Jynxzi, Dec 11 stream, window 704+: POST MALONE skin locker emotes).
FUNNY 28/30, VISUAL 28/30 (56/60). Payoff in one line: Posty sheathes his sword in his pants and Jynxzi can't finish the sentence.
Flow: glow at Posty's waist -> "Did he just put it in his..." -> instant replay (circle) -> he pulls it back out ->
"he just put it in his..." -> Congratulations fire, Jynxzi crashes out -> "why is he SLAYING, chat?" -> short end card cut abruptly.
Hook = a question ("where did Posty just put his SWORD??"); the unfinished sentence is the comment bait.
All cuts checked on the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
S = lambda i, o: ('S', i, o)
WAIST = [[0.0, 540, 1525], [0.7, 545, 1520], [1.4, 540, 1525], [2.0, 540, 1525]]
_jy.make(globals(), 'gm31', 'j21',
         [(8.0, 9.6, 'keep'),       # 0 pink glow at the waist + "Slay"
          (10.3, 12.0, 'keep'),     # 1 "Did he just put it in his..." (energy ends 11.85)
          (7.0, 9.0, 'keep'),       # 2 instant replay of the sheathe
          (13.2, 14.7, 'keep'),     # 3 pulls it back out
          (16.5, 17.75, 'keep'),    # 4 "he just put it in his..." (energy ends 17.6)
          (23.4, 26.6, 'keep'),     # 5 Congratulations fire, Jynxzi crashes out
          (42.6, 45.05, 'keep')],   # 6 "yo why is he slaying, chat? why is he slaying?" (ends 44.95)
         'where did Posty just put his {#ff1f1f:SWORD}?? 😭', '*THE SWORD WAS NEVER FOUND*', '1f480.png', 44.5,
         end_tail=1.25, end_zoom=1.8,
         sfx=[(8.0, MI + 'whoosh_fast.mp3', 0.28, 0.5, None),
              (8.05, VP + 'sword.mp3', 0.26, 0.8, None),
              (11.9, VP + 'wrong_crowd_gasp.mp3', 0.30, 1.2, None),
              (S(2, 0.0), MI + 'glitch_static.mp3', 0.22, 0.35, None),
              (S(2, 0.05), VP + 'transition_sfx.mp3', 0.26, 0.8, None),
              (S(2, 0.1), MI + 'camera_shutter.mp3', 0.26, 0.4, None),
              (S(2, 0.6), VP + 'sword.mp3', 0.26, 0.8, None),
              (13.45, VP + 'sword.mp3', 0.28, 0.8, None),
              (13.5, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (17.62, MI + 'fahh.mp3', 0.24, 0.8, None),
              (23.45, VP + 'explosion.mp3', 0.20, 1.0, None),
              (23.5, MI + 'sub_drop.mp3', 0.26, 1.0, None),
              (42.6, MI + 'whoosh_fast.mp3', 0.26, 0.45, None),
              (43.3, MI + 'impact_thud.mp3', 0.28, 0.5, None),
              (44.55, VP + 'sheeeeeesh.mp3', 0.20, 0.9, None)],
         flashes=[(11.9, '#ff1f1f'), (S(2, 0.0), '#ffffff'), (13.5, '#ff4fd8'), (23.5, '#ffb300'), (43.3, '#ffb300')],
         fx=[(S(0, 0.0), dict(kind='crashzoom', dur=0.6, fromScale=1.12, toScale=1.0, intensity=0.6)),
             (8.0, dict(kind='circle', dur=1.6, okeys=WAIST, rx=125, ry=100, color='#ff1f1f')),
             (10.3, dict(kind='crashzoom', dur=1.7, fromScale=1.0, toScale=1.12, intensity=0.8)),
             (11.9, dict(kind='meme_shake', dur=0.45, intensity=0.8, f=0.3)),
             (S(2, 0.0), dict(kind='blockglitch', dur=0.25, intensity=0.8)),
             (S(2, 0.0), dict(kind='crashzoom', dur=2.0, fromScale=1.0, toScale=1.22, intensity=1.0)),
             (S(2, 0.3), dict(kind='circle', dur=1.7, okeys=WAIST, rx=125, ry=100, color='#ff1f1f')),
             (S(2, 0.15), act('*STARES IN DISBELIEF*', dur=1.8)),
             (13.5, dict(kind='meme_shake', dur=0.5, intensity=0.8, f=0.9)),
             (13.55, act('*HE PULLED IT BACK OUT*', dur=1.15)),
             (16.5, dict(kind='crashzoom', dur=1.25, fromScale=1.0, toScale=1.12, intensity=0.8)),
             (23.5, dict(kind='meme_shake', dur=0.5, intensity=0.7, f=1.4)),
             (23.7, act('*CRASHES OUT*', dur=2.7)),
             (42.6, dict(kind='crashzoom', dur=0.5, fromScale=1.12, toScale=1.0, intensity=0.6)),
             (43.3, dict(kind='meme_shake', dur=0.45, intensity=0.7, f=1.1)),
             (44.3, dict(kind='crashzoom', dur=0.75, fromScale=1.0, toScale=1.15, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'HIS': 'red', 'PUT': 'red', 'SLAY': 'yellow', 'SLAYING': 'yellow', 'CHAT': 'cyan'}),
         face=(240, 800),
         bot=dict(x0=100, y0=190, x1=700, y1=670, zoom=1.0, push=0.02))
