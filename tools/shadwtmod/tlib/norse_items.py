"""norse_items: weapons and accessories for the Asgard mod (see tlib/norse_reg.py for the registry contract). Round 2 style.

One style for the whole set: parts are cell sets drawn back to front, each shaded in THREE hard bands (light on its upper-left edge, shadow on its lower-right,
base between), one fixed dark 1 px outline, no sparkles, no semi-transparent pixels. Frames (`Fr`) give a local u/v axis for diagonal items.
Docs: docs/art-records/norse_items.md.
"""
import math
from .psprite import Canvas, hexc, CLEAR
from .art import ramp, _mask

INK = hexc("#120e1c")
WHITE = (255, 255, 255, 255)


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



def spline_dummy():
    pass


# ---- cell sets
def D(cx, cy, r):
    return {(x, y) for y in range(int(cy - r - 1), int(cy + r + 2)) for x in range(int(cx - r - 1), int(cx + r + 2)) if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r * r}


def E(cx, cy, rx, ry):
    return {(x, y) for y in range(int(cy - ry - 1), int(cy + ry + 2)) for x in range(int(cx - rx - 1), int(cx + rx + 2)) if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1}


def PG(pts):
    return _mask(pts)


def Q(f, u0, u1, v0, v1):
    return _mask(f.quad(u0, u1, v0, v1))


def PF(f, lst):
    return _mask(f.poly(lst))


def CAP(p0, p1, r0, r1=None):
    r1 = r0 if r1 is None else r1
    n = max(1, int(math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 0.5))
    out = set()
    for i in range(n + 1):
        t = i / n
        out |= D(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t, r0 + (r1 - r0) * t)
    return out


def SW(path, rad, step=0.5):
    """Sweep a disc along a path; rad is a number or fn(t). Returns {cell: t}."""
    pts = resample(path, step)
    out = {}
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        t = i / max(1, n - 1)
        r = rad(t) if callable(rad) else rad
        for cell in D(x, y, r):
            if cell not in out:
                out[cell] = t
    return out


def PLY(pts, r):
    out = set()
    for a, b in zip(pts, pts[1:]):
        out |= CAP(a, b, r)
    return out


# ---- painting: three hard bands
def paint(c, cells, rmp, tones=(1, 2, 3), sb=None):
    """Light band on the upper-left edge, shadow band on the lower-right, base between. tones = (shadow, base, light) indexes into rmp."""
    cells = set(cells)
    if sb is None:
        sb = 2 if len(cells) > 90 else 1
    lo, mid, hi = tones
    for (x, y) in cells:
        if (x - 1, y) not in cells or (x, y - 1) not in cells:
            col = rmp[hi]
        elif (x + 1, y) not in cells or (x, y + 1) not in cells or (sb > 1 and ((x + 2, y) not in cells or (x, y + 2) not in cells)):
            col = rmp[lo]
        else:
            col = rmp[mid]
        c.set(x, y, col)


def fill(c, cells, col):
    for (x, y) in cells:
        c.set(x, y, col)


def cut(c, cells):
    for (x, y) in cells:
        c.set(x, y, CLEAR)


