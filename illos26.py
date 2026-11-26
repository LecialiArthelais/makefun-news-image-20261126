#!/usr/bin/env python3
"""
News-26 flat-vector illustrations, drawn with Pillow (build time only).

Style: flat fills, no gradients, no shadows. Every scene is a wide
strip, 960x240, composed centre-safe (the middle 75% holds the subject;
build_page.py centre-crops the sides for the hero/medium slots).

Palette: navy / indigo / lavender / yellow / coral / mint / red accent.
Run:  python3 illos26.py   # writes illos26/*.png
"""
import os

from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "illos26")

NAVY = (1, 27, 92)
IND = (106, 108, 235)
LAV = (158, 145, 225)
PLAV = (205, 198, 239)
PLAV2 = (228, 224, 247)
YEL = (254, 198, 0)
CORAL = (255, 127, 145)
MINT = (147, 215, 213)
RED = (220, 38, 38)
ACCENT = (220, 38, 38)
INK = (17, 24, 39)
WHITE = (255, 255, 255)
SKY = (220, 233, 245)
CREAM = (244, 239, 230)
TAPE = (255, 229, 138)
STEEL = (143, 168, 191)
GREEN = (46, 158, 91)
ORANGE = (255, 138, 0)
DARK = (16, 23, 54)


def canvas(bg):
    im = Image.new("RGB", (960, 240), bg)
    return im, ImageDraw.Draw(im)


def stars(d, n, seed=7, fill=WHITE, ymax=140):
    x, y = 13, 11
    for i in range(n):
        x = (x * 37 + 91) % 940 + 10
        y = (y * 53 + 29) % ymax + 8
        r = 2 + (i % 3)
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


# ---------------------------------------------------------------- H1 US data
def h1_usdata():
    im, d = canvas(CREAM)
    # rising bars
    bars = [(240, 156, 68, MINT), (336, 124, 96, LAV), (432, 88, 132, YEL),
            (528, 52, 168, CORAL), (624, 16, 204, RED)]
    for x, y, h, col in bars:
        d.rectangle([x, y, x + 68, y + h], fill=col)
        d.line([x + 12, y + h - 12, x + 56, y + h - 12], fill=WHITE, width=3)
    # arrow up
    d.line([256, 132, 644, 20], fill=NAVY, width=8)
    d.polygon([(644, 8), (700, 20), (648, 40)], fill=NAVY)
    # thermometer, left
    d.rectangle([116, 40, 148, 170], fill=WHITE, outline=NAVY, width=4)
    d.rectangle([124, 96, 140, 162], fill=RED)
    d.ellipse([100, 158, 164, 222], fill=RED, outline=NAVY, width=4)
    d.ellipse([116, 174, 148, 206], fill=WHITE)
    # coins, right
    d.ellipse([760, 150, 824, 214], fill=YEL, outline=NAVY, width=3)
    d.ellipse([772, 162, 812, 202], outline=NAVY, width=3)
    d.ellipse([836, 168, 888, 220], fill=YEL, outline=NAVY, width=3)
    return im


# ---------------------------------------------------------------- H2 Shenzhou
def h2_shenzhou():
    im, d = canvas(NAVY)
    stars(d, 26)
    # earth arc, bottom
    d.ellipse([290, 300, 670, 560], fill=IND)
    d.arc([290, 300, 670, 560], 180, 360, fill=MINT, width=6)
    d.ellipse([380, 330, 470, 380], fill=MINT)
    d.ellipse([520, 350, 580, 395], fill=MINT)
    # Tiangong station, top right
    d.rectangle([700, 44, 836, 64], fill=WHITE)
    d.rectangle([656, 52, 700, 58], fill=IND)
    d.rectangle([836, 52, 880, 58], fill=IND)
    d.rectangle([756, 28, 780, 80], fill=LAV)
    d.ellipse([762, 50, 774, 62], fill=YEL)
    # rocket, centre-left, diagonal
    d.polygon([(336, 192), (392, 80), (448, 192)], fill=WHITE)
    d.polygon([(392, 80), (420, 132), (392, 124)], fill=CORAL)
    d.rectangle([352, 124, 432, 184], fill=WHITE)
    d.rectangle([368, 140, 416, 164], fill=IND)
    d.ellipse([382, 104, 402, 124], fill=SKY)
    d.polygon([(352, 184), (324, 216), (352, 208)], fill=CORAL)
    d.polygon([(432, 184), (460, 216), (432, 208)], fill=CORAL)
    # flame
    d.polygon([(368, 192), (392, 236), (416, 192)], fill=YEL)
    d.polygon([(380, 192), (392, 224), (404, 192)], fill=ORANGE)
    # smoke
    for cx, cy, r in ((300, 216, 20), (480, 220, 24), (240, 224, 16)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PLAV2)
    return im


