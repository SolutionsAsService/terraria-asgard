# Colossus Decision Records: Norse bosses (gdada Colossus run, 2026-11-29)

Module: `tools/shadwtmod/tlib/norse_bosses.py`. Four frames each, faces right, drawn from primitives (cells, capsules, polygons, IK legs, splines), one light from the upper left, 1 px outline in the deepest tone of the ramp it touches.
Final sizes (round 2): Fenrir 160x112, Nidhogg 160x110, Surtr 120x150 (was 100x140), Hel 104x128 (was 100x130); the content sizes passed in are ignored. Metrics: 0 of 4 boss near twins; bbox fill 48-56 percent; colours 26 / 22 / 13 / 24 (budget 28).

## Move C1: Fenrir
- Source: mark list L37: colossal wolf, ground walker, snapped chain at neck and ankle, Tyr's sword wedged in the upper jaw, saliva foam, glowing eyes, hackles, scarred muzzle.
- Silhouette plan: horizontal wolf, long low barrel, long legs (4, real trot via 2-bone IK: stance slides back, swing lifts), bristled ridge, raised tail; 160x112, fill about 48 percent; empty space between and under the legs and below the jaw.
- Outline-breaker: Tyr's blade standing 45 px above the snout, plus the hackle ridge and ear points.
- Negative space and scale cue: the gap under the belly and between the legs; the repeated unit is the chain link (alternating 3x2 / 2x3 links every 2 px) hanging from the collar and trailing from the rear ankle shackle, and the fang row.
- Damage states (engine): stage 1 desaturate the fur ramp, stage 2 swap the eye and gold hilt to grey, stage 3 crack lines through the chest fur and a chipped ear; the sword, chain and silhouette stay readable.
- Palette: fur and pale fur (4 tones each, blue-grey, shadows cool), steel, gold, bone, maw red; signature colour is the amber eye with the gold guard.
- Metric: nearest neighbour Nidhogg 6419 px; area 8824; gaps 15-94; colours 32.
- Result: KEEP, weakest part is the head (muzzle merges with the skull at 1x).

## Move C2: Nidhogg
- Source: mark list L37: hovering wyrm, dark green-black scales, S-curved ring body, bat wings attached to the body, horned head with fangs and burning eyes, roots in the coils, gnawed root.
- Silhouette plan: a big S/C curve lying on its side: head top right, neck arch, body sweeping left and down, belly run returning right, tail tip curling up; wings rise from the shoulder; 160x110, fill about 48 percent, 700-1000 px enclosed gap inside the bight.
- Outline-breaker: the bat wing (scalloped membrane on a four-finger frame, beating 95 to 135 degrees over four frames, a darker far wing behind) and two swept horns.
- Negative space and scale cue: the large bight under the neck, crossed by root fragments; rings (overlapping lit discs every 3 px) repeat along the whole body and a dorsal spike on every third ring.
- Damage states: stage 1 membrane loses colour, stage 2 belly plates and eyes to grey, stage 3 a crack through the wing and a missing spike; the S curve stays.
- Palette: wyrm green (4), belly olive (4), membrane wine (4), bone, root brown (4), burning red eye; signature colour is the red eye against the green-black.
- Metric: nearest Hel 5998 px; area 6703; colours 32.
- Result: KEEP, weakest part is the root pieces (read as sticks at 1x).

## Move C3: Surtr
- Source: mark list L37: basalt fire giant, cracked black skin with magma seams, mane and beard of flame, two-handed flaming sword, crown of embers.
- Silhouette plan: a block giant in a walking stance (two legs on an IK stride), mane streaming left, sword up to the right; 100x140, fill about 53 percent.
- Outline-breaker: the 70 px flame blade, held in two fists at the right, with flames on both edges and the flame mane to the left as counterweight.
- Negative space and scale cue: the stride gap between the legs; the repeated unit is the magma seam (a 1 px line with hot pixels) on every limb and the flame tongue.
- Damage states: stage 1 seams dim to the second tone, stage 2 the mane and beard lose their top tones, stage 3 the crown embers vanish and the seams widen to 2 px; the blade remains.
- Palette: basalt (4) and pale basalt (4), one magma ramp (5); only 13 colours, so the fire is the whole signature.
- Metric: nearest Hel 4460 px; area 6973; colours 13.
- Result: ADAPT, the weakest of the four: head reads as a helmet and the torso is squat.

