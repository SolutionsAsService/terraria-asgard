"""norse_world: sprites for the Asgard mod (see tlib/norse_reg.py for the registry contract).

Potions, materials, summons and treasure bags. Every piece is drawn from primitives (cell sets: ellipses, polygons, capsules, curves), each cell set lit from the
upper left with a five-tone ramp, then a selective outline. One piece, one silhouette: a metric flags any two items whose outlines differ by under 10 percent of area.
"""
import math
from .psprite import Canvas, hexc
from .art import ramp, lit_cells, outline_sel, _mask

# ------------------------------------------------------------------ cell-set toolkit


def R(h):
    return ramp(h)


def K(h):
    return hexc(h)


def E(cx, cy, rx, ry):
    s = set()
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if ((x + 0.5 - cx) / max(rx, 0.4)) ** 2 + ((y + 0.5 - cy) / max(ry, 0.4)) ** 2 <= 1.0:
                s.add((x, y))
    return s


def ER(cx, cy, rx, ry, ang):
    """A rotated ellipse (ang in degrees)."""
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    s = set()
    m = int(max(rx, ry)) + 2
    for y in range(int(cy) - m, int(cy) + m + 1):
        for x in range(int(cx) - m, int(cx) + m + 1):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            u, v = dx * ca + dy * sa, -dx * sa + dy * ca
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                s.add((x, y))
    return s


def P(pts):
    return _mask(pts)


def B(x0, y0, x1, y1):
    return {(x, y) for y in range(int(y0), int(y1) + 1) for x in range(int(x0), int(x1) + 1)}


def CAP(p0, p1, r0, r1=None):
    r1 = r0 if r1 is None else r1
    n = max(2, int(math.hypot(p1[0] - p0[0], p1[1] - p0[1]) * 1.6))
    s = set()
    for i in range(n + 1):
        t = i / n
        s |= E(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t, r0 + (r1 - r0) * t, r0 + (r1 - r0) * t)
    return s


def BEZ(p0, p1, p2, r0, r1, n=26, rf=None):
    s = set()
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        r = r0 + (r1 - r0) * t if rf is None else rf(t)
        s |= E(x, y, max(r, 0.6), max(r, 0.6))
    return s


def bez_pt(p0, p1, p2, t):
    return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])


