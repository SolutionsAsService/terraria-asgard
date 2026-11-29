"""norse_bosses: the four Asgard bosses drawn as Terraria-scale colossi (gdada Colossus run, 2026-11-29).

fenrir   150x112  ground walker, 4 legs on a real trot cycle, broken chains, Tyr's sword in the jaw
nidhogg  160x110  hovering S-wyrm of ring segments, bat wings on the shoulder, roots in the coils
surtr    100x140  basalt fire giant, magma seams, flame mane and beard, a two-handed flaming sword
hel      100x130  hovering queen, half living woman and half corpse, bone crown, robe into mist

Every boss is built from primitives (cells = sets of pixels) painted back to front with one light from the upper left.
The width and height passed in by the generator are ignored: each boss draws at its own size (see SIZES).
Faces RIGHT. 4 frames each (trot / wing beat / flame flicker / drift).
"""
import math
from .art import ramp, lit_cells, _mask, LIGHT
from .psprite import Canvas, hexc

SIZES = {"fenrir": (160, 112), "nidhogg": (160, 110), "surtr": (100, 140), "hel": (100, 130)}

DEEP = {}      # tone -> the darkest tone of its ramp: the colour of the outline and of the seam where a part overlaps another


def R(hexstr, four=False):
    """Five tones, or four when four=True (the top tone folds into the one below): keeps a boss under about 32 colours."""
    r = ramp(hexstr)
    if four:
        r = [r[0], r[1], r[2], r[3], r[3]]
    for t in r:
        DEEP[t] = r[0]
    return r


# ------------------------------------------------------------------ cell shapes
def disc(cx, cy, r):
    return {(x, y) for y in range(int(cy - r - 1), int(cy + r + 2)) for x in range(int(cx - r - 1), int(cx + r + 2)) if (x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= r * r}


def ell(cx, cy, rx, ry):
    return {(x, y) for y in range(int(cy - ry - 1), int(cy + ry + 2)) for x in range(int(cx - rx - 1), int(cx + rx + 2))
            if ((x + .5 - cx) / max(rx, .5)) ** 2 + ((y + .5 - cy) / max(ry, .5)) ** 2 <= 1}


def poly(pts):
    return _mask(pts)


def cap(p0, p1, r0, r1):
    """A tapering limb between two points."""
    (x0, y0), (x1, y1) = p0, p1
    n = max(2, int(math.hypot(x1 - x0, y1 - y0) * 1.2))
    out = set()
    for i in range(n + 1):
        t = i / n
        out |= disc(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r0 + (r1 - r0) * t)
    return out


def path_cells(pts, r0, r1):
    out = set()
    n = len(pts) - 1
    for i in range(n):
        a, b = pts[i], pts[i + 1]
        out |= cap(a, b, r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n)
    return out


def spline(pts, per=8):
    """Catmull-Rom through pts."""
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(per):
            t = k / per
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


# ------------------------------------------------------------------ painting
def paint(c, cells, r, bias=0.0, flat=False, sep=False, light=LIGHT):
    """Lit paint of one mass; sep=True draws a dark seam on the pixels it overlaps along its edge (an inner outline)."""
    cells = {p for p in cells if 0 <= p[0] < c.w and 0 <= p[1] < c.h}
    if sep:
        for (x, y) in cells:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + dx, y + dy)
                if q not in cells and c.get(*q)[3] > 0:
                    c.set(q[0], q[1], DEEP.get(c.get(*q), r[0]))
    lit_cells(c, cells, r, light, bias, flat)
    return cells


def fill(c, cells, col):
    for (x, y) in cells:
        c.set(x, y, col)


def outline(c):
    """A one pixel outline whose colour is the deepest tone of the ramp it touches: no new colours."""
    src = list(c.px)
    for y in range(c.h):
        for x in range(c.w):
            if src[y * c.w + x][3] == 0:
                best = None
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < c.w and 0 <= ny < c.h and src[ny * c.w + nx][3] > 0:
                        n = src[ny * c.w + nx]
                        if best is None or sum(n[:3]) < sum(best[:3]):
                            best = n
                if best is not None:
                    c.px[y * c.w + x] = DEEP.get(best, best)


def ik(h, f, l1, l2, bend):
    dx, dy = f[0] - h[0], f[1] - h[1]
    d0 = math.hypot(dx, dy) or 1e-6
    d = max(abs(l1 - l2) + .01, min(d0, l1 + l2 - .01))
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    hh = math.sqrt(max(0.0, l1 * l1 - a * a))
    ux, uy = dx / d0, dy / d0
    mx, my = h[0] + ux * a, h[1] + uy * a
    return (mx - uy * hh * bend, my + ux * hh * bend), (h[0] + ux * d, h[1] + uy * d)


def gait(t, off, A, H):
    """Foot offset (dx, lift) for a 4-frame trot: stance slides back, swing lifts forward."""
    u = (t + off) % 1.0
    if u < 0.5:
        return A * (1 - 4 * u), 0.0
    s = (u - 0.5) * 2
    return -A + 2 * A * s, H * math.sin(math.pi * s)


# ================================================================== FENRIR
FUR, FUR_L, STEEL = R("#4d5266", True), R("#8590a8", True), R("#b4c4d6", True)
IRON = FUR_L
GOLDH, BONE, MAW, EYEF, FOAM, SCAR = R("#d4a032", True), R("#eee6cf"), R("#8a1c28", True), R("#ffa81c"), R("#d4f2fa"), (214, 150, 150, 255)
GRIP = GOLDH


