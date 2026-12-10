#!/usr/bin/env python3
"""Add a faint LEvS-fit logo to the global-fit plots.
Originals live in images/global_src/; the watermarked copies are written to images/.
Run again after replacing a plot: python3 scripts/watermark_global.py
For a new plot, add a line to SPOTS: (file, x, y, width) in pixels of the original image."""
import os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPOTS = [
    ("global_gv_ga.png", 1180, 70, 330),
    ("global_sin2w_running.png", 1100, 658, 225),
    ("global_charge_radii.png", 290, 1075, 330),
    ("global_charge_radii_zoom.png", 1215, 45, 320),
    ("global_mm_mc.png", 1780, 8, 190),
]
OPACITY = 0.32
logo = Image.open(os.path.join(ROOT, "images", "levs-fit-logo.png")).convert("RGBA")
for name, x, y, w in SPOTS:
    src = Image.open(os.path.join(ROOT, "images", "global_src", name)).convert("RGBA")
    lg = logo.resize((w, round(logo.height * w / logo.width)), Image.LANCZOS)
    a = lg.getchannel("A").point(lambda v: round(v * OPACITY))
    lg.putalpha(a)
    src.alpha_composite(lg, (x, y))
    src.convert("RGB").save(os.path.join(ROOT, "images", name), optimize=True)
    print("watermarked", name)