def finish(c, col=INK):
    src = list(c.px)
    w, h = c.w, c.h
    for y in range(h):
        for x in range(w):
            if src[y * w + x][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and src[ny * w + nx][3] > 0:
                        c.px[y * w + x] = col
                        break
    return c


def seg(c, pts, col, r=0.5):
    fill(c, PLY(pts, r), col)




# ----------------------------------------------------------------------------------------------- weapons
def mjolnir(spec):
    c = Canvas(44, 44)
    f = Fr(6, 38, 45)
    steel, iron, lea, gold = ramp("#9aaac6"), ramp("#4a5470"), ramp("#8a5028"), ramp("#e2b040")
    paint(c, Q(f, -1, 23, -1.9, 1.9), lea)
    for u in (4, 9, 14, 19):
        f.line(c, u, -1.9, u, 1.9, lea[0])
    paint(c, D(*f.pt(-1, 0), 3.0), gold)
    paint(c, Q(f, 20, 23.5, -3, 3), gold)
    paint(c, Q(f, 21, 37, -12, 12), steel)
    for a, b in ((-12, -8.2), (8.2, 12)):
        paint(c, Q(f, 21, 37, a, b), iron)
    for a, b in ((-8.2, -6.4), (6.4, 8.2)):
        fill(c, Q(f, 21, 37, a, b), gold[3])
    glow, glow2 = hexc("#bff4ff"), hexc("#4ab4f0")
    fill(c, Q(f, 24, 34.5, -0.9, 0.9), glow)
    fill(c, PF(f, [(28.5, 0.9), (32.5, 4), (28.5, 5.8)]), glow2)
    # lightning off the striking face
    y0, y1 = hexc("#ffe85a"), hexc("#fff8b8")
    bolt = [(33, 12.5), (35.5, 9), (33.5, 7.5), (38, 3.5)]
    fill(c, PLY(bolt, 1.1), y0)
    fill(c, PLY(bolt[1:3], 0.5), y1)
    return finish(c)


def gungnir(spec):
    c = Canvas(52, 52)
    f = Fr(3, 49, 45)
    gold, blade, red = ramp("#e8b840"), ramp("#d6e6f6"), ramp("#c02838")
    paint(c, Q(f, 0, 41, -1.6, 1.6), gold)
    paint(c, D(*f.pt(-0.5, 0), 2.4), gold)
    for u in range(6, 34, 6):
        f.line(c, u, -1.6, u, 1.6, gold[0])
    paint(c, Q(f, 36, 41, -2.9, 2.9), gold)
    leaf = [(40, 0), (41.5, -4.6), (46, -6.6), (52, -5.8), (58, -3), (64, 0), (58, 3), (52, 5.8), (46, 6.6), (41.5, 4.6)]
    paint(c, PF(f, leaf), blade, tones=(1, 2, 4))
    f.line(c, 42, 0.8, 60, 0.4, blade[1])
    # tassel: gold knot, three red cords
    kx, ky = f.pt(35, 2.8)
    for (dx, ex) in ((-2, -4), (0, 0), (2, 3)):
        fill(c, CAP((kx + dx * 0.4, ky + 2), (kx + ex, ky + 9), 0.9), red[2])
        c.set(int(kx + ex), int(ky + 9), red[1])
    paint(c, D(kx, ky + 0.5, 2.0), gold)
    return finish(c)


def gjallarhorn(spec):
    c = Canvas(46, 40)
    ivory, gold = ramp("#efe0b0"), ramp("#e8b43a")
    path = spline([(4.5, 5.5), (7, 18), (13, 29), (23, 35), (33, 33), (40, 24), (42, 13)], 14)
    cells = SW(path, lambda t: 1.7 + 4.6 * t ** 1.35)
    paint(c, cells, ivory, tones=(1, 2, 4))
    for a, b in ((0.0, 0.07), (0.30, 0.37), (0.60, 0.66), (0.86, 0.93)):
        paint(c, {k for k, t in cells.items() if a <= t <= b}, gold)
    ex, ey = path[-1]
    paint(c, E(ex, ey - 0.5, 6.6, 3.4), gold)
    fill(c, E(ex, ey - 0.3, 4.8, 2.1), hexc("#2a1810"))
    fill(c, E(ex + 0.6, ey - 0.2, 2.6, 1.1), hexc("#120a06"))
    return finish(c)


def freyrs_bow(spec):
    c = Canvas(28, 54)
    wood, bone, fur = ramp("#6fb4d0"), ramp("#f4f6f8"), ramp("#e4e8f0")
    top = [(8, 2), (11, 6), (16, 13), (19, 20), (20.5, 27)]
    bot = [(x, 54 - y) for x, y in top][::-1]
    path = spline(top + bot[1:], 10)
    for y in range(3, 51):
        c.set(7, y, hexc("#e6eef4"))
    paint(c, SW(path, lambda t: 1.6 + 0.9 * math.sin(math.pi * t) ** 0.6), wood)
    for (x, y) in ((8, 2.5), (8, 51.5)):
        paint(c, D(x, y, 2.2), bone)
    fill(c, E(10.5, 9, 0.6, 1.2), wood[0])
    fill(c, E(10.5, 45, 0.6, 1.2), wood[0])
    paint(c, E(21, 27, 3.8, 5.6), fur, tones=(1, 2, 4))
    fill(c, PLY([(19, 24), (23, 26)], 0.5), fur[1])
    fill(c, PLY([(19, 29), (23, 31)], 0.5), fur[1])
    return finish(c)


def draugr_blade(spec):
    c = Canvas(46, 44)
    f = Fr(5, 38, 45)
    iron, rust, bone, dark = ramp("#7a8482"), ramp("#b0602c"), ramp("#eee4c4"), ramp("#3e4448")
    blade = [(11, -5), (33, -5), (36.5, -2.4), (34.2, -0.6), (38.8, 1.6), (36.6, 3.6), (39.4, 6.2), (30, 6.6), (11, 6)]
    cells = PF(f, blade)
    paint(c, cells, iron, tones=(1, 2, 4))
    paint(c, Q(f, 11, 40, 2.6, 7) & cells, rust, tones=(0, 2, 3), sb=1)
    paint(c, Q(f, 14, 17, -5, 3) & cells, rust, tones=(0, 2, 3), sb=1)
    f.line(c, 19, -2.2, 32, -2.2, iron[1])
    for u in (17.5, 24, 30.5):
        cut(c, D(*f.pt(u, 6.9), 1.7))
    paint(c, PF(f, [(9, -6), (11.6, -6), (11.6, 6.8), (9, 6.8)]), dark)
    paint(c, Q(f, 0, 9, -2.2, 2.2), bone)
    for u in (2, 4.5, 7):
        f.line(c, u, -2.2, u + 0.5, 2.2, bone[1])
    paint(c, D(*f.pt(-1.5, 0), 3.0), bone)
    return finish(c)


def staff_of_storms(spec):
    c = Canvas(44, 54)
    wood, cloud, gem = ramp("#7a5638"), ramp("#8794bc"), ramp("#2aa8f0")
    bolt, bolt2 = hexc("#ffe85a"), hexc("#fff8c0")
    path = spline([(8, 52), (11, 44), (11, 36), (16, 29), (19, 23), (22, 19)], 10)
    paint(c, SW(path, lambda t: 1.8 + 0.5 * t), wood)
    for (x, y) in ((11, 40), (15, 30)):
        paint(c, D(x + 1.2, y, 2.2), wood)
    # claw cradling the gem under the cloud
    paint(c, PLY([(21, 22), (14, 17), (14, 12)], 1.2) | PLY([(23, 22), (30, 17), (30, 12)], 1.2), wood)
    puffs = D(12, 9, 5.4) | D(20, 6, 6.4) | D(28, 8, 5.6) | D(33, 11.5, 3.8) | D(8, 12, 3.6) | E(21, 11.5, 13, 4.2)
    paint(c, puffs, cloud, tones=(1, 2, 4))
    for (x, y) in puffs:
        if (x, y + 2) not in puffs and y > 11:
            c.set(x, y, cloud[0])
    z = [(25, 3), (21, 8), (26, 9.5), (22, 14)]
    fill(c, PLY(z, 1.1), bolt)
    fill(c, PLY(z[:2], 0.4), bolt2)
    paint(c, PG([(22, 14.5), (26.5, 19), (22, 26), (17.5, 19)]), gem, tones=(1, 2, 4))
    c.set(20, 18, WHITE)
    return finish(c)


def laevateinn(spec):
    c = Canvas(52, 52)
    f = Fr(7, 45, 45)
    ironr = [hexc("#14080c"), hexc("#2c1018"), hexc("#4a1a24"), hexc("#7a2c30")]
    ironr = ironr + [ironr[3]]
    hot, fl = ramp("#e8501a"), [hexc("#e03a14"), hexc("#ff8a24"), hexc("#ffd860")]
    pl, pr = [], []
    for i in range(0, 42):
        u = 11 + i
        w = 3.2 + 1.5 * math.sin(i * 0.5) - max(0, i - 33) * 0.38
        pl.append((u, -w))
        pr.append((u, w))
    pl.append((54, 0))
    blade = PF(f, pl + pr[::-1])
    paint(c, blade, ironr, tones=(1, 2, 3))
    for (x, y) in blade:
        u = (x + 0.5 - f.ox) * f.d[0] + (y + 0.5 - f.oy) * f.d[1]
        v = (x + 0.5 - f.ox) * f.n[0] + (y + 0.5 - f.oy) * f.n[1]
        if int((u + v * 0.9) // 4) % 2 == 0 and abs(v) < 4.2 and u < 49:
            c.set(x, y, hot[3] if v < -1.5 else hot[2])
    paint(c, PF(f, [(8, -8.5), (12.5, -3.5), (12.5, 3.5), (8, 8.5), (9.5, 0)]), ramp("#6a5470"))
    paint(c, Q(f, 0, 8, -1.8, 1.8), ramp("#8a2020"))
    for u in (2, 4.5):
        f.line(c, u, -1.8, u + 1, 1.8, hexc("#2a0808"))
    paint(c, D(*f.pt(-1.5, 0), 3.0), hot)
    # three short flames riding the upper edge only
    for (u, h, w, ln) in ((24, 8, 5, -3), (33, 9, 6, -3), (41, 6, 4, -3)):
        x, y = f.pt(u, -4.2)
        flame(c, x, y + 1, h, w, ln, fl)
    return finish(c)


def nidhogg_fang(spec):
    c = Canvas(44, 46)
    fangr = [hexc("#050c0b"), hexc("#10241f"), hexc("#1e4a3e"), hexc("#3ab088"), hexc("#b0ffd8")]
    wood, green = ramp("#7a4c2c"), hexc("#5aff6a")
    path = spline([(12, 33), (13, 24), (18, 15), (27, 9), (36, 8), (41, 12)], 10)
    paint(c, SW(path, lambda t: 4.6 * (1 - t) ** 0.8 + 0.6), fangr)
    for (x, y) in ((14, 27), (15.5, 22.5), (19, 17.5)):
        c.set(int(x), int(y), green)
    paint(c, PG([(8, 33), (16, 33), (15.5, 43), (9, 43)]), wood)
    for y in (36, 39, 42):
        c.line(8, y, 16, y - 2, wood[0])
    paint(c, PLY([(7, 32), (4, 28), (6, 24)], 1.5) | PLY([(17, 32), (21, 31), (21, 27)], 1.5), wood)
    paint(c, PLY([(12, 43), (10, 45), (6, 44), (5, 41)], 1.2), wood)
    fill(c, CAP((40.5, 13), (40.5, 18), 0.9), green)
    return finish(c)


def valkyrie_spear(spec):
    c = Canvas(52, 56)
    f = Fr(12, 52, 64)
    gold, white, blade = ramp("#f0d070"), ramp("#e8eefa"), ramp("#fff0c0")
    paint(c, Q(f, 0, 38, -1.7, 1.7), gold)
    paint(c, D(*f.pt(0, 0), 2.4), gold)
    # three broad feathers a side, swept back and outward, each lit on its own so the gaps stay open
    for sgn in (1, -1):
        for k, (ue, ve) in enumerate(((13, 15), (21, 17), (30, 15.5))):
            B = f.pt(33.5, sgn * 1.6)
            T = f.pt(ue, sgn * ve)
            M = f.pt((33.5 + ue) / 2 + 3, sgn * (ve * 0.55 + 1.5))
            cells = SW(spline([B, M, T], 8), lambda t: 0.8 + 2.6 * math.sin(math.pi * min(1, t * 0.95 + 0.05)) ** 0.8)
            paint(c, cells, white, tones=(0, 2, 4), sb=1)
    paint(c, Q(f, 31, 37.5, -2.9, 2.9), gold)
    kite = [(37.5, 0), (40, -4.2), (46, -5.8), (54, 0), (46, 5.8), (40, 4.2)]
    paint(c, PF(f, kite), blade, tones=(1, 2, 4))
    f.line(c, 40, 0, 52, 0, gold[3])
    return finish(c)


def hels_grasp(spec):
    c = Canvas(46, 58)
    bone, flesh = ramp("#e8ecee"), ramp("#d8a090")
    wisp = [hexc("#1a4ad8"), hexc("#2a8aff"), hexc("#7ad4ff")]
    paint(c, CAP((21, 55), (23, 33), 2.3) | D(22, 51, 3.2) | D(22.4, 44, 3.2) | D(22.8, 38, 3.2) | D(21, 55, 3.2), bone)
    back = [((26, 31), (32, 26), (35, 19), (31, 14)), ((24, 30), (28, 22), (29, 14), (25, 10))]
    for pts in back:
        paint(c, PLY(pts, 1.6) | D(*pts[1], 2.1) | D(*pts[2], 2.1), bone)
    flame(c, 22, 26, 22, 9, 1.5, wisp)
    flame(c, 17, 21, 10, 4.5, -3, wisp[:2])
    flame(c, 28, 22, 10, 4.5, 3, wisp[:2])
    paint(c, E(22, 31, 6.4, 3.8), flesh)
    for pts in (((17, 30), (11, 25), (9, 18), (13, 13)), ((19, 29), (16, 21), (17, 14), (21, 11))):
        paint(c, PLY(pts, 1.7) | D(*pts[1], 2.2) | D(*pts[2], 2.2), flesh)
    paint(c, PLY([(17, 33), (11, 34), (8, 30)], 1.5), flesh)
    return finish(c)


ITEMS = {"mjolnir": mjolnir, "gungnir": gungnir, "gjallarhorn": gjallarhorn, "freyrs_bow": freyrs_bow, "draugr_blade": draugr_blade,
         "staff_of_storms": staff_of_storms, "laevateinn": laevateinn, "nidhogg_fang": nidhogg_fang, "valkyrie_spear": valkyrie_spear, "hels_grasp": hels_grasp}
