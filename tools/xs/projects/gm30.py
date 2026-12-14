"""DeagzGaming -> gm30 (Reach: $15K Jynxzi, Dec 11 stream, window 812+: POST MALONE skin twerk emote in the lobby).
FUNNY 27/30, VISUAL 28/30 (55/60).
Flow (12 s, built to LOOP): twerk + "Yo, is he twerking?" -> "Wait, is he twerking?" -> instant replay (evidence)
-> laughing fit -> "Did he just twerk? What was that?" -> short end card *ARREST POSTY RN* cut ABRUPTLY at 1.25 s (no fade) so it loops back into the twerk.
Comment trigger: the video ends on an open question ("what was that?") viewers answer in the comments."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
S = lambda i, o: ('S', i, o)
LIP = [[0.0, 502, 572], [0.4, 497, 595], [0.8, 480, 590], [1.2, 450, 555], [1.45, 445, 548]]
POSTY = [[0.0, 250, 1330], [0.5, 245, 1350], [1.0, 255, 1320], [1.5, 250, 1345], [2.0, 248, 1330]]
_jy.make(globals(), 'gm30', 'j20',
         [(14.4, 19.6, 'keep'),           # 0 twerk -> "Yo, is he twerking?" (word ends 19.55 by waveform)
          (20.9, 22.4, 'cam'),            # 1 "Wait, is he twerking?" (word ends 22.12, laugh tail to 22.3)
          (14.45, 16.6, 'keep'),          # 2 instant replay of the twerk
          (22.4, 24.2, 'cam'),            # 3 laughing fit
          (26.9, 29.35, 'cam')],          # 4 ("that?" ends 29.22) "Did he just twerk? What was that?"
         'Post Malone\'s new emote should be {#ff1f1f:ILLEGAL} 😭', '*ARREST POSTY RN*', '1f62d.png', 23.1,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(14.42, MI + 'whoosh_fast.mp3', 0.30, 0.5, None),
              (15.3, VP + 'rizz.mp3', 0.34, 1.4, None),
              (15.35, VP + 'among_us_sus.mp3', 0.22, 1.2, None),
              (18.2, MI + 'sub_drop.mp3', 0.30, 1.0, None),
              (18.55, MI + 'vine_boom.mp3', 0.32, 0.9, 0.06),
              (20.9, MI + 'whoosh_deep.mp3', 0.26, 0.5, None),
              (21.7, MI + 'shock.mp3', 0.26, 0.7, None),
              (S(2, 0.0), MI + 'glitch_static.mp3', 0.22, 0.35, None),
              (S(2, 0.05), VP + 'transition_sfx.mp3', 0.28, 0.8, None),
              (S(2, 0.1), MI + 'camera_shutter.mp3', 0.26, 0.4, None),
              (S(2, 0.75), MI + 'boing.mp3', 0.18, 0.5, None),
              (S(2, 1.55), MI + 'boing.mp3', 0.18, 0.5, None),
              (22.45, VP + 'sitcom_laughter_applause.mp3', 0.12, 1.9, None),
              (26.92, MI + 'whoosh_fast.mp3', 0.26, 0.45, None),
              (27.45, MI + 'impact_thud.mp3', 0.32, 0.5, None),
              (28.4, MI + 'fahh.mp3', 0.22, 0.8, None)],
         flashes=[(18.55, '#ff1f1f'), (S(2, 0.0), '#ffffff'), (27.45, '#ffb300')],
         fx=[(S(0, 0.0), dict(kind='crashzoom', dur=0.6, fromScale=1.12, toScale=1.0, intensity=0.6)),
             (14.45, dict(kind='circle', dur=0.85, okeys=POSTY, rx=170, ry=230, color='#ff1f1f')),
             (15.3, dict(kind='circle', dur=1.45, okeys=LIP, rx=120, ry=85, color='#ff1f1f')),
             (15.3, dict(kind='crashzoom', dur=1.4, fromScale=1.0, toScale=1.12, intensity=0.9)),
             (15.35, act('*BITES LIP*', dur=1.35)),
             (18.55, dict(kind='meme_shake', dur=0.5, intensity=0.8, f=0.3)),
             (20.9, dict(kind='crashzoom', dur=1.3, fromScale=1.15, toScale=1.0, intensity=0.8)),
             (21.7, dict(kind='meme_shake', dur=0.4, intensity=0.6, f=0.9)),
             (S(2, 0.0), dict(kind='blockglitch', dur=0.25, intensity=0.8)),
             (S(2, 0.0), dict(kind='crashzoom', dur=2.15, fromScale=1.0, toScale=1.22, intensity=1.0)),
             (S(2, 0.15), act('*CHECKS THE REPLAY*', dur=1.8)),
             (S(2, 0.3), dict(kind='circle', dur=1.8, okeys=POSTY, rx=170, ry=230, color='#ff1f1f')),
             (22.4, dict(kind='poori_shake', dur=1.9, intensity=0.35)),
             (22.5, act('*CANNOT BREATHE*', dur=1.6)),
             (26.9, dict(kind='crashzoom', dur=0.5, fromScale=1.12, toScale=1.0, intensity=0.6)),
             (27.45, dict(kind='meme_shake', dur=0.45, intensity=0.8, f=1.1)),
             (28.4, dict(kind='crashzoom', dur=0.8, fromScale=1.0, toScale=1.15, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'TWERKING': 'red', 'TWERK': 'red', 'WHAT': 'yellow', 'THAT': 'yellow'}),
         face=(215, 866), cam_zoom=1.95,
         bot=dict(x0=570, y0=360, x1=1470, y1=1080, zoom=1.0, push=0.02))
