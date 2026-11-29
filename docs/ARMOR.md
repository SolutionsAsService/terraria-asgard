# Terraria armour in the SHADW stack (`shadw-mod content <mod> armor`)

Armour sets are data: `content/armor.json`. One entry is a set of three pieces (helmet, chestplate, leggings). From it the tool writes the
inventory icons, the equip sheets tModLoader draws on the player, the C# `ModItem`s, the recipes and the language entries.

```
shadw-mod content <mod> armor list       the sets and their pieces
shadw-mod content <mod> armor check      every equip sheet stays inside the measured vanilla envelope, cell by cell
shadw-mod content <mod> armor preview    preview/armor.png: icons, then the worn figure at stand, walk and jump
shadw-mod content <mod> gen              also writes Items/<Piece>.cs, <Piece>.png, <Piece>_Head|_Body|_Arms|_Legs.png
```

## Spec

```json
{"id": "EinherjarArmor", "name": "Einherjar Armor", "rarity": "Pink",
 "colors": {"main": "#c8a038", "trim": "#fff0a0", "accent": "#b02828", "cloth": "#2a3a78", "metal": "#a8aeb8"},
 "set_bonus": "text shown on the tooltip", "set_effects": {"damage": 0.14, "life": 40},
 "pieces": {"head": {"id": "EinherjarHelm", "name": "...", "style": "horned", "defense": 14, "value": 60000, "effects": {"damage": 0.05}, "tooltip": "...", "recipe": {"ingredients": [["mod:RuneStone", 8]], "station": "vanilla:MythrilAnvil"}},
            "body": {"style": "plate", ...}, "legs": {"style": "greaves", ...}}}
```

Styles: head `spangen`, `horned`, `winged`, `hood`, `wolf`; body `mail`, `plate`, `fur`, `robe`; legs `greaves`, `wraps`, `kilt`. Effects are the accessory keys
(`life`, `mana`, `regen`, `speed`, `run_speed`, `jump`, `damage`, `crit`, `minions`, `no_fall`, `no_knockback`). The set bonus lives on the helmet's `IsArmorSet` /
`UpdateArmorSet`, as in tModLoader's ExampleMod. Add a style by writing one function in `tlib/armor.py` (the figure faces right) and listing it in the style tuple.

## Layout (measured, not guessed)

Equip sheets are cells of 40x56. Head, Body and Legs are 40x1120 (20 cells: stand, four item-use frames, jump, then two walk cycles). The Arms sheet is 360x224
(9 columns by 4 rows). `tlib/armor_layout.json` holds the numbers: the head moves up 2 px in frames 7, 8, 9, 14, 15, 16; the legs box per frame; the arm box per cell.
They were measured on 2026-11-29 from the vanilla sheets that ship in a tModLoader install (`Content/Images/Armor_Head_109`, `Armor_Legs_60/83/117`, `Armor_71/99/237`),
decoded with FNA's own XNB reader (an LZX XNB: header, then `LzxDecoder`; the decoded texture is RGBA). The JSON stores positions only, no vanilla art.

## What is verified, and what is not

- **Built:** the generated C# compiles against the real tModLoader (v2026.09.3.1) and the mod loads in a dedicated server with five sets present.
- **Checked by measurement:** `armor check` passes for the five Asgard sets (every drawn pixel inside the measured vanilla box for its cell, one pixel of slack).
- **Not verified:** how it looks on a player in the game. The Head and Legs boxes come from real vanilla sheets; the torso box and the arm capsules are placed from the
  arm sheet's boxes, because no vanilla 40x1120 body sheet ships in the install. Compare in a client before calling a set finished.
- **Limits (v0):** no female body variant (tModLoader falls back), nothing drawn outside the cell (no capes or big pauldrons), no animated armour, no face-mask control,
  five head styles and four body styles.

## Link to gdada

gdada's Mod run type uses this tool for armour (`dada/skills/gdada/references/shadw-stack.md`, "Terraria armour"). An armour set is an Art-run piece: silhouette first,
one light, the worn figure judged at stand/walk/jump and at 1x, graded by the person; the layout numbers and the envelope check are the host measurement.
