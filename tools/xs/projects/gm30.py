"""DeagzGaming -> gm30 (Reach: $15K Jynxzi, Dec 11 stream, window 812+: POST MALONE skin twerk emote in the lobby).
FUNNY 27/30, VISUAL 28/30 (55/60).
Flow (12 s, built to LOOP): twerk + "Yo, is he twerking?" -> "Wait, is he twerking?" -> instant replay (evidence)
-> laughing fit -> "Did he just twerk? What was that?" -> ABRUPT CUT (no end card) so it loops back into the twerk.
Comment trigger: the video ends on an open question ("what was that?") viewers answer in the comments."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)
S = lambda i, o: ('S', i, o)
_jy.make(globals(), 'gm30', 'j20',
         [(14.4, 19.05, 'keep'),          # 0 twerk -> "Yo, is he twerking?"
          (20.9, 22.0, 'cam'),            # 1 "Wait, is he twerking?"
          (14.45, 16.6, 'keep'),          # 2 instant replay of the twerk
          (22.0, 24.0, 'cam'),            # 3 laughing fit
          (26.9, 29.15, 'cam')],          # 4 "Did he just twerk? What was that?" -> hard cut
         'Post Malone\'s new emote should be {#ff1f1f:ILLEGAL} 😭', None, None, None,
         sfx=[(14.5, VP + 'rizz.mp3', 0.30, 1.4, None),
              (18.55, MI + 'vine_boom.mp3', 0.30, 0.9, 0.06),
              (S(2, 0.0), MI + 'whoosh_fast.mp3', 0.34, 0.5, None),
              (S(2, 0.05), MI + 'camera_shutter.mp3', 0.26, 0.4, None),
              (27.45, MI + 'impact_thud.mp3', 0.30, 0.5, None)],
         flashes=[(18.55, '#ff1f1f'), (S(2, 0.0), '#ffffff')],
         fx=[(S(0, 0.0), dict(kind='crashzoom', dur=0.6, fromScale=1.12, toScale=1.0, intensity=0.6)),
             (18.55, dict(kind='meme_shake', dur=0.5, intensity=0.8, f=0.3)),
             (S(2, 0.0), dict(kind='crashzoom', dur=2.15, fromScale=1.0, toScale=1.22, intensity=1.0)),
             (S(2, 0.15), act('*CHECKS THE REPLAY*', dur=1.8)),
             (S(3, 0.1), act('*CANNOT BREATHE*', dur=1.7)),
             (27.45, dict(kind='meme_shake', dur=0.45, intensity=0.7, f=1.1))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'TWERKING': 'red', 'TWERK': 'red', 'WHAT': 'yellow', 'THAT': 'yellow'}),
         face=(205, 800), cam_zoom=2.4,
         bot=dict(x0=570, y0=360, x1=1470, y1=1080, zoom=1.0, push=0.02))
