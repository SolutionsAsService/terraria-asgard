"""norse_items: weapons and accessories for the Asgard mod (see tlib/norse_reg.py for the registry contract).

Everything is drawn from primitives in a local frame (u along the item's axis, v across it, v>0 is the shaded lower-right side), never typed rows.
Light comes from the upper left; every piece ends in a selective 1 px outline. Docs: docs/art-records/norse_items.md.
"""
import math
from .psprite import Canvas, hexc, CLEAR
from .art import ramp, lit_poly, lit_cells, lit_line, lit_ellipse, outline_sel, _mask, LIGHT

L = LIGHT
INK = hexc("#0c0a14")


# ----------------------------------------------------------------------------------------------- helpers
class Fr:
    """A rotated frame: ang degrees from +x (counter-clockwise on screen). pt(u, v) -> canvas coords; v>0 is the lower-right side."""

    def __init__(s, ox, oy, ang):
        a = math.radians(ang)
        s.ox, s.oy = ox, oy
        s.d = (math.cos(a), -math.sin(a))
        s.n = (math.sin(a), math.cos(a))

    def pt(s, u, v=0.0):
        return (s.ox + u * s.d[0] + v * s.n[0], s.oy + u * s.d[1] + v * s.n[1])

    def quad(s, u0, u1, v0, v1):
        return [s.pt(u0, v0), s.pt(u1, v0), s.pt(u1, v1), s.pt(u0, v1)]

    def poly(s, lst):
        return [s.pt(u, v) for u, v in lst]

    def dot(s, c, u, v, col):
        x, y = s.pt(u, v)
        c.set(int(math.floor(x)), int(math.floor(y)), col)

    def line(s, c, u0, v0, u1, v1, col):
        (x0, y0), (x1, y1) = s.pt(u0, v0), s.pt(u1, v1)
        c.line(int(math.floor(x0)), int(math.floor(y0)), int(math.floor(x1)), int(math.floor(y1)), col)


