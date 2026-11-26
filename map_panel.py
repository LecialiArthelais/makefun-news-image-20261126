#!/usr/bin/env python3
"""Map panel v2b — drawn with PIL, equirectangular, land fills the frame.

Why not matplotlib/Robinson: at 700x106 (aspect 6.6) Robinson letterboxes
the world into ~40% of the width. Equirectangular lon/lat -> x/y fills
the panel exactly; pins are placed with the same formula, so they can
never drift off the land.

Pins: 28px discs (r=14) with white numbers. Crowded clusters get ONE
merged chip with a leader line instead of overlapping discs:
Washington 1·8·25·38·39·42, New York 2·9, Brussels 7·16·17,
London 23·24, Pyongyang+Seoul 4·5. Stories 20 (UCL) and 26 (global)
have no pin (caption on the page says so).
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LAND = os.path.join(HERE, "data", "ne_110m_land.geojson")
MW, MH = 700, 106
LAT_TOP, LAT_BOT = 88.0, -62.0
RED = (179, 64, 42)
WHITE = (255, 255, 255)
LAND_COL = (221, 225, 228)
INK = (17, 24, 39)
NOTO = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def proj(lon, lat):
    x = (lon + 180.0) / 360.0 * MW
    y = (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * MH
    return x, y


def load_land():
    with open(LAND) as fh:
        gj = json.load(fh)
    polys = []
    for feat in gj["features"]:
        geom = feat["geometry"]
        if geom["type"] == "Polygon":
            polys.append(geom["coordinates"])
        elif geom["type"] == "MultiPolygon":
            polys.extend(geom["coordinates"])
    return polys


# (label, lat, lon, mode, dx, dy)
# mode: "dot" = number inside the disc; "chip" = offset rounded chip + leader.
PINS = [
    ("10", 40.96, 100.30, "chip", -26, -16),    # Jiuquan
    ("4·5", 38.30, 126.36, "chip", 4, -20),     # Pyongyang + Seoul
    ("35", 25.03, 121.56, "chip", -40, 26),     # Taipei
    ("21", 35.68, 139.69, "chip", 22, -14),     # Tokyo
    ("41", 22.32, 114.17, "chip", 14, 20),      # Hong Kong
    ("40", 19.08, 72.88, "dot", 0, 0),          # Mumbai
    ("6", 55.68, 43.07, "dot", 0, 0),           # Savasleyka
    ("14", -39.85, 147.98, "dot", 0, 0),        # Flinders
    ("12", 24.45, 54.38, "dot", 0, 0),          # Abu Dhabi
    ("13", 24.71, 46.68, "dot", 0, 0),          # Riyadh (r11, beside Abu Dhabi)
    ("3", 30.04, 31.24, "dot", 0, 0),           # Cairo
    ("34", 15.50, 32.56, "chip", -70, 30),      # Khartoum (South Atlantic gap)
    ("27", 0.35, 37.58, "dot", 0, 0),           # Isiolo
    ("31", 3.90, 30.60, "chip", -34, 28),       # Morobo
    ("30", 2.05, 45.32, "dot", 0, 0),           # Mogadishu
    ("28", -4.32, 15.31, "dot", 0, 0),          # Kinshasa
    ("33", 9.06, 7.49, "dot", 0, 0),            # Abuja
    ("32", 5.60, -0.19, "chip", -40, 12),       # Accra
    ("29", -25.75, 28.19, "dot", 0, 0),         # Pretoria
    ("37", -51.70, -57.85, "dot", 0, 0),        # Falklands
    ("11", 10.39, -75.51, "dot", 0, 0),         # Cartagena
    ("15", 30.51, -97.68, "dot", 0, 0),         # Round Rock
    ("18", 26.71, -80.04, "chip", -30, 14),     # Palm Beach
    ("1·8·25·38·39·42", 38.91, -77.04, "chip", -52, -22),  # Washington
    ("2·9", 40.71, -74.01, "chip", 30, -18),    # New York
    ("36", 40.42, -3.70, "chip", -38, 22),      # Madrid
    ("22", 48.86, 2.35, "chip", -34, -16),      # Paris
    ("7·16·17", 50.85, 4.35, "chip", -8, 24),   # Brussels
    ("23·24", 51.50, -0.12, "chip", 38, -10),   # London
    ("19", 46.20, 6.14, "chip", 36, 22),        # Geneva
]


def render(out_path):
    RADIUS = {"13": 11, "12": 11, "27": 11, "30": 11, "33": 11, "28": 11}
    im = Image.new("RGB", (MW, MH), WHITE)
    d = ImageDraw.Draw(im)
    for rings in load_land():
        for ring in rings:
            pts = []
            for lon, lat in ring:
                x, y = proj(lon, lat)
                pts.append((x, y))
            if len(pts) >= 3:
                d.polygon(pts, fill=LAND_COL)
    f_dot = ImageFont.truetype(NOTO, 12)
    f_chip = ImageFont.truetype(NOTO, 10)
    for label, lat, lon, mode, dx, dy in PINS:
        x, y = proj(lon, lat)
        # clamp so discs stay inside the panel
        x = min(max(x, 14), MW - 14)
        y = min(max(y, 14), MH - 14)
        r = RADIUS.get(label, 14)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=RED, outline=WHITE, width=1)
        if mode == "dot":
            d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=WHITE, width=2)
            tw = f_dot.getlength(label)
            d.text((x - tw / 2, y - 7), label, fill=WHITE, font=f_dot)
        else:
            cx, cy = x + dx, y + dy
            tw = f_chip.getlength(label)
            bw, bh = tw + 12, 18
            cx = min(max(cx, bw / 2 + 2), MW - bw / 2 - 2)
            cy = min(max(cy, bh / 2 + 2), MH - bh / 2 - 2)
            d.line([x, y, cx, cy], fill=RED, width=2)
            d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2],
                                radius=4, fill=RED, outline=WHITE, width=1)
            d.text((cx - tw / 2, cy - 6), label, fill=WHITE, font=f_chip)
    im.save(out_path)
    print(f"wrote {out_path} ({MW}x{MH}) from {len(PINS)} pins")


if __name__ == "__main__":
    render(sys.argv[1] if len(sys.argv) > 1 else "map_panel.png")
