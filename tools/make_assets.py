#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Draws the real bordeaux classic-shelf UI: book spines (height = score,
gold outline = balanced selection) on a wooden plank, KPI cards,
EN/PT/ES pills. The GIF moves the rose highlight along the shelf.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GOLD = (232, 179, 75)
ROSE = (251, 113, 133)
CREAM = (253, 242, 227)
SPINES = [  # (year, score, color, selected) — demo catalog, chronological
    (1603, 75, (127, 29, 58), True), (1605, 58, (159, 18, 57), False),
    (1813, 64, (180, 83, 9), False), (1855, 54, (91, 35, 51), False),
    (1899, 75, (136, 19, 55), True), (1915, 68, (161, 98, 7), True),
    (1925, 66, (109, 40, 217), False), (1949, 67, (124, 45, 18), True),
    (1967, 74, (190, 18, 60), True), (1977, 65, (133, 77, 14), False),
    (1987, 68, (112, 26, 58), False), (2003, 62, (147, 51, 92), True),
]


def font(size, bold=False):
    name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    for p in [f"/usr/share/fonts/truetype/dejavu/{name}",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
              if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (22, 4, 11))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(int(22 + 26 * y / H), int(4 + 4 * y / H),
                     int(11 + 10 * y / H)))
    d.ellipse([-200, -240, 440, 300], fill=(159, 18, 57, 60))
    d.ellipse([840, 440, 1380, 920], fill=(232, 179, 75, 34))
    d.rounded_rectangle([48, 36, 580, 92], 28, fill=(255, 235, 220, 16),
                        outline=GOLD + (110,))
    d.text((72, 50), "ARA 1330 · Literature Curator",
           font=font(25, True), fill=CREAM)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=GOLD if i == 0 else (255, 235, 220, 20))
        d.text((x + 16, 52), lab, font=font(20, True),
               fill=(42, 6, 15) if i == 0 else (243, 198, 211))
    d.text((52, 118), "The curated shelf · context cards",
           font=font(30, True), fill=CREAM)
    # shelf panel
    d.rounded_rectangle([48, 180, 760, 690], 32, fill=(255, 235, 220, 13),
                        outline=GOLD + (90,), width=2)
    base, slot, x0 = 612, 54, 86
    highlight = int(t * len(SPINES)) % len(SPINES)
    for i, (year, score, color, selected) in enumerate(SPINES):
        h = 190 + score * 2.6
        x = x0 + i * slot
        lift = 14 if i == highlight else 0
        d.rounded_rectangle([x, base - h - lift, x + 42, base - lift], 7,
                            fill=color,
                            outline=GOLD if selected else (0, 0, 0, 120),
                            width=4 if selected else 2)
        if i == highlight:
            d.rounded_rectangle([x - 5, base - h - lift - 5,
                                 x + 47, base - lift + 5], 10,
                                outline=ROSE, width=4)
        d.rectangle([x, base - h - lift + 16, x + 42,
                      base - h - lift + 21], fill=GOLD)
        d.rectangle([x, base - lift - 26, x + 42, base - lift - 21],
                    fill=GOLD)
        d.text((x + 2, base + 36), str(year), font=font(14),
               fill=(243, 198, 211))
    d.rounded_rectangle([66, base, 742, base + 18], 5, fill=(74, 36, 16))
    d.rounded_rectangle([66, base + 18, 742, base + 26], 4, fill=(46, 21, 8))
    # KPI cards
    cards = [("SELECTED", "6 of 12"), ("DIVERSITY", "83"),
             ("READING", "45.3 h")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([792, y, 1152, y + 112], 28,
                            fill=(255, 235, 220, 15), outline=GOLD + (80,))
        d.text((822, y + 18), lab, font=font(19, True), fill=GOLD)
        d.text((822, y + 48), val, font=font(38, True), fill=CREAM)
    d.rounded_rectangle([792, 576, 1152, 690], 28,
                        fill=(159, 18, 57, 90), outline=GOLD + (120,))
    d.text((822, 596), "Dom Casmurro · 1899", font=font(24, True), fill=CREAM)
    d.text((822, 634), "Machado de Assis · Brazil", font=font(19),
           fill=(243, 198, 211))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 12) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=150, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
