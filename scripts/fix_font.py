"""Make fonts/FreeSansBold-Punjabi.ttf: FreeSans Bold with the pair-bindi (nukta) dot of
ਗ਼ ਫ਼ ਲ਼ moved from in front of the letter to under it, as in ਖ਼ ਸ਼ ਜ਼.
(FreeSans draws these three with the dot outside the letter, so ਗ਼ reads like ".ਗ".)
FreeSans is GPL with the font exception; this modified copy keeps that licence."""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
from fontTools.pens.boundsPen import BoundsPen

SRC = "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "FreeSansBold-Punjabi.ttf")
# precomposed glyph -> (base glyph, dot centre as a share of the base width: under the left foot,
# clear of a following ੁ or ੂ)
FIX = {"ghha_gur": ("ga_gur", 0.11), "lla_gur": ("la_gur", 0.11), "fa_gur": ("pha_gur", 0.13)}
DOT_TOP = -32  # just under the baseline, like ਖ਼


def main(src=SRC, out=OUT):
    f = TTFont(src)
    gs = f.getGlyphSet()

    def bounds(n):
        p = BoundsPen(gs); gs[n].draw(p); return p.bounds

    nx0, ny0, nx1, ny1 = bounds("nukta_gur")
    glyf, hmtx = f["glyf"], f["hmtx"]
    for name, (base, share) in FIX.items():
        bx0, by0, bx1, by1 = bounds(base)
        cx = bx0 + share * (bx1 - bx0)
        g = Glyph(); g.numberOfContours = -1; g.components = []
        for comp, dx, dy in ((base, 0, 0), ("nukta_gur", round(cx - (nx0 + nx1) / 2), round(DOT_TOP - ny1))):
            c = GlyphComponent(); c.glyphName = comp; c.x, c.y = dx, dy; c.flags = 0x4  # ROUND_XY_TO_GRID
            g.components.append(c)
        glyf[name] = g
        g.recalcBounds(glyf)
        hmtx[name] = (hmtx[base][0], g.xMin)
    for rec in f["name"].names:  # a modified font gets its own name
        if rec.nameID in (1, 3, 4, 6):
            s = rec.toUnicode()
            rec.string = s.replace("FreeSans", "FreeSans Punjabi" if rec.nameID != 6 else "FreeSansPunjabi")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    f.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main(*sys.argv[1:])
