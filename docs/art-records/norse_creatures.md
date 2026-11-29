# Decision records: norse_creatures (tools/shadwtmod/tlib/norse_creatures.py)

All eight are drawn from primitives (art.py), facing right, one light from the upper left, finished with sprites2.finish. No near-twin flags.

## Draugr 36x52 (3 frames)
Marks: rusted horned nasal helm (one horn snapped), round plank shield with iron rim and boss, fur mantle in tatters, rotten mail over bare curved ribs and spine, blue-grey skin, pale glowing eye, notched axe.
Silhouette: slim gaunt body, long axe haft and head breaking the outline left, round shield bulge right. Outline-breaker: the raised axe. Walk: leg scissor, body drop, hem sway.

## Troll 44x58 (3 frames)
Marks: stooped hump with moss and lichen patches, long dragging arm to the ground, big nose, underbite and two tusks, leaf ear, tattered hide kilt, tree-trunk club held upright (cut end, branch stubs, knot).
Silhouette: hump back, low forward head, club as the tall right edge. Outline-breaker: the club. Walk: stride, body drop, knuckle arm.

## Jotunn 48x68 (3 frames)
Marks: ice-blue skin, icicle-braided beard, ice crown shards, rime-frosted fur mantle with ragged hem, blue rune tattoos on chest and arm, fur boots, crystalline ice maul on a dark haft.
Silhouette: the tallest, broad shoulders, maul head as a T-shape on the right. Outline-breaker: the maul and crown shards.

## Odin's Raven 34x30 (4 flyer frames)
Marks: black feathers with a blue-green sheen band, heavy beak, one glinting eye, forked tail, tucked claws. Flap: up, up-back, down-back, flat; far wing darker.
Outline-breaker: the wing, rotated through the stroke.

## Warg 52x34 (3 frames)
Marks: huge black wolf, jagged hackle ridge, pale scars on flank and muzzle, glowing eyes, bared fangs, open jaw. Walk: near and far legs in opposition with bent hocks, jaw opens on the stride.
Outline-breaker: hackles and ear.

## Valkyrie 44x46 (4 flyer frames)
Marks: gold winged helm, gold breastplate, white tunic, blue cloak streaming back, round white-and-gold shield with blue boss, spear across, feathered wings beating (gaps between feathers).
Outline-breaker: the spear and wing fan.

## Ratatoskr 26x20 (7 critter frames)
Marks: russet squirrel, oversized crescent tail curling over the back, ear tufts, rune-carved acorn in the paws. Hop: body drops a pixel, tail tip sways, hind foot swings.
Outline-breaker: the tail plume.

## Sleipnir 48x40 (7 critter frames)
Marks: grey horse, EIGHT legs (near set lighter, far set darker, offset), pale flowing mane and tail, blue rune marks on flank and haunch, clean wedge horse head with nostril and pointed ear.
Walk: each leg on its own phase, hooves dark. Outline-breaker: the arched neck, head and eight-leg fence.

## Round 2 (2026-11-29): unify and redo four
Style for all eight: three flat bands per material (`ramp` here returns shade/base/light, no gradient, no near-white highlight), one flat 1 px outline colour, no texture, rim, chip or sparkle, isolated pixels deleted, and ONE palette per creature shared by every frame (`_unify`, median cut to 19: draugr 19, troll 18, jotunn 18, raven 14, warg 17, valkyrie 17, ratatoskr 17, sleipnir 14; 0 semi-transparent pixels). Metric: 0 of 8 near twins.
- Draugr now 40x56 (hitbox follows): a 15 px head, a domed rust helm with brim and nasal bar, a pale face with one glowing eye and a grim mouth, one horn, one snapped; rib arcs round a spine under iron mail; plank shield; notched axe is the outline-breaker. Walk: leg scissor + bob.
- Valkyrie now 48x50: a 13 px face under a gold helm with ONE upright feather, two scalloped wings (white near, pale-blue far) rotated 232/205/160/205 deg, gold breastplate, small round shield low, spear thrust forward past the shield. Outline-breakers: wing fan and spear.
- Raven now 40x34: blue-black body, heavy pale beak, forked tail, ONE wing polygon with fingered tips in a lighter blue than the body (up / up-back / down / level); sheen is two pixels.
- Sleipnir now 64x46: warm grey, long barrel, arched neck with a pale crest mane, wedge head with pale muzzle and one ear, tail; eight legs = near four (light, thick) and far four (dark, thin, offset 4-5 px, other phase), forehand set 6 px right of the hindquarters so the legs do not merge.
- Warg, Troll, Jotunn, Ratatoskr: art unchanged, restyled by the shared bands/outline/palette only.
