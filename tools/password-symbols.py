"""Makes the small font that shows a hidden password as chemistry symbols instead of dots.
It has only the dot characters that browsers use for hidden passwords. The symbols go round in a fixed
order by position, so they say nothing about what was typed. Prints the font as base64."""
import base64, io, math
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from shapely.geometry import LineString, Point, Polygon
from shapely.affinity import rotate, scale, translate
from shapely.ops import unary_union

INK, RED, BLUE, GREEN, VIOLET, AMBER = range(6)
PALETTE = [(104, 134, 182), (226, 62, 68), (45, 125, 209), (26, 150, 98), (124, 82, 222), (206, 128, 12)]
line = lambda pts, w=1.6: LineString(pts).buffer(w / 2, quad_segs=4)
dot = lambda x, y, r: Point(x, y).buffer(r, quad_segs=6)
ring = lambda x, y, r, w=1.5: dot(x, y, r + w / 2).difference(dot(x, y, r - w / 2))
hexagon = [(12 + 9.5 * math.sin(math.radians(a)), 12 + 9.5 * math.cos(math.radians(a))) for a in range(0, 361, 60)]


def orbit(angle):
    o = scale(dot(0, 0, 1), 10.4, 4.2).difference(scale(dot(0, 0, 1), 9, 2.8))
    return translate(rotate(o, angle, origin=(0, 0)), 12, 12)


# Each on a 24 by 24 square with y going down: a list of (shape, colour)
SYMBOLS = {
    'flask': [(unary_union([line([(8.5, 2.5), (15.5, 2.5)], 2), line([(10, 3), (10, 9), (4, 20.5), (20, 20.5), (14, 9), (14, 3)], 1.8)]), INK), (Polygon([(7.6, 14.8), (16.4, 14.8), (19, 19.6), (5, 19.6)]), VIOLET)],
    'tube': [(unary_union([line([(7, 2.5), (17, 2.5)], 2), dot(12, 17.5, 4.9).union(Polygon([(7.1, 3), (16.9, 3), (16.9, 17.5), (7.1, 17.5)])).difference(dot(12, 17.5, 3.2).union(Polygon([(8.8, 3), (15.2, 3), (15.2, 17.5), (8.8, 17.5)])))]), INK), (dot(12, 17.5, 3.2).union(Polygon([(8.8, 10.5), (15.2, 10.5), (15.2, 17.5), (8.8, 17.5)])), GREEN)],
    'atom': [(unary_union([orbit(0), orbit(60), orbit(120)]), BLUE), (dot(12, 12, 2.6), RED)],
    'molecule': [(unary_union([line([(12, 10.5), (4.8, 18.2)], 2), line([(12, 10.5), (19.2, 18.2)], 2)]), INK), (dot(12, 9.2, 5.6), RED), (dot(4.6, 18.4, 3.5).union(dot(19.4, 18.4, 3.5)), BLUE)],
    'beaker': [(line([(3.5, 3), (5.5, 5), (5.5, 20.6), (18.5, 20.6), (18.5, 3), (20.5, 3)], 1.8), INK), (Polygon([(6.4, 11), (17.6, 11), (17.6, 19.7), (6.4, 19.7)]), BLUE)],
    'benzene': [(line(hexagon, 2), AMBER), (ring(12, 12, 4.6, 1.7), AMBER)],
}
SIZE, WIDE, K = 1000, 1060, 1000 / 24


def draw(shape):
    pen = TTGlyphPen(None)
    for poly in getattr(shape, 'geoms', [shape]):
        for i, r in enumerate([poly.exterior, *poly.interiors]):
            pts = [(round(30 + x * K), round(860 - y * K)) for x, y in r.simplify(.05).coords[:-1]]
            if (sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) > 0) == (i == 0): pts.reverse()
            pen.moveTo(pts[0]); [pen.lineTo(q) for q in pts[1:]]; pen.closePath()
    return pen.glyph()


glyphs, layers = {'.notdef': TTGlyphPen(None).glyph()}, {}
for name, parts in SYMBOLS.items():
    glyphs[name] = draw(unary_union([s for s, _ in parts])) # for a browser without coloured fonts
    layers[name] = [(f'{name}.{i}', c) for i, (_, c) in enumerate(parts)]
for name, parts in SYMBOLS.items():
    for i, (s, _) in enumerate(parts): glyphs[f'{name}.{i}'] = draw(s)
names = list(SYMBOLS)
fb = FontBuilder(SIZE, isTTF=True)
fb.setupGlyphOrder(list(glyphs))
fb.setupCharacterMap({0x2022: 'flask', 0x25CF: 'flask', 0x2B24: 'flask'})
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics({g: (WIDE, getattr(fb.font['glyf'][g], 'xMin', 0)) for g in glyphs})
fb.setupHorizontalHeader(ascent=900, descent=-200)
fb.setupNameTable({'familyName': 'Password Symbols', 'styleName': 'Regular'})
fb.setupOS2(sTypoAscender=900, sTypoDescender=-200, usWinAscent=900, usWinDescent=200)
fb.setupPost()
fb.setupCOLR(layers)
fb.setupCPAL([[(r / 255, g / 255, b / 255, 1) for r, g, b in PALETTE]])
# The next symbol depends only on the one before it
addOpenTypeFeaturesFromString(fb.font, 'feature calt {\n' + '\n'.join(f"sub {a} flask' by {b};" for a, b in zip(names, names[1:])) + '\n} calt;')
out = io.BytesIO()
fb.font.recalcBBoxes = True
fb.save(out)
print(base64.b64encode(out.getvalue()).decode())
