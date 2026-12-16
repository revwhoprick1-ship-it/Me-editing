"""SigmaOhio caption fitter (same words on the same ref frame -> REF | REPLICA | DIFF x4).

usage: SOUT=/tmp/claude-0/sig/fit python3 tools/sigma/sfit2.py T01 [T02 ...]
targets: tools/sigma/targets.json  {id, src, frame, text ('\\n' = new line), roi [y0,y1], cls (per word colour
class), fonts (per word b|bi), stroke (optional per word 'white'|None), slot (optional per word style slot name)}
Geometry is fitted on EDGES (Sobel of luma) so the white-top gradient fill does not matter.
Writes tools/sigma/styles/<id>.json (geo + per-slot look + metrics) and $SOUT/<id>_cmp.png.
"""
import os, sys, json, time, argparse
import numpy as np, cv2
from scipy.optimize import minimize, least_squares
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stext as S

OUT = os.environ.get('SOUT', '/tmp/claude-0/sig/fit'); os.makedirs(OUT, exist_ok=True)
CLS = {
    'white': lambda r, g, b: (r > 0.80) & (g > 0.80) & (b > 0.80),
    'red': lambda r, g, b: (r > 0.70) & (g < 0.35) & (b < 0.40),
    'yellow': lambda r, g, b: (r > 0.78) & (g > 0.72) & (b < 0.55),
    'green': lambda r, g, b: (g > 0.65) & (r < 0.65) & (b < 0.55),
    'cyan': lambda r, g, b: (r < 0.60) & (g > 0.68) & (b > 0.70),
    'magenta': lambda r, g, b: (r > 0.70) & (g < 0.45) & (b > 0.55),
    'orange': lambda r, g, b: (r > 0.85) & (g > 0.3) & (g < 0.65) & (b < 0.3),
}


DEEP = os.environ.get('SIGMA_DEEP') == '1'      # preset model: Deep Glow octave stack + 2-tier shadow
TAG = 'D' if DEEP else ''


def load(src, k):
    cap = cv2.VideoCapture(os.path.join(S.ROOT, src)); cap.set(1, k); ok, im = cap.read()
    return im[:, :, ::-1].astype(np.float32) / 255.0


def edges(g, s=1.0):
    g = cv2.GaussianBlur(g, (0, 0), s)
    return np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3))


