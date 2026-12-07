#!/usr/bin/env python3
"""
Reusable deagzzz text-style renderer CLI & library.
Reads tools/textstyles/deagzzz_<name>.json and outputs transparent PNG or
transparent video (ProRes 4444 .mov / VP9 alpha .webm), or composited preview.

Usage:
  python3 tools/textstyles/render_text.py \
      --style deagzzz_yellow_shine \
      --text "GAYLORD JORHO" \
      --out out.png --w 1440 --h 340 --dur 2.0
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parents[2]
STYLES_DIR = Path(__file__).resolve().parent


def hex_to_rgb01(h: str) -> np.ndarray:
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return np.array(
        [int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0],
        dtype=np.float32,
    )


def resolve_style_path(style_arg: str) -> Path:
    p = Path(style_arg)
    if p.exists():
        return p
    for cand in [
        STYLES_DIR / style_arg,
        STYLES_DIR / f"{style_arg}.json",
        STYLES_DIR / f"deagzzz_{style_arg}.json",
    ]:
        if cand.exists():
            return cand
    raise FileNotFoundError(f"Style JSON not found for: {style_arg}")


def load_style(style_arg: str) -> Dict[str, Any]:
    with open(resolve_style_path(style_arg), "r", encoding="utf-8") as f:
        return json.load(f)


def resolve_font_path(font_file: str) -> str:
    p = Path(font_file)
    if p.exists():
        return str(p)
    p2 = REPO_ROOT / font_file
    if p2.exists():
        return str(p2)
    raise FileNotFoundError(f"Font file not found: {font_file}")


def clamp01(x: float) -> float:
    return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)


def smoothstep(edge0: float, edge1: float, x: np.ndarray) -> np.ndarray:
    t = np.clip((x - edge0) / max(1e-6, edge1 - edge0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def ease_out_cubic(x: float) -> float:
    c = clamp01(x)
    return 1.0 - (1.0 - c) ** 3


def split_lines_for_style(text: str, style: Dict[str, Any]) -> List[str]:
    if style.get("font", {}).get("uppercase", True):
        text = text.upper()
    if "\n" in text:
        return [ln.strip() for ln in text.split("\n") if ln.strip()]
    auto_lines = int(style.get("layout", {}).get("auto_split_lines", 1))
    if auto_lines >= 2:
        words = text.split()
        if len(words) >= 2:
            mid = len(words) // 2
            return [" ".join(words[:mid]), " ".join(words[mid:])]
    return [text]


def assign_char_slots(lines: List[str], style: Dict[str, Any]) -> List[List[str]]:
    """Assign each character in each line to a named color/effect slot."""
    mode = style.get("color_mode", "uniform")
    out: List[List[str]] = []

    if mode == "uniform":
        for ln in lines:
            out.append(["default"] * len(ln))
        return out

    if mode == "split_two":
        # Two-color split: if multiple words, split by word halves; if single word, split by split_ratio
        ratio = float(style.get("split_ratio", 0.57))
        for ln in lines:
            words = ln.split(" ")
            if len(words) >= 2:
                cut_w = max(1, len(words) // 2)
                slots: List[str] = []
                for wi, w in enumerate(words):
                    slot = "slot_a" if wi < cut_w else "slot_b"
                    slots.extend([slot] * len(w))
                    if wi < len(words) - 1:
                        slots.append(slot)
                out.append(slots)
            else:
                cut_c = max(1, int(round(len(ln) * ratio)))
                out.append(["slot_a" if i < cut_c else "slot_b" for i in range(len(ln))])
        return out

    if mode == "accent_last_word":
        # Base words = "base", last word (excluding trailing punctuation) = "accent", trailing punct = "base"
        for li, ln in enumerate(lines):
            tokens = list(re.finditer(r"\S+", ln))
            slots = ["base"] * len(ln)
            if tokens and li == len(lines) - 1:
                m = tokens[-1]
                s, e = m.start(), m.end()
                # Exclude trailing punctuation like ? ! . ,
                while e > s and ln[e - 1] in "?!.,;:":
                    e -= 1
                if e == s:
                    e = m.end()
                for i in range(s, e):
                    slots[i] = "accent"
            out.append(slots)
        return out

    if mode == "flag_tricolor_two_line":
        # Line 0 = "line0" (yellow); Line 1 first word split into 3 tricolor thirds (tri0/tri1/tri2), rest = "plain"
        for li, ln in enumerate(lines):
            if li == 0 and len(lines) > 1:
                out.append(["line0"] * len(ln))
            else:
                slots = ["plain"] * len(ln)
                m = re.search(r"\S+", ln)
                if m:
                    s, e = m.start(), m.end()
                    while e > s and ln[e - 1] in "?!.,;:":
                        e -= 1
                    n = max(1, e - s)
                    # Split into 3 balanced chunks (e.g., ITALIAN -> 3,2,2; JORHO -> 2,1,2)
                    c1 = max(1, int(round(n * 0.40)))
                    c2 = max(c1 + 1, int(round(n * 0.68))) if n >= 3 else n
                    if n == 5:
                        c1, c2 = 2, 3  # JO | R | HO
                    elif n == 7:
                        c1, c2 = 3, 5  # ITA | LI | AN
                    for i in range(s, e):
                        k = i - s
                        if k < c1:
                            slots[i] = "tri0"
                        elif k < c2:
                            slots[i] = "tri1"
                        else:
                            slots[i] = "tri2"
                out.append(slots)
        return out

    if mode == "two_line_dual":
        # Line 0 = "line0" (e.g. red + white stroke); Line 1 = "line1" (moving lime green), trailing punct = "punct"
        for li, ln in enumerate(lines):
            if li == 0 and len(lines) > 1:
                out.append(["line0"] * len(ln))
            else:
                slots = ["line1"] * len(ln)
                idx = len(ln) - 1
                while idx >= 0 and ln[idx] in "?!.,;:":
                    slots[idx] = "punct"
                    idx -= 1
                out.append(slots)
        return out

    for ln in lines:
        out.append(["default"] * len(ln))
    return out


def compute_char_opacities(
    lines: List[str], t: float, dur: float, style: Dict[str, Any], no_entry: bool = False
) -> List[List[float]]:
    if no_entry:
        return [[1.0] * len(ln) for ln in lines]

    anim = style.get("animation", {})
    entry = anim.get("entry", "none")
    exit_fade = float(anim.get("exit_fade_s", 0.0))
    exit_op = 1.0
    if exit_fade > 0.0 and dur > exit_fade:
        rem = dur - t
        exit_op = clamp01(rem / exit_fade)

    if entry == "word_fade":
        stagger = float(anim.get("word_stagger_s", 0.14))
        fade = max(0.02, float(anim.get("word_fade_s", 0.12)))
        word_idx = 0
        out = []
        for ln in lines:
            ops = [0.0] * len(ln)
            for m in re.finditer(r"\S+", ln):
                w_start = word_idx * stagger
                op = clamp01((t - w_start) / fade) * exit_op
                for i in range(m.start(), m.end()):
                    ops[i] = op
                word_idx += 1
            out.append(ops)
        return out

    if entry == "typewriter":
        stagger = float(anim.get("char_stagger_s", 0.055))
        fade = max(0.02, float(anim.get("char_fade_s", 0.065)))
        ci = 0
        out = []
        for ln in lines:
            ops = []
            for ch in ln:
                op = clamp01((t - ci * stagger) / fade) * exit_op
                ops.append(op)
                if ch != " ":
                    ci += 1
            out.append(ops)
        return out

    if entry == "fade":
        fade = max(0.02, float(anim.get("fade_in_s", 0.14)))
        op = clamp01(t / fade) * exit_op
        return [[op] * len(ln) for ln in lines]

    if entry == "pop_scale":
        fade = max(0.02, float(anim.get("fade_in_s", 0.05)))
        op = clamp01(t / fade) * exit_op
        return [[op] * len(ln) for ln in lines]

    if entry == "ending_slam":
        fade = max(0.02, float(anim.get("fade_in_s", 0.06)))
        op = clamp01(t / fade) * exit_op
        return [[op] * len(ln) for ln in lines]

    return [[exit_op] * len(ln) for ln in lines]


def resolve_slot_spec(style: Dict[str, Any], slot_name: str) -> Dict[str, Any]:
    """Merge base style palette/bevel/stroke/texture with slot-specific overrides."""
    base = {
        "fill": style.get("palette", {}).get("fill", {"type": "solid", "color": "#ffffff"}),
        "glow_color": style.get("palette", {}).get("glow_color", "#ffffff"),
        "glow_scale": float(style.get("palette", {}).get("glow_scale", 1.0)),
        "bevel": dict(style.get("bevel", {"enabled": False})),
        "stroke": dict(style.get("stroke", {"enabled": False})),
        "shine_sweep": dict(style.get("texture", {}).get("shine_sweep", {"enabled": False})),
    }
    slots = style.get("slots") or {}
    if slot_name in slots:
        ov = slots[slot_name]
        if "fill" in ov:
            base["fill"] = ov["fill"]
        if "glow_color" in ov:
            base["glow_color"] = ov["glow_color"]
        if "glow_scale" in ov:
            base["glow_scale"] = float(ov["glow_scale"])
        if "bevel" in ov:
            base["bevel"] = {**base["bevel"], **ov["bevel"]}
        if "stroke" in ov:
            base["stroke"] = {**base["stroke"], **ov["stroke"]}
        if "shine_sweep" in ov:
            base["shine_sweep"] = {**base["shine_sweep"], **ov["shine_sweep"]}
    return base


def eval_linear_gradient(
    H: int,
    W: int,
    bbox: Tuple[int, int, int, int],
    angle_deg: float,
    stops: List[List[Any]],
) -> np.ndarray:
    """Evaluate a multi-stop linear gradient (H, W, 3) float32 RGB in 0..1 across bbox (x0,y0,x1,y1)."""
    x0, y0, x1, y1 = bbox
    bw = max(1.0, float(x1 - x0))
    bh = max(1.0, float(y1 - y0))
    # CSS angle convention: 180deg = top-to-bottom, 90deg = left-to-right, 0deg = bottom-to-top
    rad = math.radians(angle_deg)
    dx = math.sin(rad)
    dy = -math.cos(rad)

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - (x0 + x1) * 0.5) / bw
    ny = (yy - (y0 + y1) * 0.5) / bh
    # Project onto direction vector; normalize range [-0.5*(|dx|+|dy|), +0.5*(|dx|+|dy|)] -> [0, 1]
    span = abs(dx) + abs(dy)
    proj = (nx * dx + ny * dy) / max(1e-6, span) + 0.5
    t = np.clip(proj, 0.0, 1.0)

    stops_sorted = sorted(stops, key=lambda s: float(s[0]))
    out = np.zeros((H, W, 3), dtype=np.float32)
    c_prev = hex_to_rgb01(stops_sorted[0][1])
    t_prev = float(stops_sorted[0][0])
    out[:] = c_prev
    for pos, col in stops_sorted[1:]:
        pos_f = float(pos)
        c_cur = hex_to_rgb01(col)
        m = (t >= t_prev) & (t <= pos_f)
        if np.any(m):
            k = (t[m] - t_prev) / max(1e-6, pos_f - t_prev)
            out[m] = c_prev * (1.0 - k[:, None]) + c_cur * k[:, None]
        m_after = t > pos_f
        if np.any(m_after):
            out[m_after] = c_cur
        c_prev = c_cur
        t_prev = pos_f
    return out


def apply_smooth_bevel(
    fill_rgb: np.ndarray,
    alpha: np.ndarray,
    bevel: Dict[str, Any],
    scale_ss: float,
) -> np.ndarray:
    """True 2D smooth bevel (Alight Motion smoothbevel / AE Bevel Alpha) from glyph distance field."""
    if not bevel.get("enabled", False):
        return fill_rgb

    radius = max(1.0, float(bevel.get("radius", 5.0)) * scale_ss)
    angle_deg = float(bevel.get("angle_deg", 135.0))
    hi_col = hex_to_rgb01(bevel.get("highlight_color", "#ffffff"))
    hi_str = float(bevel.get("highlight_strength", 0.45))
    sh_col = hex_to_rgb01(bevel.get("shadow_color", "#000000"))
    sh_str = float(bevel.get("shadow_strength", 0.35))
    spec_pow = float(bevel.get("specular_power", 2.0))
    rim_str = float(bevel.get("inner_rim_strength", 0.0))
    rim_w = max(0.5, float(bevel.get("inner_rim_width", 2.5)) * scale_ss)
    rim_col = hex_to_rgb01(bevel.get("inner_rim_color", bevel.get("highlight_color", "#ffffff")))

    bin_m = (alpha > 0.35).astype(np.uint8)
    dist = cv2.distanceTransform(bin_m, cv2.DIST_L2, 5)
    # Smooth dome profile 0..1 across [0, radius]
    h_field = smoothstep(0.0, radius, dist)
    # Slightly soften height field for buttery normals
    k_s = max(3, int(round(radius * 0.5)) | 1)
    h_field = cv2.GaussianBlur(h_field, (k_s, k_s), 0)

    gx = cv2.Sobel(h_field, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(h_field, cv2.CV_32F, 0, 1, ksize=3)
    # Light vector: angle_deg=135 -> top-left light (lx=-0.707, ly=-0.707); 180 -> straight top (0, -1)
    # Using standard screen angle: 0=right, 90=up, 135=top-left, 180=left, 270=down
    rad = math.radians(angle_deg)
    lx = math.cos(rad)
    ly = -math.sin(rad)

    # Surface normal points inward along +gradient; lit edge is where gradient points toward light?
    # Actually an outer slope facing top-left has height increasing toward bottom-right (+gx, +gy),
    # so outward surface normal is (-gx, -gy). Dot with light (lx, ly) = -(gx*lx + gy*ly).
    slope = -(gx * lx + gy * ly)
    norm_s = np.max(np.abs(slope)) + 1e-6
    slope_n = np.clip(slope / max(0.18, norm_s * 0.55), -1.0, 1.0)

    lit = np.clip(slope_n, 0.0, 1.0)
    dark = np.clip(-slope_n, 0.0, 1.0)

    # Restrict bevel smoothly to near the edge (dist <= radius * 1.4)
    edge_env = 1.0 - smoothstep(radius * 0.65, radius * 1.45, dist)
    lit_e = (lit ** max(0.4, 1.0 / max(0.5, spec_pow))) * edge_env
    dark_e = (dark ** 0.9) * edge_env

    out = fill_rgb.copy()
    if sh_str > 0:
        sh_w = np.clip(dark_e * sh_str, 0.0, 0.95)[..., None]
        out = out * (1.0 - sh_w) + sh_col * sh_w
    if hi_str > 0:
        hi_w = np.clip(lit_e * hi_str, 0.0, 0.98)[..., None]
        # Blend highlight softly (screen-like brightening + tint)
        screened = 1.0 - (1.0 - out) * (1.0 - hi_col)
        out = out * (1.0 - hi_w) + screened * hi_w
    if rim_str > 0:
        # Crisp bright inner rim right along the edge (e.g., Style 10 *CHECKING*)
        rim_m = (1.0 - smoothstep(rim_w * 0.35, rim_w * 1.35, dist)) * (alpha > 0.25)
        rim_k = np.clip(rim_m * rim_str, 0.0, 0.95)[..., None]
        out = out * (1.0 - rim_k) + rim_col * rim_k

    return np.clip(out, 0.0, 1.0)


def apply_shine_sweep(
    fill_rgb: np.ndarray,
    bbox: Tuple[int, int, int, int],
    shine: Dict[str, Any],
    t: float,
    scale_ss: float,
) -> np.ndarray:
    """Apply periodic moving diagonal shine stripe strictly inside glyph fill."""
    if not shine.get("enabled", False):
        return fill_rgb

    H, W = fill_rgb.shape[:2]
    x0, y0, x1, y1 = bbox
    ang = math.radians(float(shine.get("angle_deg", 122.0)))
    # Normal to stripe direction:
    nx = math.sin(ang)
    ny = -math.cos(ang)
    col = hex_to_rgb01(shine.get("color", "#ffffff"))
    opacity = float(shine.get("opacity", 0.85))
    width_px = max(4.0, float(shine.get("width_px", 75.0)) * scale_ss)
    feather_px = max(4.0, float(shine.get("feather_px", 90.0)) * scale_ss)
    period_s = max(0.15, float(shine.get("period_s", 0.80)))
    phase_off = float(shine.get("phase_offset", 0.0))
    span_px = float(shine.get("span_px", 0.0)) * scale_ss
    blend = shine.get("blend", "normal")

    # Project pixel coordinates onto sweep axis
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u = (xx - x0) * nx + (yy - y0) * ny

    # Compute sweep range across text bbox
    bw = max(1.0, float(x1 - x0))
    bh = max(1.0, float(y1 - y0))
    u_min = min(0.0, bw * nx, bh * ny, bw * nx + bh * ny) - width_px - feather_px
    u_max = max(0.0, bw * nx, bh * ny, bw * nx + bh * ny) + width_px + feather_px
    total_span = span_px if span_px > 10.0 else (u_max - u_min)

    phase = (t / period_s + phase_off) % 1.0
    center = u_min + phase * total_span
    # Periodic wrap distance so seamless repeat works
    d = np.abs(((u - center + total_span * 0.5) % total_span) - total_span * 0.5)
    stripe = 1.0 - smoothstep(width_px * 0.5, width_px * 0.5 + feather_px, d)
    k = np.clip(stripe * opacity, 0.0, 1.0)[..., None]

    if blend == "screen":
        blended = 1.0 - (1.0 - fill_rgb) * (1.0 - col)
        return np.clip(fill_rgb * (1.0 - k) + blended * k, 0.0, 1.0)
    if blend == "add":
        return np.clip(fill_rgb + col * k, 0.0, 1.0)
    return np.clip(fill_rgb * (1.0 - k) + col * k, 0.0, 1.0)


def over_premul(
    dst_rgb: np.ndarray,
    dst_a: np.ndarray,
    src_rgb_straight: np.ndarray,
    src_a: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray]:
    """Porter-Duff source-over on premultiplied destination (dst_rgb is premultiplied)."""
    sa = np.clip(src_a, 0.0, 1.0)
    src_p = src_rgb_straight * sa[..., None]
    out_rgb = src_p + dst_rgb * (1.0 - sa[..., None])
    out_a = sa + dst_a * (1.0 - sa)
    return out_rgb, out_a


def screen_premul(
    dst_rgb: np.ndarray,
    dst_a: np.ndarray,
    src_rgb_straight: np.ndarray,
    src_a: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray]:
    """Additive/screen glow compositing onto premultiplied canvas."""
    sa = np.clip(src_a, 0.0, 1.0)
    src_p = src_rgb_straight * sa[..., None]
    # Screen in premultiplied space: src_p + dst_rgb - src_p * dst_rgb
    out_rgb = np.clip(src_p + dst_rgb - src_p * dst_rgb, 0.0, 1.0)
    out_a = np.clip(sa + dst_a * (1.0 - sa), 0.0, 1.0)
    return out_rgb, out_a


def gaussian_blur_sigma(arr: np.ndarray, sigma: float) -> np.ndarray:
    if sigma <= 0.15:
        return arr
    return cv2.GaussianBlur(arr, (0, 0), sigmaX=sigma, sigmaY=sigma, borderType=cv2.BORDER_CONSTANT)


def render_frame_rgba(
    style: Dict[str, Any],
    text: str,
    width: int,
    height: int,
    t: float = 0.5,
    dur: float = 2.0,
    cx: Optional[float] = None,
    cy: Optional[float] = None,
    scale_override: Optional[float] = None,
    no_entry: bool = False,
    ss: int = 2,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Render a single frame as (premul_rgb_01, alpha_01) of shape (height, width, 3) and (height, width).
    Also returns clean straight RGBA via helper `render_frame_rgba_u8`.
    """
    ref_w = float(style.get("reference_width", 1440))
    scale = scale_override if scale_override is not None else (width / ref_w)
    scale_ss = scale * ss

    W_ss = width * ss
    H_ss = height * ss

    font_cfg = style.get("font", {})
    font_path = resolve_font_path(font_cfg["file"])
    base_size_ss = max(6.0, float(font_cfg.get("size", 80)) * scale_ss)
    tracking_em = float(font_cfg.get("tracking_em", 0.06))
    word_gap_em = float(font_cfg.get("word_gap_em", 0.0))
    line_height = float(font_cfg.get("line_height", 1.18))
    skew_deg = float(font_cfg.get("skew_deg", 0.0))

    # Animation transform (scale, float, flicker, vertical entry blur)
    anim = style.get("animation", {})
    anim_scale = 1.0
    dx_anim = 0.0
    dy_anim = 0.0
    rot_anim = 0.0
    entry_blur_y = 0.0

    if not no_entry:
        sc0 = float(anim.get("scale_start", 1.0))
        sc1 = float(anim.get("scale_end", 1.0))
        p_dur = clamp01(t / max(0.05, dur))
        if anim.get("entry") == "pop_scale":
            # Quick pop over first 0.14s, then gentle drift sc0->sc1
            pop_p = clamp01(t / 0.14)
            pop_k = 0.82 + 0.18 * ease_out_cubic(pop_p)
            anim_scale = pop_k * (sc0 + (sc1 - sc0) * p_dur)
        else:
            anim_scale = sc0 + (sc1 - sc0) * p_dur

        amp_px = float(anim.get("float_amp_px", 0.0)) * scale_ss
        amp_rot = float(anim.get("float_rot_deg", 0.0))
        if amp_px > 0.0:
            dx_anim = amp_px * (0.65 * math.sin(2 * math.PI * 1.45 * t + 0.4) + 0.35 * math.cos(2 * math.PI * 3.1 * t))
            dy_anim = amp_px * (0.65 * math.cos(2 * math.PI * 1.25 * t + 1.1) + 0.35 * math.sin(2 * math.PI * 2.8 * t))
        if amp_rot > 0.0:
            rot_anim = amp_rot * math.sin(2 * math.PI * 1.6 * t + 0.7)

        eb_y = float(anim.get("entry_blur_y", 0.0)) * scale_ss
        eb_dur = float(anim.get("entry_blur_dur_s", 0.20))
        if eb_y > 0.0 and t < eb_dur:
            entry_blur_y = eb_y * math.exp(-t / max(0.02, eb_dur * 0.28))

    # Flicker multiplier (e.g. ending styles 08 & 11)
    flick_cfg = style.get("texture", {}).get("flicker", {})
    flicker_mult = 1.0
    if flick_cfg.get("enabled", False) and not no_entry:
        ff = float(flick_cfg.get("freq_hz", 4.5))
        fd = float(flick_cfg.get("depth", 0.20))
        wave = 0.55 * math.sin(2 * math.PI * ff * t) + 0.30 * math.sin(2 * math.PI * ff * 1.73 * t + 1.1) + 0.15 * math.cos(2 * math.PI * ff * 0.45 * t)
        flicker_mult = max(0.55, 1.0 - fd * (0.5 - 0.5 * wave))

    lines = split_lines_for_style(text, style)
    char_slots = assign_char_slots(lines, style)
    char_ops = compute_char_opacities(lines, t, dur, style, no_entry=no_entry)

    font_size_int = max(8, int(round(base_size_ss)))
    font = ImageFont.truetype(font_path, font_size_int)
    tr_px = tracking_em * base_size_ss
    wg_px = word_gap_em * base_size_ss

    # Measure cap height of 'H' to align vertical center accurately
    tmp_h = Image.new("L", (font_size_int * 2, font_size_int * 2), 0)
    ImageDraw.Draw(tmp_h).text((10, 10), "H", font=font, fill=255)
    arr_h = np.array(tmp_h)
    ys_h = np.where(arr_h > 128)[0]
    cap_top_off = float(ys_h.min() - 10) if len(ys_h) else font_size_int * 0.15
    cap_h = float(ys_h.max() - ys_h.min() + 1) if len(ys_h) else font_size_int * 0.72

    # Measure each line width and character x positions WITH FreeType pair kerning!
    def measure_line(ln: str) -> Tuple[float, List[float]]:
        x = 0.0
        xs: List[float] = []
        for idx_c, ch in enumerate(ln):
            if idx_c > 0:
                prev = ln[idx_c - 1]
                kern = font.getlength(prev + ch) - font.getlength(prev) - font.getlength(ch)
                x += kern
            xs.append(x)
            adv = font.getlength(ch)
            if idx_c < len(ln) - 1:
                x += adv + tr_px + (wg_px if ch == " " else 0.0)
            else:
                x += adv
        return x, xs

    line_layouts = [measure_line(ln) for ln in lines]

    # Auto-fit horizontally only if text exceeds 94% of canvas width
    max_lw = max((lw for lw, _ in line_layouts), default=1.0)
    fit_scale = 1.0
    if max_lw > W_ss * 0.94:
        fit_scale = (W_ss * 0.94) / max_lw
        base_size_ss *= fit_scale
        font_size_int = max(8, int(round(base_size_ss)))
        font = ImageFont.truetype(font_path, font_size_int)
        tr_px = tracking_em * base_size_ss
        wg_px = word_gap_em * base_size_ss
        tmp_h = Image.new("L", (font_size_int * 2, font_size_int * 2), 0)
        ImageDraw.Draw(tmp_h).text((10, 10), "H", font=font, fill=255)
        arr_h = np.array(tmp_h)
        ys_h = np.where(arr_h > 128)[0]
        cap_top_off = float(ys_h.min() - 10) if len(ys_h) else font_size_int * 0.15
        cap_h = float(ys_h.max() - ys_h.min() + 1) if len(ys_h) else font_size_int * 0.72
        line_layouts = [measure_line(ln) for ln in lines]

    center_x = (cx * ss) if cx is not None else (W_ss * 0.5)
    default_y_ratio = float(style.get("layout", {}).get("default_y_ratio", 0.50))
    center_y = (cy * ss) if cy is not None else (H_ss * default_y_ratio)

    n_lines = len(lines)
    step_y = base_size_ss * line_height
    total_block_h = cap_h + (n_lines - 1) * step_y
    block_top_y = center_y - total_block_h * 0.5

    # Rasterize per-slot alpha maps + track per-slot line bboxes for gradient/shine
    slot_alphas: Dict[str, np.ndarray] = {}
    slot_bboxes: Dict[str, Tuple[int, int, int, int]] = {}
    # Also track per-line bbox so multi-slot lines share a unified vertical gradient height!
    line_bboxes: List[Tuple[int, int, int, int]] = []
    slot_line_idx: Dict[str, int] = {}

    for li, (ln, (lw, xs), slots, ops) in enumerate(zip(lines, line_layouts, char_slots, char_ops)):
        line_x0 = center_x - lw * 0.5
        line_cap_top = block_top_y + li * step_y
        draw_y = line_cap_top - cap_top_off
        l_bbox = (
            max(0, int(math.floor(line_x0))),
            max(0, int(math.floor(line_cap_top))),
            min(W_ss, int(math.ceil(line_x0 + lw))),
            min(H_ss, int(math.ceil(line_cap_top + cap_h))),
        )
        line_bboxes.append(l_bbox)

        # Group chars by (slot, quantized_opacity) for fast drawing
        by_key: Dict[Tuple[str, float], List[Tuple[float, str]]] = {}
        for ch, ch_x, sl, op in zip(ln, xs, slots, ops):
            if ch == " " or op <= 0.002:
                continue
            op_q = round(op, 3)
            by_key.setdefault((sl, op_q), []).append((line_x0 + ch_x, ch))
            slot_line_idx.setdefault(sl, li)

        for (sl, op_q), items in by_key.items():
            img_ch = Image.new("L", (W_ss, H_ss), 0)
            dr = ImageDraw.Draw(img_ch)
            for px, ch in items:
                dr.text((px, draw_y), ch, font=font, fill=255)
            arr = np.array(img_ch, dtype=np.float32) / 255.0
            if abs(skew_deg) > 0.05:
                # CSS convention: negative skew_deg (e.g. -6) leans top-right (more italic)
                sh = math.tan(math.radians(-skew_deg))
                M = np.float32([[1.0, -sh, sh * center_y], [0.0, 1.0, 0.0]])
                arr = cv2.warpAffine(arr, M, (W_ss, H_ss), flags=cv2.INTER_LINEAR, borderValue=0)
            arr *= op_q
            if sl not in slot_alphas:
                slot_alphas[sl] = arr
                slot_bboxes[sl] = l_bbox
            else:
                slot_alphas[sl] = np.maximum(slot_alphas[sl], arr)

    if not slot_alphas:
        return np.zeros((height, width, 3), np.float32), np.zeros((height, width), np.float32)

    # Precompute stroke alpha per slot and union silhouette for shadows
    slot_specs = {sl: resolve_slot_spec(style, sl) for sl in slot_alphas}
    slot_stroke_alphas: Dict[str, Optional[np.ndarray]] = {}
    union_alpha = np.zeros((H_ss, W_ss), dtype=np.float32)

    for sl, a in slot_alphas.items():
        st_cfg = slot_specs[sl]["stroke"]
        if st_cfg.get("enabled", False) and float(st_cfg.get("width", 0.0)) > 0.0:
            sw = float(st_cfg["width"]) * scale_ss * fit_scale
            soft = max(0.5, float(st_cfg.get("softness", 0.7)) * ss)
            bin_out = (a < 0.45).astype(np.uint8)
            dist_out = cv2.distanceTransform(bin_out, cv2.DIST_L2, 5)
            # Outer stroke alpha covers both outside up to sw and inside so paintOrder stroke-behind-fill is seamless
            st_a = np.clip((sw - dist_out) / soft + 0.5, 0.0, 1.0)
            # Modulate stroke alpha by max local char opacity so fading words also fade their stroke!
            if a.max() < 0.99:
                k_dil = max(3, int(round(sw * 2.2)) | 1)
                max_op = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_dil, k_dil)))
                st_a = st_a * max_op
            slot_stroke_alphas[sl] = st_a
            union_alpha = np.maximum(union_alpha, np.maximum(a, st_a))
        else:
            slot_stroke_alphas[sl] = None
            union_alpha = np.maximum(union_alpha, a)

    # Start compositing onto premultiplied float32 canvas (H_ss, W_ss)
    canvas_rgb = np.zeros((H_ss, W_ss, 3), dtype=np.float32)
    canvas_a = np.zeros((H_ss, W_ss), dtype=np.float32)

    def composite_shadows(target_layer: str) -> None:
        nonlocal canvas_rgb, canvas_a, bloom_rgb
        for sh in style.get("shadow", []):
            if sh.get("layer", "back") != target_layer:
                continue
            dx = float(sh.get("dx", 0.0)) * scale_ss * fit_scale
            dy = float(sh.get("dy", 0.0)) * scale_ss * fit_scale
            blur = float(sh.get("blur", 6.0)) * scale_ss * fit_scale
            op = float(sh.get("opacity", 0.75))
            col = hex_to_rgb01(sh.get("color", "#000000"))
            if op <= 0.001:
                continue
            sh_a = union_alpha
            if abs(dx) > 0.05 or abs(dy) > 0.05:
                M = np.float32([[1.0, 0.0, dx], [0.0, 1.0, dy]])
                sh_a = cv2.warpAffine(sh_a, M, (W_ss, H_ss), flags=cv2.INTER_LINEAR, borderValue=0)
            if blur > 0.2:
                sh_a = gaussian_blur_sigma(sh_a, blur)
            sh_a = np.clip(sh_a * op, 0.0, 1.0)
            col_img = np.broadcast_to(col, (H_ss, W_ss, 3))
            canvas_rgb, canvas_a = over_premul(canvas_rgb, canvas_a, col_img, sh_a)
            if target_layer == "under_fill":
                # Tight drop shadow sits ABOVE outer glow (exact Alight Motion dropshadow-after-deepglow2 stack!)
                bloom_rgb = bloom_rgb * (1.0 - sh_a[..., None] * 0.92)

    bloom_rgb = np.zeros((H_ss, W_ss, 3), dtype=np.float32)

    # 1. BACK SHADOWS (wide ambient dark backing halo behind glow)
    composite_shadows("back")

    # 2. GLOWS (per-slot so multi-color words radiate their own glow color!)
    # Supports true luminous Deep Glow ("add" / "screen") AND pigmented halo ("normal").
    glow_list = style.get("glow", [])
    for sl, a in slot_alphas.items():
        sp = slot_specs[sl]
        g_scale = sp["glow_scale"]
        if g_scale <= 0.001:
            continue
        src_a = slot_stroke_alphas[sl] if slot_stroke_alphas[sl] is not None else a
        for g in glow_list:
            rad = float(g.get("radius", 16.0)) * scale_ss * fit_scale
            op = float(g.get("opacity", 0.5)) * g_scale * flicker_mult
            if op <= 0.001:
                continue
            g_col_spec = g.get("color", "inherit")
            g_col = hex_to_rgb01(sp["glow_color"] if g_col_spec == "inherit" else g_col_spec)
            spread = float(g.get("spread", 0.0)) * scale_ss * fit_scale
            ga = src_a
            if spread > 0.5:
                ks = max(3, int(round(spread * 2.0)) | 1)
                ga = cv2.dilate(ga, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ks, ks)))
            ga = gaussian_blur_sigma(ga, rad)
            ga = np.clip(ga * op, 0.0, 1.5)
            blend_mode = g.get("blend", "screen")
            if blend_mode == "normal":
                col_img = np.broadcast_to(g_col, (H_ss, W_ss, 3))
                canvas_rgb, canvas_a = over_premul(canvas_rgb, canvas_a, col_img, np.clip(ga, 0.0, 1.0))
            elif blend_mode == "add":
                # Pure additive/screen Deep Glow (Alight Motion deepglow2 bmode=2): radiates light without dimming bg!
                bloom_rgb += g_col * ga[..., None]
            else:
                # Hybrid luminous screen glow: gentle alpha backing + strong emissive radiance
                col_img = np.broadcast_to(g_col, (H_ss, W_ss, 3))
                canvas_rgb, canvas_a = screen_premul(canvas_rgb, canvas_a, col_img, np.clip(ga * 0.45, 0.0, 1.0))
                bloom_rgb += g_col * (ga[..., None] * 0.85)

    # 2b. TIGHT UNDER-FILL DROP SHADOWS (matches Alight Motion dropshadow placed after deepglow2!)
    composite_shadows("under_fill")

    # 3. STROKES (behind fill)
    for sl, st_a in slot_stroke_alphas.items():
        if st_a is None:
            continue
        st_cfg = slot_specs[sl]["stroke"]
        if st_cfg.get("position", "outside") == "over":
            continue
        st_col = hex_to_rgb01(st_cfg.get("color", "#ffffff"))
        col_img = np.broadcast_to(st_col, (H_ss, W_ss, 3))
        canvas_rgb, canvas_a = over_premul(canvas_rgb, canvas_a, col_img, st_a)

    # 4. FILL + GRADIENT + SMOOTH BEVEL + MOVING SHINE TEXTURE
    for sl, a in slot_alphas.items():
        sp = slot_specs[sl]
        bbox = line_bboxes[slot_line_idx.get(sl, 0)]
        fill_cfg = sp["fill"]
        if fill_cfg.get("type") == "linear_gradient":
            fill_rgb = eval_linear_gradient(
                H_ss, W_ss, bbox, float(fill_cfg.get("angle_deg", 180.0)), fill_cfg["stops"]
            )
        else:
            col = hex_to_rgb01(fill_cfg.get("color", "#ffffff"))
            fill_rgb = np.empty((H_ss, W_ss, 3), dtype=np.float32)
            fill_rgb[:] = col

        fill_rgb = apply_smooth_bevel(fill_rgb, a, sp["bevel"], scale_ss * fit_scale)
        fill_rgb = apply_shine_sweep(fill_rgb, bbox, sp["shine_sweep"], t, scale_ss * fit_scale)

        if abs(flicker_mult - 1.0) > 1e-3:
            fill_rgb = np.clip(fill_rgb * flicker_mult, 0.0, 1.0)

        canvas_rgb, canvas_a = over_premul(canvas_rgb, canvas_a, fill_rgb, a)

    # 5. Optional strokes OVER fill
    for sl, st_a in slot_stroke_alphas.items():
        if st_a is None:
            continue
        st_cfg = slot_specs[sl]["stroke"]
        if st_cfg.get("position", "outside") != "over":
            continue
        st_col = hex_to_rgb01(st_cfg.get("color", "#ffffff"))
        col_img = np.broadcast_to(st_col, (H_ss, W_ss, 3))
        canvas_rgb, canvas_a = over_premul(canvas_rgb, canvas_a, col_img, st_a)

    # Merge emissive Deep Glow bloom cleanly into premultiplied RGBA!
    # Emissive premultiplied alpha: adds luminous RGB directly while keeping alpha strictly low outside the shadow/fill,
    # so `premul_rgb + bg * (1 - alpha)` produces authentic AE/AM Deep Glow radiation over ANY background!
    bloom_clipped = np.clip(bloom_rgb, 0.0, 1.35)
    # Apply bloom ONLY outside the opaque fill (and soft rim overlap) so the letter interior stays crisp
    outside_fill = np.clip(1.0 - union_alpha * 0.92, 0.0, 1.0)[..., None]
    canvas_rgb = canvas_rgb + bloom_clipped * outside_fill

    # 6. Global animation transform (scale / float / rotation / vertical entry blur)
    if abs(anim_scale - 1.0) > 1e-4 or abs(dx_anim) > 0.05 or abs(dy_anim) > 0.05 or abs(rot_anim) > 0.01:
        M = cv2.getRotationMatrix2D((center_x, center_y), -rot_anim, anim_scale)
        M[0, 2] += dx_anim
        M[1, 2] += dy_anim
        canvas_rgb = cv2.warpAffine(canvas_rgb, M, (W_ss, H_ss), flags=cv2.INTER_LINEAR, borderValue=0)
        canvas_a = cv2.warpAffine(canvas_a, M, (W_ss, H_ss), flags=cv2.INTER_LINEAR, borderValue=0)

    if entry_blur_y > 0.5:
        canvas_rgb = cv2.GaussianBlur(canvas_rgb, (0, 0), sigmaX=0.2, sigmaY=entry_blur_y, borderType=cv2.BORDER_CONSTANT)
        canvas_a = cv2.GaussianBlur(canvas_a, (0, 0), sigmaX=0.2, sigmaY=entry_blur_y, borderType=cv2.BORDER_CONSTANT)

    # Downsample from supersampled canvas to target (height, width)
    if ss > 1:
        canvas_rgb = cv2.resize(canvas_rgb, (width, height), interpolation=cv2.INTER_AREA)
        canvas_a = cv2.resize(canvas_a, (width, height), interpolation=cv2.INTER_AREA)

    return np.clip(canvas_rgb, 0.0, 1.35), np.clip(canvas_a, 0.0, 1.0)


