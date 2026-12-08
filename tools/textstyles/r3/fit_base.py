"""Fit r3 ref captions starting FROM the old trained deagzzz presets (render_text.py engine).

Geometry comes from the r3 geo fit (styles/<id>.json 'lines').  Look starts from the
nearest trained preset per colour slot, then a small set of multipliers + colours is
fitted against the ref frame.  Output: styles/<id>_base.json (render_text style) and
$R3OUT/<id>_base_cmp.png (REF / REPLICA / DIFF x4).

Run: R3OUT=<dir> python3 tools/textstyles/r3/fit_base.py S13 S06
"""
import sys, os, json, copy, time, argparse
import numpy as np, cv2
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import fit as F3
import r3render as R
import render_text as RT

TS = os.path.dirname(HERE)
OUT = os.environ.get('R3OUT', os.path.join(HERE, 'out'))
os.makedirs(OUT, exist_ok=True)
FONTFILE = {'bold': 'public/fonts/lemonmilk/LEMONMILK-Bold.otf',
            'bolditalic': 'public/fonts/lemonmilk/LEMONMILK-BoldItalic.otf'}
ENDING = {'S07', 'S21', 'S22', 'S23'}


def preset(name):
    return json.load(open(os.path.join(TS, 'deagzzz_%s.json' % name)))


def base_for(key, tid):
    """(preset name, slot name or None) to start from for an r3 colour slot key."""
    cls, _, stroke = key.partition('+')
    if stroke:
        return 'red_stroke_lime', 'line0'
    if cls in ('red', 'redor', 'orange'):
        return ('aura_crimson_bevel', None) if tid in ENDING else ('checking_orange_type', None)
    if cls == 'pink':
        return 'pink_italic', None
    if cls in ('cyan', 'cyanw'):
        return 'cyan_italic', None
    if cls in ('green', 'greeny'):
        return 'money_lime', None
    if cls in ('yellow', 'yellow2'):
        return 'white_yellow_accent', 'accent'
    return 'white_yellow_accent', 'base'


def slot_spec(pname, sname):
    d = preset(pname)
    sp = RT.resolve_slot_spec(d, sname or '__none__')
    gl = [g for g in d.get('glow', []) if g.get('color') not in (None, 'inherit')]
    if sp['glow_color'] in (None, 'inherit') and gl:
        sp['glow_color'] = gl[0]['color']
    return d, dict(fill=sp['fill'], glow_color=sp['glow_color'], glow_scale=sp['glow_scale'],
                   bevel=sp['bevel'], stroke=sp['stroke'])


