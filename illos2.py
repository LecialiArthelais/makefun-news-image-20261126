#!/usr/bin/env python3
"""News-26 v2 — 4 giant panel illustrations (direction B).

Flat-vector, bold colour fields, one action per panel. Canvas 968x176
(ratio 5.5:1 = the 484x88 panel slots in build_page2.py, no crop needed).
Drawn with Pillow only. Deterministic.
"""
import os

from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "illos2")
W, H = 968, 176

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
SKY = (220, 233, 245)
STEEL = (143, 168, 191)
YEL = (254, 198, 0)
CORAL = (255, 127, 145)
RED = (200, 32, 32)
BRICK = (179, 64, 42)
ORANGE = (255, 122, 0)
DARK = (16, 23, 54)
INK = (17, 24, 39)
WHITE = (255, 255, 255)
CREAM = (244, 239, 230)
SLATE = (38, 50, 68)
SLATE2 = (58, 74, 96)
SMOKE = (205, 198, 239)
MINT = (147, 215, 213)


def canvas(bg):
    im = Image.new("RGB", (W, H), bg)
    return im, ImageDraw.Draw(im)


def star(d, x, y, r, fill):
    d.polygon([(x, y - r), (x + r * 0.3, y - r * 0.3), (x + r, y),
               (x + r * 0.3, y + r * 0.3), (x, y + r),
               (x - r * 0.3, y + r * 0.3), (x - r, y),
               (x - r * 0.3, y - r * 0.3)], fill=fill)


# ---------------------------------------------------------------- P1 tariff
def p1_tariff():
    im, d = canvas(NAVY)
    # dusk band + sun disc
    d.rectangle([0, 0, W, 64], fill=(30, 58, 110))
    d.ellipse([820, 6, 884, 70], fill=(255, 170, 60))
    # sea
    d.rectangle([0, 118, W, H], fill=(10, 22, 52))
    for x in range(0, W, 64):
        d.arc([x, 128, x + 48, 148], 200, 340, fill=STEEL, width=3)
    # container ship, centre-left: hull + stacked containers
    d.polygon([(90, 118), (700, 118), (660, 158), (130, 158)], fill=(120, 30, 30))
    d.rectangle([120, 158, 680, 168], fill=(90, 20, 20))
    # container rows (big bold blocks)
    cols = [ORANGE, (30, 120, 180), YEL, CORAL, MINT, (30, 120, 180), ORANGE]
    x = 130
    for i, c in enumerate(cols):
        wdt = 78 if i % 2 == 0 else 66
        d.rectangle([x, 78, x + wdt, 116], fill=c)
        d.rectangle([x, 78, x + wdt, 116], outline=NAVY, width=2)
        for lx in range(x + 8, x + wdt - 4, 14):
            d.line([lx, 82, lx, 112], fill=NAVY, width=2)
        x += wdt + 4
    # second row, shorter
    x = 200
    for i, c in enumerate([YEL, CORAL, (30, 120, 180), ORANGE]):
        d.rectangle([x, 44, x + 70, 76], fill=c)
        d.rectangle([x, 44, x + 70, 76], outline=NAVY, width=2)
        x += 74
    # bridge tower
    d.rectangle([700, 52, 748, 118], fill=WHITE)
    for wy in (62, 78, 94):
        d.rectangle([706, wy, 742, wy + 10], fill=NAVY2)
    # cranes, right
    d.line([830, 20, 830, 118], fill=YEL, width=8)
    d.line([830, 20, 950, 62], fill=YEL, width=6)
    d.line([950, 62, 950, 118], fill=YEL, width=4)
    d.rectangle([880, 62, 940, 84], fill=YEL)
    # Red stamp "20%" tilted over the sky (the correct China max rate).
    # "PROPOSED" lives in the deck text, not inside the stamp.
    f_stamp = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf", 58)
    stamp = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    ds = ImageDraw.Draw(stamp)
    ds.ellipse([6, 6, 194, 194], outline=(200, 32, 32), width=9)
    ds.ellipse([18, 18, 182, 182], outline=(200, 32, 32), width=3)
    ds.text((100, 100), "20%", fill=(200, 32, 32), font=f_stamp, anchor="mm")
    stamp = stamp.rotate(12, resample=Image.BICUBIC, expand=False)
    im.paste(stamp, (570, -60), stamp)
    return im


