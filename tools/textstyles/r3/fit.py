"""Fit one r3 caption style to its ref frame with the SAME words.

usage: R3OUT=dir python3 tools/textstyles/r3/fit.py S13 [S06 ...]
targets.json entry: id, n (10fps frame no.), text (\n = line break), roi [y0,y1],
  cls (fill class per word), stroke (stroke class or null per word), fonts ('b'|'bi' per word), xclip [x0,x1].
Writes tools/textstyles/r3/styles/<id>.json and $R3OUT/<id>_cmp.png (REF / REPLICA / DIFF x4).
"""
import sys, os, json, time, argparse
import numpy as np, cv2
from scipy.optimize import minimize, least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r3render as R

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = R.ROOT
OUT = os.environ.get('R3OUT', '/tmp/r3out')
os.makedirs(OUT, exist_ok=True); os.makedirs(os.path.join(HERE, 'styles'), exist_ok=True)
CAPR = 0.79   # LEMON MILK cap height / font size

CLS = {
    'white': lambda r, g, b: (r > 0.86) & (g > 0.86) & (b > 0.86),
    'red': lambda r, g, b: (r > 0.78) & (g < 0.30) & (b < 0.36),
    'pink': lambda r, g, b: (r > 0.82) & (g > 0.22) & (g < 0.58) & (b > 0.25) & (b < 0.62) & (r - g > 0.35),
    'orange': lambda r, g, b: (r > 0.85) & (g > 0.25) & (g < 0.62) & (b < 0.28),
    'yellow': lambda r, g, b: (r > 0.82) & (g > 0.78) & (b < 0.5),
    'cyan': lambda r, g, b: (r < 0.6) & (g > 0.72) & (b > 0.68),
    'green': lambda r, g, b: (g > 0.75) & (r < 0.78) & (b < 0.5),
}
CLS['yellow2'] = lambda r, g, b: (r > 0.85) & (g > 0.62) & (b < 0.72) & (r - b > 0.28)
CLS['grey'] = lambda r, g, b: (r > 0.68) & (g > 0.68) & (b > 0.68) & ((np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)) < 0.1)
CLS['redor'] = lambda r, g, b: CLS['red'](r, g, b) | CLS['orange'](r, g, b)
CLS['cyanw'] = lambda r, g, b: CLS['cyan'](r, g, b) | CLS['white'](r, g, b)
CLS['greeny'] = lambda r, g, b: CLS['green'](r, g, b) | CLS['yellow'](r, g, b)
FONTAB = {'b': 'bold', 'bi': 'bolditalic'}


def load_frame(k):
    cap = cv2.VideoCapture(os.path.join(ROOT, 'footage/deagzzz3/ending.mp4'))
    cap.set(1, k); ok, im = cap.read()
    return im[:, :, ::-1].astype(np.float32) / 255.0


def classmask(roi, names):
    r, g, b = roi[..., 0], roi[..., 1], roi[..., 2]
    m = np.zeros(roi.shape[:2], bool)
    for n in names:
        m |= CLS[n](r, g, b)
    return m


def split_rows(mask, n):
    """Split a text mask into n line bands by the deepest valleys of the row profile."""
    prof = cv2.GaussianBlur(mask.sum(1).astype(np.float32)[:, None], (1, 0), 3).ravel()
    rows = np.where(prof > prof.max() * 0.08)[0]
    a, b = rows[0], rows[-1]
    if n == 1:
        return [(a, b)]
    cuts = []
    seg = (b - a) / n
    for i in range(1, n):
        c0 = int(a + seg * i - seg * 0.35); c1 = int(a + seg * i + seg * 0.35)
        cuts.append(c0 + int(np.argmin(prof[c0:c1])))
    edges = [a] + cuts + [b]
    out = []
    for i in range(n):
        sub = np.where(prof[edges[i]:edges[i + 1] + 1] > prof.max() * 0.08)[0]
        out.append((edges[i] + sub[0], edges[i] + sub[-1]))
    return out


