# -*- coding: utf-8 -*-
"""Render the Friday 27 November 2026 front page, 1024x1024.

Layout follows the winning-formula guide: dense newspaper front page,
three tiers (3 big cards, 10 small cards, 19 one-line briefs), and the
four-piece set (map, UTC timeline, DATE CHECK box, credibility tags).
All drawing is flat vector shapes with Pillow; fonts are loaded from fonts/ when present, otherwise from the system
DejaVu installation; the bundled copies are the system DejaVu files,
so both paths render identically.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import stories

W, H = 1024, 1024
CREAM = (247, 242, 231)
INK = (18, 35, 58)
RED = (192, 39, 31)
DARKRED = (140, 28, 22)
GREEN = (30, 122, 52)
GREY = (110, 110, 105)
LIGHT = (216, 205, 184)
BLUE = (46, 74, 102)
GOLD = (185, 168, 143)

FONT_DIR = os.path.join(HERE, "fonts")
SYS_FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    if not os.path.exists(path):
        path = os.path.join(SYS_FONT_DIR, name)
    return ImageFont.truetype(path, size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans-Bold.ttf"
SANS_R = "DejaVuSans.ttf"
COND = "DejaVuSansCondensed.ttf"
COND_B = "DejaVuSansCondensed-Bold.ttf"

TAG_FILL = {
    "CONFIRMED": GREEN,
    "OFFICIAL": INK,
    "REPORTED": (90, 100, 115),
    "CLAIM": (255, 255, 255),
}
TAG_TEXT = {
    "CONFIRMED": (255, 255, 255),
    "OFFICIAL": (255, 255, 255),
    "REPORTED": (255, 255, 255),
    "CLAIM": RED,
}


def wrap(draw, text, fnt, width):
    """Greedy word wrap to the given pixel width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, name, start, width):
    """Largest size at or below start whose text fits width."""
    size = start
    while size > 10:
        fnt = font(name, size)
        if draw.textlength(text, font=fnt) <= width:
            return fnt
        size -= 1
    return font(name, 10)


def tag(drw, x, y, level):
    """Credibility pill at (x, y); returns its width."""
    fnt = font(COND_B, 10)
    label = level
    tw = drw.textlength(label, font=fnt)
    w, h = int(tw) + 10, 15
    fill = TAG_FILL[level]
    if level == "CLAIM":
        drw.rounded_rectangle([x, y, x + w, y + h], radius=7,
                              outline=RED, width=1, fill=fill)
    else:
        drw.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=fill)
    drw.text((x + 5, y + 2), label, font=fnt, fill=TAG_TEXT[level])
    return w


def num_badge(drw, x, y, num, r=10):
    drw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=INK)
    fnt = font(SANS, 12 if num < 10 else 10)
    label = str(num)
    tw = drw.textlength(label, font=fnt)
    th = fnt.getbbox(label)[3]
    drw.text((x + r - tw / 2, y + r - th / 2 - 1), label,
             font=fnt, fill=(255, 255, 255))


def scene_tanker(drw, x, y, w, h):
    sea_y = y + int(h * 0.62)
    drw.rectangle([x, sea_y, x + w, y + h], fill=(70, 110, 140))
    drw.rectangle([x, y + int(h * 0.30), x + w, sea_y], fill=(255, 255, 255))
    hull = [(x + 4, y + int(h * 0.42)), (x + w - 4, y + int(h * 0.42)),
            (x + w - 18, sea_y + 8), (x + 18, sea_y + 8)]
    drw.polygon(hull, fill=INK)
    for i, col in enumerate([(192, 39, 31), (185, 140, 40), (46, 74, 102)]):
        cx = x + 14 + i * 34
        drw.rectangle([cx, y + int(h * 0.18), cx + 30, y + int(h * 0.42)],
                      fill=col)
    drw.rectangle([x + w - 34, y + 4, x + w - 22, y + int(h * 0.42)],
                  fill=DARKRED)
    for i in range(3):
        drw.ellipse([x + w - 32 + i * 4, y + 2 - i * 3,
                     x + w - 26 + i * 4, y + 8 - i * 3], fill=(200, 200, 195))