def spline(pts, per=12):
    """Catmull-Rom through pts, returned densely."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(per):
            t = k / per
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(tuple(pts[-1]))
    return out


def resample(path, step=0.5):
    out = [path[0]]
    acc = 0.0
    for i in range(1, len(path)):
        a, b = path[i - 1], path[i]
        seg = math.hypot(b[0] - a[0], b[1] - a[1])
        while acc + seg >= step:
            t = (step - acc) / seg if seg else 0
            a = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            out.append(a)
            seg = math.hypot(b[0] - a[0], b[1] - a[1])
            acc = 0.0
        acc += seg
    if out[-1] != path[-1]:
        out.append(path[-1])
    return out


def tube(c, path, rad, col, steps=0.5, flat=False):
    """A lit tube along path. rad: number, or fn(t)->radius, t in 0..1. col: a 5-tone ramp, or fn(t, tone)->colour.
    Returns the cell dict {(x,y): t}."""
    pts = resample(path, steps)
    n = len(pts)
    best = {}
    for i, (cx, cy) in enumerate(pts):
        t = i / max(1, n - 1)
        r = rad(t) if callable(rad) else rad
        for y in range(int(cy - r - 1), int(cy + r + 2)):
            for x in range(int(cx - r - 1), int(cx + r + 2)):
                nx, ny = (x + 0.5 - cx) / r, (y + 0.5 - cy) / r
                d = nx * nx + ny * ny
                if d <= 1.0 and ((x, y) not in best or best[(x, y)][0] > d):
                    best[(x, y)] = (d, nx, ny, t, r)
    for (x, y), (d, nx, ny, t, r) in best.items():
        amp = min(1.0, r / 2.6)
        v = 0.5 + 0.5 * (nx * L[0] + ny * L[1]) * amp * 1.1 - (0.08 if d > 0.6 else 0)
        if flat:
            v = 0.5
        tone = max(0, min(4, int(v * 5.0)))
        c.set(x, y, col(t, tone) if callable(col) else col[tone])
    return {k: v[3] for k, v in best.items()}


def blob(c, cells, col, bias=0.0):
    lit_cells(c, set(cells), col, bias=bias)


def discs(specs):
    """Union of (cx, cy, r) discs as a cell set."""
    cells = set()
    for cx, cy, r in specs:
        for y in range(int(cy - r - 1), int(cy + r + 2)):
            for x in range(int(cx - r - 1), int(cx + r + 2)):
                if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r * r:
                    cells.add((x, y))
    return cells


def erase(c, cx, cy, r):
    for y in range(int(cy - r - 1), int(cy + r + 2)):
        for x in range(int(cx - r - 1), int(cx + r + 2)):
            if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r * r:
                c.set(x, y, CLEAR)


def flame(c, x, y, h, w, lean, cols):
    """A flame tongue: base centre (x, y), height h, base width w, tip leaning lean px. cols = outer..inner list."""
    for k, col in enumerate(cols):
        hh = h * (1 - 0.22 * k)
        ww = w * (1 - 0.34 * k)
        pts_l, pts_r = [], []
        for i in range(0, 9):
            s = i / 8.0
            cx = x + lean * s * s
            wd = ww * 0.5 * (1 - s) ** 0.75 * (1 + 0.25 * math.sin(s * 3.1))
            yy = y - s * hh + k * 0.8
            pts_l.append((cx - wd, yy))
            pts_r.append((cx + wd, yy))
        c.poly(pts_l + pts_r[::-1], col)


def fin(c, k=0.28):
    outline_sel(c, k)
    return c


def px(c, pts, col):
    for x, y in pts:
        c.set(x, y, col)


def spark(c, x, y, col, core=(255, 255, 255, 255), r=2):
    for i in range(-r, r + 1):
        c.set(x + i, y, col)
        c.set(x, y + i, col)
    c.set(x, y, core)


WHITE = (255, 255, 255, 255)


# ----------------------------------------------------------------------------------------------- weapons
def mjolnir(spec):
    c = Canvas(44, 44)
    f = Fr(9, 35, 45)
    steel = ramp("#8a99b4")
    ironr = ramp("#4a5470")
    leather = ramp("#8a5028")
    gold = ramp("#e2b040")
    # wrist loop: a leather cord ring hanging off the pommel
    c.ellipse(5.5, 37.5, 4.2, 4.2, leather[1], fill=False, ring=0.55)
    for (x, y) in ((3, 35), (4, 34), (3, 36)):
        c.set(x, y, leather[3])
    # haft
    lit_poly(c, f.quad(-1, 26, -1.7, 1.7), leather)
    for u in (2, 5, 8, 11, 14):
        for v in (-1, 0, 1):
            f.dot(c, u + abs(v) * 0.4, v, leather[0])
    lit_poly(c, f.quad(21, 24, -2.4, 2.4), gold)             # collar under the head
    lit_ellipse(c, *f.pt(-1.2, 0), 2.4, 2.4, gold)            # pommel cap
    # head: a square block, end caps lighter than the middle
    lit_poly(c, f.quad(23, 35, -11, 11), steel)
    lit_poly(c, f.quad(23, 35, -11, -8.6), ironr, bias=0.1)
    lit_poly(c, f.quad(23, 35, 8.6, 11), ironr, bias=-0.05)
    # knotwork bands (rope: alternating gold / dark) either side of the middle
    for sgn in (-1, 1):
        v0, v1 = (-8.6, -6.2) if sgn < 0 else (6.2, 8.6)
        lit_poly(c, f.quad(23, 35, v0, v1), gold)
        for k in range(0, 12, 2):
            f.line(c, 23 + k, v0, 24.2 + k, v1 - 0.8, gold[0])
    # the rune (thurisaz) glows on the face
    glow = hexc("#bff0ff")
    for u in range(25, 33):
        f.dot(c, u, 0, glow)
    f.dot(c, 27, 1, glow)
    f.dot(c, 28, 1.6, glow)
    f.dot(c, 29, 1, glow)
    f.dot(c, 28, -1, hexc("#5ac0ff"))
    # lightning leaping off the striking face
    y0 = hexc("#ffe85a")
    bolt = [(31, 11), (34, 8), (33, 6), (37, 3), (36, 1)]
    for a, b in zip(bolt, bolt[1:]):
        c.line(a[0], a[1], b[0], b[1], y0)
        c.line(a[0] + 1, a[1], b[0] + 1, b[1], y0)
    c.set(35, 5, WHITE)
    c.set(37, 2, WHITE)
    c.set(40, 5, y0)
    c.set(41, 5, y0)
    c.set(40, 9, y0)
    return fin(c)


def gungnir(spec):
    c = Canvas(52, 52)
    f = Fr(3, 49, 45)
    gold = ramp("#e8b840")
    bladec = ramp("#d6e2f0")
    red = ramp("#b8283a")
    # shaft with golden rune bands
    lit_poly(c, f.quad(0, 42, -1.5, 1.5), gold)
    lit_ellipse(c, *f.pt(-0.5, 0), 2.2, 2.2, gold)
    for k, u in enumerate(range(5, 36, 5)):
        f.line(c, u, -1, u, 1, gold[0])
        f.dot(c, u + 1.6, (-1, 1, 0)[k % 3], gold[0])
        f.dot(c, u + 2.6, (1, -1, 0)[k % 3], gold[4])
    # socket collar
    lit_poly(c, f.quad(36, 40, -2.8, 2.8), gold)
    f.line(c, 38, -2, 38, 2, gold[0])
    # leaf blade, broad belly low, long point
    leaf = [(40, 0), (41.5, -4.4), (46, -6.4), (52, -5.6), (58, -3), (64, 0), (58, 3), (52, 5.6), (46, 6.4), (41.5, 4.4)]
    lit_poly(c, f.poly(leaf), bladec)
    # fuller: a darker blue centre groove, bright on its upper side
    f.line(c, 42, 0, 61, 0, bladec[1])
    f.line(c, 43, -1.2, 59, -1.2, bladec[4])
    f.line(c, 44, 1.6, 56, 1.6, bladec[1])
    # tassel: red cords knotted under the collar, hanging to the lower left
    c.set(*(int(v) for v in f.pt(35, 2.5)), red[3])
    cord = spline([f.pt(35, 2.5), (22, 30), (23, 34), (24, 38)], 6)
    tube(c, [f.pt(34, 2), (31, 21), (29, 27), (27, 31)], 1.0, red)
    for (x, y, rr) in ((27, 32, 2.0), (25, 33, 1.5)):
        pass
    for dx, dy in ((0, 0), (-2, 1), (2, -1)):
        tube(c, [(27 + dx, 31 + dy), (26 + dx, 36 + dy)], 0.9, red)
    c.set(27, 31, gold[3])
    lit_ellipse(c, 27.5, 30.5, 1.6, 1.6, gold)
    return fin(c)


def gjallarhorn(spec):
    c = Canvas(46, 40)
    ivory = ramp("#ead9a8")
    gold = ramp("#e8b43a")
    path = spline([(4.5, 5.5), (7, 18), (13, 29), (23, 35), (33, 33), (40, 24), (42, 12)], 14)
    bands = [(0.0, 0.05), (0.26, 0.32), (0.55, 0.60), (0.80, 0.84), (0.95, 1.0)]

    def col(t, tone):
        for a, b in bands:
            if a <= t <= b:
                return gold[tone]
        return ivory[tone]
    tube(c, path, lambda t: 1.7 + 4.6 * t ** 1.35, col)
    # the bell: a dark mouth ringed in gold
    ex, ey = path[-1]
    ang = math.atan2(path[-1][1] - path[-5][1], path[-1][0] - path[-5][0])
    rr = 1.7 + 4.6
    c.ellipse(ex, ey - 0.5, rr * 0.62, rr * 1.0, gold[2])
    c.ellipse(ex + 0.5, ey - 0.8, rr * 0.4, rr * 0.78, hexc("#2a1810"))
    c.ellipse(ex + 0.3, ey - 0.8, rr * 0.2, rr * 0.5, hexc("#130a06"))
    c.set(int(ex) - 3, int(ey) - 5, gold[4])
    c.set(int(ex) - 3, int(ey) - 4, gold[3])
    # rune etching on the ivory between bands: three short strokes
    i = lambda t: path[min(len(path) - 1, int(t * (len(path) - 1)))]
    for t, k in ((0.40, 0), (0.43, 1), (0.69, 0), (0.72, 1), (0.88, 0)):
        x, y = i(t)
        x, y = int(x), int(y)
        c.set(x, y, hexc("#9a6a22"))
        c.set(x + (1 if k else -1), y + 1, hexc("#9a6a22"))
        c.set(x, y + 1, hexc("#9a6a22"))
    # mouthpiece tip and a gold chain loop hanging from the first band (carrying chain)
    x, y = i(0.02)
    c.set(int(x) - 1, int(y) - 2, ivory[4])
    chain = [(5, 6), (1, 10), (1, 17), (4, 23)]
    for (a, b) in zip(chain, chain[1:]):
        c.line(a[0], a[1], b[0], b[1], gold[1])
    return fin(c)


def freyrs_bow(spec):
    c = Canvas(32, 54)
    wood = ramp("#7ec2d8")
    bone = ramp("#f0f4f6")
    fur = ramp("#e8ecf2")
    top = [(15, 1), (11.5, 3), (9.5, 8), (12, 16), (18, 22), (20.5, 27)]
    bot = [(x, 54 - y) for x, y in top][::-1]
    path = spline(top + bot[1:], 10)
    # string first, straight between the tips, so the limbs overlap it
    for y in range(4, 51):
        c.set(10, y, hexc("#dce8f0"))
    tube(c, path, lambda t: 1.5 + 1.0 * math.sin(math.pi * t) ** 0.7, wood)
    # carved ends: bone caps with a notch, tips flaring away like skis
    for (tx, ty, dy) in ((15, 1, 1), (15, 53, -1)):
        lit_ellipse(c, tx, ty + dy * 1.2, 2.3, 2.3, bone)
        c.set(tx - 1, ty + dy * 2, hexc("#4a6a7a"))
    # carved rune band on each limb
    for (x, y) in ((11, 7), (10, 11), (14, 40), (11, 44)):
        c.set(x, y, hexc("#2c5e78"))
    c.set(11, 11, hexc("#2c5e78"))
    # fur grip wrap: a fat ruff with ragged tufts
    cells = discs([(20, 24, 3), (21, 27, 3.4), (20, 30, 3)])
    lit_cells(c, cells, fur)
    for (x, y) in ((23, 25), (24, 28), (23, 31), (18, 33), (22, 33)):
        c.set(x, y, fur[3])
    for (x, y) in ((19, 26), (21, 29), (19, 31)):
        c.set(x, y, fur[1])
    c.set(21, 26, fur[4])
    # a hanging leather thong with a bead
    tube(c, [(18, 32), (16, 36), (16, 40)], 0.9, ramp("#8a5028"))
    lit_ellipse(c, 16, 41.5, 1.4, 1.4, ramp("#e8b43a"))
    return fin(c)


def draugr_blade(spec):
    c = Canvas(46, 44)
    f = Fr(5, 38, 45)
    iron = ramp("#6a7270")
    rust = ramp("#a85a2a")
    bone = ramp("#e4dcc0")
    # blade: a seax, straight spine, belly, a clipped (broken-back) point
    blade = [(11, -4.6), (33, -4.6), (44, 1.4), (40, 4.4), (28, 5.4), (11, 4.8)]
    lit_poly(c, f.poly(blade), iron)
    # a rust band down the cutting edge and a patch near the guard, clean strokes
    lit_poly(c, f.poly([(11, 2.2), (31, 2.6), (40, 3.4), (28, 5.4), (11, 4.8)]), rust)
    lit_poly(c, f.poly([(12, -3.2), (18, -3.2), (19, -1.2), (12, -0.8)]), rust)
    f.line(c, 14, -0.2, 36, 0.4, iron[4])                      # a bright worn fuller
    # notches bitten out of the edge
    for u, v in ((16, 5.2), (22, 5.6), (28, 5.4), (35, 4.6)):
        x, y = f.pt(u, v)
        erase(c, x, y, 1.9)
    x, y = f.pt(43.5, 1.6)
    erase(c, x, y, 1.0)
    # pits
    for u, v in ((20, -1.4), (26, -2.2), (31, 0.8)):
        f.dot(c, u, v, iron[0])
    # crude iron guard, bent
    lit_poly(c, f.poly([(9, -5.4), (11.5, -5.0), (11.5, 5.0), (9, 5.6)]), ramp("#3e4448"))
    # bone-wrapped grip: wraps are dark strokes across a pale core
    lit_poly(c, f.quad(0, 9, -2.2, 2.2), bone)
    for u in (1.5, 3.5, 5.5, 7.5):
        f.line(c, u, -2, u + 1, 2, bone[1])
    # a knuckle of bone for a pommel, with a dark eye-hole
    lit_ellipse(c, *f.pt(-1.5, 0), 3.0, 3.0, bone)
    f.dot(c, -2, -0.5, bone[0])
    f.dot(c, -0.8, 1.2, bone[0])
    return fin(c)



def staff_of_storms(spec):
    c = Canvas(44, 54)
    wood = ramp("#6a4a34")
    cloud = ramp("#7a88b0")
    gem = ramp("#2aa8f0")
    bolt = hexc("#ffe85a")
    # gnarled haft: a wobbling tube leaning up and to the right, with knots
    path = spline([(9, 52), (12, 44), (11, 36), (16, 28), (17, 21), (21, 15)], 10)
    tube(c, path, lambda t: 1.7 + 0.5 * math.sin(t * 17) + 0.5 * t, wood)
    for (x, y, r) in ((11, 40, 1.6), (16, 26, 1.7)):
        lit_ellipse(c, x + 1.5, y, r, r, wood)
    # the claw: three wooden fingers cradling the gem
    for (a, b, d) in (((19, 18), (13, 12), (13, 7)), ((21, 17), (21, 11), (21, 8)), ((22, 17), (29, 12), (30, 8))):
        tube(c, [a, b, d], 1.3, wood)
    # the storm cloud: overlapping lit puffs, pale on top, slate underneath
    puffs = [(13, 8, 5.2), (20, 5.5, 6.2), (27.5, 7.5, 5.4), (32, 11, 3.8), (9, 12, 3.6), (19, 10.5, 5.6), (25, 11.5, 4.6)]
    for (x, y, r) in puffs:
        lit_ellipse(c, x, y, r, r, cloud)
    for (x, y) in ((17, 13), (22, 14), (27, 14), (12, 14), (31, 14)):      # dark rain-belly
        c.set(x, y, cloud[0])
    # lightning knot: a zigzag that crosses the cloud and falls past the gem
    z = [(22, 1), (19, 6), (23, 8), (18, 14), (22, 15), (17, 22)]
    for a, b in zip(z, z[1:]):
        c.line(a[0], a[1], b[0], b[1], bolt)
        c.line(a[0] + 1, a[1], b[0] + 1, b[1], bolt)
    c.set(19, 6, WHITE)
    # the blue gem in the claw
    c.poly([(21, 14.5), (25.5, 18), (21, 24), (16.5, 18)], gem[2])
    lit_poly(c, [(21, 14), (25.5, 18), (21, 24.5), (16.5, 18)], gem)
    c.set(19, 17, WHITE)
    c.set(20, 16, hexc("#d6f4ff"))
    # rain drops
    for (x, y) in ((8, 17), (29, 18), (34, 16)):
        c.set(x, y, hexc("#8ad0ff"))
        c.set(x, y + 1, hexc("#8ad0ff"))
    return fin(c)


def laevateinn(spec):
    c = Canvas(52, 52)
    f = Fr(7, 45, 45)
    ironr = [hexc("#14080c"), hexc("#2c1018"), hexc("#4a1a22"), hexc("#7a2a2a"), hexc("#a84a36")]
    hot = ramp("#e8501a")
    # twisted blade: width pulses hard so it reads as a wrung bar of iron, with a spiral of lava
    pl, pr = [], []
    for i in range(0, 42):
        u = 11 + i
        w = 2.5 + 1.5 * math.sin(i * 0.62) - (max(0, i - 33) * 0.30)
        pl.append((u, -w))
        pr.append((u, w))
    pl.append((54, 0))
    cells = _mask(f.poly(pl + pr[::-1]))
    lit_cells(c, cells, ironr)
    for (x, y) in cells:
        u = (x + 0.5 - f.ox) * f.d[0] + (y + 0.5 - f.oy) * f.d[1]
        v = (x + 0.5 - f.ox) * f.n[0] + (y + 0.5 - f.oy) * f.n[1]
        if int((u + v * 1.6) // 3.6) % 2 == 0:
            c.set(x, y, hot[2] if v > -1.2 else hot[3])
    # guard: two curled horns of black iron, a grip wound in red cord, a molten pommel
    lit_poly(c, f.poly([(8, -8), (12, -3.5), (12, 3.5), (8, 8), (9.5, 0)]), ramp("#5a4660"))
    lit_poly(c, f.quad(0, 8, -1.7, 1.7), ramp("#7a1c1c"))
    for u in (1.5, 3.5, 5.5):
        f.line(c, u, -1.5, u + 1, 1.5, hexc("#2a0808"))
    lit_ellipse(c, *f.pt(-1.5, 0), 2.8, 2.8, hot)
    # flame wreath: three big tongues streaming back from the blade, not a comb
    fl = [hexc("#e03a14"), hexc("#ff8a24"), hexc("#ffd860"), hexc("#fff4b8")]
    for (u, v, h, w, ln) in ((22, -3.2, 11, 6, -4), (33, -3.2, 13, 7, -5), (40, -2.4, 7, 4.2, -4), (28, 4, 7, 4.5, -3)):
        x, y = f.pt(u, v)
        flame(c, x, y, h, w, ln, fl)
    for (x, y) in ((6, 22), (41, 4), (48, 12), (14, 10)):
        c.set(x, y, hexc("#ffb040"))
    return fin(c)


def nidhogg_fang(spec):
    c = Canvas(44, 46)
    fangr = [hexc("#050c0b"), hexc("#0e1f1b"), hexc("#1c3a32"), hexc("#37a07e"), hexc("#b0ffd8")]
    wood = ramp("#6a4428")
    green = hexc("#5aff6a")
    # a crescent fang: thick root at the lower left, sweeping up and hooking over at the tip
    path = spline([(12, 33), (13, 24), (18, 15), (27, 9), (36, 8), (41, 12)], 10)
    tube(c, path, lambda t: 4.6 * (1 - t) ** 0.8 + 0.5, fangr)
    for (x, y) in ((11, 28), (13, 21), (17, 15), (23, 11), (30, 9)):
        c.set(x, y, fangr[4])
    for (x, y) in ((14, 28), (16, 22), (20, 16)):
        c.set(x, y, green)
    # hilt: a root-wrapped grip, three bands of bark cord, a guard of two root-claws
    lit_poly(c, [(8, 33), (16, 33), (15.5, 43), (9, 43)], wood)
    for y in (35, 38, 41):
        c.line(8, y + 1, 16, y - 1, wood[0])
        c.line(8, y, 16, y - 2, wood[4])
    for (x, y) in ((9, 36), (14, 39), (10, 42)):
        c.set(x, y, green)
    tube(c, [(7, 32), (4, 28), (6, 24)], 1.4, wood)
    tube(c, [(17, 32), (21, 31), (21, 27)], 1.4, wood)
    # root tail wrapping off the pommel
    tube(c, [(12, 43), (10, 45), (6, 44), (5, 40)], 1.1, wood)
    # venom drips from the hooked tip
    for (x, y, l) in ((40, 14, 4), (36, 11, 2)):
        for k in range(l):
            c.set(x, y + k, green)
        c.set(x, y + l, hexc("#d0ffd0"))
    return fin(c)


def valkyrie_spear(spec):
    c = Canvas(52, 56)
    f = Fr(12, 52, 64)
    gold = ramp("#f0d070")
    white = ramp("#f8faff")
    tipg = ramp("#f4c860")
    blade = ramp("#fff8e0")
    lit_poly(c, f.quad(0, 38, -1.7, 1.7), gold)
    lit_ellipse(c, *f.pt(0, 0), 2.3, 2.3, gold)
    # wings: a fan of feathers swept back from the socket, longest at the top, gold-tipped
    ends = [(39, 10.5), (33, 14), (26, 14.5), (19, 12)]
    for sgn in (-1, 1):
        for k, (ue, ve) in enumerate(ends):
            p0 = f.pt(33, sgn * 1.5)
            mid = f.pt(33 + (ue - 33) * 0.4 + 3, sgn * (ve * 0.5 + 1))
            end = f.pt(ue, sgn * ve)
            tube(c, [p0, mid, end], lambda t: 3.0 - 1.7 * t ** 1.3, white)
            x, y = end
            c.set(int(x), int(y), tipg[3])
    lit_poly(c, f.quad(31, 37.5, -2.8, 2.8), gold)
    kite = [(37.5, 0), (40, -4), (46, -5.6), (54, 0), (46, 5.6), (40, 4)]
    lit_poly(c, f.poly(kite), blade)
    lit_poly(c, f.poly([(38.5, 0), (41, -2.2), (46, -2.5), (52, 0)]), tipg, bias=0.15)
    f.line(c, 40, 0, 52, 0, hexc("#ffffff"))
    return fin(c)


def hels_grasp(spec):
    c = Canvas(46, 58)
    pale = ramp("#e4e8ea")        # bone
    flesh = ramp("#cc9a8a")       # the living half
    wisp = [hexc("#1a4ad8"), hexc("#2a8aff"), hexc("#6ad0ff"), hexc("#d8f8ff")]
    # shaft: bone with knuckled joints, the left edge still wrapped in dark sinew
    tube(c, [(21, 56), (22, 42), (23, 33)], 2.3, pale)
    for y in (51, 44, 38):
        lit_ellipse(c, 22, y, 3.2, 1.8, pale)
    lit_poly(c, [(19, 56), (20.5, 56), (21.5, 33), (20, 33)], ramp("#4a3a46"))
    lit_ellipse(c, 21, 55, 3.2, 2.4, pale)
    # back fingers first (bone side), then the flame, then the front fingers (living side)
    for (a, b, d, e) in (((26, 31), (32, 26), (35, 19), (31, 14)), ((24, 30), (28, 22), (29, 14), (25, 10))):
        tube(c, [a, b, d, e], 1.6, pale)
        for (x, y) in (b, d):
            lit_ellipse(c, x, y, 2.0, 2.0, pale)
    flame(c, 22, 26, 22, 9, 1.5, wisp)
    flame(c, 17, 21, 10, 4.5, -3, wisp[:3])
    flame(c, 28, 22, 10, 4.5, 3, wisp[:3])
    lit_ellipse(c, 22, 31, 6.2, 3.8, flesh)
    for (a, b, d, e) in (((17, 30), (11, 25), (9, 18), (13, 13)), ((19, 29), (16, 21), (17, 14), (21, 11))):
        tube(c, [a, b, d, e], 1.7, flesh)
        for (x, y) in (b, d):
            lit_ellipse(c, x, y, 2.1, 2.1, flesh)
    tube(c, [(17, 33), (11, 34), (8, 30)], 1.5, flesh)
    for (x, y) in ((10, 6), (33, 8), (22, 3), (5, 14), (38, 14)):
        c.set(x, y, wisp[2])
    c.set(22, 20, WHITE)
    c.set(22, 21, WHITE)
    return fin(c)



# ----------------------------------------------------------------------------------------------- accessories
def raven_charm(spec):
    c = Canvas(32, 34)
    gold = ramp("#d8a244")
    ink = [hexc("#05050e"), hexc("#0e0e24"), hexc("#1c1c3e"), hexc("#383a76"), hexc("#7a82d0")]
    tube(c, [(9, 1), (15, 10), (21, 1)], 1.0, ramp("#7a4a28"))
    # medallion: a bright gold rim round a pale-gold field so the black bird reads against it
    lit_ellipse(c, 15, 20, 11.2, 11.2, gold)
    lit_ellipse(c, 15, 20, 8.4, 8.4, ramp("#f0d488"), bias=0.1)
    for k in range(12):
        a = k * math.tau / 12 + 0.2
        if k % 2 == 0:
            c.set(int(15 + 9.9 * math.cos(a)), int(20 + 9.9 * math.sin(a)), gold[0])
    # the raven in profile: body, head high and forward, hooked beak, long tail, folded wing
    blob(c, discs([(13, 22, 5.6), (17.5, 20, 4.6), (20, 14.5, 3.3)]), ink)
    lit_poly(c, [(11, 24), (16, 24), (6, 33), (2, 31)], ink)                # tail down-left, breaks the disc
    lit_poly(c, [(22, 13), (31, 15.5), (22, 17.5)], [hexc("#0e0e1a"), hexc("#1c1c2e"), hexc("#2c2c44"), hexc("#44445e"), hexc("#7a7a98")])
    c.set(20, 13, hexc("#ffdc50"))
    c.set(21, 13, hexc("#ffdc50"))
    c.line(9, 20, 15, 26, ink[4])
    c.line(10, 21, 15, 27, ink[3])
    # legs
    c.line(12, 27, 12, 29, hexc("#5a4a30"))
    c.line(15, 27, 15, 29, hexc("#5a4a30"))
    return fin(c)


def bifrost_boots(spec):
    c = Canvas(38, 32)
    leather = ramp("#d8a868")
    strap = ramp("#f8ecc8")
    rainbow = ["#e8383c", "#f08a2a", "#f4d838", "#4ac85a", "#3a9af0", "#8a4ae0"]
    # the wing at the heel: six slim feathers, one per band, fanned up and back so each shows
    for k, col in enumerate(rainbow):
        ang = math.radians(98 + k * 13)
        L_ = 18 - abs(k - 1.5) * 1.1
        x0, y0 = 13, 19
        x1, y1 = x0 + L_ * math.cos(ang), y0 - L_ * math.sin(ang)
        tube(c, [(x0, y0), ((x0 + x1) / 2 + 2.2, (y0 + y1) / 2 - 1.2), (x1, y1)], lambda t: 2.2 - 1.5 * t ** 1.2, ramp(col))
    # sandal: a heel cup, a low instep, an upturned toe, a thick dark sole
    lit_poly(c, [(11, 17), (18, 17), (20, 21), (29, 21.5), (35, 24), (11, 27)], leather)
    lit_poly(c, [(9, 27), (36, 25), (37, 28), (33, 30), (11, 30.5), (8, 29)], ramp("#6a4020"))
    c.line(12, 29, 34, 28, hexc("#a8743a"))
    # rainbow ankle cuff: six one-pixel bands
    for i, col in enumerate(rainbow):
        c.rect(11, 17 + 0, 18, 17, hexc(rainbow[0]))
        break
    for i, col in enumerate(rainbow):
        c.set(11 + i, 18 + (0), hexc(col))
    # crossing straps and a gold buckle
    c.line(14, 20, 26, 25, strap[2])
    c.line(14, 21, 26, 26, strap[3])
    c.line(26, 21, 17, 25, strap[2])
    c.line(26, 22, 17, 26, strap[1])
    lit_cells(c, discs([(21, 23.4, 1.6)]), ramp("#e6b840"))
    c.set(20, 22, WHITE)
    return fin(c)


def tyrs_shield(spec):
    c = Canvas(34, 34)
    wood = ramp("#b8483a")
    ironr = ramp("#6a7488")
    cream = ramp("#f0e4c4")
    lit_ellipse(c, 17, 17, 15, 15, ironr)
    lit_ellipse(c, 17, 17, 13, 13, wood)
    for dx in (-8, -4, 4, 8):
        x0 = 17 + dx
        for y in range(4, 31):
            if (x0 - 17) ** 2 + (y - 17) ** 2 < 12.5 ** 2:
                c.set(x0, y, wood[1])
    # emblem: a blade rising out of the boss to the rim, a gold guard above the boss, a clenched fist below it
    lit_poly(c, [(15, 5), (19, 5), (19, 12), (15, 12)], cream)
    c.poly([(15, 5), (19, 5), (17, 1.6)], cream[4])
    lit_poly(c, [(10, 11), (24, 11), (24, 13), (10, 13)], ramp("#f0c040"))
    lit_poly(c, [(11, 24.5), (23, 24.5), (23, 29.5), (11, 29.5)], cream)
    for x in (12.6, 15.4, 18.2, 21):
        lit_cells(c, discs([(x, 24.2, 1.6)]), cream)
    c.line(12, 27, 22, 27, cream[1])
    c.line(20, 28, 23, 28, cream[1])
    lit_ellipse(c, 17, 17, 4.6, 4.6, ironr)
    c.set(15, 15, WHITE)
    c.set(16, 14, hexc("#dce6f0"))
    for k in range(8):
        a = k * math.tau / 8 + 0.2
        c.set(int(17 + 13.9 * math.cos(a)), int(17 + 13.9 * math.sin(a)), hexc("#e4ecf4"))
    c.line(27, 4, 33, 0, hexc("#8a6a3a"))
    c.line(31, 0, 33, 2, hexc("#e4e4f0"))
    c.line(29, 3, 29, 1, hexc("#e4e4f0"))
    erase(c, 5, 28, 1.6)
    return fin(c)


def heimdalls_eye(spec):
    c = Canvas(30, 30)
    gold = ramp("#e8b83a")
    amber = ramp("#f08a10")
    rainbow = ["#e8383c", "#f08a2a", "#f4d838", "#4ac85a", "#3a9af0", "#8a4ae0"]
    # the rainbow halo: an arc over the eye, one band per colour
    for k, col in enumerate(rainbow):
        r = 14.5 - k * 1.15
        for a in range(200, 341, 2):
            x, y = 15 + r * math.cos(math.radians(a)), 17 + r * 0.95 * math.sin(math.radians(a))
            c.set(int(x), int(y), hexc(col))
            c.set(int(x), int(y) + 1, hexc(col))
    # the eye: a gold almond lid, pale sclera, amber iris, slit pupil
    almond = [(2, 20), (7, 16), (15, 14), (23, 16), (28, 20), (23, 24), (15, 26), (7, 24)]
    lit_poly(c, almond, gold)
    lit_poly(c, [(5, 20), (9, 17.6), (15, 16.6), (21, 17.6), (25, 20), (21, 22.4), (15, 23.4), (9, 22.4)], ramp("#f8f0d8"))
    lit_ellipse(c, 15, 20, 4.4, 4.4, amber)
    c.rect(14, 17, 15, 23, hexc("#2a1204"))
    c.set(12, 18, WHITE)
    c.set(13, 17, hexc("#ffe8a0"))
    # three gold rays below: the watchman's gaze, and the loop that breaks the outline
    for (x, y) in ((8, 27), (15, 28), (22, 27)):
        c.set(x, y, gold[3])
    c.set(15, 29, gold[4])
    return fin(c)


def freyrs_totem(spec):
    c = Canvas(34, 34)
    gold = ramp("#e8b23a")
    wood = ramp("#5a3a24")
    mane = ramp("#a8681c")
    lit_poly(c, [(4, 29), (30, 29), (31, 33), (3, 33)], wood)
    c.line(6, 31, 28, 31, wood[3])
    # the boar, facing right: long body, a high shoulder hump, head low and forward
    body = discs([(12, 19, 7.5), (19, 17, 8), (23, 20, 5.5)])
    blob(c, body, gold)
    for x in (6, 11, 18, 24):
        lit_poly(c, [(x, 24), (x + 3, 24), (x + 3, 29), (x, 29)], gold)
    # head: heavy wedge dropping to the snout
    lit_poly(c, [(22, 11), (29, 14), (33, 21), (30, 25), (23, 25)], gold)
    lit_ellipse(c, 32, 21, 1.8, 2.2, ramp("#7a4a1c"))
    lit_poly(c, [(24, 11), (26, 6.5), (28.5, 12)], gold)
    c.set(27, 17, hexc("#2a1204"))
    # a tusk curling up out of the jaw
    lit_poly(c, [(27, 25), (30.5, 25), (32, 19), (31, 18), (29.5, 21)], ramp("#fff4d8"))
    # mane: tall dark-gold spikes along the spine, taller at the shoulder
    for k in range(7):
        x = 4 + k * 3.2
        hgt = 7 - abs(k - 4) * 0.9
        y = 12.5 + abs(k - 4) * 0.7
        lit_poly(c, [(x, y + 3), (x + 1.6, y - hgt + 3), (x + 3.4, y + 3)], mane)
    tube(c, [(4, 19), (1.5, 15), (2.5, 11), (5, 11)], 1.0, gold)
    for (x0, y0, x1, y1) in ((14, 16, 14, 23), (14, 18, 18, 16), (14, 21, 18, 19)):
        c.line(x0, y0, x1, y1, ramp("#8a5a14")[0])
    c.set(15, 17, gold[4])
    return fin(c)


def odins_mantle(spec):
    c = Canvas(38, 38)
    blue = ramp("#2e4aa8")
    gold = ramp("#e6b640")
    lining = ramp("#10183a")
    hat = ramp("#3e486a")
    # a cape swept to the wearer's right: narrow at the clasp, a long left panel, a lifted right edge
    left = [(14, 8), (24, 8), (22, 36), (2, 37), (3, 14)]
    lit_poly(c, left, blue)
    right = [(22, 9), (30, 13), (37, 26), (33, 33), (23, 34)]
    lit_poly(c, right, lining)
    for (x, y) in ((26, 16), (29, 22), (25, 25), (31, 28), (28, 31), (24, 20)):
        c.set(x, y, hexc("#bcd0ff"))
    # folds in the left panel, bowing with the hang
    for (x0, x1, t) in ((13, 9, 1), (17, 15, 1), (21, 21, 1)):
        c.line(x0, 12, x1, 36, blue[t])
    c.line(7, 15, 4, 36, blue[4])
    c.line(12, 12, 8, 36, blue[3])
    # ragged hem
    for x in range(2, 23, 4):
        c.poly([(x, 36), (x + 4, 36), (x + 2, 38)], blue[1])
    c.line(2, 35, 22, 35, gold[2])
    c.line(24, 14, 37, 26, gold[2])        # gold trim along the lifted edge
    c.line(24, 13, 37, 25, gold[3])
    # clasp: a wide-brimmed hat of gold at the throat, brim wider than the neck
    lit_poly(c, [(7, 9), (31, 9), (28, 11.4), (10, 11.4)], gold)
    lit_poly(c, [(13, 4), (25, 4), (26, 9), (12, 9)], hat)
    c.line(12, 8, 26, 8, gold[3])
    c.set(19, 6, gold[4])
    # raven pins
    rv = [hexc("#06060e"), hexc("#14142a"), hexc("#26264a"), hexc("#44447a"), hexc("#8a8ad8")]
    for (x, y, dx) in ((6, 14, -1), (29, 15, 1)):
        lit_cells(c, discs([(x, y, 2.4)]), rv)
        c.line(int(x) + dx, int(y) - 1, int(x) + 4 * dx, int(y) - 1, gold[3])
        c.set(int(x) + dx, int(y) - 2, hexc("#ffffff"))
        c.line(int(x) - dx, int(y) + 2, int(x) - 3 * dx, int(y) + 4, rv[2])
    return fin(c)


def fenrirs_fetter(spec):
    c = Canvas(34, 32)
    silk = ramp("#c8c8ee")
    tilt = math.radians(-32)
    ring = []
    for a in range(60, 421, 18):
        ex, ey = 11.5 * math.cos(math.radians(a)), 7.5 * math.sin(math.radians(a))
        ring.append((16 + ex * math.cos(tilt) - ey * math.sin(tilt), 14 + ex * math.sin(tilt) + ey * math.cos(tilt)))
    tube(c, ring, 1.3, silk)
    kx, ky = ring[0]
    lit_cells(c, discs([(kx - 2, ky + 0.5, 2.6), (kx + 2, ky + 0.5, 2.6), (kx, ky - 1.5, 2.4)]), silk)
    c.line(int(kx) - 3, int(ky) + 2, int(kx) + 3, int(ky) - 1, silk[1])
    c.line(int(kx) - 3, int(ky) - 1, int(kx) + 3, int(ky) + 2, silk[4])
    # two tails streaming away to the lower right in a wave
    tube(c, [(kx + 1, ky + 2), (kx + 6, ky + 6), (kx + 11, ky + 4), (kx + 15, ky + 7)], 1.2, silk)
    tube(c, [(kx - 1, ky + 3), (kx + 2, ky + 9), (kx + 8, ky + 11), (kx + 11, ky + 9)], 1.2, silk)
    for (x, y) in ((6, 11), (11, 5), (22, 8), (26, 18)):
        c.set(x, y, WHITE)
    spark(c, 4, 4, hexc("#b8f0ff"), WHITE, 2)
    spark(c, 29, 6, hexc("#f0c8ff"), WHITE, 2)
    spark(c, 16, 14, hexc("#d8e8ff"), WHITE, 1)
    return fin(c)


def sleipnirs_shoe(spec):
    c = Canvas(30, 32)
    iron = ramp("#8c96ac")
    # a horseshoe, open at the bottom (the lucky way up), branches ending in flat heels
    path = spline([(7, 26), (4.5, 17), (7, 8), (15, 4), (23, 8), (25.5, 17), (23, 26)], 10)
    tube(c, path, 3.4, iron)
    for (x, y) in ((10, 25), (9, 17), (11, 11), (15, 8.5), (19, 11), (21, 17), (20, 25)):
        c.set(x, y, iron[1])
    lit_poly(c, [(3, 25), (10, 25), (10, 29), (3, 29)], ramp("#5e6880"))
    lit_poly(c, [(20, 25), (27, 25), (27, 29), (20, 29)], ramp("#5e6880"))
    # eight rune dots, four a side, glowing
    glow = hexc("#7af0ff")
    pts = [(4, 22), (4, 16), (6, 10), (10, 6), (20, 6), (24, 10), (26, 16), (26, 22)]
    for (x, y) in pts:
        c.set(x, y, glow)
        c.set(x, y + 1, hexc("#2aa8d8"))
    return fin(c)


def acorn_of_ratatoskr(spec):
    c = Canvas(32, 34)
    nut = ramp("#c88a3a")
    cap = ramp("#7a5030")
    fur = ramp("#e0701c")
    # the squirrel's tail: a narrow S that sweeps up behind the nut and curls over, ringed, cream tip
    tail = spline([(17, 31), (24, 29.5), (28, 22), (27, 14), (23, 8), (18, 5.5)], 10)
    lit_cells(c, discs([(21, 15, 4.6)]), fur)
    tube(c, tail, lambda t: 4.9 - 2.4 * t ** 1.5, lambda t, tone: (ramp("#4a2a18")[tone] if int(t * 9) % 3 == 2 else fur[tone]))
    for (x, y) in ((31, 25), (31, 17), (29, 11), (25, 6)):
        c.poly([(x - 2, y + 2), (x + 2, y - 1), (x, y - 3)], fur[2])
    tube(c, [(18, 5), (15, 2.5), (12.5, 3.5)], 2.0, ramp("#f4e8c8"))
    # the nut
    lit_cells(c, discs([(12, 22, 7.4), (12, 18, 6.2)]), nut)
    c.poly([(12, 31), (14, 29), (10, 29)], nut[0])
    capcells = {(x, y) for (x, y) in discs([(12, 14.5, 8.4)]) if y <= 16}
    lit_cells(c, capcells, cap)
    for row, y in enumerate((12.5, 14.5)):
        for x in range(5 + (row % 2), 20, 3):
            c.set(x, int(y), cap[1])
            c.set(x + 1, int(y), cap[3])
    c.line(5, 16, 19, 16, cap[0])
    tube(c, [(12, 8), (12, 5), (14, 3)], 1.2, ramp("#5a3a1c"))
    c.set(8, 20, nut[4])
    c.set(9, 19, nut[4])
    c.set(9, 21, hexc("#ffe8a8"))
    return fin(c)


def muspelheim_core(spec):
    c = Canvas(36, 36)
    crust = [hexc("#0a0608"), hexc("#1c0e12"), hexc("#321a1e"), hexc("#50302c"), hexc("#7a5040")]
    lava = [hexc("#c8280c"), hexc("#ff6a14"), hexc("#ffb02c"), hexc("#fff0a0")]
    tilt = math.radians(-28)

    def orb(a):
        ex, ey = 16.5 * math.cos(a), 5.4 * math.sin(a)
        return 18 + ex * math.cos(tilt) - ey * math.sin(tilt), 18 + ex * math.sin(tilt) + ey * math.cos(tilt)
    degs = list(range(0, 360, 6))
    for a in degs:
        if math.sin(math.radians(a)) < 0:
            x, y = orb(math.radians(a))
            c.set(int(x), int(y), lava[0])
    lit_ellipse(c, 18, 18, 9.8, 9.8, crust)
    cr = [[(12, 12), (15, 15), (14, 19), (18, 22), (21, 27)], [(15, 15), (19, 13), (24, 14)], [(18, 22), (24, 20), (27, 23)], [(14, 19), (10, 21)]]
    for pl in cr:
        for a, b in zip(pl, pl[1:]):
            c.line(a[0], a[1], b[0], b[1], lava[1])
    for pl in cr[:2]:
        for a, b in zip(pl, pl[1:]):
            c.line(a[0], a[1], b[0], b[1], lava[2])
    for (x, y) in ((15, 15), (18, 22)):
        c.set(x, y, lava[3])
    c.set(14, 12, crust[4])
    c.set(13, 13, crust[4])
    for a in degs:
        if math.sin(math.radians(a)) >= 0:
            x, y = orb(math.radians(a))
            c.set(int(x), int(y), lava[0])
    for a, big in ((15, 1), (100, 1), (165, 1), (230, 0), (320, 0), (275, 0)):
        x, y = orb(math.radians(a))
        x, y = int(x), int(y)
        if math.sin(math.radians(a)) < 0 and (x - 18) ** 2 + (y - 18) ** 2 < 100:
            continue
        if big:
            c.rect(x - 1, y - 1, x, y, lava[2])
            c.set(x - 1, y - 1, lava[3])
            c.set(x + 1, y + 1, lava[1])
        else:
            c.set(x, y, lava[2])
    return fin(c)


def hels_gaze(spec):
    c = Canvas(32, 32)
    bone = ramp("#cfc8b4")
    # the socket: a thick ring of grey bone, irregular, with fang-points on the brow
    lit_cells(c, discs([(16, 16, 13.2)]), bone)
    lit_poly(c, [(11, 4), (14, -0.5), (17, 3)], bone)
    lit_poly(c, [(18, 3.5), (22, 0.5), (23, 6)], bone)
    lit_poly(c, [(10, 28), (13, 31.5), (15, 28)], bone)
    c.ellipse(16, 16, 10.4, 10.4, hexc("#120e16"))
    c.line(26, 8, 30, 4, bone[1])
    c.line(30, 4, 30, 8, bone[1])
    c.line(4, 22, 1, 26, bone[1])
    # the eyeball: left half pale and living, right half blackened
    lit_ellipse(c, 16, 16, 8.6, 8.6, ramp("#f0f6fa"))
    jag = {7: 0, 8: 1, 9: -1, 10: 0, 11: 1, 12: 0, 13: -1, 14: 0, 15: 1, 16: 0, 17: -1, 18: 1, 19: 0, 20: 1, 21: -1, 22: 0, 23: 1, 24: 0}
    for y in range(6, 27):
        for x in range(6, 27):
            if (x + 0.5 - 16) ** 2 + (y + 0.5 - 16) ** 2 <= 8.6 ** 2 and x >= 16 + jag.get(y, 0):
                c.set(x, y, hexc("#050306") if x > 19 else hexc("#150c10"))
    lit_ellipse(c, 13, 16, 3.6, 3.6, ramp("#5aa8d8"))
    c.disc(14, 16, 1.7, hexc("#05050a"))
    for (x, y) in ((18, 14), (19, 15), (18, 16), (19, 17), (20, 16)):
        c.set(x, y, hexc("#c8281c"))
    c.set(19, 16, hexc("#ff8a60"))
    c.set(11, 13, WHITE)
    c.set(12, 12, hexc("#d8f0ff"))
    return fin(c)


def nidhogg_heart(spec):
    c = Canvas(34, 36)
    heart = [hexc("#1a0610"), hexc("#3c0e24"), hexc("#6a1a3a"), hexc("#9c3052"), hexc("#d05a7a")]
    wood = ramp("#5a4026")
    green = [hexc("#1a6a2a"), hexc("#34c84a"), hexc("#7aff7a"), hexc("#d8ffd0")]
    # the heart: two lobes with a clear notch between, a long point
    cells = discs([(11.5, 14, 7.6), (22.5, 14, 7.6)])
    cells |= _mask([(4, 16), (30, 16), (17, 31)])
    for y in range(5, 11):                                  # the notch
        for x in range(16, 19):
            if y < 11 - (x == 17) * 1:
                cells.discard((x, y))
    lit_cells(c, cells, heart)
    # severed vessels at the top, curling roots
    tube(c, [(11, 8), (9, 3), (12, 0.5)], 1.7, wood)
    tube(c, [(23, 8), (25, 4), (29, 4), (30, 7)], 1.7, wood)
    # two root bands lash the heart crosswise, with a trailing tendril
    tube(c, [(4, 12), (11, 19), (22, 21), (30, 15)], 1.5, wood)
    tube(c, [(7, 20), (14, 25), (20, 26), (26, 22)], 1.4, wood)
    tube(c, [(30, 15), (33, 20), (31, 25)], 1.0, wood)
    # a root-knot at the centre
    lit_cells(c, discs([(17, 20.5, 2.4)]), wood)
    for (x, y) in ((8, 14), (14, 12), (21, 10), (26, 12), (11, 21), (23, 24)):
        c.set(x, y, green[1])
        c.set(x + 1, y + 1, green[0])
    c.set(14, 11, green[3])
    c.set(13, 10, heart[4])
    c.set(12, 10, heart[4])
    # ichor drips
    for (x, y, l) in ((17, 31, 3), (13, 27, 3), (22, 27, 2)):
        for k in range(l):
            c.set(x, y + k, green[1])
            c.set(x, y + k, green[1])
        c.set(x, y + l, green[2])
    c.set(17, 35, green[2])
    return fin(c)


ITEMS = {
    "mjolnir": mjolnir, "gungnir": gungnir, "gjallarhorn": gjallarhorn, "freyrs_bow": freyrs_bow, "draugr_blade": draugr_blade,
    "staff_of_storms": staff_of_storms, "laevateinn": laevateinn, "nidhogg_fang": nidhogg_fang, "valkyrie_spear": valkyrie_spear, "hels_grasp": hels_grasp,
    "raven_charm": raven_charm, "bifrost_boots": bifrost_boots, "tyrs_shield": tyrs_shield, "heimdalls_eye": heimdalls_eye, "freyrs_totem": freyrs_totem,
    "odins_mantle": odins_mantle, "fenrirs_fetter": fenrirs_fetter, "sleipnirs_shoe": sleipnirs_shoe, "acorn_of_ratatoskr": acorn_of_ratatoskr,
    "muspelheim_core": muspelheim_core, "hels_gaze": hels_gaze, "nidhogg_heart": nidhogg_heart,
}
