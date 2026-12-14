"""Drawings for maths lessons, built from short tokens in a slide's `rows`.

Each slide may have `rows: [[token, token, ...], ...]`. Tokens:
  "🍎*4"          4 apples in a neat group          "🍌*9-6"  9 bananas, the last 6 crossed out
  "+" "−" "=" "→" "?" "×"  big signs               "n:6"      a big number
  "box:6"         answer box with 6 (empty: "box:")  "t:text"   words      "T:text" big words
  "cap:🍎:Apple"  a picture with a label under it
  "hand:3"        a hand showing 3 fingers           "dice:4"   a dice face
  "dots:5"        5 dots in a neat pattern           "frame:14" ten frames filled to 14
  "beads:10:7"    10 beads, 7 coloured               "strip:1-10:4:+2"  number strip, hop from 4 by +2
  "bundle:3"      3 bundles of ten sticks            "stick:4"  4 loose sticks
  "coin:5"        a ₹5 coin                          "note:20"  a ₹20 note
  "shape:circle:#e74c3c"  circle/square/triangle/rect/star/hexagon/cone/cylinder/cube/sphere
  "tick" "cross"  a big ✓ or ✗                       "gap"      some space
  "mirror:25"     the number drawn as in a mirror    "seq:1,3,5,_,9"  number cards, "_" empty
A slide may also have `options: [...]` (choice chips) and `answer: i` (that chip turns green with ✓).
"""
import math
from PIL import Image, ImageDraw, ImageOps

OPS = {"+", "−", "-", "=", "→", "?", "×", "<", ">", "÷"}
INK = (40, 40, 60)
GREEN = (46, 160, 67)
RED = (220, 60, 50)
BEAD = (226, 76, 60)
PALE = (235, 235, 235)


class Ctx:
    def __init__(self, font, emoji, theme):
        self.font, self.emoji, self.theme = font, emoji, theme


def _rgba(w, h):
    return Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))


def _text(ctx, s, size, fill=INK):
    f = ctx.font(size)
    d = ImageDraw.Draw(_rgba(1, 1))
    w = d.textlength(s, font=f)
    im = _rgba(w + 20, size * 1.5)
    ImageDraw.Draw(im).text((10, size * 0.15), s, font=f, fill=fill)
    box = im.getbbox()
    return im.crop(box) if box else im