def erode(s, n=1):
    for _ in range(n):
        s = {(x, y) for (x, y) in s if all((x + dx, y + dy) in s for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
    return s


def edge_of(s):
    return {p for p in s if any((p[0] + dx, p[1] + dy) not in s for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))}


def paint(c, cells, rp, flat=False, bias=0.0):
    lit_cells(c, cells, rp, flat=flat, bias=bias)


def fill(c, cells, col):
    for (x, y) in cells:
        c.set(x, y, col)


def edge(c, cells, col):
    fill(c, edge_of(cells), col)


def body(c, cells, rp, ec=None, bias=0.0):
    """Paint a lit mass and (optionally) draw its own internal outline, so overlapping pieces stay apart."""
    paint(c, cells, rp, bias=bias)
    if ec is not None:
        edge(c, cells, ec)


def spark(c, x, y, col=(255, 252, 235, 255), arm=1):
    c.set(x, y, col)
    for i in range(1, arm + 1):
        for dx, dy in ((i, 0), (-i, 0), (0, i), (0, -i)):
            c.set(x + dx, y + dy, col)


def done(c, k=0.30):
    outline_sel(c, k)
    return c


def ln(c, pts, col, r=0):
    for a, b in zip(pts, pts[1:]):
        c.line(a[0], a[1], b[0], b[1], col, r)


def rainbow():
    return [K(h) for h in ("#e83a3a", "#f58a2a", "#f4d630", "#4cc84a", "#3a9cf0", "#8a52e0")]


# ------------------------------------------------------------------ potions: ten vessels, ten gods


def potion_thors_valor(spec):
    """A round flask of storm-fire whose neck bends into a horn-shaped mouth; a lightning bolt in the liquid."""
    c = Canvas(26, 30)
    glass = R("#a8c8e0")
    horn = BEZ((12, 14), (11, 4), (21, 3), 3.6, 2.2, 22)
    mouth = E(21.5, 4.5, 2.4, 2.4)
    flask = E(11.5, 20, 9, 8.5)
    body(c, horn | mouth, glass, K("#3a4a66"))
    body(c, flask, glass, K("#3a4a66"))
    liq = {p for p in erode(flask, 1) if p[1] >= 15}
    paint(c, liq, R("#e8582a"))
    fill(c, {(x, 15) for (x, y) in liq if y == 15}, K("#ffc070"))
    ln(c, [(12, 16), (9, 20), (13, 20), (9, 26)], K("#fff2a0"))
    c.set(8, 26, K("#ffd040"))
    c.set(12, 21, K("#ffd040"))
    # gold collar at the horn mouth, and a bone-pale rim
    fill(c, {(x, y) for (x, y) in E(21.5, 4.5, 2.4, 2.4) if x >= 21}, K("#e8b838"))
    fill(c, {(x, y) for (x, y) in horn if 14 <= x <= 15 and 4 <= y <= 8}, K("#e8b838"))
    c.set(20, 3, K("#fff8c8"))
    # glass glints
    ln(c, [(5, 18), (5, 22)], K("#f0faff"))
    c.set(6, 17, K("#f0faff"))
    c.set(9, 11, K("#f0faff"))
    return done(c)


def potion_aegis(spec):
    """A tall iron-strapped rune vial: the shield rune Algiz glows in steel-blue water."""
    c = Canvas(16, 32)
    vial = B(3, 9, 12, 29) - {(3, 9), (12, 9), (3, 29), (12, 29), (3, 28), (12, 28)}
    body(c, vial, R("#90b8d8"), K("#2a3a58"))
    neck = B(6, 4, 9, 9)
    body(c, neck, R("#90b8d8"), K("#2a3a58"))
    liq = {p for p in erode(vial, 1) if p[1] >= 12}
    paint(c, liq, R("#3a78d0"))
    # Algiz rune: stem and three arms
    for (a, b) in (((7, 15), (7, 26)), ((7, 19), (4, 16)), ((7, 19), (10, 16)), ((7, 15), (7, 14))):
        c.line(a[0], a[1], b[0], b[1], K("#c8f4ff"))
    c.set(7, 14, K("#ffffff"))
    # iron straps and the stopper
    iron = R("#6a7488")
    body(c, B(2, 12, 13, 13), iron, K("#1e2638"))
    body(c, B(2, 26, 13, 28), iron, K("#1e2638"))
    body(c, B(5, 1, 10, 4), iron, K("#1e2638"))
    c.set(6, 2, K("#c0c8d8"))
    c.set(3, 17, K("#e8f8ff"))
    c.set(3, 18, K("#e8f8ff"))
    return done(c)


def potion_bifrost(spec):
    """A conical glass phial, corked, with the rainbow bridge swirling in it."""
    c = Canvas(26, 30)
    cone = P([(10, 10), (15, 10), (23, 27), (2, 27)]) | E(12.5, 25, 10.5, 3.5)
    neck = B(10, 4, 14, 11)
    body(c, cone, R("#c0dcf0"), K("#34486a"))
    body(c, neck, R("#c0dcf0"), K("#34486a"))
    liq = {p for p in erode(cone, 1) if p[1] >= 14}
    bands = rainbow()
    for (x, y) in liq:
        v = (y + 3.2 * math.sin(x / 2.6) + x * 0.45) / 2.2
        c.set(x, y, bands[int(v) % 6])
    # cork and a pale glint
    body(c, E(12, 3, 3, 2.2), R("#b07840"), K("#3a2410"))
    ln(c, [(6, 22), (9, 16)], K("#ffffff"))
    c.set(11, 12, K("#ffffff"))
    spark(c, 21, 12, K("#ffffff"))
    return done(c)


def potion_allfathers_eye(spec):
    """An almond flask that is the One Eye itself: white, a blue iris, a black pupil, and a gold stopper."""
    c = Canvas(30, 30)
    cx, cy = 15, 20
    eye = set()
    for y in range(cy - 11, cy + 12):
        for x in range(1, 29):
            dx = (x + 0.5 - cx) / 13.5
            if abs(dx) <= 1:
                h = 9.5 * (1 - dx * dx)
                if abs(y + 0.5 - cy) <= h:
                    eye.add((x, y))
    neck = B(12, 7, 17, 13)
    body(c, neck, R("#d8d0b0"), K("#3a3220"))
    body(c, eye, R("#f0ece0"), K("#3a3a50"))
    iris = E(15, 20, 6, 6) & eye
    paint(c, iris, R("#3a78d8"))
    edge(c, iris, K("#1c3478"))
    fill(c, E(15, 20, 2.6, 2.6), K("#0c0c18"))
    fill(c, {(12, 17), (13, 17), (12, 18)}, K("#ffffff"))
    ln(c, [(4, 20), (8, 20)], K("#c04a4a"))
    ln(c, [(22, 21), (26, 20)], K("#c04a4a"))
    body(c, E(14.5, 6, 3.4, 3), R("#e8b838"), K("#5a3a08"))
    body(c, B(12, 3, 17, 4), R("#e8b838"), K("#5a3a08"))
    c.set(13, 5, K("#fff4b0"))
    return done(c)


def potion_hall_mead(spec):
    """A drinking horn brimming with mead: bone horn, a gold-rimmed mouth, a frothing honey head, a gold tip-cap."""
    c = Canvas(32, 30)
    p0, p1, p2 = (9, 9), (8, 31), (30, 17)
    horn = BEZ(p0, p1, p2, 5.2, 1.7, 34)
    body(c, horn, R("#e4d8b4"), K("#4a3a20"))
    for (t0, t1) in ((0.50, 0.58), (0.90, 1.0)):
        band = set()
        for i in range(0, 41):
            t = t0 + (t1 - t0) * i / 40
            x, y = bez_pt(p0, p1, p2, t)
            r = 5.2 + (1.7 - 5.2) * t
            band |= E(x, y, r, r)
        paint(c, band & horn, R("#e8b020"))
        edge(c, band & horn, K("#6a4408"))
    ln(c, [(5, 16), (6, 21), (10, 25)], K("#fffae8"))
    ln(c, [(12, 24), (17, 25)], K("#a89868"))
    mouth = ER(9, 7.5, 6.4, 4.6, -35)
    paint(c, mouth, R("#f4b820"))
    edge(c, mouth, K("#e8b020"))
    for (x, y) in ((5, 5), (6, 4), (8, 3), (9, 4), (11, 3), (12, 5), (13, 7), (7, 7), (10, 8)):
        c.set(x, y, K("#fff6d8"))
    for (x, y) in ((6, 5), (9, 3), (12, 4), (8, 5)):
        c.set(x, y, K("#ffffff"))
    c.set(10, 6, K("#c87a10"))
    return done(c)


def potion_trickster(spec):
    """Loki's sewn lips: a green clay jar corked and tied with red thread, its belly stitched shut."""
    c = Canvas(24, 28)
    jar = E(12, 17, 10, 9) | B(9, 7, 14, 10) | B(8, 6, 15, 7)
    body(c, jar, R("#5a9a68"), K("#18382a"))
    paint(c, B(8, 6, 15, 7), R("#4a8a58"))
    cork = E(12, 3.4, 3.4, 2.6) | B(9, 3, 14, 5)
    body(c, cork, R("#c89a5a"), K("#4a2e10"))
    thread = K("#e04040")
    fill(c, B(8, 9, 15, 9), thread)
    c.set(15, 10, thread)
    ln(c, [(15, 9), (18, 10), (19, 13)], thread)
    ln(c, [(14, 9), (17, 12), (16, 15)], thread)
    # the sewn mouth across the belly: a dark seam and cross-stitches
    ln(c, [(5, 18), (8, 19), (12, 18), (16, 19), (19, 18)], K("#2a1a1a"))
    for x in (6, 9, 12, 15, 18):
        c.line(x, 16, x, 20, K("#f0d8b0"))
    c.set(7, 13, K("#a8e0b0"))
    c.set(6, 14, K("#a8e0b0"))
    return done(c)


def potion_blessing(spec):
    """Freyja's blessing: a bottle of gold wrapped in two leaves and tied with twine, a pink blossom at the neck."""
    c = Canvas(28, 32)
    bottle = E(14, 22, 6, 6.5) | B(11, 9, 16, 17)
    body(c, bottle, R("#d8ecd8"), K("#30503a"))
    paint(c, {p for p in erode(bottle, 1) if p[1] >= 12}, R("#f0c030"))
    body(c, E(14, 7.5, 2.8, 2.2), R("#b07840"), K("#3a2410"))
    leaf = R("#4cae4c")
    left = P([(13, 29), (6, 27), (2, 19), (1, 9), (6, 14), (10, 19)])
    right = P([(15, 29), (22, 27), (26, 21), (27, 15), (21, 18), (17, 22)])
    body(c, left, leaf, K("#143a1c"))
    body(c, right, leaf, K("#143a1c"))
    ln(c, [(12, 27), (7, 20), (3, 12)], K("#b8f08a"))
    ln(c, [(16, 27), (21, 22), (25, 17)], K("#b8f08a"))
    fill(c, B(10, 21, 17, 21), K("#d8b468"))
    c.set(17, 22, K("#d8b468"))
    # pink blossom
    for (x, y) in ((13, 11), (15, 11), (14, 10), (14, 12)):
        c.set(x, y, K("#ff9ac0"))
    c.set(14, 11, K("#ffe070"))
    spark(c, 20, 6, K("#fff6c0"))
    return done(c)


def potion_mimirs(spec):
    """A round jar of well-water, stopped by Mimir's own skull, whose eyes still glow."""
    c = Canvas(26, 32)
    jar = E(13, 23, 10.4, 8.4) | B(9, 14, 16, 17)
    body(c, jar, R("#7aa8d8"), K("#1c2c52"))
    paint(c, {p for p in erode(jar, 1) if p[1] >= 18}, R("#2a5ac0"))
    for (cx, cy, rx, ry) in ((13, 22, 3.4, 1.2), (13, 22, 6.6, 2.4)):
        for (x, y) in E(cx, cy, rx, ry) - E(cx, cy, rx - 1, ry - 0.8):
            c.set(x, y, K("#8ad8ff"))
    c.set(6, 25, K("#c8f4ff"))
    c.set(5, 26, K("#c8f4ff"))
    c.set(19, 27, K("#4a8ae8"))
    skull = E(13, 8, 6.4, 6) | B(10, 11, 16, 15)
    body(c, skull, R("#ece4cc"), K("#4a4030"))
    for x in (11, 13, 15):
        c.line(x, 13, x, 15, K("#6a5e48"))
    fill(c, E(10.5, 8.5, 1.8, 1.8), K("#10101c"))
    fill(c, E(15.5, 8.5, 1.8, 1.8), K("#10101c"))
    c.set(10, 8, K("#6af0ff"))
    c.set(15, 8, K("#6af0ff"))
    c.set(13, 11, K("#3a3020"))
    return done(c)


def potion_tyrs(spec):
    """Tyr's canteen: a flat iron-rimmed flask with a strap loop and a spear-rune, red as the oath he kept."""
    c = Canvas(28, 32)
    disc = E(14, 20, 12, 11)
    body(c, disc, R("#8a6a50"), K("#2a1a10"))
    face = E(14, 20, 9.5, 8.5)
    paint(c, face, R("#c03030"))
    edge(c, E(14, 20, 12, 11) - E(14, 20, 10.5, 9.5), K("#aab0c0"))
    body(c, B(12, 7, 16, 10), R("#7a8498"), K("#1e2638"))
    body(c, B(11, 6, 17, 7), R("#7a8498"), K("#1e2638"))
    loop = E(14, 3.4, 5, 3.4) - E(14, 3.6, 2.4, 1.6)
    body(c, loop, R("#a07840"), K("#3a2410"))
    # the Tiwaz rune: a spear-point on a shaft
    ln(c, [(14, 14), (14, 26)], K("#fff0d0"))
    ln(c, [(10, 18), (14, 14), (18, 18)], K("#fff0d0"))
    c.set(9, 17, K("#fff0d0"))
    c.set(19, 17, K("#fff0d0"))
    c.set(7, 16, K("#f08a8a"))
    c.set(7, 17, K("#f08a8a"))
    return done(c)


def potion_freyrs(spec):
    """Freyr's harvest: a double-bulb gourd of green-gold, a golden sun on its belly, an ear of wheat in the cork."""
    c = Canvas(26, 34)
    lower = E(11, 25, 8.8, 7.6)
    upper = E(11, 14, 5.8, 5.6)
    bottle = lower | upper | B(8, 17, 14, 20)
    body(c, bottle, R("#b8e0a0"), K("#2c4a28"))
    paint(c, {p for p in erode(bottle, 1) if p[1] >= 10}, R("#8ac438"))
    body(c, E(11, 6.6, 3, 2.4), R("#b07840"), K("#3a2410"))
    # sun mark on the belly
    fill(c, E(11, 26, 2.4, 2.4), K("#ffe050"))
    for (x, y) in ((11, 22), (11, 30), (6, 26), (16, 26), (7, 22), (15, 22), (7, 30), (15, 30)):
        c.set(x, y, K("#ffd030"))
    c.set(10, 25, K("#fffbe0"))
    # the wheat ear
    c.line(12, 6, 21, 1, K("#d8b44a"))
    for (x, y) in ((16, 1), (18, 0), (20, 0), (15, 3), (17, 3), (19, 2), (22, 0)):
        c.set(x, y, K("#f4d060"))
    c.set(5, 21, K("#f0ffe0"))
    c.set(5, 22, K("#f0ffe0"))
    return done(c)


# ------------------------------------------------------------------ materials


def ingot(c, x0, y0, w, h, top, rp_top, rp_front):
    pass


def thunder_iron(spec):
    """An iron ingot that a lightning bolt has struck: a forked scar of white-gold runs across the face."""
    c = Canvas(32, 24)
    front = P([(1, 11), (30, 11), (25, 21), (6, 21)])
    top = P([(9, 4), (22, 4), (30, 11), (1, 11)])
    body(c, front, R("#6c7894"), K("#1a2034"))
    body(c, top, R("#a4b0cc"), K("#1a2034"))
    ln(c, [(6, 19), (25, 19)], K("#4a5470"))
    core = [(14, 11), (17, 14), (13, 15), (18, 20)]
    fork = [(17, 14), (23, 16), (22, 20)]
    for path in (core, fork):
        for a, b in zip(path, path[1:]):
            c.line(a[0] + 1, a[1], b[0] + 1, b[1], K("#4a9cff"))
    ln(c, core, K("#fff4a0"))
    ln(c, fork, K("#ffe050"))
    ln(c, [(12, 6), (16, 9)], K("#ffe050"))
    c.set(11, 5, K("#f4f8ff"))
    c.set(12, 5, K("#f4f8ff"))
    c.set(5, 13, K("#a4b0cc"))
    c.set(6, 14, K("#a4b0cc"))
    spark(c, 28, 3, K("#aee0ff"))
    return done(c)


def spindle_thread(spec):
    """A wooden spindle wound with silver thread; the loose end curls away."""
    c = Canvas(32, 32)
    a, b = (3, 29), (28, 4)
    shaft = CAP(a, b, 1.5, 1.2)
    body(c, shaft, R("#a87a44"), K("#2c1a0a"))
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    bob = set()
    for i in range(0, 61):
        t = 0.28 + 0.46 * i / 60
        r = 6.2 * math.sin(math.pi * i / 60) ** 0.7
        bob |= E(a[0] + ux * L * t, a[1] + uy * L * t, max(r, 0.6), max(r, 0.6))
    paint(c, bob, R("#c8d4e8"))
    for (x, y) in bob:
        s = ((x - a[0]) * ux + (y - a[1]) * uy)
        v = (-(x - a[0]) * uy + (y - a[1]) * ux)
        if int(s * 0.8 + v * 0.5) % 3 == 0:
            c.set(x, y, K("#8896b4"))
    edge(c, bob, K("#4a5878"))
    ln(c, [(9, 15), (13, 11)], K("#ffffff"))
    # whorl knob and hook at the top
    body(c, E(a[0] + ux * 2, a[1] + uy * 2, 2.4, 2.4), R("#a87a44"), K("#2c1a0a"))
    ln(c, [(28, 4), (30, 2), (30, 4)], K("#4a2e10"))
    # the loose thread
    ln(c, [(18, 18), (21, 22), (19, 26), (22, 28), (26, 27)], K("#dce6f6"))
    c.set(27, 26, K("#dce6f6"))
    return done(c)


def rainbow_shard(spec):
    """A tall prism crystal, white at the heart; its right facets break the light into the Bifrost's colours."""
    c = Canvas(22, 32)
    outer = P([(11, 1), (17, 8), (18, 24), (12, 30), (5, 25), (4, 9)])
    paint(c, outer, R("#d8f0ff"))
    right = P([(11, 1), (17, 8), (18, 24), (12, 30)])
    cols = rainbow()
    for (x, y) in right & outer:
        d = (x - 11) + (y - 15) * 0.0
        k = min(5, max(0, int((x - 10) * 6 / 8)))
        c.set(x, y, cols[5 - k])
    # a ridge line and the white left facet
    ln(c, [(11, 2), (11, 29)], K("#ffffff"))
    ln(c, [(5, 10), (9, 12), (10, 27)], K("#a8d8f4"))
    edge(c, outer, K("#4a5aa0"))
    c.set(7, 11, K("#ffffff"))
    c.set(7, 12, K("#ffffff"))
    spark(c, 2, 4, K("#ffffff"), 2)
    spark(c, 20, 27, K("#ffffff"), 1)
    return done(c)


def mimir_glass(spec):
    """A bronze-rimmed lens whose water shows the ripples of Mimir's well."""
    c = Canvas(32, 32)
    ringc = E(14, 14, 13, 13)
    body(c, ringc, R("#a07a3a"), K("#2a1a08"))
    lens = E(14, 14, 10.4, 10.4)
    paint(c, lens, R("#3a8ae0"))
    for r in (3.2, 6.6, 9.8):
        for (x, y) in E(14, 14, r, r) - E(14, 14, r - 1.1, r - 1.1):
            if lens and (x, y) in lens:
                c.set(x, y, K("#a8e8ff") if r < 5 else K("#6ac4ff"))
    fill(c, E(14, 14, 1.4, 1.4), K("#e8fbff"))
    ln(c, [(6, 10), (7, 7), (10, 5)], K("#ffffff"))
    # handle with a wrapped grip
    handle = CAP((23, 23), (29, 29), 2.6, 2.2)
    body(c, handle, R("#7a4a28"), K("#2a1408"))
    ln(c, [(25, 26), (27, 24)], K("#c89a5a"))
    ln(c, [(27, 28), (29, 26)], K("#c89a5a"))
    for ang in (200, 250, 20, 70):
        a = math.radians(ang)
        c.set(14 + math.cos(a) * 11.6, 14 + math.sin(a) * 11.6, K("#f0d080"))
    return done(c)


def valhalla_honey(spec):
    """A comb cut from the hall's hives: hex cells, a pour of gold over the top, three slow drips."""
    c = Canvas(30, 34)
    comb = P([(4, 5), (10, 2), (19, 2), (26, 5), (27, 13), (23, 20), (15, 22), (8, 20), (3, 13)])
    paint(c, comb, R("#e8a820"))
    # hex cells (flat-topped grid), borders darker
    def hexid(x, y):
        q = (2 / 3 * x) / 4.4
        r = (-1 / 3 * x + math.sqrt(3) / 3 * y) / 4.4
        z = -q - r
        rq, rr, rz = round(q), round(r), round(z)
        dq, dr, dz = abs(rq - q), abs(rr - r), abs(rz - z)
        if dq > dr and dq > dz:
            rq = -rr - rz
        elif dr > dz:
            rr = -rq - rz
        return (rq, rr)
    for (x, y) in comb:
        h = hexid(x, y)
        if any(hexid(x + dx, y + dy) != h for dx, dy in ((1, 0), (0, 1))):
            c.set(x, y, K("#a85e10"))
    paint_top = {p for p in comb if p[1] <= 6}
    paint(c, paint_top, R("#ffc830"))
    for x, ln_y in ((9, 27), (16, 31), (22, 25)):
        d = CAP((x, 19), (x, ln_y), 1.9, 1.7) | E(x, ln_y, 2.6, 3)
        body(c, d, R("#ffc830"), K("#7a4408"))
    fill(c, B(6, 17, 24, 20) & comb, K("#ffc830"))
    for (x, y) in ((8, 8), (14, 12), (19, 9), (12, 16)):
        c.set(x, y, K("#fff0a0"))
    c.set(8, 25, K("#fff8c8"))
    c.set(15, 29, K("#fff8c8"))
    spark(c, 24, 4, K("#fff8c8"))
    return done(c)


def serpent_scale(spec):
    """One scale of the World Serpent: a broad fish-scale plate in sea-green, growth arcs about its root, a pale pried-off notch."""
    c = Canvas(28, 26)
    scale = E(14, 14, 12.4, 10.6) | P([(8, 8), (20, 8), (14, 1)])
    paint(c, scale, R("#23907e"))
    for (x, y) in scale:
        d = math.hypot(x + 0.5 - 14, y + 0.5 - 2.0)
        m = d % 6.0
        if 3.0 <= m < 4.2:
            c.set(x, y, K("#0e4a48"))
        elif 4.2 <= m < 5.2:
            c.set(x, y, K("#7ae0c4"))
    edge(c, scale, K("#0c3a40"))
    ln(c, [(14, 1), (12, 3)], K("#d8fff4"))
    fill(c, {(23, 17), (24, 18), (24, 19), (23, 20)}, K("#0c3a40"))
    return done(c)


def rune_stone(spec):
    """A standing rune stone: a chiselled slab with an arched top and the Thurisaz rune glowing blue."""
    c = Canvas(26, 32)
    slab = B(3, 11, 21, 29) | E(12, 11, 9.4, 9.6)
    slab -= {(21, 29), (3, 29)}
    paint(c, slab, R("#8a8e9e"))
    inner = erode(slab, 2)
    edge(c, inner, K("#5a5e70"))
    fill(c, B(3, 28, 21, 29) & slab, K("#4c5064"))
    glow = K("#2a70c8")
    runes = [((11, 7), (11, 24)), ((11, 11), (17, 16)), ((17, 16), (11, 21))]
    for a, b in runes:
        for dx, dy in ((1, 0), (-1, 0), (0, 1)):
            c.line(a[0] + dx, a[1] + dy, b[0] + dx, b[1] + dy, glow)
    for a, b in runes:
        c.line(a[0], a[1], b[0], b[1], K("#b8f4ff"))
    # lichen at the foot, a chip, and a crack
    for (x, y) in ((4, 26), (5, 26), (5, 27), (6, 27), (18, 27), (19, 27), (19, 26)):
        c.set(x, y, K("#5a8a4a"))
    ln(c, [(17, 6), (16, 9), (18, 11)], K("#4c5064"))
    c.set(7, 7, K("#d8dcec"))
    return done(c)


def yggdrasil_sap(spec):
    """Amber sap, a fat drop gathered in a golden pool, a little leaf caught inside it."""
    c = Canvas(26, 30)
    pool = E(13, 25, 11.5, 3.6)
    body(c, pool, R("#d88a20"), K("#4a2808"))
    drop = E(13, 15, 7.6, 8) | P([(13, 1), (7, 11), (19, 11)])
    body(c, drop, R("#f0a82a"), K("#5a3008"))
    fill(c, P([(11, 12), (15, 14), (12, 20), (9, 17)]) & drop, K("#6a8a2a"))
    ln(c, [(12, 13), (11, 18)], K("#3a5a18"))
    ln(c, [(8, 11), (7, 15), (8, 18)], K("#fff0b0"))
    c.set(9, 9, K("#ffffff"))
    c.set(10, 6, K("#fff8d8"))
    fill(c, {(17, 18), (17, 19)}, K("#ffd870"))
    c.set(8, 24, K("#ffe090"))
    c.set(9, 24, K("#ffe090"))
    return done(c)


def sacred_root(spec):
    """A knotted root of the World Tree: forked, burled, with one gold-lit knot."""
    c = Canvas(32, 32)
    wood = R("#8a6038")
    main = BEZ((3, 28), (12, 24), (14, 15), 3.6, 2.4, 26) | BEZ((14, 15), (16, 8), (25, 5), 2.4, 1.6, 20)
    left = BEZ((10, 21), (4, 18), (4, 8), 2.2, 1.3, 18)
    right = BEZ((16, 12), (24, 14), (28, 22), 2.0, 1.2, 18)
    sub = CAP((7, 15), (2, 15), 1.3, 0.9)
    sub2 = CAP((26, 18), (30, 15), 1.1, 0.8)
    for part in (main, left, right, sub, sub2):
        body(c, part, wood, K("#2c1a0c"))
    knot = E(13, 17, 5, 4.6)
    body(c, knot, R("#a87a46"), K("#2c1a0c"))
    for r in (1.6, 3.4):
        for (x, y) in E(13, 17, r + 1, r * 0.9 + 1) - E(13, 17, r, r * 0.9):
            if (x, y) in knot:
                c.set(x, y, K("#5a3a1c"))
    fill(c, E(13, 17, 1.1, 1.1), K("#ffd850"))
    c.set(12, 16, K("#fff4b0"))
    for (x, y) in ((7, 25), (9, 23), (22, 7), (3, 9)):
        c.set(x, y, K("#c89a5a"))
    for (x, y) in ((6, 27), (5, 27), (11, 20)):
        c.set(x, y, K("#6a9a4a"))
    return done(c)


def heartwood(spec):
    """A split log: the cut end shows the red heart and the rings; the far end is splintered where the axe tore it."""
    c = Canvas(34, 26)
    barkbody = P([(9, 4), (27, 4), (30, 7), (28, 10), (31, 13), (28, 16), (30, 19), (26, 22), (9, 22)])
    body(c, barkbody, R("#7a5030"), K("#241408"))
    for y in (8, 12, 17):
        ln(c, [(12, y), (24, y + (1 if y == 12 else 0))], K("#4a2e18"))
    ln(c, [(11, 6), (24, 6)], K("#a87846"))
    endface = E(9, 13, 6.4, 9.2)
    paint(c, endface, R("#e0a868"))
    for (x, y) in endface:
        d = math.hypot((x + 0.5 - 9) / 6.4, (y + 0.5 - 13) / 9.2)
        if d < 0.30:
            c.set(x, y, K("#b02828"))
        elif d < 0.4:
            c.set(x, y, K("#7a2020"))
        elif int(d * 7) % 2 == 0 and d > 0.4:
            c.set(x, y, K("#b87840"))
    edge(c, endface, K("#3a2210"))
    ln(c, [(5, 10), (7, 8)], K("#fff0c0"))
    # splinters on the far end
    ln(c, [(29, 8), (32, 6)], K("#d8a868"))
    ln(c, [(30, 19), (33, 21)], K("#d8a868"))
    fill(c, {(27, 9), (27, 10), (28, 14), (27, 15), (27, 18)}, K("#d8a868"))
    return done(c)


def ancient_bark(spec):
    """A trough of ancient bark peeled whole from the trunk: furrowed grey outside, pale wood within, ragged rim, a skin of lichen."""
    c = Canvas(34, 26)
    outer = {(x, y) for (x, y) in E(17, 11, 15.4, 12.4) if y >= 8}
    for x in range(3, 32, 3):
        outer.discard((x, 8))
        outer.discard((x + 1, 8))
        if x % 2 == 0:
            outer.discard((x + 2, 9))
    body(c, outer, R("#6a5a48"), K("#1c140c"))
    for x in (7, 12, 17, 22, 27):
        ln(c, [(x, 13), (x - 1, 17), (x + 1, 21)], K("#32261a"))
        ln(c, [(x - 1, 13), (x - 2, 17)], K("#8a7860"))
    inner = E(17, 9, 14.4, 4.4)
    body(c, inner, R("#d0b080"), K("#1c140c"))
    for x in range(5, 30, 4):
        ln(c, [(x, 8), (x + 1, 10)], K("#9a7a48"))
    ln(c, [(6, 7), (12, 6)], K("#f0dca8"))
    for (x, y) in ((9, 16), (10, 16), (10, 17), (9, 17), (11, 17), (10, 18)):
        c.set(x, y, K("#9aa890"))
    for (x, y) in ((22, 19), (23, 19), (23, 20)):
        c.set(x, y, K("#6a8a48"))
    return done(c)


def world_tree_leaf(spec):
    """A golden leaf of the World Tree: broad, veined, on a bent stem, with a bead of light at its tip."""
    c = Canvas(26, 32)
    a, b = (4, 29), (21, 4)
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    leaf = set()
    for i in range(0, 121):
        s = i / 120
        w = 8.6 * (math.sin(math.pi * min(1, s * 1.05)) ** 0.75) if s > 0.14 else 0
        cx, cy = a[0] + ux * L * s, a[1] + uy * L * s
        if w > 0:
            leaf |= CAP((cx - uy * w, cy + ux * w), (cx + uy * w, cy - ux * w), 0.5, 0.5)
    leaf = {p for p in leaf}
    paint(c, leaf, R("#e8b820"))
    mid = [(a[0] + ux * L * s, a[1] + uy * L * s) for s in (0.1, 0.9)]
    ln(c, [mid[0], mid[1]], K("#fff4a8"))
    for s in (0.3, 0.5, 0.7):
        cx, cy = a[0] + ux * L * s, a[1] + uy * L * s
        for sgn in (1, -1):
            ln(c, [(cx, cy), (cx + (ux * 0.5 - uy * sgn) * 5.2, cy + (uy * 0.5 + ux * sgn) * 5.2)], K("#a8781a"))
    edge(c, leaf, K("#7a4a08"))
    ln(c, [(4, 29), (2, 31)], K("#8a5a1a"))
    c.set(8, 25, K("#ffffff"))
    spark(c, 22, 3, K("#ffffff"), 1)
    return done(c)


def yggdrasil_fruit(spec):
    """Idunn's golden apple from the World Tree: two plump lobes, a dimple, a stem and a leaf, shining."""
    c = Canvas(26, 28)
    apple = E(9, 16, 7.8, 8.4) | E(16, 16, 7.8, 8.4)
    apple -= P([(11, 7), (14, 7), (12.5, 11)])
    body(c, apple, R("#f0b82a"), K("#6a3a08"))
    low = {p for p in apple if p[1] >= 20 and p[0] >= 8}
    paint(c, low, R("#e8801c"), bias=0.1)
    ln(c, [(5, 13), (5, 18)], K("#fff4b0"))
    c.set(6, 12, K("#ffffff"))
    ln(c, [(12, 7), (13, 4), (14, 2)], K("#5a3a18"))
    body(c, P([(14, 3), (21, 1), (23, 4), (17, 6)]), R("#58b038"), K("#143a14"))
    ln(c, [(15, 4), (21, 3)], K("#b8f08a"))
    for (x, y) in ((19, 12), (20, 20)):
        c.set(x, y, K("#b86a14"))
    spark(c, 3, 6, K("#fffbd8"), 2)
    return done(c)


def troll_hide(spec):
    """A stretched troll pelt: stone-grey skin, moss, warts and a stitched tear; a heavy head with ear-nubs, four legs, a stub tail."""
    c = Canvas(34, 32)
    skin = R("#7a8a68")
    torso = E(17, 17, 9.5, 8.5)
    limbs = [CAP((9, 12), (3, 8), 3.2, 2.2), CAP((25, 12), (31, 8), 3.2, 2.2), CAP((10, 23), (4, 28), 3.2, 2.2), CAP((24, 23), (30, 28), 3.2, 2.2), CAP((17, 24), (17, 30), 2.8, 1.6),
             E(17, 7, 5.4, 5), CAP((13, 4), (11, 1), 2, 1.2), CAP((21, 4), (23, 1), 2, 1.2)]
    whole = torso
    for l in limbs:
        whole = whole | l
    body(c, whole, skin, K("#1c2818"))
    for (x, y) in edge_of(whole):
        if (x + 1, y) not in whole or (x, y + 1) not in whole:
            c.set(x, y, K("#b8a880"))
    for (x, y) in ((14, 14), (15, 14), (20, 18), (21, 18), (13, 20), (22, 14), (12, 17)):
        c.set(x, y, K("#a8b890"))
        c.set(x, y + 1, K("#4a5a40"))
    for (x, y) in ((16, 21), (17, 21), (18, 21), (17, 22), (24, 10), (25, 10), (6, 24), (7, 24)):
        c.set(x, y, K("#4c8a3c"))
    fill(c, E(15, 7, 1.2, 1), K("#10180c"))
    fill(c, E(19, 7, 1.2, 1), K("#10180c"))
    c.set(15, 6, K("#e8d84a"))
    c.set(19, 6, K("#e8d84a"))
    ln(c, [(16, 10), (18, 10)], K("#2a3a24"))
    ln(c, [(15, 12), (17, 16), (16, 19)], K("#2a3a24"))
    for yy in (12, 14, 16):
        c.set(15, yy, K("#e8dcb0"))
        c.set(17, yy + 1, K("#e8dcb0"))
    return done(c)


def frost_giant_tear(spec):
    """A tear shed by a frost giant, frozen: a faceted drop of pale ice, a frost crown on its tip."""
    c = Canvas(22, 34)
    drop = E(11, 22, 8.6, 9.6) | P([(11, 3), (3.2, 20), (18.8, 20)])
    paint(c, drop, R("#a8e0f8"))
    leftf = P([(11, 3), (2, 22), (11, 31)])
    rightf = P([(11, 3), (20, 22), (11, 31)])
    fill(c, leftf & drop, K("#d8f6ff"))
    fill(c, rightf & drop, K("#5aa8d8"))
    mid = P([(11, 5), (7, 23), (11, 30), (15, 23)])
    fill(c, mid & drop, K("#9ad8f4"))
    for a, b in (((11, 4), (11, 30)), ((11, 4), (6, 24)), ((11, 4), (16, 24)), ((6, 24), (11, 30)), ((16, 24), (11, 30))):
        c.line(a[0], a[1], b[0], b[1], K("#4a88c0"))
    ln(c, [(5, 17), (4, 22)], K("#ffffff"))
    c.set(8, 12, K("#ffffff"))
    c.set(9, 11, K("#ffffff"))
    # frost crown: three tiny ice spikes
    for (x, y0, y1) in ((9, 3, 0), (11, 3, 0), (13, 3, 1)):
        c.line(x, y0, x, y1, K("#e8faff"))
    edge(c, drop, K("#2a5a98"))
    spark(c, 19, 10, K("#ffffff"), 1)
    return done(c)


def ember_muspelheim(spec):
    """A coal of Muspelheim: black faceted stone split by glowing cracks, three flame tongues rising from it."""
    c = Canvas(28, 32)
    rock = P([(3, 17), (8, 12), (16, 11), (23, 15), (25, 22), (20, 28), (11, 29), (5, 25)])
    paint(c, rock, R("#3a3440"))
    cracks = [[(8, 17), (12, 20), (11, 25)], [(12, 20), (18, 18), (21, 21)], [(15, 14), (16, 18)], [(18, 18), (19, 26)]]
    for p in cracks:
        for a, b in zip(p, p[1:]):
            c.line(a[0] + 1, a[1], b[0] + 1, b[1], K("#a82a10"))
    for p in cracks:
        ln(c, p, K("#ff8a1c"))
    for (x, y) in ((12, 20), (18, 18), (16, 15)):
        c.set(x, y, K("#ffe070"))
    edge(c, rock, K("#14101a"))
    ln(c, [(6, 18), (9, 14)], K("#7a7288"))
    flames = [P([(9, 14), (8, 8), (11, 3), (11, 9), (13, 13)]), P([(13, 13), (14, 6), (16, 0), (18, 7), (19, 13)]), P([(18, 13), (20, 8), (24, 7), (22, 12), (23, 15)])]
    for f in flames:
        paint(c, f, R("#ff5a1a"))
    core = [P([(10, 13), (10, 9), (11, 7), (12, 12)]), P([(15, 13), (16, 7), (17, 4), (17, 12)])]
    for f in core:
        fill(c, f, K("#ffd050"))
    c.set(16, 8, K("#fff8c0"))
    return done(c)


def wyrm_scale(spec):
    """A wyrm's plate: an armoured hexagon of dark venom-green, chevron ridges, three dorsal spines and an acid-yellow edge."""
    c = Canvas(34, 30)
    plate = P([(2, 17), (8, 8), (26, 8), (32, 17), (26, 27), (8, 27)])
    spines = [P([(10, 9), (12, 1), (15, 9)]), P([(16, 9), (19, 0), (22, 9)]), P([(23, 9), (26, 3), (28, 10)])]
    allc = plate
    for sp in spines:
        allc = allc | sp
    paint(c, allc, R("#2a7a3a"))
    for x0 in (9, 14, 19, 24):
        ln(c, [(x0, 12), (x0 + 4, 17), (x0, 23)], K("#44a644"))
        ln(c, [(x0 - 1, 12), (x0 + 3, 17), (x0 - 1, 23)], K("#14461e"))
    edge(c, allc, K("#0c2c14"))
    for (x, y) in ((12, 3), (12, 4), (19, 2), (19, 3), (26, 5)):
        c.set(x, y, K("#e4ff7a"))
    ln(c, [(4, 17), (8, 11)], K("#c8f070"))
    c.set(3, 17, K("#e4ff7a"))
    return done(c)


def hels_crown_shard(spec):
    """A broken piece of Hel's crown: half bone-white, half night-black, three spikes, a cold green gem."""
    c = Canvas(34, 28)
    band = P([(2, 20), (8, 17), (22, 17), (32, 20), (31, 25), (22, 24), (8, 24), (3, 24)])
    spikes = [P([(6, 18), (8, 9), (10, 18)]), P([(13, 18), (16, 1), (19, 18)]), P([(22, 18), (25, 8), (28, 19)])]
    crown = band
    for s in spikes:
        crown = crown | s
    paint(c, crown, R("#e8e0c8"))
    dark = R("#3a2a50")
    right = {(x, y) for (x, y) in crown if x >= 16 + int(2 * math.sin(y / 3.0))}
    paint(c, right, dark)
    edge(c, crown, K("#1c1428"))
    # broken, jagged left end
    for (x, y) in ((2, 20), (2, 21), (3, 22), (2, 23), (3, 24)):
        c.set(x, y, K("#b8b09a"))
    ln(c, [(14, 8), (15, 12), (14, 16)], K("#8a8470"))
    ln(c, [(24, 12), (25, 15)], K("#8a60b0"))
    gem = E(17, 21, 2.4, 2)
    paint(c, gem, R("#3ae88a"))
    c.set(16, 20, K("#e0fff0"))
    ln(c, [(16, 4), (17, 8)], K("#c8d4ff"))
    return done(c)


def valkyrie_feather(spec):
    """A white valkyrie feather: long, split barbs, a silvered quill, a gold nib."""
    c = Canvas(24, 36)
    a, b = (19, 33), (4, 3)
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    vane = set()
    for i in range(0, 161):
        s = 0.22 + 0.78 * i / 160
        w = 5.4 * math.sin(math.pi * min(1, (s - 0.1) / 0.9)) ** 0.7
        cx, cy = a[0] + ux * L * s, a[1] + uy * L * s
        vane |= CAP((cx - uy * w, cy + ux * w), (cx + uy * w, cy - ux * w), 0.5, 0.5)
    # barb splits: notches along both edges
    notch = set()
    for s in (0.42, 0.58, 0.74):
        for sgn in (-1, 1):
            cx, cy = a[0] + ux * L * s, a[1] + uy * L * s
            for k in range(3, 8):
                notch.add((int(cx + (-uy * sgn) * k * 0.9), int(cy + (ux * sgn) * k * 0.9)))
    vane -= notch
    paint(c, vane, R("#eef0f8"))
    quill = CAP((a[0] + ux * L * 0.05, a[1] + uy * L * 0.05), (a[0] + ux * L * 0.97, a[1] + uy * L * 0.97), 0.9, 0.6)
    fill(c, quill, K("#aeb6cc"))
    for s in (0.35, 0.5, 0.66, 0.8):
        cx, cy = a[0] + ux * L * s, a[1] + uy * L * s
        for sgn in (-1, 1):
            c.line(cx, cy, cx + (ux * 0.7 - uy * sgn) * 4, cy + (uy * 0.7 + ux * sgn) * 4, K("#c8d0e4"))
    nib = CAP((19, 33), (a[0] + ux * L * 0.22, a[1] + uy * L * 0.22), 1.1, 1.3)
    body(c, nib, R("#e8b838"), K("#5a3a08"))
    c.set(6, 6, K("#ffffff"))
    c.set(7, 9, K("#ffffff"))
    spark(c, 21, 6, K("#fffbe0"), 1)
    return done(c)


def warg_pelt(spec):
    """A hank of warg fur tied with leather: black locks fanning from the tie, silver at their tips, one ember-red thread."""
    c = Canvas(34, 34)
    fur = R("#3a3a4e")
    ang = math.radians(34)
    ca, sa = math.cos(ang), math.sin(ang)
    org = (14, 25)
    off = (-3, 0)

    def rt(p):
        dx, dy = p[0] - org[0], p[1] - org[1]
        return (org[0] + dx * ca - dy * sa + off[0], org[1] + dx * sa + dy * ca + off[1])
    locks = [((11, 25), (3, 21), (3, 14)), ((13, 25), (6, 10), (11, 1)), ((15, 25), (19, 18), (17, 10)), ((17, 25), (24, 8), (25, 2)), ((18, 25), (26, 24), (29, 19))]
    for (b, ct, tp) in locks:
        cells = BEZ(rt(b), rt(ct), rt(tp), 3.0, 0.7, 24)
        body(c, cells, fur, K("#14141c"))
        sx, sy = bez_pt(rt(b), rt(ct), rt(tp), 0.5)
        ex, ey = bez_pt(rt(b), rt(ct), rt(tp), 0.95)
        ln(c, [(sx - 1, sy), (ex, ey)], K("#8a8aa8"))
        c.set(int(ex), int(ey) + 1, K("#d0d0e4"))
    tie = CAP(rt((9, 24.5)), rt((21, 24.5)), 1.9, 1.9)
    body(c, tie, R("#8a5a30"), K("#2a1608"))
    t0, t1 = rt((11, 24.5)), rt((19, 24.5))
    ln(c, [t0, t1], K("#c89a5a"))
    ln(c, [rt((15, 27)), rt((16, 30)), rt((14, 32))], K("#8a5a30"))
    ln(c, [rt((18, 27)), rt((20, 30))], K("#c83a30"))
    return done(c)


def sleipnir_hair(spec):
    """A braid of Sleipnir's grey mane: a tapering plait of silver strands in a gold tie, the tip fraying into free hairs."""
    c = Canvas(22, 40)
    hair = R("#aab2c4")
    for i in range(0, 8):
        y = 9 + i * 3.4
        sgn = -1 if i % 2 == 0 else 1
        cx = 11 + sgn * (2.4 - i * 0.18) + 1.4 * math.sin(i * 0.6)
        w = 4.9 - i * 0.3
        seg = ER(cx, y, w, 2.7, sgn * 30)
        body(c, seg, hair, K("#3a4258"))
        ln(c, [(cx - 2 * sgn, y - 1), (cx + 1 * sgn, y + 1)], K("#eef0fa"))
    body(c, B(7, 4, 15, 8), R("#e8b838"), K("#5a3a08"))
    c.set(8, 5, K("#fff4b0"))
    body(c, E(11, 2.4, 2.4, 2.2), R("#e8b838"), K("#5a3a08"))
    for (x1, y1) in ((3, 38), (7, 39), (11, 38), (15, 39), (19, 37)):
        ln(c, [(11 + (x1 - 11) * 0.2, 33), (11 + (x1 - 11) * 0.6, 35), (x1, y1)], K("#aab2c4"))
        c.set(x1, y1 - 1, K("#eef0fa"))
    ln(c, [(15, 5), (19, 9), (18, 14)], K("#e8b838"))
    return done(c)


def ratatoskr_acorn(spec):
    """Ratatoskr's acorn: a scaled cap, a golden nut with a squirrel's bite taken out of it."""
    c = Canvas(24, 28)
    nut = E(12, 18, 8, 8.6)
    nut |= P([(9, 24), (15, 24), (12, 27)])
    nut -= E(19, 22, 3.4, 3.4)
    body(c, nut, R("#d89a38"), K("#4a2808"))
    # the bite's pale inside
    for (x, y) in nut:
        if math.hypot(x + 0.5 - 19, y + 0.5 - 22) <= 5.0:
            c.set(x, y, K("#f4e0a8"))
    ln(c, [(17, 18), (20, 17)], K("#fff6d0"))
    cap = E(12, 11, 9.6, 6.8) - B(0, 13, 24, 28)
    body(c, cap, R("#7a5632"), K("#241408"))
    for row, yy in enumerate((8, 10, 12)):
        for x in range(3 + (row % 2) * 2, 22, 4):
            if (x, yy) in cap and (x + 1, yy) in cap:
                c.set(x, yy, K("#4a3018"))
                c.set(x + 1, yy, K("#4a3018"))
    ln(c, [(12, 5), (12, 3), (14, 1)], K("#4a3018"))
    ln(c, [(12, 4), (13, 2)], K("#8a6a3a"))
    c.set(6, 8, K("#c8a470"))
    c.set(7, 7, K("#c8a470"))
    ln(c, [(6, 16), (6, 21)], K("#ffe0a0"))
    return done(c)


# ------------------------------------------------------------------ summons


def fenrirs_chain(spec):
    """Gleipnir's iron cousin: a chain of heavy links that has snapped; one link is torn open, a fragment tumbling free."""
    c = Canvas(38, 34)
    iron = R("#a4acc4")

    def ring(cx, cy, ang, rx=5.8, ry=4.0):
        outer = ER(cx, cy, rx, ry, ang)
        inner = ER(cx, cy, rx - 2.2, ry - 2.1, ang)
        return outer - inner

    def bar(cx, cy, ang):
        return ER(cx, cy, 4.8, 1.8, ang)

    ang = -42
    links = []
    pts = [(5, 29), (10, 24.5), (15, 20)]
    kinds = ["ring", "bar", "ring"]
    for (x, y), k in zip(pts, kinds):
        links.append(ring(x, y, ang) if k == "ring" else bar(x, y, ang))
    # the snapped link: an open ring whose gap faces up-right, glowing where it tore
    snapped = ring(20, 15.5, ang, 5.4, 3.6)
    snapped -= {p for p in snapped if (p[0] - 20) * 0.7 - (p[1] - 15.5) * 0.7 > 2.6 and abs((p[0] - 20) * 0.7 + (p[1] - 15.5) * 0.7) < 1.8}
    links.append(snapped)
    tail = [ring(29, 8, ang), bar(33.5, 3.8, ang)]
    for l in links + tail:
        body(c, l, iron, K("#1c2030"))
    # a half-link that flew off
    frag = ER(29, 20, 3.8, 3.0, 20) - ER(29, 20, 1.8, 1.4, 20) - B(29, 14, 40, 20)
    body(c, frag, iron, K("#1c2030"))
    for (x, y) in ((25, 12), (26, 11)):
        c.set(x, y, K("#ff7a2a"))
    c.set(24, 13, K("#ffd070"))
    for (x, y) in ((22, 22), (25, 25), (31, 26)):
        c.set(x, y, K("#ffb040"))
    for (x, y) in ((4, 28), (9, 23), (28, 7)):
        c.set(x, y, K("#e8eefc"))
    return done(c)


def nidhogg_summon(spec):
    """A root Nidhogg has been gnawing: an arch of black bark, a scalloped bite at one end, an embedded fang, green venom."""
    c = Canvas(38, 30)
    p0, p1, p2 = (5, 27), (18, -8), (33, 26)
    root = BEZ(p0, p1, p2, 4.2, 3.4, 30)
    # scalloped gnaw marks at the left foot
    for (x, y) in (E(2.5, 24, 2.2, 2.2) | E(3.5, 28, 2.2, 2.2) | E(6, 21, 1.8, 1.8)):
        root.discard((x, y))
    body(c, root, R("#4a3a52"), K("#120c18"))
    ln(c, [(7, 22), (9, 15), (14, 9)], K("#7a6a88"))
    ln(c, [(30, 22), (28, 15)], K("#2a1e34"))
    # pale inside of the gnawed foot
    for (x, y) in root:
        if x <= 8 and y >= 22:
            c.set(x, y, K("#d8c8a0"))
    # bark furrows and rootlets
    for (x, y, x2, y2) in ((6, 18, 7, 22), (10, 11, 12, 14), (25, 11, 24, 14), (31, 20, 30, 24)):
        c.line(x, y, x2, y2, K("#241a2e"))
    ln(c, [(33, 26), (36, 28)], K("#4a3a52"))
    ln(c, [(32, 26), (34, 29)], K("#4a3a52"))
    ln(c, [(31, 14), (35, 11), (36, 8)], K("#4a3a52"))
    # the fang driven into the crown of the arch
    fang = P([(14, 9), (22, 9), (19, 0)])
    body(c, fang, R("#f4f0e0"), K("#3a3a30"))
    # tooth-mark punctures in pairs
    for (x, y) in ((11, 11), (13, 11), (24, 10), (26, 11), (21, 21), (23, 21)):
        c.set(x, y, K("#0a0610"))
    # venom
    for (x, y) in ((17, 11), (17, 12), (17, 13), (31, 21)):
        c.set(x, y, K("#6aff4a"))
    c.set(17, 15, K("#a8ff8a"))
    c.set(18, 11, K("#a8ff8a"))
    return done(c)


def surtr_summon(spec):
    """A burnt brand from Surtr's fire: charred haft, an iron band, a head glowing from ember to white-hot, a flame above."""
    c = Canvas(26, 38)
    haft = CAP((6, 35), (16, 15), 2.2, 3.4)
    body(c, haft, R("#3a3030"), K("#0c0808"))
    ln(c, [(8, 30), (10, 26), (9, 22)], K("#c83a18"))
    ln(c, [(12, 25), (13, 21)], K("#c83a18"))
    c.set(5, 33, K("#7a6a60"))
    head = E(17, 11, 5.6, 6.8)
    paint(c, head, R("#ff4a18"))
    fill(c, E(17, 10, 3, 4), K("#ff9a2a"))
    fill(c, E(17, 9, 1.6, 2.4), K("#fff0a0"))
    edge(c, head, K("#601008"))
    body(c, P([(11, 17), (21, 14), (22, 17), (13, 21)]), R("#6a7488"), K("#1c2230"))
    fl = [P([(13, 8), (12, 2), (15, 5), (16, 0), (18, 5), (21, 1), (21, 8)])]
    for f in fl:
        paint(c, f, R("#ff6a1a"))
        fill(c, P([(15, 7), (16, 3), (18, 7)]), K("#ffd060"))
    for (x, y) in ((22, 7), (24, 4), (9, 11), (4, 12)):
        c.set(x, y, K("#ffb040"))
    return done(c)


def hel_summon(spec):
    """A bone coin of Hel: half living pale, half dead black, a round rune-hole through it, a cord to hang it by."""
    c = Canvas(28, 32)
    disc = E(14, 18, 12, 12)
    paint(c, disc, R("#e8e0c8"))
    dark = {(x, y) for (x, y) in disc if x >= 14 + int(2.5 * math.sin(y / 3.2))}
    paint(c, dark, R("#3a2a54"))
    edge(c, disc, K("#14101e"))
    rim = E(14, 18, 12, 12) - E(14, 18, 10, 10)
    for (x, y) in rim:
        if (x, y) in dark:
            c.set(x, y, K("#5a4a7a"))
        else:
            c.set(x, y, K("#c8c0a4"))
    for (x, y) in E(14, 18, 4.2, 4.2):
        disc.discard((x, y))
        c.set(x, y, (0, 0, 0, 0))
    for (x, y) in E(14, 18, 4.2, 4.2) - E(14, 18, 3.2, 3.2):
        c.set(x, y, K("#8a8068") if x < 14 else K("#6a5a8a"))
    # runes graven around the ring
    for (x, y) in ((6, 15), (6, 16), (6, 17), (7, 16), (8, 15), (8, 17)):
        c.set(x, y, K("#8a8068"))
    for (x, y) in ((20, 14), (21, 15), (22, 16), (21, 17), (20, 18), (21, 20)):
        c.set(x, y, K("#9a8aca"))
    for (x, y) in ((12, 8), (13, 9), (14, 8), (15, 9), (16, 8)):
        c.set(x, y, K("#8a7aaa") if x >= 14 else K("#8a8068"))
    ln(c, [(12, 26), (14, 27), (16, 26)], K("#8a7aaa"))
    c.set(8, 11, K("#ffffff"))
    c.set(9, 10, K("#ffffff"))
    # the hanging cord
    cord = E(14, 4.4, 4.4, 4.4) - E(14, 5.0, 2.4, 2.8)
    body(c, cord, R("#8a5a30"), K("#2a1608"))
    return done(c)


# ------------------------------------------------------------------ treasure bags


def knot_top(c, cx, y, rp, ec, fan=6, h=7, tilt=0):
    """The gathered cloth above a tie: a fan of folds."""
    pts = [(cx - 2.5, y + 1), (cx - fan, y - h), (cx - fan * 0.4, y - h * 0.55), (cx, y - h - 1), (cx + fan * 0.4, y - h * 0.55), (cx + fan + tilt, y - h + 1), (cx + 2.5, y + 1)]
    cells = P(pts)
    body(c, cells, rp, ec)
    return cells


def fenrir_bag(spec):
    """Fenrir's bag: a squat sack of grey wolf-fur, two wolf-ear points over a chain cinch, a wolf-head sigil on the belly."""
    c = Canvas(34, 36)
    fur = R("#8a909e")
    sack = E(17, 26, 14.4, 9.6) | E(17, 21, 10.5, 8) | B(12, 13, 21, 16)
    body(c, sack, fur, K("#242a38"))
    ears = P([(10, 14), (6, 1), (16, 10), (18, 10), (28, 2), (24, 14)])
    body(c, ears, fur, K("#242a38"))
    fill(c, P([(9, 11), (8, 5), (13, 10)]), K("#3a2a3a"))
    fill(c, P([(24, 10), (27, 5), (25, 12)]), K("#3a2a3a"))
    body(c, B(9, 14, 24, 16), R("#aab2c8"), K("#1c2230"))
    for x in (11, 15, 19, 22):
        c.set(x, 15, K("#4a5268"))
    for (x, y) in ((6, 24), (7, 25), (27, 23), (28, 24), (11, 31), (23, 31)):
        c.set(x, y, K("#b8bece"))
    head = P([(10, 19), (13, 22), (21, 22), (24, 19), (23, 28), (19, 32), (15, 32), (11, 28)])
    body(c, head, R("#d4dae8"), K("#2a3248"))
    fill(c, P([(11, 20), (12, 22), (13, 22)]), K("#4a4a60"))
    fill(c, P([(23, 20), (22, 22), (21, 22)]), K("#4a4a60"))
    c.set(13, 25, K("#ffc030"))
    c.set(14, 25, K("#ffc030"))
    c.set(20, 25, K("#ffc030"))
    c.set(21, 25, K("#ffc030"))
    fill(c, B(16, 29, 18, 30), K("#1c1c28"))
    ln(c, [(16, 31), (18, 31)], K("#ffffff"))
    ln(c, [(15, 27), (16, 29)], K("#9aa2b8"))
    ln(c, [(19, 27), (18, 29)], K("#9aa2b8"))
    return done(c)


def nidhogg_bag(spec):
    """Nidhogg's bag: a tall black-green pear, a crown of thorn-spikes at the neck, a root cord and a hanging fang."""
    c = Canvas(30, 40)
    hide = R("#2c4a3c")
    sack = E(15, 29, 11.4, 9.6) | P([(8, 24), (22, 24), (18, 14), (12, 14)])
    body(c, sack, hide, K("#0a1610"))
    thorns = [P([(10, 15), (4, 8), (11, 11)]), P([(11, 14), (10, 3), (15, 11)]), P([(14, 12), (16, 0), (18, 12)]), P([(15, 11), (21, 3), (20, 14)]), P([(19, 12), (26, 8), (21, 16)])]
    for t in thorns:
        body(c, t, hide, K("#0a1610"))
    for (x, y) in ((16, 1), (10, 4), (21, 4), (5, 9), (25, 9)):
        c.set(x, y, K("#6aff4a"))
    # root-cord tie
    body(c, B(9, 17, 21, 19), R("#6a4a30"), K("#1c1008"))
    ln(c, [(10, 18), (14, 18)], K("#a87a46"))
    ln(c, [(20, 19), (22, 24), (21, 28)], K("#6a4a30"))
    # the fang on the cord
    fang = P([(20, 28), (24, 28), (22, 35)])
    body(c, fang, R("#f4f0e0"), K("#3a3a30"))
    # belly emblem: a coiled root bitten through, in venom green
    ring_ = E(14, 29, 5.4, 5.4) - E(14, 29, 3.2, 3.2)
    ring_ -= B(14, 26, 20, 28)
    body(c, ring_, R("#3aa84a"), K("#0a2a14"))
    ln(c, [(12, 26), (10, 33), (17, 35)], K("#9aff7a"))
    c.set(8, 24, K("#7a9a8a"))
    c.set(7, 25, K("#7a9a8a"))
    c.set(22, 24, K("#6aff4a"))
    return done(c)


def surtr_bag(spec):
    """Surtr's bag: a round scorched sack, fire-red where it cracks, a flame-shaped neck and an ember ring-tie."""
    c = Canvas(34, 36)
    hide = R("#7a2a20")
    sack = E(17, 25, 14.6, 10.4) | E(17, 22, 11, 9)
    body(c, sack, hide, K("#1a0806"))
    # charred upper left and cracks of lava
    for p in ([(8, 20), (12, 24), (10, 29)], [(22, 20), (25, 26)], [(14, 32), (18, 29), (24, 31)]):
        ln(c, p, K("#ff7a1c"))
    for (x, y) in ((12, 24), (18, 29), (25, 26)):
        c.set(x, y, K("#ffe070"))
    # flame-shaped neck
    flame = P([(11, 17), (9, 9), (13, 12), (14, 3), (17, 9), (20, 0), (21, 10), (26, 6), (23, 17)])
    paint(c, flame, R("#ff5a1a"))
    fill(c, P([(14, 14), (16, 9), (19, 14)]), K("#ffd060"))
    fill(c, P([(16, 14), (17, 11), (18, 14)]), K("#fff4b0"))
    edge(c, flame, K("#601008"))
    # ring tie with ember beads
    tie = B(10, 17, 24, 19)
    body(c, tie, R("#4a4e60"), K("#0c0e18"))
    for x in (12, 17, 22):
        c.set(x, 18, K("#ff9a2a"))
    # emblem: the sun-sword rune of Surtr, a burning cross-rune
    ln(c, [(17, 22), (17, 32)], K("#ffd060"))
    ln(c, [(13, 25), (21, 25)], K("#ffd060"))
    ln(c, [(14, 22), (20, 22)], K("#ff8a2a"))
    c.set(17, 21, K("#fff8c0"))
    return done(c)


def hel_bag(spec):
    """Hel's bag: a slumped sack split down the middle, pale and black, its wilted neck drooping, a skull for a seal."""
    c = Canvas(34, 38)
    sack = E(15, 27, 12, 9.6) | E(15, 21, 8.5, 7.2) | P([(10, 17), (20, 17), (24, 22), (6, 22)])
    dark = {(x, y) for (x, y) in sack if x >= 15 + int(2.4 * math.sin(y / 3.4))}
    paint(c, sack, R("#e0d8c0"))
    paint(c, dark, R("#352650"))
    edge(c, sack, K("#100c1a"))
    # wilted neck bending right and down
    neck = P([(10, 18), (21, 18), (26, 14), (31, 15), (32, 21), (28, 19), (24, 22), (14, 21)]) | P([(11, 18), (9, 10), (16, 8), (20, 12), (21, 18)])
    body(c, neck, R("#c8c0a8"), K("#100c1a"))
    paint(c, {(x, y) for (x, y) in neck if x >= 16}, R("#2a1e40"))
    edge(c, neck, K("#100c1a"))
    # bone ring tie and a long loose tail
    body(c, B(9, 17, 21, 19), R("#f0e8d4"), K("#3a3248"))
    ln(c, [(20, 19), (24, 23), (23, 30), (26, 36)], K("#f0e8d4"))
    c.set(26, 36, K("#a89ec0"))
    # the skull seal
    sk = E(15, 28, 4.6, 4.2) | B(12, 30, 18, 33)
    body(c, sk, R("#f4eed8"), K("#3a3248"))
    fill(c, E(13, 28, 1.3, 1.3), K("#10101c"))
    fill(c, E(17, 28, 1.3, 1.3), K("#10101c"))
    for x in (13, 15, 17):
        c.line(x, 31, x, 32, K("#6a6280"))
    c.set(13, 27, K("#6af0ff"))
    c.set(17, 27, K("#6af0ff"))
    for (x, y) in ((5, 28), (6, 29), (24, 31), (25, 30)):
        c.set(x, y, K("#8a7aaa"))
    return done(c)


ITEMS = {
    "thors_valor_potion": potion_thors_valor,
    "aegis_potion": potion_aegis,
    "bifrost_potion": potion_bifrost,
    "all_fathers_eye_potion": potion_allfathers_eye,
    "hall_mead_potion": potion_hall_mead,
    "trickster_potion": potion_trickster,
    "blessing_potion": potion_blessing,
    "mimirs_potion": potion_mimirs,
    "tyrs_potion": potion_tyrs,
    "freyrs_potion": potion_freyrs,
    "thunder_iron": thunder_iron,
    "spindle_thread": spindle_thread,
    "rainbow_shard": rainbow_shard,
    "mimir_glass": mimir_glass,
    "valhalla_honey": valhalla_honey,
    "serpent_scale": serpent_scale,
    "rune_stone": rune_stone,
    "yggdrasil_sap": yggdrasil_sap,
    "sacred_root": sacred_root,
    "heartwood": heartwood,
    "ancient_bark": ancient_bark,
    "world_tree_leaf": world_tree_leaf,
    "yggdrasil_fruit": yggdrasil_fruit,
    "troll_hide": troll_hide,
    "frost_giant_tear": frost_giant_tear,
    "ember_of_muspelheim": ember_muspelheim,
    "wyrm_scale": wyrm_scale,
    "hels_crown_shard": hels_crown_shard,
    "valkyrie_feather": valkyrie_feather,
    "warg_pelt": warg_pelt,
    "sleipnir_hair": sleipnir_hair,
    "ratatoskr_acorn": ratatoskr_acorn,
    "fenrirs_chain": fenrirs_chain,
    "nidhogg_summon": nidhogg_summon,
    "surtr_summon": surtr_summon,
    "hel_summon": hel_summon,
    "fenrir_bag": fenrir_bag,
    "nidhogg_bag": nidhogg_bag,
    "surtr_bag": surtr_bag,
    "hel_bag": hel_bag,
}
