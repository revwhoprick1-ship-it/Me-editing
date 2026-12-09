"""r3 text renderer: simple, fast, fit-able model of the deagzzz caption look (ref: 'The ending is CRAZY').

Layers, back to front, over the background frame:
  shadow : blurred, offset copy of the outer shape (stroke+fill) in a dark colour
  glow   : per-slot colour, 2 gaussian blurs of the outer shape, screen-blended
  stroke : outside outline of width w (per slot, optional)
  fill   : per-slot vertical 2-colour gradient
  finish : small gaussian softness on the text layers (video softness)
All sizes are pixels at 1080 px frame width.
"""
from __future__ import annotations
import json, math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
FONTS = {
    'bold': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-Bold.otf'),
    'bolditalic': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-BoldItalic.otf'),
    'medium': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-Medium.otf'),
    'mediumitalic': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-MediumItalic.otf'),
    'regular': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-Regular.otf'),
    'regularitalic': os.path.join(ROOT, 'public/fonts/lemonmilk/LEMONMILK-RegularItalic.otf'),
}
_fc = {}
def font(name, px):
    k = (name, int(round(px)))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FONTS[name], int(round(px)))
    return _fc[k]

def hex2rgb(h):
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255.0

def rgb2hex(c):
    c = np.clip(np.asarray(c, np.float32), 0, 1); return '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c)


def layout_masks(lines, geo, W, H, ss=4):
    """lines: list of list of words. geo: font,size,track,cx,cy,lh,skew,sx, lgap (per-line extra x), word_gap.
    Returns list (per word, flat order) of float32 coverage masks HxW and per-word bbox."""
    f = font(geo['font'], geo['size'] * ss)
    track = geo.get('track', 0.08) * geo['size'] * ss
    wgap = geo.get('wgap', 0.0) * geo['size'] * ss
    sp = f.getlength(' ') + wgap
    lh = geo.get('lh', 1.18) * geo['size'] * ss
    asc, desc = f.getmetrics()
    capH = f.getbbox('H')[3] - f.getbbox('H')[1]
    nL = len(lines)
    Ws, Hs = W * ss, H * ss
    masks = []
    line_dx = geo.get('ldx', [0.0] * nL)
    fonts = geo.get('fonts')
    wi_all = 0
    for li, words in enumerate(lines):
        # char advances with tracking
        wl = []
        for w in words:
            fw = font(fonts[wi_all], geo['size'] * ss) if fonts else f
            wi_all += 1
            x = 0.0; pos = []
            for i, ch in enumerate(w):
                pos.append(x)
                adv = fw.getlength(w[:i + 1]) - fw.getlength(w[:i])  # keeps pair kerning
                x += adv + track
            wl.append((w, pos, x - track, fw))
        total = sum(t[2] for t in wl) + (len(wl) - 1) * (sp + track)
        x0 = geo['cx'] * ss - total / 2 + (line_dx[li] if li < len(line_dx) else 0) * ss
        # baseline: cy is the centre of the cap-height of the whole block
        block_h = (nL - 1) * lh + capH
        base = geo['cy'] * ss - block_h / 2 + li * lh + capH
        for (w, pos, wwid, fw) in wl:
            im = Image.new('L', (Ws, Hs), 0); d = ImageDraw.Draw(im)
            for ch, px in zip(w, pos):
                d.text((x0 + px, base), ch, font=fw, fill=255, anchor='ls')
            m = np.asarray(im, np.float32) / 255.0
            sk = geo.get('skew', 0.0); sx = geo.get('sx', 1.0)
            if abs(sk) > 1e-4 or abs(sx - 1) > 1e-4:
                t = math.tan(math.radians(sk))
                cxs, cys = geo['cx'] * ss, base
                A = np.float32([[sx, -t, cxs - sx * cxs + t * cys], [0, 1, 0]])
                m = cv2.warpAffine(m, A, (Ws, Hs), flags=cv2.INTER_LINEAR)
            m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
            masks.append(m)
            x0 += wwid + sp + track
    return masks


