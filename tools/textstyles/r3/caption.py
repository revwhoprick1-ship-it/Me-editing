"""Render any caption text in an APPROVED r3 style (user-picked, pixel-fitted) to a transparent PNG.

Approved (user, Dec 8): S01 S03 S06 S08 S13 S17 S18 S20 S21 S23.  Use ONLY these for DeagzGaming / DeagzDefault.
  captions (white + accent word): S01 (white / red-orange italic), S06 (white italic / pink+white outline), S20 (white / red)
  captions (one colour):          S03 red-orange italic, S08 red+white outline, S13 red+white outline italic,
                                  S17 cyan, S18 cyan-white italic
  asterisk / ending callouts:     S21 green *...*, S23 red *...*

Engine = tools/textstyles/render_text.py (the pixel-matched renderer) with the fitted look in styles/<id>_base.json.

CLI:  python3 tools/textstyles/r3/caption.py S06 "TURN AROUND|FOR A SEC" out.png --accent "TURN AROUND"
"""
import sys, os, json, copy, argparse
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import render_text as RT

APPROVED = ['S01', 'S03', 'S06', 'S08', 'S13', 'S17', 'S18', 'S20', 'S21', 'S23']
CAPTION_STYLES = ['S01', 'S06', 'S20', 'S03', 'S08', 'S13', 'S17', 'S18']
ASTERISK_STYLES = ['S21', 'S23']
FONTFILE = {'bold': 'public/fonts/lemonmilk/LEMONMILK-Bold.otf',
            'bolditalic': 'public/fonts/lemonmilk/LEMONMILK-BoldItalic.otf'}
# (base slot, accent slot) per style; single-colour styles use one slot for every word
SLOTS = {'S01': ('white', 'redor'), 'S06': ('white', 'pink+white'), 'S20': ('white', 'red')}


def load(sid):
    st = json.load(open(os.path.join(HERE, 'styles', sid + '_base.json')))
    r = st['r3']
    fonts = {}
    flat_f = [f for l in r['lines'] for f in (l.get('fonts') or [l['font']] * 99)]
    for sl, f in zip(r['word_slots'], flat_f):
        fonts.setdefault(sl, f)
    med = lambda k: float(np.median([l[k] for l in r['lines']]))
    geo = dict(size=med('size'), track=med('track'), wgap=med('wgap'), skew=med('skew'))
    return st, fonts, geo


def render(sid, lines, accent=None, width=1080, height=None, scale=1.0, max_w=1000, ss=2):
    """lines: list of strings (one per caption line). accent: list (per line) of bool lists, or None.
    Returns straight RGBA uint8 (height x width x 4), text block centred."""
    st, fonts, geo = load(sid)
    base, acc = SLOTS.get(sid, (st['r3']['word_slots'][0],) * 2)
    lh = 1.16
    size = geo['size'] * st.get('_gsize', 1.0) * scale
    n = len(lines)
    if height is None:
        height = int(size * (lh * (n - 1) + 1) + 220)
    track = geo['track'] + st.get('_gtrack', 0.0)
    canvas_pm = np.zeros((height, width, 3), np.float32); canvas_a = np.zeros((height, width), np.float32)
    # shrink to fit the widest line
    for _ in range(6):
        widths = []
        for ln in lines:
            s = _line_style(st, fonts, geo, ln, [False] * len(ln.split()), base, acc, size, track, width)
            f = RT._font_cache(RT.resolve_font_path(s['font']['file']), max(8, int(round(size * 1))))
            widths.append(sum(f.getlength(c) for c in ln) + track * size * len(ln))
        if max(widths) <= max_w:
            break
        size *= max_w / max(widths) * 0.98
    cy0 = height / 2 - size * lh * (n - 1) / 2
    for li, ln in enumerate(lines):
        words = ln.split()
        am = (accent[li] if accent else [False] * len(words))
        s = _line_style(st, fonts, geo, ln, am, base, acc, size, track, width)
        pm, a = RT.render_frame_rgba(s, ln.replace("'", '’'), width, height, cx=width / 2,
                                     cy=cy0 + li * size * lh, no_entry=True, ss=ss, auto_fit=False)
        canvas_pm = canvas_pm * (1 - a[..., None]) + pm
        canvas_a = canvas_a + a * (1 - canvas_a)
    return RT.premul_to_straight_rgba_u8(canvas_pm, canvas_a)


def _line_style(st, fonts, geo, ln, am, base, acc, size, track, width):
    s = copy.deepcopy(st)
    words = ln.split()
    slots = [acc if a else base for a in am]
    s['color_mode'] = 'word_list'
    s['word_slots'] = [slots]
    s['word_fonts'] = [[FONTFILE.get(fonts.get(sl, 'bold'), FONTFILE['bold']) for sl in slots]]
    s['font']['file'] = s['word_fonts'][0][0]
    sc = width / float(s.get('reference_width', 1440))
    s['font']['size'] = size / sc
    s['font']['tracking_em'] = track
    s['font']['word_gap_em'] = geo['wgap'] - geo['track']
    s['font']['skew_deg'] = -geo['skew'] + s.get('_dskew', 0.0)
    s['font']['stretch_x'] = 1.0
    s['layout'] = dict(s.get('layout', {}), auto_split_lines=0, asterisk_wrap=False)
    return s


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('style'); ap.add_argument('text', help="lines split by '|'"); ap.add_argument('out')
    ap.add_argument('--accent', default='', help='words to colour as accent, comma separated')
    ap.add_argument('--scale', type=float, default=1.0)
    a = ap.parse_args()
    lines = a.text.upper().split('|')
    accw = {w.strip().upper() for w in a.accent.replace(',', ' ').split() if w.strip()}
    acc = [[w.strip('?!.,') in accw for w in l.split()] for l in lines]
    img = render(a.style, lines, acc, scale=a.scale)
    cv2.imwrite(a.out, cv2.cvtColor(img, cv2.COLOR_RGBA2BGRA))
    print('wrote', a.out, img.shape)
