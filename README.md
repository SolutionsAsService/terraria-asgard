# Asgard for Terraria

The Norse world in Terraria (tModLoader), ported from the Minecraft mod
[minecraft-asgard](https://github.com/SolutionsAsService/minecraft-asgard). Built with the SHADW modding stack
([shadw-modding](https://github.com/SolutionsAsService/shadw-modding), adapter `terraria-tmodloader`); content is data in `content/*.json`.

## What is in it (v0.3.0)

| | |
|---|---|
| Relics | Mjölnir (hammer, bonus vs draugr and frost giants), Gungnir (spear), Gjallarhorn (speed and crit), Staff of Storms (Thor's Bolt), Skadi's Hunting Bow, Draugr Blade |
| Accessories | Odin's Raven Charm, Bifrost Sandals, Tyr's Oathshield, Heimdall's Eye, Freyr's Totem, Odin's Mantle, Gleipnir Fragment |
| Draughts | Ten god potions with their own buffs: Thor's Valor, Aegis of Frigg, Bifrost Spark, All-Father's Eye, Hall Mead, Trickster's Draught, Blessing of Yggdrasil, Mimir's Knowledge, Tyr's Courage, Freyr's Blessing |
| Materials | Thunder Iron, Rune Stone, Heartwood, Sacred Root, Yggdrasil Sap and Fruit, World Tree Leaf, Rainbow Shard, Mimir Glass, Spindle Thread, Serpent Scale, Troll Hide, Frost Giant Tear |
| Creatures | Draugr, Troll, Jötunn, Warg, Valkyrie, Odin's Raven, Ratatoskr and Sleipnir (passive critters), and four bosses, each with a summon item and treasure bag: **Fenrir** (Broken Chain), **Nidhögg** (Gnawed Root), **Surtr** (Muspel Brand), **Hel** (Hel's Summons) |
| World | **Yggdrasil** (a 75-wide, 90-tall hollow world tree with a rope climb, branches, a crown hall and a root well), **Valhalla Hall** (surface temple) and **Hel's Hollow** (underground labyrinth); nine Norse tile types |

Five armour sets (Draugr, Warg Hunter's, Einherjar, Valkyrie, Helheim Shroud) from `content/armor.json`, 49 synthesised sounds (99 wav files; 37 of them have 2 to 3 numbered variants the game picks from at random, with `Volume` and `MaxInstances` set, as Calamity does; `content/sounds.json`) for every weapon, summon, potion, creature and boss, and one boss theme each (gdada gdmusic scores in `content/music/`): "The Bound Wolf" (Fenrir, D phrygian), "Roots of Yggdrasil" (Nidhogg, F phrygian), "Muspelheim Burns" (Surtr, A harmonic minor) and "Niflheim" (Hel, B aeolian waltz). The original "Ragnarok" and an ambient "The Feast Hall" are kept in the music library, https://github.com/SolutionsAsService/terraria-music.
Not ported: offering altars (no interactive tiles; the god blessings are the ten potions), the Nine Realms as separate worlds, a Sleipnir mount (it is a passive critter).
A static site built from the mod's data is in `site/` (`python3 tools/build_site.py`, `python3 tools/check_site.py`); it is meant for https://terraria-asgard.shadw.app/ and is not deployed.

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


## Verification (2026-12-03, v0.3.0)

- **Real tModLoader 2026.10.3.1, dedicated server** (`tools/boot-test.sh` or gdada `tmod_test.py`): packages with 0 errors, loads, listens, and the log shows `PLACED ValhallaHall ... chests=5`, `PLACED HelsHollow ... chests=8`, `PLACED Yggdrasil ... chests=4`. Run again after the sounds and music were added.
- **Measured only:** `armor check` (5 sets inside the vanilla envelope), `preview/sfx-report.json` (49 sounds: length, loudness, clipping), `preview/music-report.json`, the stub compile, `tools/check_site.py`.
- **Unverified:** the sound variants, volumes and instance limits are unheard; how any sprite, armour piece, sound or the music looks and sounds in the game client (a dedicated server draws and plays nothing); boss balance; combat; multiplayer; the Sleipnir sprite is the roughest.
- **Not done this run:** new sprites (the 2026-11 round-2 art stands) and new content: the roster is already large (62 items, 8 creatures, 4 bosses, 3 structures); only generator sync, sounds, music, boot test, CI and the site were added.

**Multi-part bosses.** Nidhogg is a worm: a head leading a chain of 12 shootable coil segments (each wounds Nidhogg 2% when destroyed). Multi-part bosses are built and loaded in a server, never played. Fenrir's snapped Gleipnir chains are three shootable shackles on chain links.

## Ice world (world generation)

`content/mod.json` `ice` widens the snow biome (about 130 tiles each side), fills it 90 deep with snow and ice, and adds ice spires, frozen lakes, ice veins and frost caves. New blocks **Frost Brick** and **Rimestone** (hand-drawn 16x16 seamless tiles, `preview/ice-blocks.png`) build four snow structures: Frost Giant Hall, Jotun Watchtower, Iceborn Drakkar on the surface, and three Fimbul Crypts (buried vaults, two chests each) under the ice.

Rung reached: built and loaded in a real tModLoader server (seed 7, small world); `ICE old=1047..1420 new=917..1550` logged, all 14 structures placed with full chests, none overlapping; `preview/ice-box.png` is a map render of the saved world. Never walked in a client; ice shapes, lake and spire look, and loot balance are unjudged. Minecraft translations of the new ice structures are not made yet.