# ---------------------------------------------------------------- P2 storm
def p2_storm():
    im, d = canvas(SLATE)
    # storm cloud bands
    d.rectangle([0, 0, W, 52], fill=(24, 34, 50))
    for cx, cy, r in ((120, 34, 46), (300, 26, 56), (520, 38, 48),
                      (700, 28, 58), (880, 36, 50)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SLATE2)
    # rain, diagonal streaks
    for x in range(-40, W + 40, 34):
        d.line([x, 52, x - 26, 120], fill=(150, 175, 205), width=4)
    for x in range(-20, W + 40, 52):
        d.line([x, 110, x - 20, 168], fill=(120, 148, 182), width=3)
    # NYC rooftops, bottom
    for bx, bw, bh in ((0, 120, 46), (130, 90, 66), (230, 110, 40),
                       (700, 100, 58), (810, 90, 70), (910, 58, 44)):
        d.rectangle([bx, H - bh, bx + bw, H], fill=(20, 28, 44))
        for wy in range(H - bh + 8, H - 6, 16):
            d.rectangle([bx + 10, wy, bx + 22, wy + 8], fill=YEL)
    # street
    d.rectangle([0, 158, W, H], fill=(16, 22, 36))
    # DEFLATED balloon: big yellow shape sagging over the rooftops,
    # wrinkled and drooping — the parade that never marched
    d.ellipse([330, 30, 660, 128], fill=YEL, outline=(120, 80, 0), width=5)
    # sag: the bottom dips down in the middle
    d.polygon([(360, 96), (480, 158), (600, 96), (660, 96), (660, 128),
               (330, 128), (330, 96)], fill=YEL)
    d.arc([350, 60, 640, 150], 0, 180, fill=(120, 80, 0), width=5)
    # wrinkles
    for wx in (400, 470, 540, 600):
        d.arc([wx - 26, 78, wx + 26, 130], 20, 160, fill=(180, 120, 0), width=4)
    # "100" for the 100th parade, sagging with the balloon
    f_100 = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf", 46)
    d.text((495, 82), "100", fill=(180, 120, 0), font=f_100, anchor="mm")
    # loose strings trailing on the ground
    d.line([480, 158, 440, 172], fill=WHITE, width=3)
    d.line([500, 158, 520, 174], fill=WHITE, width=3)
    # wind streaks across the balloon
    for y in (44, 66, 88):
        d.line([40, y, 190, y - 8], fill=WHITE, width=4)
        d.line([760, y + 10, 920, y + 2], fill=WHITE, width=4)
    return im


