"""norse_creatures: eight dedicated Norse creature drawings for the Asgard mod (see tlib/norse_reg.py for the registry contract).

draugr, troll, jotunn (3-frame walkers), odins_raven, valkyrie (flyers), warg (3-frame walker), ratatoskr and sleipnir (7-frame critters, bunny layout).
Everything faces RIGHT, one light from the upper left, drawn from primitives (art.py), finished by sprites2.finish. Marks per creature: docs/art-records/norse_creatures.md.
"""
import math
from .art import ramp, lit_ellipse, lit_poly, lit_line, specular
from .psprite import Canvas, hexc
from .sprites2 import finish

W = (255, 255, 255, 255)


def _p(c, pts, r, **k):
    lit_poly(c, pts, r, **k)


def _limb(c, pts, radii, r):
    """A jointed limb through several points, each segment a tapering lit line."""
    for i in range(len(pts) - 1):
        lit_line(c, pts[i], pts[i + 1], radii[i], radii[i + 1], r)


def _px(c, pts, col):
    for x, y in pts:
        c.set(x, y, col)


# ============================================================================ DRAUGR
def enemy_draugr(frame, w=36, h=52):
    """The restless dead of a barrow: horned rusted helm with a nasal bar, round shield with an iron boss, tattered fur and rotten mail, ribs showing, a notched axe."""
    c = Canvas(w, h)
    skin, dk = ramp("#6c88a4"), ramp("#34465a")
    rust, mail = ramp("#8c4e2a"), ramp("#58626c")
    wood, fur = ramp("#6e4c2c"), ramp("#5e4c40")
    bone, iron = ramp("#cfd6cc"), ramp("#7c8894")
    sw = [0, 3, -3][frame % 3]
    bob = [0, 1, 1][frame % 3]
    cx = 17
    # notched axe held up behind (breaks the outline over the head)
    hx = 6
    lit_line(c, (hx, 4), (hx + 1, 42), 1.3, 1.3, wood)
    _p(c, [(hx, 2), (hx - 5, 3), (hx - 6, 12), (hx - 4, 15), (hx, 13)], iron)
    _p(c, [(hx - 6, 7), (hx - 3, 8), (hx - 6, 10)], dk, flat=True)                                  # the notches
    c.set(hx - 4, 4, W)
    # legs: ragged wrappings over bone shins
    for sgn, col, hipx in ((-1, dk, cx - 4), (1, skin, cx + 3)):
        s = sw * sgn
        _limb(c, [(hipx, 37 + bob), (hipx + s * 0.5, 44), (hipx + s, h - 4)], [2.6, 2.2, 1.9], dk if sgn < 0 else ramp("#45586c"))
        _p(c, [(hipx + s - 2, h - 5), (hipx + s + 5, h - 5), (hipx + s + 5, h - 2), (hipx + s - 3, h - 2)], fur if sgn > 0 else dk)
        c.line(hipx + s * 0.5 - 2, 44, hipx + s * 0.5 + 2, 44, bone[3])
    # rotten tattered hem under the mail
    for i, x in enumerate(range(cx - 6, cx + 6, 4)):
        _p(c, [(x, 36 + bob), (x + 4, 36 + bob), (x + 2, 43 + bob + (i % 2) * 2)], fur, flat=True)
    # torso: rusted mail above, bare ribs below
    _p(c, [(cx - 6, 19 + bob), (cx + 6, 19 + bob), (cx + 5, 37 + bob), (cx - 5, 37 + bob)], dk)
    _p(c, [(cx - 6, 19 + bob), (cx + 6, 19 + bob), (cx + 5, 28 + bob), (cx - 5, 28 + bob)], mail)
    for i in range(4):
        c.line(cx - 6 + i * 3, 21 + bob, cx - 6 + i * 3 + 1, 27 + bob, rust[1 + (i % 2)])           # rust streaks
    c.line(cx - 1, 29 + bob, cx - 1, 36 + bob, bone[1])                                              # spine, then curved ribs
    for y in (30, 32, 34):
        c.line(cx - 4, y + bob, cx - 2, y + 1 + bob, bone[3]); c.line(cx + 1, y + 1 + bob, cx + 4, y + bob, bone[2])
    c.line(cx - 7, 37 + bob, cx + 7, 37 + bob, rust[2])                                               # belt
    # fur mantle, torn
    lit_ellipse(c, cx, 19 + bob, 8, 3.6, fur)
    for i, x in enumerate((cx - 7, cx - 3, cx + 1, cx + 5)):
        _p(c, [(x - 1, 20 + bob), (x + 3, 20 + bob), (x + 1, 25 + bob + (i % 2) * 2)], fur, flat=True)
    # the free arm swings, hand on the axe
    _limb(c, [(cx - 5, 21 + bob), (cx - 8, 27 + bob), (hx + 2, 30 + bob)], [2.2, 2.0, 1.9], skin)
    # head, rusted horned helm with a nasal bar
    lit_ellipse(c, cx + 3, 13 + bob, 5.2, 5.4, skin)
    _p(c, [(cx - 3, 13 + bob), (cx - 2, 7 + bob), (cx + 4, 5 + bob), (cx + 9, 8 + bob), (cx + 9, 11 + bob), (cx - 3, 11 + bob)], rust)
    c.line(cx - 3, 11 + bob, cx + 9, 11 + bob, rust[4])
    _p(c, [(cx + 6, 10 + bob), (cx + 8, 10 + bob), (cx + 8, 17 + bob), (cx + 6, 17 + bob)], rust)      # nasal
    _p(c, [(cx - 2, 8 + bob), (cx - 7, 5 + bob), (cx - 7, 1 + bob), (cx - 4, 4 + bob), (cx - 1, 6 + bob)], bone)     # horn behind
    _p(c, [(cx + 6, 6 + bob), (cx + 9, 3 + bob), (cx + 10, 6 + bob)], bone, flat=True)                 # the other horn is snapped
    _px(c, [(cx + 4, 13 + bob), (cx + 5, 13 + bob)], hexc("#c8f4ff"))                                  # glowing pale eye
    c.set(cx + 3, 13 + bob, hexc("#1a2a3c")); c.set(cx + 4, 14 + bob, hexc("#1a2a3c"))
    c.line(cx + 3, 16 + bob, cx + 6, 16 + bob, dk[0])
    # round shield, iron rim and boss, planks, held out in front
    sx, sy = cx + 10, 31 + bob
    lit_ellipse(c, sx, sy, 6.6, 6.6, iron)
    lit_ellipse(c, sx, sy, 5.2, 5.2, wood)
    c.line(sx, sy - 4, sx, sy + 4, wood[0])
    lit_ellipse(c, sx, sy, 2.2, 2.2, iron)
    specular(c, int(sx) - 1, int(sy) - 1)
    c.line(sx + 1, sy - 5, sx + 4, sy - 1, dk[0])                                                      # a cleaving crack
    return finish(c)


