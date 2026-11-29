#!/usr/bin/env python3
"""Draw the news-image entry: one image summing up Saturday 28 November 2026.

Version 2 — upgraded for breadth: 36 verified stories across 12 regions,
a world-map strip, and a UTC timeline, keeping the newspaper identity and
the prominent date. Original artwork, drawn from scratch with PIL.
No photographs, no copied art. Output: entry.png, 1024x1024, <=1 MiB.

Stories: see STORIES.md (36 verified, each with headline + region + source).
Lead 6 keep the first version's verified stories; 30 more were verified
from 28 Nov 2026 reporting (Reuters, AP, AFP, MSF, ABC, thehear.org,
horizonapp.link, oneturn.news, Middle East Forum, WWE, and day roundups).
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)      # newsprint off-white
CARD = (255, 255, 255)
INK = (25, 25, 25)
MUTED = (74, 74, 74)
RULE = (184, 178, 164)
RED = (179, 39, 30)
MAP_FILL = (196, 206, 218)
MAP_LINE = (150, 163, 176)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    if not os.path.exists(path):
        path = os.path.join(FONT_DIR, "DejaVuSans.ttf")
    return ImageFont.truetype(path, size)


F_KICKER = font("DejaVuSans-Bold.ttf", 24)
F_DATE = font("DejaVuSerif-Bold.ttf", 44)
F_SUBLINE = font("DejaVuSans-Oblique.ttf", 19)
F_SECT = font("DejaVuSans-Bold.ttf", 16)
F_SECT_BIG = font("DejaVuSans-Bold.ttf", 20)
F_LEGEND = font("DejaVuSans.ttf", 14)
F_TL_HEAD = font("DejaVuSans-Bold.ttf", 14)
F_TL = font("DejaVuSans.ttf", 12)
F_TL_B = font("DejaVuSans-Bold.ttf", 12)
F_TAG = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 19)
F_SUB = font("DejaVuSans.ttf", 14)
F_GTAG = font("DejaVuSans-Bold.ttf", 12)
F_GHEAD = font("DejaVuSans-Bold.ttf", 14)
F_FOOT = font("DejaVuSans.ttf", 17)
F_NUM = font("DejaVuSans-Bold.ttf", 11)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, cx, y, lines, fnt, fill, leading):
    for line in lines:
        w = draw.textlength(line, font=fnt)
        draw.text((cx - w / 2, y), line, font=fnt, fill=fill)
        y += leading
    return y


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


# ---------------------------------------------------------------- icons
def icon_chart(draw, cx, cy, accent):
    # axes
    draw.line([(cx - 78, cy + 42), (cx - 78, cy - 42)], fill=INK, width=4)
    draw.line([(cx - 78, cy + 42), (cx + 82, cy + 42)], fill=INK, width=4)
    # dashed $60,000 line
    for x in range(cx - 74, cx + 78, 12):
        draw.line([(x, cy + 6), (min(x + 7, cx + 78), cy + 6)], fill=(150, 150, 150), width=2)
    draw.text((cx - 76, cy + 12), "$60,000", font=F_NUM, fill=MUTED)
    # falling line
    pts = [(cx - 70, cy - 34), (cx - 42, cy - 22), (cx - 16, cy - 30),
           (cx + 10, cy - 8), (cx + 38, cy + 2), (cx + 66, cy + 30)]
    draw.line(pts, fill=accent, width=6, joint="curve")
    # arrowhead at the end
    draw.polygon([(cx + 66, cy + 30), (cx + 52, cy + 22), (cx + 58, cy + 38)], fill=accent)


def icon_ballot(draw, cx, cy, accent):
    # ballot paper going into the slot
    draw.polygon([(cx - 28, cy - 52), (cx + 8, cy - 52), (cx + 2, cy - 18), (cx - 34, cy - 18)],
                 fill=(255, 255, 255), outline=INK, width=3)
    draw.line([(cx - 22, cy - 42), (cx - 2, cy - 42)], fill=INK, width=3)
    draw.line([(cx - 22, cy - 33), (cx - 4, cy - 33)], fill=INK, width=3)
    # box
    draw.rectangle([cx - 52, cy - 16, cx + 52, cy + 44], fill=accent, outline=INK, width=3)
    draw.line([(cx - 52, cy - 16), (cx + 52, cy - 16)], fill=INK, width=3)
    draw.rectangle([cx - 18, cy - 22, cx + 18, cy - 14], fill=INK)
    # green check on the box
    draw.line([(cx - 26, cy + 14), (cx - 12, cy + 28), (cx + 26, cy - 6)], fill=(255, 255, 255), width=6)


def icon_school(draw, cx, cy, accent):
    starburst(draw, cx + 52, cy - 30, 30, 13, 8, (232, 126, 32))
    # house
    draw.polygon([(cx - 56, cy + 6), (cx, cy - 34), (cx + 56, cy + 6)], fill=accent, outline=INK, width=3)
    draw.rectangle([cx - 46, cy + 6, cx + 46, cy + 46], fill=(255, 255, 255), outline=INK, width=3)
    draw.rectangle([cx - 10, cy + 18, cx + 10, cy + 46], fill=INK)
    draw.rectangle([cx - 38, cy + 14, cx - 20, cy + 30], outline=INK, width=3)
    draw.rectangle([cx + 20, cy + 14, cx + 38, cy + 30], outline=INK, width=3)


def icon_ship(draw, cx, cy, accent):
    starburst(draw, cx + 58, cy - 34, 22, 10, 8, (232, 126, 32))
    # containers
    draw.rectangle([cx - 48, cy - 26, cx - 18, cy - 4], fill=accent, outline=INK, width=2)
    draw.rectangle([cx - 14, cy - 26, cx + 16, cy - 4], fill=(38, 110, 140), outline=INK, width=2)
    draw.rectangle([cx + 20, cy - 26, cx + 50, cy - 4], fill=(232, 126, 32), outline=INK, width=2)
    # hull
    draw.polygon([(cx - 62, cy - 4), (cx + 62, cy - 4), (cx + 44, cy + 26), (cx - 44, cy + 26)],
                 fill=INK)
    # waves
    for dx in (-58, -8, 42):
        draw.arc([cx + dx, cy + 30, cx + dx + 34, cy + 48], 0, 180, fill=accent, width=4)


def icon_flag_ballot(draw, cx, cy, accent):
    # flag pole + Spanish red-yellow-red stripes
    draw.line([(cx - 58, cy - 48), (cx - 58, cy + 46)], fill=INK, width=4)
    draw.rectangle([cx - 58, cy - 48, cx + 6, cy - 34], fill=(198, 12, 48))
    draw.rectangle([cx - 58, cy - 34, cx + 6, cy - 20], fill=(255, 198, 0))
    draw.rectangle([cx - 58, cy - 20, cx + 6, cy - 6], fill=(198, 12, 48))
    # small ballot box
    draw.rectangle([cx - 8, cy + 6, cx + 62, cy + 46], fill=accent, outline=INK, width=3)
    draw.rectangle([cx + 14, cy + 0, cx + 40, cy + 6], fill=INK)
    draw.line([(cx + 8, cy + 26), (cx + 20, cy + 36), (cx + 48, cy + 12)], fill=(255, 255, 255), width=5)


def icon_scales(draw, cx, cy, accent):
    # post and base
    draw.line([(cx, cy - 44), (cx, cy + 40)], fill=INK, width=5)
    draw.line([(cx - 24, cy + 40), (cx + 24, cy + 40)], fill=INK, width=5)
    draw.ellipse([cx - 5, cy - 50, cx + 5, cy - 40], fill=accent)
    # beam
    draw.line([(cx - 56, cy - 30), (cx + 56, cy - 30)], fill=INK, width=5)
    # pans
    for off in (-56, 56):
        sx = cx + off
        draw.line([(sx, cy - 30), (sx - 20, cy + 2)], fill=INK, width=3)
        draw.line([(sx, cy - 30), (sx + 20, cy + 2)], fill=INK, width=3)
        draw.polygon([(sx - 24, cy + 2), (sx + 24, cy + 2), (sx, cy + 24)], fill=accent, outline=INK, width=2)


def icon_tile(icon_fn, accent, w, h):
    """Render an icon on a transparent tile and shrink it to (w, h)."""
    tile = Image.new("RGBA", (220, 170), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    icon_fn(td, 110, 85, accent)
    return tile.resize((w, h), Image.LANCZOS)


LEADS = [
    ("MARKETS", (179, 39, 30), "BITCOIN SLIPS BELOW $60,000",
     "BTC ~$59,700, −26% in Nov. Record ETF outflows.",
     icon_chart),
    ("ASIA", (38, 110, 140), "TAIWAN VOTES, OPPOSITION HOLDS TAIPEI",
     "KMT holds Taipei; DPP gains; nuclear vote too.",
     icon_ballot),
    ("DISASTER", (198, 92, 20), "BLAST BESIDE AFGHAN SCHOOL KILLS 10",
     "Mostly students; ~110 wounded in Kunar.",
     icon_school),
    ("MIDDLE EAST", (0, 128, 112), "US DISABLES SHIP AT IRAN BLOCKADE",
     "US stops the Pacific Archer, Gulf of Oman.",
     icon_ship),
    ("EUROPE", (104, 74, 150), "SPAIN HEADS TO SNAP ELECTION",
     "Voters go to polls Sunday; right leads.",
     icon_flag_ballot),
    ("AFRICA", (46, 125, 50), "KENYA PASTOR GUILTY OF 123 MORE DEATHS",
     "Mackenzie convicted over Shakahola deaths.",
     icon_scales),
]

# (tag, color, headline) — 30 more verified stories, row-major across 3 columns.
GRID = [
    ("UKRAINE", (90, 60, 140), "RUSSIA CLAIMS 1,246 DRONES DOWNED"),
    ("YEMEN", (150, 60, 60), "HOUTHI MISSILE AT RIYADH INTERCEPTED"),
    ("GAZA", (120, 40, 40), "ISRAELI STRIKE KILLS TWO MSF STAFF"),
    ("ISRAEL", (30, 90, 160), "NETANYAHU OFFERS EISENKOT FIRST TURN AS PM"),
    ("AUSTRALIA", (200, 120, 0), "VICTORIA: CONSERVATIVES WIN LANDSLIDE"),
    ("GERMANY", (60, 60, 60), "GERMANY PASSES RECORD €556BN BUDGET"),
    ("PERU", (180, 80, 120), "PERU HELICOPTER CRASH KILLS EIGHT"),
    ("S. AMERICA", (40, 140, 90), "EL NIÑO RAINS FLOOD PERU AND ECUADOR"),
    ("SPAIN", (198, 12, 48), "EIGHT BODIES FOUND ON CANARY MIGRANT BOAT"),
    ("USA", (30, 60, 140), "MACY'S PARADE STAGES DELAYED DO-OVER"),
    ("USA", (30, 60, 140), "M5.0 QUAKE OFF MANHATTAN BEACH"),
    ("USA", (30, 60, 140), "TRUMP HOLDS COURSE AFTER MIDTERM REBUKE"),
    ("FRANCE", (90, 90, 180), "S&P KEEPS FRANCE AT A+ NEGATIVE"),
    ("LEBANON", (0, 130, 130), "UN PEACEKEEPERS PREPARE TO LEAVE LEBANON"),
    ("M. EAST", (0, 128, 112), "UN WARNS HUNGER WILL DEEPEN"),
    ("ALBANIA", (160, 40, 40), "TIRANA PROTESTS TURN VIOLENT"),
    ("RUSSIA", (140, 40, 60), "M6.7 QUAKE HITS KAMCHATKA"),
    ("CYBER", (40, 40, 40), "HACKERS BREACH US AIR FORCE CLOUD"),
    ("USA", (30, 60, 140), "BIGGEST US BANK FAILURE IN TWO YEARS"),
    ("CULTURE", (150, 90, 160), "WWE STAR BRONSON REED DIES AT 38"),
    ("N. ZEALAND", (20, 120, 80), "NZ ELECTION DEADLOCKED, CENTRIST DECIDES"),
    ("G.-BISSAU", (120, 90, 30), "JUNTA POSTPONES ELECTIONS TO 2028"),
    ("YEMEN", (150, 60, 60), "GUNMEN HIJACK CARGO SHIP OFF YEMEN"),
    ("IRAN", (90, 120, 30), "RIAL NEARS 3,000,000 PER DOLLAR"),
    ("MYANMAR", (170, 60, 90), "ARMY STRIKES KILL AT LEAST 30"),
    ("INDIA", (220, 110, 0), "SENSEX FALLS 1.17%"),
    ("UK", (40, 80, 160), "AI LABS' SECRET BREAKTHROUGHS 'COULD BREAK ENCRYPTION'"),
    ("ITALY", (0, 130, 90), "ITALY REBUKES UKRAINE OVER LIBYA STRIKE"),
    ("SPORT", (200, 60, 60), "MALININ WINS NHK TROPHY"),
    ("NETHERLANDS", (230, 120, 20), "VVD'S YEŞILGÖZ SURVIVES PALACE REVOLT"),
]

# Rough continent outlines as (lon, lat) points, equirectangular.
CONTINENTS = [
    [(-168, 66), (-150, 70), (-140, 70), (-128, 71), (-115, 73), (-100, 73),
     (-90, 74), (-82, 72), (-76, 62), (-68, 58), (-60, 52), (-55, 47),
     (-60, 45), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26),
     (-84, 30), (-88, 29), (-91, 19), (-95, 16), (-100, 18), (-105, 23),
     (-110, 24), (-114, 29), (-120, 34), (-124, 42), (-124, 48), (-130, 55),
     (-140, 60), (-150, 61), (-158, 58), (-165, 60), (-168, 66)],
    [(-79, 9), (-77, 4), (-75, 0), (-70, -3), (-60, 0), (-52, 4), (-44, 0),
     (-38, -5), (-35, -8), (-37, -13), (-40, -20), (-48, -27), (-53, -33),
     (-58, -38), (-65, -41), (-68, -47), (-70, -54), (-73, -50), (-73, -40),
     (-72, -30), (-70, -20), (-75, -15), (-80, -6), (-81, 0), (-79, 9)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (0, 49), (3, 51), (5, 53),
     (8, 55), (10, 57), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62),
     (32, 70), (40, 68), (44, 66), (48, 60), (44, 55), (40, 50), (35, 48),
     (30, 46), (28, 44), (23, 40), (20, 40), (16, 42), (12, 44), (8, 44),
     (3, 43), (0, 40), (-2, 37), (-6, 36), (-10, 36)],
    [(-17, 15), (-16, 21), (-10, 29), (-5, 35), (0, 36), (10, 37), (15, 32),
     (20, 32), (25, 32), (30, 31), (33, 28), (35, 28), (38, 22), (40, 15),
     (43, 12), (48, 11), (51, 10), (46, 5), (44, 0), (41, -5), (40, -10),
     (36, -18), (33, -25), (29, -31), (26, -34), (20, -35), (17, -32),
     (15, -27), (13, -18), (12, -12), (13, -5), (12, 0), (9, 4), (4, 6),
     (-2, 5), (-8, 5), (-13, 8), (-17, 12), (-17, 15)],
    [(38, 68), (44, 68), (50, 69), (58, 69), (66, 70), (72, 72), (80, 73),
     (90, 75), (100, 76), (110, 74), (120, 73), (130, 72), (140, 72),
     (150, 70), (158, 69), (162, 66), (170, 66), (178, 65), (170, 60),
     (162, 58), (158, 52), (150, 48), (142, 50), (140, 44), (138, 38),
     (132, 34), (129, 32), (127, 35), (122, 31), (120, 25), (116, 20),
     (110, 18), (108, 12), (105, 9), (103, 7), (100, 8), (98, 12), (95, 16),
     (92, 21), (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 12),
     (73, 18), (70, 21), (66, 25), (62, 25), (58, 26), (54, 27), (52, 29),
     (50, 30), (48, 30), (46, 32), (44, 36), (42, 40), (40, 44), (38, 46),
     (36, 44), (34, 42), (32, 40), (30, 38), (28, 37), (30, 41), (33, 44),
     (36, 45), (38, 48), (40, 52), (42, 56), (44, 60), (42, 64), (40, 66),
     (38, 68)],
    [(114, -22), (113, -26), (115, -31), (115, -35), (118, -35), (122, -34),
     (126, -32), (129, -32), (132, -32), (135, -35), (137, -35), (140, -38),
     (143, -39), (146, -39), (149, -37), (151, -34), (153, -30), (153, -27),
     (151, -24), (149, -20), (146, -19), (143, -15), (142, -11), (141, -13),
     (138, -15), (136, -15), (135, -12), (132, -12), (130, -13), (127, -14),
     (124, -16), (122, -18), (119, -20), (116, -21), (114, -22)],
]

# (number, lon, lat, label) — one dot per geographic region.
MAP_DOTS = [
    (1, -100, 42, "N. AMERICA"),
    (2, -62, -14, "S. AMERICA"),
    (3, 4, 50, "W. EUROPE"),
    (4, 30, 56, "E. EUROPE"),
    (5, 45, 30, "MIDDLE EAST"),
    (6, 20, 4, "AFRICA"),
    (7, 78, 22, "S. ASIA"),
    (8, 118, 33, "E. ASIA"),
    (9, 101, 14, "SE ASIA"),
    (10, 140, -27, "OCEANIA"),
]

# (UTC hour, one-line label, row) — row 0 above the line, row 1 below.
# Hours are approximate local reporting times converted to UTC.
TIMELINE = [
    (1, "~01:00 RUSSIA: 1,246 DRONES DOWNED", 0),
    (5, "~05:00 KUNAR BLAST KILLS 10", 1),
    (8, "~08:00 TAIWAN: POLLS CLOSE", 0),
    (11, "~11:00 VICTORIA LANDSLIDE", 1),
    (14, "~14:00 NEW YORK: MACY'S DO-OVER", 0),
    (21, "~21:00 SPAIN: FINAL POLLS, PP AHEAD", 1),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2 - d.textlength("T H E   W O R L D   I N   O N E   D A Y", font=F_KICKER) // 2, 18),
           "T H E   W O R L D   I N   O N E   D A Y", font=F_KICKER, fill=RED)
    date = "SATURDAY 28 NOVEMBER 2026"
    d.text((W // 2 - d.textlength(date, font=F_DATE) // 2, 46),
           date, font=F_DATE, fill=INK)
    d.line([(28, 106), (W - 28, 106)], fill=INK, width=4)
    d.line([(28, 112), (W - 28, 112)], fill=INK, width=2)
    sub = "36 stories · 12 regions · one day that defined the world"
    d.text((W // 2 - d.textlength(sub, font=F_SUBLINE) // 2, 120),
           sub, font=F_SUBLINE, fill=MUTED)

    # ---- world-map strip ----
    map_label = "THE WORLD IN ONE DAY — 36 STORIES, 12 REGIONS"
    d.text((28, 152), map_label, font=F_SECT, fill=INK)
    map_x0, map_y0, map_w, map_h = 28, 170, 968, 120

    def proj(lon, lat):
        return (map_x0 + (lon + 170) / 360.0 * map_w,
                map_y0 + (75 - lat) / 135.0 * map_h)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=MAP_FILL, outline=MAP_LINE)
    for num, lon, lat, _label in MAP_DOTS:
        x, y = proj(lon, lat)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=RED, outline=(255, 255, 255), width=2)
        d.text((x + 8, y - 6), str(num), font=F_NUM, fill=INK)
    legend = ("1 N. AMERICA 5  ·  2 S. AMERICA 2  ·  3 W. EUROPE 7  ·  4 E. EUROPE 3  ·  "
              "5 MIDDLE EAST 8  ·  6 AFRICA 2  ·  7 S. ASIA 2  ·  8 E. ASIA 2  ·  "
              "9 SE ASIA 1  ·  10 OCEANIA 2  ·  MARKETS 1  ·  CULTURE 1")
    f_leg = font("DejaVuSans.ttf", 14)
    while d.textlength(legend, font=f_leg) > W - 56 and f_leg.size > 10:
        f_leg = font("DejaVuSans.ttf", f_leg.size - 1)
    d.text((W // 2 - d.textlength(legend, font=f_leg) // 2, 294),
           legend, font=f_leg, fill=MUTED)

    # ---- UTC timeline ----
    # Line starts at x=240 so the section title sits at its left, on the line.
    tl_x0, tl_x1, tl_y = 240, W - 28, 338
    d.text((28, 330), "THE DAY IN SIX MOMENTS", font=F_TL_HEAD, fill=INK)
    note = "ALL TIMES UTC, APPROXIMATE"
    d.text((W - 28 - d.textlength(note, font=F_TL), 312), note, font=F_TL, fill=MUTED)
    d.line([(tl_x0, tl_y), (tl_x1, tl_y)], fill=INK, width=2)
    for hour in (0, 6, 12, 18, 24):
        x = tl_x0 + hour / 24.0 * (tl_x1 - tl_x0)
        d.line([(x, tl_y - 4), (x, tl_y + 4)], fill=INK, width=2)
    d.text((tl_x0, 346), "00:00", font=F_TL, fill=MUTED)
    for hour, label, row in TIMELINE:
        x = tl_x0 + hour / 24.0 * (tl_x1 - tl_x0)
        d.ellipse([x - 4, tl_y - 4, x + 4, tl_y + 4], fill=RED, outline=(255, 255, 255), width=1)
        f_tl = F_TL
        while d.textlength(label, font=f_tl) > 200 and f_tl.size > 9:
            f_tl = font("DejaVuSans.ttf", f_tl.size - 1)
        lw = d.textlength(label, font=f_tl)
        cx = min(max(x, 28 + lw / 2), W - 28 - lw / 2)
        y = 312 if row == 0 else 346
        d.text((cx - lw / 2, y), label, font=f_tl, fill=INK)

    # ---- lead cards (6) ----
    margin, gap = 28, 16
    pw = (W - 2 * margin - 2 * gap) // 3          # 312
    ph = 142
    top = 366
    for i, (tag, color, head, sub_text, icon) in enumerate(LEADS):
        col, row = i % 3, i // 3
        x = margin + col * (pw + gap)
        y = top + row * (ph + 12)
        d.rectangle([x, y, x + pw, y + ph], fill=CARD, outline=RULE, width=2)
        d.rectangle([x, y, x + pw, y + 26], fill=color)
        d.text((x + pw // 2 - d.textlength(tag, font=F_TAG) // 2, y + 3),
               tag, font=F_TAG, fill=(255, 255, 255))
        tile = icon_tile(icon, color, 88, 66)
        img.paste(tile, (x + 10, y + 26 + (ph - 26 - 66) // 2), tile)
        tx = x + 106
        tw = pw - 106 - 10
        lines = wrap(d, head, F_HEAD, tw)[:3]
        hy = y + 26 + 8
        for line in lines:
            d.text((tx, hy), line, font=F_HEAD, fill=INK)
            hy += 22
        slines = wrap(d, sub_text, F_SUB, tw)[:2]
        for line in slines:
            d.text((tx, hy + 2), line, font=F_SUB, fill=MUTED)
            hy += 17

    # ---- more from the day ----
    more = "MORE FROM THE DAY — 30 STORIES"
    my = 670
    d.text((28, my), more, font=F_SECT_BIG, fill=INK)
    mw = d.textlength(more, font=F_SECT_BIG)
    d.line([(28 + mw + 12, my + 12), (W - 28, my + 12)], fill=RULE, width=2)

    # ---- story grid (30) ----
    gy = 696
    row_h, row_gap = 29, 1
    for i, (tag, color, head) in enumerate(GRID):
        col, row = i % 3, i // 3
        x = margin + col * (pw + gap)
        y = gy + row * (row_h + row_gap)
        d.text((x, y + 1), tag, font=F_GTAG, fill=color)
        tag_w = d.textlength(tag, font=F_GTAG)
        hx = x + max(tag_w, 0) + 8
        hw = x + pw - hx
        lines = wrap(d, head, F_GHEAD, hw)[:2]
        ly = y
        for line in lines:
            d.text((hx, ly), line, font=F_GHEAD, fill=INK)
            ly += 15

    # ---- footer markets ticker ----
    fy = 1002
    d.line([(28, fy), (W - 28, fy)], fill=INK, width=2)
    foot = ("MARKETS  ·  S&P 500 +1.6%  ·  Nasdaq +2.3%  ·  Nikkei +2.1%  ·  "
            "Gold +3.8%  ·  Brent −4.0%")
    fsize = 17
    f_foot = font("DejaVuSans.ttf", fsize)
    while d.textlength(foot, font=f_foot) > W - 56 and fsize > 13:
        fsize -= 1
        f_foot = font("DejaVuSans.ttf", fsize)
    d.text((W // 2 - d.textlength(foot, font=f_foot) // 2, fy + 5),
           foot, font=f_foot, fill=INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size, os.path.getsize(out), "bytes")
    print("layout bottoms: masthead 146, map 308, timeline 358, leads 662, more 690, grid",
          gy + 10 * row_h + 9 * row_gap, "footer 1024")


if __name__ == "__main__":
    main()