def premul_to_straight_rgba_u8(premul_rgb: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    # Ensure straight RGBA preserves emissive bloom cleanly for transparent PNG/MOV viewers
    bloom_a = np.max(np.clip(premul_rgb, 0.0, 1.0), axis=-1)
    a = np.clip(np.maximum(alpha, bloom_a), 0.0, 1.0)
    rgb = np.zeros_like(premul_rgb)
    m = a > 1e-4
    rgb[m] = np.clip(premul_rgb[m] / a[m, None], 0.0, 1.0)
    rgba = np.dstack([rgb, a])
    return np.round(rgba * 255.0).clip(0, 255).astype(np.uint8)


def composite_over_bg(bg_bgr_u8: np.ndarray, premul_rgb: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """Composite emissive premultiplied RGB + alpha over a BGR uint8 background image; returns BGR uint8."""
    bg_rgb = cv2.cvtColor(bg_bgr_u8, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    # Split base premultiplied color (<= alpha) and pure additive bloom (> alpha) for silky screen-like highlight rolloff
    base_rgb = np.minimum(premul_rgb, alpha[..., None])
    add_rgb = np.maximum(0.0, premul_rgb - base_rgb)
    comp = base_rgb + bg_rgb * (1.0 - alpha[..., None])
    # Screen-add luminous bloom so bright glows never harsh-clip on white shirts while radiating vibrantly on dark bg!
    out_rgb = np.clip(1.0 - (1.0 - np.clip(comp, 0.0, 1.0)) * (1.0 - np.clip(add_rgb, 0.0, 1.0)), 0.0, 1.0)
    out_u8 = np.round(out_rgb * 255.0).clip(0, 255).astype(np.uint8)
    return cv2.cvtColor(out_u8, cv2.COLOR_RGB2BGR)


def render_video(
    style: Dict[str, Any],
    text: str,
    out_path: str,
    width: int,
    height: int,
    dur: float,
    fps: int = 60,
    cx: Optional[float] = None,
    cy: Optional[float] = None,
    scale_override: Optional[float] = None,
    bg_path: Optional[str] = None,
    ss: int = 2,
) -> None:
    ext = Path(out_path).suffix.lower()
    n_frames = max(1, int(round(dur * fps)))
    bg_bgr = None
    if bg_path:
        bg_bgr = cv2.imread(bg_path)
        if bg_bgr is not None and (bg_bgr.shape[1] != width or bg_bgr.shape[0] != height):
            bg_bgr = cv2.resize(bg_bgr, (width, height), interpolation=cv2.INTER_AREA)

    os.makedirs(str(Path(out_path).parent or "."), exist_ok=True)
    if ext == ".mov":
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "rawvideo", "-vcodec", "rawvideo",
            "-pix_fmt", "rgba", "-s", f"{width}x{height}", "-r", str(fps),
            "-i", "-",
            "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
            "-alpha_bits", "16",
            out_path,
        ]
    elif ext == ".webm":
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "rawvideo", "-vcodec", "rawvideo",
            "-pix_fmt", "rgba", "-s", f"{width}x{height}", "-r", str(fps),
            "-i", "-",
            "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "18", "-b:v", "0",
            "-auto-alt-ref", "0",
            out_path,
        ]
    else:
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "rawvideo", "-vcodec", "rawvideo",
            "-pix_fmt", "rgba", "-s", f"{width}x{height}", "-r", str(fps),
            "-i", "-",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
            out_path,
        ]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    try:
        for fi in range(n_frames):
            t = fi / float(fps)
            premul, a = render_frame_rgba(
                style, text, width, height, t=t, dur=dur,
                cx=cx, cy=cy, scale_override=scale_override, no_entry=False, ss=ss,
            )
            if bg_bgr is not None:
                comp_bgr = composite_over_bg(bg_bgr, premul, a)
                rgba = cv2.cvtColor(comp_bgr, cv2.COLOR_BGR2RGBA)
            else:
                rgba = premul_to_straight_rgba_u8(premul, a)
            proc.stdin.write(rgba.tobytes())
    finally:
        proc.stdin.close()
        ret = proc.wait()
        if ret != 0:
            raise RuntimeError(f"ffmpeg exited with code {ret}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Render deagzzz text styles to transparent PNG or alpha video.")
    ap.add_argument("--style", required=True, help="Style name (e.g. deagzzz_yellow_shine) or JSON path")
    ap.add_argument("--text", required=True, help="Text to render (use \\n for multi-line)")
    ap.add_argument("--out", required=True, help="Output file (.png, .mov, .webm, .jpg)")
    ap.add_argument("--w", type=int, default=1440, help="Output width in pixels")
    ap.add_argument("--h", type=int, default=340, help="Output height in pixels")
    ap.add_argument("--dur", type=float, default=2.0, help="Duration in seconds (for video)")
    ap.add_argument("--fps", type=int, default=60, help="Frame rate (for video)")
    ap.add_argument("--t", type=float, default=0.8, help="Timestamp in seconds (for PNG/JPG)")
    ap.add_argument("--bg", type=str, default=None, help="Optional background image path")
    ap.add_argument("--cx", type=float, default=None, help="Optional horizontal center (px)")
    ap.add_argument("--cy", type=float, default=None, help="Optional vertical center (px)")
    ap.add_argument("--scale", type=float, default=None, help="Optional explicit scale override")
    ap.add_argument("--no-entry", action="store_true", help="Disable entry/exit opacity fade")
    ap.add_argument("--ss", type=int, default=2, help="Supersampling factor (default 2)")
    args = ap.parse_args()

    style = load_style(args.style)
    text = args.text.replace("\\n", "\n")
    ext = Path(args.out).suffix.lower()

    if ext in (".mov", ".webm", ".mp4"):
        render_video(
            style, text, args.out, args.w, args.h, args.dur,
            fps=args.fps, cx=args.cx, cy=args.cy, scale_override=args.scale,
            bg_path=args.bg, ss=args.ss,
        )
    else:
        premul, a = render_frame_rgba(
            style, text, args.w, args.h, t=args.t, dur=args.dur,
            cx=args.cx, cy=args.cy, scale_override=args.scale,
            no_entry=args.no_entry, ss=args.ss,
        )
        os.makedirs(str(Path(args.out).parent or "."), exist_ok=True)
        if args.bg:
            bg = cv2.imread(args.bg)
            if bg.shape[1] != args.w or bg.shape[0] != args.h:
                bg = cv2.resize(bg, (args.w, args.h), interpolation=cv2.INTER_AREA)
            comp = composite_over_bg(bg, premul, a)
            cv2.imwrite(args.out, comp)
        elif ext == ".png":
            rgba = premul_to_straight_rgba_u8(premul, a)
            Image.fromarray(rgba, mode="RGBA").save(args.out)
        else:
            bg = np.zeros((args.h, args.w, 3), dtype=np.uint8)
            comp = composite_over_bg(bg, premul, a)
            cv2.imwrite(args.out, comp)


if __name__ == "__main__":
    main()