def _chain(c, pts, col=IRON):
    """Links of alternating orientation every 2 px (L5), the last one open."""
    for i, (x, y) in enumerate(pts):
        if i % 2 == 0:
            paint(c, ell(x, y, 2.4, 1.7), col)
        else:
            paint(c, ell(x, y, 1.5, 2.4), col, bias=-0.12)
    if pts:
        x, y = pts[-1]
        c.set(x + 2, y + 2, col[1]); c.set(x + 3, y + 3, col[3])


def fenrir(frame, w=0, h=0):
    W_, H_ = SIZES["fenrir"]
    c = Canvas(W_, H_)
    t = (frame % 4) / 4.0
    G = 108
    bob = round(1.5 * abs(math.sin(2 * math.pi * t * 2 + 0.6)))
    B = bob

    def leg(hx, hy, off, front, near, A=12, H=10):
        dx, lift = gait(t, off, A, H)
        foot = (hx + dx + (5 if front else -3), G - 3 - lift)
        hip = (hx, hy + B)
        knee, foot = ik(hip, foot, 27 if front else 26, 28 if front else 29, -1 if front else 1)
        b = 0.0 if near else -0.32
        cells = cap(hip, knee, 9 if front else 12, 6) | cap(knee, foot, 6, 4) | ell(foot[0] + 4, foot[1] + 1, 7.5, 3.4)
        paint(c, cells, FUR, bias=b, sep=near)
        if near and not front:
            ax, ay = (knee[0] * .3 + foot[0] * .7, knee[1] * .3 + foot[1] * .7)
            paint(c, cap((ax - 2.5, ay - .5), (ax + 2.5, ay + .5), 2.4, 2.4), IRON, sep=True)
            return (ax, ay + 2), foot
        return None, foot
    leg(98, 52, 0.5, True, False)
    leg(34, 52, 0.0, False, False)
    sw = math.sin(2 * math.pi * t) * 2.5
    paint(c, path_cells(spline([(24, 38 + B), (13, 34 + B + sw * .5), (5, 26 + B + sw), (2, 15 + B + sw)], 4), 6.0, 3.0), FUR, bias=-0.1)
    body = ell(58, 50 + B, 38, 17) | ell(88, 50 + B, 19, 21) | ell(34, 50 + B, 16, 17)
    neck = cap((90, 40 + B), (112, 40 + B), 14, 10)
    paint(c, body | neck, FUR)
    paint(c, ell(92, 62 + B, 12, 10) | ell(74, 63 + B, 20, 6), FUR_L, bias=-0.05)
    # hackles: bristles of uneven height in clumps, leaning back, following the back line
    top = {}
    for (x, y) in body | neck:
        if x not in top or y < top[x]:
            top[x] = y
    hs = [7, 11, 6, 13, 8, 5, 12, 9, 14, 7, 10, 6, 12, 8, 11, 5, 9, 13, 7]
    for i, x in enumerate(range(24, 112, 4)):
        if x not in top:
            continue
        y0 = top[x] + 4
        hh = hs[i % len(hs)] + (3 if 60 < x < 106 else 0)
        paint(c, poly([(x - 3, y0), (x - 4 - hh * .35, y0 - hh), (x + 2, y0)]), FUR_L, bias=-0.1 if i % 2 else 0.1, flat=True)
    ch_anchor = leg(34, 52, 0.5, False, True)[0]
    leg(98, 52, 0.0, True, True)
    # ears
    paint(c, poly([(100, 30 + B), (103, 13 + B), (111, 28 + B)]), FUR, bias=-0.3)
    paint(c, poly([(107, 30 + B), (114, 10 + B), (121, 30 + B)]), FUR, sep=True)
    c.set(114, 14 + B, (0, 0, 0, 0))
    # head (drawn small, then scaled about the skull so the head is massive)
    def Q(pts):
        return [(118 + (x - 118) * 1.3, 42 + (y - 42) * 1.3 + B) for x, y in pts]
    def QC(p):
        return Q([p])[0]
    paint(c, ell(118, 42 + B, 17, 15), FUR, sep=True)
    paint(c, poly(Q([(122, 33), (146, 40), (150, 44), (148, 49), (124, 52)])), FUR, sep=True)
    paint(c, poly(Q([(120, 54), (144, 62), (147, 66), (140, 70), (122, 66)])), FUR, bias=-0.25, sep=True)
    fill(c, poly(Q([(126, 50), (148, 49), (145, 61), (126, 57)])), MAW[1])
    fill(c, ell(QC((137, 58))[0], QC((137, 58))[1], 8, 2.4), MAW[3])
    for x, ln in ((131, 7), (137, 8), (143, 7)):
        paint(c, poly(Q([(x - 2, 50), (x + 2, 50), (x, 50 + ln)])), BONE, flat=True)
    for x, ln in ((133, 5), (139, 6), (145, 5)):
        paint(c, poly(Q([(x - 2, 61), (x + 2, 61), (x + 1, 61 - ln)])), BONE, flat=True)
    for (x0, y0, x1, y1) in ((138, 34, 145, 44), (134, 33, 139, 40), (125, 31, 129, 38)):
        (a0, b0), (a1, b1) = QC((x0, y0)), QC((x1, y1))
        c.line(a0, b0, a1, b1, SCAR)
    paint(c, poly(Q([(119, 35), (131, 37), (127, 41), (120, 40)])), EYEF, flat=True)
    e = QC((124, 38)); c.set(e[0], e[1], EYEF[4]); c.set(e[0] + 1, e[1], EYEF[4])
    (a0, b0), (a1, b1) = QC((117, 33)), QC((131, 35))
    c.line(a0, b0, a1, b1, FUR[0]); c.line(a0, b0 + 1, a1, b1 + 1, FUR[0])
    # Tyr's sword, wedged through the upper jaw: broad blade, tip out of the snout
    bx0, by0 = QC((136, 52)); tx, ty = QC((142, 6))
    paint(c, poly([(bx0 - 4, by0), (bx0 + 3, by0), (tx + 1, ty), (tx - 1, ty - 2)]), STEEL, sep=True)
    c.line(tx - 1, ty + 4, bx0, by0 - 4, STEEL[4]); c.line(bx0 - 1, by0 - 3, bx0 - 1, by0, STEEL[1])
    paint(c, cap((bx0, by0), (bx0 - 4, by0 + 18), 2.2, 2.2), GRIP, sep=True)
    paint(c, cap((bx0 - 10, by0), (bx0 + 10, by0 - 1), 2.0, 2.0), GOLDH, sep=True)
    for (x, y, rr) in ((144, 70, 1.8), (139, 75, 1.5), (131, 73, 1.3)):
        p = QC((x, y)); paint(c, disc(p[0] + 4, p[1] + 3 + (frame % 2), rr), FOAM, flat=True)
    for k in range(3):
        p = QC((148, 51)); paint(c, disc(p[0] + 2 + k * .5, p[1] + k * 4, 1.0), FOAM, flat=True)
    # collar and chains
    collar = cap((100, 28 + B), (101, 52 + B), 2.4, 2.4) & neck
    paint(c, collar | cap((100, 50 + B), (102, 54 + B), 2.4, 2.4), IRON, sep=True)
    sg = math.sin(2 * math.pi * t) * 2
    pts = [(103 + sg * .3 * i / 2 + (3 if i > 7 else 0), 54 + B + i * 3.6) for i in range(13)]
    _chain(c, [(round(x), round(y)) for x, y in pts])
    if ch_anchor:
        ax, ay = ch_anchor
        tr = [(ax - 2 - i * 3.4, min(G - 1, ay + 3 + i * 2.2 + math.sin(i + t * 6) * 1.2)) for i in range(7)]
        _chain(c, [(round(x), round(y)) for x, y in tr])
    outline(c)
    return c


