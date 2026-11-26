#!/usr/bin/env python3
"""
Map panel for News-26 — numbered world map, Robinson projection.

Source data: Natural Earth 110m land, GeoJSON (same file News-25 used,
stored in data/ne_110m_land.geojson, NOT committed to the entry repo).
Projection: ESRI:54030 (Robinson), cropped to lat -42..78 so the panel
fits the 600x160 slot beside STILL TO COME. Pins are numbered red discs;
shared locations carry a combined label (1.20.34.35, 7.13, 9.10.15,
18.19). Crowded pins (Europe, US East) get leader-line offsets.
Stories 14 (UCL, Europe-wide) and 21 (global) have no single pin; the
legend on the page says so.

Run:  ~/workspace/makefun/news-image-20261125/venv-map/bin/python map_panel.py [out.png]
"""
import sys

import geopandas as gpd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

LAND = "data/ne_110m_land.geojson"
ROBINSON = "ESRI:54030"

# (label, lat, lon, dx_pt, dy_pt) — dx/dy move the number chip off the dot
# when pins crowd each other; (0, 0) means the number sits on the dot.
PINS = [
    ("2", 40.96, 100.30, 0, 0),          # Jiuquan
    ("31", 25.03, 121.56, 0, 0),         # Taipei
    ("16", 35.68, 139.69, 0, 0),         # Tokyo
    ("6", -39.85, 147.98, 0, 0),         # Flinders Island
    ("4", 24.45, 54.38, 0, 0),           # Abu Dhabi
    ("5", 24.71, 46.68, 0, 0),           # Riyadh
    ("23", 30.04, 31.24, 0, 0),          # Cairo
    ("30", 15.50, 32.56, 0, 0),          # Khartoum
    ("22", 0.35, 37.58, 0, 0),           # Isiolo, Kenya
    ("27", 3.90, 30.60, 0, 0),           # Morobo, South Sudan
    ("26", 2.05, 45.32, 0, 0),           # Mogadishu
    ("24", -4.32, 15.31, 0, 0),          # Kinshasa (DRC Ebola plan)
    ("29", 9.06, 7.49, 0, 0),            # Abuja (ECOWAS)
    ("28", 5.60, -0.19, 0, 0),           # Accra
    ("25", -25.75, 28.19, 0, 0),         # Pretoria
    ("33", -51.70, -57.85, 0, 0),        # Falkland Islands
    ("3", 10.39, -75.51, 0, 0),          # Cartagena
    ("8", 30.51, -97.68, 0, 0),          # Round Rock, Texas (Dell)
    ("11", 26.71, -80.04, 16, -14),      # Palm Beach
    ("1.20.34.35", 38.91, -77.04, 22, -18),  # Washington (1, 20, 34, 35)
    ("7.13", 40.71, -74.01, 20, 14),     # New York (markets + Macy's)
    ("32", 40.42, -3.70, -18, -16),      # Madrid
    ("17", 48.86, 2.35, -26, -4),        # Paris
    ("9.10.15", 50.85, 4.35, -6, 18),    # Brussels (Quantum + Balkans + EU summit)
    ("18.19", 51.50, -0.12, 22, 10),     # London (RMT + migration)
    ("12", 46.20, 6.14, 18, -14),        # Geneva
]


def render(pins, out_path, width_px=600, height_px=152):
    world = gpd.read_file(LAND)
    world = world.to_crs(ROBINSON)
    fig = plt.figure(figsize=(width_px / 100, height_px / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    world.plot(ax=ax, color="#DDE1E4", edgecolor="#FFFFFF", linewidth=0.4)
    ax.set_xlim(-1.72e7, 1.72e7)
    ax.set_ylim(-5.0e6, 8.8e6)
    ax.set_aspect("equal")
    pts = gpd.GeoDataFrame(
        geometry=gpd.points_from_xy([p[2] for p in pins], [p[1] for p in pins]),
        crs="EPSG:4326",
    ).to_crs(ROBINSON)
    for (label, _lat, _lon, dx, dy), geom in zip(pins, pts.geometry):
        x, y = geom.x, geom.y
        # On-dot labels must fit INSIDE the disc: 1 char -> r 400 km,
        # 2 chars -> r 500 km. Longer labels always use offset chips.
        radius = 500000 if len(label) == 2 else 400000
        ax.add_patch(Circle((x, y), radius, facecolor="#DC2626",
                            edgecolor="#FFFFFF", linewidth=1.0, zorder=5))
        if dx == 0 and dy == 0:
            ax.text(x, y, label, ha="center", va="center", fontsize=6,
                    color="#FFFFFF", fontweight="bold", zorder=6)
        else:
            ax.annotate(label, xy=(x, y), xytext=(dx, dy),
                        textcoords="offset points", ha="center", va="center",
                        fontsize=6.5, color="#FFFFFF", fontweight="bold",
                        bbox=dict(boxstyle="round,pad=0.22,rounding_size=1.2",
                                  facecolor="#DC2626", edgecolor="#FFFFFF",
                                  linewidth=0.8),
                        arrowprops=dict(arrowstyle="-", color="#DC2626",
                                        linewidth=0.8, shrinkA=2, shrinkB=1),
                        zorder=6)
    fig.savefig(out_path, dpi=100)
    plt.close(fig)
    print(f"wrote {out_path} ({width_px}x{height_px}) from {len(pins)} pins")


if __name__ == "__main__":
    render(PINS, sys.argv[1] if len(sys.argv) > 1 else "map_panel.png")
