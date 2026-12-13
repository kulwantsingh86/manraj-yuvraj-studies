#!/usr/bin/env python3
"""Helper for authoring correct stroke order (run on a developer machine, not in CI).

1. `python scripts/stroke_tool.py diagram ਕ ਖ ...`  -> /tmp/strokes_<n>.png with numbered segments
2. Write the order in scripts/stroke_order.yaml, e.g.  ਕ: [[5], [3, 4], [-2, 1]]
   (each inner list = one pen stroke; a minus sign = draw that segment backwards)
3. `python scripts/stroke_tool.py export` -> scripts/stroke_paths.yaml (normalised paths used by the builder)
"""
import os
import sys

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from skimage.morphology import skeletonize

FONT = "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"
SIZE = 640
HERE = os.path.dirname(os.path.abspath(__file__))
NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def letter_mask(ch):
    f = ImageFont.truetype(FONT, SIZE, layout_engine=ImageFont.Layout.RAQM)
    bb = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), ch, font=f)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    pad = 40
    img = Image.new("L", (w + 2 * pad, h + 2 * pad), 0)
    ImageDraw.Draw(img).text((pad - bb[0], pad - bb[1]), ch, font=f, fill=255)
    return np.array(img) > 127, pad, w, h


def segments(mask, min_len=18):
    """Split the skeleton into segments between junctions / ends. Returns list of (N,2) [y,x] arrays."""
    sk = skeletonize(mask)
    pts = set(zip(*np.nonzero(sk)))

    def nbrs(p):
        return [(p[0] + a, p[1] + b) for a, b in NB if (p[0] + a, p[1] + b) in pts]

    deg = {p: len(nbrs(p)) for p in pts}
    nodes = {p for p in pts if deg[p] != 2}
    segs, used = [], set()
    for n in nodes:
        for q in nbrs(n):
            if (n, q) in used:
                continue
            path = [n, q]
            used.add((n, q))
            prev, cur = n, q
            while cur not in nodes:
                nxt = [r for r in nbrs(cur) if r != prev and r not in path[-3:]]
                if not nxt:
                    break
                prev, cur = cur, nxt[0]
                path.append(cur)
            used.add((cur, prev))
            segs.append(np.array(path))
    # closed loops without nodes
    left = pts - {tuple(p) for s in segs for p in s}
    while left:
        start = next(iter(left))
        path, prev, cur = [start], None, start
        while True:
            nxt = [r for r in nbrs(cur) if r != prev and r in left and r not in path]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            path.append(cur)
        left -= set(path)
        segs.append(np.array(path))
    # de-duplicate (a segment is found from both ends) and drop tiny spurs
    out, seen = [], set()
    for s in segs:
        key = frozenset(map(tuple, s))
        if key in seen or len(s) < min_len:
            continue
        seen.add(key)
        out.append(s)
    out.sort(key=lambda s: (s[:, 0].min(), s[:, 1].min()))
    return out


def diagram(chars, out):
    tiles = []
    for ch in chars:
        mask, pad, w, h = letter_mask(ch)
        segs = segments(mask)
        img = Image.new("RGB", mask.shape[::-1], "white")
        img.paste(Image.new("RGB", img.size, "#DDDDDD"), (0, 0), Image.fromarray((mask * 255).astype(np.uint8)))
        d = ImageDraw.Draw(img)
        fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
        cols = ["#E6194B", "#3CB44B", "#4363D8", "#F58231", "#911EB4", "#42D4F4", "#F032E6", "#9A6324",
                "#800000", "#469990", "#000075", "#808000"]
        for i, s in enumerate(segs, 1):
            c = cols[(i - 1) % len(cols)]
            d.line([(x, y) for y, x in s], fill=c, width=7)
            y0, x0 = s[0]
            d.ellipse([x0 - 9, y0 - 9, x0 + 9, y0 + 9], fill="black")  # start of segment (+)
            ym, xm = s[len(s) // 2]
            d.text((xm + 8, ym - 16), str(i), fill=c, font=fnt, stroke_width=3, stroke_fill="white")
        d.text((8, 4), ch, fill="black", font=ImageFont.truetype(FONT, 40, layout_engine=ImageFont.Layout.RAQM))
        img.thumbnail((380, 380))
        tiles.append(img)
    cols_n = 4
    rows = (len(tiles) + cols_n - 1) // cols_n
    sheet = Image.new("RGB", (cols_n * 390, rows * 390), "white")
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols_n) * 390 + 5, (i // cols_n) * 390 + 5))
    sheet.save(out)


def _orient(seg, side=None, pen=None, turn=None):
    """Pick the direction to draw a segment ([y, x] points)."""
    fwd, rev = seg, seg[::-1]
    if pen is not None:
        d0 = np.hypot(*(seg[0] - pen)); d1 = np.hypot(*(seg[-1] - pen))
        if abs(d0 - d1) > 3:
            return fwd if d0 < d1 else rev
    if turn:  # loops that start and end at the same point
        k = min(12, len(seg) - 1)
        goes_left = seg[k][1] < seg[0][1]
        return fwd if (goes_left == (turn == "<")) else rev
    if side:
        a, b = seg[0], seg[-1]
        pick = {"T": a[0] <= b[0], "B": a[0] >= b[0], "L": a[1] <= b[1], "R": a[1] >= b[1]}[side]
        return fwd if pick else rev
    return fwd


def export():
    order = yaml.safe_load(open(os.path.join(HERE, "stroke_order.yaml"), encoding="utf-8"))
    result = {}
    for ch, strokes in order.items():
        mask, pad, w, h = letter_mask(ch)
        segs = segments(mask)
        paths = []
        for spec in strokes:
            if spec == "DOT":  # the pair-bindi: the blob not covered by the skeleton segments
                lab, n = ndimage.label(mask)
                covered = {lab[y, x] for s in segs for y, x in s}
                blobs = [i for i in range(1, n + 1) if i not in covered]
                ys, xs = np.nonzero(lab == blobs[0])
                cy, cx = ys.mean(), xs.mean()
                r = 0.25 * (ys.max() - ys.min())
                pts = np.array([[cy + r * np.sin(t), cx + r * np.cos(t)] for t in np.linspace(0, 2 * np.pi, 16)])
            else:
                side, ids = spec.split(":")
                pts, pen = [], None
                for i, tok in enumerate(ids.split(",")):
                    turn = tok[-1] if tok[-1] in "<>" else None
                    sid = int(tok.rstrip("<>"))
                    seg = _orient(segs[sid - 1], side if i == 0 else None, pen, turn)
                    pts.extend(seg.tolist())
                    pen = seg[-1]
                pts = np.array(pts, dtype=float)[::4]
            paths.append([[round(float(x - pad) / w, 4), round(float(y - pad) / h, 4)] for y, x in pts])
        result[ch] = paths
    with open(os.path.join(HERE, "stroke_paths.yaml"), "w", encoding="utf-8") as f:
        f.write("# Generated by scripts/stroke_tool.py export — stroke order follows the Class 1 book.\n")
        f.write("# letter: list of strokes; each stroke = list of [x, y] in 0..1 of the letter's box.\n")
        yaml.safe_dump(result, f, allow_unicode=True, default_flow_style=None, width=100000)
    print("exported", len(result), "letters")


if __name__ == "__main__":
    if sys.argv[1] == "diagram":
        diagram(sys.argv[3:], sys.argv[2])
    else:
        export()
