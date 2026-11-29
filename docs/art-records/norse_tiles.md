# Decision record: norse_tiles.py (tiles and projectiles)

All tiles: 16x16, every coordinate taken mod 16 (periodic by construction, L29), checked 3x3 with `norse_sheet.py tile:<key>`. Five-tone hue-shifted ramps
(`art.ramp`), light from the upper left, hard bands, no speckle (L42).

## Tiles (source marks / read / the one odd thing)
- rune_stone_brick: cold blue-grey ashlar, two courses offset by half (L29); a worn Thurisaz rune (stave + triangle, one stroke chipped) cut into the top-course bricks; chipped corner.
- valhalla_gold: gold-trimmed hall stone: bevelled gold bars with studs above and below a slate field, and a two-strand braid (sine, period 16) that crosses over/under at x=0 and x=8.
- carved_rune: Borre-style ring chain: a ring at the centre plus four quarter rings at the corners, interlocked with alternating over/under (8 crossings), a lit boss at the knot centre.
- asgard_timber: two hewn boards per tile with butt joints half a board apart, wavy grain, two wooden pegs per joint.
- asgard_shingle: dragon-scale roof: verdigris scales, upper scales overlay lower, bronze edge-light on the upper-left rims only.
- rune_moss: cobble lumps (periodic Voronoi) with a ragged moss cap and one tiny glowing teal rune.
- yggdrasil_bark: four furrowed ridges that step sideways over a band (a crack, not a wobble) with golden rune veins in two grooves.
- world_tree_leaves: eight overlapping lit lumps painted back to front (L28), gold with orange-brown shade.
- hel_stone: near-black blue slabs with pale frost cracks; one fissure is periodic, a fork exits the bottom and re-enters the top.

## Projectiles (all face right; bright core; one outline-breaker)
| key | size | silhouette plan | breaker |
|---|---|---|---|
| thor_bolt | 36x20 | thin forked zig-zag, white core in a blue sheath | the two forks and loose sparks |
| fenrir_howl | 40x28 | wolf head (tall ears, long muzzle, fangs) at the left, two separate crescent waves leaving the jaws | the ears and crescent tips |
| frost_shard | 26x14 | long hexagonal crystal, lit upper facet, shaded lower, white core line | two small shards trailing behind |
| fenrir_rock | 24x22 | jagged boulder with lit plane, cleft and dark chip | flying chips |
| nidhogg_venom | 30x22 | green glob with a tail to the left, scalloped bite taken from the top, lime core | the drip and the detached droplet |
| surtr_flame | 38x24 | fireball head at the right, four tongues trailing left; red/orange/yellow/white layers | the tongue tips and embers |
| hel_wisp | 28x24 | pale blue ghost flame with tongues, a bone skull (sockets, nose, teeth) as the face | the rising flame tongues |

Note: canvases are larger than the content hitbox sizes (content/projectiles.json lists 14-22 px); the lead decides whether to let the hitbox follow the canvas.
Weakest: frost_shard (reads as a bullet at 1x), nidhogg_venom (leaf-like tail), world_tree_leaves (busy at 1x).