## Move C4: Hel
- Source: mark list L37: half pale living woman, half blackened decayed corpse with bone showing, hood and crown of bone spikes, trailing robe dissolving into mist, one hand holding a cold wisp.
- Silhouette plan: a tall bell: crown spikes on top, slim waist, trumpet skirt trailing left, five mist tendrils below the hem; 100x130, fill about 53 percent, about 100 px gaps.
- Outline-breaker: the seven-spike bone crown, with the raised arm and its wisp on the right.
- Negative space and scale cue: gaps between the mist tendrils and between arm and body; the repeated unit is the rib (four 8 px ribs on the dead chest) and the spike.
- Damage states: stage 1 the living half desaturates toward the dead one, stage 2 the cold wisp and eye go grey, stage 3 more skeleton showing (the split line moves right); the vertical split stays the signature.
- Palette: dead black-violet (4) against living blue (4), skin pale, bone, one cold-blue ramp for eye and wisp; the split at x 47 is the idea.
- Metric: nearest Surtr 4460 px; area 6127; colours 26.
- Result: KEEP, weakest part is the mist (read as squiggles) and the living face (not yet a woman).

## Round 2 (owner grade C; BOSSES critique in docs/ART-BRIEF-R2.md)
- **Surtr (redrawn, 120x150).** Legs now 31+31 px IK on a 10 px stride (hip at y 90, was squat at 75), a V torso (shoulders 56 px, waist 28) with two angular chest plates, spiked pauldrons, abdomen bands, belt with a magma buckle and a tasset. Head: no helmet dome; a heavy 8 px basalt brow ridge juts past a face of flat magma bands (lit cheek, dark eye socket with a white-hot eye, nose wedge, toothed mouth), a crown of fire above the brow, two curved basalt horns tipped with flame, a beard of tongues. Kept: magma seams on every limb, the broad lava blade (flame only on the edges). New: a far arm hanging with a fist wrapped in flame, which opens a gap beside the torso. Weakest: the head is still small against the body (about 1/6 of height) and the near leg reads a little stiff.
- **Hel (redrawn, 104x128).** A clean 3/4 woman's face: pointed chin, bangs parted over the forehead, slit eye with lashes and a lip on the living side, a socket, teeth and a crack on the dead side, hair falling as two long curtains framing the face; a 7-spike bone crown on a band; the vertical split at x 52 stays. Robe: a waist sash, then two clean panels (dead left, living right) with a dark wedge between them and a scalloped hem. Mist: one flat band (two tones) drawn after the outline, 8 px tall, wave moves with the frame. Kept: raised living arm with the cold wisp, bone arm. Weakest: the face is still a vertical half-and-half mask (more stylised than womanly), and the hair column makes the upper silhouette a rectangle.
- **Fenrir (head redrawn).** Skull, a slim brow slab, a separate muzzle with a lit bridge and nose, a dropped lower jaw 16 px below the upper, a red mouth wedge, fangs top and bottom, a tongue, a drool strand attached to the jaw tip. Tyr's sword now props the mouth open (guard on the upper gum, grip down to the lower jaw). Gait, chain, hackles and ears untouched. Colours 32 to 26 (4-tone bone, eye, gold; foam and scar reuse existing tones; the floating foam dots are gone). Weakest: the skull is still a plain disc and the red mouth is a box.
- **Nidhogg.** All roots and the gnawed root removed; horns twice as thick (5.4 px to 0.9) and 30 px long; the tail extended and curled up into the bight so the body reads as one C coil. Wings, dorsal spikes, belly plates unchanged. Colours 30 to 22. Weakest: the fine ring texture on the body still reads as stripes at 4x, and the coil is one turn, not a spiral.