# ---------------------------------------------------------------- H3 Cartagena
def h3_cartagena():
    im, d = canvas((247, 232, 216))
    # dawn sky band + sun
    d.rectangle([0, 0, 960, 120], fill=(250, 204, 120))
    d.ellipse([760, 20, 840, 100], fill=YEL)
    # supermarket block (yellow Exito facade)
    d.rectangle([240, 90, 720, 210], fill=(250, 200, 40))
    d.rectangle([240, 90, 720, 118], fill=NAVY)
    d.rectangle([280, 130, 420, 210], fill=SKY)  # glass doors
    d.line([350, 130, 350, 210], fill=NAVY, width=4)
    d.rectangle([460, 140, 680, 170], fill=WHITE)  # sign band
    d.rectangle([480, 148, 660, 162], fill=RED)
    # awning stripes
    for i, x in enumerate(range(240, 720, 60)):
        d.rectangle([x, 118, x + 30, 132], fill=RED if i % 2 == 0 else WHITE)
    # soldiers (dark figures) + freed hostages (light figures), foreground
    for x in (120, 170, 790, 840):
        d.ellipse([x, 150, x + 26, 176], fill=NAVY)  # head
        d.rectangle([x + 2, 176, x + 24, 226], fill=NAVY)  # body
    for x in (300, 360, 560, 620):
        d.ellipse([x, 168, x + 24, 192], fill=(253, 200, 160))
        d.rectangle([x + 2, 192, x + 22, 232], fill=WHITE)
    return im


# ---------------------------------------------------------------- M4 Abu Dhabi
def m4_abudhabi():
    im, d = canvas(DARK)
    stars(d, 18)
    # table, centre
    d.polygon([(300, 170), (660, 170), (720, 230), (240, 230)], fill=(120, 72, 40))
    d.rectangle([330, 150, 630, 172], fill=(150, 96, 52))
    # flags on table: US, Russia, Ukraine (simplified)
    for x, c1, c2, c3 in ((360, RED, WHITE, NAVY), (460, WHITE, NAVY, RED),
                          (560, SKY, YEL, SKY)):
        d.rectangle([x, 96, x + 56, 150], fill=c1)
        d.rectangle([x, 114, x + 56, 132], fill=c2)
        d.rectangle([x, 132, x + 56, 150], fill=c3)
        d.line([x + 28, 96, x + 28, 150], fill=INK, width=2)
    # empty chair, right
    d.rectangle([760, 120, 800, 170], fill=(90, 60, 30))
    d.rectangle([752, 170, 808, 182], fill=(90, 60, 30))
    d.rectangle([760, 182, 768, 220], fill=(90, 60, 30))
    d.rectangle([792, 182, 800, 220], fill=(90, 60, 30))
    # drones in night sky
    for cx, cy in ((140, 50), (220, 80), (860, 40)):
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=INK)
        d.line([cx - 24, cy, cx + 24, cy], fill=INK, width=4)
        d.ellipse([cx - 28, cy - 4, cx - 20, cy + 4], fill=CORAL)
        d.ellipse([cx + 20, cy - 4, cx + 28, cy + 4], fill=CORAL)
    return im