class BaseFit:
    def __init__(self, t):
        self.t = t
        g = json.load(open(os.path.join(HERE, 'styles', t['id'] + '.json')))
        self.f = F3.Fit(t)
        self.f.p = g['p']; self.f.geo_loss = g['metrics']['geo']
        self.geo = g['lines']
        self.f.make_bg(); self.f.measure_colors()
        self.keys = list(self.f.slots.keys())
        cnt = {k: self.f.slot_of.count(k) for k in self.keys}
        main = max(self.keys, key=lambda k: cnt[k])
        specs = {}
        for k in self.keys:
            pn, sn = base_for(k, t['id'])
            d, sp = slot_spec(pn, sn)
            specs[k] = sp
            if k == main:
                self.base_name = pn; base = d
        st = copy.deepcopy(base)
        st['name'] = 'deagzzz_r3b_' + t['id']
        st['color_mode'] = 'word_list'
        st['slots'] = specs
        for gl in st.get('glow', []):
            gl['color'] = 'inherit'
        st['texture'] = {'shine_sweep': {'enabled': False}, 'turbulence': {'enabled': False}, 'flicker': {'enabled': False}}
        self.st0 = st
        self.pnames = {k: base_for(k, t['id']) for k in self.keys}
        # init colours from the ref measurement (keeps the preset's look, ref's hue)
        self.c0 = {k: (np.array(R.hex2rgb(self.f.slots[k]['fill_top'])), np.array(R.hex2rgb(self.f.slots[k]['fill_bot'])))
                   for k in self.keys}
        o = np.maximum.reduce(self.f.outs)
        dt = cv2.distanceTransform((o < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        self.wmap = np.exp(-dt / 14.0)[..., None]
        self.wmap[~(self.f.pad | (o > 0.02))] = 0
        self.wmap = self.wmap[::2, ::2]

    # q = [k_so, k_sb, k_sd, k_go, k_gr, edge_blur, k_bv] + per slot [top3, bot3, glow_scale, stroke_w]
    NGLOB = 8

    def q0(self):
        q = [1, 1, 1, 1, 1, self.st0['font'].get('edge_blur_px', 0.6), 1, 0.0]
        for k in self.keys:
            sp = self.st0['slots'][k]
            sw = sp['stroke'].get('width', 0.0) if sp['stroke'].get('enabled') else 0.0
            q += list(self.c0[k][0]) + list(self.c0[k][1]) + [sp['glow_scale'], sw]
        return np.array(q, float)

    def bounds(self):
        lo = [0, 0.3, 0, 0, 0.3, 0, 0, -10]; hi = [2.5, 2.5, 2.5, 3, 2.5, 0.9, 2, 10]
        for k in self.keys:
            st = '+' in k
            c = np.concatenate(self.c0[k])
            lo += list(np.clip(c - 0.06, 0, 1)) + [0, 0 if not st else 1.0]
            hi += list(np.clip(c + 0.06, 0, 1) + 1e-3) + [3, 0.01 if not st else 16]
        return np.array(lo), np.array(hi)

    def style(self, q):
        st = copy.deepcopy(self.st0)
        k_so, k_sb, k_sd, k_go, k_gr, eb, k_bv, dsk = q[:8]
        st['_dskew'] = float(dsk)
        for s in st.get('shadow', []):
            s['opacity'] = s['opacity'] * k_so; s['blur'] = s['blur'] * k_sb
            s['dx'] = s['dx'] * k_sd; s['dy'] = s['dy'] * k_sd
        for g in st.get('glow', []):
            g['opacity'] = g['opacity'] * k_go; g['radius'] = g['radius'] * k_gr
        st['font']['edge_blur_px'] = float(eb)
        j = 8
        for k in self.keys:
            sp = st['slots'][k]
            top, bot = q[j:j + 3], q[j + 3:j + 6]
            sp['fill'] = {'type': 'linear_gradient', 'angle_deg': 180,
                          'stops': [[0.0, R.rgb2hex(top)], [1.0, R.rgb2hex(bot)]]}
            sp['glow_scale'] = float(q[j + 6])
            if '+' in k:
                sp['stroke'] = dict(sp['stroke'], enabled=True, width=float(q[j + 7]), color='#ffffff',
                                    position=getattr(self, 'spos', 'center'))
            for b in ('highlight_strength', 'shadow_strength'):
                if b in sp['bevel']:
                    sp['bevel'][b] = sp['bevel'][b] * k_bv
            j += 8
        return st

    def render(self, st, ss=1):
        W, H = self.f.W, self.f.H
        out = self.f.bg.copy()
        k = 0
        for li, g in enumerate(self.geo):
            words = self.f.lines[li]
            s = copy.deepcopy(st)
            s['word_slots'] = [[self.f.slot_of[k + i] for i in range(len(words))]]
            fams = g.get('fonts') or [g['font']] * len(words)
            s['font']['file'] = FONTFILE.get(fams[0], FONTFILE['bolditalic'])
            s['word_fonts'] = [[FONTFILE.get(x, FONTFILE['bolditalic']) for x in fams]]
            sc = W / float(s.get('reference_width', 1440))
            s['font']['size'] = g['size'] / sc
            s['font']['tracking_em'] = g['track']
            s['font']['word_gap_em'] = g['wgap'] - g['track']
            s['font']['skew_deg'] = -g['skew'] + st.get('_dskew', 0.0)
            s['font']['stretch_x'] = 1.0
            s['layout'] = dict(s.get('layout', {}), auto_split_lines=0, asterisk_wrap=False)
            pm, a = RT.render_frame_rgba(s, ' '.join(words), W, H, cx=g['cx'], cy=g['cy'], no_entry=True,
                                         ss=ss, auto_fit=False)
            out = out * (1 - a[..., None]) + pm
            k += len(words)
        return np.clip(out, 0, 1)

    @staticmethod
    def grad(im):
        g = im.mean(2)
        return np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3)) + np.abs(cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3))

    def resid(self, q):
        out = self.render(self.style(q))
        if not hasattr(self, 'gref'):
            self.gref = self.grad(self.f.roi)
        r1 = ((out - self.f.roi)[::2, ::2] * self.wmap).ravel()
        r2 = ((self.grad(out) - self.gref)[::2, ::2] * self.wmap[..., 0]).ravel() * 0.8
        return np.concatenate([r1, r2])

    def fit(self, nfev=250):
        q = self.q0(); lo, hi = self.bounds()
        q = np.clip(q, lo + 1e-6, hi - 1e-6)
        t = time.time()
        bs = None
        for dk in (-8, -6, -4, -2, 0, 2, 4, 6, 8):
            qq = q.copy(); qq[7] = dk
            l = float(np.mean(self.resid(qq) ** 2))
            if bs is None or l < bs[0]: bs = (l, dk)
        q[7] = bs[1]
        if any('+' in k for k in self.keys):
            best = None
            for pos in ('inner', 'center'):
                self.spos = pos
                for sw in (3.0, 5.0, 7.0, 9.0):
                    qq = q.copy(); j = 8
                    for k in self.keys:
                        if '+' in k: qq[j + 7] = sw
                        j += 8
                    l = float(np.mean(self.resid(qq) ** 2))
                    if best is None or l < best[0]: best = (l, pos, qq)
            self.spos, q = best[1], best[2]
        print('INIT dskew', bs[1], 'stroke', getattr(self, 'spos', None), flush=True)
        # Powell in normalised [0,1] space (render has integer font sizes -> not differentiable)
        sp = hi - lo
        fz = lambda z: float(np.mean(self.resid(lo + np.clip(z, 0, 1) * sp) ** 2))
        z = (q - lo) / sp
        r = minimize(fz, z, method='Powell', bounds=[(0, 1)] * len(z),
                     options=dict(maxfev=nfev, xtol=1e-3, ftol=1e-6))
        r.x = lo + np.clip(r.x, 0, 1) * sp
        self.q = r.x; self.st = self.style(r.x)
        out = self.render(self.st, ss=2)
        o = np.maximum.reduce(self.f.outs)
        dt = cv2.distanceTransform((o < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        e = np.abs(out - self.f.roi).mean(2) * 255
        self.m = dict(text=round(float(e[o > 0.5].mean()), 2), near12=round(float(e[(dt > 0) & (dt <= 12)].mean()), 2),
                      pad=round(float(e[self.f.pad].mean()), 2), base=self.base_name)
        print('BASE', self.t['id'], self.m, 'secs', round(time.time() - t, 1), flush=True)
        self.out = out

    def save(self):
        st = copy.deepcopy(self.st)
        st['r3'] = dict(stroke_position=getattr(self, 'spos', None), id=self.t['id'], text=self.t['text'], lines=self.geo,
                        word_slots=self.f.slot_of, from_presets={k: list(v) for k, v in self.pnames.items()},
                        metrics=self.m)
        json.dump(st, open(os.path.join(HERE, 'styles', self.t['id'] + '_base.json'), 'w'), indent=1)
        diff = np.clip(np.abs(self.out - self.f.roi) * 4, 0, 1)
        lab = lambda im, s: cv2.putText((im[:, :, ::-1] * 255).astype(np.uint8).copy(), s, (8, 24), 0, 0.7, (0, 255, 255), 2)
        v = np.vstack([lab(self.f.roi, self.t['id'] + ' REF'), lab(self.out, 'REPLICA (base: %s)' % self.base_name),
                       lab(diff, 'DIFF x4')])
        cv2.imwrite(os.path.join(OUT, self.t['id'] + '_base_cmp.png'), v)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('ids', nargs='+'); ap.add_argument('--nfev', type=int, default=900)
    a = ap.parse_args()
    T = {t['id']: t for t in json.load(open(os.path.join(HERE, 'targets.json')))}
    for i in a.ids:
        b = BaseFit(T[i]); b.fit(a.nfev); b.save()