def _tick(size, color=GREEN):
    im = _rgba(size, size)
    d = ImageDraw.Draw(im)
    w = max(6, size // 7)
    d.line([(size * 0.12, size * 0.55), (size * 0.4, size * 0.82), (size * 0.88, size * 0.18)], fill=color,
           width=w, joint="curve")
    return im


def _cross(size, color=RED):
    im = _rgba(size, size)
    d = ImageDraw.Draw(im)
    w = max(6, size // 7)
    d.line([(size * 0.15, size * 0.15), (size * 0.85, size * 0.85)], fill=color, width=w)
    d.line([(size * 0.85, size * 0.15), (size * 0.15, size * 0.85)], fill=color, width=w)
    return im


def _group(ctx, emo, n, crossed=0, size=None):
    if n <= 0:
        return _rgba(10, 10)
    per = n if n <= 5 else (5 if n <= 10 else (5 if n <= 15 else 10))
    rows = math.ceil(n / per)
    size = size or (150 if n <= 3 else 120 if n <= 6 else 100 if n <= 10 else 80)
    gap = int(size * 0.12)
    im = _rgba(per * (size + gap), rows * (size + gap))
    e = ctx.emoji(emo, size)
    for i in range(n):
        x, y = (i % per) * (size + gap), (i // per) * (size + gap)
        im.paste(e, (x, y), e)
        if i >= n - crossed:
            c = _cross(size)
            im.paste(c, (x, y), c)
    return im


def _number(ctx, s, size=170):
    return _text(ctx, s, size, ctx.theme["accent"])


def _box(ctx, s, size=150):
    t = _text(ctx, s or "?", int(size * 0.75), GREEN if s else (150, 150, 150))
    w = max(size, t.width + 50)
    im = _rgba(w, size)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([3, 3, w - 3, size - 3], radius=22, outline=GREEN if s else (150, 150, 150), width=7,
                        fill=(240, 255, 240, 255) if s else (255, 255, 255, 255))
    im.paste(t, ((w - t.width) // 2, (size - t.height) // 2), t)
    return im


def _hand(n, size=260):
    """A hand showing n fingers (0-5): separate fingers, folded ones are just knuckles; the thumb is the 5th."""
    W, H = int(size * 0.95), size
    big = 3  # draw large, then shrink for smooth edges
    im = _rgba(W * big, H * big)
    d = ImageDraw.Draw(im)
    skin, line = (246, 204, 166), (170, 110, 70)
    lw = 4 * big
    fw, gap = 0.13 * W * big, 0.035 * W * big
    px0 = 0.26 * W * big
    py = 0.52 * H * big
    lengths = [0.40, 0.45, 0.42, 0.33]  # index, middle, ring, little
    for i in range(4):
        x0 = px0 + i * (fw + gap)
        up = i < min(n, 4)
        top = py - (lengths[i] * H * big if up else 0.06 * H * big)
        d.rounded_rectangle([x0, top, x0 + fw, py + fw], radius=fw / 2, fill=skin, outline=line, width=lw)
        if up:
            d.line([(x0 + fw * 0.25, top + fw * 0.9), (x0 + fw * 0.75, top + fw * 0.9)], fill=line, width=lw // 2)
    palm_r = px0 + 4 * fw + 3 * gap
    d.rounded_rectangle([px0 - 0.02 * W * big, py, palm_r + 0.02 * W * big, 0.97 * H * big], radius=0.12 * W * big,
                        fill=skin, outline=line, width=lw)
    for i in range(4):  # hide the finger bottoms behind the palm, redraw palm top edge between fingers
        x0 = px0 + i * (fw + gap)
        d.rectangle([x0 + lw, py + lw, x0 + fw - lw, py + fw + lw], fill=skin)
    # thumb
    t = _rgba(int(fw * 1.25), int(0.44 * H * big) if n >= 5 else int(0.2 * H * big))
    td = ImageDraw.Draw(t)
    td.rounded_rectangle([lw, lw, t.width - lw, t.height - lw], radius=t.width / 2, fill=skin, outline=line, width=lw)
    t = t.rotate(35 if n >= 5 else 70, expand=True, resample=Image.BICUBIC)
    tx = int(px0 - t.width * (0.62 if n >= 5 else 0.45))
    ty = int(py - t.height * (0.15 if n >= 5 else -0.2))
    im.paste(t, (tx, ty), t)
    d.rectangle([px0 + lw, py + 0.12 * H * big, px0 + 0.1 * W * big, 0.9 * H * big], fill=skin)
    im = im.resize((W, H), Image.LANCZOS)
    return im


DICE = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)],
        5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (0, 1), (0, 2), (2, 0), (2, 1), (2, 2)]}


def _dice(n, size=170):
    im = _rgba(size, size)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, size - 4, size - 4], radius=28, fill=(255, 236, 160), outline=(200, 150, 40), width=5)
    r = size * 0.09
    for cx, cy in DICE.get(n, []):
        x, y = size * (0.25 + 0.25 * cx), size * (0.25 + 0.25 * cy)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(40, 40, 40))
    return im


