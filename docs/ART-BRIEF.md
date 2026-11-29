# Art brief for the Asgard sprites (gdada Art + Colossus run, 2026-11-29)

Governing rules: gdada `sprite-lessons.md` L1-L49 and `colossus-lessons.md`. The ones that decide the work:
silhouette before colour; one outline-breaker per sprite; draw with primitives, never typed rows (L27); one light from the upper left;
give every piece its own silhouette (a metric flagged 51 of 62 items as near-twins because potions and materials shared one shape);
tie each piece to the Norse myth by 5 or 6 marks (L37), never a generic fantasy figure with a label; a prop needs a body 3 px wide and its own colour family (L12, L24);
patterns break with a curve (L13); no noise: texture is a clean band (L42); build rounded masses from overlapping circles with a lit rim (L28); a 1 px gap vanishes under the outline (L17).

## Style target: Terraria's own look
- 1 px dark outline (selective), five-tone hue-shifted ramps (shadows lean cool, lights lean warm), a specular pixel where something shines.
- Real Terraria sizes: weapons 32-56 px on the long side, accessories 24-34, potions about 20x30, bosses 100-200 px, enemies 30-70 px tall.
- Use `tlib/art.py` (`ramp`, `lit_ellipse`, `lit_poly`, `lit_line`, `outline_sel`, `specular`, `polish`), `tlib/sprites2.py` helpers (`R`, `W`, `finish`) and `tlib/psprite.py` (`Canvas`, `hexc`, `PALETTES`). You may add palettes in your own module.
- Free to write new helpers in your own module. Do not edit any other module.

## Registry (see tlib/norse_reg.py)
Your module exports a dict; the generator picks it up. Item, tile and projectile sprites are found by the snake_case of the content id
(`MjolnirHammer` -> `mjolnir_hammer`; read `content/items.json` for the exact ids). Enemies by lower_snake id. Bosses by `boss:<lowercase id>`.
- `norse_items.ITEMS` / `norse_world.ITEMS`: `{key: fn(item_spec) -> Canvas}`; any size; the hitbox follows the canvas.
- `norse_creatures.ENEMIES`: `{key: (fn(frame) -> Canvas, frames)}`; 3 frames for walkers (zombie layout: idle/step/step), 4 for flyers, 7 for critters (bunny layout).
  All frames the same size. The figure faces RIGHT (Terraria flips it).
- `norse_bosses.BOSSES`: `{key: fn(frame, w, h) -> Canvas}`; 4 frames, faces RIGHT; you choose the size: tell the lead the final w,h.
- `norse_tiles.TILES`: `{key: fn() -> 16x16 Canvas}` seamless (test tiled 3x3). `norse_tiles.PROJ`: `{key: fn(spec) -> Canvas}`.

## How to check your work (every step is required)
1. `python3 tools/norse_sheet.py KEY,KEY,... /tmp/claude-0/<name>.png` renders each sprite at 4x colour, as a flat silhouette, and at 1x. LOOK at the PNG (Read it). Judge silhouette-only first, then 1x, then colour.
2. `python3 tools/shadwtmod/tmod.py . metrics` prints area, bbox fill, enclosed gaps, colours and the nearest-silhouette distance. Items and enemies must have no NEAR-TWIN flag.
3. Redraw until each piece would earn an A from a person who has seen Terraria's own art: one clear idea, clean edges, a couple of deliberate details, no noise.
4. Write a short Decision Record per sprite (source myth marks; silhouette plan; the one outline-breaker) into `docs/art-records/<your-module>.md`.
5. Do not run `git`; the lead commits. Do not touch `content/`. Report: keys drawn, sizes, near-twin counts, what you consider weakest, and any new lesson worth adding to gdada's ledger (with evidence and a rule).
