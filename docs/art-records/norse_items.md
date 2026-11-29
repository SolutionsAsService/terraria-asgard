# Decision records: norse_items (22 sprites, gdada Art run 2026-11-29)

Method: every sprite is drawn from primitives in a rotated local frame (`Fr`: u along the item, v across it), lit by `art.lit_*` or the new `tube()` helper
(normal-lit tapering tube), finished with one selective outline (`fin`). No typed rows, no texture noise (L27, L42). Light upper left (L32/L33).
Silhouette plan lists what separates each piece from the other 21; the outline-breaker is the one part that sticks out past the body (L3).

| Key | Myth marks | Silhouette plan | Outline-breaker |
|---|---|---|---|
| mjolnir 44 | square head, rope-knot bands, thurisaz rune, short wrapped haft, wrist loop, lightning | diagonal short hammer, big block head, loop at pommel | lightning bolt off the face |
| gungnir 52 | leaf blade, runes up gold shaft, red tassel | long diagonal spear, widest blade of the set | tassel + blade tip |
| gjallarhorn 46x40 | ram-horn, gold bands, etched runes, dark bell mouth, carrying chain | a J/crescent, no other item is a crescent this size | flared bell and chain |
| freyrs_bow (Skadi) 32x54 | recurve, carved bone tips, fur grip, ski-like tips, frost-blue wood | tall vertical D with string line | fur ruff at the grip |
| draugr_blade 46x44 | seax with broken-back point, rust band, bites in the edge, pits, bone-wrapped grip and knuckle-bone pommel | short broad diagonal blade | notched edge |
| staff_of_storms 44x54 | gnarled haft, storm cloud, lightning knot, blue gem in a claw | top-heavy cloud on a bent stick | cloud and rain |
| laevateinn 52 | twisted blade with lava spiral, horned guard, red cord grip, flame wreath | blade crowned with flame tongues | flames |
| nidhogg_fang 44x46 | green-black curved fang, root-wrapped grip and guard claws, venom drips | crescent hooking right | root claws, drips |
| valkyrie_spear 52x56 | white-gold shaft, kite blade, feathered wings at the socket | steeper than Gungnir, wide wing fans | wings |
| hels_grasp 46x58 | bone hand and shaft, half flesh / half bone fingers, blue wisp | claw hand round a tall flame on a vertical staff | wisp and sparks |
| raven_charm 32x34 | raven in profile on a rune medallion, cord | round pendant with beak and tail through the rim | beak, tail, cord |
| bifrost_boots 38x32 | winged sandal, six-colour feather wing, rainbow cuff, straps | low shoe with a fan above the heel | wing |
| tyrs_shield 34 | round iron-rimmed red board shield, blade over boss, gold guard, clenched fist | disc | broken arrow, bitten rim |
| heimdalls_eye 30 | gold almond eye, amber iris, rainbow halo arc, rays | horizontal eye under a rainbow | halo and rays |
| freyrs_totem 34 | gold boar idol, tall mane spikes, tusk, curled tail, rune, plinth | wide low boar on a base | mane and tusk |
| odins_mantle 38 | deep-blue cloak, starry lining, wide hat-brim clasp, two raven pins, gold trim | swept cape with a lifted edge | hat brim and pins |
| fenrirs_fetter 34x32 | Gleipnir: thin silk loop, knot, two tails, shimmer | thin hollow tilted loop | tails and sparkles |
| sleipnirs_shoe 30x32 | horseshoe, eight glowing rune dots | thick open arch | heel calks |
| acorn_of_ratatoskr 32x34 | acorn with scale cap, ringed squirrel tail, cream tip | acorn plus a big fluffy tail | tail tufts |
| muspelheim_core 36 | cracked coal, lava veins, tilted ember orbit | sphere with a tilted ring | embers |
| hels_gaze 32 | bone socket with brow fangs, half pale / half blackened eye | round socket, fangs | fangs |
| nidhogg_heart 34x36 | dark heart, root lashings, green veins and drips | heart with notch | root stubs and drips |


## Round 2 (2026-11-29): rewrite to one style, owner graded round 1 "C"

Every sprite was redrawn from scratch in one toolkit (`paint`, `finish`, `D/E/PG/Q/CAP/SW/PLY` cell sets in `norse_items.py`): each part is a cell set shaded in
exactly three hard bands (light = upper-left edge cells, shadow = lower-right edge cells, base between), parts painted back to front, ONE fixed outline colour,
no "+" sparkles, no floating embers or rain, no semi-transparent pixels, no isolated pixels (checked by script), 8 to 15 colours each. Silhouette checked first on the flat sheet.

| Key | What changed | The one idea the shape must say |
|---|---|---|
| mjolnir | chunkier head (24 x 16), iron end caps, gold bands, thurisaz glow, one 2 px bolt; wrist loop replaced by a gold pommel (a loop read as a hole) | big square hammer head |
| gungnir | kept the design, restyled (rune rings, tassel of three red cords) | long leaf-bladed spear |
| gjallarhorn | ivory horn with four gold rings and a dark gold-rimmed mouth; runes and chain removed as noise | crescent horn |
| freyrs_bow | plain D-bow, straight string, bone tips, fur grip | bow with string |
| draugr_blade | wide seax, rust on the cutting edge and one band, three bites, a jagged snapped end, bone grip with wraps and knuckle pommel | chopped rusty seax |
| staff_of_storms | one storm cloud (flat under-belly), one bolt, gem in a wooden claw, gnarled haft; rain drops removed | cloud on a stick |
| laevateinn | twisted dark blade with a diagonal lava stripe; three short flames only on the upper edge so the blade stays visible | wrung lava sword |
| nidhogg_fang | black-green crescent fang, root hilt and two claw guards, one venom drop | hooked fang |
| valkyrie_spear | three broad feathers a side, swept back, deep shadow band between them, gold shaft, cream kite blade | spear with wings |
| hels_grasp | bone shaft and back fingers, living front fingers, blue flame in the palm | claw around flame |
| raven_charm | black raven (beak, tail through the rim) on a gold medallion with a cord V | pendant with a bird |
| bifrost_boots | brown sandal with strap cross, gold buckle and cuff, four broad rainbow feathers at the heel | winged shoe |
| tyrs_shield | plain planked round shield, iron rim, sword point-down with gold guard and a visible iron boss, a bite taken out of the rim (Fenrir) | round shield with a bite |
| heimdalls_eye | four flat rainbow bands over a gold almond eye with slit pupil | eye under a rainbow |
| freyrs_totem | gold boar on a plinth, four distinct legs, dark mane spikes, tusk, curled tail | boar |
| odins_mantle | cloak with fur collar, sloped shoulders, open dark lining with gold trim, folds, pointed hem, gold clasp with red gem | hanging cloak |
| fenrirs_fetter | thick twisted silk cord, an X-tied knot, frayed ends (was the letter Q) | cord with a knot |
| sleipnirs_shoe | thick iron horseshoe, heel calks, eight glowing nail holes | horseshoe |
| acorn_of_ratatoskr | acorn with a capped dome, squirrel tail sweeping up behind and curling over, ringed, cream tip | acorn plus tail |
| muspelheim_core | lumpy black coal, five lava cracks (orange with a yellow core), two flame tongues | cracked coal |
| hels_gaze | thick bone socket with brow points, left half living eye, right half blackened | half-dead eye |
| nidhogg_heart | dark heart with a notch, two thick root lashings, green veins, two drips | root-bound heart |