# ================================================================== NIDHOGG
WYRM, BELLY, MEMB = R("#2c4a3a", True), R("#9a9a58", True), R("#6a2e4a", True)
BONE_H, ROOT, WOODP, EYER, MAW2 = BONE, R("#6e4c2c", True), R("#d6bf86", True), R("#ff3a1c"), MAW


def _rot(pts, ang, o):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(o[0] + x * ca - y * sa, o[1] + x * sa + y * ca) for x, y in pts]


def _rot(pts, ang, o):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(o[0] + x * ca - y * sa, o[1] + x * sa + y * ca) for x, y in pts]


def _rot(pts, ang, o):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(o[0] + x * ca - y * sa, o[1] + x * sa + y * ca) for x, y in pts]


def _rot(pts, ang, o):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(o[0] + x * ca - y * sa, o[1] + x * sa + y * ca) for x, y in pts]


def nidhogg(frame, w=0, h=0):
    W_, H_ = SIZES["nidhogg"]
    c = Canvas(W_, H_)
    f = frame % 4
    ph = 2 * math.pi * f / 4
    base = [(118, 42), (104, 46), (88, 46), (70, 52), (52, 62), (42, 76), (48, 90), (66, 97), (88, 94), (106, 96), (122, 102), (134, 96)]
    pts = [(x, y + (2.0 if i > 1 else 0.8) * math.sin(ph - i * 0.6) + 1.5 * math.sin(ph + math.pi)) for i, (x, y) in enumerate(base)]
    sp = spline(pts, 7)
    # arc-length resample
    acc = [0.0]
    for i in range(1, len(sp)):
        acc.append(acc[-1] + math.hypot(sp[i][0] - sp[i - 1][0], sp[i][1] - sp[i - 1][1]))
    L = acc[-1]

    def at(s):
        s = max(0, min(L, s))
        for i in range(1, len(sp)):
            if acc[i] >= s:
                k = (s - acc[i - 1]) / max(1e-6, acc[i] - acc[i - 1])
                p = (sp[i - 1][0] + (sp[i][0] - sp[i - 1][0]) * k, sp[i - 1][1] + (sp[i][1] - sp[i - 1][1]) * k)
                tx, ty = sp[i][0] - sp[i - 1][0], sp[i][1] - sp[i - 1][1]
                n = math.hypot(tx, ty) or 1
                return p, (tx / n, ty / n)
        return sp[-1], (-1, 0)

    def rad(u):
        return 7.5 + 4.5 * math.sin(min(1, u / 0.3) * math.pi / 2) * (1 - max(0, (u - 0.35)) * 1.25) if u < 0.9 else 2
    shoulder, _ = at(L * 0.12)
    # ---- far wing (behind everything)
    def wing(S, phi, L1, tips, memb, bonec, far=False):
        phr = math.radians(phi)
        Wr = (S[0] + L1 * math.cos(phr), S[1] - L1 * math.sin(phr))
        tp = []
        for k, ln in enumerate(tips):
            psi = math.radians(phi + 72 + 22 * k)
            tp.append((Wr[0] + ln * math.cos(psi), Wr[1] - ln * math.sin(psi)))
        rear = (S[0] - 14, S[1] + 12)
        outline_pts = [S, Wr, tp[0]]
        for k in range(1, len(tp)):
            a, b = tp[k - 1], tp[k]
            mid = ((a[0] + b[0]) / 2 * 0.72 + Wr[0] * 0.28, (a[1] + b[1]) / 2 * 0.72 + Wr[1] * 0.28)
            outline_pts += [mid, b]
        a = tp[-1]
        outline_pts += [((a[0] + rear[0]) / 2 * .8 + Wr[0] * .1 + S[0] * .1, (a[1] + rear[1]) / 2 * .8 + Wr[1] * .1 + S[1] * .1), rear]
        paint(c, poly(outline_pts), memb, bias=-0.1 if not far else -0.35)
        for t_ in tp:
            paint(c, cap(Wr, t_, 1.5, 0.7), bonec, bias=-0.3 if far else 0.0)
        paint(c, cap(S, Wr, 2.6, 1.8), bonec, bias=-0.3 if far else 0.0)
        paint(c, poly([(Wr[0] - 2, Wr[1]), (Wr[0] + 1, Wr[1] - 6), (Wr[0] + 3, Wr[1] + 1)]), bonec, flat=True)
    phi = [95, 115, 135, 115][f]
    wing((shoulder[0] - 4, shoulder[1] - 2), phi + 14, 28, [26, 40, 40, 30], MEMB, WYRM, far=True)
    # ---- roots hanging behind the coils
    def root(p0, p1, p2, w0, sway):
        pts = spline([p0, (p1[0] + sway, p1[1]), (p2[0] + sway * 1.5, p2[1])], 6)
        paint(c, path_cells(pts, w0, 0.8), ROOT)
        for i in range(3, len(pts) - 2, 5):
            x, y = pts[i]
            d = 1 if (i // 5) % 2 else -1
            c.line(x, y, x + d * 5, y + 4, ROOT[2]); c.set(x + d * 5, y + 4, ROOT[3])
        x, y = pts[-1]
        paint(c, disc(x, y, 1.6), WOODP, flat=True)
    sw = math.sin(ph) * 1.2
    root((96, 52), (101, 72), (92, 94), 2.8, sw)
    root((74, 54), (70, 70), (78, 82), 2.4, -sw)
    root((60, 98), (54, 104), (46, 108), 2.2, sw)
    # ---- body: rings from the tail to the head
    n = int(L / 3.2)
    for i in range(n, -1, -1):
        s = L * i / n
        u = s / L
        p, (tx, ty) = at(s)
        r = 9 + 12 * u if u < 0.25 else 12 * (1 - (u - 0.25) / 0.75) + 2 * (u - 0.25) / 0.75
        bx, by = ty, -tx
        paint(c, disc(p[0], p[1], r), WYRM, bias=0.0)
        if i % 3 == 0 and r > 3.5 and u > 0.06:                       # dorsal spike on the back
            q = (p[0] - bx * r, p[1] - by * r)
            paint(c, poly([(q[0] - tx * 3 + bx * 1, q[1] - ty * 3 + by * 1), (q[0] + bx * -6 - tx * 1.5, q[1] + by * -6 - ty * 1.5), (q[0] + tx * 3 + bx * 1, q[1] + ty * 3 + by * 1)]), WYRM, bias=-0.1, flat=True)
        if u > 0.06 and r > 3:                                        # belly plate, the lighter ring on the underside
            paint(c, disc(p[0] + bx * r * 0.62, p[1] + by * r * 0.62, max(1.5, r * 0.38)), BELLY, bias=0.0 if i % 2 else -0.15)
    # ---- near wing over the back
    wing(shoulder, phi, 34, [34, 52, 52, 40], MEMB, WYRM)
    # ---- the head
    hp, (tx, ty) = at(0)
    ang = -0.06 + 0.05 * math.sin(ph)
    O = (hp[0] + 3, hp[1] + 1)
    jaw = 4 + 3 * (0.5 + 0.5 * math.sin(ph + 1))
    P = lambda pp: _rot(pp, ang, O)
    horn = spline([(-1, -8), (-8, -13), (-15, -23), (-14, -33)], 4)
    paint(c, path_cells(_rot(horn, ang, O), 3.4, 0.8), BONE_H)
    horn2 = spline([(3, -9), (-3, -16), (-8, -26)], 4)
    paint(c, path_cells(_rot(horn2, ang, O), 2.4, 0.8), BONE_H, bias=-0.3)
    paint(c, poly(P([(3, 6), (26, 8 + jaw), (32, 11 + jaw), (28, 14 + jaw), (8, 14)])), WYRM, bias=-0.2, sep=True)            # lower jaw
    fill(c, poly(P([(8, 3), (30, 3), (27, 9 + jaw), (9, 8)])), MAW2[1])
    paint(c, ell(O[0], O[1], 13, 10.5), WYRM, sep=True)
    paint(c, poly(P([(4, -8), (28, -4), (33, -1), (30, 3), (8, 4)])), WYRM, sep=True)                                              # snout
    for x, ln in ((14, 6), (21, 8), (27, 6)):
        paint(c, poly(P([(x - 2, 3), (x + 2, 3), (x + .5, 3 + ln)])), BONE_H, flat=True)
    for x, ln in ((17, 5), (25, 6)):
        q = P([(x, 9 + jaw), (x + 2, 9 + jaw - ln), (x + 4, 9 + jaw)])
        paint(c, poly(q), BONE_H, flat=True)
    for k in range(3):                                                                                                              # brow and jaw spikes
        paint(c, poly(P([(-6 + k * 6, -8), (-4 + k * 6 - 3, -13 - k % 2), (-1 + k * 6, -8)])), WYRM, bias=0.0, flat=True)
    e = P([(8, -3)])[0]
    paint(c, ell(e[0] + 1, e[1], 4.5, 3.2), EYER, flat=True)
    c.set(e[0], e[1], EYER[4]); c.set(e[0] + 1, e[1], EYER[4])
    c.line(e[0] - 5, e[1] - 4, e[0] + 6, e[1] - 2, WYRM[0])
    # gnawed root in the jaws
    r0 = P([(20, 7 + jaw / 2)])[0]
    rp = spline([r0, (r0[0] + 3, r0[1] + 10), (r0[0] - 2, r0[1] + 19 + math.sin(ph) * 1.5)], 5)
    paint(c, path_cells(rp, 2.2, 1.4), ROOT, sep=True)
    paint(c, disc(rp[-1][0], rp[-1][1], 1.8), WOODP, flat=True)
    outline(c)
    return c


# ================================================================== SURTR
BAS, BAS_L, MAGMA = R("#4e4a58", True), R("#7a7388", True), R("#ff7418")


def _tongue(c, base, tip, wd, r, bias=0.0):
    (bx, by), (tx, ty) = base, tip
    n = math.hypot(tx - bx, ty - by) or 1
    px, py = -(ty - by) / n * wd, (tx - bx) / n * wd
    mid = ((bx + tx) / 2 + (tx - bx) * .0 + px * .25, (by + ty) / 2 + py * .25)
    return paint(c, poly([(bx - px, by - py), (mid[0] - px * .7, mid[1] - py * .7), (tx, ty), (mid[0] + px * .7, mid[1] + py * .7), (bx + px, by + py)]), r, bias=bias, flat=True)


def _tongue(c, base, tip, wd, r, bias=0.0):
    (bx, by), (tx, ty) = base, tip
    n = math.hypot(tx - bx, ty - by) or 1
    px, py = -(ty - by) / n * wd, (tx - bx) / n * wd
    mid = ((bx + tx) / 2 + (tx - bx) * .0 + px * .25, (by + ty) / 2 + py * .25)
    return paint(c, poly([(bx - px, by - py), (mid[0] - px * .7, mid[1] - py * .7), (tx, ty), (mid[0] + px * .7, mid[1] + py * .7), (bx + px, by + py)]), r, bias=bias, flat=True)


def _tongue(c, base, tip, wd, r, bias=0.0):
    (bx, by), (tx, ty) = base, tip
    n = math.hypot(tx - bx, ty - by) or 1
    px, py = -(ty - by) / n * wd, (tx - bx) / n * wd
    mid = ((bx + tx) / 2 + (tx - bx) * .0 + px * .25, (by + ty) / 2 + py * .25)
    return paint(c, poly([(bx - px, by - py), (mid[0] - px * .7, mid[1] - py * .7), (tx, ty), (mid[0] + px * .7, mid[1] + py * .7), (bx + px, by + py)]), r, bias=bias, flat=True)


def _tongue(c, base, tip, wd, r, bias=0.0):
    (bx, by), (tx, ty) = base, tip
    n = math.hypot(tx - bx, ty - by) or 1
    px, py = -(ty - by) / n * wd, (tx - bx) / n * wd
    mid = ((bx + tx) / 2 + (tx - bx) * .0 + px * .25, (by + ty) / 2 + py * .25)
    return paint(c, poly([(bx - px, by - py), (mid[0] - px * .7, mid[1] - py * .7), (tx, ty), (mid[0] + px * .7, mid[1] + py * .7), (bx + px, by + py)]), r, bias=bias, flat=True)


def surtr(frame, w=0, h=0):
    W_, H_ = SIZES["surtr"]
    c = Canvas(W_, H_)
    f = frame % 4
    t = f / 4.0
    ph = 2 * math.pi * t
    G = 137
    b = round(1.4 * abs(math.sin(2 * math.pi * t * 2 + .6)))
    fl = lambda k, a=3: int(round(a * math.sin(ph * 2 + k * 1.9)))        # flicker offsets per flame tongue

    def seam(pts, hot=False):
        for i in range(len(pts) - 1):
            c.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], MAGMA[3] if not hot else MAGMA[4])
        for p in pts[1::2]:
            c.set(p[0], p[1], MAGMA[4])

    # ---- flame mane streaming back from the head (behind everything)
    for k in range(7):
        by = 8 + k * 3.6
        ln = 22 - abs(k - 3) * 2.4 + fl(k, 3)
        _tongue(c, (36, by), (36 - ln - 3, by - 8 + k * 1.2 + fl(k + 2, 2)), 4 - abs(k - 3) * .3, MAGMA, bias=-0.15 if k % 2 else 0.0)
    for k in range(5):
        by = 12 + k * 4.4
        _tongue(c, (36, by), (36 - 13 + k + fl(k, 2), by - 5 + fl(k + 1, 2)), 2.2, MAGMA, bias=0.45)
    # ---- legs
    def leg(hx, off, near):
        dx, lift = gait(t, off, 11, 9)
        foot = (hx + dx + 3, G - 4 - lift)
        hip = (hx, 75 + b)
        knee, foot = ik(hip, foot, 31, 31, -1)
        bb = 0.0 if near else -0.3
        paint(c, cap(hip, knee, 9.5, 8) | cap(knee, foot, 7.5, 5.5) | ell(foot[0] + 4, foot[1] + 1, 9, 4.5), BAS, bias=bb, sep=near)
        kk = lambda a, bq, u: (a[0] + (bq[0] - a[0]) * u, a[1] + (bq[1] - a[1]) * u)
        seam([kk(hip, knee, .15), kk(hip, knee, .5), (knee[0] + 2, knee[1] - 2), kk(knee, foot, .45), kk(knee, foot, .85)], hot=near)
        return foot
    leg(34, 0.5, False)
    # ---- far arm (viewer-left), crossing to the hilt
    H0 = (77, 64 + b)
    # ---- torso
    torso = poly([(14, 46 + b), (28, 34 + b), (58, 33 + b), (72, 46 + b), (64, 64 + b), (56, 80 + b), (30, 80 + b), (22, 64 + b)])
    paint(c, torso | disc(21, 45 + b, 9) | disc(64, 44 + b, 10), BAS)
    paint(c, ell(37, 50 + b, 9, 8) | ell(55, 50 + b, 8, 8), BAS_L, bias=-0.15, sep=True)            # chest plates
    paint(c, poly([(26, 72 + b), (60, 72 + b), (62, 82 + b), (24, 82 + b)]), BAS_L, bias=-0.35, sep=True)    # belt
    for x in (28, 40, 52):
        c.rect(x, 75 + b, x + 3, 78 + b, MAGMA[3])
    seam([(33, 40 + b), (37, 47 + b), (34, 55 + b), (39, 62 + b), (36, 70 + b), (40, 78 + b)])
    seam([(52, 38 + b), (50, 46 + b), (56, 53 + b), (52, 62 + b), (55, 74 + b)], hot=True)
    seam([(40, 56 + b), (46, 60 + b), (50, 56 + b)])
    seam([(14, 42 + b), (18, 46 + b), (16, 50 + b)]); seam([(62, 40 + b), (66, 45 + b), (64, 50 + b)])
    # ---- the near leg over the torso edge
    leg(50, 0.0, True)
    # ---- arms: both reach the sword hilt
    e2 = (75, 54 + b)
    paint(c, cap((64, 46 + b), e2, 10, 8) | cap(e2, (H0[0] - 1, H0[1] - 2), 8, 7), BAS, sep=True)
    seam([(66, 50 + b), (71, 56 + b), (74, 63 + b)], hot=True)
    paint(c, cap((70, 60 + b), (H0[0] - 6, H0[1] + 5), 6.5, 6), BAS, bias=-0.15, sep=True)
    # ---- the two-handed sword: a lava blade, the outline-breaker
    tip = (93, 6)
    dx, dy = tip[0] - H0[0], tip[1] - H0[1]
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    nx, ny = -uy, ux
    bs = (H0[0] + ux * 8, H0[1] + uy * 8 + 0)
    paint(c, poly([(bs[0] + nx * 5.5, bs[1] + ny * 5.5), (tip[0] + nx * 2, tip[1] + ny * 2), (tip[0] + ux * 3, tip[1] + uy * 3 - 2), (tip[0] - nx * 2, tip[1] - ny * 2), (bs[0] - nx * 5.5, bs[1] - ny * 5.5)]), MAGMA, bias=0.05, sep=True)
    c.line(bs[0], bs[1], tip[0], tip[1], MAGMA[4])
    for k in range(7):                                                                                 # flame licking up both edges
        s = 6 + k * 8.5
        px, py = bs[0] + ux * s, bs[1] + uy * s
        for sd in (-1, 1):
            hgt = 6 + fl(k * 2 + (sd > 0), 3)
            _tongue(c, (px + nx * sd * 5, py + ny * sd * 5), (px + nx * sd * 6 + ux * 3 - 2, py + ny * sd * 6 + uy * 3 - hgt - 2), 2.3, MAGMA, bias=0.15 if sd > 0 else -0.1)
    paint(c, cap((H0[0] - nx * 9, H0[1] - ny * 9), (H0[0] + nx * 9, H0[1] + ny * 9), 2.3, 2.3), BAS_L, sep=True)     # cross guard
    paint(c, cap((H0[0] - ux * 5, H0[1] - uy * 5), (H0[0] + ux * 10, H0[1] + uy * 10), 2.2, 2.2), BAS, sep=True)
    paint(c, disc(H0[0] - ux * 8, H0[1] - uy * 8, 2.6), MAGMA, flat=True)
    # ---- head, brow and beard of flame
    for k in range(6):                                                                                  # beard
        bx_ = 36 + k * 3.6
        _tongue(c, (bx_, 33), (bx_ - 1 + fl(k, 2) + (3 if k > 3 else 0), 46 + (7 - abs(k - 2.5) * 2.4) + fl(k + 1, 2)), 3.2, MAGMA, bias=-0.1 if k % 2 else 0.1)
    paint(c, ell(44, 22 + b, 13, 14), BAS_L, bias=-0.3, sep=True)
    paint(c, poly([(38, 30 + b), (56, 29 + b), (56, 36 + b), (40, 37 + b)]), BAS, sep=True)               # jaw
    paint(c, poly([(38, 19 + b), (57, 18 + b), (56, 23 + b), (39, 24 + b)]), BAS, bias=-0.45)               # brow shadow
    paint(c, poly([(46, 21 + b), (56, 20 + b), (55, 24 + b), (46, 24 + b)]), MAGMA, flat=True)              # glowing eye
    c.set(51, 22 + b, MAGMA[4]); c.set(52, 22 + b, MAGMA[4])
    for k in range(5):                                                                                  # crown: basalt spikes tipped with fire
        x = 34 + k * 6
        hy = 6 + abs(k - 2) * 2.6
        paint(c, poly([(x - 2.4, 14 + b), (x + .3 + (k - 2) * .6, hy + b), (x + 2.4, 14 + b)]), BAS, flat=True)
        _tongue(c, (x + .3, hy + 2 + b), (x + .3 + (k - 2) * .5, hy - 4 - 2 * ((k + f) % 2) + b), 1.5, MAGMA)
    for k in range(5):                                                                                  # embers rising
        ex = 30 + ((k * 13 + f * 7) % 34)
        ey = 2 + ((k * 7 + f * 5) % 14)
        c.rect(ex, ey, ex + 1, ey + 1, MAGMA[3 if k % 2 else 4])
    outline(c)
    return c