def scene_laptop(drw, x, y, w, h):
    drw.rounded_rectangle([x + 10, y + 4, x + w - 10, y + int(h * 0.68)],
                          radius=4, fill=INK)
    drw.rectangle([x + 16, y + 10, x + w - 16, y + int(h * 0.68) - 6],
                  fill=(220, 228, 235))
    for i in range(3):
        ly = y + 18 + i * 9
        drw.rectangle([x + 22, ly, x + w - 22, ly + 4], fill=(150, 160, 170))
    base = [(x, y + h - 6), (x + w, y + h - 6),
            (x + w - 12, y + int(h * 0.68)), (x + 12, y + int(h * 0.68))]
    drw.polygon(base, fill=(90, 100, 115))
    cx, cy = x + w // 2, y + int(h * 0.36)
    drw.arc([cx - 13, cy - 16, cx + 13, cy + 6], 180, 360,
            fill=RED, width=4)
    drw.rounded_rectangle([cx - 14, cy - 2, cx + 14, cy + 16], radius=3,
                          fill=RED)
    drw.ellipse([cx - 2, cy + 3, cx + 2, cy + 7], fill=(255, 255, 255))


def scene_scales(drw, x, y, w, h):
    cx = x + w // 2
    drw.rectangle([cx - 26, y + h - 10, cx + 26, y + h - 4], fill=INK)
    drw.rectangle([cx - 3, y + 14, cx + 3, y + h - 10], fill=INK)
    drw.rectangle([cx - 52, y + 10, cx + 52, y + 16], fill=INK)
    drw.ellipse([cx - 4, y + 4, cx + 4, y + 12], fill=RED)
    for sgn in (-1, 1):
        px = cx + sgn * 48
        drw.line([(px, y + 16), (px - 14, y + 34)], fill=INK, width=2)
        drw.line([(px, y + 16), (px + 14, y + 34)], fill=INK, width=2)
        drw.pieslice([px - 16, y + 28, px + 16, y + 44], 0, 180, fill=GOLD)
        drw.line([(px - 16, y + 36), (px + 16, y + 36)], fill=INK, width=2)


SCENES = {"tanker": scene_tanker, "laptop": scene_laptop, "scales": scene_scales}


def draw_big_card(drw, card, x, y, w, h):
    drw.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=(255, 255, 255))
    num_badge(drw, x + 8, y + 8, card["id"])
    kicker = font(COND_B, 12)
    drw.text((x + 34, y + 10), card["kicker"], font=kicker, fill=INK)
    tag(drw, x + w - 78, y + 8, card["level"])
    title_f = font(SERIF, 26)
    lines = wrap(drw, card["headline"], title_f, w - 20)
    ty = y + 32
    for line in lines[:2]:
        drw.text((x + 10, ty), line, font=title_f, fill=INK)
        ty += title_f.size + 2
    SCENES[card["scene"]](drw, x + 10, y + 92, w - 20, 48)
    by = y + 144
    drw.rectangle([x, by, x + w, by + 24], fill=RED)
    stat_f = font(SANS, 15)
    stw = drw.textlength(card["stat"], font=stat_f)
    drw.text((x + (w - stw) / 2, by + 4), card["stat"], font=stat_f,
             fill=(255, 255, 255))
    body_f = font(COND, 14)
    blines = wrap(drw, card["text"], body_f, w - 20)
    by2 = y + 172
    for line in blines[:2]:
        drw.text((x + 10, by2), line, font=body_f, fill=INK)
        by2 += 16
    src_f = font(COND, 10)
    drw.text((x + 10, y + h - 14), card["source"], font=src_f, fill=GREY)


