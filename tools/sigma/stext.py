"""SigmaOhio text renderer: model of the @deagzzzshorts caption look (Dec 2026 refs, footage/deag3).

All sizes are pixels on the 1440x1920 frame. Layers, back to front:
  shadow : blurred, offset copy of the glyph shape, dark colour (normal blend)
  glow   : 2 gaussian blurs of the glyph shape in the glow colour (SCREEN blend)
  stroke : optional outside stroke (normal)
  fill   : vertical gradient top colour -> bottom colour between g0..g1 of the cap height
  bevel  : AE 'Bevel Alpha'-like rim light (light from `bev_ang`, highlight + dark side)
Geometry: Lemon Milk Bold / Bold Italic, size (px), track (em), wgap (em), lh (em), cx, cy (centre of cap block), skew.
"""
from __future__ import annotations
import math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = {
    'b': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-Bold.otf'),
    'bi': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-BoldItalic.otf'),
    'm': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-Medium.otf'),
    'mi': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-MediumItalic.otf'),
}
_fc = {}


def font(name, px):
    k = (name, int(round(px)))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FONTS[name], max(4, int(round(px))))
    return _fc[k]


def hex2rgb(h):
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255.0


def rgb2hex(c):
    c = np.clip(np.asarray(c, np.float32), 0, 1); return '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c)