# ============================================================================ TROLL
def enemy_troll(frame, w=44, h=58):
    """A hunched mountain troll: long knuckle-dragging arms, a big nose and tusks, moss and lichen on the hump, a tree-trunk club, a tattered hide kilt."""
    c = Canvas(w, h)
    skin, dk = ramp("#6e8468"), ramp("#41564a")
    moss, lich = ramp("#4f8a3a"), ramp("#c4c68c")
    hide, wood = ramp("#6a4a34"), ramp("#8a5c34")
    tusk, nose = ramp("#ece4c4"), ramp("#a8806a")
    sw = [0, 3, -3][frame % 3]
    bob = [0, 1, 1][frame % 3]
    # legs: short and thick, a clear gap between them
    for sgn, hipx, col in ((-1, 11, dk), (1, 20, skin)):
        s = sw * sgn
        _limb(c, [(hipx, 41 + bob), (hipx + s * 0.6, 48), (hipx + s, 54)], [4.2, 3.8, 3.4], col)
        lit_ellipse(c, hipx + s + 2, 55, 5.0, 2.4, col)
    # the far arm (dark) hangs to the ground, knuckle dragging
    _limb(c, [(10, 28 + bob), (4, 41), (6 + sw * 0.4, 53)], [3.4, 3.0, 2.8], dk)
    lit_ellipse(c, 6 + sw * 0.4, 54, 3.4, 2.6, dk)
    # body: belly, hump, moss
    lit_ellipse(c, 16, 36 + bob, 10.5, 11.5, skin)
    lit_ellipse(c, 10, 26 + bob, 8.5, 9.0, skin)
    lit_ellipse(c, 8, 20 + bob, 5.4, 3.3, moss)
    lit_ellipse(c, 14, 18 + bob, 3.6, 2.3, moss)
    lit_ellipse(c, 4, 27 + bob, 2.2, 4.0, moss)
    lit_ellipse(c, 11, 24 + bob, 2.0, 1.6, lich)
    lit_ellipse(c, 15, 23 + bob, 1.6, 1.4, lich)
    # tattered hide kilt
    _p(c, [(7, 43 + bob), (25, 43 + bob), (24, 50), (21, 47), (18, 52), (15, 47), (11, 51), (8, 48)], hide)
    c.line(7, 43 + bob, 25, 43 + bob, hide[0]); c.line(7, 44 + bob, 25, 44 + bob, hide[4])
    # head: low, forward, with a big nose, underbite and tusks
    lit_ellipse(c, 25, 24 + bob, 6.8, 6.2, skin)
    lit_ellipse(c, 26, 30 + bob, 5.2, 3.2, skin)
    _p(c, [(19, 19 + bob), (15, 12 + bob), (22, 17 + bob)], skin)
    c.set(18, 15 + bob, dk[1])
    lit_ellipse(c, 33, 26 + bob, 3.4, 3.0, nose)
    c.set(34, 27 + bob, dk[0]); c.set(32, 27 + bob, dk[0])
    _p(c, [(26, 20 + bob), (33, 21 + bob), (33, 23 + bob), (26, 23 + bob)], dk)
    _px(c, [(29, 23 + bob), (30, 23 + bob)], hexc("#f0d84a"))
    c.set(30, 24 + bob, hexc("#2a1a08"))
    _p(c, [(27, 32 + bob), (26, 26 + bob), (30, 31 + bob)], tusk)
    _p(c, [(32, 32 + bob), (33, 26 + bob), (34, 32 + bob)], tusk)
    c.line(27, 32 + bob, 33, 32 + bob, dk[0])
    # near arm, long, gripping the tree-trunk club held upright out front
    cxh = 37
    lit_line(c, (cxh - 3, 53), (cxh + 3, 9), 2.2, 4.8, wood)
    lit_ellipse(c, cxh + 3, 9, 4.8, 2.6, ramp("#e0bc84"))
    lit_ellipse(c, cxh + 3, 9, 1.8, 0.9, wood)
    _p(c, [(cxh + 1, 22), (cxh - 4, 20), (cxh - 1, 25)], wood, flat=True)
    _p(c, [(cxh + 5, 30), (cxh + 8, 27), (cxh + 8, 33)], wood, flat=True)
    lit_ellipse(c, cxh, 33, 1.3, 1.8, wood[0:5])
    _limb(c, [(19, 29 + bob), (27, 40), (cxh - 2, 44)], [4.0, 3.4, 3.0], skin)
    lit_ellipse(c, cxh - 1, 44, 3.8, 3.4, skin)
    c.line(cxh - 4, 44, cxh + 2, 44, dk[1])
    return finish(c)