# ---------------------------------------------------------------- M5 Hodeidah
def m5_hodeidah():
    im, d = canvas((16, 23, 54))
    stars(d, 14)
    # sea
    d.rectangle([0, 150, 960, 240], fill=IND)
    d.arc([60, 168, 300, 200], 200, 340, fill=WHITE, width=3)
    d.arc([420, 190, 660, 222], 200, 340, fill=WHITE, width=3)
    # port cranes + containers
    d.line([180, 60, 180, 150], fill=YEL, width=8)
    d.line([180, 60, 300, 100], fill=YEL, width=6)
    d.line([300, 100, 300, 150], fill=YEL, width=4)
    for x, col in ((340, CORAL), (410, YEL), (480, MINT)):
        d.rectangle([x, 120, x + 60, 150], fill=col)
    # tower (PIF) with damaged top, right
    d.polygon([(640, 150), (656, 20), (704, 20), (720, 150)], fill=IND)
    d.polygon([(656, 20), (680, 4), (704, 20)], fill=LAV)
    for wy in (44, 64, 84, 104, 124):
        d.rectangle([664, wy, 696, wy + 10], fill=YEL)
    # smoke plume from tower
    for cx, cy, r in ((730, 40, 22), (760, 26, 16), (786, 48, 13)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PLAV)
    # ship
    d.rectangle([560, 168, 760, 196], fill=CORAL)
    d.rectangle([700, 146, 740, 168], fill=WHITE)
    return im


# ---------------------------------------------------------------- M6 Flinders
def m6_flinders():
    im, d = canvas((247, 232, 216))
    # sun
    d.ellipse([800, 24, 872, 96], fill=YEL)
    # coast silhouette
    d.polygon([(0, 240), (0, 192), (180, 176), (360, 196), (520, 180),
               (680, 200), (960, 184), (960, 240)], fill=(46, 91, 62))
    # flames
    for fx, fh, col in ((240, 104, ORANGE), (300, 132, RED), (370, 92, ORANGE),
                        (440, 120, RED), (510, 88, ORANGE), (580, 112, RED)):
        d.polygon([(fx - 28, 216), (fx, 216 - fh), (fx + 28, 216)], fill=col)
        d.polygon([(fx - 12, 216), (fx, 216 - fh + 32), (fx + 12, 216)], fill=YEL)
    # smoke
    for cx, cy, r in ((360, 60, 24), (410, 44, 18), (470, 64, 20)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PLAV)
    # police boat, right
    d.polygon([(680, 196), (860, 196), (820, 226), (700, 226)], fill=NAVY)
    d.rectangle([740, 168, 800, 196], fill=WHITE)
    d.ellipse([760, 176, 780, 196], fill=SKY)
    # wombat + person dots on boat
    d.ellipse([700, 176, 724, 196], fill=(120, 90, 60))
    return im


# ---------------------------------------------------------------- M7 markets
def m7_markets():
    im, d = canvas(CREAM)
    # grid
    for gy in (60, 120, 180):
        d.line([104, gy, 840, gy], fill=PLAV, width=2)
    # chart: rise then plunge
    d.line([120, 192, 240, 184, 360, 176, 440, 60], fill=GREEN, width=7)
    d.line([440, 60, 520, 88, 600, 160, 680, 208, 800, 220], fill=RED, width=7)
    d.ellipse([430, 50, 450, 70], fill=GREEN)
    d.ellipse([790, 210, 810, 230], fill=RED)
    # big red down arrow
    d.polygon([(700, 24), (760, 24), (760, 60), (800, 60), (730, 116),
               (660, 60), (700, 60)], fill=RED)
    # turkey (Thanksgiving) watching the screen, left
    d.ellipse([140, 120, 220, 200], fill=(150, 96, 52))
    d.ellipse([168, 96, 208, 136], fill=(150, 96, 52))
    d.polygon([(188, 108), (204, 116), (188, 122)], fill=YEL)
    d.ellipse([176, 106, 184, 114], fill=WHITE)
    d.ellipse([192, 106, 200, 114], fill=WHITE)
    return im


# ---------------------------------------------------------------- M8 Dell
def m8_dell():
    im, d = canvas((237, 231, 218))
    # server stack, left-centre
    for i, y in enumerate((40, 88, 136)):
        d.rectangle([300, y, 560, y + 40], fill=NAVY if i % 2 == 0 else (36, 53, 110))
        for lx in (320, 360, 400):
            d.rectangle([lx, y + 14, lx + 24, y + 26], fill=MINT if i != 1 else YEL)
        d.ellipse([520, y + 12, 544, y + 28], fill=GREEN if i != 1 else RED)
    # falling line over the stack
    d.line([280, 60, 380, 110, 480, 150, 600, 200], fill=RED, width=7)
    d.polygon([(600, 188), (640, 204), (596, 220)], fill=RED)
    # dollar coin, right
    d.ellipse([700, 120, 820, 240], fill=YEL, outline=NAVY, width=4)
    d.rectangle([748, 140, 772, 220], fill=NAVY)
    d.rectangle([712, 172, 808, 188], fill=NAVY)
    # small chip, left
    d.rectangle([120, 120, 220, 220], fill=NAVY)
    d.rectangle([150, 150, 190, 190], fill=IND)
    d.ellipse([162, 162, 178, 178], fill=YEL)
    return im


