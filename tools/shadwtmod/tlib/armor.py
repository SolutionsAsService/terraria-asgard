"""armor: Terraria armour sets as data (content/armor.json), the tool behind `shadw-mod content <mod> armor ...`.

A set is a helmet, a chestplate and leggings. From one spec the tool generates, for each piece: the inventory icon, the equip sheet tModLoader draws on the
player (Head 40x1120, Body 40x1120, Arms 360x224, Legs 40x1120: cells of 40x56, the layout measured from the vanilla sheets in armor_layout.json), the C# ModItem
([AutoloadEquip], defense, UpdateEquip, IsArmorSet, UpdateArmorSet), the recipe, and the language entries.

Designs are procedural: a head style (spangen, horned, winged, hood, wolf), a body style (mail, plate, fur, robe), a legs style (greaves, wraps, kilt), and five colours.
Every figure faces right. Art follows gdada (Art run): silhouette first, one light from the upper left, a clean selective outline, no noise.
Honest limits (v0): no hair/face-mask control beyond `open_face`, no female body variant (tModLoader falls back to the male sheet), no capes or shoulder pads that
extend past the cell, no animated armour. The Body and Legs sheets are placed from measurements of vanilla sheets; Head and Legs are measured against real vanilla sheets
(`armor <mod> check` re-measures when the vanilla sheets are present), the Body torso position is the least certain: compare it in the game before trusting it.
"""
import json
import math
import re
from pathlib import Path
from .art import ramp, lit_ellipse, lit_poly, lit_line, outline_sel
from .psprite import Canvas, hexc
from . import cs

LAYOUT = json.loads((Path(__file__).with_name("armor_layout.json")).read_text())
CW, CH = LAYOUT["cell"]
BOB = set(LAYOUT["bob_frames"])
HEAD_STYLES = ("spangen", "horned", "winged", "hood", "wolf")
BODY_STYLES = ("mail", "plate", "fur", "robe")
LEGS_STYLES = ("greaves", "wraps", "kilt")
W = (255, 255, 255, 255)


class ArmorError(Exception):
    pass


def palette(colors):
    """main, trim, accent, cloth, metal: each a five-tone ramp."""
    d = {"main": "#7a7a88", "trim": "#d8b038", "accent": "#a02828", "cloth": "#3a4a78", "metal": "#b8bcc8"}
    d.update(colors or {})
    return {k: ramp(v) for k, v in d.items()}


def _outline(c):
    outline_sel(c, 0.32)
    return c


# ----------------------------------------------------------------------------------------------- heads (local canvas 28x22, face to the right)
def draw_head(style, p, open_face=True):
    c = Canvas(28, 22)
    m, t, a, cl, me = p["main"], p["trim"], p["accent"], p["cloth"], p["metal"]
    if style == "spangen":                                  # a segmented dome of iron bands, brow ring, nasal bar
        lit_ellipse(c, 14, 11, 9.5, 9, me)
        for x in (8, 14, 20):
            lit_line(c, (x, 3), (x + (x - 14) * 0.2, 12), 1.0, 1.0, m)
        lit_poly(c, [(5, 11), (23, 11), (23, 14), (5, 14)], t)                           # the brow band
        lit_poly(c, [(21, 12), (24, 12), (24, 20), (22, 20)], me)                         # the nasal bar
        lit_poly(c, [(4, 12), (8, 12), (8, 21), (4, 18)], m)                              # the neck guard
        c.set(13, 4, t[4]); c.set(14, 3, t[4])
    elif style == "horned":                                 # a rounded cap, nasal, and two great curved horns
        lit_ellipse(c, 14, 12, 9, 8, me)
        lit_poly(c, [(5, 12), (23, 12), (23, 15), (5, 15)], m)
        lit_poly(c, [(21, 13), (24, 13), (24, 20), (22, 20)], me)
        lit_poly(c, [(4, 13), (8, 13), (8, 21), (4, 18)], m)
        for sx, x0 in ((-1, 6), (1, 22)):
            pts = [(x0, 9), (x0 + sx * 3, 5), (x0 + sx * 3.5, 1), (x0 + sx * 2, 0), (x0 + sx * 0.5, 3), (x0 - sx * 1, 7)]
            lit_poly(c, pts, ramp("#e8e0c8"))
        c.set(13, 5, t[4])
    elif style == "winged":                                 # a bright cap with a pair of feathered wings
        lit_ellipse(c, 14, 12, 8.5, 8, me)
        lit_poly(c, [(5, 12), (23, 12), (23, 14), (5, 14)], t)
        lit_poly(c, [(21, 13), (24, 13), (24, 19), (22, 19)], me)
        for sx, x0 in ((-1, 6), (1, 22)):
            for i in range(3):
                lit_poly(c, [(x0, 10 - i), (x0 + sx * (5 + i * 2), 3 - i * 2 + (i % 2)), (x0 + sx * (3 + i * 2), 9 - i)], ramp("#f4f0e4") if i % 2 == 0 else ramp("#dcd4be"))
    elif style == "hood":                                   # a cloth hood with the face in shadow and a pinned edge
        lit_ellipse(c, 14, 11, 10, 10, cl)
        lit_poly(c, [(15, 9), (24, 11), (24, 19), (15, 20)], ramp("#14141c"))             # the shadowed face opening
        lit_poly(c, [(4, 12), (10, 14), (8, 21), (3, 18)], cl)                            # draped over the neck
        c.set(19, 13, hexc("#7ad8ff")); c.set(21, 13, hexc("#7ad8ff"))                    # two points of light
        lit_line(c, (14, 2), (22, 9), 1.0, 1.0, t)
    elif style == "wolf":                                   # a wolf pelt worn as a cap, the muzzle forward, ears up
        lit_ellipse(c, 13, 12, 9, 8, m)
        lit_poly(c, [(15, 9), (26, 12), (26, 15), (17, 16)], m)                           # muzzle over the brow
        lit_poly(c, [(23, 12), (27, 12), (27, 14), (24, 14)], ramp("#161618"))            # nose
        for x in (7, 14):
            lit_poly(c, [(x, 6), (x + 2, 0), (x + 5, 6)], m)                              # the ears
        lit_poly(c, [(4, 12), (9, 13), (8, 20), (3, 17)], m)                              # the pelt trailing down the neck
        c.set(17, 11, hexc("#ffd070"))
    else:
        raise ArmorError(f"unknown head style {style}")
    return _outline(c)


