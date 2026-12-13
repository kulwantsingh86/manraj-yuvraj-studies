#!/usr/bin/env python3
"""Original cartoon pictures for the Oorha (ੳ) lesson: camel, owl, ball of wool.

Run:  python scripts/art/draw_oorha.py chapters/01-oorha
"""
import math
import os
import sys

from PIL import Image, ImageDraw

S = 4                      # supersampling for smooth edges
W, H = 800, 640


def canvas():
    img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def e(d, box, fill, outline="#3B2A1A", width=6):
    d.ellipse([v * S for v in box], fill=fill, outline=outline, width=width * S)


def poly(d, pts, fill, outline="#3B2A1A", width=6):
    p = [(x * S, y * S) for x, y in pts]
    d.polygon(p, fill=fill)
    d.line(p + [p[0]], fill=outline, width=width * S, joint="curve")


def line(d, pts, color="#3B2A1A", width=6):
    d.line([(x * S, y * S) for x, y in pts], fill=color, width=width * S, joint="curve")


def arc(d, box, start, end, color="#3B2A1A", width=6):
    d.arc([v * S for v in box], start, end, fill=color, width=width * S)


def finish(img, path):
    img.resize((W, H), Image.LANCZOS).save(path)
    print("wrote", path)


def blob(d, shapes, fill, outline="#3B2A1A", width=6):
    """Draw several ellipses/polygons as ONE shape with a single outline."""
    for pad, color in ((width, outline), (0, fill)):
        for kind, v in shapes:
            if kind == "e":
                x0, y0, x1, y1 = v
                d.ellipse([(x0 - pad) * S, (y0 - pad) * S, (x1 + pad) * S, (y1 + pad) * S], fill=color)
            else:
                p = [(x * S, y * S) for x, y in v]
                d.polygon(p, fill=color)
                if pad:
                    d.line(p + [p[0]], fill=color, width=2 * pad * S, joint="curve")


def camel(path):
    img, d = canvas()
    body, dark = "#E8B864", "#C98F3C"
    # far legs (darker, behind)
    for x in (255, 495):
        blob(d, [("p", [(x, 380), (x + 32, 380), (x + 28, 585), (x + 6, 585)])], dark)
        e(d, (x - 6, 570, x + 42, 600), "#A8722C")
    # tail
    line(d, [(585, 320), (628, 380), (620, 430)], dark, 10)
    # body + hump + neck + head as one outline
    blob(d, [
        ("e", (180, 250, 600, 440)),
        ("e", (290, 150, 490, 360)),
        ("p", [(215, 340), (118, 175), (178, 140), (282, 300)]),
        ("e", (60, 105, 200, 190)),
        ("e", (38, 128, 112, 192)),
        ("e", (133, 82, 165, 122)),
    ], body)
    # near legs
    for x in (220, 460):
        blob(d, [("p", [(x, 380), (x + 34, 380), (x + 30, 590), (x + 6, 590)])], body)
        e(d, (x - 6, 575, x + 44, 605), dark)
    arc(d, (138, 90, 160, 118), 180, 360, dark, 5)   # inner ear
    e(d, (118, 128, 142, 152), "white")      # eye
    e(d, (126, 134, 140, 150), "#222222", outline="#222222", width=1)
    arc(d, (52, 150, 100, 180), 20, 150, width=5)   # smile
    e(d, (50, 145, 60, 155), "#3B2A1A", width=1)    # nostril
    # saddle blanket
    poly(d, [(320, 250), (460, 250), (470, 300), (310, 300)], "#E8505B")
    for x in range(330, 460, 30):
        e(d, (x, 292, x + 16, 308), "#FFD23F", width=3)
    finish(img, path)


def owl(path):
    img, d = canvas()
    brown, light, dark = "#9C6B3F", "#E9D3B0", "#6B4423"
    # branch
    poly(d, [(120, 560), (690, 540), (690, 575), (120, 595)], "#7A5230")
    # body
    e(d, (230, 120, 570, 570), brown)
    e(d, (300, 300, 500, 545), light, outline=light)
    for y in range(330, 520, 45):              # belly pattern
        for x in range(330, 470, 45):
            arc(d, (x, y, x + 30, y + 24), 20, 160, dark, 5)
    # wings
    e(d, (195, 280, 300, 520), dark)
    e(d, (500, 280, 605, 520), dark)
    # ear tufts
    poly(d, [(270, 170), (255, 70), (340, 140)], brown)
    poly(d, [(530, 170), (545, 70), (460, 140)], brown)
    # eyes
    for cx in (330, 470):
        e(d, (cx - 75, 160, cx + 75, 310), "#FFFFFF")
        e(d, (cx - 40, 195, cx + 40, 275), "#FFB830", outline="#C97B00")
        e(d, (cx - 22, 213, cx + 22, 257), "#1A1A1A", outline="#1A1A1A")
        e(d, (cx - 12, 218, cx + 2, 232), "#FFFFFF", outline="#FFFFFF", width=1)
    # beak
    poly(d, [(380, 285), (420, 285), (400, 335)], "#FF8C1A")
    # feet
    for x in (340, 430):
        for k in range(3):
            line(d, [(x + 10, 540), (x + k * 14, 568)], "#FF8C1A", 9)
    finish(img, path)


def wool(path):
    img, d = canvas()
    blue, dark = "#3FA7F5", "#1D6FB8"
    # needles
    line(d, [(480, 60), (640, 520)], "#B0B7C3", 14)
    line(d, [(640, 70), (470, 520)], "#B0B7C3", 14)
    e(d, (466, 40, 496, 70), "#E8505B", width=3)
    e(d, (626, 50, 656, 80), "#E8505B", width=3)
    # ball
    e(d, (130, 170, 530, 570), blue, outline=dark)
    for i in range(7):                     # wound threads
        a = i * 26
        arc(d, (150 + a * 0.3, 190 + a * 0.2, 510 - a * 0.3, 550 - a * 0.2), 200 + a, 340 + a, dark, 6)
    for i in range(5):
        y = 230 + i * 60
        arc(d, (150, y - 120, 510, y + 120), 30, 150, dark, 5)
    # loose strand
    pts = [(470 + 40 * math.sin(t / 6), 500 + t * 2.2) for t in range(0, 50)]
    pts = [(480, 470)] + [(470 + t * 5, 520 + 25 * math.sin(t / 3)) for t in range(0, 50)]
    line(d, pts, dark, 7)
    finish(img, path)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    camel(os.path.join(out, "camel.png"))
    owl(os.path.join(out, "owl.png"))
    wool(os.path.join(out, "wool.png"))
