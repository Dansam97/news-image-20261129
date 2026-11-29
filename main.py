#!/usr/bin/env python3
"""news-image-20261129: sum up Sunday 29 November 2026 world news in one image.

Deterministic PIL drawing. No network, no randomness, no clock reads.
Writes /output/entry.png (MAKEFUN_OUTPUT_DIR or /output).
Layout selected by env MAKEFUN_LAYOUT: A (2x3 grid), B (lead story + grid),
C (newspaper columns). Default B.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (31, 58, 95)
RED = (179, 57, 46)
MUTED = (90, 96, 104)
WHITE = (255, 255, 255)
FOOTER_BG = (31, 58, 95)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

STORIES = [
    {
        "key": "spain",
        "kicker": "SPAIN  ·  ELECTION",
        "headline": "Spain votes today",
        "sub": "Snap general election: 38.6m voters choose all 350 Congress seats; polls 09:00-20:00.",
        "fill": (226, 232, 240),
        "accent": (31, 58, 95),
    },
    {
        "key": "israel",
        "kicker": "ISRAEL  ·  POLITICS",
        "headline": "Netanyahu offers rival PM first",
        "sub": "Unity-government talks: ex-army chief Eisenkot would take the first turn as premier.",
        "fill": (240, 228, 210),
        "accent": (140, 96, 32),
    },
    {
        "key": "quake",
        "kicker": "CALIFORNIA  ·  EARTHQUAKE",
        "headline": "Los Angeles shaken by M5.0",
        "sub": "Quake off Manhattan Beach, the area's first M5 in 12 years; 40 aftershocks, no major damage.",
        "fill": (222, 236, 228),
        "accent": (46, 110, 72),
    },
    {
        "key": "kunar",
        "kicker": "AFGHANISTAN  ·  KUNAR",
        "headline": "Blast by a school kills 10",
        "sub": "Explosives depot explodes beside a school in Asadabad; 110 wounded, mostly children.",
        "fill": (244, 224, 220),
        "accent": (179, 57, 46),
    },
    {
        "key": "davis",
        "kicker": "DAVIS CUP  ·  TENNIS",
        "headline": "Spain into the Davis Cup final",
        "sub": "Spain beats Britain 2-0 in Bologna; Alcaraz stars on Saturday.",
        "fill": (232, 238, 214),
        "accent": (96, 128, 40),
    },
    {
        "key": "saudi",
        "kicker": "SAUDI ARABIA  ·  SECURITY",
        "headline": "Saudi intercepts Houthi missiles",
        "sub": "Houthis claim attacks on Riyadh airport and energy sites; Saudi says missiles stopped.",
        "fill": (228, 228, 236),
        "accent": (72, 72, 120),
    },
]

FOOTER = ("Also: funerals in Gaza for two MSF staff killed on Friday  ·  "
          "Macy's 100th parade steps off after its first-ever storm delay  ·  "
          "Hackers breach the US Air Force's Cloud One, Reuters reports")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, cx, cy, s, color):
    """Simple geometric icon centred at (cx, cy), size s, in color."""
    if kind == "spain":
        # ballot box with a folded paper and a check
        d.rectangle([cx - s // 2, cy - s // 4, cx + s // 2, cy + s // 2],
                    outline=color, width=4)
        d.line([cx - s // 2, cy - s // 4, cx + s // 2, cy - s // 4],
               fill=color, width=4)
        d.rectangle([cx - s // 6, cy - s // 2, cx + s // 6, cy - s // 6],
                    outline=color, width=3)
        d.line([cx - s // 3, cy + s // 8, cx - s // 12, cy + s // 3,
                cx + s // 3, cy - s // 8], fill=RED, width=5)
    elif kind == "israel":
        # classical building: pediment + three columns
        d.polygon([(cx - s // 2, cy - s // 6), (cx + s // 2, cy - s // 6),
                   (cx, cy - s // 2)], fill=color)
        d.rectangle([cx - s // 2, cy - s // 6, cx + s // 2, cy - s // 12],
                    fill=color)
        for x in (-s // 3, 0, s // 3):
            d.rectangle([cx + x - 4, cy - s // 12, cx + x + 4, cy + s // 3],
                        fill=color)
        d.rectangle([cx - s // 2, cy + s // 3, cx + s // 2, cy + s // 2],
                    fill=color)
    elif kind == "quake":
        # seismograph zigzag over a ground line
        pts = [(cx - s // 2, cy + s // 6), (cx - s // 4, cy + s // 6),
               (cx - s // 6, cy - s // 3), (cx, cy + s // 3),
               (cx + s // 6, cy - s // 4), (cx + s // 4, cy + s // 6),
               (cx + s // 2, cy + s // 6)]
        d.line(pts, fill=color, width=4, joint="curve")
        d.line([cx - s // 2, cy + s // 2, cx + s // 2, cy + s // 2],
               fill=color, width=3)
    elif kind == "kunar":
        # schoolhouse with a warning triangle
        d.polygon([(cx - s // 2, cy), (cx + s // 2, cy),
                   (cx, cy - s // 2)], fill=color)
        d.rectangle([cx - s // 3, cy, cx + s // 3, cy + s // 3],
                    fill=color)
        d.rectangle([cx - 6, cy + s // 8, cx + 6, cy + s // 3],
                    fill=PAPER)
        d.polygon([(cx + s // 6, cy - s // 6), (cx + s // 2, cy - s // 6),
                   (cx + s // 3, cy + s // 8)], fill=RED)
        d.text((cx + s // 3 - 4, cy - s // 6 + 2), "!", font=font(SANS_BOLD, 18),
               fill=WHITE)
    elif kind == "davis":
        # tennis ball with curved seam
        d.ellipse([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2],
                  fill=(168, 200, 60), outline=color, width=3)
        d.arc([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2],
              start=250, end=60, fill=WHITE, width=4)
        d.arc([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2],
              start=70, end=240, fill=WHITE, width=4)
    elif kind == "saudi":
        # shield with an intercepted rocket
        d.polygon([(cx - s // 3, cy - s // 2), (cx + s // 3, cy - s // 2),
                   (cx + s // 3, cy), (cx, cy + s // 2),
                   (cx - s // 3, cy)], outline=color, width=4)
        d.line([cx - s // 2, cy - s // 2, cx + s // 6, cy + s // 6],
               fill=RED, width=5)
        d.line([cx + s // 6, cy + s // 6, cx - s // 6, cy + s // 6],
               fill=RED, width=4)
        d.line([cx + s // 6, cy + s // 6, cx + s // 6, cy - s // 6],
               fill=RED, width=4)


def draw_panel(d, story, x, y, w, h, lead=False):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=story["fill"])
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, outline=INK, width=2)
    pad = 20 if lead else 16
    icon_s = 92 if lead else 64
    ix = x + pad + icon_s // 2
    iy = y + pad + icon_s // 2
    draw_icon(d, story["key"], ix, iy, icon_s, story["accent"])
    tx = x + pad + icon_s + 14
    tw = w - pad - (tx - x)
    kicker_f = font(SANS_BOLD, 19 if lead else 15)
    head_f = font(SANS_BOLD, 40 if lead else 29)
    sub_f = font(SANS, 24 if lead else 19)
    d.text((tx, y + pad), story["kicker"], font=kicker_f, fill=RED)
    head_lines = wrap(d, story["headline"], head_f, tw)
    hy = y + pad + (30 if lead else 24)
    for line in head_lines:
        d.text((tx, hy), line, font=head_f, fill=INK)
        hy += 46 if lead else 34
    sub_lines = wrap(d, story["sub"], sub_f, tw)
    sy = hy + (6 if lead else 4)
    for line in sub_lines[:3]:
        d.text((tx, sy), line, font=sub_f, fill=(52, 52, 52))
        sy += 29 if lead else 23


def draw_banner(d, h):
    d.rectangle([0, 0, W, h], fill=NAVY)
    d.text((32, 18), "THE WORLD IN ONE DAY", font=font(SANS_BOLD, 24),
           fill=(200, 214, 235))
    d.text((32, 48), "Sunday 29 November 2026", font=font(SERIF_BOLD, 52),
           fill=WHITE)
    d.text((W - 32, 26), "29 NOV", font=font(SANS_BOLD, 26),
           fill=(200, 214, 235), anchor="ra")
    d.text((W - 32, 58), "2026", font=font(SANS_BOLD, 26),
           fill=(200, 214, 235), anchor="ra")


def draw_footer(d, y, h):
    d.rectangle([0, y, W, y + h], fill=FOOTER_BG)
    f = font(SANS, 17)
    lines = wrap(d, FOOTER, f, W - 48)
    ly = y + 8
    for line in lines[:2]:
        d.text((24, ly), line, font=f, fill=(220, 226, 238))
        ly += 21


def layout_a(d):
    draw_banner(d, 128)
    gx, gy = 16, 144
    pw, ph, gap = 496, 246, 16
    for i, s in enumerate(STORIES):
        x = gx + (i % 2) * (pw + gap)
        y = gy + (i // 2) * (ph + gap)
        draw_panel(d, s, x, y, pw, ph)
    draw_footer(d, 950, 74)


def draw_strip(d, story, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=12, fill=story["fill"])
    d.rounded_rectangle([x, y, x + w, y + h], radius=12, outline=INK, width=2)
    draw_icon(d, story["key"], x + 36, y + h // 2, 40, story["accent"])
    tx = x + 66
    d.text((tx, y + 7), story["kicker"] + "   " + story["headline"],
           font=font(SANS_BOLD, 17), fill=INK)
    d.text((tx, y + 32), story["sub"], font=font(SANS, 16),
           fill=(52, 52, 52))


def layout_b(d):
    draw_banner(d, 118)
    draw_panel(d, STORIES[0], 16, 134, 992, 190, lead=True)
    gx, gy = 16, 340
    pw, ph, gap = 488, 250, 16
    for i, s in enumerate(STORIES[1:5]):
        x = gx + (i % 2) * (pw + gap)
        y = gy + (i // 2) * (ph + gap)
        draw_panel(d, s, x, y, pw, ph)
    draw_strip(d, STORIES[5], 16, 872, 992, 62)
    draw_footer(d, 950, 74)


def layout_c(d):
    # newspaper columns: masthead, Spain lead left, rest stacked right
    d.rectangle([0, 0, W, 150], fill=NAVY)
    d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=font(SANS_BOLD, 26),
           fill=(200, 214, 235), anchor="ma")
    d.text((W // 2, 50), "Sunday 29 November 2026",
           font=font(SERIF_BOLD, 54), fill=WHITE, anchor="ma")
    d.text((W // 2, 116), "Six stories from around the globe",
           font=font(SANS, 20), fill=(200, 214, 235), anchor="ma")
    # left column: Spain + quake, tall panels
    draw_panel(d, STORIES[0], 16, 166, 600, 380, lead=True)
    draw_panel(d, STORIES[2], 16, 562, 600, 372)
    # right column: four stacked panels
    ry = 166
    for s in (STORIES[1], STORIES[3], STORIES[4], STORIES[5]):
        draw_panel(d, s, 632, ry, 376, 176)
        ry += 192
    draw_footer(d, 950, 74)


def main():
    layout = os.environ.get("MAKEFUN_LAYOUT", "B").upper()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    if layout == "A":
        layout_a(d)
    elif layout == "C":
        layout_c(d)
    else:
        layout_b(d)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    main()