# ---------------------------------------------------------------- M9 Quantum
def m9_quantum():
    im, d = canvas(SKY)
    # Berlaymont building, left
    d.rectangle([120, 80, 340, 210], fill=WHITE, outline=NAVY, width=3)
    for row in range(4):
        for col in range(5):
            x = 140 + col * 40
            y = 96 + row * 28
            d.rectangle([x, y, x + 26, y + 16], fill=IND if (row + col) % 2 else LAV)
    d.rectangle([120, 80, 340, 96], fill=NAVY)
    # atom, centre-right
    cx, cy = 620, 120
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=RED)
    for rx, ry, ang in ((110, 40, 0), (110, 40, 60), (110, 40, 120)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=NAVY, width=4)
    for ex, ey in ((cx + 110, cy), (cx - 55, cy + 35), (cx - 55, cy - 35)):
        d.ellipse([ex - 12, ey - 12, ex + 12, ey + 12], fill=YEL, outline=NAVY, width=3)
    # euro coin
    d.ellipse([820, 140, 920, 240], fill=YEL, outline=NAVY, width=4)
    d.rectangle([856, 172, 884, 208], fill=NAVY)
    d.rectangle([848, 180, 892, 190], fill=NAVY)
    return im


# ---------------------------------------------------------------- M10 Balkans
def m10_balkans():
    im, d = canvas((234, 231, 247))
    # round table, centre
    d.ellipse([280, 130, 680, 210], fill=(150, 96, 52))
    d.ellipse([310, 140, 650, 200], fill=(180, 120, 66))
    # flags around the table (small pennants)
    for x, col in ((320, NAVY), (400, RED), (480, IND), (560, GREEN), (620, YEL)):
        d.polygon([(x, 130), (x + 34, 130), (x + 17, 106)], fill=col)
    # empty chair with Serbia label, right
    d.rectangle([760, 110, 800, 160], fill=(90, 60, 30))
    d.rectangle([752, 160, 808, 172], fill=(90, 60, 30))
    d.rectangle([760, 172, 768, 210], fill=(90, 60, 30))
    d.rectangle([792, 172, 800, 210], fill=(90, 60, 30))
    # Montenegro flag (red field, gold emblem) on a pole, left
    d.rectangle([120, 40, 128, 210], fill=NAVY)
    d.rectangle([128, 40, 248, 104], fill=RED)
    d.ellipse([168, 56, 208, 96], fill=YEL)
    d.rectangle([180, 66, 196, 86], fill=RED)
    # EU stars ring, top right
    for i in range(8):
        import math
        a = math.radians(i * 45)
        sx = 850 + 34 * math.cos(a)
        sy = 60 + 34 * math.sin(a)
        d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=YEL)
    return im


# ---------------------------------------------------------------- M11 Trump-Rutte
def m11_trumprutte():
    im, d = canvas((220, 233, 245))
    # Mar-a-Lago facade: two closed doors
    d.rectangle([120, 40, 840, 210], fill=(240, 220, 190))
    d.rectangle([120, 40, 840, 64], fill=NAVY)
    for x in (200, 600):
        d.rectangle([x, 80, x + 140, 210], fill=(120, 72, 40))
        d.rectangle([x + 10, 90, x + 60, 140], fill=(90, 54, 28))
        d.rectangle([x + 80, 90, x + 130, 140], fill=(90, 54, 28))
        d.rectangle([x + 10, 150, x + 60, 200], fill=(90, 54, 28))
        d.rectangle([x + 80, 150, x + 130, 200], fill=(90, 54, 28))
        d.ellipse([x + 62, 142, x + 74, 154], fill=YEL)
    # flags above doors: US + NATO
    d.rectangle([240, 8, 300, 36], fill=RED)
    d.rectangle([240, 17, 300, 27], fill=WHITE)
    d.rectangle([660, 8, 720, 36], fill=NAVY)
    for i in range(5):
        import math
        a = math.radians(i * 72 - 90)
        sx = 690 + 10 * math.cos(a)
        sy = 22 + 10 * math.sin(a)
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=YEL)
    # "no cameras" sign: crossed camera
    d.rectangle([440, 96, 520, 150], fill=WHITE, outline=NAVY, width=4)
    d.rectangle([458, 112, 492, 138], fill=NAVY)
    d.line([448, 104, 512, 146], fill=RED, width=6)
    return im