# ============================================================================ JOTUNN
def enemy_jotunn(frame, w=48, h=68):
    """A frost giant: ice-blue skin, an icicle-braided beard, a rime-frosted fur mantle, rune tattoos and a great ice maul."""
    c = Canvas(w, h)
    ice, deep = ramp("#8cc2e6"), ramp("#436fa4")
    fur, rime = ramp("#d6e2ec"), ramp("#f0fbff")
    crys, wood = ramp("#8adcf2"), ramp("#5a4636")
    hide = ramp("#4e6a88")
    rune = hexc("#1f3f90")
    sw = [0, 3, -3][frame % 3]
    bob = [0, 1, 1][frame % 3]
    cx = 17
    # legs
    for sgn, hipx, col in ((-1, cx - 5, deep), (1, cx + 5, ice)):
        s = sw * sgn
        _limb(c, [(hipx, 47 + bob), (hipx + s * 0.6, 56), (hipx + s, 62)], [5.4, 4.8, 4.2], hide if sgn < 0 else ramp("#5c7ea0"))
        lit_ellipse(c, hipx + s + 1, 63, 5.8, 3.4, fur)                                               # fur boot
        c.line(hipx + s - 4, 61, hipx + s + 5, 61, rime[3])
    # kilt
    _p(c, [(cx - 11, 44 + bob), (cx + 11, 44 + bob), (cx + 12, 54), (cx + 6, 51), (cx, 56), (cx - 6, 51), (cx - 12, 54)], hide)
    # torso: bare chest with rune tattoos
    _p(c, [(cx - 10, 22 + bob), (cx + 10, 22 + bob), (cx + 8, 46 + bob), (cx - 8, 46 + bob)], ice)
    c.line(cx - 10, 45 + bob, cx + 10, 45 + bob, ramp("#a08050")[2]); c.line(cx - 10, 46 + bob, cx + 10, 46 + bob, ramp("#a08050")[0])
    specular(c, cx - 1, 45 + bob)
    c.line(cx + 2, 27 + bob, cx + 2, 33 + bob, rune); c.line(cx + 2, 27 + bob, cx + 5, 30 + bob, rune); c.line(cx + 5, 30 + bob, cx + 2, 33 + bob, rune)   # thorn rune
    c.line(cx - 5, 34 + bob, cx - 5, 40 + bob, rune); c.line(cx - 7, 36 + bob, cx - 3, 38 + bob, rune)
    c.line(cx + 5, 37 + bob, cx + 8, 40 + bob, rune); c.line(cx + 8, 37 + bob, cx + 5, 40 + bob, rune)
    # far arm
    _limb(c, [(cx - 10, 25 + bob), (cx - 13, 35 + bob), (cx - 11 + sw * 0.5, 44 + bob)], [4.2, 3.8, 3.4], deep)
    lit_ellipse(c, cx - 12 + sw * 0.5, 45 + bob, 3.2, 3.0, deep)
    # mantle of rimed fur, ragged hem
    lit_ellipse(c, cx, 24 + bob, 13, 6.0, fur)
    for i, x in enumerate((cx - 12, cx - 7, cx - 2, cx + 3, cx + 8)):
        _p(c, [(x, 25 + bob), (x + 5, 25 + bob), (x + 2, 33 + bob - (i % 2) * 3)], fur, flat=True)
    c.line(cx - 12, 20 + bob, cx + 12, 20 + bob, rime[3]); c.line(cx - 9, 19 + bob, cx + 8, 19 + bob, rime[4])
    # head, ice crown, braided beard of icicles
    hx = cx + 4
    lit_ellipse(c, hx, 13 + bob, 7.0, 7.6, ice)
    for i, (dx, ln) in enumerate(((-5, 6), (-1, 9), (3, 7), (6, 5))):                                  # crown shards
        _p(c, [(hx + dx - 2, 8 + bob), (hx + dx, 8 + bob - ln), (hx + dx + 2, 8 + bob)], crys)
    _p(c, [(hx - 8, 11 + bob), (hx - 5, 7 + bob), (hx + 7, 7 + bob), (hx + 7, 10 + bob), (hx - 8, 15 + bob)], fur)   # white mane and brow band
    _p(c, [(hx - 2, 11 + bob), (hx + 8, 11 + bob), (hx + 8, 13 + bob), (hx - 2, 13 + bob)], deep)
    _px(c, [(hx + 3, 12 + bob), (hx + 4, 12 + bob), (hx + 6, 12 + bob), (hx + 7, 12 + bob)], hexc("#e8fcff"))
    _p(c, [(hx - 6, 17 + bob), (hx + 8, 17 + bob), (hx + 7, 22 + bob), (hx - 5, 22 + bob)], rime)        # beard base
    for i, (dx, ln) in enumerate(((-6, 12), (-3, 17), (0, 20), (3, 16), (6, 11))):
        _p(c, [(hx + dx - 1.6, 21 + bob), (hx + dx + 1.8, 21 + bob), (hx + dx + 0.3, 21 + bob + ln)], crys if i % 2 else rime)
    c.line(hx - 6, 20 + bob, hx + 7, 20 + bob, ice[1])                                                  # braid band
    # the ice maul, two-handed: haft and a faceted crystal head
    mx = 38
    lit_line(c, (mx, 12), (mx - 1, h - 3), 1.9, 1.9, wood)
    _p(c, [(mx - 6, 3), (mx + 8, 1), (mx + 9, 10), (mx - 5, 13)], crys)
    _p(c, [(mx - 6, 3), (mx, 2), (mx - 2, 8), (mx - 5, 10)], rime, flat=True)
    _p(c, [(mx + 4, 3), (mx + 9, 11), (mx + 4, 12)], deep, flat=True)
    c.line(mx - 6, 3, mx + 8, 1, rime[4])
    specular(c, mx - 4, 4)
    c.line(mx - 1, 13, mx - 1, 17, ramp("#a08050")[1]); c.line(mx - 2, 15, mx + 1, 15, ramp("#a08050")[3])     # a leather wrap
    # near arm to the haft
    _limb(c, [(cx + 10, 26 + bob), (cx + 16, 34 + bob), (mx - 1, 38 + bob)], [4.4, 3.8, 3.4], ice)
    lit_ellipse(c, mx - 1, 38 + bob, 3.4, 3.0, ice)
    c.line(mx - 4, 38 + bob, mx + 2, 38 + bob, ice[1])
    c.line(cx + 14, 33 + bob, cx + 16, 33 + bob, rune); c.line(cx + 15, 31 + bob, cx + 15, 35 + bob, rune)
    return finish(c)


