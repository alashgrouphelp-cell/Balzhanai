"""KZKlementina with a lowercase ү that can't be read as у: the capital Ү,
scaled down to x-height and dropped to the descender. Writes KZKlementina-KZ.otf."""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen

src, out = "../../../fonts/KZKlementina-Regular.otf", "KZKlementina-KZ.otf"
drop = float(sys.argv[1]) if len(sys.argv) > 1 else 0.22   # share of glyph below baseline
f = TTFont(src)
gs = f.getGlyphSet()
cff = f["CFF "].cff
top = cff[cff.fontNames[0]]
cs = top.CharStrings
xh = f["OS/2"].sxHeight or 480
bp = BoundsPen(gs); gs["uni04AE"].draw(bp)
x0, y0, x1, y1 = bp.bounds
height = xh / (1 - drop)                 # x-height above baseline, `drop` below
s = height / (y1 - y0)
dy = -drop * height - y0 * s
adv = int(f["hmtx"]["uni04AE"][0] * s)
pen = T2CharStringPen(adv, gs)
gs["uni04AE"].draw(TransformPen(pen, (s, 0, 0, s, -x0 * s + 10, dy)))
c = pen.getCharString(private=cs["uni04AF"].private, globalSubrs=cs["uni04AF"].globalSubrs)
cs["uni04AF"] = c
f["hmtx"]["uni04AF"] = (adv + 20, 10)
for rec in f["name"].names:
    if rec.nameID in (1, 4, 16):
        rec.string = "KZKlementina KZ"
f.save(out)
print("scale", round(s, 3), "adv", adv)
