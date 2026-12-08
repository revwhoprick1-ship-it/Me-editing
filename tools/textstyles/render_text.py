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


_FONTS: Dict[Tuple[str, int], Any] = {}


def _font_cache(path: str, size: int) -> Any:
    k = (path, size)
    if k not in _FONTS:
        _FONTS[k] = ImageFont.truetype(path, size)
    return _FONTS[k]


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

    if mode == "word_list":
        # Explicit slot per word: style["word_slots"] = [[slot,...] per line]; spaces take the next word's slot
        wl = style.get("word_slots") or []
        for li, ln in enumerate(lines):
            names = wl[li] if li < len(wl) else []
            slots: List[str] = []
            wi = 0
            for ch in ln:
                if ch == " ":
                    slots.append(names[min(wi + 1, len(names) - 1)] if names else "default")
                    wi += 1
                else:
                    slots.append(names[min(wi, len(names) - 1)] if names else "default")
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

    if entry in ("word_fade", "word_blur_fade"):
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

    if entry in ("fade", "blur_fade"):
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
        "bevel2": dict(style.get("bevel2", {"enabled": False})),
        "stroke": dict(style.get("stroke", {"enabled": False})),
        "stroke2": dict(style.get("stroke2", {"enabled": False})),
        "shine_sweep": dict(style.get("texture", {}).get("shine_sweep", {"enabled": False})),
        "turbulence": dict(style.get("texture", {}).get("turbulence", {"enabled": False})),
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
        if "bevel2" in ov:
            base["bevel2"] = {**base["bevel2"], **ov["bevel2"]}
        if "stroke" in ov:
            base["stroke"] = {**base["stroke"], **ov["stroke"]}
        if "stroke2" in ov:
            base["stroke2"] = {**base["stroke2"], **ov["stroke2"]}
        if "shine_sweep" in ov:
            base["shine_sweep"] = {**base["shine_sweep"], **ov["shine_sweep"]}
        if "turbulence" in ov:
            base["turbulence"] = {**base["turbulence"], **ov["turbulence"]}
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
    """True 2D smooth bevel (Alight Motion smoothbevel / AE Bevel Alpha) from glyph distance field.
    Supports separate diffuse/specular angles, normal/screen/add blends, and round/smooth/linear profiles."""
    if not bevel.get("enabled", False):
        return fill_rgb

    radius = max(1.0, float(bevel.get("radius", 5.0)) * scale_ss)
    angle_deg = float(bevel.get("angle_deg", 135.0))
    spec_angle_deg = float(bevel.get("spec_angle_deg", angle_deg))
    hi_col = hex_to_rgb01(bevel.get("highlight_color", "#ffffff"))
    hi_str = float(bevel.get("highlight_strength", 0.45))
    hi_blend = bevel.get("highlight_blend", "screen")
    sh_col = hex_to_rgb01(bevel.get("shadow_color", "#000000"))
    sh_str = float(bevel.get("shadow_strength", 0.35))
    sh_blend = bevel.get("shadow_blend", "normal")
    spec_pow = float(bevel.get("specular_power", 2.0))
    profile = bevel.get("bevel_profile", "smooth")
    rim_str = float(bevel.get("inner_rim_strength", 0.0))
    rim_w = max(0.5, float(bevel.get("inner_rim_width", 2.5)) * scale_ss)
    rim_col = hex_to_rgb01(bevel.get("inner_rim_color", bevel.get("highlight_color", "#ffffff")))

    bin_m = (alpha > 0.35).astype(np.uint8)
    dist = cv2.distanceTransform(bin_m, cv2.DIST_L2, 5)
    t_d = np.clip(dist / radius, 0.0, 1.0)
    if profile == "round":
        h_field = np.sqrt(np.clip(1.0 - (1.0 - t_d) ** 2, 0.0, 1.0))
    elif profile == "linear":
        h_field = t_d
    else:
        h_field = t_d * t_d * (3.0 - 2.0 * t_d)
    k_s = max(3, int(round(radius * 0.45)) | 1)
    h_field = cv2.GaussianBlur(h_field, (k_s, k_s), 0)

    gx = cv2.Sobel(h_field, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(h_field, cv2.CV_32F, 0, 1, ksize=3)

    # Diffuse/shadow light direction (0=right, 90=up, 135=top-left, 180=left, 270=down)
    rad_d = math.radians(angle_deg)
    lx_d, ly_d = math.cos(rad_d), -math.sin(rad_d)
    slope_d = -(gx * lx_d + gy * ly_d)
    norm_d = max(0.18, float(np.max(np.abs(slope_d))) * 0.55 + 1e-6)
    slope_dn = np.clip(slope_d / norm_d, -1.0, 1.0)

    if abs(spec_angle_deg - angle_deg) > 0.1:
        rad_s = math.radians(spec_angle_deg)
        lx_s, ly_s = math.cos(rad_s), -math.sin(rad_s)
        slope_s = -(gx * lx_s + gy * ly_s)
        norm_s = max(0.18, float(np.max(np.abs(slope_s))) * 0.55 + 1e-6)
        slope_sn = np.clip(slope_s / norm_s, -1.0, 1.0)
    else:
        slope_sn = slope_dn

    lit = np.clip(slope_sn, 0.0, 1.0)
    dark = np.clip(-slope_dn, 0.0, 1.0)

    edge_env = 1.0 - smoothstep(radius * 0.65, radius * 1.45, dist)
    lit_e = (lit ** max(0.35, 1.0 / max(0.35, spec_pow))) * edge_env
    dark_e = (dark ** 0.85) * edge_env

    out = fill_rgb.copy()
    if sh_str > 0:
        sh_w = np.clip(dark_e * sh_str, 0.0, 0.96)[..., None]
        if sh_blend == "multiply":
            out = out * (1.0 - sh_w) + (out * sh_col) * sh_w
        else:
            out = out * (1.0 - sh_w) + sh_col * sh_w
    if hi_str > 0:
        hi_w = np.clip(lit_e * hi_str, 0.0, 0.98)[..., None]
        if hi_blend == "normal":
            out = out * (1.0 - hi_w) + hi_col * hi_w
        elif hi_blend == "add":
            out = np.clip(out + hi_col * hi_w, 0.0, 1.0)
        else:
            screened = 1.0 - (1.0 - out) * (1.0 - hi_col)
            out = out * (1.0 - hi_w) + screened * hi_w
    if rim_str > 0:
        rim_pow = float(bevel.get("inner_rim_power", 1.0))
        rim_m = np.power(np.clip(1.0 - smoothstep(0.0, rim_w, dist), 0.0, 1.0), rim_pow) * (alpha > 0.15)
        rim_k = np.clip(rim_m * rim_str, 0.0, 0.98)[..., None]
        out = out * (1.0 - rim_k) + rim_col * rim_k

    return np.clip(out, 0.0, 1.0)


def apply_turbulence_texture(
    fill_rgb: np.ndarray,
    bbox: Tuple[int, int, int, int],
    turb: Dict[str, Any],
    t: float,
    scale_ss: float,
) -> np.ndarray:
    """True 2D evolving smooth turbulent cloud noise (Alight Motion turbulence2 / Fractal Noise).
    Evaluates deterministic in-place evolving + optionally drifting multi-octave clouds inside fill."""
    if not turb.get("enabled", False):
        return fill_rgb

    H, W = fill_rgb.shape[:2]
    x0, y0, x1, y1 = bbox
    scale_px = max(12.0, float(turb.get("scale_px", 150.0)) * scale_ss)
    octaves = max(1, min(4, int(turb.get("octaves", 2))))
    evo_hz = float(turb.get("evolution_hz", 0.55))
    phase0 = float(turb.get("phase_offset", 0.0))
    vx = float(turb.get("drift_vx", 0.0)) * scale_ss
    vy = float(turb.get("drift_vy", 0.0)) * scale_ss
    seed = int(turb.get("seed", 17))
    strength = float(turb.get("strength", 0.45))
    bias = float(turb.get("bias", 0.0))
    col_hi = hex_to_rgb01(turb.get("color_hi", "#ffffff"))
    col_lo = hex_to_rgb01(turb.get("color_lo", "#000000"))
    blend = turb.get("blend", "normal")

    # Compute only on bbox (super fast!) and paste into full canvas
    bx0, by0 = max(0, x0 - 4), max(0, y0 - 4)
    bx1, by1 = min(W, x1 + 4), min(H, y1 + 4)
    bh, bw = by1 - by0, bx1 - bx0
    if bh <= 1 or bw <= 1:
        return fill_rgb

    # Evaluate smooth deterministic 3D harmonic-wave cloud field on 1/4 res grid then bicubic upsample!
    gh, gw = max(8, bh // 4), max(8, bw // 4)
    yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32)
    # World coordinates in units of scale_px
    ux = (xx * (bw / float(gw)) + (bx0 - x0) - vx * t) / scale_px
    uy = (yy * (bh / float(gh)) + (by0 - y0) - vy * t) / scale_px

    rng = np.random.RandomState(seed)
    field = np.zeros((gh, gw), dtype=np.float32)
    amp_sum = 0.0
    for oct_i in range(octaves):
        freq = 2.0 ** oct_i
        amp = 0.55 ** oct_i
        # Sum 6 isotropic oriented waves per octave with independent temporal evolution phases
        oct_f = np.zeros((gh, gw), dtype=np.float32)
        for wi in range(6):
            ang = (wi * math.pi / 6.0) + rng.uniform(-0.22, 0.22)
            kx = math.cos(ang) * 2.0 * math.pi * freq * rng.uniform(0.85, 1.15)
            ky = math.sin(ang) * 2.0 * math.pi * freq * rng.uniform(0.85, 1.15)
            ph = rng.uniform(0.0, 2.0 * math.pi)
            wt = 2.0 * math.pi * evo_hz * (1.0 + 0.35 * oct_i) * rng.choice([-1.0, 1.0]) * rng.uniform(0.8, 1.2)
            oct_f += np.sin(ux * kx + uy * ky + wt * t + phase0 + ph)
        field += (oct_f / 6.0) * amp
        amp_sum += amp

    n01 = np.clip(0.5 + (field / max(1e-6, amp_sum)) * 0.95 + bias, 0.0, 1.0)
    n_full = cv2.resize(n01, (bw, bh), interpolation=cv2.INTER_CUBIC)
    n_full = np.clip(n_full, 0.0, 1.0)

    out = fill_rgb.copy()
    patch = out[by0:by1, bx0:bx1]
    if blend == "two_tone":
        # Interpolate between color_lo and color_hi, then blend with base fill by strength
        tex_rgb = col_lo * (1.0 - n_full[..., None]) + col_hi * n_full[..., None]
        out[by0:by1, bx0:bx1] = patch * (1.0 - strength) + tex_rgb * strength
    elif blend == "screen":
        hi_w = np.clip(n_full * strength, 0.0, 1.0)[..., None]
        scr = 1.0 - (1.0 - patch) * (1.0 - col_hi)
        out[by0:by1, bx0:bx1] = patch * (1.0 - hi_w) + scr * hi_w
    elif blend == "add":
        out[by0:by1, bx0:bx1] = np.clip(patch + col_hi * (n_full * strength)[..., None], 0.0, 1.0)
    else:
        # Bipolar normal blend: >0.5 blends toward color_hi, <0.5 blends toward color_lo
        hi_w = np.clip((n_full - 0.5) * 2.0 * strength, 0.0, 1.0)[..., None]
        lo_w = np.clip((0.5 - n_full) * 2.0 * strength, 0.0, 1.0)[..., None]
        p2 = patch * (1.0 - lo_w) + col_lo * lo_w
        out[by0:by1, bx0:bx1] = p2 * (1.0 - hi_w) + col_hi * hi_w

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
    rot_deg: float = 0.0,
    no_entry: bool = False,
    ss: int = 2,
    auto_fit: bool = True,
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
    stretch_x = float(font_cfg.get("stretch_x", 1.0))
    edge_blur_px = float(font_cfg.get("edge_blur_px", 0.0)) * scale_ss
    alpha_gamma = float(font_cfg.get("alpha_gamma", 1.0))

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
            pop_p = clamp01(t / 0.14)
            pop_k = 0.82 + 0.18 * ease_out_cubic(pop_p)
            anim_scale = pop_k * (sc0 + (sc1 - sc0) * p_dur)
        else:
            anim_scale = sc0 + (sc1 - sc0) * p_dur

        # Linear tracking growth over duration (Alight Motion textspacing animation)
        tr_grow = float(anim.get("tracking_grow_em", 0.0))
        tracking_em = tracking_em + tr_grow * p_dur

        amp_x = float(anim.get("float_amp_x", anim.get("float_amp_px", 0.0))) * scale_ss
        amp_y = float(anim.get("float_amp_y", anim.get("float_amp_px", 0.0))) * scale_ss
        f_hz = float(anim.get("float_freq_hz", 1.45))
        amp_rot = float(anim.get("float_rot_deg", 0.0))
        if amp_x > 0.0:
            dx_anim = amp_x * (0.65 * math.sin(2 * math.pi * f_hz * t + 0.4) + 0.35 * math.cos(2 * math.pi * f_hz * 2.13 * t))
        if amp_y > 0.0:
            dy_anim = amp_y * (0.65 * math.cos(2 * math.pi * f_hz * 0.86 * t + 1.1) + 0.35 * math.sin(2 * math.pi * f_hz * 1.93 * t))
        if amp_rot > 0.0:
            rot_anim = amp_rot * math.sin(2 * math.pi * f_hz * 1.1 * t + 0.7)

        eb_y = float(anim.get("entry_blur_y", 0.0)) * scale_ss
        eb_dur = float(anim.get("entry_blur_dur_s", 0.20))
        if eb_y > 0.0 and t < eb_dur:
            entry_blur_y = eb_y * math.exp(-t / max(0.02, eb_dur * 0.28))

    # Optional isotropic blur-in / blur-out for blur_fade and word_blur_fade
    entry_blur_iso = 0.0
    if not no_entry and anim.get("entry") in ("blur_fade", "word_blur_fade"):
        if anim.get("entry") == "blur_fade":
            fi_s = max(0.02, float(anim.get("fade_in_s", 0.14)))
            eb = float(anim.get("entry_blur_px", 14.0)) * scale_ss
            if t < fi_s:
                entry_blur_iso = max(entry_blur_iso, eb * (1.0 - clamp01(t / fi_s)))
        ex_f = float(anim.get("exit_fade_s", 0.0))
        ex_b = float(anim.get("exit_blur_px", 0.0)) * scale_ss
        if ex_f > 0.0 and ex_b > 0.0 and dur > ex_f and (dur - t) < ex_f:
            entry_blur_iso = max(entry_blur_iso, ex_b * (1.0 - clamp01((dur - t) / ex_f)))

    # Flicker multiplier (e.g. ending styles 08 & 11)
    flick_cfg = style.get("texture", {}).get("flicker", {})
    flicker_mult = 1.0
    if flick_cfg.get("enabled", False) and not no_entry:
        ff = float(flick_cfg.get("freq_hz", 4.5))
        fd = float(flick_cfg.get("depth", 0.20))
        wave = 0.55 * math.sin(2 * math.pi * ff * t) + 0.30 * math.sin(2 * math.pi * ff * 1.73 * t + 1.1) + 0.15 * math.cos(2 * math.pi * ff * 0.45 * t)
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
    def char_fonts(li: int, ln: str) -> List[Any]:
        wf = style.get("word_fonts") if style.get("color_mode") == "word_list" else None
        if not wf or li >= len(wf):
            return [font] * len(ln)
        names = wf[li]; out_f = []; wi = 0
        for ch in ln:
            nm = names[min(wi, len(names) - 1)]
            out_f.append(_font_cache(resolve_font_path(nm), font_size_int) if nm else font)
            if ch == " ":
                wi += 1
        return out_f

    def measure_line(ln: str, li: int = 0) -> Tuple[float, List[float]]:
        x = 0.0
        xs: List[float] = []
        cf = char_fonts(li, ln)
        for idx_c, ch in enumerate(ln):
            fnt = cf[idx_c]
            if idx_c > 0:
                prev = ln[idx_c - 1]
                if cf[idx_c - 1] is fnt:
                    kern = fnt.getlength(prev + ch) - fnt.getlength(prev) - fnt.getlength(ch)
                    x += kern
            xs.append(x)
            adv = fnt.getlength(ch)
            if idx_c < len(ln) - 1:
                x += adv + tr_px + (wg_px if ch == " " else 0.0)
            else:
                x += adv
        return x, xs

    line_layouts = [measure_line(ln, i) for i, ln in enumerate(lines)]

    # Auto-fit horizontally only if text exceeds 94% of canvas width
    max_lw = max((lw for lw, _ in line_layouts), default=1.0)
    fit_scale = 1.0
    if auto_fit and max_lw > W_ss * 0.94:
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
        line_layouts = [measure_line(ln, i) for i, ln in enumerate(lines)]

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
        by_key: Dict[Tuple[str, float], List[Tuple[float, str, Any]]] = {}
        cf_line = char_fonts(li, ln)
        for ch, ch_x, sl, op, fnt in zip(ln, xs, slots, ops, cf_line):
            if ch == " " or op <= 0.002:
                continue
            op_q = round(op, 3)
            by_key.setdefault((sl, op_q), []).append((line_x0 + ch_x, ch, fnt))
            slot_line_idx.setdefault(sl, li)

        for (sl, op_q), items in by_key.items():
            img_ch = Image.new("L", (W_ss, H_ss), 0)
            dr = ImageDraw.Draw(img_ch)
            for px, ch, fnt in items:
                dr.text((px, draw_y), ch, font=fnt, fill=255)
            arr = np.array(img_ch, dtype=np.float32) / 255.0
            if abs(skew_deg) > 0.05 or abs(stretch_x - 1.0) > 1e-4:
                # CSS convention: negative skew_deg (e.g. -6) leans top-right; stretch_x scales around center_x
                sh = math.tan(math.radians(-skew_deg)) if abs(skew_deg) > 0.05 else 0.0
                sx = stretch_x
                M = np.float32([
                    [sx, -sh * sx, center_x * (1.0 - sx) + sh * sx * center_y],
                    [0.0, 1.0, 0.0],
                ])
                arr = cv2.warpAffine(arr, M, (W_ss, H_ss), flags=cv2.INTER_LINEAR, borderValue=0)
            if edge_blur_px > 0.15:
                arr = gaussian_blur_sigma(arr, edge_blur_px)
            if abs(alpha_gamma - 1.0) > 0.01:
                arr = np.power(np.clip(arr, 0.0, 1.0), alpha_gamma)
            # Per-word blur-in for word_blur_fade (op_q < 0.99 implies word is mid-entry!)
            if (not no_entry) and anim.get("entry") == "word_blur_fade" and op_q < 0.99:
                wb = float(anim.get("word_blur_px", 12.0)) * scale_ss * (1.0 - op_q)
                if wb > 0.4:
                    arr = gaussian_blur_sigma(arr, wb)
            arr *= op_q
            if sl not in slot_alphas:
                slot_alphas[sl] = arr
                slot_bboxes[sl] = l_bbox
            else:
                slot_alphas[sl] = np.maximum(slot_alphas[sl], arr)

    if not slot_alphas:
        return np.zeros((height, width, 3), np.float32), np.zeros((height, width), np.float32)

    # Precompute stroke & stroke2 alphas per slot (supports outside / center / inner / over!)
    def build_stroke_alpha(a: np.ndarray, st_cfg: Dict[str, Any]) -> Optional[np.ndarray]:
        if not (st_cfg.get("enabled", False) and float(st_cfg.get("width", 0.0)) > 0.0):
            return None
        sw = float(st_cfg["width"]) * scale_ss * fit_scale
        soft = max(0.5, float(st_cfg.get("softness", 0.7)) * ss)
        pos = st_cfg.get("position", "outside")
        bin_in = (a >= 0.45).astype(np.uint8)
        dist_out = cv2.distanceTransform(1 - bin_in, cv2.DIST_L2, 5)
        dist_in = cv2.distanceTransform(bin_in, cv2.DIST_L2, 5)
        if pos == "center":
            half = sw * 0.5
            st_a = np.minimum(
                np.clip((half - dist_out) / soft + 0.5, 0.0, 1.0),
                np.clip((half - dist_in) / soft + 0.5, 0.0, 1.0),
            )
        elif pos == "inner":
            st_a = np.clip((sw - dist_in) / soft + 0.5, 0.0, 1.0) * np.clip(a * 2.0, 0.0, 1.0)
        else:
            st_a = np.clip((sw - dist_out) / soft + 0.5, 0.0, 1.0)
        if a.max() < 0.99:
            k_dil = max(3, int(round(sw * 2.2)) | 1)
            max_op = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_dil, k_dil)))
            st_a = st_a * max_op
        return st_a

    slot_specs = {sl: resolve_slot_spec(style, sl) for sl in slot_alphas}
    slot_stroke_alphas: Dict[str, Optional[np.ndarray]] = {}
    slot_stroke2_alphas: Dict[str, Optional[np.ndarray]] = {}
    union_alpha = np.zeros((H_ss, W_ss), dtype=np.float32)

    for sl, a in slot_alphas.items():
        st_a = build_stroke_alpha(a, slot_specs[sl]["stroke"])
        st2_a = build_stroke_alpha(a, slot_specs[sl]["stroke2"])
        slot_stroke_alphas[sl] = st_a
        slot_stroke2_alphas[sl] = st2_a
        u_sl = a
        if st_a is not None:
            u_sl = np.maximum(u_sl, st_a)
        if st2_a is not None:
            u_sl = np.maximum(u_sl, st2_a)
        union_alpha = np.maximum(union_alpha, u_sl)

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
            spread = float(sh.get("spread", 0.0)) * scale_ss * fit_scale
            op = float(sh.get("opacity", 0.75))
            col = hex_to_rgb01(sh.get("color", "#000000"))
            if op <= 0.001:
                continue
            sh_slot = sh.get("slot")
            if sh_slot is not None:
                if sh_slot not in slot_alphas:
                    continue
                sh_a = slot_stroke_alphas[sh_slot] if slot_stroke_alphas[sh_slot] is not None else slot_alphas[sh_slot]
            else:
                sh_a = union_alpha
            if spread > 0.5:
                ks = max(3, int(round(spread * 2.0)) | 1)
                sh_a = cv2.dilate(sh_a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ks, ks)))
            if abs(dx) > 0.05 or abs(dy) > 0.05:
                M = np.float32([[1.0, 0.0, dx], [0.0, 1.0, dy]])
                sh_a = cv2.warpAffine(sh_a, M, (W_ss, H_ss), flags=cv2.INTER_LINEAR, borderValue=0)
            if blur > 0.2:
                sh_a = gaussian_blur_sigma(sh_a, blur)
            sh_a = np.clip(sh_a * op, 0.0, 1.0)
            col_img = np.broadcast_to(col, (H_ss, W_ss, 3))
            canvas_rgb, canvas_a = over_premul(canvas_rgb, canvas_a, col_img, sh_a)
            if target_layer in ("under_fill", "mid"):
                att = float(sh.get("attenuate_glow", 0.95 if target_layer == "under_fill" else 0.7))
                bloom_rgb = bloom_rgb * (1.0 - sh_a[..., None] * att)

    bloom_rgb = np.zeros((H_ss, W_ss, 3), dtype=np.float32)

    # 1. BACK SHADOWS (wide ambient dark backing halo behind glow)
    composite_shadows("back")

    # 2. GLOWS (per-slot so multi-color words radiate their own glow color!)
    # Supports "mid" shadow between glow 0 and glow 1+ (Alight Motion edgeglow -> dropshadow -> edgeglow)
    glow_list = style.get("glow", [])
    def render_glow_slice(indices: List[int]) -> None:
        nonlocal canvas_rgb, canvas_a, bloom_rgb
        for sl, a in slot_alphas.items():
            sp = slot_specs[sl]
            g_scale = sp["glow_scale"]
            if g_scale <= 0.001:
                continue
            src_a = slot_stroke_alphas[sl] if slot_stroke_alphas[sl] is not None else a
            for gi in indices:
                g = glow_list[gi]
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
                    bloom_rgb += g_col * ga[..., None]
                else:
                    col_img = np.broadcast_to(g_col, (H_ss, W_ss, 3))
                    canvas_rgb, canvas_a = screen_premul(canvas_rgb, canvas_a, col_img, np.clip(ga * 0.45, 0.0, 1.0))
                    bloom_rgb += g_col * (ga[..., None] * 0.85)

    has_mid_shadow = any(sh.get("layer") == "mid" for sh in style.get("shadow", []))
    if has_mid_shadow and len(glow_list) >= 2:
        render_glow_slice([0])
        composite_shadows("mid")
        render_glow_slice(list(range(1, len(glow_list))))
    else:
        render_glow_slice(list(range(len(glow_list))))

    # 2b. TIGHT UNDER-FILL DROP SHADOWS (matches Alight Motion dropshadow placed after deepglow2!)
    composite_shadows("under_fill")

    # 3. STROKES (behind fill: position == "outside")
    def draw_stroke_layer(sl: str, st_a: Optional[np.ndarray], st_cfg: Dict[str, Any], over_fill: bool) -> None:
        nonlocal canvas_rgb, canvas_a
        if st_a is None:
            return
        pos = st_cfg.get("position", "outside")
        is_over = pos in ("over", "center", "inner")
        if is_over != over_fill:
            return
        st_fill = st_cfg.get("fill")
        if isinstance(st_fill, dict) and st_fill.get("type") == "linear_gradient":
            bbox = line_bboxes[slot_line_idx.get(sl, 0)]
            col_img = eval_linear_gradient(H_ss, W_ss, bbox, float(st_fill.get("angle_deg", 180.0)), st_fill["stops"])
        else:
            st_col = hex_to_rgb01(st_cfg.get("color", "#ffffff"))
            col_img = np.broadcast_to(st_col, (H_ss, W_ss, 3))
        if isinstance(st_cfg.get("bevel"), dict) and st_cfg["bevel"].get("enabled", False):
            col_img = apply_smooth_bevel(col_img.copy(), st_a, st_cfg["bevel"], scale_ss * fit_scale)
        canvas_rgb, canvas_a = over_premul(canvas_rgb, canvas_a, col_img, st_a)

    for sl in slot_alphas:
        draw_stroke_layer(sl, slot_stroke2_alphas[sl], slot_specs[sl]["stroke2"], over_fill=False)
        draw_stroke_layer(sl, slot_stroke_alphas[sl], slot_specs[sl]["stroke"], over_fill=False)

    # 4. FILL + GRADIENT + SMOOTH BEVEL(S) + TURBULENCE + MOVING SHINE TEXTURE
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

        fill_rgb = apply_turbulence_texture(fill_rgb, bbox, sp["turbulence"], t, scale_ss * fit_scale)
        fill_rgb = apply_smooth_bevel(fill_rgb, a, sp["bevel"], scale_ss * fit_scale)
        fill_rgb = apply_smooth_bevel(fill_rgb, a, sp["bevel2"], scale_ss * fit_scale)
        fill_rgb = apply_shine_sweep(fill_rgb, bbox, sp["shine_sweep"], t, scale_ss * fit_scale)

        if abs(flicker_mult - 1.0) > 1e-3:
            fill_rgb = np.clip(fill_rgb * flicker_mult, 0.0, 1.0)

        canvas_rgb, canvas_a = over_premul(canvas_rgb, canvas_a, fill_rgb, a)

    # 5. Optional strokes OVER fill (position == "over" | "center" | "inner")
    for sl in slot_alphas:
        draw_stroke_layer(sl, slot_stroke_alphas[sl], slot_specs[sl]["stroke"], over_fill=True)
        draw_stroke_layer(sl, slot_stroke2_alphas[sl], slot_specs[sl]["stroke2"], over_fill=True)

    # 5b. Optional glow OVER the text (Deep Glow on the layer itself): blurred copy of the finished
    # text (fill + strokes) screened on top, so light blooms across the letters, not only behind them.
    over_list = style.get("glow_over") or []
    if over_list:
        txt_mask = union_alpha.copy()
        for sl in slot_alphas:
            for sa in (slot_stroke_alphas[sl], slot_stroke2_alphas[sl]):
                if sa is not None:
                    txt_mask = np.maximum(txt_mask, sa)
        txt = canvas_rgb * np.clip(txt_mask, 0.0, 1.0)[..., None]
        for g in over_list:
            op = float(g.get("opacity", 0.0)) * flicker_mult
            if op <= 0.001:
                continue
            rad = float(g.get("radius", 6.0)) * scale_ss * fit_scale
            gl = np.clip(gaussian_blur_sigma(txt, rad) * op, 0.0, 1.0)
            canvas_rgb = 1.0 - (1.0 - np.clip(canvas_rgb, 0.0, 1.0)) * (1.0 - gl)
            canvas_a = np.maximum(canvas_a, gl.max(axis=-1))

    # Merge emissive Deep Glow bloom cleanly into premultiplied RGBA!
    bloom_clipped = np.clip(bloom_rgb, 0.0, 1.35)
    outside_fill = np.clip(1.0 - union_alpha * 0.92, 0.0, 1.0)[..., None]
    canvas_rgb = canvas_rgb + bloom_clipped * outside_fill

    # 6. Global animation transform (scale / float / rotation / vertical entry blur / iso blur)
    total_rot = rot_anim + float(rot_deg)
    if abs(anim_scale - 1.0) > 1e-4 or abs(dx_anim) > 0.05 or abs(dy_anim) > 0.05 or abs(total_rot) > 0.01:
        M = cv2.getRotationMatrix2D((center_x, center_y), -total_rot, anim_scale)
        M[0, 2] += dx_anim
        M[1, 2] += dy_anim
        canvas_rgb = cv2.warpAffine(canvas_rgb, M, (W_ss, H_ss), flags=cv2.INTER_LINEAR, borderValue=0)
        canvas_a = cv2.warpAffine(canvas_a, M, (W_ss, H_ss), flags=cv2.INTER_LINEAR, borderValue=0)

    if entry_blur_y > 0.5:
        canvas_rgb = cv2.GaussianBlur(canvas_rgb, (0, 0), sigmaX=0.2, sigmaY=entry_blur_y, borderType=cv2.BORDER_CONSTANT)
        canvas_a = cv2.GaussianBlur(canvas_a, (0, 0), sigmaX=0.2, sigmaY=entry_blur_y, borderType=cv2.BORDER_CONSTANT)

    if entry_blur_iso > 0.4:
        canvas_rgb = gaussian_blur_sigma(canvas_rgb, entry_blur_iso)
        canvas_a = gaussian_blur_sigma(canvas_a, entry_blur_iso)

    # Downsample from supersampled canvas to target (height, width)
    if ss > 1:
        canvas_rgb = cv2.resize(canvas_rgb, (width, height), interpolation=cv2.INTER_AREA)
        canvas_a = cv2.resize(canvas_a, (width, height), interpolation=cv2.INTER_AREA)

    # Optional video finish pass: edge_soften_px + chroma_bleed (matches 1080p->1440p & YUV420p video softness)
    finish_cfg = style.get("finish") or {}
    edge_soften = float(finish_cfg.get("edge_soften_px", 0.0)) * scale
    chroma_bleed = float(finish_cfg.get("chroma_bleed", 0.0)) * scale
    if edge_soften > 0.08:
        canvas_rgb = gaussian_blur_sigma(canvas_rgb, edge_soften)
        canvas_a = gaussian_blur_sigma(canvas_a, edge_soften)
    if chroma_bleed > 0.08:
        # Blur chroma (RGB - Y) while preserving razor-sharp luma Y and exact alpha
        y_luma = (0.299 * canvas_rgb[..., 0] + 0.587 * canvas_rgb[..., 1] + 0.114 * canvas_rgb[..., 2])[..., None]
        chroma = canvas_rgb - y_luma
        chroma_bl = gaussian_blur_sigma(chroma, chroma_bleed)
        canvas_rgb = y_luma + chroma_bl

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
