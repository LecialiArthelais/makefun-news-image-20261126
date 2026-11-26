#!/usr/bin/env python3
"""Build News-26 front page (1024x1024, <=1 MiB) from the refreshed spec.

Layout: eyebrow -> masthead -> sub-headline -> region bar -> UTC timeline
-> THE DAY IN NUMBERS (8) -> 3 hero cards -> 10 medium cards (5x2)
-> world map + STILL TO COME panel -> DATE CHECK (full width)
-> briefs 14-35 (4 cols x 6 rows) -> footer with HOW SURE legend.

All facts below were verified at build time, Thu 26 Nov 2026 ~08:30 UTC
(see the refresh log in the build report). Key refreshes vs the spec:
- Markets: Wednesday CLOSE numbers (Dow 50,182.95 +0.33%; S&P -0.25%;
  Nasdaq -0.62%; Nvidia -3.91% to $149.30) replace the intraday figures.
- Beige Book: actual summary (8 of 12 districts grow, 4 flat).
- EU-Balkans: Brussels Declaration adopted; Serbia alone did not align;
  Montenegro accession-treaty work begun; EUR 338m unlock coming.
- Trump-Rutte: joint statement — Russia must not expand the war.
- UCL Wednesday: full results (Barca 4-1, Liverpool 3-0, PSG 2-2 Roma,
  Sporting 2-2 Man Utd, Lille 2-1 Bayern, Inter 2-0, Atletico 2-0,
  Shakhtar 0-1 Fenerbahce, Slavia 0-1 Villarreal).
- Abu Dhabi: no breakthrough; overnight 112 Russian drones (ISW), power
  out in five regions — the spec's "160+" was wrong, fixed here.
- Dell Wednesday: closed $297.06, +0.60% (recovered from -7% premarket).
- Flinders: fire grew to 14,603 ha (>10% of the island), 6+ properties
  damaged/destroyed, Killiecrankie "too late to leave" again (26 Nov).
- Ramaphosa: court set aside the Phala Phala report on Wed 25 Nov.
- Three spec briefs FAILED the 36-hour re-check (event dates 23 Nov /
  17 Nov) and were replaced with verified 25-26 Nov stories:
  B23 DRC cobalt (announced 23 Nov) -> Cairo fuel-tanker fire, 31 dead
  (25 Nov); B24 Zambia treason (23 Nov) -> DRC Ebola plan $1.576bn
  (25 Nov); B30 Sudan drone report (17 Nov) -> Sudan rejects Ethiopia
  talks offer (26 Nov). Africa stays at 9 stories; total stays 35.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MX = 24                       # side margin
CW = W - 2 * MX               # 976 content width
PAPER = (255, 255, 255)
INK = (17, 24, 39)
MUTED = (107, 114, 128)
ACCENT = (220, 38, 38)
RULE = (209, 213, 219)
DARK = (17, 24, 39)
AMBER = (245, 158, 11)

FDIR = "/usr/share/fonts/truetype/dejavu"
LDIR = "/usr/share/fonts/truetype/liberation"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: ImageFont.truetype(os.path.join(LDIR, "LiberationSerif-Italic.ttf"), s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
MONO = lambda s: font("DejaVuSansMono.ttf", s)
LIB_B = lambda s: ImageFont.truetype(os.path.join(LDIR, "LiberationSans-Bold.ttf"), s)
LIB = lambda s: ImageFont.truetype(os.path.join(LDIR, "LiberationSans-Regular.ttf"), s)
MONO_B = lambda s: font("DejaVuSansMono-Bold.ttf", s)

HERE = os.path.dirname(os.path.abspath(__file__))

REGIONS = [
    ("EAST ASIA", 3, (29, 78, 216)),
    ("OCEANIA", 1, (14, 116, 144)),
    ("EUROPE", 9, (79, 70, 229)),
    ("AMERICAS", 9, (180, 83, 9)),
    ("MIDDLE EAST", 2, (220, 38, 38)),
    ("AFRICA", 9, (21, 128, 61)),
    ("WORLD", 2, (71, 85, 105)),
]
REGION_COLOR = {r[0]: r[2] for r in REGIONS}

NUMBERS = [
    ("3.3%", "Core PCE, Oct YoY"),
    ("4.3%", "US GDP Q3, annual"),
    ("189K", "US jobless claims"),
    ("701K", "New-home sales, Oct"),
    ("$132.3B", "Dell AI backlog"),
    ("20", "Hostages freed"),
    ("1–1", "Gukesh–Sindarov"),
    ("14,603 ha", "Flinders fire area"),
]

TIMELINE_LINES = [
    "00:18 Shenzhou lifts off  ·  03:56 docks  ·  ~06:30 GMT Cartagena rescue  ·  "
    "13:30 US data: PCE 3.3%, GDP 4.3%  ·  15:00 CET Gukesh draw",
    "19:15 CET Balkans deal  ·  19:00 ET Trump–Rutte statement  ·  21:00 CET UCL results  ·  "
    "overnight 112 drones hit Ukraine grid",
]

STILL_TO_COME = [
    ("08:30 ET", "100th Macy's Parade steps off in New York", "SCHEDULED"),
    ("12:00", "First RMT Tube strike begins (1 of 8)", "SCHEDULED"),
    ("15:00 CET", "Gukesh–Sindarov Game 3, Sindarov White", "SCHEDULED"),
    ("Today", "Depardieu–Arnould ruling, Paris appeals court", "DUE"),
    ("Today", "EU leaders' summit, day 1 — budget & Ukraine", "ONGOING"),
    ("23:30 UTC", "Tokyo CPI — first Nov inflation read for BOJ", "FORECAST"),
]

# ---------------------------------------------------------------- stories
# tag: CONFIRMED / OFFICIAL / REPORTED / CLAIMED / SCHEDULED / FORECAST
HEROES = [
    dict(n=1, region="AMERICAS", place="WASHINGTON", date="WED 25 NOV", illo="h1",
         head="America runs hot: inflation 3.3%, growth 4.3%",
         body=("Core PCE hit 3.3% YoY, GDP was revised up to 4.3% and jobless "
               "claims fell to 189,000, a day before Thanksgiving. A December "
               "rate hike is now ~97% priced in."),
         src="BEA · DOL · Census", tag="CONFIRMED"),
    dict(n=2, region="EAST ASIA", place="JIUQUAN", date="TUE 25 NOV", illo="h2",
         head="First foreign astronaut boards China's space station",
         body=("Shenzhou-24 launched 00:18:52 UTC, docked 03:56 UTC. Pakistan's "
               "Muhammad Zeeshan Ali, 40, is the first Pakistani in orbit — and "
               "the first foreign visitor to Tiangong."),
         src="Xinhua · CMSA", tag="CONFIRMED"),
    dict(n=3, region="AMERICAS", place="CARTAGENA", date="WED 25 NOV", illo="h3",
         head="All hostages freed as troops storm Cartagena store",
         body=("A 17-hour siege ended at ~01:30 local time: troops stormed the "
               "Exito store and freed the last ~20 hostages. One gunman killed, "
               "four held; no hostage died."),
         src="Reuters · CBS-AFP", tag="CONFIRMED"),
]

MEDIUMS = [
    dict(n=4, region="MIDDLE EAST", place="ABU DHABI", date="24–25 NOV", illo="m4",
         head="Abu Dhabi talks end without a breakthrough",
         body=("Ukraine–Russia talks ended with no deal. Overnight, "
               "112 drones hit the power grid."),
         src="Nexus Europa · ISW", tag="REPORTED"),
    dict(n=5, region="MIDDLE EAST", place="HODEIDAH", date="24–25 NOV", illo="m5",
         head="After the Riyadh tower hit, coalition strikes Hodeidah",
         body=("Saudi-led jets hit Hodeidah after the Riyadh tower attack "
               "wounded 11."),
         src="Saudi coalition · EASA", tag="REPORTED"),
    dict(n=6, region="OCEANIA", place="FLINDERS ISLAND", date="THU 26 NOV", illo="m6",
         head="Flinders fire grows to 14,600 ha; six homes hit",
         body=("14,603 ha now — over 10% of the island. Six homes hit; "
               "Killiecrankie: too late to leave."),
         src="Tasmania Fire Service · ABC", tag="OFFICIAL"),
    dict(n=7, region="AMERICAS", place="NEW YORK", date="WED 25 NOV", illo="m7",
         head="Dow erases a 1,100-point plunge to close higher",
         body=("Stocks plunged, then recovered. Dow +0.33% to 50,182.95; "
               "Nasdaq −0.62%; Nvidia −3.9%."),
         src="Reuters · AP", tag="CONFIRMED"),
    dict(n=8, region="AMERICAS", place="ROUND ROCK", date="24–25 NOV", illo="m8",
         head="Dell doubles sales — shares end a wild day flat",
         body=("Revenue $54.9bn (+103%), EPS $9.45, backlog $132.3bn. Shares "
               "fell 11.8%, then closed +0.6%."),
         src="Dell · Zacks", tag="CONFIRMED"),
    dict(n=9, region="EUROPE", place="BRUSSELS", date="TUE 25 NOV", illo="m9",
         head="EU unveils Quantum Act — and a €50bn tech fund",
         body=("A Quantum Act plus a €50bn tech fund aiming to mobilise "
               "€400–500bn, to close Europe's AI gap."),
         src="European Commission", tag="CONFIRMED"),
    dict(n=10, region="EUROPE", place="BRUSSELS", date="TUE 25 NOV", illo="m10",
         head="Balkans: Montenegro nears EU; Serbia balks",
         body=("Declaration adopted; Serbia did not align. Treaty work began; "
               "25 of 33 chapters closed."),
         src="European Council · EC", tag="CONFIRMED"),
    dict(n=11, region="AMERICAS", place="PALM BEACH", date="WED 25 NOV", illo="m11",
         head="Trump and Rutte warn Russia: don't widen the war",
         body=("Joint warning after Mar-a-Lago talks: Russia must not expand "
               "the war. No new measures."),
         src="White House · Reuters", tag="CONFIRMED"),
    dict(n=12, region="EUROPE", place="GENEVA", date="WED 25 NOV", illo="m12",
         head="Gukesh–Sindarov Game 2: a 20-move draw, 1–1",
         body=("Gukesh's London met Sindarov's 15...f5. Short on time, Gukesh "
               "repeated moves for a draw."),
         src="FIDE · Chess.com", tag="CONFIRMED"),
    dict(n=13, region="AMERICAS", place="NEW YORK", date="THU 26 NOV", illo="m13",
         head="100th Macy's Thanksgiving Day Parade steps off",
         body=("2.5 miles from 08:30 ET, a record 100 inflatables, 11,000+ "
               "marchers. First held in 1924."),
         src="Macy's Inc. · NBC", tag="SCHEDULED"),
]

BRIEFS = [
    (14, "EUROPE", "UCL Wed: Barça 4-1, Liverpool 3-0", "PSG 2-2 Roma; Bayern beaten 2-1 at Lille."),
    (15, "BRUSSELS", "EU leaders meet on budget & Ukraine", "Costa's €1.58tn compromise; €45bn Ukraine loan."),
    (16, "TOKYO", "Tokyo CPI due tonight, 23:30 UTC", "Forecast: +3.0% YoY; core +2.9%. Not yet out."),
    (17, "PARIS", "Depardieu rape-trial ruling due today", "Court to decide if Arnould case goes to trial."),
    (18, "LONDON", "First Tube strike of eight at noon", "RMT walks out 24 hours from 12:00."),
    (19, "LONDON", "UK migration figures due today", "ONS long-term migration release, to Jun 2026."),
    (20, "WASHINGTON", "Beige Book: 8 of 12 grow", "Shoppers stay picky; prices up moderately."),
    (21, "GLOBAL", "16 Days of Activism begins", "UN Women: 1 in 3 women affected; 9.2% report."),
    (22, "KENYA", "19 killed in a week of Isiolo clashes", "Cohesion body urges restraint as toll rises."),
    (23, "CAIRO", "Fuel tanker fire kills 31 on Ring Road", "21 hurt in Al-Warraq; toll may still rise."),
    (24, "DR CONGO", "$1.58bn plan to stop Ebola outbreak", "11,613 cases, 5,678 deaths; plan to May 2027."),
    (25, "PRETORIA", "Court kills Phala Phala report", "Impeachment falls away; report 'unlawful'."),
    (26, "MOGADISHU", "Cabinet rewrites election laws", "A day after president's talks with Museveni."),
    (27, "MOROBO", "Three abducted at Ebola screening post", "Gunmen hit the centre in South Sudan."),
    (28, "ACCRA", "One dead in Accra demolition accident", "Five soldiers hurt at Odaw rail works."),
    (29, "WEST AFRICA", "ECOWAS launches $850m rice plan", "Regional rice programme unveiled."),
    (30, "SUDAN", "Sudan rejects Ethiopia's talks offer", "Khartoum turns down Addis Ababa as host."),
    (31, "TAIPEI", "Taiwan votes Saturday in local polls", "DPP holds 5 of 22 top posts; KMT/TPP 17."),
    (32, "MADRID", "Spain votes Sunday; PP favoured", "350 seats; 176 for a majority; Vox may decide."),
    (33, "FALKLANDS", "Tribunal to rule on oil drilling", "ITLOS decision due Saturday, 28 Nov."),
    (34, "WASHINGTON", "New-home sales jump to 701,000", "Above ~651k forecast; Sep revised to 614k."),
    (35, "WASHINGTON", "Consumers stall, profits soar", "Real spending flat in Oct; profits +21.3% YoY."),
]

DATE_CHECK_EXCLUDED = (
    "COP31 ends with no deal — 22 Nov · ICJ: Myanmar guilty of Rohingya genocide — 19 Nov · "
    "700,000 Russian troops dead (analysis) — 23 Nov · Prabowo names two VP picks — 23 Nov · "
    "Sparta II attack — 21 Nov · Russian ship off Benghazi — 22 Nov · Hodeidah strike — 23 Nov · "
    "Nepal PM's India visit — 22–23 Nov · KADIZ incident — 17 Nov · Market falls 20–23 Nov · "
    "Depardieu drops assault appeal — 16 Nov · UK recognises Rohingya genocide — 23 Nov · "
    "First PIF Tower strike — 19 Nov · DRC cobalt halt announced — 23 Nov · Zambia treason "
    "committal — 23 Nov · UN Sudan drone report — 17 Nov · Blue Nile drone strikes — 24 Nov night."
)
DATE_CHECK_DEMOTED = (
    "All of these ran as cards in News-25 (24 Nov) and are not repeated: AU CPI 4.9% · Seoul Metro "
    "deal · Huawei 10/12 guilty · CIA/ODNI breach · KADIZ jets · Baghdad oilfields · Hormuz tanker "
    "claims · UCL Tuesday results · Seki censure · Sarkozy trial · Fort Hood stay · BJP–SAD alliance · "
    "England T20 win · Kutryk baby from orbit · Turkey pardon · Giuliani medal · Villavicencio bomb."
)

TAG_COLOR = {
    "CONFIRMED": (21, 128, 61),
    "OFFICIAL": (29, 78, 216),
    "REPORTED": (180, 83, 9),
    "CLAIMED": (220, 38, 38),
    "SCHEDULED": (71, 85, 105),
    "FORECAST": (180, 83, 9),
    "DUE": (180, 83, 9),
    "ONGOING": (220, 38, 38),
}

# ---------------------------------------------------------------- helpers
def wrap(text, fnt, width):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(text, make_font, size, width, min_size=6):
    """Largest font size <= size whose text fits width."""
    s = size
    while s > min_size and make_font(s).getlength(text) > width:
        s -= 1
    return make_font(s)


def load_illo(key):
    p = os.path.join(HERE, "illos26", key + ".png")
    im = Image.open(p).convert("RGB")
    assert im.size == (960, 240), (key, im.size)
    return im


def illo_crop(im, ratio):
    """Centre-crop a 960x240 (4:1) illo to the target width/height ratio."""
    w, h = im.size
    tw = int(h * ratio)
    x0 = (w - tw) // 2
    return im.crop((x0, 0, x0 + tw, h))


# ---------------------------------------------------------------- build
def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    defects = []
    y = 12

    # ---- eyebrow ----
    d.text((MX, y), "35 STORIES  ·  7 REGIONS  ·  ALL TIMES UTC  ·  EVERY STORY DATED BY ITS EVENT",
           fill=ACCENT, font=MONO_B(10))
    d.text((W - MX - MONO_B(10).getlength("THE WORLD IN ONE PAGE"), y), "THE WORLD IN ONE PAGE",
           fill=MUTED, font=MONO_B(10))
    y += 15

    # ---- masthead ----
    d.line([(MX, y), (W - MX, y)], fill=INK, width=2)
    y += 3
    f_mast = fit_font("THURSDAY, 26 NOVEMBER 2026", SERIF_B, 44, CW)
    d.text((MX, y), "THURSDAY, 26 NOVEMBER 2026", fill=INK, font=f_mast)
    y += 44
    d.line([(MX, y), (W - MX, y)], fill=INK, width=2)
    y += 5
    # ---- sub-headline ----
    sub = ("US inflation hot at 3.3% as GDP jumps 4.3%  /  First foreign astronaut boards Tiangong  /  "
           "All Cartagena hostages freed after 17-hour siege")
    f_sub = fit_font(sub, SERIF_I, 14, CW)
    d.text((MX, y), sub, fill=INK, font=f_sub)
    y += 19

    # ---- region bar ----
    seg_w = CW // len(REGIONS)
    for i, (name, cnt, col) in enumerate(REGIONS):
        x0 = MX + i * seg_w
        x1 = MX + (i + 1) * seg_w if i < len(REGIONS) - 1 else W - MX
        d.rectangle([x0, y, x1 - 2, y + 18], fill=col)
        lab = f"{name} {cnt}"
        f_lab = MONO_B(9)
        tw = f_lab.getlength(lab)
        d.text((x0 + (x1 - x0 - tw) / 2, y + 4), lab, fill=(255, 255, 255), font=f_lab)
    y += 23

    # ---- UTC timeline (two lines; a one-liner overflowed the page) ----
    for ln in TIMELINE_LINES:
        f_tl = SANS(10)
        if f_tl.getlength(ln) > CW:
            defects.append(f"timeline line overflows: {ln}")
        d.text((MX, y), ln, fill=MUTED, font=f_tl)
        y += 11
    y += 2

    # ---- THE DAY IN NUMBERS ----
    d.rectangle([MX, y, W - MX, y + 44], fill=DARK)
    d.text((MX + 10, y + 4), "THE DAY IN NUMBERS", fill=(255, 255, 255), font=MONO_B(9))
    cell_w = (CW - 170) // 8
    x = MX + 170
    for num, lab in NUMBERS:
        f_num = fit_font(num, SANS_B, 18, cell_w - 8)
        d.text((x, y + 5), num, fill=(255, 255, 255), font=f_num)
        for j, ln in enumerate(wrap(lab, SANS(8), cell_w - 8)):
            d.text((x, y + 26 + j * 9), ln, fill=(209, 213, 219), font=SANS(8))
        x += cell_w
    y += 46

    # ---- hero cards (3 cols) ----
    HERO_H = 150
    HERO_W = (CW - 16) // 3
    ILLO_H = 44
    for i, s in enumerate(HEROES):
        x0 = MX + i * (HERO_W + 8)
        d.rectangle([x0, y, x0 + HERO_W, y + HERO_H], outline=RULE, width=1)
        im = load_illo(s["illo"])
        slot = illo_crop(im, HERO_W / ILLO_H).resize((HERO_W, ILLO_H), Image.LANCZOS)
        img.paste(slot, (x0, y))
        ty = y + ILLO_H + 4
        col = REGION_COLOR[s["region"]]
        kick = f"{s['n']} · {s['region']} · {s['place']} · {s['date']}"
        f_k = MONO_B(8)
        d.text((x0 + 8, ty), kick, fill=col, font=f_k)
        tag = s["tag"]
        tw = MONO_B(8).getlength(tag) + 8
        d.rectangle([x0 + HERO_W - tw - 6, ty - 1, x0 + HERO_W - 6, ty + 11], fill=TAG_COLOR[tag])
        d.text((x0 + HERO_W - tw - 2, ty), tag, fill=(255, 255, 255), font=MONO_B(8))
        ty += 13
        hl = wrap(s["head"], SERIF_B(15), HERO_W - 16)
        if len(hl) > 2:
            defects.append(f"hero {s['n']} headline {len(hl)} lines: {s['head']}")
        for ln in hl[:2]:
            d.text((x0 + 8, ty), ln, fill=INK, font=SERIF_B(15))
            ty += 17
        bl = wrap(s["body"], SANS(10), HERO_W - 16)
        if len(bl) > 3:
            defects.append(f"hero {s['n']} body {len(bl)} lines: {s['body']}")
        for ln in bl[:3]:
            d.text((x0 + 8, ty), ln, fill=(55, 65, 81), font=SANS(10))
            ty += 12
        d.text((x0 + 8, y + HERO_H - 12), s["src"].upper(), fill=MUTED, font=MONO(7))
    y += HERO_H + 4

    # ---- medium cards (5 cols x 2 rows) ----
    MED_H = 130
    MED_W = (CW - 4 * 8) // 5
    M_ILLO_H = 42
    for row in range(2):
        for c in range(5):
            s = MEDIUMS[row * 5 + c]
            x0 = MX + c * (MED_W + 8)
            yy = y + row * (MED_H + 6)
            d.rectangle([x0, yy, x0 + MED_W, yy + MED_H], outline=RULE, width=1)
            im = load_illo(s["illo"])
            slot = illo_crop(im, MED_W / M_ILLO_H).resize((MED_W, M_ILLO_H), Image.LANCZOS)
            img.paste(slot, (x0, yy))
            ty = yy + M_ILLO_H + 3
            col = REGION_COLOR[s["region"]]
            kick = f"{s['n']} · {s['place']}"
            f_k = MONO_B(7)
            d.text((x0 + 6, ty), kick, fill=col, font=f_k)
            tag = s["tag"]
            tw = MONO_B(7).getlength(tag) + 6
            d.rectangle([x0 + MED_W - tw - 4, ty - 1, x0 + MED_W - 4, ty + 9], fill=TAG_COLOR[tag])
            d.text((x0 + MED_W - tw - 1, ty), tag, fill=(255, 255, 255), font=MONO_B(7))
            ty += 11
            hl = wrap(s["head"], SANS_B(11), MED_W - 12)
            if len(hl) > 2:
                defects.append(f"medium {s['n']} headline {len(hl)} lines: {s['head']}")
            for ln in hl[:2]:
                d.text((x0 + 6, ty), ln, fill=INK, font=SANS_B(11))
                ty += 13
            bl = wrap(s["body"], SANS(9), MED_W - 12)
            if len(bl) > 3:
                defects.append(f"medium {s['n']} body {len(bl)} lines: {s['body']}")
            for ln in bl[:3]:
                d.text((x0 + 6, ty), ln, fill=(55, 65, 81), font=SANS(9))
                ty += 11
            d.text((x0 + 6, yy + MED_H - 11), s["src"].upper(), fill=MUTED, font=MONO(6))
    y += 2 * MED_H + 6 + 4

    # ---- map + STILL TO COME ----
    MAP_H = 152
    MAP_W = 600
    map_im = Image.open(os.path.join(HERE, "map_panel.png")).convert("RGB")
    assert map_im.size == (MAP_W, MAP_H), map_im.size
    img.paste(map_im, (MX, y))
    d.text((MX, y + MAP_H - 12), "WORLD MAP — PIN = STORY NUMBER  ·  14 UCL: EUROPE-WIDE, NO SINGLE PIN  ·  21 GLOBAL: NO PIN",
           fill=MUTED, font=MONO(7))
    px = MX + MAP_W + 8
    pw = W - MX - px
    d.rectangle([px, y, W - MX, y + MAP_H], outline=RULE, width=1)
    d.text((px + 8, y + 5), "STILL TO COME TODAY — THU 26 NOV", fill=ACCENT, font=MONO_B(8))
    d.line([(px + 8, y + 17), (W - MX - 8, y + 17)], fill=RULE, width=1)
    ty = y + 21
    for when, what, tag in STILL_TO_COME:
        d.text((px + 8, ty), when, fill=INK, font=MONO_B(8))
        wl = wrap(what, SANS(8.5), pw - 118)
        if len(wl) > 1:
            defects.append(f"still-to-come wraps: {what}")
        d.text((px + 78, ty), wl[0], fill=(55, 65, 81), font=SANS(8.5))
        tw = MONO_B(7).getlength(tag) + 6
        d.rectangle([W - MX - tw - 12, ty - 1, W - MX - 8, ty + 10], fill=TAG_COLOR[tag])
        d.text((W - MX - tw - 9, ty), tag, fill=(255, 255, 255), font=MONO_B(7))
        ty += 20
    if ty > y + MAP_H - 4:
        defects.append(f"STILL TO COME overflows by {ty - (y + MAP_H - 4):.0f}px")
    y += MAP_H + 4

    # ---- DATE CHECK (full width) ----
    dc_y0 = y
    d.rectangle([MX, y, W - MX, y + 2], fill=ACCENT)
    y += 6
    d.text((MX, y), "DATE CHECK — WHY THESE ARE NOT IN TODAY'S NEWS",
           fill=ACCENT, font=MONO_B(8))
    y += 12
    d.text((MX, y), "EXCLUDED — TOO OLD (≥36 HOURS BEFORE 26 NOV 08:30 UTC):",
           fill=MUTED, font=MONO_B(7))
    y += 10
    for ln in wrap(DATE_CHECK_EXCLUDED, LIB(8.5), CW):
        d.text((MX, y), ln, fill=(55, 65, 81), font=LIB(8.5))
        y += 10
    y += 2
    d.text((MX, y), "DEMOTED — RAN AS CARDS IN NEWS-25 (24 NOV), NOT REPEATED:",
           fill=MUTED, font=MONO_B(7))
    y += 10
    for ln in wrap(DATE_CHECK_DEMOTED, LIB(8.5), CW):
        d.text((MX, y), ln, fill=(55, 65, 81), font=LIB(8.5))
        y += 10
    y += 4
    dc_h = y - dc_y0
    print(f"DATE CHECK height: {dc_h}px")
    y += 2

    # ---- briefs 14-35 (4 cols x 6 rows) ----
    d.text((MX, y), "THE REST OF THE DAY — BRIEFS 14–35", fill=INK, font=MONO_B(9))
    y += 13
    BRIEF_H = 18
    COL_W = (CW - 3 * 12) // 4
    for i, (n, place, head, summ) in enumerate(BRIEFS):
        r, c = divmod(i, 4)
        x0 = MX + c * (COL_W + 12)
        yy = y + r * BRIEF_H
        line1 = f"{n} · {place} — {head}"
        l1 = wrap(line1, LIB_B(8.5), COL_W)
        if len(l1) > 1:
            defects.append(f"brief {n} line1 {len(l1)} lines: {line1}")
        d.text((x0, yy), l1[0], fill=INK, font=LIB_B(8.5))
        l2 = wrap(summ, LIB(8.5), COL_W)
        if len(l2) > 1:
            defects.append(f"brief {n} line2 {len(l2)} lines: {summ}")
        d.text((x0, yy + 9), l2[0], fill=MUTED, font=LIB(8.5))
    y += 6 * BRIEF_H + 4

    # ---- footer ----
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=1)
    y += 5
    foot1 = ("HOW SURE:  CONFIRMED = verified by ≥2 sources or official  ·  OFFICIAL = agency statement  ·  "
             "REPORTED = 1+ major outlet  ·  CLAIMED = one party, unverified  ·  ONGOING = still happening  ·  "
             "SCHEDULED = due today  ·  FORECAST = estimate, not actual")
    f_f1 = fit_font(foot1, SANS, 8, CW)
    if f_f1.getlength(foot1) > CW:
        defects.append("footer line 1 overflows")
    d.text((MX, y), foot1, fill=MUTED, font=f_f1)
    y += 11
    foot2 = ("All times UTC unless stated  ·  Every story dated by its event, not the article date  ·  "
             "Illustrations are original flat-vector drawings  ·  Sources named on each story  ·  "
             "Thursday 26 November 2026")
    f_f2 = fit_font(foot2, SANS, 8, CW)
    if f_f2.getlength(foot2) > CW:
        defects.append("footer line 2 overflows")
    d.text((MX, y), foot2, fill=MUTED, font=f_f2)
    y += 12

    if y > H:
        defects.append(f"page overflows by {y - H}px (final y={y})")
    img.save(out_path, optimize=True)
    size = os.path.getsize(out_path)
    print(f"saved {out_path}: {img.size}, {size} bytes ({size/1024:.0f} KiB), final y={y}")
    print(f"1 MiB gate: {'PASS' if size <= 1048576 else 'FAIL'}; 1024x1024 gate: {'PASS' if img.size == (1024, 1024) else 'FAIL'}")
    if defects:
        print(f"DEFECTS ({len(defects)}):")
        for df in defects:
            print("  -", df)
    else:
        print("DEFECTS: 0")
    return defects, y


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build(out)
