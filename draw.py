#!/usr/bin/env python3
"""Draw the news-image entry: one image summing up Saturday 28 November 2026.

Original artwork, drawn from scratch with PIL. No photographs, no copied art.
Output: entry.png, 1024x1024, well under 1 MiB.

Stories (all verified as happening / first reported on 28 Nov 2026):
 1. MARKETS  - Bitcoin slips below $60,000 (BTC ~$59,700, -26% in Nov;
               record $5.78bn ETF outflows; SOL ~$70)
 2. ASIA     - Taiwan local elections: KMT holds Taipei & New Taipei
 3. DISASTER - Blast beside an Afghan school in Kunar kills 10, ~110 wounded
 4. MIDDLE EAST - US disables the ship Pacific Archer at the Iran blockade
 5. EUROPE   - Spain heads to a snap election (votes Sunday; right leads polls)
 6. AFRICA   - Kenya: pastor Paul Mackenzie guilty of 123 more deaths
Footer ticker: markets close of 28 Nov 2026 (S&P, Nasdaq, Nikkei, gold, Brent).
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

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    if not os.path.exists(path):
        path = os.path.join(FONT_DIR, "DejaVuSans.ttf")
    return ImageFont.truetype(path, size)


F_SERIF_BOLD = font("DejaVuSerif-Bold.ttf", 54)
F_KICKER = font("DejaVuSans-Bold.ttf", 24)
F_SUBLINE = font("DejaVuSans-Oblique.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 27)
F_SUB = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 20)
F_TINY = font("DejaVuSans-Bold.ttf", 16)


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
    draw.text((cx - 76, cy + 12), "$60,000", font=F_TINY, fill=MUTED)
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


PANELS = [
    ("MARKETS", (179, 39, 30), "BITCOIN SLIPS BELOW $60,000",
     "BTC ~$59,700, down 26% in Nov. Record $5.78bn ETF outflows. SOL ~$70.",
     icon_chart),
    ("ASIA", (38, 110, 140), "TAIWAN VOTES, OPPOSITION HOLDS TAIPEI",
     "KMT keeps Taipei & New Taipei; ruling party gains seats; nuclear vote too.",
     icon_ballot),
    ("DISASTER", (198, 92, 20), "BLAST BESIDE AFGHAN SCHOOL KILLS 10",
     "Mostly students; about 110 wounded in Kunar province.",
     icon_school),
    ("MIDDLE EAST", (0, 128, 112), "US DISABLES SHIP AT IRAN BLOCKADE",
     "US strike stops the Palau-flagged Pacific Archer in the Gulf of Oman.",
     icon_ship),
    ("EUROPE", (104, 74, 150), "SPAIN HEADS TO SNAP ELECTION",
     "Voters go to the polls Sunday; the right leads in final polls.",
     icon_flag_ballot),
    ("AFRICA", (46, 125, 50), "KENYA PASTOR GUILTY OF 123 MORE DEATHS",
     "Cult leader Paul Mackenzie convicted over the Shakahola deaths.",
     icon_scales),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2 - d.textlength("T H E   W O R L D   I N   O N E   D A Y", font=F_KICKER) // 2, 26),
           "T H E   W O R L D   I N   O N E   D A Y", font=F_KICKER, fill=RED)
    date = "SATURDAY 28 NOVEMBER 2026"
    d.text((W // 2 - d.textlength(date, font=F_SERIF_BOLD) // 2, 58),
           date, font=F_SERIF_BOLD, fill=INK)
    d.line([(28, 132), (W - 28, 132)], fill=INK, width=4)
    d.line([(28, 140), (W - 28, 140)], fill=INK, width=2)
    sub = "Six stories that defined the day"
    d.text((W // 2 - d.textlength(sub, font=F_SUBLINE) // 2, 152),
           sub, font=F_SUBLINE, fill=MUTED)

    # ---- grid of panels ----
    margin, gap = 28, 16
    pw = (W - 2 * margin - 2 * gap) // 3          # 312
    ph = 361
    top = 196
    for i, (tag, color, head, sub_text, icon) in enumerate(PANELS):
        col, row = i % 3, i // 3
        x = margin + col * (pw + gap)
        y = top + row * (ph + gap)
        d.rectangle([x, y, x + pw, y + ph], fill=CARD, outline=RULE, width=2)
        # tag bar
        d.rectangle([x, y, x + pw, y + 34], fill=color)
        d.text((x + pw // 2 - d.textlength(tag, font=F_TAG) // 2, y + 6),
               tag, font=F_TAG, fill=(255, 255, 255))
        # icon
        icon(d, x + pw // 2, y + 34 + 56, color)
        # headline
        lines = wrap(d, head, F_HEAD, pw - 24)
        hy = y + 34 + 112
        hy = draw_centered(d, x + pw // 2, hy, lines, F_HEAD, INK, 31)
        # sub-label
        slines = wrap(d, sub_text, F_SUB, pw - 24)
        draw_centered(d, x + pw // 2, hy + 10, slines, F_SUB, MUTED, 25)

    # ---- footer markets ticker ----
    fy = top + 2 * ph + gap + 14
    d.line([(28, fy), (W - 28, fy)], fill=INK, width=2)
    foot = ("MARKETS  ·  S&P 500 +1.6%  ·  Nasdaq +2.3%  ·  Nikkei +2.1%  ·  "
            "Gold +3.8%  ·  Brent −4.0%")
    fsize = 20
    f_foot = font("DejaVuSans.ttf", fsize)
    while d.textlength(foot, font=f_foot) > W - 56 and fsize > 13:
        fsize -= 1
        f_foot = font("DejaVuSans.ttf", fsize)
    d.text((W // 2 - d.textlength(foot, font=f_foot) // 2, fy + 12),
           foot, font=f_foot, fill=INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