class Fit:
    def __init__(self, t):
        self.t = t
        self.full = load(t['src'], t['frame'])
        self.y0, self.y1 = t['roi']
        self.roi = self.full[self.y0:self.y1]
        self.H, self.W = self.roi.shape[:2]
        self.lines = [l.split(' ') for l in t['text'].split('\n')]
        self.words = [w for l in self.lines for w in l]
        n = len(self.words)
        self.fonts = t.get('fonts') or ['bi'] * n
        self.cls = t['cls']
        self.stroke = t.get('stroke') or [None] * n
        self.slot = t.get('slot') or [c + ('+s' if s else '') for c, s in zip(self.cls, self.stroke)]
        r, g, b = self.roi[..., 0], self.roi[..., 1], self.roi[..., 2]
        m = np.zeros((self.H, self.W), bool)
        for c in set(self.cls) | {'white'} | set(x for x in self.stroke if x):
            m |= CLS[c](r, g, b)
        n_, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
        keep = np.zeros(n_, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 30
        self.tm = keep[lab]
        lum = self.roi @ np.float32([0.299, 0.587, 0.114])
        self.E = edges(lum)

    def geo(self, p):
        return dict(size=p[0], track=p[1], cx=p[2], cy=p[3] - self.y0, skew=p[4], wgap=p[5], lh=p[6])

    def masks(self, p, ss=2):
        return S.layout(self.lines, self.fonts, self.geo(p), self.W, self.H, ss)

    def ncc(self, p, ss=2):
        ms, _ = self.masks(p, ss)
        e = edges(np.maximum.reduce(ms))
        w = self.wwin
        a = (e - e.mean()) * w; b = (self.E - self.E.mean()) * w
        return float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9))

    def size_pen(self, size, skew=0.0, wgap=0.05):
        # size: edge-measured cap height prior (+-2.5%); skew: Lemon Milk italic is already slanted, keep extra skew ~0 (+-1.5 deg);
        # wgap: fitted 0.05 em on the clean targets, never let words merge
        return ((size - self.sp) / (0.025 * self.sp)) ** 2 + (skew / 1.5) ** 2 + ((wgap - 0.05) / 0.06) ** 2

    def fit_geo(self):
        # init from the colour mask: class pixels (+ white parts touching them), then NCC grid around it
        r_, g_, b_ = self.roi[..., 0], self.roi[..., 1], self.roi[..., 2]
        cm = np.zeros((self.H, self.W), bool)
        for c in set(self.cls) | set(x for x in self.stroke if x):
            cm |= CLS[c](r_, g_, b_)
        n_, lab, st, _ = cv2.connectedComponentsWithStats(cm.astype(np.uint8), 8)
        keep = np.zeros(n_, bool); keep[1:] = (st[1:, cv2.CC_STAT_AREA] >= 40) & (st[1:, cv2.CC_STAT_HEIGHT] >= 12)
        cm = keep[lab]
        # main band: rows with most class pixels
        near = cv2.dilate(cm.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        tm = cm.copy() if self.t.get('init_cls_only') else (self.tm | cm)
        tm = cv2.morphologyEx(tm.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 1), np.uint8)) > 0
        n_, lab, st, _ = cv2.connectedComponentsWithStats(tm.astype(np.uint8), 8)
        ok = np.zeros(n_, bool)
        for i in range(1, n_):
            ok[i] = (cm & (lab == i)).sum() >= 30
        tm = ok[lab]
        prof = cv2.GaussianBlur(tm.sum(1).astype(np.float32)[:, None], (1, 0), 3).ravel()
        band = prof > 0.15 * prof.max()
        tm[~band] = False
        n_, lab, st, _ = cv2.connectedComponentsWithStats(tm.astype(np.uint8), 8)
        keep = np.zeros(n_, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 60
        tm = keep[lab]
        if self.t.get('box'):   # manual text box (frame px x0,x1,y0,y1) when the colour mask is fooled (white text on white bg)
            bx0, bx1, by0, by1 = self.t['box']
            tm = np.zeros_like(tm); tm[by0 - self.y0:by1 - self.y0, bx0:bx1] = True
        rows = np.where(tm.sum(1) > 3)[0]; cols = np.where(tm.sum(0) > 1)[0]
        nL = len(self.lines)
        f = S.font('b', 200); capR = (f.getbbox('H')[3] - f.getbbox('H')[1]) / 200
        hgt = rows[-1] - rows[0] + 1
        size0 = (hgt if nL == 1 else hgt / (1 + 1.25 * (nL - 1) * capR) ) / capR
        # size prior: cap height from the strongest top (dark->bright) and bottom (bright->dark) luma edges
        sp = self.t.get('size_prior')
        if sp is None and nL == 1:
            L = cv2.cvtColor((self.roi * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
            ya, yb = max(1, rows[0] - 30), min(self.H - 1, rows[-1] + 30)
            dy = np.diff(L, axis=0)[ya:yb, cols[0]:cols[-1] + 1]
            pos = np.clip(dy, 0, None).sum(1); neg = np.clip(-dy, 0, None).sum(1)
            mid = (len(pos)) // 2
            tp = int(np.argmax(pos[:mid + 10])); bt = mid - 10 + int(np.argmax(neg[mid - 10:]))
            capE = bt - tp
            if 50 <= capE <= 80: sp = capE / capR
        self.sp = float(sp or 79.5)
        size0 = self.sp
        print('DBG rows', rows[0], rows[-1], 'cols', cols[0], cols[-1], 'size0', round(size0,1), 'prior', round(self.sp,1), flush=True)
        p0 = [size0, 0.14, (cols[0] + cols[-1]) / 2, (rows[0] + rows[-1]) / 2 + self.y0, 0.0, 0.0, 1.25]
        self.wwin = np.zeros((self.H, self.W), np.float32)
        self.wwin[max(0, rows[0] - 25):rows[-1] + 25, max(0, cols[0] - 40):cols[-1] + 40] = 1
        self.xr = (max(0, cols[0] - 110), min(self.W, cols[-1] + 110))
        best = (-9, p0)
        for sf in np.linspace(0.96, 1.04, 5):
            for tr in np.linspace(0.0, 0.3, 7):
                pp = list(p0); pp[0] = size0 * sf; pp[1] = tr
                v = self.ncc(pp, 1)
                if v > best[0]: best = (v, pp)
        p = best[1]
        for dx in (-12, -6, 0, 6, 12):
            for dy in (-8, -4, 0, 4, 8):
                pp = list(p); pp[2] += dx; pp[3] += dy
                v = self.ncc(pp, 1)
                if v > best[0]: best = (v, pp)
        print('INIT', [round(x, 2) for x in best[1]], round(best[0], 4), flush=True)
        p = best[1]
        free = [0, 1, 2, 3, 4, 5] + ([6] if nL > 1 else [])
        sc = np.array([1.0, 0.01, 1.0, 1.0, 1.0, 0.01, 0.01])

        def f(q):
            pp = list(p)
            for i, v in zip(free, q): pp[i] = v * sc[i]
            return -self.ncc(pp) + self.size_pen(pp[0], pp[4], pp[5]) * 0.02
        for it in range(2):
            r = minimize(f, [p[i] / sc[i] for i in free], method='Powell', options=dict(maxiter=4000, xtol=1e-2, ftol=1e-6))
            for i, v in zip(free, r.x): p[i] = float(v * sc[i])
        self.p = p; self.geo_ncc = -float(r.fun)
        print('GEO', self.t['id'], [round(x, 3) for x in p], 'ncc', round(self.geo_ncc, 4), flush=True)

    def make_bg(self):
        ms, self.bands = self.masks(self.p, 4)
        self.ms = ms
        o = np.maximum(np.maximum.reduce(ms), self.tm.astype(np.float32))
        full_o = np.zeros(self.full.shape[:2], np.uint8); full_o[self.y0:self.y1] = (o > 0.02)
        k = int(self.t.get('bg_pad', 34))
        mask = cv2.dilate(full_o, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))
        bg = cv2.inpaint((self.full * 255).astype(np.uint8), mask, 25, cv2.INPAINT_TELEA).astype(np.float32) / 255
        self.bg = bg[self.y0:self.y1]; self.pad = mask[self.y0:self.y1] > 0
        self.bpw = []
        for li, ws in enumerate(self.lines):
            self.bpw += [self.bands[li]] * len(ws)

    # look params per slot: fill_top3 fill_bot3 g0 g1 bev_r bev_hi bev_lo glowA(r,op) glowB(r,op) glowcol3 stroke_w strokecol3
    NS = 19

    def slots(self):
        return list(dict.fromkeys(self.slot))

    def init_q(self):
        q, lo, hi = [0.4, 5.0, 9.0, 7.0, 0.85], [0.0, -15, -15, 0.5, 0.0], [1.5, 20, 25, 30, 1.0]
        for sn in self.slots():
            idx = [i for i, s in enumerate(self.slot) if s == sn]
            m = np.maximum.reduce([self.ms[i] for i in idx])
            core = cv2.erode((m > 0.9).astype(np.uint8), np.ones((3, 3))) > 0
            b0, b1 = self.bpw[idx[0]]
            yy = np.arange(self.H)[:, None]
            top = core & (yy < b0 + 0.25 * (b1 - b0)); bot = core & (yy > b0 + 0.75 * (b1 - b0))
            ct = np.median(self.roi[top], 0) if top.any() else np.ones(3)
            cb = np.median(self.roi[bot], 0) if bot.any() else ct
            st = 3.0 if any(self.stroke[i] for i in idx) else 0.0
            q += list(ct) + list(cb) + [0.3, 0.9, 2.0, 0.4, 0.3, 4.0, 0.6, 22.0, 0.5] + list(cb) + [st, 1, 1, 1] + [1.5, 0.5]
            lo += [0] * 6 + [-0.5, 0.2, 0.3, 0, 0, 0.5, 0, 6, 0] + [0] * 3 + [0, 0, 0, 0] + [0.2, 0]
            hi += [1] * 6 + [0.8, 1.5, 6, 1.5, 1.5, 10, 2, 60, 2] + [1] * 3 + ([8, 1, 1, 1] if st else [0.001, 1, 1, 1]) + [5, 1]
        if DEEP:   # ambient shadow (blur, op) appended at the end
            q += [40.0, 0.35]; lo += [10.0, 0.0]; hi += [120.0, 1.0]
        q = np.clip(q, np.array(lo) + 1e-6, np.array(hi) - 1e-6)
        return q, lo, hi

    def styles(self, q):
        sh = dict(dx=float(q[1]), dy=float(q[2]), blur=float(q[3]), op=float(q[4]), color='#000000')
        out = {}
        k = 5
        for sn in self.slots():
            v = q[k:k + self.NS]; k += self.NS
            out[sn] = dict(soft=float(q[0]), shadow=sh, fill_top=S.rgb2hex(v[0:3]), fill_bot=S.rgb2hex(v[3:6]),
                           g0=float(v[6]), g1=float(v[7]), bev_r=float(v[8]), bev_hi=float(v[9]), bev_lo=float(v[10]), bev_ang=0.0,
                           glow=[dict(r=float(v[11]), op=float(v[12]), color=S.rgb2hex(v[15:18])),
                                 dict(r=float(v[13]), op=float(v[14]), color=S.rgb2hex(v[15:18]), **({'oct': 5} if DEEP else {}))],
                           stroke_w=float(v[18]), stroke_color=S.rgb2hex(v[19:22]), edge_w=float(v[22]), edge_op=float(v[23]))
            if DEEP:
                out[sn]['shadow2'] = dict(blur=float(q[-2]), op=float(q[-1]), color='#000000')
        return out

    def render(self, q):
        sts = self.styles(q)
        out = self.bg
        L = []
        for sn, s in sts.items():
            idx = [i for i, x in enumerate(self.slot) if x == sn]
            L.append((s, S.word_layers([self.ms[i] for i in idx], [self.bpw[i] for i in idx], s, self.H, self.W)))
        for s, (sha, _, _, _) in L:
            out = out * (1 - sha[..., None])
        for s, (_, glow, _, _) in L:
            out = 1 - (1 - out) * (1 - glow)
        for s, (_, _, trgb, ta) in L:
            out = out * (1 - ta[..., None]) + trgb * ta[..., None]
        return np.clip(out, 0, 1)

    def fit_look(self):
        self.NS = 24
        q, lo, hi = self.init_q()
        o = np.maximum.reduce(self.ms)
        dt = cv2.distanceTransform((o < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        w = (np.exp(-dt / 16.0) * self.pad).astype(np.float32)
        w[:, :self.xr[0]] = 0; w[:, self.xr[1]:] = 0
        self.w = w[..., None]
        x0, x1 = self.xr

        def resid(qq):
            return ((self.render(qq) - self.roi) * self.w)[::2, x0:x1:2].ravel()
        t0 = time.time()
        r = least_squares(resid, q, bounds=(lo, hi), diff_step=1e-3, max_nfev=int(self.t.get('nfev', 60)))
        self.q = r.x
        self.metrics()
        print('LOOK', self.t['id'], self.m, 'secs', round(time.time() - t0, 1), flush=True)

    def metrics(self):
        out = self.render(self.q)
        o = np.maximum.reduce(self.ms)
        dt = cv2.distanceTransform((o < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        e = np.abs(out - self.roi).mean(2) * 255
        txt = o > 0.5; near = (dt > 0) & (dt <= 12)
        self.m = dict(text=round(float(e[txt].mean()), 2), near12=round(float(e[near].mean()), 2),
                      pad=round(float(e[self.pad].mean()), 2), ncc=round(self.geo_ncc, 4))
        return self.m

    def save(self):
        d = dict(id=self.t['id'], src=self.t['src'], frame=self.t['frame'], text=self.t['text'], fonts=self.fonts,
                 slot_of=self.slot, geo=self.geo(self.p) | dict(cy=self.p[3]), styles=self.styles(self.q), metrics=self.m)
        os.makedirs(os.path.join(HERE, 'styles'), exist_ok=True)
        json.dump(d, open(os.path.join(HERE, 'styles', self.t['id'] + TAG + '.json'), 'w'), indent=1)

    def stills(self):
        out = self.render(self.q); x0, x1 = self.xr
        diff = np.clip(np.abs(out - self.roi) * 4, 0, 1)
        def lab(im, s):
            im = (im[:, x0:x1, ::-1] * 255).astype(np.uint8).copy()
            cv2.putText(im, s, (8, 26), 0, 0.8, (0, 255, 255), 2); return im
        v = np.vstack([lab(self.roi, self.t['id'] + ' REF'), lab(out, 'REPLICA'), lab(diff, 'DIFF x4')])
        cv2.imwrite(os.path.join(OUT, self.t['id'] + TAG + '_cmp.png'), v)


def refine_geo(F, ss=3):
    """Pixel-loss refinement of the geometry with the look fixed (fixes 1-2 px edge offsets)."""
    p = list(F.p); free = [0, 1, 2, 3, 4, 5] + ([6] if len(F.lines) > 1 else [])
    sc = np.array([1.0, 0.01, 1.0, 1.0, 1.0, 0.01, 0.01]); x0, x1 = F.xr

    def loss(q):
        pp = list(p)
        for i, v in zip(free, q): pp[i] = v * sc[i]
        F.ms, F.bands = F.masks(pp, ss)
        F.bpw = []
        for li, ws in enumerate(F.lines): F.bpw += [F.bands[li]] * len(ws)
        e = float((((F.render(F.q) - F.roi) * F.w)[:, x0:x1] ** 2).mean())
        return e * (1 + 0.05 * F.size_pen(pp[0], pp[4], pp[5]))
    r = minimize(loss, [p[i] / sc[i] for i in free], method='Powell', options=dict(maxiter=600, xtol=2e-2, ftol=1e-7))
    for i, v in zip(free, r.x): p[i] = float(v * sc[i])
    F.p = p; F.ms, F.bands = F.masks(p, 4); F.bpw = []
    for li, ws in enumerate(F.lines): F.bpw += [F.bands[li]] * len(ws)
    print('GEO2', F.t['id'], [round(x, 3) for x in p], flush=True)


def run(t):
    F = Fit(t); F.fit_geo(); F.make_bg(); F.fit_look()
    refine_geo(F); F.fit_look(); F.save(); F.stills(); return F


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('ids', nargs='+'); a = ap.parse_args()
    T = {t['id']: t for t in json.load(open(os.path.join(HERE, 'targets.json')))}
    for i in a.ids:
        run(T[i])
