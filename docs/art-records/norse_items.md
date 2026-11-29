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