# ---------------------------------------------------------------- M12 chess
def m12_chess():
    im, d = canvas((237, 231, 218))
    # board, left-centre
    x0, y0, s = 240, 20, 52
    for r in range(4):
        for c in range(4):
            col = WHITE if (r + c) % 2 == 0 else NAVY
            d.rectangle([x0 + c * s, y0 + r * s, x0 + (c + 1) * s, y0 + (r + 1) * s],
                        fill=col)
    d.rectangle([x0, y0, x0 + 4 * s, y0 + 4 * s], outline=INK, width=4)
    # pieces: white pawn + black knight silhouettes
    d.ellipse([x0 + 26, y0 + 30, x0 + 78, y0 + 82], fill=WHITE, outline=INK, width=3)
    d.ellipse([x0 + 40, y0 + 8, x0 + 64, y0 + 32], fill=WHITE, outline=INK, width=3)
    d.polygon([(x0 + 150, y0 + 80), (x0 + 150, y0 + 20), (x0 + 185, y0 + 40),
               (x0 + 205, y0 + 28), (x0 + 195, y0 + 80)], fill=INK)
    # clock, right
    d.ellipse([620, 60, 780, 220], fill=WHITE, outline=NAVY, width=5)
    d.ellipse([690, 130, 710, 150], fill=NAVY)
    d.line([700, 140, 700, 84], fill=NAVY, width=6)
    d.line([700, 140, 744, 156], fill=RED, width=6)
    for hx in (700, 700, 624, 776):
        pass
    d.rectangle([640, 220, 760, 232], fill=NAVY)
    # "1-1" score chips
    d.rectangle([820, 90, 900, 130], fill=NAVY)
    d.rectangle([820, 140, 900, 180], fill=WHITE, outline=NAVY, width=3)
    return im


# ---------------------------------------------------------------- M13 Macy's
def m13_macys():
    im, d = canvas(SKY)
    # skyline, bottom
    for bx, bw, bh in ((60, 70, 60), (150, 60, 90), (230, 80, 50), (700, 70, 80),
                       (790, 60, 60), (870, 70, 100)):
        d.rectangle([bx, 210 - bh, bx + bw, 210], fill=NAVY)
        d.rectangle([bx + 10, 210 - bh + 10, bx + 20, 210 - bh + 20], fill=YEL)
    # street
    d.rectangle([0, 210, 960, 240], fill=(90, 90, 90))
    d.line([0, 225, 960, 225], fill=YEL, width=4)
    # big balloon (round character) + small balloon
    d.ellipse([360, 20, 600, 190], fill=YEL, outline=NAVY, width=4)
    d.ellipse([420, 60, 452, 92], fill=WHITE)
    d.ellipse([508, 60, 540, 92], fill=WHITE)
    d.ellipse([434, 72, 444, 82], fill=INK)
    d.ellipse([522, 72, 532, 82], fill=INK)
    d.arc([440, 110, 520, 160], 0, 180, fill=INK, width=5)
    d.ellipse([820, 60, 900, 140], fill=CORAL, outline=NAVY, width=3)
    # confetti
    for cx, cy, col in ((120, 40, RED), (200, 90, YEL), (280, 30, MINT),
                        (660, 50, CORAL), (740, 120, YEL), (120, 140, IND),
                        (880, 180, RED), (60, 100, YEL)):
        d.rectangle([cx, cy, cx + 14, cy + 6], fill=col)
    return im


SCENES = {
    "h1": h1_usdata,
    "h2": h2_shenzhou,
    "h3": h3_cartagena,
    "m4": m4_abudhabi,
    "m5": m5_hodeidah,
    "m6": m6_flinders,
    "m7": m7_markets,
    "m8": m8_dell,
    "m9": m9_quantum,
    "m10": m10_balkans,
    "m11": m11_trumprutte,
    "m12": m12_chess,
    "m13": m13_macys,
}


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, fn in SCENES.items():
        path = os.path.join(OUT, f"{key}.png")
        fn().save(path)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