def grow(m, r):
    """Outside stroke: soft dilation of coverage m by r px (r may be fractional)."""
    if r <= 0.01:
        return m
    ss = 2
    big = cv2.resize(m, None, fx=ss, fy=ss, interpolation=cv2.INTER_LINEAR)
    dt = cv2.distanceTransform((big < 0.5).astype(np.uint8), cv2.DIST_L2, 5) / ss
    g = np.clip(r + 0.5 - dt, 0, 1).astype(np.float32)
    return np.maximum(cv2.resize(g, (m.shape[1], m.shape[0]), interpolation=cv2.INTER_AREA), m)


def shrink(m, r):
    """Soft erosion of coverage m by r px (negative r = grow)."""
    if r < -0.01:
        return grow(m, -r)
    if r <= 0.01:
        return m
    return 1.0 - grow(1.0 - m, r)


def stroke_shapes(m, sl):
    """Returns (outer shape, fill shape) for a slot's stroke: position outside|center|inside."""
    w = sl.get('stroke_w', 0.0)
    pos = sl.get('stroke_pos', 'outside')
    if w <= 0.01:
        return m, m
    if pos == 'center':
        return grow(m, w / 2), shrink(m, w / 2)
    if pos == 'inside':
        return m, shrink(m, w)
    return grow(m, w), m


def gblur(m, s):
    if s <= 0.05:
        return m
    return cv2.GaussianBlur(m, (0, 0), s)


def shift(m, dx, dy):
    A = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(m, A, (m.shape[1], m.shape[0]), flags=cv2.INTER_LINEAR)


def slot_shapes(m, sl):
    """(fill shape, outer shape) for a word mask under slot sl."""
    if sl.get('stroke_w', 0) > 0.01:
        o = shift(grow(m, sl['stroke_w']), sl.get('stroke_dx', 0.0), sl.get('stroke_dy', 0.0))
        return shrink(m, sl.get('stroke_shrink', 0.0)), o
    return m, m


def composite(bg, masks, slots, style):
    fills, outs = [], []
    for m, sn in zip(masks, slots):
        f, o = slot_shapes(m, style['slots'][sn]); fills.append(f); outs.append(o)
    return composite_shapes(bg, fills, outs, slots, style)


def composite_shapes(bg, fills, outs, slots, style):
    """bg float32 HxWx3 RGB 0..1. fills/outs: per-word fill and outer (stroke) shapes. slots: slot key per word."""
    H, W = bg.shape[:2]
    soft = style.get('soft', 0.5)
    yy = np.arange(H, dtype=np.float32)[:, None]
    out = bg.copy()
    sh = style['shadow']
    outer_all = np.maximum.reduce(outs)
    a = np.clip(gblur(shift(outer_all, sh['dx'], sh['dy']), sh['blur']) * sh['op'], 0, 1)
    out = out * (1 - a[..., None]) + hex2rgb(sh['color']) * a[..., None]
    glow = np.zeros_like(out)
    for o, sn in zip(outs, slots):
        for g in style['slots'][sn]['glow']:
            glow += gblur(o, g['r'])[..., None] * hex2rgb(g['color']) * g['op']
    glow = np.clip(glow, 0, 1)
    out = 1 - (1 - out) * (1 - glow)
    for f, o, sn in zip(fills, outs, slots):
        sl = style['slots'][sn]
        if sl.get('stroke_w', 0) > 0.01:
            o2 = gblur(o, soft)
            out = out * (1 - o2[..., None]) + hex2rgb(sl['stroke_color']) * o2[..., None]
        m2 = gblur(f, soft)
        ys = np.where(f.max(1) > 0.5)[0]
        y0, y1 = (ys[0], ys[-1]) if len(ys) else (0, H)
        k = np.clip((yy - y0) / max(1, y1 - y0), 0, 1)[..., None]
        top, bot = hex2rgb(sl['fill_top']), hex2rgb(sl['fill_bot'])
        col = top * (1 - k) + bot * k
        out = out * (1 - m2[..., None]) + col * m2[..., None]
    return np.clip(out, 0, 1)
