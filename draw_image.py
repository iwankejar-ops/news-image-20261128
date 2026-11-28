#!/usr/bin/env python3
"""Draw the news-image entry for Saturday 28 November 2026: a one-page
newspaper front page summing up the day in six verified stories.
Pure Pillow drawing, no downloaded images, no network.
Output: entry.png, 1024x1024, under 1 MiB. Deterministic."""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (20, 38, 62)
GOLD = (201, 162, 39)
INK = (26, 26, 26)
GREY = (68, 64, 58)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_KICKER = font("DejaVuSans-Bold.ttf", 25)
F_DATE = font("DejaVuSans-Bold.ttf", 54)
F_SUB = font("DejaVuSans.ttf", 23)
F_TAG = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 29)
F_SUM = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 18)

# (region, color, headline, summary, icon)
STORIES = [
    ("AFGHANISTAN", (176, 32, 22),
     "Blast beside Afghan school kills 10",
     "Most of them students; 110 hurt in Kunar.",
     "burst"),
    ("UKRAINE", (23, 92, 211),
     "Russia claims record drone shoot-down",
     "1,246 downed overnight; Kyiv offers Black Sea ceasefire.",
     "drone"),
    ("SAUDI ARABIA", (6, 118, 71),
     "Houthi missile over Riyadh shot down",
     "Third weapon fired at the kingdom in 72 hours.",
     "rocket"),
    ("GAZA", (220, 104, 3),
     "Strike kills two MSF staff in Gaza",
     "Israeli army confirms Gaza City strike; MSF toll now 17.",
     "cross"),
    ("AUSTRALIA", (14, 116, 144),
     "Victoria turns blue after 12 years",
     "Liberals sweep; Jess Wilson to be first elected woman premier.",
     "ballot"),
    ("TAIWAN", (105, 65, 198),
     "Taiwan votes as China circles",
     "Local polls and nuclear vote; 33 warplanes, 8 warships near island.",
     "check"),
]


