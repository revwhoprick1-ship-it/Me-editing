#!/usr/bin/env python3
"""Calibrate stem-to-cap-height ratios and slant angles across all candidate fonts & weights at 1080w scale."""
import os, json, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from glyphgeom import ridge_stem, slant_deg

FONTS = [
    ("LEMONMILK-Light", "public/fonts/lemonmilk/LEMONMILK-Light.otf"),
    ("LEMONMILK-LightItalic", "public/fonts/lemonmilk/LEMONMILK-LightItalic.otf"),
    ("LEMONMILK-Regular", "public/fonts/lemonmilk/LEMONMILK-Regular.otf"),
    ("LEMONMILK-RegularItalic", "public/fonts/lemonmilk/LEMONMILK-RegularItalic.otf"),
    ("LEMONMILK-Medium", "public/fonts/lemonmilk/LEMONMILK-Medium.otf"),
    ("LEMONMILK-MediumItalic", "public/fonts/lemonmilk/LEMONMILK-MediumItalic.otf"),
    ("LEMONMILK-Bold", "public/fonts/lemonmilk/LEMONMILK-Bold.otf"),
    ("LEMONMILK-BoldItalic", "public/fonts/lemonmilk/LEMONMILK-BoldItalic.otf"),
    ("Rubik-Normal-var", "public/fonts/rubik/Rubik-Normal.ttf"),
    ("Rubik-Italic-var", "public/fonts/rubik/Rubik-Italic.ttf"),
    ("LuckiestGuy-Regular", "public/fonts/luckiestguy/LuckiestGuy-Regular.ttf"),
    ("Poppins-BoldItalic", "footage/deagzzz/font_cands/Poppins-BoldItalic.ttf"),
    ("Poppins-ExtraBoldItalic", "footage/deagzzz/font_cands/Poppins-ExtraBoldItalic.ttf"),
    ("Poppins-BlackItalic", "footage/deagzzz/font_cands/Poppins-BlackItalic.ttf"),
    ("Montserrat-Normal", "footage/deagzzz/font_cands/Montserrat-Normal.ttf"),
    ("Montserrat-Italic", "footage/deagzzz/font_cands/Montserrat-Italic.ttf"),
]

SAMPLE = "THE QUICK BROWN FOX JUMPS OVER LAZY DOGS 1250"
STRAIGHT_GLYPHS = list("HILMNTFEK1")

def measure_font(path, target_pt=70, variation_weight=None):
    fnt = ImageFont.truetype(path, target_pt)
    if variation_weight is not None:
        try:
            fnt.set_variation_by_axes([variation_weight])
        except Exception:
            pass
    # Measure straight glyphs individually and full sample
    caps, stems, slants = [], [], []
    for ch in "ABCDEFGHIKLMNOPRSTUVWXYZ":
        img = Image.new("L", (240, 240), 0)
        dr = ImageDraw.Draw(img)
        dr.text((40, 40), ch, fill=255, font=fnt)
        arr = np.array(img)
        m = (arr >= 128).astype(np.uint8)
        ys, xs = np.where(m > 0)
        if len(ys) < 20:
            continue
        cap_h = int(ys.max() - ys.min() + 1)
        st = ridge_stem(m[ys.min():ys.max()+1, xs.min():xs.max()+1])
        if not np.isnan(st):
            caps.append(cap_h)
            stems.append(st)
        if ch in STRAIGHT_GLYPHS:
            sl = slant_deg(m[ys.min():ys.max()+1, max(0, xs.min()-12):min(240, xs.max()+13)])
            slants.append(sl)
    cap_med = float(np.median(caps))
    stem_med = float(np.median(stems))
    return {
        "pt": target_pt,
        "cap_px": round(cap_med, 2),
        "cap_to_pt": round(cap_med / target_pt, 4),
        "stem_px": round(stem_med, 2),
        "stem_to_cap": round(stem_med / cap_med, 4),
        "slant_deg": round(float(np.median(slants)), 2) if slants else 0.0,
    }

if __name__ == "__main__":
    out = {}
    for name, path in FONTS:
        if not os.path.exists(path):
            continue
        if "var" in name:
            for w in [500, 700, 800, 900]:
                k = f"{name.replace('-var','')}-w{w}"
                out[k] = measure_font(path, 70, w)
        else:
            out[name] = measure_font(path, 70)
    os.makedirs("out/team/A", exist_ok=True)
    with open("out/team/A/font_calib.json", "w") as f:
        json.dump(out, f, indent=2)
    for k, v in out.items():
        print(f"{k:28s} cap={v['cap_px']:5.1f}px (cap/pt={v['cap_to_pt']:.3f})  stem={v['stem_px']:5.2f}px  stem/cap={v['stem_to_cap']:.3f}  slant={v['slant_deg']:+5.1f}deg")