def draw_small_card(drw, card, x, y, w, h):
    drw.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=(255, 255, 255))
    num_badge(drw, x + 6, y + 6, card["id"], r=9)
    stat_f = fit_font(drw, card["stat"], SANS, 13, w - 106)
    drw.text((x + 28, y + 8), card["stat"], font=stat_f, fill=RED)
    tag(drw, x + w - 74, y + 6, card["level"])
    title_f = font(SANS, 14)
    tlines = wrap(drw, card["headline"], title_f, w - 14)
    ty = y + 26
    for line in tlines[:2]:
        drw.text((x + 7, ty), line, font=title_f, fill=INK)
        ty += 17
    body_f = font(COND, 11)
    blines = wrap(drw, card["text"], body_f, w - 14)
    by = y + 62
    for line in blines[:2]:
        drw.text((x + 7, by), line, font=body_f, fill=INK)
        by += 14
    src_f = font(COND, 9)
    drw.text((x + 7, y + h - 11), card["source"], font=src_f, fill=GREY)


# Simplified continent outlines, rough but recognisable.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 73), (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-50, -30), (-58, -38), (-65, -45), (-70, -52), (-73, -40), (-70, -25),
     (-80, -15), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (48, 11), (51, 12), (44, 0), (40, -10), (35, -20), (30, -30),
     (20, -35), (15, -30), (12, -18), (8, 4), (-8, 5), (-15, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 70), (25, 71), (18, 69),
     (12, 65), (5, 60), (-5, 50), (-10, 43)],
    [(30, 70), (40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (160, 66), (162, 60), (155, 55), (142, 50), (135, 43),
     (127, 40), (122, 32), (115, 25), (108, 18), (105, 10), (100, 8),
     (95, 15), (90, 22), (85, 20), (80, 10), (77, 8), (72, 20), (65, 25),
     (60, 25), (55, 27), (50, 29), (48, 30), (43, 35), (40, 38), (35, 42),
     (30, 45), (30, 55), (35, 60)],
    [(113, -22), (122, -14), (132, -12), (142, -11), (146, -19), (150, -22),
     (153, -27), (150, -37), (140, -38), (130, -32), (124, -33), (115, -35),
     (113, -26)],
    [(167, -45), (170, -42), (174, -39), (177, -38), (175, -41), (170, -46)],
]


def project(lon, lat, x0, y0, w, h):
    px = x0 + (lon + 180.0) / 360.0 * w
    py = y0 + (85.0 - lat) / 145.0 * h
    return px, py


def draw_map(drw, x, y, w, h, cards):
    drw.rectangle([x, y, x + w, y + h], outline=INK, width=1,
                  fill=(233, 226, 210))
    for poly in CONTINENTS:
        pts = [project(lon, lat, x, y, w, h) for lon, lat in poly]
        drw.polygon(pts, fill=(200, 188, 165), outline=(120, 115, 100))
    fnt = font(SANS, 8)
    pts = []
    for card in cards:
        px, py = project(card["lon"], card["lat"], x, y, w, h)
        pts.append([px, py, card["id"]])
    for _ in range(3):
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = math.hypot(dx, dy)
                if 0 < dist < 22:
                    push = (22 - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
    for px, py, num in pts:
        px = min(max(px, x + 11), x + w - 16)
        py = min(max(py, y + 11), y + h - 11)
        r = 8
        drw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                    outline=(255, 255, 255), width=1)
        label = str(num)
        tw = drw.textlength(label, font=fnt)
        drw.text((px - tw / 2, py - 5), label, font=fnt,
                 fill=(255, 255, 255))