def wrap(text, fnt, width):
    """Greedy word wrap, returns list of lines fitting width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_burst(d, cx, cy, s, col):
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        r = 34 * s if i % 2 == 0 else 15 * s
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=col)
    d.ellipse([cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 10 * s],
              fill=(255, 255, 255))


def draw_drone(d, cx, cy, s, col):
    d.rounded_rectangle([cx - 16 * s, cy - 8 * s, cx + 16 * s, cy + 8 * s],
                        radius=6 * s, fill=col)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        d.line([cx, cy, cx + 30 * dx * s, cy + 22 * dy * s],
               fill=col, width=max(3, int(5 * s)))
        d.ellipse([cx + 30 * dx * s - 9 * s, cy + 22 * dy * s - 4 * s,
                   cx + 30 * dx * s + 9 * s, cy + 22 * dy * s + 4 * s],
                  fill=col)
    d.ellipse([cx - 5 * s, cy + 8 * s, cx + 5 * s, cy + 16 * s], fill=col)


def draw_rocket(d, cx, cy, s, col):
    # nose cone, body, fins, flame — a missile climbing
    d.polygon([(cx, cy - 34 * s), (cx - 11 * s, cy - 10 * s),
               (cx + 11 * s, cy - 10 * s)], fill=col)
    d.rectangle([cx - 11 * s, cy - 10 * s, cx + 11 * s, cy + 16 * s],
                fill=col)
    d.polygon([(cx - 11 * s, cy + 8 * s), (cx - 22 * s, cy + 22 * s),
               (cx - 11 * s, cy + 16 * s)], fill=col)
    d.polygon([(cx + 11 * s, cy + 8 * s), (cx + 22 * s, cy + 22 * s),
               (cx + 11 * s, cy + 16 * s)], fill=col)
    d.ellipse([cx - 5 * s, cy - 2 * s, cx + 5 * s, cy + 8 * s],
              fill=(255, 255, 255))
    flame = [(cx - 6 * s, cy + 16 * s), (cx, cy + 36 * s),
             (cx + 6 * s, cy + 16 * s)]
    d.polygon(flame, fill=(255, 214, 64))


def draw_cross(d, cx, cy, s, col):
    d.rectangle([cx - 9 * s, cy - 28 * s, cx + 9 * s, cy + 28 * s], fill=col)
    d.rectangle([cx - 28 * s, cy - 9 * s, cx + 28 * s, cy + 9 * s], fill=col)


def draw_ballot(d, cx, cy, s, col):
    # ballot box with a ticked paper slip
    d.rectangle([cx - 26 * s, cy - 2 * s, cx + 26 * s, cy + 28 * s],
                outline=col, width=max(3, int(5 * s)))
    d.line([cx - 18 * s, cy - 2 * s, cx + 18 * s, cy - 2 * s],
           fill=col, width=max(3, int(5 * s)))
    d.rectangle([cx - 12 * s, cy - 30 * s, cx + 12 * s, cy - 2 * s],
                outline=col, width=max(3, int(4 * s)))
    d.line([cx - 8 * s, cy - 16 * s, cx - 2 * s, cy - 10 * s,
            cx + 8 * s, cy - 22 * s], fill=col,
           width=max(3, int(4 * s)), joint="curve")


def draw_check(d, cx, cy, s, col):
    d.ellipse([cx - 32 * s, cy - 32 * s, cx + 32 * s, cy + 32 * s],
              outline=col, width=max(3, int(6 * s)))
    d.line([cx - 18 * s, cy, cx - 5 * s, cy + 13 * s,
            cx + 20 * s, cy - 14 * s], fill=col,
           width=max(4, int(7 * s)), joint="curve")


ICONS = {"burst": draw_burst, "drone": draw_drone, "rocket": draw_rocket,
         "cross": draw_cross, "ballot": draw_ballot, "check": draw_check}


def draw_panel(d, x, y, w, h, region, color, headline, summary, icon):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=CARD, outline=BORDER, width=2)
    d.rounded_rectangle([x, y, x + w, y + 8], radius=4, fill=color)
    d.rectangle([x, y + 4, x + w, y + 8], fill=color)
    # icon disc
    ccx, ccy, r = x + 58, y + 58, 40
    d.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=color)
    ICONS[icon](d, ccx, ccy, 0.85, (255, 255, 255))
    # region tag
    d.text((x + 116, y + 34), region, font=F_TAG, fill=color)
    # headline
    lines = wrap(headline, F_HEAD, w - 48)
    ty = y + 116
    for ln in lines[:2]:
        d.text((x + 24, ty), ln, font=F_HEAD, fill=INK)
        ty += 36
    # summary
    for ln in wrap(summary, F_SUM, w - 48)[:2]:
        d.text((x + 24, ty + 6), ln, font=F_SUM, fill=GREY)
        ty += 26


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, W, 152], fill=NAVY)
    d.rectangle([0, 152, W, 156], fill=GOLD)
    d.text((W // 2, 26), "THE WORLD IN ONE IMAGE", font=F_KICKER,
           fill=GOLD, anchor="ma")
    d.text((W // 2, 56), "SATURDAY, 28 NOVEMBER 2026", font=F_DATE,
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 122), "Six stories that defined the day",
           font=F_SUB, fill=(198, 205, 218), anchor="ma")
    # grid
    gx, gy = 20, 172
    gw = (W - 2 * gx - 14) // 2
    gh = 262
    for i, (region, color, head, summ, icon) in enumerate(STORIES):
        px = gx + (i % 2) * (gw + 14)
        py = gy + (i // 2) * (gh + 14)
        draw_panel(d, px, py, gw, gh, region, color, head, summ, icon)
    # footer
    d.text((W // 2, 988),
           "Sources: Reuters  ·  AP  ·  One Turn  ·  Horizon",
           font=F_FOOT, fill=GREY, anchor="ma")
    img.save("entry.png", optimize=True)
    import os
    size = os.path.getsize("entry.png")
    assert img.size == (1024, 1024), img.size
    assert size <= 1024 * 1024, size
    print("saved entry.png (%d bytes)" % size)


if __name__ == "__main__":
    main()
