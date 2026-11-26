#!/usr/bin/env python3
"""Build News-26 v2 front page (1024x1024, <=1 MiB) — direction B.

Layout (huashu-design direction B, poster 4 panel):
  eyebrow (one plain sentence) -> masthead -> sub-headline -> region bar
  -> UTC timeline -> THE DAY IN NUMBERS (8) -> 4 giant panels (2x2)
  -> ALSO band: briefs 5-42 (3 cols x 13 rows)
  -> world map + proposed-tariff bar chart -> DATE CHECK -> footer.

Content: 42 verified stories (see v2-analysis.md §3/§5/§9).
Build time: Thu 26 Nov 2026 ~09:30 UTC (16:30 WIB). 36-hour window:
events from ~21:30 UTC 24 Nov onward; older events live in DATE CHECK.
Facts verified at build time:
- Tariff F1: USTR Wed 25 Nov, PROPOSED (not in force), China max 20%,
  Vietnam 35%, India 25%, EU 15%, hearing Jan 25 2027 (Reuters/USTR).
- Macy's F2: postponed to Sat 28 Nov 08:30 ET, first delay in history
  (CNN/Reuters/WSJ/NBC, decision Wed night).
- Cairo F3: Wed 25 Nov 18:08 EGY, 31 dead, 21 hurt (AP/CNN/Egypt MoH).
- Kim F4, BoK F5, Savasleyka F6, markets F7/F8, EU summit F9: per analysis.
- UCL Wed results: verified by v1 builder (UEFA) — Barca 4-1, Liverpool
  3-0, PSG 2-2 Roma, Sporting 2-2 Man Utd, Lille 2-1 Bayern, Inter 2-0,
  Atletico 2-0, Shakhtar 0-1 Fenerbahce, Slavia 0-1 Villarreal.
- Depardieu Arnould ruling: still DUE today (no result found 09:15 UTC).
- UK migration: ONS releases today; official year-to-Jun-2026 figure NOT
  yet confirmed — estimates 54k-120k only, labelled FORECAST.
- Game 3 Gukesh-Sindarov: starts 15:00 CET (21:00 WIB) — SCHEDULED.
- Tokyo CPI: due 23:30 UTC — FORECAST.
- Ebola DRC: 11,613 cases, 5,678 deaths, $1.58bn plan (v1-verified).
- Democrats 259 House seats: locked Tue 24 Nov (AP) — dated honestly.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MX = 24
CW = W - 2 * MX
PAPER = (255, 255, 255)
INK = (17, 24, 39)
MUTED = (90, 98, 112)
ACCENT = (179, 64, 42)          # brick red — single accent (editorial_tech)
DARK = (17, 24, 39)
RULE = (209, 213, 219)
BODY = (55, 65, 81)

NOTO = "/usr/share/fonts/truetype/noto"
DEJ = "/usr/share/fonts/truetype/dejavu"


def f(path, size):
    return ImageFont.truetype(path, size)


DISPLAY_B = lambda s: f(f"{NOTO}/NotoSerifDisplay-Bold.ttf", s)
SERIF_B = lambda s: f(f"{NOTO}/NotoSerif-Bold.ttf", s)
SERIF_I = lambda s: f(f"{NOTO}/NotoSerif-Italic.ttf", s)
SANS_B = lambda s: f(f"{NOTO}/NotoSans-Bold.ttf", s)
SANS = lambda s: f(f"{NOTO}/NotoSans-Regular.ttf", s)
MONO_B = lambda s: f(f"{DEJ}/DejaVuSansMono-Bold.ttf", s)
MONO = lambda s: f(f"{DEJ}/DejaVuSansMono.ttf", s)

HERE = os.path.dirname(os.path.abspath(__file__))

REGIONS = [
    ("EAST ASIA", 6, (29, 78, 216)),
    ("SOUTH ASIA", 1, (124, 58, 237)),
    ("OCEANIA", 1, (14, 116, 144)),
    ("EUROPE", 10, (79, 70, 229)),
    ("AMERICAS", 11, (180, 83, 9)),
    ("MIDDLE EAST", 3, (179, 64, 42)),
    ("AFRICA", 8, (21, 128, 61)),
    ("WORLD", 2, (71, 85, 105)),
]
REGION_COLOR = {r[0]: r[2] for r in REGIONS}

NUMBERS = [
    ("14", "partners hit by proposed US tariffs"),
    ("20%", "max tariff proposed on China"),
    ("3.25%", "Bank of Korea rate after hike"),
    ("-6.16%", "KOSPI, Thursday"),
    ("31", "killed in Cairo tanker fire"),
    ("50,183", "Dow close, Wednesday"),
    ("3.3%", "US core PCE, Oct YoY"),
    ("100th", "Macy's parade — DELAYED to Sat"),
]

TIMELINE_LINES = [
    "00:18 Shenzhou lifts off  |  03:56 docks with Tiangong  |  ~06:30 GMT Cartagena rescue  |  "
    "09:40 KST BoK hikes to 3.25%  |  13:30 US data: PCE 3.3%, GDP 4.3%",
    "18:08 EGY Cairo fire, 31 dead  |  evening US proposes tariffs on 14  |  night Macy's postponed  |  "
    "26 Nov Kim nuclear inspection  |  EU summit day 1  |  12:00 RMT strike",
]

TAG_COLOR = {
    "CONFIRMED": (21, 128, 61),
    "OFFICIAL": (29, 78, 216),
    "REPORTED": (180, 83, 9),
    "CLAIMED": (179, 64, 42),
    "SCHEDULED": (71, 85, 105),
    "FORECAST": (180, 83, 9),
    "DUE": (180, 83, 9),
    "ONGOING": (179, 64, 42),
}

# ---------------------------------------------------------------- panels 1-4
# head: <=2 lines at 20px display serif in 468px. deck: 1 line <=80 chars.
PANELS = [
    dict(n=1, region="AMERICAS", place="Washington", date="Wed 25 Nov",
         illo="p1", tag="CONFIRMED", src="USTR · REUTERS",
         head="Trump proposes tariffs on 14 partners — China up to 20%",
         deck="Vietnam 35%, India 25%, EU 15%. Proposed, not in force. Hearing Jan 25, 2027."),
    dict(n=2, region="AMERICAS", place="New York", date="Thu 26 Nov",
         illo="p2", tag="CONFIRMED", src="CNN · NBC",
         head="Macy's 100th postponed — the parade that never marched",
         deck="First delay in history, now Sat 28 Nov 08:30 ET. Nor'easter gusts to 65 mph."),
    dict(n=3, region="MIDDLE EAST", place="Cairo", date="Wed 25 Nov 18:08 EGY",
         illo="p3", tag="CONFIRMED", src="AP · CNN",
         head="Cairo tanker fire kills 31 on ring road",
         deck="Tanker overturned at Al-Warraq; 21 hurt, 25+ vehicles burned. Toll may rise."),
    dict(n=4, region="EAST ASIA", place="Pyongyang", date="Thu 26 Nov",
         illo="p4", tag="REPORTED", src="KCNA VIA REUTERS",
         head="Kim orders tactical nukes spread “across domains”",
         deck="Kim inspected nuclear sites Wed; Hwasan-31 warheads shown. Expansion ordered."),
]

# ---------------------------------------------------------------- briefs 5-42
# (n, region, place, head<=48 chars, summary, src, tag)
BRIEFS = [
    (5, "EAST ASIA", "SEOUL", "Bank of Korea lifts rate to 3.25%", "Third hike since July, 5–2 vote.", "BoK", "CONFIRMED"),
    (6, "EUROPE", "SAVASLEYKA", "Ukraine claims 5 jets hit at airbase", "3 MiG-31 + 2 Su-34 damaged; unverified.", "Reuters", "REPORTED"),
    (7, "EUROPE", "BRUSSELS", "EU leaders clash over €1.58tn budget", "€45bn Ukraine loan split; deal eyed Dec 17–18.", "Reuters", "REPORTED"),
    (8, "AMERICAS", "WASHINGTON", "US data runs hot: PCE 3.3%, GDP 4.3%", "Core PCE beats consensus; Dec hike ~97% priced.", "BEA", "CONFIRMED"),
    (9, "AMERICAS", "NEW YORK", "Dow closes at 50,183 after plunge", "S&P −0.25%, Nasdaq −0.62%; KOSPI −6.16%.", "Reuters", "CONFIRMED"),
    (10, "EAST ASIA", "JIUQUAN", "First foreign astronaut boards Tiangong", "Docked 03:56 UTC; Pakistan's Ali, 40.", "Xinhua", "CONFIRMED"),
    (11, "AMERICAS", "CARTAGENA", "All hostages freed in 17-hour siege", "Troops stormed store; 1 gunman killed.", "Reuters", "CONFIRMED"),
    (12, "MIDDLE EAST", "ABU DHABI", "Peace talks end with no deal", "Swap of 1,000–1,500 eyed; 112 drones hit grid.", "ISW", "REPORTED"),
    (13, "MIDDLE EAST", "RIYADH", "Coalition hits Hodeidah after tower strike", "11 hurt in Riyadh; EASA warning to Jan 31.", "Coalition", "REPORTED"),
    (14, "OCEANIA", "FLINDERS IS.", "Flinders fire grows to 14,603 ha", "Over 10% of island; 6 homes hit.", "Tas. Fire Service", "OFFICIAL"),
    (15, "AMERICAS", "ROUND ROCK", "Dell doubles sales — shares end flat", "Revenue $54.9bn (+103%); AI backlog $132.3bn.", "Dell", "CONFIRMED"),
    (16, "EUROPE", "BRUSSELS", "EU unveils Quantum Act, €50bn fund", "Aims to mobilise €400–500bn.", "EC", "CONFIRMED"),
    (17, "EUROPE", "BRUSSELS", "Balkans deal adopted; Serbia alone out", "Treaty work begun; 25 of 33 chapters shut.", "EC", "CONFIRMED"),
    (18, "AMERICAS", "PALM BEACH", "Trump, Rutte warn Russia", "Joint statement after Mar-a-Lago talks.", "WH", "CONFIRMED"),
    (19, "EUROPE", "GENEVA", "Gukesh–Sindarov 1–1 after 20-move draw", "Game 3 today 15:00 CET, Sindarov White.", "FIDE", "CONFIRMED"),
    (20, "EUROPE", "EUROPE", "UCL Wed: Barça 4–1, Liverpool 3–0", "Lille 2–1 Bayern; PSG 2–2 Roma.", "UEFA", "CONFIRMED"),
    (21, "EAST ASIA", "TOKYO", "Tokyo CPI due tonight, 23:30 UTC", "Forecast +3.0% YoY, core +2.9%.", "Mace", "FORECAST"),
    (22, "EUROPE", "PARIS", "Depardieu rape-trial ruling due today", "Court decides if Arnould case goes to trial.", "AP", "SCHEDULED"),
    (23, "EUROPE", "LONDON", "First Tube strike of eight begins at noon", "RMT walks out 24 hours from 12:00.", "RMT", "SCHEDULED"),
    (24, "EUROPE", "LONDON", "UK migration figures due today", "Estimates 54,000–120,000, lowest since 1997.", "ONS", "FORECAST"),
    (25, "AMERICAS", "WASHINGTON", "Beige Book: 8 of 12 districts grow", "Prices up moderately; wages up.", "Fed", "CONFIRMED"),
    (26, "WORLD", "GLOBAL", "16 Days of Activism begins", "1 in 3 women affected; 9.2% report.", "UN Women", "CONFIRMED"),
    (27, "AFRICA", "KENYA", "19 killed in a week of Isiolo clashes", "Cohesion body urges restraint as toll rises.", "Nation", "REPORTED"),
    (28, "AFRICA", "KINSHASA", "$1.58bn plan to stop Ebola outbreak", "11,613 cases, 5,678 deaths; plan to May 2027.", "WHO", "REPORTED"),
    (29, "AFRICA", "PRETORIA", "Court kills Phala Phala report", "Impeachment falls away; report unlawful.", "SA court", "REPORTED"),
    (30, "AFRICA", "MOGADISHU", "Cabinet rewrites election laws", "Day after president's Museveni talks.", "Somali Guardian", "REPORTED"),
    (31, "AFRICA", "MOROBO", "Three abducted at Ebola screening post", "Gunmen hit the centre in South Sudan.", "Eye Radio", "REPORTED"),
    (32, "AFRICA", "ACCRA", "One dead in Accra demolition accident", "Five soldiers hurt at Odaw rail works.", "3News", "REPORTED"),
    (33, "AFRICA", "WEST AFRICA", "ECOWAS launches $850m rice plan", "Regional rice programme unveiled.", "PANA", "CONFIRMED"),
    (34, "AFRICA", "SUDAN", "Sudan rejects Ethiopia's talks offer", "Khartoum turns down Addis Ababa as host.", "Sudan govt", "REPORTED"),
    (35, "EAST ASIA", "TAIPEI", "Taiwan votes Saturday in local polls", "DPP holds 5 of 22 top posts.", "Very Diplomatique", "SCHEDULED"),
    (36, "EUROPE", "MADRID", "Spain votes Sunday; PP favoured", "350 seats; 176 for majority; Vox may decide.", "VD", "SCHEDULED"),
    (37, "WORLD", "FALKLANDS", "Tribunal to rule on oil drilling", "ITLOS decision due Saturday, 28 Nov.", "Press Gazette", "SCHEDULED"),
    (38, "AMERICAS", "WASHINGTON", "New-home sales jump to 701,000", "Above ~651k forecast; Sep revised to 614k.", "Census", "CONFIRMED"),
    (39, "AMERICAS", "WASHINGTON", "Consumers stall, profits soar", "Real spending flat in Oct; profits +21.3% YoY.", "BEA", "CONFIRMED"),
    (40, "SOUTH ASIA", "MUMBAI", "India marks 18 years since 26/11", "166 killed in 2008; Constitution Day, 77th.", "Hindu", "CONFIRMED"),
    (41, "EAST ASIA", "HONG KONG", "One year since Tai Po fire", "168 died in Nov 2025 blaze; memorials today.", "SCMP", "CONFIRMED"),
    (42, "AMERICAS", "WASHINGTON", "Democrats reach 259 House seats", "Most since 1990; locked Tue 24 Nov; 3 seats out.", "AP", "CONFIRMED"),
]

DATE_CHECK_EXCLUDED = (
    "BepiColombo reached Mercury orbit 21–24 Nov — not a 26 Nov story. "
    "Hong Kong Tai Po fire itself — 26 Nov 2025, 168 dead; today is the memorial (brief 41), not a new fire. "
    "Russia ~500,000 war dead (Meduza/Mediazona analysis) — published 23 Nov. "
    "Turkey pardon — 24 Nov. COP31 ends with no deal — 22 Nov. ICJ: Myanmar guilty of Rohingya genocide — 19 Nov. "
    "Prabowo names two VP picks — 23 Nov. Sparta II attack — 21 Nov. Hodeidah strike — 23 Nov. "
    "Nepal PM's India visit — 22–23 Nov. KADIZ incident — 17 Nov. Depardieu drops assault appeal — 16 Nov. "
    "UK recognises Rohingya genocide — 23 Nov. First PIF Tower strike — 19 Nov. "
    "DRC cobalt halt announced — 23 Nov. Zambia treason committal — 23 Nov. UN Sudan drone report — 17 Nov."
)
DATE_CHECK_DEMOTED = (
    "All of these ran as cards in News-25 (24 Nov) and are not repeated: AU CPI 4.9% · Seoul Metro "
    "deal · Huawei 10/12 guilty · CIA/ODNI breach · KADIZ jets · Baghdad oilfields · Hormuz tanker "
    "claims · UCL Tuesday results · Seki censure · Sarkozy trial · Fort Hood stay · BJP–SAD alliance · "
    "England T20 win · Kutryk baby from orbit · Villavicencio bomb. "
    "Tariffs were ANNOUNCED Wed 25 Nov — this page's lead is the announcement; nothing is in force yet."
)

TARIFF_BARS = [
    ("Vietnam", 35), ("India", 25), ("China", 20),
    ("Singapore", 20), ("SE Asia ×5", 18), ("EU", 15),
]

# ---------------------------------------------------------------- helpers
def wrap(text, fnt, width):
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
    s = size
    while s > min_size and make_font(s).getlength(text) > width:
        s -= 1
    return make_font(s)


def load_illo(key):
    p = os.path.join(HERE, "illos2", key + ".png")
    im = Image.open(p).convert("RGB")
    assert im.size == (968, 176), (key, im.size)
    return im


def cover_crop(im, ratio):
    """Crop an image to the target w/h ratio (centre), no distortion."""
    w, h = im.size
    cur = w / h
    if cur > ratio:  # too wide: crop width
        tw = int(h * ratio)
        x0 = (w - tw) // 2
        return im.crop((x0, 0, x0 + tw, h))
    th = int(w / ratio)
    y0 = (h - th) // 2
    return im.crop((0, y0, w, y0 + th))


def chip(d, x, y, text, fill, fnt, fg=(255, 255, 255), pad=4):
    tw = fnt.getlength(text) + pad * 2
    th = fnt.size + pad
    d.rectangle([x, y, x + tw, y + th], fill=fill)
    d.text((x + pad, y + pad // 2), text, fill=fg, font=fnt)
    return tw


# ---------------------------------------------------------------- build
def build(out_path, panel_h=142, brief_row=22):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    defects = []
    y = 10

    # ---- eyebrow: one plain sentence, no dot connectors ----
    eyebrow = "The world in one day — 42 stories from 8 regions, every one dated by its event"
    d.text((MX, y), eyebrow, fill=ACCENT, font=MONO_B(10))
    d.text((W - MX - MONO_B(10).getlength("THE WORLD IN ONE PAGE"), y),
           "THE WORLD IN ONE PAGE", fill=MUTED, font=MONO_B(10))
    y += 14

    # ---- masthead ----
    d.line([(MX, y), (W - MX, y)], fill=INK, width=2)
    y += 3
    f_mast = fit_font("THURSDAY, 26 NOVEMBER 2026", DISPLAY_B, 40, CW)
    d.text((MX, y), "THURSDAY, 26 NOVEMBER 2026", fill=INK, font=f_mast)
    y += 40
    d.line([(MX, y), (W - MX, y)], fill=INK, width=2)
    y += 5
    sub = ("Trump proposes tariffs on 14 partners  /  Macy's 100th parade postponed by nor'easter  /  "
           "Cairo tanker fire kills 31")
    f_sub = fit_font(sub, SERIF_I, 14, CW)
    d.text((MX, y), sub, fill=INK, font=f_sub)
    y += 18

    # ---- region bar ----
    seg_w = CW // len(REGIONS)
    for i, (name, cnt, col) in enumerate(REGIONS):
        x0 = MX + i * seg_w
        x1 = MX + (i + 1) * seg_w if i < len(REGIONS) - 1 else W - MX
        d.rectangle([x0, y, x1 - 2, y + 17], fill=col)
        lab = f"{name} {cnt}"
        f_lab = MONO_B(8)
        tw = f_lab.getlength(lab)
        if tw > (x1 - x0 - 4):
            f_lab = MONO_B(7)
            tw = f_lab.getlength(lab)
        d.text((x0 + (x1 - x0 - tw) / 2, y + 4), lab, fill=(255, 255, 255), font=f_lab)
    y += 21

    # ---- UTC timeline ----
    for ln in TIMELINE_LINES:
        f_tl = SANS(10)
        if f_tl.getlength(ln) > CW:
            defects.append(f"timeline overflows: {ln[:60]}...")
        d.text((MX, y), ln, fill=MUTED, font=f_tl)
        y += 12
    y += 2

    # ---- THE DAY IN NUMBERS ----
    NUM_H = 40
    d.rectangle([MX, y, W - MX, y + NUM_H], fill=DARK)
    d.text((MX + 10, y + 13), "THE DAY\nIN NUMBERS", fill=(255, 255, 255), font=MONO_B(8))
    cell_w = (CW - 150) // 8
    x = MX + 150
    for num, lab in NUMBERS:
        f_num = fit_font(num, SANS_B, 17, cell_w - 8)
        d.text((x, y + 4), num, fill=(255, 255, 255), font=f_num)
        for j, ln in enumerate(wrap(lab, SANS(7.5), cell_w - 8)[:2]):
            d.text((x, y + 23 + j * 8), ln, fill=(209, 213, 219), font=SANS(7.5))
        x += cell_w
    y += NUM_H + 4

    # ---- 4 panels (2x2) ----
    PANEL_W = (CW - 8) // 2
    ILLO_H = panel_h - 62
    for i, s in enumerate(PANELS):
        r, c = divmod(i, 2)
        x0 = MX + c * (PANEL_W + 8)
        yy = y + r * (panel_h + 8)
        d.rectangle([x0, yy, x0 + PANEL_W, yy + panel_h], outline=RULE, width=1)
        im = load_illo(s["illo"])
        slot = cover_crop(im, PANEL_W / ILLO_H).resize((PANEL_W, ILLO_H), Image.LANCZOS)
        img.paste(slot, (x0, yy))
        # tag chip top-right on the illustration; place+date chip bottom-left
        tw = MONO_B(8).getlength(s["tag"]) + 8
        d.rectangle([x0 + PANEL_W - tw - 5, yy + 4, x0 + PANEL_W - 5, yy + 16],
                    fill=TAG_COLOR[s["tag"]])
        d.text((x0 + PANEL_W - tw - 1, yy + 5), s["tag"], fill=(255, 255, 255), font=MONO_B(8))
        place_txt = f"{s['n']}  {s['place']}, {s['date']}"
        pw = MONO_B(8).getlength(place_txt) + 8
        d.rectangle([x0 + 5, yy + ILLO_H - 16, x0 + 5 + pw, yy + ILLO_H - 4], fill=DARK)
        d.text((x0 + 9, yy + ILLO_H - 15), place_txt, fill=(255, 255, 255), font=MONO_B(8))
        ty = yy + ILLO_H + 4
        hl = wrap(s["head"], DISPLAY_B(20), PANEL_W - 16)
        if len(hl) > 2:
            defects.append(f"panel {s['n']} headline {len(hl)} lines: {s['head']}")
        for ln in hl[:2]:
            d.text((x0 + 8, ty), ln, fill=INK, font=DISPLAY_B(20))
            ty += 21
        dl = wrap(s["deck"], SANS(11), PANEL_W - 16)
        if len(dl) > 1:
            defects.append(f"panel {s['n']} deck {len(dl)} lines: {s['deck']}")
        d.text((x0 + 8, ty), dl[0] if dl else "", fill=BODY, font=SANS(11))
        # source chip under the tag chip, on the illustration
        sw = MONO(7).getlength(s["src"]) + 8
        d.rectangle([x0 + PANEL_W - sw - 5, yy + 18, x0 + PANEL_W - 5, yy + 29], fill=DARK)
        d.text((x0 + PANEL_W - sw - 1, yy + 19), s["src"], fill=(255, 255, 255), font=MONO(7))
    y += 2 * panel_h + 8 + 4

    # ---- ALSO band: briefs 5-42 ----
    d.text((MX, y), "THE REST OF THE DAY — ALSO IN THE NEWS, BRIEFS 5–42",
           fill=INK, font=MONO_B(9))
    y += 14
    COL_W = (CW - 2 * 12) // 3
    for i, (n, region, place, head, summ, src, tag) in enumerate(BRIEFS):
        r, c = divmod(i, 3)
        x0 = MX + c * (COL_W + 12)
        yy = y + r * brief_row
        line1 = f"{n} {place} — {head}"
        if SANS_B(10.5).getlength(line1) > COL_W:
            defects.append(f"brief {n} line1 overflows: {line1}")
        d.text((x0, yy), line1, fill=INK, font=SANS_B(10.5))
        line2 = f"{summ} ({src}, {tag})"
        if SANS(9).getlength(line2) > COL_W:
            defects.append(f"brief {n} line2 overflows: {line2}")
        d.text((x0, yy + 11), line2, fill=MUTED, font=SANS(9))
    y += 13 * brief_row + 5

    # ---- map + tariff bar chart ----
    MAP_W, MAP_H = 700, 106
    map_im = Image.open(os.path.join(HERE, "map_panel.png")).convert("RGB")
    if map_im.size != (MAP_W, MAP_H):
        defects.append(f"map size {map_im.size} != {(MAP_W, MAP_H)}")
    img.paste(map_im, (MX, y))
    d.text((MX, y + MAP_H + 1),
           "WORLD MAP — PIN = STORY NUMBER  ·  20 UCL: EUROPE-WIDE, NO PIN  ·  26 GLOBAL: NO PIN",
           fill=MUTED, font=MONO(7))
    # tariff chart, right column
    cx0 = MX + MAP_W + 10
    cw = W - MX - cx0
    d.rectangle([cx0, y, W - MX, y + MAP_H], outline=RULE, width=1)
    d.text((cx0 + 8, y + 5), "PROPOSED TARIFFS — MAX RATE BY PARTNER",
           fill=ACCENT, font=MONO_B(8))
    d.text((cx0 + 8, y + 15), "USTR, Wed 25 Nov. Proposed, not in force.",
           fill=MUTED, font=SANS(8))
    bar_x = cx0 + 8
    bar_max_w = cw - 118
    by = y + 30
    for name, val in TARIFF_BARS:
        d.text((bar_x, by), name, fill=INK, font=SANS_B(8.5))
        bx = bar_x + 82
        bw = int(bar_max_w * val / 35)
        d.rectangle([bx, by, bx + bw, by + 9], fill=ACCENT if val >= 25 else (29, 78, 216))
        d.text((bx + bw + 4, by), f"{val}%", fill=INK, font=SANS_B(8.5))
        by += 12
    y += MAP_H + 8 + 4

    # ---- DATE CHECK ----
    dc_y0 = y
    d.rectangle([MX, y, W - MX, y + 2], fill=ACCENT)
    y += 5
    d.text((MX, y), "DATE CHECK — WHY THESE ARE NOT IN TODAY'S NEWS",
           fill=ACCENT, font=MONO_B(8))
    y += 12
    d.text((MX, y), "EXCLUDED — TOO OLD (≥36 HOURS BEFORE 26 NOV 09:30 UTC):",
           fill=MUTED, font=MONO_B(7))
    y += 10
    for ln in wrap(DATE_CHECK_EXCLUDED, SANS(9), CW):
        d.text((MX, y), ln, fill=BODY, font=SANS(9))
        y += 11
    y += 2
    d.text((MX, y), "DEMOTED — RAN AS CARDS IN NEWS-25 (24 NOV), NOT REPEATED:",
           fill=MUTED, font=MONO_B(7))
    y += 10
    for ln in wrap(DATE_CHECK_DEMOTED, SANS(9), CW):
        d.text((MX, y), ln, fill=BODY, font=SANS(9))
        y += 11
    y += 1
    print(f"DATE CHECK height: {y - dc_y0}px")

    # ---- footer ----
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=1)
    y += 5
    foot = ("HOW SURE:  CONFIRMED = verified by ≥2 sources or official  ·  OFFICIAL = agency statement  ·  "
            "REPORTED = 1+ major outlet  ·  SCHEDULED = due today  ·  FORECAST = estimate, not actual  ·  "
            "All times UTC unless stated  ·  Every story dated by its event  ·  Illustrations are original drawings")
    f_f = fit_font(foot, SANS, 8, CW)
    if f_f.getlength(foot) > CW:
        defects.append("footer overflows")
    d.text((MX, y), foot, fill=MUTED, font=f_f)
    y += 11

    if y > H:
        defects.append(f"page overflows by {y - H}px (final y={y})")
    img.save(out_path, optimize=True)
    size = os.path.getsize(out_path)
    print(f"saved {out_path}: {img.size}, {size} bytes ({size/1024:.0f} KiB), final y={y}")
    print(f"1 MiB gate: {'PASS' if size <= 1048576 else 'FAIL'}; "
          f"1024x1024 gate: {'PASS' if img.size == (1024, 1024) else 'FAIL'}")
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
