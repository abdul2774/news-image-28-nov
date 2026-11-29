#!/usr/bin/env python3
"""Draw the news-image entry: one image summing up Saturday 28 November 2026.

Version 4 — polish pass on v3 (same structure, same 37 stories): the drone
burst reframed so it reads fully above the ground band, the Malinin skater
enlarged ~1.3x with heavier limbs, the Knesset scene given sun/clouds/
windows/steps/tree/bush and an unclipped flag, the numbers strip loosened,
and three also-on headlines expanded where the 330px column allowed
(16, 22, 31 — the rest have no room at 16px type). No story changes.
Original artwork, drawn from scratch with PIL. No photographs, no copied art.
Output: entry.png, 1024x1024, <=1 MiB.

37 verified stories (13 cards + 24 also-on). Date discipline: five stories
the v2 list carried as 28 Nov were re-verified against primary sources and
moved to the DATE CHECK box (German budget Fri 27, Kenya cult verdict Fri 27,
Pacific Archer Thu 26, US bank failure Fri 27, MSF Gaza strike Fri 27).
Stories: see STORIES.md.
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
NAVY = (20, 38, 74)
MAP_FILL = (196, 206, 218)
MAP_LINE = (150, 163, 176)

TAG_COLORS = {
    "OFFICIAL": (26, 60, 110),
    "CONFIRMED": (0, 128, 112),
    "REPORTED": (198, 132, 0),
    "CLAIM": (179, 39, 30),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    if not os.path.exists(path):
        path = os.path.join(FONT_DIR, "DejaVuSans.ttf")
    return ImageFont.truetype(path, size)


F_TOP = font("DejaVuSans-Bold.ttf", 11)
F_DATE = font("DejaVuSerif-Bold.ttf", 50)
F_SUB = font("DejaVuSans-Oblique.ttf", 15)
F_TL = font("DejaVuSans-Bold.ttf", 11)
F_SECT = font("DejaVuSans-Bold.ttf", 13)
F_CAT = font("DejaVuSans-Bold.ttf", 10)
F_CAT_SM = font("DejaVuSans-Bold.ttf", 9)
F_H1 = font("DejaVuSans-Bold.ttf", 20)
F_H2 = font("DejaVuSans-Bold.ttf", 16)
F_H3 = font("DejaVuSans-Bold.ttf", 13)
F_B1 = font("DejaVuSans.ttf", 12)
F_B2 = font("DejaVuSans.ttf", 11)
F_B3 = font("DejaVuSans.ttf", 10)
F_S1 = font("DejaVuSans.ttf", 10)
F_S2 = font("DejaVuSans.ttf", 9)
F_WHY = font("DejaVuSans-Oblique.ttf", 11)
F_WHYB = font("DejaVuSans-Bold.ttf", 11)
F_TAG = font("DejaVuSans-Bold.ttf", 10)
F_NUM = font("DejaVuSans-Bold.ttf", 22)
F_NLBL = font("DejaVuSans.ttf", 10)
F_NH = font("DejaVuSans-Bold.ttf", 13)
F_MAPT = font("DejaVuSans-Bold.ttf", 11)
F_MAPL = font("DejaVuSans.ttf", 9)
F_DC = font("DejaVuSans.ttf", 12)
F_DCB = font("DejaVuSans-Bold.ttf", 12)
F_HOW = font("DejaVuSans.ttf", 10)
F_AO = font("DejaVuSans-Bold.ttf", 16)
F_AO_SRC = font("DejaVuSans.ttf", 12)
F_AO_NUM = font("DejaVuSans.ttf", 13)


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


def vgrad(draw, x0, y0, x1, y1, c1, c2, steps=24):
    """Vertical gradient bands inside the box."""
    h = max(1, y1 - y0)
    for i in range(steps):
        t0 = i / steps
        t1 = (i + 1) / steps
        c = tuple(int(c1[k] + (c2[k] - c1[k]) * (t0 + t1) / 2) for k in range(3))
        draw.rectangle([x0, y0 + int(t0 * h), x1, y0 + int(t1 * h) + 1], fill=c)


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def badge_and_tag(draw, x, y, w, num, tag):
    """Number badge (top-left) + verification pill (top-right) over a scene."""
    cx, cy, r = x + 13, y + 13, 11
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK, outline=(255, 255, 255), width=2)
    t = str(num)
    draw.text((cx - draw.textlength(t, font=F_TAG) / 2, cy - 7), t, font=F_TAG, fill=(255, 255, 255))
    col = TAG_COLORS[tag]
    tw = draw.textlength(tag, font=F_TAG) + 12
    px0 = x + w - tw - 5
    draw.rounded_rectangle([px0, y + 5, px0 + tw, y + 22], radius=4, fill=col)
    draw.text((px0 + 6, y + 8), tag, font=F_TAG, fill=(255, 255, 255))


# ---------------------------------------------------------------- scenes
# Each scene fn takes (draw, x, y, w, h) and draws a full flat scene in the box.


def scene_taipei(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (168, 205, 225), (240, 232, 205))
    d.ellipse([x + w - 52, y + 8, x + w - 22, y + 38], fill=(255, 236, 170))
    # mountains
    d.polygon([(x, y + h), (x + w * 0.22, y + h * 0.45), (x + w * 0.42, y + h),
               (x + w * 0.55, y + h * 0.55), (x + w * 0.78, y + h), (x + w, y + h)],
              fill=(120, 158, 110))
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.62), (x + w * 0.55, y + h),
               (x + w * 0.75, y + h * 0.68), (x + w, y + h)], fill=(96, 132, 92))
    # Taipei 101: stacked tapering segments, scaled to fit the scene
    # (fixed 11px segments used to push the spire 30px above the scene box)
    cx = x + w * 0.52
    base = y + h
    seg_w = 74
    seg_h = max(6, (h - 34) // 8)
    for i in range(8):
        sw = seg_w - i * 6
        sy = base - (i + 1) * seg_h - 6
        d.polygon([(cx - sw / 2, sy + seg_h), (cx - sw / 2 + 4, sy),
                   (cx + sw / 2 - 4, sy), (cx + sw / 2, sy + seg_h)],
                  fill=(46, 110, 110) if i % 2 == 0 else (36, 92, 92))
        d.rectangle([cx - sw / 2 + 3, sy + 3, cx + sw / 2 - 3, sy + seg_h - 3],
                    outline=(180, 220, 210), width=1)
    # spire
    top = base - 8 * seg_h - 6
    d.line([(cx, top), (cx, top - 18)], fill=(46, 110, 110), width=4)
    d.ellipse([cx - 3, top - 22, cx + 3, top - 16], fill=(255, 236, 170))
    # podium buildings
    for bx, bw, bh in [(0.06, 0.13, 0.30), (0.22, 0.11, 0.22), (0.68, 0.12, 0.26), (0.84, 0.12, 0.20)]:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base], fill=(90, 100, 110))
        for wy in range(3):
            for wx in range(3):
                d.rectangle([x + w * bx + 4 + wx * (w * bw - 8) / 3,
                             base - h * bh + 4 + wy * 7,
                             x + w * bx + 8 + wx * (w * bw - 8) / 3,
                             base - h * bh + 8 + wy * 7], fill=(255, 236, 170))
    # birds
    for bx, by in [(0.18, 0.20), (0.30, 0.14), (0.82, 0.28)]:
        px, py = x + w * bx, y + h * by
        d.line([(px - 6, py), (px, py - 4), (px + 6, py)], fill=INK, width=2)


def scene_kunar(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (232, 196, 150), (244, 228, 200))
    d.polygon([(x, y + h), (x + w * 0.25, y + h * 0.42), (x + w * 0.5, y + h),
               (x + w * 0.72, y + h * 0.5), (x + w, y + h)], fill=(150, 118, 84))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(196, 164, 120))
    # school: white walls, red roof
    sx, sy, sw, sh = x + w * 0.10, y + h * 0.34, w * 0.44, h * 0.48
    d.polygon([(sx - 6, sy), (sx + sw / 2, sy - h * 0.16), (sx + sw + 6, sy)], fill=(179, 39, 30))
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(250, 248, 240), outline=INK, width=2)
    d.rectangle([sx + sw * 0.42, sy + sh * 0.55, sx + sw * 0.58, sy + sh], fill=(90, 60, 40))
    for wx in (0.12, 0.66):
        d.rectangle([sx + sw * wx, sy + sh * 0.18, sx + sw * (wx + 0.2), sy + sh * 0.42],
                    fill=(120, 170, 200), outline=INK, width=1)
    # ambulance: white van + red cross
    ax, ay, aw, ah = x + w * 0.60, y + h * 0.58, w * 0.32, h * 0.26
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([ax + aw * 0.72, ay + ah * 0.30, ax + aw, ay + ah], fill=(220, 230, 235), outline=INK, width=2)
    cx, cy = ax + aw * 0.34, ay + ah * 0.42
    d.rectangle([cx - 4, cy - 12, cx + 4, cy + 12], fill=RED)
    d.rectangle([cx - 12, cy - 4, cx + 12, cy + 4], fill=RED)
    for wx in (0.18, 0.78):
        d.ellipse([ax + aw * wx - 6, ay + ah - 2, ax + aw * wx + 6, ay + ah + 10],
                  fill=INK)
    # smoke plume above the school roof
    for i, (ox, oy, r) in enumerate([(0.42, 0.16, 9), (0.46, 0.10, 12), (0.50, 0.05, 14)]):
        d.ellipse([x + w * ox - r, y + h * oy - r, x + w * ox + r, y + h * oy + r],
                  fill=(200, 196, 188))


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 26, 51))
    for sx, sy in [(0.08, 0.15), (0.25, 0.08), (0.45, 0.18), (0.62, 0.07), (0.80, 0.14), (0.92, 0.06),
                   (0.15, 0.30), (0.55, 0.28), (0.72, 0.32), (0.35, 0.10)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(255, 255, 255))
    # moon (moved left of the explosion so the two no longer overlap)
    d.ellipse([x + w * 0.68, y + h * 0.03, x + w * 0.68 + 22, y + h * 0.03 + 22], fill=(240, 235, 200))
    # searchlight beams (kept inside the scene box: top x must stay >= 0)
    for bx, ang in [(0.20, -0.15), (0.55, 0.30)]:
        d.polygon([(x + w * bx, y + h), (x + w * (bx + ang), y + h * 0.08),
                   (x + w * (bx + ang + 0.10), y + h * 0.08)], fill=(240, 230, 160))
    # drones: dark silhouettes with red lights
    for dx, dy, s in [(0.18, 0.35, 1.0), (0.42, 0.22, 0.8), (0.66, 0.42, 1.1)]:
        px, py = x + w * dx, y + h * dy
        d.ellipse([px - 9 * s, py - 3, px + 9 * s, py + 3], fill=(10, 10, 14))
        d.line([(px - 14 * s, py - 2), (px + 14 * s, py - 2)], fill=(10, 10, 14), width=2)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    # ground band first, so the explosion sits fully above it
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(8, 14, 28))
    # explosion glow, fully above the ground band
    ex, ey = x + w * 0.80, y + h * 0.60
    d.ellipse([ex - 20, ey - 20, ex + 20, ey + 20], fill=(232, 126, 32))
    starburst(d, ex, ey, 17, 7, 8, (255, 200, 80))


def scene_victoria(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (150, 195, 225), (225, 235, 240))
    d.ellipse([x + w - 34, y + 6, x + w - 12, y + 28], fill=(255, 236, 170))
    # parliament: cream block, columns, dome
    px, py, pw, ph = x + w * 0.14, y + h * 0.34, w * 0.72, h * 0.46
    d.rectangle([px, py, px + pw, py + ph], fill=(238, 228, 200), outline=INK, width=2)
    for i in range(6):
        cx = px + pw * (0.10 + i * 0.16)
        d.rectangle([cx - 3, py + 4, cx + 3, py + ph - 4], fill=(255, 255, 255), outline=INK, width=1)
    d.pieslice([px + pw * 0.38, py - h * 0.20, px + pw * 0.62, py + h * 0.10], 180, 360,
               fill=(120, 140, 160), outline=INK, width=2)
    d.rectangle([px + pw * 0.46, py - h * 0.30, px + pw * 0.54, py - h * 0.18], fill=(120, 140, 160))
    # flag pole + Australian flag (blue, stars as dots)
    fx = x + w * 0.88
    d.line([(fx, py - h * 0.28), (fx, py + ph)], fill=INK, width=2)
    d.rectangle([fx, py - h * 0.28, fx + 22, py - h * 0.28 + 12], fill=(30, 60, 140))
    for sx, sy in [(4, 3), (10, 7), (16, 3), (7, 9)]:
        d.ellipse([fx + sx, py - h * 0.28 + sy, fx + sx + 2, py - h * 0.28 + sy + 2],
                  fill=(255, 255, 255))
    d.rectangle([x, y + h * 0.84, x + w, y + h], fill=(90, 150, 90))


def scene_myanmar(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (240, 180, 120), (250, 220, 170))
    d.ellipse([x + w * 0.78, y + h * 0.06, x + w * 0.78 + 20, y + h * 0.06 + 20],
              fill=(255, 220, 140))
    # golden-roofed hall: two tiered roofs, white walls
    hx, hy, hw = x + w * 0.18, y + h * 0.42, w * 0.64
    d.polygon([(hx, hy), (hx + hw / 2, hy - h * 0.18), (hx + hw, hy)], fill=(200, 150, 40))
    d.polygon([(hx + hw * 0.12, hy - h * 0.06), (hx + hw / 2, hy - h * 0.26),
               (hx + hw * 0.88, hy - h * 0.06)], fill=(220, 175, 50))
    d.rectangle([hx + hw * 0.06, hy, hx + hw * 0.94, hy + h * 0.36], fill=(250, 244, 230),
                outline=INK, width=2)
    for i in range(4):
        cx = hx + hw * (0.18 + i * 0.22)
        d.rectangle([cx - 2, hy + 3, cx + 2, hy + h * 0.36 - 3], fill=(180, 140, 60))
    # palm trees
    for tx in (0.06, 0.90):
        bx = x + w * tx
        d.line([(bx, y + h * 0.80), (bx + 3, y + h * 0.45)], fill=(90, 60, 30), width=3)
        for a in (-0.9, -0.45, 0, 0.45, 0.9):
            d.arc([bx - 12, y + h * 0.45 - 8 + a * 4, bx + 18, y + h * 0.45 + 8 + a * 4],
                  180 + a * 40, 360 + a * 40, fill=(60, 120, 60), width=2)
    d.rectangle([x, y + h * 0.84, x + w, y + h], fill=(170, 140, 90))


def scene_la(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (170, 205, 230), (240, 230, 210))
    d.ellipse([x + w - 36, y + 6, x + w - 14, y + 28], fill=(255, 240, 180))
    # downtown skyline
    base = y + h * 0.86
    towers = [(0.04, 0.10, 0.34), (0.16, 0.13, 0.48), (0.30, 0.11, 0.38),
              (0.43, 0.14, 0.58), (0.58, 0.12, 0.44), (0.72, 0.13, 0.36),
              (0.86, 0.11, 0.28)]
    for bx, bw, bh in towers:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                    fill=(90, 105, 125), outline=(60, 72, 90), width=1)
        for wy in range(int(h * bh // 9)):
            for wx in range(2):
                d.rectangle([x + w * bx + 3 + wx * (w * bw - 8) / 2,
                             base - h * bh + 4 + wy * 9,
                             x + w * bx + 6 + wx * (w * bw - 8) / 2,
                             base - h * bh + 7 + wy * 9], fill=(255, 236, 170))
    # cracked ground: zigzag fissure
    gy = y + h * 0.88
    pts = [(x, gy)]
    for i in range(1, 9):
        pts.append((x + w * i / 8, gy + (6 if i % 2 else -4)))
    pts.append((x + w, gy))
    d.line(pts, fill=(60, 40, 30), width=3)
    d.rectangle([x, gy + 4, x + w, y + h], fill=(180, 160, 130))
    # leaning palm
    px = x + w * 0.82
    d.line([(px, y + h), (px + 8, y + h * 0.62)], fill=(90, 60, 30), width=3)
    for a in (-0.8, -0.3, 0.3, 0.8):
        d.arc([px - 4, y + h * 0.62 - 6 + a * 3, px + 22, y + h * 0.62 + 6 + a * 3],
              200 + a * 30, 340 + a * 30, fill=(60, 120, 60), width=2)


def scene_macys(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (140, 190, 235), (225, 235, 245))
    # buildings along the bottom
    base = y + h
    for bx, bw, bh in [(0.02, 0.16, 0.30), (0.20, 0.14, 0.22), (0.36, 0.15, 0.28),
                       (0.53, 0.14, 0.20), (0.69, 0.14, 0.26), (0.85, 0.13, 0.22)]:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                    fill=(110, 120, 135), outline=(80, 88, 100), width=1)
        for wy in range(2):
            for wx in range(2):
                d.rectangle([x + w * bx + 3 + wx * (w * bw - 8) / 2,
                             base - h * bh + 4 + wy * 8,
                             x + w * bx + 6 + wx * (w * bw - 8) / 2,
                             base - h * bh + 7 + wy * 8], fill=(255, 236, 170))
    # balloons: red star, blue round, yellow round
    starburst(d, x + w * 0.24, y + h * 0.30, 20, 9, 5, (198, 40, 48))
    d.ellipse([x + w * 0.52 - 15, y + h * 0.14, x + w * 0.52 + 15, y + h * 0.14 + 26],
              fill=(40, 90, 180), outline=INK, width=1)
    d.ellipse([x + w * 0.80 - 12, y + h * 0.30, x + w * 0.80 + 12, y + h * 0.30 + 20],
              fill=(232, 180, 30), outline=INK, width=1)
    for bx, by in [(0.24, 0.44), (0.52, 0.32), (0.80, 0.44)]:
        d.line([(x + w * bx, y + h * by), (x + w * bx, y + h * 0.72)], fill=INK, width=1)
    # confetti
    for cx, cy, c in [(0.12, 0.18, RED), (0.38, 0.10, (40, 90, 180)), (0.66, 0.20, (232, 180, 30)),
                      (0.90, 0.12, (0, 128, 112)), (0.45, 0.52, RED), (0.70, 0.55, (40, 90, 180))]:
        d.rectangle([x + w * cx, y + h * cy, x + w * cx + 4, y + h * cy + 4], fill=c)


def scene_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
    # faint grid
    for gy in range(1, 4):
        d.line([(x + 4, y + h * gy / 4), (x + w - 4, y + h * gy / 4)], fill=(40, 52, 74), width=1)
    # dashed $60,000 line
    ly = y + h * 0.42
    for gx in range(0, w - 6, 10):
        d.line([(x + gx, ly), (x + gx + 6, ly)], fill=(150, 150, 150), width=1)
    d.text((x + 5, ly - 12), "$60,000", font=F_S2, fill=(200, 200, 200))
    # falling candles
    candles = [(0.10, 0.20, 0.34, 1), (0.24, 0.30, 0.40, -1), (0.38, 0.36, 0.50, 1),
               (0.52, 0.44, 0.56, -1), (0.66, 0.52, 0.66, -1), (0.80, 0.60, 0.78, -1)]
    for cx, top, bot, up in candles:
        px = x + w * cx
        col = (40, 180, 100) if up > 0 else (220, 60, 50)
        d.line([(px, y + h * (top - 0.05)), (px, y + h * (bot + 0.05))], fill=col, width=2)
        d.rectangle([px - 4, y + h * top, px + 4, y + h * bot], fill=col)
    # red down arrow
    ax, ay = x + w * 0.90, y + h * 0.70
    d.line([(ax, ay - 14), (ax, ay + 8)], fill=(220, 60, 50), width=4)
    d.polygon([(ax - 7, ay + 2), (ax + 7, ay + 2), (ax, ay + 14)], fill=(220, 60, 50))


def scene_houthi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
    for sx, sy in [(0.10, 0.12), (0.30, 0.06), (0.55, 0.14), (0.75, 0.08), (0.90, 0.18),
                   (0.20, 0.25), (0.45, 0.30), (0.65, 0.26)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(255, 255, 255))
    # city lights along the bottom
    base = y + h * 0.86
    for bx, bw, bh in [(0.02, 0.12, 0.10), (0.16, 0.10, 0.14), (0.28, 0.12, 0.08),
                       (0.42, 0.11, 0.12), (0.55, 0.12, 0.09), (0.69, 0.11, 0.13),
                       (0.82, 0.12, 0.10)]:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base], fill=(30, 34, 52))
        for wy in range(2):
            d.rectangle([x + w * bx + 3, base - h * bh + 3 + wy * 6,
                         x + w * bx + 6, base - h * bh + 6 + wy * 6], fill=(255, 220, 120))
    d.rectangle([x, base, x + w, y + h], fill=(10, 12, 24))
    # missile trail: white arc from lower right to upper left
    pts = []
    for t in range(21):
        f = t / 20
        pts.append((x + w * (0.82 - 0.55 * f), y + h * (0.80 - 0.62 * f * f)))
    d.line(pts, fill=(240, 240, 240), width=3)
    # intercept flash at the arc head
    fx, fy = x + w * 0.27, y + h * 0.18
    starburst(d, fx, fy, 18, 8, 8, (255, 200, 80))
    d.ellipse([fx - 8, fy - 8, fx + 8, fy + 8], fill=(255, 240, 180))
    # small interceptor streak
    d.line([(x + w * 0.10, y + h * 0.55), (fx - 8, fy + 6)], fill=(255, 200, 120), width=2)


def scene_knesset(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (170, 200, 225), (240, 236, 220))
    # sun top-left, clear of the flag and the tag (was top-right, hidden)
    d.ellipse([x + 30, y + 4, x + 50, y + 24], fill=(255, 240, 180))
    # clouds
    for cx, cy, cw in [(0.30, 0.05, 16), (0.62, 0.06, 16)]:
        d.ellipse([x + w * cx, y + h * cy, x + w * cx + cw, y + h * cy + 7],
                  fill=(255, 255, 255))
    # ground band first so the steps sit on top of it
    d.rectangle([x, y + h * 0.84, x + w, y + h], fill=(120, 150, 110))
    # Knesset: white block, columns, low dome
    px, py, pw, ph = x + w * 0.16, y + h * 0.36, w * 0.68, h * 0.44
    d.rectangle([px, py, px + pw, py + ph], fill=(245, 242, 232), outline=INK, width=2)
    for i in range(5):
        cx = px + pw * (0.12 + i * 0.19)
        d.rectangle([cx - 3, py + 4, cx + 3, py + ph - 4], fill=(255, 255, 255), outline=INK, width=1)
    # small windows between the columns
    for i in range(4):
        wx = px + pw * (0.215 + i * 0.19)
        d.rectangle([wx - 3, py + 8, wx + 3, py + 16], fill=(90, 110, 130))
    d.pieslice([px + pw * 0.40, py - h * 0.16, px + pw * 0.60, py + h * 0.08], 180, 360,
               fill=(150, 160, 175), outline=INK, width=2)
    # steps up to the entrance
    d.rectangle([px + pw * 0.36, py + ph, px + pw * 0.64, py + ph + 3], fill=(210, 205, 190))
    d.rectangle([px + pw * 0.30, py + ph + 3, px + pw * 0.70, py + ph + 6], fill=(190, 185, 170))
    # tree on the left, bush on the right
    tx = x + w * 0.06
    d.line([(tx, y + h * 0.84), (tx, y + h * 0.62)], fill=(90, 60, 30), width=3)
    d.ellipse([tx - 8, y + h * 0.54, tx + 8, y + h * 0.66], fill=(60, 120, 60))
    bx = x + w * 0.93
    d.ellipse([bx - 9, y + h * 0.76, bx + 9, y + h * 0.86], fill=(70, 130, 70))
    # Israeli flag on a pole beside the building, hung BELOW the tag pill
    # (a tall pole put the flag behind the REPORTED pill, invisible)
    fx = x + w * 0.84
    d.line([(fx, py + 2), (fx, py + ph)], fill=INK, width=2)
    d.rectangle([fx, py + 2, fx + 20, py + 16], fill=(255, 255, 255),
                outline=INK, width=1)
    d.line([(fx, py + 5), (fx + 20, py + 5)], fill=(30, 80, 180), width=2)
    d.line([(fx, py + 13), (fx + 20, py + 13)], fill=(30, 80, 180), width=2)
    d.text((fx + 7, py + 7), "*", font=F_B3, fill=(30, 80, 180))


def scene_peru(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (150, 190, 220), (230, 235, 225))
    for cx, cy in [(0.20, 0.18), (0.55, 0.10), (0.85, 0.22)]:
        d.ellipse([x + w * cx, y + h * cy, x + w * cx + 26, y + h * cy + 10], fill=(255, 255, 255))
    d.polygon([(x, y + h), (x + w * 0.28, y + h * 0.40), (x + w * 0.55, y + h),
               (x + w * 0.75, y + h * 0.48), (x + w, y + h)], fill=(80, 130, 80))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.58), (x + w * 0.62, y + h),
               (x + w * 0.85, y + h * 0.62), (x + w, y + h)], fill=(60, 105, 65))
    d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(120, 100, 70))
    # helicopter: body, tail, rotor, skids
    hx, hy = x + w * 0.42, y + h * 0.30
    d.ellipse([hx - 16, hy - 8, hx + 16, hy + 8], fill=(200, 60, 50), outline=INK, width=2)
    d.polygon([(hx + 14, hy - 2), (hx + 34, hy - 6), (hx + 34, hy + 2), (hx + 14, hy + 4)],
              fill=(200, 60, 50), outline=INK, width=1)
    d.ellipse([hx + 32, hy - 8, hx + 38, hy + 4], fill=(200, 60, 50), outline=INK, width=1)
    d.line([(hx - 22, hy - 12), (hx + 22, hy - 12)], fill=INK, width=3)
    d.line([(hx - 8, hy - 12), (hx - 8, hy - 8)], fill=INK, width=2)
    d.line([(hx + 8, hy - 12), (hx + 8, hy - 8)], fill=INK, width=2)
    d.ellipse([hx - 10, hy + 8, hx + 10, hy + 14], fill=(255, 255, 255), outline=INK, width=1)
    d.rectangle([hx - 3, hy - 2, hx + 3, hy + 4], fill=(255, 255, 255))
    d.rectangle([hx - 7, hy, hx + 7, hy + 2], fill=(255, 255, 255))
    d.line([(hx - 12, hy + 16), (hx + 12, hy + 16)], fill=INK, width=2)


def scene_kamchatka(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (140, 150, 165), (210, 205, 195))
    # volcano cone with snow cap
    vx, vy, vw = x + w * 0.20, y + h * 0.78, w * 0.60
    d.polygon([(vx, vy), (vx + vw / 2, y + h * 0.16), (vx + vw, vy)], fill=(90, 70, 60))
    d.polygon([(vx + vw * 0.38, y + h * 0.30), (vx + vw / 2, y + h * 0.16),
               (vx + vw * 0.62, y + h * 0.30)], fill=(255, 255, 255))
    # smoke plume
    for i, (ox, oy, r) in enumerate([(0.50, 0.12, 7), (0.53, 0.05, 9), (0.47, 0.00, 7)]):
        d.ellipse([x + w * ox - r, y + h * oy - r, x + w * ox + r, y + h * oy + r],
                  fill=(180, 178, 172))
    # second ridge
    d.polygon([(x, y + h), (x + w * 0.15, y + h * 0.62), (x + w * 0.30, y + h)], fill=(70, 75, 80))
    d.polygon([(x + w * 0.78, y + h), (x + w * 0.90, y + h * 0.60), (x + w, y + h)],
              fill=(70, 75, 80))
    d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(60, 62, 66))


def scene_malinin(d, x, y, w, h):
    vgrad(d, x, y, x + w, y + h, (60, 70, 95), (30, 36, 60))
    # arena light dots
    for lx in range(6):
        d.ellipse([x + w * (0.08 + lx * 0.17), y + h * 0.08,
                   x + w * (0.08 + lx * 0.17) + 4, y + h * 0.08 + 4], fill=(255, 240, 180))
    # ice rink
    d.ellipse([x + w * 0.06, y + h * 0.42, x + w * 0.94, y + h * 0.96], fill=(190, 220, 240))
    d.ellipse([x + w * 0.30, y + h * 0.58, x + w * 0.70, y + h * 0.82],
              outline=(255, 255, 255), width=2)
    d.line([(x + w * 0.06, y + h * 0.69), (x + w * 0.94, y + h * 0.69)], fill=(255, 255, 255), width=2)
    # skater silhouette mid-spin, enlarged ~1.3x with heavier limbs so it
    # reads at thumbnail size; centred left of the CONFIRMED pill
    sx, sy = x + w * 0.44, y + h * 0.54
    s = 1.3
    d.ellipse([sx - 6, sy - 22 * s, sx + 6, sy - 10 * s], fill=INK)
    d.line([(sx, sy - 10 * s), (sx - 2, sy + 6 * s)], fill=INK, width=5)
    d.line([(sx - 1, sy - 8 * s), (sx - 16 * s, sy - 16 * s)], fill=INK, width=4)
    d.line([(sx - 1, sy - 8 * s), (sx + 14 * s, sy - 14 * s)], fill=INK, width=4)
    d.line([(sx - 2, sy + 6 * s), (sx - 12 * s, sy + 18 * s)], fill=INK, width=4)
    d.line([(sx - 2, sy + 6 * s), (sx + 10 * s, sy - 2 * s)], fill=INK, width=4)
    # motion streak
    d.arc([sx - 26 * s, sy - 6, sx + 26 * s, sy + 22], 200, 340, fill=(255, 255, 255), width=2)


# ---------------------------------------------------------------- map data
# Continent outlines as (name, [(lon, lat), ...]) — one record per line.
CONTINENTS = [
    ("N America", [(-168, 66), (-150, 70), (-140, 70), (-128, 71), (-115, 73), (-100, 73), (-90, 74), (-82, 72), (-76, 62), (-68, 58), (-60, 52), (-55, 47), (-60, 45), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-88, 29), (-91, 19), (-95, 16), (-100, 18), (-105, 23), (-110, 24), (-114, 29), (-120, 34), (-124, 42), (-124, 48), (-130, 55), (-140, 60), (-150, 61), (-158, 58), (-165, 60)]),
    ("S America", [(-79, 9), (-77, 4), (-75, 0), (-70, -3), (-60, 0), (-52, 4), (-44, 0), (-38, -5), (-35, -8), (-37, -13), (-40, -20), (-48, -27), (-53, -33), (-58, -38), (-65, -41), (-68, -47), (-70, -54), (-73, -50), (-73, -40), (-72, -30), (-70, -20), (-75, -15), (-80, -6), (-81, 0)]),
    ("Europe", [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (0, 49), (3, 51), (5, 53), (8, 55), (10, 57), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (32, 70), (40, 68), (44, 66), (48, 60), (44, 55), (40, 50), (35, 48), (30, 46), (28, 44), (23, 40), (20, 40), (16, 42), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36)]),
    ("Africa", [(-17, 15), (-16, 21), (-10, 29), (-5, 35), (0, 36), (10, 37), (15, 32), (20, 32), (25, 32), (30, 31), (33, 28), (35, 28), (38, 22), (40, 15), (43, 12), (48, 11), (51, 10), (46, 5), (44, 0), (41, -5), (40, -10), (36, -18), (33, -25), (29, -31), (26, -34), (20, -35), (17, -32), (15, -27), (13, -18), (12, -12), (13, -5), (12, 0), (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 12)]),
    ("Asia", [(38, 68), (44, 68), (50, 69), (58, 69), (66, 70), (72, 72), (80, 73), (90, 75), (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (158, 69), (162, 66), (170, 66), (178, 65), (170, 60), (162, 58), (158, 52), (150, 48), (142, 50), (140, 44), (138, 38), (132, 34), (129, 32), (127, 35), (122, 31), (120, 25), (116, 20), (110, 18), (108, 12), (105, 9), (103, 7), (100, 8), (98, 12), (95, 16), (92, 21), (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 12), (73, 18), (70, 21), (66, 25), (62, 25), (58, 26), (54, 27), (52, 29), (50, 30), (48, 30), (46, 32), (44, 36), (42, 40), (40, 44), (38, 46), (36, 44), (34, 42), (32, 40), (30, 38), (28, 37), (30, 41), (33, 44), (36, 45), (38, 48), (40, 52), (42, 56), (44, 60), (42, 64), (40, 66)]),
    ("Australia", [(114, -22), (113, -26), (115, -31), (115, -35), (118, -35), (122, -34), (126, -32), (129, -32), (132, -32), (135, -35), (137, -35), (140, -38), (143, -39), (146, -39), (149, -37), (151, -34), (153, -30), (153, -27), (151, -24), (149, -20), (146, -19), (143, -15), (142, -11), (141, -13), (138, -15), (136, -15), (135, -12), (132, -12), (130, -13), (127, -14), (124, -16), (122, -18), (119, -20), (116, -21)]),
]

# (number, lon, lat, legend label) — pin 8 (markets) has no geography.
MAP_PINS = [
    (1, 121, 25, "Taipei"), (2, 71, 35, "Kunar"), (3, 37, 56, "Moscow"),
    (4, 145, -38, "Melbourne"), (5, 97, 19, "Moe Bye"), (6, -118, 34, "Los Angeles"),
    (7, -74, 41, "New York"), (9, 47, 25, "Riyadh"), (10, 35, 32, "Jerusalem"),
    (11, -74, -12, "Peru"), (12, 158, 53, "Kamchatka"), (13, 139, 36, "Tokyo"),
]

# ---------------------------------------------------------------- cards
# (num, tag, category, headline, body, source line, why-it-matters or None,
#  scene fn, big?)
CARDS = [
    (1, "CONFIRMED", "TAIPEI · EAST ASIA · ELECTION",
     "KMT keeps Taipei; DPP nearly doubles its posts",
     "KMT holds Taipei & New Taipei; nuclear vote too. 33 Chinese warplanes and 8 warships near Taiwan on vote day.",
     "08:00 UTC polls close · AP · Reuters",
     "WHY IT MATTERS KMT keeps the capital; DPP gains still shift the balance.",
     scene_taipei, True),
    (2, "CONFIRMED", "KUNAR · S. ASIA · BLAST",
     "Blast beside an Afghan school kills 10",
     "Mostly students; ~110 wounded. Explosives store blew up, officials say.",
     "04:33 UTC · AP · Reuters",
     "WHY IT MATTERS Officials blame carelessness.",
     scene_kunar, True),
    (3, "CLAIM", "MOSCOW · EUROPE · DRONE CLAIM",
     "Russia says it downed 1,246 Ukrainian drones",
     "Record claim; Kyiv says 162 launched, 141 downed. Kyiv says it hit three refineries.",
     "Reuters · RFE/RL",
     "WHY IT MATTERS Kyiv hit three refineries in reply.",
     scene_drones, True),
    (4, "CONFIRMED", "MELBOURNE · OCEANIA · ELECTION",
     "Conservatives end 12 years of Labor rule",
     "Coalition wins a majority; Jess Wilson to be premier.",
     "09:30 UTC concession · Reuters · ABC",
     None, scene_victoria, False),
    (5, "REPORTED", "MOE BYE · SE ASIA · WAR",
     "Myanmar wedding air strike: 21 dead",
     "Army bombs a wedding in Moe Bye; 30 dead in all.",
     "AFP · Al Jazeera",
     None, scene_myanmar, False),
    (6, "CONFIRMED", "LOS ANGELES · N. AMERICA · QUAKE",
     "M5.0 quake shakes Los Angeles",
     "Strongest there in 12 years, USGS. Glass shatters at LAX.",
     "17:30 UTC · USGS · NBC",
     None, scene_la, False),
    (7, "CONFIRMED", "NEW YORK · N. AMERICA · PARADE",
     "Macy's 100th parade marches, 2 days late",
     "First weather-delayed repeat; storm put it off 2 days.",
     "13:30 UTC · CBS New York · ABC",
     None, scene_macys, False),
    (8, "CONFIRMED", "MARKETS · CRYPTO",
     "Bitcoin slips below $60,000",
     "BTC ~$59,700, down 26% in Nov. Record $5.78bn ETF outflows.",
     "crypto.news · Finnhub",
     None, scene_bitcoin, False),
    (9, "REPORTED", "RIYADH · MIDDLE EAST · WAR",
     "Saudi intercepts Houthi missile",
     "Saudi stops a cruise missile; third type in 72 hours.",
     "01:24 UTC · Anadolu · AFP",
     None, scene_houthi, False),
    (10, "REPORTED", "JERUSALEM · MIDDLE EAST · POLITICS",
     "Netanyahu offers Eisenkot first PM turn",
     "Rotation unity deal offered; no answer yet.",
     "AP · Times of Israel",
     None, scene_knesset, False),
    (11, "REPORTED", "VRAEM · S. AMERICA · CRASH",
     "Peru helicopter crash kills eight",
     "Air Force helo crashes on a rescue mission; pilot sole survivor.",
     "Reuters",
     None, scene_peru, False),
    (12, "REPORTED", "KAMCHATKA · RUSSIA · QUAKE",
     "M6.7 quake hits Kamchatka",
     "Deep quake off Russia's far east. No immediate damage reported.",
     "The Brief Daily",
     None, scene_kamchatka, False),
    (13, "CONFIRMED", "TOKYO · EAST ASIA · SPORT",
     "Malinin wins NHK Trophy",
     "Ilia Malinin takes the men's event; Mone Chiba second.",
     "AP",
     None, scene_malinin, False),
]

# (num, place, place colour, headline, source) — 24 more stories.
# Headlines are kept short on purpose: each line must fit its 330px column.
ALSO_ON = [
    (14, "KYIV", (30, 60, 140), "Holodomor marked", "Ukrinform"),
    (15, "HONDURAS", (150, 60, 60), "Bus kills 9", "Reuters"),
    (16, "ALGIERS", (120, 90, 30), "24m vote, local polls", "APS"),
    (17, "QATAR", (0, 128, 112), "Russell takes pole", "F1.com"),
    (18, "LONDON", (90, 60, 140), "All Blacks win", "Reuters"),
    (19, "DR CONGO", (40, 140, 90), "175,000 flee", "Actualite"),
    (20, "CANARY", (198, 92, 20), "8 bodies on boat", "horizon"),
    (21, "PERU", (180, 80, 120), "El Niño floods strike", "horizon"),
    (22, "SPAIN", (198, 12, 48), "Vote called for Sunday", "AP"),
    (23, "WASHINGTON", (30, 60, 140), "Trump holds on", "AP"),
    (24, "PARIS", (90, 90, 180), "S&P keeps France", "thehear"),
    (25, "BEIRUT", (0, 130, 130), "UN troops set to leave", "TFI"),
    (26, "GENEVA", (0, 128, 112), "UN warns of hunger", "TFI"),
    (27, "TIRANA", (160, 40, 40), "Protests turn violent", "Brief"),
    (28, "PENTAGON", (40, 40, 40), "USAF cloud hit", "Reuters"),
    (29, "WWE", (150, 90, 160), "Bronson Reed dies, 38", "WWE"),
    (30, "WELLINGTON", (20, 120, 80), "Election tied", "AP"),
    (31, "BISSAU", (120, 90, 30), "Junta delays 2028 vote", "AP"),
    (32, "YEMEN", (150, 60, 60), "Ship hijacked", "ME Forum"),
    (33, "TEHRAN", (90, 120, 30), "Rial nears 3m", "ME Forum"),
    (34, "MUMBAI", (220, 110, 0), "Sensex falls", "oneturn"),
    (35, "UK", (40, 80, 160), "AI breakthroughs alarm", "thehear"),
    (36, "ROME", (0, 130, 90), "Italy rebukes Kyiv", "thehear"),
    (37, "THE HAGUE", (230, 120, 20), "Yeşilgöz stays", "thehear"),
]

NUMBERS = [
    ("1,246", "drones Russia says it downed — CLAIM"),
    ("10 dead", "110 hurt in the Kunar school blast"),
    ("M5.0", "LA quake, strongest in 12 years"),
    ("24m", "Algerians vote in local polls"),
]

TIMELINE_TEXT = ("SATURDAY IN UTC — 01:24 Houthi missile intercepted · 04:33 Kunar blast · "
                 "08:00 Taiwan polls close · 09:30 Victoria concession · "
                 "13:30 Macy's parade · 17:30 LA quake")

DATE_CHECK = ("DATE CHECK — Other days' news, left out: German budget (Fri 27) · "
              "Kenya cult verdict (Fri 27) · Pacific Archer (Thu 26) · "
              "US bank failure (Fri 27) · MSF Gaza strike (Fri 27) · "
              "Black Friday (Fri 27) · Spain votes (Sun 29).")

HOW_SURE = ("HOW SURE: OFFICIAL an authority's word · CONFIRMED 2+ outlets · "
            "REPORTED witnesses or one outlet · CLAIM one side, unverified · "
            "All art drawn in code · No market moves on a Saturday")


# ---------------------------------------------------------------- rendering

def draw_card(d, img, x, y, w, h, card):
    num, tag, cat, head, body, src, why, scene_fn, big = card
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2)
    if big:
        scene_h = 92 if w > 500 else 78
        head_fnt, body_fnt, src_fnt, cat_fnt = (
            (F_H1, F_B1, F_S1, F_CAT) if w > 500 else (F_H2, F_B2, F_S1, F_CAT))
        head_lead, body_lead = (22, 14) if w > 500 else (18, 11)
    else:
        scene_h = 56
        head_fnt, body_fnt, src_fnt, cat_fnt = F_H3, F_B3, F_S2, F_CAT_SM
        head_lead, body_lead = 14, 11
    # Render the scene onto its own layer and paste it: this clips any
    # scene element that overshoots the scene box (a searchlight beam in
    # scene_drones used to bleed 47px left into the neighbouring card and
    # cover the CONFIRMED badge's final letter).
    scene_img = Image.new("RGB", (w - 4, scene_h), CARD)
    sd = ImageDraw.Draw(scene_img)
    scene_fn(sd, 0, 0, w - 4, scene_h)
    img.paste(scene_img, (x + 2, y + 2))
    badge_and_tag(d, x + 2, y + 2, w - 4, num, tag)
    ty = y + scene_h + 6
    d.text((x + 8, ty), cat, font=cat_fnt, fill=MUTED)
    ty += 13 if not big else 15
    hlines = wrap(d, head, head_fnt, w - 16)
    if len(hlines) > 2:
        print("WARN head>2 lines card", num, hlines)
    for line in hlines[:2]:
        d.text((x + 8, ty), line, font=head_fnt, fill=INK)
        ty += head_lead
    blines = wrap(d, body, body_fnt, w - 16)
    if len(blines) > 2:
        print("WARN body>2 lines card", num, blines)
    for line in blines[:2]:
        d.text((x + 8, ty), line, font=body_fnt, fill=MUTED)
        ty += body_lead
    if why:
        d.text((x + 8, ty), why, font=F_WHY, fill=INK)
        ty += 12
    d.text((x + 8, max(ty, y + h - 13)), src, font=src_fnt, fill=MUTED)


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED · pins = picture numbers", font=F_MAPT, fill=INK)
    mx0, my0, mw, mh = x + 12, y + 22, w - 24, 168

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360.0 * mw, my0 + (75 - lat) / 130.0 * mh)

    for _name, poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=MAP_FILL, outline=MAP_LINE)
    pin_fnt = font("DejaVuSans-Bold.ttf", 8)
    for num, lon, lat, _lbl in MAP_PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=2)
        t = str(num)
        d.text((px - d.textlength(t, font=pin_fnt) / 2, py - 5), t, font=pin_fnt,
               fill=(255, 255, 255))
    px, py = mx0 + mw - 10, my0 + mh - 8
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=2)
    d.text((px - 2, py - 5), "8", font=pin_fnt, fill=(255, 255, 255))
    leg1 = "1 Taipei · 2 Kunar · 3 Moscow · 4 Melbourne · 5 Moe Bye · 6 LA · 7 New York"
    leg2 = "8 Markets · 9 Riyadh · 10 Jerusalem · 11 Peru · 12 Kamchatka · 13 Tokyo"
    for leg, ly in ((leg1, my0 + mh + 4), (leg2, my0 + mh + 15)):
        f_leg = F_MAPL
        while d.textlength(leg, font=f_leg) > w - 16 and f_leg.size > 8:
            f_leg = font("DejaVuSans.ttf", f_leg.size - 1)
        d.text((x + 8, ly), leg, font=f_leg, fill=MUTED)


def draw_numbers(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.text((x + 12, y + 8), "THE DAY IN NUMBERS", font=F_NH, fill=(255, 255, 255))
    cells = [(x + 12, y + 32), (x + 186, y + 32), (x + 12, y + 90), (x + 186, y + 90)]
    for (cx, cy), (big, lbl) in zip(cells, NUMBERS):
        d.text((cx, cy), big, font=F_NUM, fill=(255, 255, 255))
        ll = wrap(d, lbl, F_NLBL, 170)
        ly = cy + 27
        for line in ll[:2]:
            d.text((cx, ly), line, font=F_NLBL, fill=(200, 210, 225))
            ly += 12


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top bar ----
    d.rectangle([0, 0, W, 20], fill=NAVY)
    d.text((8, 4), "THE WORLD IN ONE DAY", font=F_TOP, fill=(255, 255, 255))
    right = "37 STORIES · 12 REGIONS · 13 DRAWN SCENES · ALL FROM SAT 28 NOV 2026"
    d.text((W - 8 - d.textlength(right, font=F_TOP), 4), right, font=F_TOP, fill=(255, 255, 255))

    # ---- masthead ----
    date = "Saturday 28 November 2026"
    d.text((W // 2 - d.textlength(date, font=F_DATE) // 2, 22), date, font=F_DATE, fill=INK)
    sub = ("Taiwan and Victoria vote, a blast beside an Afghan school kills 10, "
           "Russia claims 1,246 drones downed")
    f_sub = F_SUB
    while d.textlength(sub, font=f_sub) > W - 16 and f_sub.size > 12:
        f_sub = font("DejaVuSans-Oblique.ttf", f_sub.size - 1)
    d.text((W // 2 - d.textlength(sub, font=f_sub) // 2, 78), sub, font=f_sub, fill=RED)

    # ---- UTC timeline bar ----
    d.rectangle([8, 98, W - 8, 118], fill=NAVY)
    f_tl = F_TL
    while d.textlength(TIMELINE_TEXT, font=f_tl) > W - 32 and f_tl.size > 9:
        f_tl = font("DejaVuSans-Bold.ttf", f_tl.size - 1)
    d.text((W // 2 - d.textlength(TIMELINE_TEXT, font=f_tl) // 2, 103),
           TIMELINE_TEXT, font=f_tl, fill=(255, 255, 255))

    # ---- Row A: big card 1 + map ----
    draw_card(d, img, 8, 124, 640, 188, CARDS[0])
    draw_map(d, 656, 124, 360, 216)

    # ---- Row B: big cards 2-3 + numbers ----
    draw_card(d, img, 8, 318, 320, 180, CARDS[1])
    draw_card(d, img, 336, 318, 320, 180, CARDS[2])
    draw_numbers(d, 656, 346, 360, 152)

    # ---- Rows C/D: small cards 4-13 ----
    for i in range(5):
        draw_card(d, img, 8 + i * 203, 504, 195, 136, CARDS[3 + i])
        draw_card(d, img, 8 + i * 203, 646, 195, 136, CARDS[8 + i])

    # ---- also on ----
    hdr = "ALSO ON SATURDAY 28 NOVEMBER — 24 MORE STORIES, EACH ITS SOURCE"
    d.text((8, 788), hdr, font=F_SECT, fill=INK)
    hw = d.textlength(hdr, font=F_SECT)
    d.line([(8 + hw + 12, 796), (W - 8, 796)], fill=RULE, width=2)
    col_x = [8, 347, 686]
    for i, (num, place, color, head, src) in enumerate(ALSO_ON):
        col, row = i % 3, i // 3
        x = col_x[col]
        yy = 806 + row * 18
        d.text((x, yy), str(num), font=F_AO_NUM, fill=MUTED)
        nx = x + d.textlength(str(num) + " ", font=F_AO_NUM)
        d.text((nx, yy), place + " ", font=F_AO, fill=color)
        px = nx + d.textlength(place + " ", font=F_AO)
        d.text((px, yy), head + " ", font=F_AO, fill=INK)
        hx = px + d.textlength(head + " ", font=F_AO)
        d.text((hx, yy + 2), "(" + src + ")", font=F_AO_SRC, fill=MUTED)
        total = (d.textlength(str(num) + " ", font=F_AO_NUM)
                 + d.textlength(place + " " + head + " ", font=F_AO)
                 + d.textlength("(" + src + ")", font=F_AO_SRC))
        if total > 330:
            print("WARN also-on too wide:", num, place, head, "width", round(total))

    # ---- DATE CHECK ----
    d.rectangle([8, 956, W - 8, 990], outline=RED, width=2, fill=(255, 248, 246))
    dc_lines = wrap(d, DATE_CHECK, F_DC, W - 32)
    dy = 960
    for line in dc_lines:
        d.text((14, dy), line, font=F_DC, fill=INK)
        dy += 15

    # ---- HOW SURE footer ----
    d.text((W // 2 - d.textlength(HOW_SURE, font=F_HOW) // 2, 996),
           HOW_SURE, font=F_HOW, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