def _dots(n, size=60, color=RED):
    per = 5 if n > 5 else n
    rows = math.ceil(n / per) if n else 1
    gap = size // 3
    im = _rgba(max(1, per) * (size + gap), rows * (size + gap))
    d = ImageDraw.Draw(im)
    for i in range(n):
        x, y = (i % per) * (size + gap), (i // per) * (size + gap)
        d.ellipse([x, y, x + size, y + size], fill=color)
    return im


def _frame(n, cell=70):
    frames = max(1, math.ceil(n / 10))
    w = 5 * cell + 8
    im = _rgba(frames * (w + 30), 2 * cell + 8)
    d = ImageDraw.Draw(im)
    for f in range(frames):
        ox = f * (w + 30)
        for i in range(10):
            x, y = ox + 4 + (i % 5) * cell, 4 + (i // 5) * cell
            d.rectangle([x, y, x + cell, y + cell], outline=(60, 140, 60), width=4, fill=(255, 255, 255))
            if f * 10 + i < n:
                d.ellipse([x + 10, y + 10, x + cell - 10, y + cell - 10], fill=RED)
    return im


def _beads(total, coloured, size=60):
    im = _rgba(total * (size + 6) + 60, size + 40)
    d = ImageDraw.Draw(im)
    d.line([(10, size / 2 + 20), (im.width - 10, size / 2 + 20)], fill=(150, 100, 60), width=6)
    for i in range(total):
        x = 30 + i * (size + 6)
        fill = BEAD if i < coloured else (255, 255, 255)
        d.ellipse([x, 20, x + size, 20 + size], fill=fill, outline=(120, 120, 120), width=3)
    return im


def _beads2(total, a, b, size=52):
    """beads2:20:13:4 -> 13 red then 4 blue beads on a string of 20 (counting on)."""
    im = _rgba(total * (size + 5) + 60, size + 40)
    d = ImageDraw.Draw(im)
    d.line([(10, size / 2 + 20), (im.width - 10, size / 2 + 20)], fill=(150, 100, 60), width=6)
    for i in range(total):
        x = 30 + i * (size + 5)
        fill = BEAD if i < a else (60, 120, 220) if i < a + b else (255, 255, 255)
        d.ellipse([x, 20, x + size, 20 + size], fill=fill, outline=(120, 120, 120), width=3)
    return im


def _vert(ctx, spec, size=130):
    """vert:2:+:3:5  -> a sum written the up-down way, answer in a box ("" = empty box)."""
    a, op, b, ans = spec.split(":")
    f = ctx.font(size)
    w = int(size * 2.6)
    im = _rgba(w, int(size * 3.9))
    d = ImageDraw.Draw(im)
    for i, txt in enumerate((a, f"{op} {b}")):
        tw = d.textlength(txt, font=f)
        d.text((w - tw - 20, i * size * 1.15), txt, font=f, fill=INK)
    y = int(size * 2.45)
    d.line([(10, y), (w - 10, y)], fill=INK, width=8)
    bx = _box(ctx, ans, int(size * 1.1))
    im.paste(bx, (w - bx.width - 10, y + 15), bx)
    return im


def _strip(ctx, spec):
    """strip:1-10:4:+2  -> boxes 1..10, start at 4, hop +2 (arcs), start/end marked."""
    parts = spec.split(":")
    a, b = map(int, parts[0].split("-"))
    start = int(parts[1]) if len(parts) > 1 and parts[1] else None
    hop = int(parts[2]) if len(parts) > 2 and parts[2] else 0
    n = b - a + 1
    cell = min(110, int(1700 / n))
    top = 110 if hop else 10
    im = _rgba(n * cell + 10, top + cell + 10)
    d = ImageDraw.Draw(im)
    f = ctx.font(int(cell * 0.45))
    end = start + hop if start is not None else None
    for i in range(n):
        v = a + i
        x = 5 + i * cell
        fill = (255, 255, 255)
        if start is not None and v == start:
            fill = (255, 230, 150)
        if end is not None and hop and v == end:
            fill = (190, 240, 190)
        d.rectangle([x, top, x + cell, top + cell], fill=fill, outline=(80, 80, 120), width=3)
        s = str(v)
        tw = d.textlength(s, font=f)
        d.text((x + (cell - tw) / 2, top + cell * 0.22), s, font=f, fill=INK)
    if start is not None and hop:
        step = 1 if hop > 0 else -1
        for k in range(abs(hop)):
            v0 = start + k * step
            x0 = 5 + (v0 - a) * cell + cell / 2
            x1 = x0 + step * cell
            d.arc([min(x0, x1), top - 90, max(x0, x1), top + 60], 200, 340, fill=(220, 80, 40), width=6)
    return im


def _bundle(n, ones=False, h=170):
    """n bundles of ten sticks (or n loose sticks)."""
    sw = 10
    if ones:
        im = _rgba(max(1, n) * (sw + 12) + 10, h)
        d = ImageDraw.Draw(im)
        for i in range(n):
            x = 5 + i * (sw + 12)
            d.rounded_rectangle([x, 5, x + sw, h - 5], radius=4, fill=(170, 120, 60))
        return im
    bw = 10 * (sw - 2) + 20
    im = _rgba(max(1, n) * (bw + 30), h)
    d = ImageDraw.Draw(im)
    for b in range(n):
        ox = b * (bw + 30)
        for i in range(10):
            x = ox + 10 + i * (sw - 2)
            d.rounded_rectangle([x, 5, x + sw, h - 5], radius=4, fill=(170, 120, 60), outline=(120, 80, 40))
        d.rectangle([ox + 5, h / 2 - 9, ox + bw - 5, h / 2 + 9], fill=(220, 50, 50))
    return im


def _coin(ctx, v, size=150):
    im = _rgba(size, size)
    d = ImageDraw.Draw(im)
    fill = (230, 190, 90) if v in (10, 20) else (200, 200, 205) if v in (1, 2) else (215, 175, 90)
    d.ellipse([4, 4, size - 4, size - 4], fill=fill, outline=(140, 110, 40), width=6)
    t = _text(ctx, f"₹{v}", int(size * 0.32), (70, 50, 20))
    im.paste(t, ((size - t.width) // 2, (size - t.height) // 2), t)
    return im


NOTE_COLOURS = {10: (205, 140, 90), 20: (190, 210, 100), 50: (120, 200, 200), 100: (180, 160, 220),
                200: (240, 180, 80), 500: (180, 180, 170)}


def _note(ctx, v, w=300):
    h = int(w * 0.48)
    im = _rgba(w, h)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([3, 3, w - 3, h - 3], radius=12, fill=NOTE_COLOURS.get(v, (200, 200, 200)),
                        outline=(90, 90, 90), width=4)
    d.ellipse([w * 0.08, h * 0.2, w * 0.08 + h * 0.6, h * 0.8], outline=(255, 255, 255), width=5)
    t = _text(ctx, f"₹{v}", int(h * 0.42), (40, 40, 40))
    im.paste(t, (int(w * 0.92) - t.width, (h - t.height) // 2), t)
    return im


def _shape(kind, color, size=170):
    im = _rgba(size, size)
    d = ImageDraw.Draw(im)
    c = color or "#3498db"
    o, s = 8, size - 8
    if kind == "circle" or kind == "sphere":
        d.ellipse([o, o, s, s], fill=c, outline=INK, width=4)
        if kind == "sphere":
            d.ellipse([size * 0.28, size * 0.22, size * 0.45, size * 0.38], fill=(255, 255, 255, 170))
    elif kind == "square":
        d.rectangle([o, o, s, s], fill=c, outline=INK, width=4)
    elif kind == "rect":
        d.rectangle([o, size * 0.25, s, size * 0.75], fill=c, outline=INK, width=4)
    elif kind == "triangle":
        d.polygon([(size / 2, o), (s, s), (o, s)], fill=c, outline=INK, width=4)
    elif kind == "star":
        pts = []
        for i in range(10):
            r = (s - o) / 2 if i % 2 == 0 else (s - o) / 4.5
            a = -math.pi / 2 + i * math.pi / 5
            pts.append((size / 2 + r * math.cos(a), size / 2 + r * math.sin(a)))
        d.polygon(pts, fill=c, outline=INK, width=4)
    elif kind == "flower":
        cx = cy = size / 2
        r = size * 0.2
        for k in range(6):
            a = k * math.pi / 3
            px, py = cx + math.cos(a) * size * 0.24, cy + math.sin(a) * size * 0.24
            d.ellipse([px - r, py - r, px + r, py + r], fill=c, outline=INK, width=3)
        d.ellipse([cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8], fill=(255, 213, 79), outline=INK, width=3)
    elif kind == "hexagon":
        pts = [(size / 2 + (s - o) / 2 * math.cos(math.pi / 3 * i), size / 2 + (s - o) / 2 * math.sin(math.pi / 3 * i))
               for i in range(6)]
        d.polygon(pts, fill=c, outline=INK, width=4)
    elif kind == "cone":
        d.polygon([(size / 2, o), (s - 10, s - 25), (o + 10, s - 25)], fill=c, outline=INK, width=4)
        d.ellipse([o + 10, s - 45, s - 10, s - 5], fill=c, outline=INK, width=4)
    elif kind == "cylinder":
        d.rectangle([o + 20, o + 25, s - 20, s - 25], fill=c)
        d.line([(o + 20, o + 25), (o + 20, s - 25)], fill=INK, width=4)
        d.line([(s - 20, o + 25), (s - 20, s - 25)], fill=INK, width=4)
        d.ellipse([o + 20, s - 50, s - 20, s - 5], fill=c, outline=INK, width=4)
        d.ellipse([o + 20, o, s - 20, o + 50], fill=c, outline=INK, width=4)
    elif kind == "cube":
        k = size * 0.25
        d.polygon([(o, o + k), (s - k, o + k), (s - k, s), (o, s)], fill=c, outline=INK, width=4)
        d.polygon([(o, o + k), (o + k, o), (s, o), (s - k, o + k)], fill=c, outline=INK, width=4)
        d.polygon([(s - k, o + k), (s, o), (s, s - k), (s - k, s)], fill=c, outline=INK, width=4)
    return im


def _seq(ctx, spec, size=140):
    items = spec.split(",")
    im = _rgba(len(items) * (size + 20), size)
    for i, v in enumerate(items):
        v = v.strip()
        b = _box(ctx, "" if v == "_" else v, size)
        if v != "_":  # given numbers in a plain card
            b = _rgba(size, size)
            d = ImageDraw.Draw(b)
            d.rounded_rectangle([3, 3, size - 3, size - 3], radius=20, fill=(255, 245, 200), outline=(200, 160, 40),
                                width=5)
            t = _text(ctx, v, int(size * 0.5))
            b.paste(t, ((size - t.width) // 2, (size - t.height) // 2), t)
        elif v.startswith("="):
            pass
        im.paste(b, (i * (size + 20), 0), b)
    return im


def _pos(ctx, spec):
    """pos:🐈:on:🚗  — the first thing placed on/under/above/below/inside/outside/near/far the second."""
    a, rel, b = spec.split(":")
    B = ctx.emoji(b, 300)
    A = ctx.emoji(a, 140 if rel not in ("inside",) else 120)
    W, H = 640, 470
    im = _rgba(W, H)
    bx, by = (W - B.width) // 2, H - B.height - 20
    if rel in ("under", "below"):
        by = 40
    im.paste(B, (bx, by), B)
    cx = (W - A.width) // 2
    if rel == "on":
        ax, ay = cx, by - A.height + 40
    elif rel == "above":
        ax, ay = cx, 10
    elif rel in ("under", "below"):
        ax, ay = cx, by + B.height - 10
    elif rel == "inside":
        ax, ay = cx, by + (B.height - A.height) // 2 + 10
    elif rel == "outside":
        ax, ay = bx + B.width + 20, H - A.height - 20
    elif rel == "near":
        ax, ay = bx + B.width - 10, H - A.height - 20
    elif rel == "far":
        A = ctx.emoji(a, 80)
        ax, ay = W - A.width - 5, 40
    else:
        ax, ay = cx, 10
    if rel in ("under", "below"):  # draw the thing below in front
        pass
    im.paste(A, (int(ax), int(ay)), A)
    return im


TRAIN_COLOURS = {"red": (220, 60, 50), "blue": (60, 120, 220), "orange": (245, 150, 40), "white": (250, 250, 250),
                 "green": (60, 170, 80), "yellow": (245, 205, 50), "grey": (170, 170, 170)}


def _train(spec, h=160):
    cols = [c.strip() for c in spec.split(",") if c.strip()]
    bw, gap = 150, 18
    im = _rgba(220 + len(cols) * (bw + gap), h + 30)
    d = ImageDraw.Draw(im)
    # engine
    d.rectangle([20, 40, 200, h - 10], fill=(200, 50, 50), outline=INK, width=4)
    d.rectangle([120, 5, 190, 60], fill=(200, 50, 50), outline=INK, width=4)
    d.rectangle([40, 10, 70, 40], fill=(60, 60, 60))
    for wx in (60, 160):
        d.ellipse([wx - 22, h - 32, wx + 22, h + 12], fill=(50, 50, 50))
    for i, c in enumerate(cols):
        x = 220 + i * (bw + gap)
        d.line([(x - gap, h - 40), (x, h - 40)], fill=INK, width=5)
        d.rectangle([x, 50, x + bw, h - 10], fill=TRAIN_COLOURS.get(c, (200, 200, 200)), outline=INK, width=4)
        d.rectangle([x + 20, 70, x + bw - 20, 100], fill=(220, 240, 255), outline=INK, width=3)
        for wx in (x + 35, x + bw - 35):
            d.ellipse([wx - 20, h - 30, wx + 20, h + 10], fill=(50, 50, 50))
    return im


def _flag(w=420):
    h = int(w * 2 / 3)
    im = _rgba(w + 30, h + 70)
    d = ImageDraw.Draw(im)
    d.rectangle([5, 0, 17, h + 65], fill=(120, 90, 60))
    x0 = 18
    d.rectangle([x0, 0, x0 + w, h / 3], fill=(255, 153, 51), outline=(120, 120, 120))
    d.rectangle([x0, h / 3, x0 + w, 2 * h / 3], fill=(255, 255, 255), outline=(120, 120, 120))
    d.rectangle([x0, 2 * h / 3, x0 + w, h], fill=(19, 136, 8), outline=(120, 120, 120))
    cx, cy, r = x0 + w / 2, h / 2, h / 6 - 6
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(0, 0, 128), width=4)
    for k in range(24):
        a = 2 * math.pi * k / 24
        d.line([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a))], fill=(0, 0, 128), width=2)
    return im


TOWER = [(231, 76, 60), (52, 152, 219), (46, 204, 113), (241, 196, 15), (155, 89, 182), (230, 126, 34)]


def _tower(n, block=70):
    im = _rgba(block * 1.6 + 8, n * (block + 4) + 8)
    d = ImageDraw.Draw(im)
    for i in range(n):
        y = im.height - 4 - (i + 1) * (block + 4)
        d.rectangle([4, y, 4 + block * 1.6, y + block], fill=TOWER[i % len(TOWER)], outline=INK, width=4)
    return im


def _rod(spec, vertical=False):
    """rod:LEN:THICK:#color — a long/short, thick/thin stick (pixels)."""
    parts = spec.split(":")
    L, T = int(parts[0]), int(parts[1])
    c = parts[2] if len(parts) > 2 and parts[2] else "#e67e22"
    w, h = (T + 8, L + 8) if vertical else (L + 8, T + 8)
    im = _rgba(w, h)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 4, h - 4], radius=min(T // 2, 30), fill=c, outline=INK, width=4)
    return im


def _arrow(direction, size=150, color=(52, 120, 220)):
    im = _rgba(size, size)
    d = ImageDraw.Draw(im)
    m, sh = size / 2, size * 0.16
    pts = [(m - sh, size * 0.92), (m - sh, size * 0.45), (size * 0.15, size * 0.45), (m, size * 0.06),
           (size * 0.85, size * 0.45), (m + sh, size * 0.45), (m + sh, size * 0.92)]
    d.polygon(pts, fill=color, outline=INK)
    ang = {"up": 0, "left": 90, "down": 180, "right": 270}[direction]
    return im.rotate(ang, resample=Image.BICUBIC)


def _grid(ctx, spec, cell=88):
    """grid:START:END:h1,h2,..  — a number chart, 10 per row, highlighted cells."""
    parts = spec.split(":")
    a, b = int(parts[0]), int(parts[1])
    hl = {int(x) for x in parts[2].split(",") if x} if len(parts) > 2 and parts[2] else set()
    blank = {int(x) for x in parts[3].split(",") if x} if len(parts) > 3 and parts[3] else set()
    n = b - a + 1
    rows = math.ceil(n / 10)
    im = _rgba(10 * cell + 8, rows * cell + 8)
    d = ImageDraw.Draw(im)
    for i in range(n):
        v = a + i
        x, y = 4 + (i % 10) * cell, 4 + (i // 10) * cell
        d.rectangle([x, y, x + cell, y + cell], fill=(255, 236, 150) if v in hl else (255, 255, 255), outline=INK, width=2)
        if v in blank:
            continue
        t = _text(ctx, str(v), 40, INK)
        im.paste(t, (int(x + (cell - t.width) / 2), int(y + (cell - t.height) / 2)), t)
    return im


def token(ctx, tok):
    tok = str(tok)
    if tok in OPS:
        return _text(ctx, "−" if tok == "-" else tok, 150, ctx.theme["text"])
    if tok == "tick":
        return _tick(150)
    if tok == "cross":
        return _cross(150)
    if tok == "gap":
        return _rgba(80, 10)
    kind, _, rest = tok.partition(":")
    if "*" in tok and ":" not in tok:
        emo, _, cnt = tok.partition("*")
        n, _, x = cnt.partition("-")
        return _group(ctx, emo, int(n), int(x or 0))
    if kind == "n":
        return _number(ctx, rest)
    if kind == "box":
        return _box(ctx, rest)
    if kind == "t":
        return _text(ctx, rest, 70, ctx.theme["text"])
    if kind == "T":
        return _text(ctx, rest, 110, ctx.theme["accent"])
    if kind == "cap":
        emo, _, label = rest.partition(":")
        if emo.startswith("#"):  # cap:#cube/#f48fb1:eraser  -> a drawn shape with a label
            k, _, c = emo[1:].partition("/")
            e = _shape(k, c or None, 200)
        else:
            e = ctx.emoji(emo, 200)
        t = _text(ctx, label, 56, ctx.theme["text"])
        im = _rgba(max(e.width, t.width), e.height + 15 + t.height)
        im.paste(e, ((im.width - e.width) // 2, 0), e)
        im.paste(t, ((im.width - t.width) // 2, e.height + 15), t)
        return im
    if kind == "hand":
        return _hand(int(rest))
    if kind == "dice":
        return _dice(int(rest))
    if kind == "dots":
        return _dots(int(rest))
    if kind == "frame":
        return _frame(int(rest))
    if kind == "beads":
        a, _, b = rest.partition(":")
        return _beads(int(a), int(b or 0))
    if kind == "strip":
        return _strip(ctx, rest)
    if kind == "bundle":
        return _bundle(int(rest))
    if kind == "stick":
        return _bundle(int(rest), ones=True)
    if kind == "coin":
        return _coin(ctx, int(rest))
    if kind == "note":
        return _note(ctx, int(rest))
    if kind == "shape":
        k, _, c = rest.partition(":")
        return _shape(k, c or None)
    if kind == "mirror":
        return ImageOps.mirror(_text(ctx, rest, 170, ctx.theme["accent"]))
    if kind == "seq":
        return _seq(ctx, rest)
    if kind == "beads2":
        t, a, b = rest.split(":")
        return _beads2(int(t), int(a), int(b))
    if kind == "vert":
        return _vert(ctx, rest)
    if kind == "tower":
        return _tower(int(rest))
    if kind == "bar":
        return _text(ctx, "|", 170, (120, 80, 40))
    if kind == "pos":
        return _pos(ctx, rest)
    if kind == "train":
        return _train(rest)
    if kind == "flag":
        return _flag()
    if kind == "emoji":
        return ctx.emoji(rest, 260)
    if kind == "sz":  # sz:🧑:180 — an emoji at a chosen height (tall/short, big/small)
        emo, _, h = rest.rpartition(":")
        return ctx.emoji(emo, int(h))
    if kind == "rod":
        return _rod(rest)
    if kind == "vrod":
        return _rod(rest, vertical=True)
    if kind == "arrow":
        return _arrow(rest)
    if kind == "grid":
        return _grid(ctx, rest)
    if kind == "sp":  # sp:N — blank space of N px
        return _rgba(int(rest), 10)
    return _text(ctx, tok, 70, ctx.theme["text"])


def options_row(ctx, options, answer=None):
    chips = []
    for i, o in enumerate(options):
        t = _text(ctx, str(o), 96, INK)
        right = answer is not None and i == answer
        w, h = t.width + 80 + (90 if right else 0), t.height + 60
        im = _rgba(w, h)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([3, 3, w - 3, h - 3], radius=h // 2,
                            fill=(210, 245, 210) if right else (255, 255, 255),
                            outline=GREEN if right else (170, 170, 170), width=6)
        im.paste(t, (40, (h - t.height) // 2), t)
        if right:
            k = _tick(h - 30)
            im.paste(k, (w - h + 5, 15), k)
        chips.append(im)
    return _hstack(chips, 40)


def _hstack(ims, gap):
    ims = [i for i in ims if i is not None]
    w = sum(i.width for i in ims) + gap * (len(ims) - 1)
    h = max(i.height for i in ims)
    out = _rgba(w, h)
    x = 0
    for i in ims:
        out.paste(i, (x, (h - i.height) // 2), i)
        x += i.width + gap
    return out


def rows_block(ctx, rows, max_w=1760):
    def line(row):
        ims, gaps = [], []
        for i, t in enumerate(row):
            ims.append(token(ctx, t))
            if i:  # two pieces of text side by side need clear space between them
                both_text = str(row[i - 1]).startswith(("T:", "t:", "box:")) and str(t).startswith(("T:", "t:"))
                gaps.append(130 if both_text else 45)
        w = sum(i.width for i in ims) + sum(gaps)
        h = max(i.height for i in ims)
        out = _rgba(w, h)
        x = 0
        for i, im in enumerate(ims):
            out.paste(im, (x, (h - im.height) // 2), im)
            x += im.width + (gaps[i] if i < len(gaps) else 0)
        return out

    lines = [line(row) for row in rows or [] if row]
    if not lines:
        return None
    lines = [l if l.width <= max_w else l.resize((max_w, int(l.height * max_w / l.width)), Image.LANCZOS)
             for l in lines]
    gap = 35
    w = max(l.width for l in lines)
    hh = sum(l.height for l in lines) + gap * (len(lines) - 1)
    k = min(1.5, max_w / w, 540 / hh)  # small drawings are shown bigger
    if k > 1.05:
        lines = [l.resize((int(l.width * k), int(l.height * k)), Image.LANCZOS) for l in lines]
        gap = int(gap * k)
        w = max(l.width for l in lines)
    h = sum(l.height for l in lines) + gap * (len(lines) - 1)
    out = _rgba(w, h)
    y = 0
    for l in lines:
        out.paste(l, ((w - l.width) // 2, y), l)
        y += l.height + gap
    return out