# ============================================================================ ODIN'S RAVEN
def enemy_raven(frame, w=34, h=30):
    """One of Odin's ravens: black feathers with a blue-green sheen, a strong beak, a single glinting eye, a real flap cycle."""
    c = Canvas(w, h)
    rv = [(6, 8, 14, 255), (14, 20, 32, 255), (24, 34, 50, 255), (40, 88, 100, 255), (92, 170, 172, 255)]
    base = [rv[0], rv[1], rv[2], rv[2], rv[3]]
    beak = ramp("#5a6070")
    ang = [-112, -150, 125, -170][frame % 4]
    bob = [0, -1, 1, 0][frame % 4]
    rx, ry = 14, 15 + bob

    def wing(ox, oy, sc, tone):
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        loc = [(0, -3.5), (7, -4.5), (14, -2.5), (19, 0.5), (16, 2.5), (13, 1.2), (10, 4.2), (7, 2.8), (4, 5.2), (0, 3.5)]
        pts = [(ox + (x * ca - y * sa) * sc, oy + (x * sa + y * ca) * sc) for x, y in loc]
        _p(c, pts, tone)
        for k in (7, 11, 15):                                                                          # feather lines
            c.line(ox + k * 0.7 * ca * sc, oy + k * 0.7 * sa * sc, ox + (k + 3) * ca * sc, oy + (k + 3) * sa * sc, tone[0])
    wing(rx - 2, ry - 2, 0.85, [rv[0], rv[0], rv[1], rv[1], rv[2]])
    _p(c, [(rx - 6, ry + 1), (rx - 15, ry + 3 - bob), (rx - 14, ry + 6), (rx - 11, ry + 5), (rx - 9, ry + 7), (rx - 5, ry + 5)], base)
    lit_ellipse(c, rx, ry + 3, 8.5, 5.2, base)
    lit_ellipse(c, rx + 6, ry + 1, 4.4, 4.2, base)
    lit_ellipse(c, rx + 9, ry - 2, 4.2, 3.8, base)
    _p(c, [(rx + 11, ry - 5), (rx + 19, ry - 1), (rx + 18, ry + 1), (rx + 11, ry + 1)], beak)
    c.line(rx + 12, ry - 4, rx + 18, ry - 1, beak[4]); c.line(rx + 12, ry, rx + 17, ry + 1, beak[0])
    c.set(rx + 10, ry - 3, hexc("#fff0a8")); c.set(rx + 10, ry - 2, hexc("#3a3010"))
    c.line(rx - 1, ry + 8, rx - 1, ry + 10, beak[2]); c.line(rx + 3, ry + 8, rx + 4, ry + 10, beak[2])
    c.line(rx - 5, ry, rx + 3, ry - 2, rv[3])                                                           # sheen on the back
    wing(rx, ry - 1, 1.0, [rv[1], rv[2], rv[3], rv[3], rv[4]])
    return finish(c, 0.45)