# ================================================================== HEL
DEADR, LIVER, SKINP, COLD = R("#35323e", True), R("#3e5a98", True), R("#cfe0ee", True), R("#5cc8f0")
CORPSE = HAIR = DEADR
MIST, MAWL = [(120, 140, 176, 255), (96, 116, 156, 255), (150, 170, 204, 255)], (120, 60, 90, 255)


def hel(frame, w=0, h=0):
    W_, H_ = SIZES["hel"]
    c = Canvas(W_, H_)
    f = frame % 4
    ph = 2 * math.pi * f / 4
    b = int(round(2 * math.sin(ph)))
    sway = math.sin(ph)
    SPL = 47
    # ---- hair of the living half, streaming right
    for k in range(4):
        x0 = 54 + k * 2
        pts = spline([(x0, 22 + b), (x0 + 8 + k * 2, 38 + b + k * 3), (x0 + 5 + k * 3 + sway * 2, 62 + b + k * 5)], 4)
        paint(c, path_cells(pts, 2.8, 0.8), HAIR, bias=-0.1 * k)
    # ---- robe: a slim waist and a trumpet skirt that trails left and breaks into tendrils
    tend = []
    for k in range(6):
        x = 4 + k * 13
        y = 101 + (7 if k % 2 == 0 else 0) + int(round(2 * math.sin(ph + k * 1.3)))
        tend.append((x, y))
    robe_pts = [(31, 50 + b), (63, 50 + b), (60, 64 + b), (58, 78 + b), (68, 92 + b), (76, 101 + b)] + [(x, y + b) for (x, y) in reversed(tend)] + [(6, 96 + b), (22, 82 + b), (35, 70 + b), (36, 62 + b)]
    robe = poly(robe_pts)
    dead_r = {p for p in robe if p[0] < SPL}
    live_r = robe - dead_r
    paint(c, dead_r, DEADR)
    paint(c, live_r, LIVER)
    for (hx, hy, hr) in ((20, 88, 2.4), (29, 96, 1.8), (13, 96, 1.7), (36, 90, 1.4), (24, 78, 1.5)):          # tears: the dead side is ragged
        for p in disc(hx, hy + b, hr):
            c.set(p[0], p[1], (0, 0, 0, 0))
    for (x0, y0, x1, y1) in ((56, 80, 66, 98), (60, 82, 72, 99)):                                         # folds on the living side
        c.line(x0, y0 + b, x1, y1 + b, LIVER[3]); c.line(x0 + 1, y0 + b, x1 + 1, y1 + b, LIVER[1])
    for (x0, y0, x1, y1) in ((40, 80, 30, 99), (34, 76, 20, 96)):
        c.line(x0, y0 + b, x1, y1 + b, DEADR[0])
    # ---- torso: ribs showing on the dead side, pale skin on the living side
    paint(c, poly([(32, 50 + b), (62, 50 + b), (58, 74 + b), (37, 74 + b)]), DEADR, bias=-0.05, sep=True)
    paint(c, poly([(47, 50 + b), (62, 50 + b), (58, 74 + b), (47, 74 + b)]), LIVER, bias=0.0)
    paint(c, poly([(47, 50 + b), (58, 50 + b), (55, 60 + b), (47, 64 + b)]), SKINP)
    paint(c, poly([(36, 50 + b), (47, 50 + b), (47, 64 + b), (39, 62 + b)]), CORPSE)
    for k in range(4):
        c.line(38, 51 + k * 3 + b, 46, 53 + k * 3 + b, BONE[4])
        c.line(38, 52 + k * 3 + b, 46, 54 + k * 3 + b, BONE[1])
    c.line(47, 50 + b, 47, 74 + b, DEADR[0])
    c.rect(52, 66 + b, 54, 68 + b, COLD[4])                                                               # a cold clasp
    # ---- left arm: a torn sleeve, a bare bone forearm, a clawed skeletal hand
    paint(c, cap((32, 52 + b), (21, 68 + b), 6.5, 5), DEADR, bias=-0.2, sep=True)
    paint(c, cap((21, 66 + b), (15, 84 + b), 3.0, 2.6), BONE, sep=True)
    paint(c, ell(14, 88 + b, 4.2, 4.6), BONE, sep=True)
    for k in range(3):
        paint(c, cap((10 + k * 4, 90 + b), (8 + k * 4 - (k == 0), 99 + b + (k == 1)), 1.4, 1.0), BONE, flat=True)
    # ---- right arm: living, raised, cupping the cold wisp
    paint(c, cap((62, 52 + b), (73, 62 + b), 6.5, 4.8), LIVER, bias=0.1, sep=True)
    paint(c, cap((73, 62 + b), (82, 55 + b), 4.0, 3.2), SKINP, sep=True)
    paint(c, ell(84, 52 + b, 4.2, 3.6), SKINP, sep=True)
    for k in range(3):
        paint(c, cap((81 + k * 3, 50 + b), (80 + k * 3.5, 44 + b), 1.2, 0.9), SKINP, flat=True)
    # ---- hood and face
    paint(c, poly([(30, 34 + b), (64, 34 + b), (70, 52 + b), (24, 52 + b)]), DEADR, sep=True)
    paint(c, {p for p in ell(46, 24 + b, 19, 20) if p[0] < SPL}, DEADR, sep=True)
    paint(c, {p for p in ell(46, 24 + b, 19, 20) if p[0] >= SPL}, LIVER, sep=True)
    paint(c, ell(47, 28 + b, 12, 14), DEADR, bias=-0.7)
    face = ell(47, 29 + b, 10, 13)
    dead = {p for p in face if p[0] < SPL}
    live = face - dead
    paint(c, dead, BONE)
    paint(c, live, SKINP)
    fill(c, ell(42, 26 + b, 3.2, 3.2), DEADR[0])                                                           # eye socket
    c.set(41, 25 + b, COLD[1])
    c.rect(47, 31 + b, 47, 33 + b, DEADR[0])                                                               # nose
    c.line(39, 20 + b, 43, 22 + b, BONE[1]); c.line(42, 22 + b, 40, 26 + b, BONE[1])                      # a crack across the skull
    for x in range(40, 47, 2):                                                                             # teeth
        c.rect(x, 37 + b, x, 38 + b, BONE[4]); c.set(x + 1, 37 + b, DEADR[0])
    paint(c, poly([(49, 24 + b), (57, 24 + b), (56, 28 + b), (49, 28 + b)]), COLD, flat=True)             # a cold, living eye
    c.rect(52, 25 + b, 54, 26 + b, COLD[4])
    c.line(49, 22 + b, 58, 22 + b, HAIR[1]); c.line(49, 21 + b, 57, 21 + b, HAIR[0])
    c.line(49, 37 + b, 54, 37 + b, MAWL)
    # ---- crown of bone spikes, the outline-breaker
    for k in range(7):
        bx = 29 + k * 6.4
        by = 15 + abs(k - 3) * 2.4 + b
        tipy = 1 + abs(k - 3) * 3.6 + (k % 2) * 3 + b
        tipx = bx + (k - 3) * 2.8
        paint(c, poly([(bx - 3, by), (tipx, tipy), (bx + 3, by)]), BONE, bias=-0.1 * (k % 2))
    # ---- the cold wisp in her hand
    fl = lambda k, a: int(round(a * math.sin(2 * ph + k * 2.1)))
    wy = 42 + b
    paint(c, poly([(79, wy), (91, wy), (90, wy - 8), (86 + fl(1, 1), wy - 21 + fl(0, 3)), (81, wy - 8)]), COLD, bias=-0.05)
    paint(c, poly([(83, wy - 1), (88, wy - 1), (87, wy - 7), (85 + fl(2, 1), wy - 14 + fl(1, 2))]), COLD, bias=0.5, flat=True)
    for k in range(3):
        c.rect(76 + k * 8 + fl(k, 1), wy - 12 - k * 4 - (f + k) % 3 * 2, 77 + k * 8 + fl(k, 1), wy - 11 - k * 4 - (f + k) % 3 * 2, COLD[3])
    outline(c)
    # ---- mist: tendrils of the robe dissolving into curling wisps with no outline
    for k, x0 in enumerate((10, 27, 44, 60, 74)):
        y0 = 104 + (5 if k % 2 == 0 else 0) + b
        pts = spline([(x0, y0), (x0 - 3 + 3 * math.sin(ph + k), y0 + 8), (x0 + 2 + 2 * math.sin(ph + k + 2), y0 + 15), (x0 - 3 + 2 * math.sin(ph + k + 1), y0 + 20)], 5)
        for (x, y) in path_cells(pts, 4.2, 0.9):
            if c.get(x, y)[3] == 0:
                c.set(x, y, MIST[1])
        for (x, y) in path_cells(pts, 2.4, 0.5):
            if c.get(x, y)[3] == 0 or c.get(x, y) == MIST[1]:
                c.set(x, y, MIST[2])
    return c


# ================================================================== registry
BOSSES = {"fenrir": fenrir, "nidhogg": nidhogg, "surtr": surtr, "hel": hel}