def render(out_path):
    img = Image.new("RGB", (W, H), CREAM)
    drw = ImageDraw.Draw(img)
    mx = 28
    cw = W - 2 * mx
    y = 12

    # Masthead.
    mh = font(COND_B, 12)
    drw.text((mx, y), "THE WORLD IN ONE DAY", font=mh, fill=INK)
    total = len(stories.BIG) + len(stories.SMALL) + len(stories.BRIEFS)
    right = "%d STORIES \u00b7 8 REGIONS \u00b7 ALL FROM FRI 27 NOV 2026" % total
    rw = drw.textlength(right, font=mh)
    drw.text((mx + cw - rw, y), right, font=mh, fill=INK)
    y += 18
    drw.line([(mx, y), (mx + cw, y)], fill=INK, width=2)
    y += 8

    # Date headline, auto-fit.
    date_f = fit_font(drw, "Friday 27 November 2026", SERIF, 84, cw)
    drw.text((mx, y), "Friday 27 November 2026", font=date_f, fill=INK)
    y += date_f.size + 8

    # Red subheadline: the three big stories in a few words.
    sub = font(SANS, 19)
    sub_text = "HORMUZ SHUT  \u00b7  8.4M LOCKED OUT OF DWP ONLINE  \u00b7  123 DEATHS"
    sw = drw.textlength(sub_text, font=sub)
    drw.text((mx + (cw - sw) / 2, y + 2), sub_text, font=sub, fill=RED)
    y += 22
    drw.line([(mx, y), (mx + cw, y)], fill=INK, width=1)
    y += 2

    # KPI strip.
    kpi_n = font(SERIF, 30)
    kpi_c = font(COND, 12)
    cell = cw // 6
    for i, (num, cap) in enumerate(stories.KPI):
        cx = mx + i * cell
        nw = drw.textlength(num, font=kpi_n)
        drw.text((cx + (cell - nw) / 2, y), num, font=kpi_n, fill=RED)
        clines = wrap(drw, cap, kpi_c, cell - 10)
        cy = y + 32
        for line in clines[:2]:
            lw = drw.textlength(line, font=kpi_c)
            drw.text((cx + (cell - lw) / 2, cy), line, font=kpi_c, fill=INK)
            cy += 14
        if i:
            drw.line([(cx, y + 4), (cx, y + 62)], fill=LIGHT, width=1)
    y += 62
    drw.line([(mx, y), (mx + cw, y)], fill=INK, width=1)
    y += 4

    # Region colour bar.
    counts = {}
    for item in stories.BIG + stories.SMALL + stories.BRIEFS:
        counts[item["region"]] = counts.get(item["region"], 0) + 1
    bx, bw_total = mx, cw
    for name, code, col in stories.REGIONS:
        n = counts.get(code, 0)
        seg = bw_total * n / total
        r, g, b = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
        drw.rectangle([bx, y, bx + seg, y + 13], fill=(r, g, b))
        bx += seg
    y += 14
    leg = font(COND, 11)
    parts = []
    for name, code, _ in stories.REGIONS:
        parts.append("%s %d" % (name, counts.get(code, 0)))
    leg_text = "  \u00b7  ".join(parts)
    lw = drw.textlength(leg_text, font=leg)
    drw.text((mx + (cw - lw) / 2, y), leg_text, font=leg, fill=INK)
    y += 12

    # UTC timeline.
    line_y = y + 20
    drw.line([(mx, line_y), (mx + cw, line_y)], fill=INK, width=2)
    slots = len(stories.TIMELINE)
    for i, (t, head, sub2) in enumerate(stories.TIMELINE):
        cx = mx + (i + 0.5) * cw / slots
        drw.ellipse([cx - 5, line_y - 5, cx + 5, line_y + 5], fill=RED)
        tf = font(COND_B, 12)
        tw = drw.textlength(t, font=tf)
        drw.text((cx - tw / 2, line_y - 20), t, font=tf, fill=RED)
        lf = font(COND, 10)
        for j, ln in enumerate([head, sub2]):
            lw2 = drw.textlength(ln, font=lf)
            drw.text((cx - lw2 / 2, line_y + 10 + j * 12), ln, font=lf,
                     fill=INK)
    y = line_y + 34
    drw.line([(mx, y), (mx + cw, y)], fill=INK, width=1)
    y += 8

    # Big cards.
    gap = 10
    bw = (cw - 2 * gap) // 3
    bh = 220
    for i, card in enumerate(stories.BIG):
        draw_big_card(drw, card, mx + i * (bw + gap), y, bw, bh)
    y += bh + 8

    # Small cards, 5 x 2.
    gap2 = 8
    sw2 = (cw - 4 * gap2) // 5
    sh2 = 108
    for i, card in enumerate(stories.SMALL):
        row, col = divmod(i, 5)
        draw_small_card(drw, card, mx + col * (sw2 + gap2),
                        y + row * (sh2 + gap2), sw2, sh2)
    y += 2 * sh2 + gap2 + 8

    # Bottom: map left, briefs right.
    map_w = 300
    head_f = font(COND_B, 13)
    drw.text((mx, y), "WHERE IT HAPPENED", font=head_f, fill=INK)
    drw.text((mx + map_w + 16, y), "ALSO ON FRIDAY 27 NOVEMBER",
             font=head_f, fill=INK)
    y += 15
    bottom_h = 130
    draw_map(drw, mx, y, map_w, 118,
             stories.BIG + stories.SMALL)
    cap_f = font(COND, 10)
    drw.text((mx, y + 121), "13 front-page stories", font=cap_f, fill=GREY)
    bx0 = mx + map_w + 16
    bw2 = cw - map_w - 16
    col_w = bw2 // 2
    tick = {"ME": "#8C1C16", "EU": "#12233A", "RU": "#2E4A66",
            "AF": "#C0271F", "NA": "#46647F", "LA": "#7A6A55",
            "AS": "#5F7C95", "OC": "#B9A88F"}
    bf = font(COND, 12)
    rows = (len(stories.BRIEFS) + 1) // 2
    for i, b in enumerate(stories.BRIEFS):
        col, row = divmod(i, rows)
        bx = bx0 + col * col_w
        by = y + row * (bottom_h // rows)
        col_hex = tick[b["region"]]
        r, g, bl = tuple(int(col_hex[j:j + 2], 16) for j in (1, 3, 5))
        drw.rectangle([bx, by + 2, bx + 5, by + 12], fill=(r, g, bl))
        text = "%s \u2014 %s" % (b["text"], b["src"])
        lines = wrap(drw, text, bf, col_w - 12)
        drw.text((bx + 9, by), lines[0] if lines else "", font=bf, fill=INK)
    y += bottom_h + 6

    # DATE CHECK box.
    dc_h = 84
    drw.rectangle([mx, y, mx + cw, y + dc_h], fill=RED)
    dc_t = font(SANS, 13)
    drw.text((mx + 10, y + 6), "DATE CHECK \u2014 NOT IN TODAY\u2019S PAPER",
             font=dc_t, fill=(255, 255, 255))
    dc_f = font(COND, 11)
    dc_fb = font(COND_B, 11)
    for i, (d, txt) in enumerate(stories.DATE_CHECK):
        c3 = 0 if i < 5 else 1
        r3 = i if i < 5 else i - 5
        dx = mx + 10 + c3 * (cw // 2)
        dy = y + 20 + r3 * 12
        drw.text((dx, dy), d, font=dc_fb, fill=(255, 220, 210))
        drw.text((dx + 52, dy), txt, font=dc_f, fill=(255, 255, 255))
    y += dc_h + 8

    # Footer: HOW SURE legend + sources.
    ft = font(COND, 11)
    legend = ("HOW SURE:  CONFIRMED 2+ outlets   \u00b7   OFFICIAL on the record"
              "   \u00b7   REPORTED single outlet   \u00b7   CLAIM one side\u2019s account")
    drw.text((mx, y), legend, font=ft, fill=INK)
    y += 12
    srcs = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 Al Jazeera \u00b7 AFP \u00b7 Xinhua \u00b7 "
            "UN + 22 more, named on each item  \u2014  All times UTC")
    drw.text((mx, y), srcs, font=ft, fill=GREY)
    y += 10

    print("final y:", y, "canvas:", H)
    img.save(out_path, "PNG")
    return y


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render(target)
    print("wrote", target)