# ============================================================================ WARG
def _qleg(c, hip, foot, bend, rr, col):
    """A wolf leg: hip to knee/hock to paw, the middle joint pushed sideways by `bend`."""
    mx, my = (hip[0] + foot[0]) / 2.0 + bend, (hip[1] + foot[1]) / 2.0
    _limb(c, [hip, (mx, my), foot], [rr, rr * 0.85, rr * 0.7], col)
    lit_ellipse(c, foot[0] + 1.2, foot[1], rr * 1.0 + 0.8, 1.5, col)


def enemy_warg(frame, w=52, h=34):
    """A huge black wolf: raised hackles, scarred muzzle and flank, glowing eyes, bared fangs, a long loping stride with proper scissoring."""
    c = Canvas(w, h)
    fur, dk = ramp("#3c3c4a"), ramp("#21212b")
    gum, fang = ramp("#7a2030"), ramp("#f2ecdc")
    b = [0, -1, -1][frame % 3]
    # near and far stride offsets (paw x shift)
    st = [(0, 0, 0, 0), (7, -6, -7, 6), (-7, 6, 7, -6)][frame % 3]        # near front, near hind, far front, far hind
    # far legs first (darker)
    _qleg(c, (40, 21 + b), (41 + st[2], 31), 2, 2.3, dk)
    _qleg(c, (14, 21 + b), (13 + st[3], 31), -3, 2.5, dk)
    # tail, low and thick
    _p(c, [(10, 14 + b), (0, 17), (1, 22), (6, 21), (12, 19 + b)], dk)
    # body
    lit_ellipse(c, 24, 16 + b, 15.5, 7.2, fur)
    lit_ellipse(c, 36, 14 + b, 9, 8.5, fur)
    # hackle ridge
    for k in range(7):
        x = 14 + k * 3.6
        top = 6 - (2 if k in (2, 3, 4) else 0) + b
        _p(c, [(x - 2, 10 + b), (x + 0.6, top), (x + 3, 11 + b)], dk, flat=True)
    # scars: pale slashes
    c.line(18, 13 + b, 22, 19 + b, hexc("#8a8a98")); c.line(20, 12 + b, 24, 18 + b, hexc("#6a6a78"))
    # neck and head
    _p(c, [(38, 7 + b), (44, 6 + b), (45, 17 + b), (37, 19 + b)], fur)
    lit_ellipse(c, 43, 11 + b, 5.6, 5.0, fur)
    _p(c, [(46, 8 + b), (52, 11 + b), (52, 13 + b), (46, 15 + b)], fur)                                   # snout, upper
    open_ = [3, 5, 4][frame % 3]
    _p(c, [(45, 14 + b), (51, 14 + b), (49, 15 + b + open_), (44, 17 + b + open_)], dk)                  # lower jaw
    _p(c, [(46, 13 + b), (51, 13 + b), (49, 14 + b + open_), (46, 15 + b + open_)], gum)
    c.set(47, 14 + b, fang[3]); c.set(47, 15 + b, fang[3]); c.set(51, 14 + b, fang[3]); c.set(50, 14 + open_ + b, fang[3])
    _p(c, [(41, 7 + b), (42, -1), (46, 6 + b)], dk)                                                       # ear
    c.line(47, 8 + b, 50, 10 + b, hexc("#8a8a98"))                                                         # a scar across the muzzle
    lit_ellipse(c, 45, 9 + b, 1.8, 1.4, ramp("#ff8a30"))
    c.set(45, 9 + b, hexc("#fff0a0"))
    # near legs (lighter, in front)
    _qleg(c, (35, 21 + b), (36 + st[0], 31), 2, 2.6, fur)
    _qleg(c, (19, 21 + b), (18 + st[1], 31), -3, 2.8, fur)
    return finish(c, 0.4)