class Fit:
    def __init__(self, t):
        self.t = t
        self.full = load_frame(6 * (t['n'] - 1))
        self.y0, y1 = t['roi']
        self.roi = self.full[self.y0:y1]
        self.H, self.W = self.roi.shape[:2]
        self.lines = [ln.split(' ') for ln in t['text'].split('\n')]
        self.nL = len(self.lines)
        self.nw = sum(len(l) for l in self.lines)
        self.wcls = t['cls']
        self.wstroke = t.get('stroke') or [None] * self.nw
        self.wfont = [FONTAB.get(x, x) for x in (t.get('fonts') or ['bi'] * self.nw)]
        self.hs = any(self.wstroke)
        clip = np.ones((self.H, self.W), bool)
        if 'xclip' in t:
            clip[:, :t['xclip'][0]] = 0; clip[:, t['xclip'][1]:] = 0
        names = set(self.wcls) | set(x for x in self.wstroke if x)
        self.clip = clip
        self.tx = (classmask(self.roi, names) & clip).astype(np.float32)
        self.fillm = (classmask(self.roi, set(self.wcls)) & clip).astype(np.float32)
        self.lw = []; k = 0
        for l in self.lines:
            self.lw.append(list(range(k, k + len(l)))); k += len(l)

    # p = [grow, shrink, sdx, sdy] + per line [size, track, cx, cy, skew, wgap]
    def line_geo(self, p, li):
        q = p[4 + 6 * li: 10 + 6 * li]
        return dict(font=self.wfont[self.lw[li][0]], fonts=[self.wfont[i] for i in self.lw[li]],
                    size=q[0], track=q[1], cx=q[2], cy=q[3] - self.y0, skew=q[4], wgap=q[5])

    def word_masks(self, p, ss=2):
        ms = []
        for li in range(self.nL):
            ms += R.layout_masks([self.lines[li]], self.line_geo(p, li), self.W, self.H, ss=ss)
        return ms

    def shapes(self, p):
        ms = self.word_masks(p)
        outs, fills = [], []
        for i, m in enumerate(ms):
            if self.wstroke[i]:
                outs.append(R.shift(R.grow(m, p[0]), p[2], p[3])); fills.append(R.shrink(m, p[1]))
            else:
                outs.append(m); fills.append(m)
        return ms, outs, fills

    def gloss(self, p):
        ms = self.word_masks(p)
        st = [m for i, m in enumerate(ms) if self.wstroke[i]]
        ns = [m for i, m in enumerate(ms) if not self.wstroke[i]]
        o, f = [], []
        if st:
            u = np.maximum.reduce(st); o.append(R.shift(R.grow(u, p[0]), p[2], p[3])); f.append(R.shrink(u, p[1]))
        if ns:
            u = np.maximum.reduce(ns); o.append(u); f.append(u)
        o = np.maximum.reduce(o); f = np.maximum.reduce(f)
        return float(np.mean((o - self.tx) ** 2) + np.mean((f - self.fillm) ** 2))

    def clean_tx(self):
        """Init-only mask: drop small blobs and stray column groups far from the text body."""
        m = (self.tx > 0).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
        keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 25
        return keep[lab].astype(np.float32)

    @staticmethod
    def main_span(band, gap):
        cols = np.where(band.sum(0) > 1)[0]
        if len(cols) == 0:
            return 0, band.shape[1] - 1
        groups = [[cols[0], cols[0], 0.0]]
        for c in cols[1:]:
            if c - groups[-1][1] > gap:
                groups.append([c, c, 0.0])
            groups[-1][1] = c
        for g in groups:
            g[2] = band[:, g[0]:g[1] + 1].sum()
        tot = sum(g[2] for g in groups)
        gs = [g for g in groups if g[2] > 0.04 * tot]
        return gs[0][0], gs[-1][1]

    def fit_geo(self):
        txc = self.clean_tx()
        bands = split_rows(txc, self.nL)
        p = [4.0 if self.hs else 0, -1.0 if self.hs else 0, 0.0, 0.0]
        for li, (a, b) in enumerate(bands):
            ln = set(self.wcls[i] for i in self.lw[li]) | set(self.wstroke[i] for i in self.lw[li] if self.wstroke[i])
            band = (classmask(self.roi[a:b + 1], ln) & self.clip[a:b + 1]).astype(np.float32) * txc[a:b + 1]
            rp = band.sum(1); rr = np.where(rp > 0.25 * rp.max())[0]
            capH = (rr[-1] - rr[0]) if len(rr) > 2 else (b - a)
            x0, x1 = self.main_span(band, 0.9 * capH)
            xs = np.array([x0, x1])
            if any(self.wstroke[i] for i in self.lw[li]):
                capH -= 2 * p[0]
            size = capH / CAPR
            cx = (xs[0] + xs[-1]) / 2; cy = (a + b) / 2 + self.y0
            wref = xs[-1] - xs[0]
            g = dict(font=self.wfont[self.lw[li][0]], fonts=[self.wfont[i] for i in self.lw[li]], size=size, track=0.0,
                     cx=cx, cy=cy - self.y0, skew=0.0, wgap=0.0)
            m = np.maximum.reduce(R.layout_masks([self.lines[li]], g, self.W, self.H, ss=1))
            xm = np.where(m.sum(0) > 0)[0]
            w0 = xm[-1] - xm[0] if len(xm) else wref
            nch = sum(len(w) for w in self.lines[li]) + len(self.lines[li]) - 1
            track = (wref - w0) / max(1, (nch - 1) * size)
            p += [size, float(np.clip(track, -0.02, 0.3)), cx, cy, 0.0, 0.0]
        self.bands = bands
        # coarse grid per line on size/track/skew (avoids Powell local minima)
        for li in range(self.nL):
            j = 4 + 6 * li; s0 = p[j]; best = (self.gloss(p), p[j], p[j + 1], p[j + 4])
            for sf in np.linspace(0.75, 1.15, 9):
                for tr in np.linspace(-0.02, 0.3, 9):
                    for sk in (0.0, -6.0, 6.0):
                        pp = list(p); pp[j] = s0 * sf; pp[j + 1] = tr; pp[j + 4] = sk
                        l = self.gloss(pp)
                        if l < best[0]: best = (l, pp[j], tr, sk)
            p[j], p[j + 1], p[j + 4] = best[1], best[2], best[3]
        print('GEO0', [round(x, 2) for x in p], round(self.gloss(p), 5), flush=True)
        lo, hi = [], []
        lo += [0, -5, -4, -4] if self.hs else [0, 0, 0, 0]
        hi += [10, 6, 4, 4] if self.hs else [0, 0, 0, 0]
        for li in range(self.nL):
            s0, cx, cy = p[4 + 6 * li], p[6 + 6 * li], p[7 + 6 * li]
            lo += [s0 * 0.85, -0.05, cx - 25, cy - 12, -12, -0.1]
            hi += [s0 * 1.15, 0.35, cx + 25, cy + 12, 12, 0.5]
        free = [i for i in range(len(p)) if hi[i] > lo[i]]
        p = [float(np.clip(v, lo[i], hi[i])) for i, v in enumerate(p)]

        def f(q):
            pp = list(p)
            for i, v in zip(free, q): pp[i] = v
            return self.gloss(pp)
        for it in range(3):
            r = minimize(f, [p[i] for i in free], method='Powell', bounds=[(lo[i], hi[i]) for i in free],
                         options=dict(maxiter=6000, xtol=1e-3, ftol=1e-8))
            for i, v in zip(free, r.x): p[i] = float(v)
        self.p = p
        self.geo_loss = float(r.fun)
        print('GEO', self.t['id'], [round(x, 3) for x in p], 'loss', round(self.geo_loss, 5), flush=True)
        return p

    # ---------- background (inpaint under the text + glow) ----------
    def make_bg(self):
        ms, outs, fills = self.shapes(self.p)
        o = np.maximum(np.maximum.reduce(outs), self.tx)
        full_o = np.zeros(self.full.shape[:2], np.float32)
        full_o[self.y0:self.y0 + self.H] = o
        k = int(self.t.get('bg_pad', 40))
        mask = cv2.dilate((full_o > 0.02).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))
        im8 = (self.full * 255).astype(np.uint8)
        bg = cv2.inpaint(im8, mask, 21, cv2.INPAINT_TELEA).astype(np.float32) / 255.0
        self.bg = bg[self.y0:self.y0 + self.H]
        self.pad = mask[self.y0:self.y0 + self.H] > 0
        return self.bg

    # ---------- colours (measured) ----------
    def measure_colors(self):
        self.ms, self.outs, self.fills = self.shapes(self.p)
        groups = {}
        self.slot_of = []
        for i in range(self.nw):
            key = self.wcls[i] + ('+' + self.wstroke[i] if self.wstroke[i] else '')
            self.slot_of.append(key); groups.setdefault(key, []).append(i)
        self.slots = {}
        for key, idx in groups.items():
            f = np.maximum.reduce([self.fills[i] for i in idx])
            core = (R.shrink(f, 1.2) > 0.9) & (self.fillm > 0)
            if core.sum() < 20:
                core = R.shrink(f, 1.2) > 0.9
            ys = np.where(core.any(1))[0]
            yA, yB = ys[0], ys[-1]
            yy = np.arange(self.H)[:, None]
            top = core & (yy < yA + (yB - yA) * 0.3); bot = core & (yy > yA + (yB - yA) * 0.7)
            ct = np.median(self.roi[top], 0) if top.any() else np.median(self.roi[core], 0)
            cb = np.median(self.roi[bot], 0) if bot.any() else ct
            sl = dict(fill_top=R.rgb2hex(ct), fill_bot=R.rgb2hex(cb))
            if self.wstroke[idx[0]]:
                sl.update(stroke_w=self.p[0], stroke_shrink=self.p[1], stroke_dx=self.p[2], stroke_dy=self.p[3],
                          stroke_color='#ffffff')
            gc = (ct + cb) / 2
            sl['glow'] = [dict(r=3.0, op=0.5, color=R.rgb2hex(gc)), dict(r=16.0, op=0.5, color=R.rgb2hex(gc))]
            self.slots[key] = sl
        print('COLORS', json.dumps({k: (v['fill_top'], v['fill_bot']) for k, v in self.slots.items()}), flush=True)

    # ---------- appearance ----------
    NG = 19  # params per slot

    def set_stroke_geo(self, g):
        if not self.hs:
            return
        if getattr(self, '_sg', None) is not None and np.allclose(self._sg, g):
            return
        self._sg = np.array(g, float)
        for i, m in enumerate(self.ms):
            if self.wstroke[i]:
                self.outs[i] = R.shift(R.grow(m, g[0]), g[2], g[3]); self.fills[i] = R.shrink(m, g[1])

    def style_from(self, q):
        if self.hs:
            self.set_stroke_geo(q[-4:])
        st = dict(soft=q[0], shadow=dict(dx=q[1], dy=q[2], blur=q[3], op=q[4], color=R.rgb2hex(q[5:8])), slots={})
        k = 8
        for key, sl in self.slots.items():
            s2 = dict(sl)
            s2['glow'] = [dict(r=q[k], op=q[k + 1], color=R.rgb2hex(q[k + 2:k + 5])),
                          dict(r=q[k + 5], op=q[k + 6], color=R.rgb2hex(q[k + 7:k + 10]))]
            s2['fill_top'] = R.rgb2hex(q[k + 10:k + 13]); s2['fill_bot'] = R.rgb2hex(q[k + 13:k + 16])
            if 'stroke_w' in s2:
                s2['stroke_color'] = R.rgb2hex(q[k + 16:k + 19])
                s2.update(stroke_w=float(q[-4]), stroke_shrink=float(q[-3]), stroke_dx=float(q[-2]), stroke_dy=float(q[-1]))
            k += self.NG
            st['slots'][key] = s2
        return st

    def render(self, st, bg=None):
        return R.composite_shapes(self.bg if bg is None else bg, self.fills, self.outs, self.slot_of, st)

    def fit_look(self):
        q = [0.5, 3.0, 4.0, 6.0, 0.5, 0.0, 0.0, 0.0]
        lo = [0.0, -12, -12, 0.5, 0.0, 0, 0, 0]
        hi = [1.2, 14, 16, 30, 1.0, 0.6, 0.6, 0.6]
        for key, sl in self.slots.items():
            g = R.hex2rgb(sl['glow'][0]['color'])
            q += [3.0, 0.6] + list(g) + [18.0, 0.6] + list(g) + list(R.hex2rgb(sl['fill_top'])) + list(R.hex2rgb(sl['fill_bot'])) + [1, 1, 1]
            lo += [0.5, 0.0, 0, 0, 0, 4.0, 0.0, 0, 0, 0] + [0] * 9
            hi += [12, 1.6, 1, 1, 1, 60, 1.6, 1, 1, 1] + [1] * 9
        if self.hs:
            q += list(self.p[0:4]); lo += [0, -5, -4, -4]; hi += [10, 6, 4, 4]
        q = np.clip(q, np.array(lo) + 1e-6, np.array(hi) - 1e-6)
        o = np.maximum.reduce(self.outs)
        dt = cv2.distanceTransform((o < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        self.wmask = (np.exp(-dt / 14.0) * self.pad).astype(np.float32)[..., None]
        ref = self.roi

        def resid(qq):
            out = self.render(self.style_from(qq))
            return ((out - ref) * self.wmask)[::2, ::2].ravel()
        t0 = time.time()
        r = least_squares(resid, q, bounds=(lo, hi), diff_step=1e-3, max_nfev=int(self.t.get('nfev', 40)))
        self.q = r.x
        self.st = self.style_from(r.x)
        self.metrics()
        print('LOOK', self.t['id'], self.m, 'secs', round(time.time() - t0, 1), flush=True)

    def metrics(self):
        out = self.render(self.st)
        o = np.maximum.reduce(self.outs)
        dt = cv2.distanceTransform((o < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        txt = o > 0.5
        near = (dt > 0) & (dt <= 12)
        e = np.abs(out - self.roi).mean(2) * 255
        self.m = dict(text=round(float(e[txt].mean()), 2), near12=round(float(e[near].mean()), 2),
                      pad=round(float(e[self.pad].mean()), 2), geo=round(self.geo_loss, 4))
        return self.m

    def save(self):
        d = dict(id=self.t['id'], text=self.t['text'], p=self.p, lines=[self.line_geo(self.p, li) for li in range(self.nL)],
                 slot_of=self.slot_of, style=self.st, metrics=self.m)
        json.dump(d, open(os.path.join(HERE, 'styles', self.t['id'] + '.json'), 'w'), indent=1)

    def stills(self):
        out = self.render(self.st)
        diff = np.clip(np.abs(out - self.roi) * 4, 0, 1)
        lab = lambda im, s: cv2.putText((im[:, :, ::-1] * 255).astype(np.uint8).copy(), s, (8, 24), 0, 0.7, (0, 255, 255), 2)
        v = np.vstack([lab(self.roi, self.t['id'] + ' REF'), lab(out, 'REPLICA'), lab(diff, 'DIFF x4')])
        cv2.imwrite(os.path.join(OUT, self.t['id'] + '_cmp.png'), v)


def run(t):
    F = Fit(t)
    F.fit_geo(); F.make_bg(); F.measure_colors(); F.fit_look(); F.save(); F.stills()
    return F


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('ids', nargs='+'); a = ap.parse_args()
    T = {t['id']: t for t in json.load(open(os.path.join(HERE, 'targets.json')))}
    for i in a.ids:
        run(T[i])