def layout(lines, fonts, geo, W, H, ss=4):
    """lines: list of list of words; fonts: per-word font key. Returns per-word coverage masks (HxW float32),
    per-line cap bands [(top, bottom)] in frame px."""
    size = geo['size']; track = geo.get('track', 0.1) * size * ss; wgap = geo.get('wgap', 0.0) * size * ss
    lh = geo.get('lh', 1.22) * size
    f0 = font(fonts[0], size * ss)
    capH = (f0.getbbox('H')[3] - f0.getbbox('H')[1]) / ss
    nL = len(lines)
    block = (nL - 1) * lh + capH
    masks, bands = [], []
    sk = geo.get('skew', 0.0); t = math.tan(math.radians(sk))
    k = 0
    ldx = geo.get('ldx') or [0.0] * nL
    for li, words in enumerate(lines):
        wl = []
        for w in words:
            fw = font(fonts[k], size * ss); k += 1
            x = 0.0; pos = []
            for i, ch in enumerate(w):
                pos.append(x)
                x += fw.getlength(w[:i + 1]) - fw.getlength(w[:i]) + track
            wl.append((w, pos, x - track, fw))
        sp = f0.getlength(' ') + wgap + track
        total = sum(q[2] for q in wl) + (len(wl) - 1) * sp
        x0 = geo['cx'] * ss - total / 2 + ldx[li] * ss
        base = (geo['cy'] - block / 2 + li * lh + capH) * ss
        bands.append((base / ss - capH, base / ss))
        for (w, pos, ww, fw) in wl:
            # draw on a small canvas around the word (aligned to the ss grid), then paste into the frame
            capS = capH * ss; padx = int(capS * (0.6 + abs(t))) + 8 * ss
            X0 = int(math.floor((x0 - padx) / ss)) * ss; Y0 = int(math.floor((base - capS * 1.6) / ss)) * ss
            cw = int(math.ceil((ww + 2 * padx) / ss)) * ss + ss; ch_ = int(math.ceil(capS * 2.3 / ss)) * ss
            im = Image.new('L', (cw, ch_), 0); d = ImageDraw.Draw(im)
            for ch, px in zip(w, pos):
                d.text((x0 + px - X0, base - Y0), ch, font=fw, fill=255, anchor='ls')
            m = np.asarray(im, np.float32) / 255.0
            if abs(sk) > 1e-4:
                A = np.float32([[1, -t, t * (base - Y0)], [0, 1, 0]])
                m = cv2.warpAffine(m, A, (cw, ch_), flags=cv2.INTER_LINEAR)
            small = cv2.resize(m, (cw // ss, ch_ // ss), interpolation=cv2.INTER_AREA)
            full = np.zeros((H, W), np.float32)
            fx, fy = X0 // ss, Y0 // ss
            sx0, sy0 = max(0, -fx), max(0, -fy)
            ex, ey = min(W, fx + small.shape[1]), min(H, fy + small.shape[0])
            if ex > max(0, fx) and ey > max(0, fy):
                full[max(0, fy):ey, max(0, fx):ex] = small[sy0:sy0 + ey - max(0, fy), sx0:sx0 + ex - max(0, fx)]
            masks.append(full)
            x0 += ww + sp
    return masks, bands


def gblur(m, s):
    return m if s <= 0.05 else cv2.GaussianBlur(m, (0, 0), s)


def shift(m, dx, dy):
    return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (m.shape[1], m.shape[0]), flags=cv2.INTER_LINEAR)


def grow(m, r):
    if r <= 0.01:
        return m
    dt = cv2.distanceTransform((m < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
    return np.maximum(np.clip(r + 0.5 - dt, 0, 1).astype(np.float32), m)


DEFAULT = dict(
    soft=0.35,
    fill_top='#ffffff', fill_bot='#ffe600', g0=0.35, g1=0.9,
    bev_r=2.0, bev_hi=0.5, bev_lo=0.3, bev_ang=0.0,
    stroke_w=0.0, stroke_color='#ffffff',
    shadow=dict(dx=5.0, dy=9.0, blur=7.0, op=0.85, color='#000000'),
    glow=[dict(r=4.0, op=0.6, color='#ffe600'), dict(r=22.0, op=0.5, color='#ffe600')],
)


def word_layers(masks, bands_per_word, st, H, W):
    """Returns (shadow_alpha, glow_rgb, text_rgb, text_alpha) as float32 arrays for the given word masks."""
    m = np.maximum.reduce(masks) if len(masks) > 1 else masks[0]
    sw = st.get('stroke_w', 0.0)
    outer = grow(m, sw) if sw > 0.01 else m
    sh = st['shadow']
    sha = np.clip(gblur(shift(outer, sh['dx'], sh['dy']), sh['blur']) * sh['op'], 0, 1)
    if st.get('shadow2'):   # 2-tier shadow (his AE tutorial): wide soft ambient black cushion under the tight shadow
        s2 = st['shadow2']
        sha = 1 - (1 - sha) * (1 - np.clip(gblur(outer, s2['blur']) * s2['op'], 0, 1))
    glow = np.zeros((H, W, 3), np.float32)
    for g in st['glow']:
        if g.get('oct'):    # Deep Glow (Speed Edits text preset: 6 stacked deepglow2): octave stack r*1.88^k, weight 0.62^k
            for k in range(int(g['oct'])):
                glow += gblur(outer, g['r'] * 1.88 ** k)[..., None] * hex2rgb(g['color']) * (g['op'] * 0.62 ** k)
        else:
            glow += gblur(outer, g['r'])[..., None] * hex2rgb(g['color']) * g['op']
    glow = np.clip(glow, 0, 1)
    # fill gradient per word line band
    yy = np.arange(H, dtype=np.float32)[:, None]
    top, bot = hex2rgb(st['fill_top']), hex2rgb(st['fill_bot'])
    col = np.zeros((H, W, 3), np.float32)
    for wm, (b0, b1) in zip(masks, bands_per_word):
        capH = b1 - b0
        k = np.clip((yy - (b0 + st['g0'] * capH)) / max(1e-3, (st['g1'] - st['g0']) * capH), 0, 1)
        k = k * k * (3 - 2 * k)
        c = top * (1 - k[..., None]) + bot * k[..., None]
        col = col + c * wm[..., None]
    col = col / np.maximum(m, 1e-4)[..., None]
    # bevel alpha
    r = st.get('bev_r', 0.0)
    if r > 0.05 and (st.get('bev_hi', 0) > 0 or st.get('bev_lo', 0) > 0):
        ab = gblur(m, r)
        gy, gx = np.gradient(ab)
        a = math.radians(st.get('bev_ang', 0.0))
        lx, ly = math.sin(a), -math.cos(a)  # 0 deg = light from the top
        s = -(gx * lx + gy * ly) * (2.5 * r)
        s = np.clip(s, -1, 1)[..., None]
        col = col + st['bev_hi'] * np.clip(s, 0, 1) * (1 - col) - st['bev_lo'] * np.clip(-s, 0, 1) * col
    soft = st.get('soft', 0.35)
    fa = gblur(m, soft)
    # dark rim = the sharpen halo his top adjustment layer puts around bright text
    ew, eo = st.get('edge_w', 0.0), st.get('edge_op', 0.0)
    if ew > 0.05 and eo > 0.01:
        ec = hex2rgb(st.get('edge_color', '#000000'))
    if sw > 0.01:
        oa = gblur(outer, soft)
        sc = hex2rgb(st['stroke_color'])
        text_rgb = (sc * (oa - fa)[..., None] + col * fa[..., None]) / np.maximum(oa, 1e-4)[..., None]
        ta = oa
    else:
        text_rgb, ta = col, fa
    if ew > 0.05 and eo > 0.01:
        rim = np.clip(gblur(grow(np.maximum(m, outer), ew), 0.6) - ta, 0, 1) * eo
        ta2 = ta + rim
        text_rgb = (text_rgb * ta[..., None] + ec * rim[..., None]) / np.maximum(ta2, 1e-4)[..., None]
        ta = ta2
    return sha, glow, np.clip(text_rgb, 0, 1), np.clip(ta, 0, 1)


def composite(bg, sha, glow, trgb, ta, shadow_color='#000000'):
    out = bg * (1 - sha[..., None]) + hex2rgb(shadow_color) * sha[..., None]
    out = 1 - (1 - out) * (1 - glow)
    out = out * (1 - ta[..., None]) + trgb * ta[..., None]
    return np.clip(out, 0, 1)


def render_on(bg, lines, fonts, geo, st, ss=4, layers=False):
    """st: one style dict, or a list of style dicts (one per word, flat order)."""
    H, W = bg.shape[:2]
    masks, bands = layout(lines, fonts, geo, W, H, ss)
    bpw = []
    for li, ws in enumerate(lines):
        bpw += [bands[li]] * len(ws)
    sts = st if isinstance(st, list) else [st] * len(masks)
    groups = {}
    for i, s in enumerate(sts):
        groups.setdefault(id(s), (s, []))[1].append(i)
    L = [(s, word_layers([masks[i] for i in idx], [bpw[i] for i in idx], s, H, W)) for s, idx in groups.values()]
    if layers:
        return L, masks, bands
    out = bg
    for s, (sha, _, _, _) in L:
        out = out * (1 - sha[..., None]) + hex2rgb(s['shadow']['color']) * sha[..., None]
    for s, (_, glow, _, _) in L:
        out = 1 - (1 - out) * (1 - glow)
    for s, (_, _, trgb, ta) in L:
        out = out * (1 - ta[..., None]) + trgb * ta[..., None]
    return np.clip(out, 0, 1)