# ============================================================================ VALKYRIE
def enemy_valkyrie(frame, w=44, h=46):
    """A shield-maiden of Odin: a winged helm, round shield and spear, white and gold with a blue cloak, wings beating."""
    c = Canvas(w, h)
    white, gold = ramp("#f2f4f8"), ramp("#e0a828")
    blue, skin = ramp("#3a62b8"), ramp("#f0c8a0")
    hair, steel = ramp("#e4c070"), ramp("#c8d4e4")
    pale = ramp("#a8b8d8")
    flap = [-8, -2, 7, 1][frame % 4]
    bob = [0, -1, 0, 1][frame % 4]
    # wings: separate feathers fanning from the shoulder, a gap between each
    for off, tone, sc in ((-2, pale, 0.88), (0, white, 1.0)):
        for i in range(6):
            a = math.radians(-168 + i * 19 + flap * 2.0)
            ln = (20 - i * 1.3) * sc
            sx, sy = 17 + off, 23 + bob
            tx, ty = sx + math.cos(a) * ln, sy + math.sin(a) * ln
            nx, ny = -math.sin(a) * 1.5, math.cos(a) * 1.5
            _p(c, [(sx + nx, sy + ny), (tx, ty), (sx - nx, sy - ny)], tone)
    # cloak streaming back
    _p(c, [(16, 22 + bob), (21, 22 + bob), (18, 36 + bob), (9, 44), (4, 39 + bob)], blue)
    c.line(14, 26 + bob, 8, 40 + bob, blue[4]); c.line(17, 28 + bob, 13, 40 + bob, blue[1])
    # trailing legs
    _limb(c, [(19, 37 + bob), (16, 41), (12, 45)], [1.8, 1.6, 1.4], skin)
    _limb(c, [(23, 37 + bob), (21, 41), (18, 45)], [1.8, 1.6, 1.4], skin)
    c.line(11, 45, 14, 45, gold[2]); c.line(17, 45, 20, 45, gold[2])
    # tunic and gilded breastplate
    _p(c, [(17, 29 + bob), (25, 29 + bob), (26, 38 + bob), (16, 38 + bob)], white)
    c.line(15, 37 + bob, 27, 37 + bob, gold[2])
    _p(c, [(16, 21 + bob), (25, 21 + bob), (24, 30 + bob), (17, 30 + bob)], gold)
    c.line(17, 25 + bob, 24, 25 + bob, gold[4]); c.line(20, 22 + bob, 20, 29 + bob, gold[1])
    # spear across, breaking the outline
    lit_line(c, (8, 41 + bob), (40, 13 + bob), 0.9, 0.9, ramp("#7a5632"))
    _p(c, [(39, 15 + bob), (43, 8 + bob), (42, 16 + bob)], steel)
    c.set(42, 9 + bob, W)
    # head, winged helm (gold wings), braid
    lit_ellipse(c, 21, 14 + bob, 4.2, 4.8, skin)
    _p(c, [(17, 13 + bob), (17, 8 + bob), (21, 6 + bob), (25, 9 + bob), (25, 11 + bob), (17, 11 + bob)], gold)
    c.line(17, 11 + bob, 25, 11 + bob, gold[4])
    _p(c, [(18, 9 + bob), (13, 4 + bob - (flap < 0)), (8, 2 + bob), (10, 5 + bob), (6, 6 + bob), (12, 8 + bob), (9, 10 + bob), (17, 11 + bob)], gold)
    c.set(8, 2 + bob, gold[4])
    _p(c, [(17, 13 + bob), (14, 22 + bob), (17, 26 + bob), (18, 17 + bob)], hair)
    c.set(23, 14 + bob, hexc("#1a3a90")); c.set(24, 14 + bob, hexc("#1a3a90")); c.set(24, 17 + bob, hexc("#c06a60"))
    # arm and round shield in front
    _limb(c, [(22, 23 + bob), (26, 26 + bob), (26, 29 + bob)], [1.9, 1.7, 1.6], skin)
    sx, sy = 29, 29 + bob
    lit_ellipse(c, sx, sy, 5.4, 5.4, gold)
    lit_ellipse(c, sx, sy, 3.9, 3.9, white)
    lit_ellipse(c, sx, sy, 2.0, 2.0, blue)
    specular(c, sx - 1, sy - 1)
    return finish(c, 0.38)


