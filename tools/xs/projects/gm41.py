"""DeagzGaming -> gm41 (Reach: $15K CORE GAMING, Jasontheween Dec 6 Fortnite Chapter 8 stream).
Jason turns into a mech: "what is happening to me? ... alright, I'm a robot" -> "what happened to Jason?" "I'm a robot."
New-chapter content is the main focus. All cuts snapped to the waveform (no cut-offs)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jy
MI, VP = _jy.MI, _jy.VP
def C(d): return {k2: v for k, v in d.items() for k2 in (k, k + '.', k + ',', k + '?', k + '!', k + '...')}
def act(text, dur=1.4, y=1250): return dict(kind='r3text', dur=dur, text=text, r3='S21', y=y, type=True)

_jy.make(globals(), 'gm41', '../core/c4',
         [(8.85, 19.7, 'keep'), (60.5, 64.2, 'keep')],
         'Fortnite turned Jason into a {#ffb300:ROBOT} 😭', '*BEEP BOOP*', '1f480.png', 63.9,
         end_tail=1.25, end_zoom=1.6,
         sfx=[(8.85, MI + 'whoosh_fast.mp3', 0.24, 0.5, None),
              (60.5, VP + 'transition_sfx.mp3', 0.22, 0.7, None),
              (10.9, MI + 'shock.mp3', 0.24, 0.8, None),
              (16.8, VP + 'windows_11_startup_sound.mp3', 0.16, 1.4, None),
              (17.0, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06),
              (63.3, MI + 'vine_boom.mp3', 0.28, 0.9, 0.06)],
         flashes=[(60.5, '#ffffff'), (10.9, '#ffb300'), (17.0, '#ffb300'), (63.3, '#ffb300')],
         fx=[(8.85, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (60.5, dict(kind='crashzoom', dur=0.55, fromScale=1.14, toScale=1.0, intensity=0.7)),
             (10.9, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (17.0, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (63.3, dict(kind='meme_shake', dur=0.45, intensity=0.75, f=0.9)),
             (13.5, act('*TRANSFORMS*', dur=1.6)),
             (18.6, act('*ACCEPTS HIS FATE*', dur=1.0)),
             (63.0, dict(kind='crashzoom', dur=1.1, fromScale=1.0, toScale=1.16, intensity=0.9))],
         gap=0.5, pad=(0.06, 0.15), style='vver',
         colors=C({'ROBOT': 'cyan', 'HAPPENING': 'yellow', 'JASON': 'yellow', 'ROTATE': 'yellow'}),
         face=(1680, 610), top=dict(x0=1445, y0=480, x1=1905, y1=725, zoom=1.0, push=0.03),
         bot=dict(x0=480, y0=200, x1=1380, y1=920, zoom=1.0, push=0.02))
