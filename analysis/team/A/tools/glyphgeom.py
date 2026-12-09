"""Shared glyph-geometry helpers (Worker A). Used for both the reference shorts and font calibration,
so stem/cap ratios are measured with exactly the same code."""
import cv2, numpy as np


def ridge_stem(mask):
    """Median stroke ("stem") thickness of a binary glyph mask, in px: 2 x distance-transform on its ridge."""
    m = (mask > 0).astype(np.uint8)
    if m.sum() < 20:
        return float('nan')
    dt = cv2.distanceTransform(np.pad(m, 2), cv2.DIST_L2, 5)[2:-2, 2:-2]
    ridge = (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8))) & (dt > 1.0)
    v = dt[ridge]
    if len(v) < 5:
        return float('nan')
    return float(2 * np.median(v))


def slant_deg(mask):
    """Italic slant estimate: shear angle (deg, + = top leans right) maximising vertical-projection peakiness."""
    m = (mask > 0).astype(np.float32)
    h, w = m.shape
    best, ba = -1, 0.0
    for a in np.arange(-6, 22.1, 0.5):
        k = np.tan(np.radians(a))
        M = np.float32([[1, k, -k * h / 2], [0, 1, 0]])  # x' = x + k*(y - h/2): undo a right-leaning slant
        s = cv2.warpAffine(m, M, (w, h), flags=cv2.INTER_LINEAR)
        p = s.sum(0)
        score = float((p ** 2).sum())
        if score > best:
            best, ba = score, a
    return ba