# ---------------------------------------------------------------- P3 Cairo fire
def p3_cairo():
    im, d = canvas((12, 14, 30))
    # night sky + glow
    d.ellipse([330, -70, 700, 130], fill=(90, 40, 20))
    d.ellipse([380, -40, 650, 100], fill=(140, 60, 20))
    # ring-road overpass: concrete deck across the frame
    d.rectangle([0, 118, W, 140], fill=(70, 74, 82))
    d.rectangle([0, 140, W, 146], fill=(50, 53, 60))
    for px in (120, 340, 560, 780):
        d.rectangle([px, 146, px + 26, H], fill=(52, 55, 62))
    # road markings
    for x in range(20, W, 70):
        d.rectangle([x, 128, x + 34, 132], fill=YEL)
    # tanker truck on the overpass, jackknifed, burning
    d.rectangle([430, 78, 560, 118], fill=(200, 200, 205))  # tank
    d.ellipse([440, 84, 470, 114], fill=(160, 160, 165))
    d.rectangle([560, 88, 610, 118], fill=RED)  # cab
    d.rectangle([570, 94, 596, 106], fill=SKY)
    for wx in (450, 500, 545, 585):
        d.ellipse([wx, 114, wx + 18, 132], fill=INK)
    # BIG flames over the tanker
    flames = [(430, 78, 66, ORANGE), (480, 78, 88, RED), (530, 78, 74, ORANGE),
              (580, 88, 54, RED), (400, 96, 44, ORANGE)]
    for fx, fy, fh, col in flames:
        d.polygon([(fx - 26, fy), (fx, fy - fh), (fx + 26, fy)], fill=col)
        d.polygon([(fx - 11, fy), (fx, fy - fh + 26), (fx + 11, fy)], fill=YEL)
    # second fire, left: burnt cars
    for cx in (150, 210, 270):
        d.rectangle([cx, 100, cx + 44, 118], fill=(30, 30, 34))
        d.polygon([(cx + 6, 100), (cx + 22, 74), (cx + 38, 100)], fill=ORANGE)
        d.polygon([(cx + 14, 100), (cx + 22, 84), (cx + 30, 100)], fill=YEL)
    # thick smoke
    for cx, cy, r in ((480, 30, 30), (540, 14, 22), (420, 22, 20),
                      (620, 40, 18), (220, 44, 16)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(60, 58, 70))
    # headlights of stopped traffic, right
    for hx in (700, 780, 860, 920):
        d.ellipse([hx, 122, hx + 14, 132], fill=YEL)
        d.rectangle([hx - 26, 118, hx + 40, 124], fill=(40, 40, 46))
    return im


# ---------------------------------------------------------------- P4 Kim / missile
def p4_kim():
    im, d = canvas((10, 16, 40))
    # stars
    for sx, sy, r in ((60, 30, 3), (140, 60, 2), (240, 26, 3), (880, 40, 3),
                      (920, 90, 2), (60, 110, 2), (820, 130, 3)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=WHITE)
    # red star emblem, top right
    star(d, 860, 44, 30, RED)
    d.ellipse([846, 30, 874, 58], fill=YEL)
    star(d, 860, 44, 12, RED)
    # facility silhouette, left (centrifuge hall)
    d.rectangle([40, 96, 300, 158], fill=(24, 34, 58))
    d.rectangle([40, 96, 300, 108], fill=(36, 50, 82))
    for wx in range(60, 290, 34):
        d.rectangle([wx, 118, wx + 16, 132], fill=YEL)
    # centrifuge rings, centre-left
    for cx, cy, r in ((180, 60, 34), (240, 44, 22)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=MINT, width=5)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=MINT)
    # missile on launcher, diagonal, centre-right — the dominant shape
    d.polygon([(430, 150), (700, 30), (740, 52), (480, 162)], fill=(210, 214, 220))
    d.polygon([(700, 30), (760, 8), (740, 52)], fill=RED)
    d.rectangle([452, 138, 500, 162], fill=RED)
    d.rectangle([560, 96, 600, 130], fill=(150, 154, 160))
    d.ellipse([640, 62, 668, 90], fill=SKY, outline=NAVY2, width=3)
    # launcher truck
    d.polygon([(400, 158), (560, 158), (540, 172), (420, 172)], fill=(40, 48, 66))
    for wx in (420, 470, 520):
        d.ellipse([wx, 162, wx + 20, 176], fill=INK)
    # launch smoke + flame at the tail
    d.polygon([(410, 158), (380, 176), (440, 172)], fill=YEL)
    d.polygon([(420, 160), (396, 176), (432, 170)], fill=ORANGE)
    for cx, cy, r in ((360, 150, 18), (330, 132, 14), (300, 148, 12)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SMOKE)
    # ground line
    d.rectangle([0, 168, W, H], fill=(8, 12, 28))
    return im


SCENES = {
    "p1": p1_tariff,
    "p2": p2_storm,
    "p3": p3_cairo,
    "p4": p4_kim,
}


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, fn in SCENES.items():
        path = os.path.join(OUT, f"{key}.png")
        fn().save(path)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