# ============================================================================ RATATOSKR
def critter_ratatoskr(frame, w=26, h=20):
    """Ratatoskr, the messenger squirrel of the World Tree: russet fur, an oversized tail, ear tufts, a rune-carved acorn held in the paws."""
    c = Canvas(w, h)
    fur, belly = ramp("#b85a28"), ramp("#f2dec4")
    tl = ramp("#c86a30")
    dkf = ramp("#8a3c1c")
    nut, cap = ramp("#d09a48"), ramp("#6a4426")
    walk = frame % 7
    hop = [0, 0, 1, 1, 0, 0, 1][walk]
    ph = [0, 0, 1, 2, 1, 0, -1][walk]
    y = 1 + hop                                                      # body drops a pixel when it lands
    tw = [0, 0, 1, 1, 0, -1, -1][walk]                               # the tail tip sways
    # the tail: an oversized plume, a crescent curling up and over
    _p(c, [(8, 17), (3, 15), (0, 10), (1, 5), (5, 1), (10, 1 + 0), (12, 4 - tw), (8, 5), (6, 8), (7, 12), (11, 14)], tl)
    c.line(2, 8, 3, 4, tl[4]); c.line(5, 2, 9, 2, tl[4])
    c.line(5, 14, 6, 10, dkf[1]); c.line(8, 15, 9, 12, dkf[1])
    # hind leg and foot
    _limb(c, [(11, 15 + y), (9 + ph, 17 + y), (11 + ph, 18)], [2.2, 1.8, 1.4], dkf)
    lit_ellipse(c, 13 + ph, 18.2, 2.6, 1.0, dkf)
    # body, belly
    lit_ellipse(c, 14, 13 + y, 5.4, 5.2, fur)
    lit_ellipse(c, 16, 14 + y, 2.6, 3.2, belly)
    # head
    lit_ellipse(c, 19, 8 + y, 3.6, 3.4, fur)
    _p(c, [(21, 8 + y), (25, 9 + y), (24, 11 + y), (21, 11 + y)], ramp("#e8b088"))
    c.set(25, 9 + y, hexc("#201008"))
    c.set(21, 7 + y, hexc("#201008")); c.set(21, 6 + y, W)
    # ear with a tuft
    _p(c, [(17, 6 + y), (16, 2 + y), (19, 5 + y)], fur)
    c.line(16, 2 + y, 15, 0 + y, dkf[1]); c.line(17, 2 + y, 18, 0 + y, dkf[1])
    # the rune acorn held in both paws
    ax, ay = 21, 14 + y
    lit_ellipse(c, ax, ay + 1, 2.5, 2.9, nut)
    lit_ellipse(c, ax, ay - 1, 3.0, 1.6, cap)
    c.line(ax, ay, ax, ay + 3, hexc("#3a2410")); c.line(ax, ay + 1, ax + 1, ay + 2, hexc("#3a2410"))
    c.set(ax - 1, ay + 1, nut[4])
    _limb(c, [(17, 12 + y), (19, 14 + y)], [1.4, 1.3], fur)
    return finish(c, 0.36)


