# Art records: norse_world (potions, materials, summons, bags)

Module `tools/shadwtmod/tlib/norse_world.py`, 40 sprites, drawn from cell sets (ellipses, polygons, capsules, Beziers) lit upper-left with five-tone ramps, then a selective outline.
Rule used throughout: one silhouette per piece, five or six myth marks (L37), one outline-breaker (spout, spike, sparkle, leaf, bite, loop), no scatter noise (L42).

## Potions (each a different vessel; 16-34 px)
- ThorsValorPotion 26x30: storm. Round red flask, neck bent into a gold-collared horn mouth, white-gold lightning in the liquid. Breaker: the horn spout.
- AegisPotion 16x32: shield. Tall iron-strapped rune vial, steel-blue water, glowing Algiz rune. Breaker: the stopper cap on a narrow body.
- BifrostPotion 26x30: bridge. Conical phial, corked, curved rainbow bands in the liquid. Breaker: the cone and sparkles.
- AllFathersEyePotion 30x30: Odin's one eye. Almond flask with blue iris, pupil, red veins, gold stopper. Breaker: the wide almond with a neck.
- HallMeadPotion 32x30: Valhalla's hall. Drinking horn, gold mouth rim, honey with white froth, gold band and tip cap. Breaker: the curved horn tip.
- TricksterPotion 24x28: Loki's sewn lips. Green clay jar, cork, red thread knotted at the neck, cross-stitched seam. Breaker: the loose thread ends.
- BlessingPotion 28x32: Freyja. Gold bottle wrapped in two leaves, twine, pink blossom. Breaker: the leaf tips at the sides.
- MimirsPotion 26x32: the well. Round jar of rippling water stopped by Mimir's skull with glowing eyes. Breaker: the skull on top.
- TyrsPotion 28x32: Tyr's oath. Flat iron-rimmed red canteen with strap loop and Tiwaz spear-rune. Breaker: the strap ring.
- FreyrsPotion 26x34: harvest. Double-bulb green-gold gourd, golden sun on the belly, wheat ear in the cork. Breaker: the wheat ear.

## Materials (22-34 px)
- ThunderIron: ingot with a forked white-gold scar (Thor). Breaker: spark.
- SpindleThread: wooden spindle, silver thread bobbin, loose thread (the Norns). Breaker: the curling thread and hook.
- RainbowShard: tall prism, white heart, rainbow right facets (Bifrost). Breaker: sparkles.
- MimirGlass: bronze-rimmed lens, blue water ripples, handle. Breaker: the handle.
- ValhallaHoney: hex-celled comb, gold pour, three drips. Breaker: the drips.
- SerpentScale: sea-green fish-scale with growth arcs, pried-off notch (Jormungandr).
- RuneStone: arched slab, glowing Thurisaz rune, lichen at the foot.
- YggdrasilSap: amber drop in a gold pool with a caught leaf. Breaker: the pointed top.
- SacredRoot: forked, burled root with a gold-lit knot. Breaker: the forks.
- Heartwood: split log, red-heart end face with rings, splintered far end. Breaker: splinters.
- AncientBark: a peeled trough of bark, furrowed outside, pale wood inside, lichen. Breaker: the ragged rim.
- WorldTreeLeaf: broad gold leaf with veins and bent stem. Breaker: the stem and sparkle.
- YggdrasilFruit: Idunn's golden apple, dimple, stem, leaf, sparkle. Breaker: the leaf and sparkle.
- TrollHide: stretched pelt with head, ear-nubs, four legs, warts, moss, stitched tear. Breaker: limbs and ears.
- FrostGiantTear: faceted ice drop with a three-spike frost crown.
- EmberOfMuspelheim: black coal with lava cracks and three flame tongues. Breaker: the flames.
- WyrmScale: dark venom-green armoured plate, chevron ridges, three dorsal spines (Nidhogg). Breaker: the spines.
- HelsCrownShard: half bone, half black crown fragment, three spikes, cold green gem (Hel). Breaker: the spikes.
- ValkyrieFeather: long white feather, split barbs, gold nib. Breaker: the nib and tilt.
- WargPelt: hank of black fur locks tied with leather, one red thread, silvered tips. Breaker: the fanned locks.
- SleipnirHair: tapering silver braid in a gold tie, frayed tip. Breaker: the tie and loose hairs.
- RatatoskrAcorn: scaled cap, golden nut with a squirrel bite out of it. Breaker: the bite.

## Summons
- FenrirsChain 38x34: diagonal iron chain, one link torn open, a half-link flung free, sparks (Gleipnir's cousin).
- NidhoggSummon 38x30: arch of black root, scalloped gnaw at one foot, a fang driven in, venom drips.
- SurtrSummon 26x38: charred brand with lava cracks, iron band, white-hot head, flame above.
- HelSummon 28x32: half pale, half black bone coin with a round hole, graven runes, hanging cord.

## Bags (34x36, 30x40, 34x36, 34x38)
- FenrirBag: grey wolf-fur sack, two wolf-ear points, chain cinch, wolf-head sigil.
- NidhoggBag: tall black-green pear, thorn crown, root cord with fang, coiled-root emblem in venom green.
- SurtrBag: round scorched sack with lava cracks, flame neck, iron ring tie with embers, fire rune.
- HelBag: slumped sack split pale and black, wilted neck bending right, bone tie with long tail, skull seal.

## Round 2 (bold set style)
Whole module rewritten with one toolkit: `mass()` paints three hard bands (light upper left, base, shade lower right), `over()` cuts a 1 px halo where a layer overlaps, `done()` deletes stray pixels and draws one 1 px outline. No sparkles, no floating dots, no semi-transparent pixels, 5 to 15 colours per sprite.
Redone from scratch on the critique: AncientBark (furrowed strip ending in a tight roll of pale wood, no bowl), WargPelt (flat wolf hide, snout, two ears, four legs with cut stumps, tail, tufted edge; troll hide is now a pegged rectangular rawhide so the two pelts differ), ThunderIron (tapered ingot, a corner broken off, bold 3 px forked bolt), SerpentScale (two overlapping shield-shaped scales with growth arcs, one chipped), WyrmScale (hex plate of three courses of overlapping scutes), MimirsPotion (round jar stopped by a skull cork), SleipnirHair (fat three-strand plait, two red ribbon bows, frayed tip), RatatoskrAcorn (acorn with the bushy tail curling behind, no bite), FenrirBag (ragged fur tufts, ears, chain, wolf-head sigil), plus RuneStone (leaning chipped menhir, no longer a gravestone), YggdrasilSap (pointed drop on a pool), FenrirsChain (larger links), NidhoggSummon.
Ten potion vessels kept distinct (flask with horn spout, strapped vial, cone, almond eye, drinking horn, clay jar, leaf-wrapped bottle, skull-stopped jar, canteen, double gourd).

## Check
`tmod.py . metrics`: 0 near twins of 62 items; every piece of mine 4 to 15 colours (FenrirsChain 4, NidhoggBag and RatatoskrAcorn 15).
Weakest remaining: AncientBark (still reads close to a log), ThunderIron (a box with a bolt), FenrirsChain (links read as a ring row at 1x), SacredRoot (reads as a stump), WargPelt (reads a little as a cat at 1x), SleipnirHair (small and busy at 1x).
