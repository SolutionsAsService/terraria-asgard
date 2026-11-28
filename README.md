# Asgard for Terraria

The Norse world in Terraria (tModLoader), ported from the Minecraft mod
[minecraft-asgard](https://github.com/SolutionsAsService/minecraft-asgard). Built with the SHADW modding stack
([shadw-modding](https://github.com/SolutionsAsService/shadw-modding), adapter `terraria-tmodloader`); content is data in `content/*.json`.

## What is in it (v0.2.0)

| | |
|---|---|
| Relics | Mjölnir (hammer, bonus vs draugr and frost giants), Gungnir (spear), Gjallarhorn (speed and crit), Staff of Storms (Thor's Bolt), Skadi's Hunting Bow, Draugr Blade |
| Accessories | Odin's Raven Charm, Bifrost Sandals, Tyr's Oathshield, Heimdall's Eye, Freyr's Totem, Odin's Mantle, Gleipnir Fragment |
| Draughts | Ten god potions with their own buffs: Thor's Valor, Aegis of Frigg, Bifrost Spark, All-Father's Eye, Hall Mead, Trickster's Draught, Blessing of Yggdrasil, Mimir's Knowledge, Tyr's Courage, Freyr's Blessing |
| Materials | Thunder Iron, Rune Stone, Heartwood, Sacred Root, Yggdrasil Sap and Fruit, World Tree Leaf, Rainbow Shard, Mimir Glass, Spindle Thread, Serpent Scale, Troll Hide, Frost Giant Tear |
| Creatures | Draugr, Troll, Jötunn, Warg, Valkyrie, Odin's Raven, Ratatoskr and Sleipnir (passive critters), and four bosses, each with a summon item and treasure bag: **Fenrir** (Broken Chain), **Nidhögg** (Gnawed Root), **Surtr** (Muspel Brand), **Hel** (Hel's Summons) |
| World | **Yggdrasil** (a 75-wide, 90-tall hollow world tree with a rope climb, branches, a crown hall and a root well), **Valhalla Hall** (surface temple) and **Hel's Hollow** (underground labyrinth); nine Norse tile types |

Not ported: armour (the adapter cannot make equip sheets yet), offering altars (it has no interactive tiles; the god blessings are the ten potions, brewed from the offerings), and the Nine Realms as separate worlds. Sleipnir is a passive critter, not a mount. Fenrir still uses the Cerberus sprite; every other creature and boss has its own Norse sprite, drawn for this mod (`tools/shadwtmod/tlib/norse.py`), and the Sleipnir sprite is the roughest of them.

## Use it

`dist/Asgard.tmod` is the built mod: drop it in tModLoader's `Mods` folder and enable it. To rebuild:

```sh
tools/install-tmodloader.sh                       # .NET 8 + headless tModLoader + build, into /opt
python3 tools/shadwtmod/tmod.py . gen|lint|check|preview
```

`Asgard/` is the generated tModLoader mod folder; copy it into `ModSources` to build in the game.

## Verification (2026-11-28, v0.2.0)

- `lint` ok; **real build** against tModLoader v2026.09.3.1 (`tModLoader.dll`, .NET 8.0.428): 0 errors, packaged `Asgard.tmod`.
- **Loaded in a real tModLoader dedicated server** (headless, Linux): mod loaded with no errors, a 4200 x 1200 world was generated with it,
  and the saved world contains `Yggdrasil`, `ValhallaHall`, `HelsHollow` and the mod's tiles. All three structures pass the blueprint reachability lint.
- This found a real bug the stub check could not: tModLoader's Hjson reader crashes on an empty `'''` string (buffs without a description).
  Fixed in the generator.
- **Not tested:** a client joining, combat, the boss fight, recipes in the crafting UI, the look of the structures in game, and multiplayer. The
  headless server has no Terraria game files, so nothing was rendered.