# ============================================================================ SLEIPNIR
def critter_sleipnir(frame, w=48, h=40):
    """Sleipnir, Odin's grey horse: EIGHT legs (a second set offset behind), a pale mane, rune marks on the flank and a clean horse head."""
    c = Canvas(w, h)
    grey, dk = ramp("#8f97a8"), ramp("#5a6070")
    mane, hoof = ramp("#e8ecf6"), ramp("#34343e")
    rune = hexc("#34478a")
    walk = frame % 7
    by = 19

    def leg(x, phase, col, kdir):
        sw = 0 if walk == 0 else [-3, -2, 0, 3, 2, 0][(walk - 1 + phase) % 6]
        lift = 1 if (walk and sw < 0) else 0
        hip = (x, by + 3)
        foot = (x + sw * 0.7, 37 - lift)
        mid = (x + sw * 0.3 + kdir, 29 - lift)
        _limb(c, [hip, mid, foot], [2.0, 1.2, 1.1], col)
        lit_poly(c, [(foot[0] - 1.5, foot[1] - 1), (foot[0] + 1.8, foot[1] - 1), (foot[0] + 2.2, foot[1] + 1.8), (foot[0] - 1.8, foot[1] + 1.8)], hoof, flat=True)
    for i, x in enumerate((9, 16, 31, 38)):                                  # the far set, darker
        leg(x, i + 2, dk, 1 if x < 25 else -1)
    # tail, long and pale
    _p(c, [(10, by - 3), (4, by + 1), (2, by + 9), (4, by + 15), (7, by + 9), (9, by + 3)], mane)
    c.line(5, by + 3, 4, by + 11, mane[2])
    # barrel, chest, haunch
    lit_ellipse(c, 24, by, 13.5, 6.0, grey)
    lit_ellipse(c, 34, by - 1, 6.5, 6.5, grey)
    lit_ellipse(c, 13, by, 6.0, 6.0, grey)
    for i, x in enumerate((12, 19, 28, 35)):                                  # the near set, lighter
        leg(x, i, grey, 1 if x < 25 else -1)
    # neck: arched up to the head
    _p(c, [(32, by - 6), (37, by - 14), (43, by - 14), (41, by - 3), (36, by + 2), (31, by)], grey)
    # pale mane flowing down the crest
    _p(c, [(31, by - 6), (35, by - 15), (38, by - 16), (36, by - 9), (34, by - 2)], mane)
    for k in range(3):
        _p(c, [(33 - k * 2, by - 6 + k * 2), (30 - k * 2, by - 3 + k * 2), (34 - k * 2, by - 2 + k * 2)], mane, flat=True)
    # horse head: a long wedge, refined muzzle, small pointed ear
    _p(c, [(38, by - 17), (43, by - 18), (47, by - 8), (47, by - 5), (43, by - 3), (39, by - 9)], grey)
    _p(c, [(45, by - 9), (48, by - 7), (48, by - 4), (45, by - 4)], ramp("#cdd1dc"))
    c.set(47, by - 6, hexc("#2a2a34"))
    c.line(44, by - 4, 47, by - 3, dk[0])
    _p(c, [(39, by - 17), (39, by - 22), (42, by - 18)], grey)
    c.set(40, by - 19, mane[4])
    c.set(43, by - 13, hexc("#1a1a24")); c.set(43, by - 14, W)
    # rune marks on the flank
    c.line(21, by - 3, 21, by + 2, rune); c.line(21, by - 3, 23, by - 1, rune); c.line(23, by - 1, 21, by, rune)
    c.line(27, by - 2, 29, by + 2, rune); c.line(29, by - 2, 27, by + 2, rune)
    c.line(14, by - 1, 14, by + 3, rune); c.line(12, by, 16, by, rune)
    return finish(c, 0.34)


ENEMIES = {
    "draugr": (enemy_draugr, 3), "troll": (enemy_troll, 3), "jotunn": (enemy_jotunn, 3), "odins_raven": (enemy_raven, 4),
    "warg": (enemy_warg, 3), "valkyrie": (enemy_valkyrie, 4), "ratatoskr": (critter_ratatoskr, 7), "sleipnir": (critter_sleipnir, 7),
}
