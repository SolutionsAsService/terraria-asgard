#!/usr/bin/env python3
"""norse_sheet.py KEY[,KEY...] OUT.png : render Norse sprites from the registry at 4x (colour), as flat silhouettes and at 1x, for the gdada Art checks.
Keys: an enemy key (all frames), boss:<key> (frames 0 and 2, at the content size), an item key (items), tile:<key>, proj:<key>.
Usage from the repo root: python3 tools/norse_sheet.py draugr,troll /tmp/x.png   (add --content to take sizes from content/npcs.json)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "shadwtmod"))
from tlib import norse_reg, psprite as ps  # noqa: E402

def sil(c):
    o = ps.Canvas(c.w, c.h)
    for i, p in enumerate(c.px):
        if p[3] > 0:
            o.px[i] = (255, 255, 255, 255)
    return o

def main():
    keys, out = sys.argv[1].split(","), sys.argv[2]
    root = Path(__file__).resolve().parent.parent
    npcs = {n["id"].lower(): n for n in json.load(open(root / "content/npcs.json"))}
    rows = []
    for k in keys:
        cells = []
        if k.startswith("boss:"):
            kk = k[5:]
            n = npcs.get(kk, {"size": [120, 90]})
            cells = [norse_reg.BOSSES[kk](i, *n["size"]) for i in (0, 1, 2, 3)]
        elif k.startswith("tile:"):
            cells = [norse_reg.TILES[k[5:]]()]
            t = cells[0]; big = ps.Canvas(48, 48)
            for a in range(3):
                for b in range(3):
                    big.paste(t, a * 16, b * 16)
            cells = [big]
        elif k.startswith("proj:"):
            cells = [norse_reg.PROJ[k[5:]]({"id": k[5:], "palette": "sun"})]
        elif k in norse_reg.ENEMIES:
            fn, n = norse_reg.ENEMIES[k]
            cells = [fn(i) for i in range(n)]
        else:
            cells = [norse_reg.ITEMS[k]({"id": k, "palette": "gold", "accent": "gold"})]
        rows.append(cells)
    sc = 4
    pad = 8
    W = max(sum(c.w * sc + pad for c in r) + sum(c.w + pad for c in r) + sum(c.w * sc + pad for c in r) for r in rows) + pad
    H = sum(max(c.h for c in r) * sc + pad for r in rows) + pad
    W = min(W, 2600)
    canvas = ps.Canvas(W, H)
    for i in range(W * H):
        canvas.px[i] = (44, 52, 90, 255)
    y = pad
    for r in rows:
        x = pad
        for variant in ("col", "sil", "one"):
            for c in r:
                if variant == "one":
                    canvas.paste(c, x, y + (max(cc.h for cc in r) * sc - c.h) // 2); x += c.w + pad
                else:
                    cc = (c if variant == "col" else sil(c)).scaled(sc)
                    canvas.paste(cc, x, y); x += cc.w + pad
        y += max(c.h for c in r) * sc + pad
    canvas.save(out)
    print("wrote", out, f"{W}x{H}")

main()