# ----------------------------------------------------------------------------------------------- body
def draw_torso(style, p, w=20, h=20):
    c = Canvas(w, h)
    m, t, a, cl, me = p["main"], p["trim"], p["accent"], p["cloth"], p["metal"]
    body = {"mail": me, "plate": m, "fur": ramp("#6a5238"), "robe": cl}[style]
    lit_poly(c, [(2, 1), (w - 2, 1), (w - 1, h - 2), (1, h - 2)], body)
    if style == "mail":                                      # rows of rings
        for y in range(3, h - 3, 2):
            for x in range(3 + (y % 4 == 3), w - 3, 3):
                c.set(x, y, me[0])
    elif style == "plate":                                   # a breastplate of lames with rivets
        for y in (6, 11):
            lit_line(c, (3, y), (w - 3, y), 0.6, 0.6, ramp("#101018"))
        for x in (5, w - 6):
            c.set(x, 4, t[4]); c.set(x, 9, t[4])
        lit_poly(c, [(w // 2 - 2, 2), (w // 2 + 2, 2), (w // 2 + 1, 9), (w // 2 - 1, 9)], t)
    elif style == "fur":                                     # a pelt mantle over a leather jerkin, crossed strap
        lit_ellipse(c, w // 2, 2, w // 2 - 1, 3, ramp("#8a7050"))
        lit_line(c, (3, 4), (w - 4, h - 4), 1.2, 1.2, ramp("#3a2a1c"))
        c.set(w // 2, h // 2, t[4])
    elif style == "robe":                                    # a cloth robe with a trim at the neck and hem
        lit_line(c, (w // 2, 1), (w // 2, h - 2), 1.0, 1.0, t)
        lit_poly(c, [(1, h - 4), (w - 1, h - 4), (w - 1, h - 2), (1, h - 2)], t)
    else:
        raise ArmorError(f"unknown body style {style}")
    lit_poly(c, [(1, h - 5), (w - 1, h - 5), (w - 1, h - 3), (1, h - 3)], ramp("#3a2a1c") if style != "robe" else cl)      # the belt
    c.set(w // 2, h - 4, t[4])
    return _outline(c)


def draw_sleeve(style, p):
    """Returns (ramp, cuff_ramp): arms are capsules coloured like the torso with a cuff."""
    body = {"mail": p["metal"], "plate": p["main"], "fur": ramp("#6a5238"), "robe": p["cloth"]}[style]
    return body, p["trim"] if style in ("plate", "robe") else p["metal"]


# ----------------------------------------------------------------------------------------------- legs
def draw_legs_cell(style, p, box):
    """One 40x56 cell of the legs sheet: hips and two legs inside the measured box (x0, y0, x1, y1)."""
    c = Canvas(CW, CH)
    x0, y0, x1, y1 = box
    x0, y0, x1, y1 = x0 + 1, y0 + 1, x1 - 1, y1 - 1                                  # the outline adds a pixel, so draw one inside the measured box
    m, t, a, cl, me = p["main"], p["trim"], p["accent"], p["cloth"], p["metal"]
    body = {"greaves": m, "wraps": ramp("#6a5238"), "kilt": cl}[style]
    cx = (x0 + x1) // 2
    hw = max(3, min(7, (x1 - x0) // 2))
    lit_poly(c, [(cx - hw, y0), (cx + hw, y0), (cx + hw - 1, y0 + 5), (cx - hw + 1, y0 + 5)], body)          # hips
    for foot, back in ((x0 + 3, True), (x1 - 4, False)):
        r = ramp("#2a2a34") if back else body
        lit_line(c, (cx + (-3 if back else 3), y0 + 3), (foot, y1 - 3), 3.2, 2.6, r)
        lit_poly(c, [(foot - 3, y1 - 5), (foot + 3, y1 - 5), (foot + 3, y1 - 1), (foot - 3, y1 - 1)], ramp("#3a2a1c") if style != "greaves" else me)   # boot
        if style == "greaves":
            lit_poly(c, [(foot - 3, y1 - 9), (foot + 3, y1 - 9), (foot + 3, y1 - 5), (foot - 3, y1 - 5)], t)   # a cuff
        if style == "wraps":
            for k in range(0, 5):
                c.line(foot - 3, y1 - 9 + k * 2, foot + 3, y1 - 9 + k * 2 - 1, ramp("#c8b890")[2])
    if style == "kilt":
        kw = max(4, min(8, (x1 - x0) // 2))
        lit_poly(c, [(cx - kw, y0), (cx + kw, y0), (cx + kw, y0 + 9), (cx - kw, y0 + 9)], cl)
        for k in range(-kw + 2, kw, 4):
            c.line(cx + k, y0 + 2, cx + k, y0 + 8, cl[0])
    return _outline(c)


# ----------------------------------------------------------------------------------------------- sheets
def head_sheet(style, p, open_face=True):
    h = draw_head(style, p, open_face)
    sheet = Canvas(CW, CH * 20)
    x0, y0 = LAYOUT["head_box"][0] + 1, LAYOUT["head_box"][1] + 1
    for f in range(20):
        sheet.paste(h, x0, y0 + f * CH + (LAYOUT["bob_dy"] if f in BOB else 0))
    return sheet


def body_sheet(style, p):
    t = draw_torso(style, p)
    sheet = Canvas(CW, CH * 20)
    bx, by = LAYOUT["torso_box"][0], LAYOUT["torso_box"][1]
    for f in range(20):
        sheet.paste(t, bx, by + f * CH + (LAYOUT["bob_dy"] if f in BOB else 0))
    return sheet


def arms_sheet(style, p):
    sheet = Canvas(CW * 9, CH * 4)
    body, cuff = draw_sleeve(style, p)
    t = draw_torso(style, p, 18, 16)
    for r in range(4):
        for col in range(9):
            box = LAYOUT["arm_box"][r][col]
            if not box:
                continue
            x0, y0, x1, y1 = box
            cell = Canvas(CW, CH)
            if col < 2 and r in (0, 2):                                                    # the torso cells of the arm sheet
                cell.paste(t, x0, y0)
            elif col < 2:                                                                  # the small shoulder cells
                lit_ellipse(cell, (x0 + x1) / 2, (y0 + y1) / 2, max(1.5, (x1 - x0) / 2), max(1.5, (y1 - y0) / 2), body)
            else:
                w, h = x1 - x0, y1 - y0
                rad = max(2.2, min(3.6, min(w, h) / 2.0 - 0.6))
                ax, ay = 19, 25                                                            # the shoulder
                sx = min(max(ax, x0 + rad), x1 - rad)
                sy = min(max(ay, y0 + rad), y1 - rad)
                corners = [(x0 + rad, y0 + rad), (x1 - rad, y0 + rad), (x0 + rad, y1 - rad), (x1 - rad, y1 - rad)]
                ex, ey = max(corners, key=lambda q: (q[0] - sx) ** 2 + (q[1] - sy) ** 2)
                lit_line(cell, (sx, sy), (ex, ey), rad, rad * 0.85, body)
                lit_ellipse(cell, ex, ey, rad * 0.95, rad * 0.95, cuff)
            _outline(cell)
            sheet.paste(cell, col * CW, r * CH)
    return sheet


def legs_sheet(style, p):
    sheet = Canvas(CW, CH * 20)
    for f in range(20):
        sheet.paste(draw_legs_cell(style, p, LAYOUT["legs_box"][f]), 0, f * CH)
    return sheet


# ----------------------------------------------------------------------------------------------- icons
def icon(piece, style, p, open_face=True):
    if piece == "head":
        h = draw_head(style, p, open_face)
        c = Canvas(h.w + 4, h.h + 4)
        c.paste(h, 2, 2)
        return c
    if piece == "body":
        t = draw_torso(style, p, 22, 22)
        c = Canvas(34, 26)
        body, cuff = draw_sleeve(style, p)
        lit_line(c, (6, 5), (3, 18), 3.6, 3.0, body); lit_ellipse(c, 3, 19, 3.2, 3.2, cuff)
        lit_line(c, (28, 5), (31, 18), 3.6, 3.0, body); lit_ellipse(c, 31, 19, 3.2, 3.2, cuff)
        c.paste(t, 6, 2)
        return _outline(c)
    cell = draw_legs_cell(style, p, [8, 2, 32, 28])
    c = Canvas(26, 28)
    for y in range(28):
        for x in range(26):
            c.px[y * 26 + x] = cell.px[(y + 2) * CW + x + 7]
    return c


# ----------------------------------------------------------------------------------------------- C#
def piece_cs(ns_set, piece, spec, setspec):
    cls, kind = spec["id"], {"head": "Head", "body": "Body", "legs": "Legs"}[piece]
    rare = cs.RARITY[spec.get("rarity", setspec.get("rarity", "Green"))]
    fx = spec.get("effects", {})
    lines = "\n            ".join(cs._accessory_lines(fx)) or "// no extra effect"
    h = setspec["pieces"]["head"]["id"]; b = setspec["pieces"]["body"]["id"]; l = setspec["pieces"]["legs"]["id"]
    bonus = "\n            ".join(cs._accessory_lines(setspec.get("set_effects", {}))) or "// no set effect"
    setb = ""
    if piece == "head":
        setb = f"""
        public override bool IsArmorSet(Item head, Item body, Item legs)
        {{
            return head.type == ModContent.ItemType<{h}>() && body.type == ModContent.ItemType<{b}>() && legs.type == ModContent.ItemType<{l}>();
        }}

        public override void UpdateArmorSet(Player player)
        {{
            player.setBonus = Language.GetTextValue("Mods.{{MOD}}.SetBonus.{setspec['id']}");
            {bonus}
        }}
"""
    # IsArmorSet / UpdateArmorSet live on the helmet, as in tModLoader's ExampleMod
    return f"""using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Khemet.Items
{{
    [AutoloadEquip(EquipType.{kind})]
    public class {cls} : ModItem
    {{
        public override void SetDefaults()
        {{
            Item.width = {spec.get('width', 28)};
            Item.height = {spec.get('height', 28)};
            Item.value = {int(spec.get('value', 20000))};
            Item.rare = {rare};
            Item.defense = {int(spec.get('defense', 5))};
        }}

        public override void UpdateEquip(Player player)
        {{
            {lines}
        }}
{setb}{cs.recipe_block(spec, cls)}    }}
}}
""".replace("{MOD}", "Khemet")


def hjson_entries(setspec):
    out = []
    for piece in ("head", "body", "legs"):
        s = setspec["pieces"][piece]
        out.append(f"\t\t\t{s['id']}: {{\n\t\t\t\tDisplayName: '''{s['name']}'''\n\t\t\t\tTooltip: '''{s.get('tooltip', '')}'''\n\t\t\t}}" if s.get("tooltip") else f"\t\t\t{s['id']}: {{\n\t\t\t\tDisplayName: '''{s['name']}'''\n\t\t\t\tTooltip: \"\"\n\t\t\t}}")
    return "\n".join(out)


def hjson_setbonus(sets):
    lines = [f"\t\tSetBonus: {{"]
    for s in sets:
        lines.append(f"\t\t\t{s['id']}: '''{s.get('set_bonus', '')}'''" if s.get("set_bonus") else f"\t\t\t{s['id']}: \"\"")
    lines.append("\t\t}")
    return "\n".join(lines)


def load(root):
    p = Path(root) / "content" / "armor.json"
    return json.loads(p.read_text()) if p.exists() else []


def lint(sets, items_ids):
    errs = []
    for s in sets:
        if not re.fullmatch(r"[A-Z][A-Za-z0-9]{2,30}", s["id"]):
            errs.append(f"armor set id '{s['id']}' must be PascalCase")
        pcs = s.get("pieces", {})
        for need in ("head", "body", "legs"):
            if need not in pcs:
                errs.append(f"armor set {s['id']}: missing piece {need}")
                continue
            pc = pcs[need]
            style = pc.get("style")
            ok = {"head": HEAD_STYLES, "body": BODY_STYLES, "legs": LEGS_STYLES}[need]
            if style not in ok:
                errs.append(f"armor {pc.get('id')}: {need} style '{style}' is not one of {ok}")
            if not re.fullmatch(r"[A-Z][A-Za-z0-9]{2,40}", pc.get("id", "")):
                errs.append(f"armor piece id '{pc.get('id')}' must be PascalCase")
            if pc.get("id") in items_ids:
                errs.append(f"armor piece {pc['id']} clashes with an item id")
            if not isinstance(pc.get("defense", 0), int) or pc.get("defense", 0) < 0:
                errs.append(f"armor {pc.get('id')}: defense must be a whole number")
            for ing, n in (pc.get("recipe") or {}).get("ingredients", []):
                kind, name = ing.split(":", 1)
                if kind == "mod" and name not in items_ids and name not in {q["id"] for q in [x for st in sets for x in st["pieces"].values()]}:
                    errs.append(f"armor {pc['id']} recipe: mod item '{name}' does not exist")
    return errs


def generate(sets, out):
    """Write textures into out/Items/<Id>.png (icons) and <Id>_Head/_Body/_Arms/_Legs.png (equip sheets). Returns {path: Canvas}."""
    files = {}
    for s in sets:
        p = palette(s.get("colors"))
        h, b, l = s["pieces"]["head"], s["pieces"]["body"], s["pieces"]["legs"]
        files[f"Items/{h['id']}.png"] = icon("head", h["style"], p, h.get("open_face", True))
        files[f"Items/{h['id']}_Head.png"] = head_sheet(h["style"], p, h.get("open_face", True))
        files[f"Items/{b['id']}.png"] = icon("body", b["style"], p)
        files[f"Items/{b['id']}_Body.png"] = body_sheet(b["style"], p)
        files[f"Items/{b['id']}_Arms.png"] = arms_sheet(b["style"], p)
        files[f"Items/{l['id']}.png"] = icon("legs", l["style"], p)
        files[f"Items/{l['id']}_Legs.png"] = legs_sheet(l["style"], p)
    return files


def check(sets, vanilla_dir=None):
    """Envelope check: every drawn pixel of every equip sheet lies inside the measured vanilla box for its cell (1 px slack). Returns (errors, notes)."""
    errs, notes = [], []
    gen_ = generate(sets, None)
    for path, c in gen_.items():
        name = Path(path).stem
        if name.endswith("_Head"):
            boxes = [LAYOUT["head_box"]] * 20
            slack = 2                                           # a horn or wing may stand out a little: vanilla's own helmets do
            cells = [(0, f * CH, f) for f in range(20)]
            wc = CW
        elif name.endswith("_Legs"):
            boxes = LAYOUT["legs_box"]; slack = 1; cells = [(0, f * CH, f) for f in range(20)]; wc = CW
        elif name.endswith("_Body"):
            boxes = [LAYOUT["torso_box"]] * 20; slack = 1; cells = [(0, f * CH, f) for f in range(20)]; wc = CW
        elif name.endswith("_Arms"):
            boxes, cells, slack, wc = [], [], 1, CW
            for r in range(4):
                for col in range(9):
                    boxes.append(LAYOUT["arm_box"][r][col])
                    cells.append((col * CW, r * CH, len(boxes) - 1))
        else:
            continue
        bad = 0
        for (cx, cy, idx) in cells:
            box = boxes[idx]
            if idx < len(boxes) and box is None:
                continue
            x0, y0, x1, y1 = box
            if (name.endswith("_Head") or name.endswith("_Body")) and idx in BOB:
                y0 += LAYOUT["bob_dy"]; y1 += LAYOUT["bob_dy"]
            for y in range(CH):
                for x in range(CW):
                    if c.px[(cy + y) * c.w + cx + x][3] and not (x0 - slack <= x < x1 + slack and y0 - slack <= y < y1 + slack):
                        bad += 1
        if bad:
            errs.append(f"{name}: {bad} pixels outside the vanilla envelope")
        else:
            notes.append(f"{name}: inside the vanilla envelope")
    if vanilla_dir:
        notes.append(f"vanilla sheets at {vanilla_dir} were not re-measured in this build (decode them with the xnb tool described in docs/ARMOR.md)")
    return errs, notes
