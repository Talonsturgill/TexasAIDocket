# Notes, frame 02 (The floor, "The deal requires $5 billion", c16)

## Concept (concepts file: runs/carousel/2026-12-26/briefs/slide-02.concepts.md, pick 1)
24 concrete test moulds in a 6 x 4 block on a cobalt painted steel road plate laid on Boca Chica sand, the Gulf swash at the top.
FIG.required_bn (5) of them, front row from the left, are set concrete under pile cap yellow (kit `test_cylinder` filled); the
other 19 are my own lathe moulds (rolled lip, two ribs, translucent physical plastic). Count from FIG with throws: whole rows of 6,
filled count in the front row, drawn counts equal FIG, block owns >= 1/3 of frame height, block clear of the type.

## Camera and light
Perspective, FOV 38, tilt 25 deg down onto the block centre, fitted (CH.aim + distance loop) so the block spans 0.90 of the width
with its centre on y 560. Key via TXT.deckRig with `light: { az: -50, el: 36 }` (camera side, front left), a tight 1.6 m shadow box,
4096 map, normalBias 0.0025, bias -0.00015, radius 4: the hard self-shadow terminator the parts test showed on cylinders is gone.
World: TXT.sky (IBL only, no sky in frame; qa warns NO SKY IN FRAME, accepted), CH.beach (slope 0.01, colour 0xf7c788), CH.sea calm .55.

## Type
Bottom left, hook 2 lines (Fraunces fit 80 to 108) and dek 29 px, stack ends 142 px above the foot. Seated with CH.seat a .48 fade 250.
Labels: Required pill (#FFCC00) under the filled five on the plate, Presented pill (plain, low) over the block.

## Motion (probe passed, changed_share 0.178)
fn glow on the shared cap paint (emissive .12 to .44, period 2.4), two empty moulds swing (z .06 / x .05), sea mesh fn swash z +-0.6.

## Renders
1. Ortho-ish 32 deg, plate filled frame: count reads instantly, but flat electric blue field, no world, qa top-loaded FAIL.
2-3. failed own check (block under 1/3 height) while trying to add the horizon; horizon is impossible at a tilt that keeps the count.
4. tilt 25, FOV 38: surf at the top, still top-loaded FAIL; boot-print texture read as blurry squares.
5. plate moved toward the water, sand dust smoothed; still top-loaded (type on flat blue).
6. plate front edge 30 cm in front of the front row, type on sand: qa PASS.
7. plate widened to bleed both sides, 32 to 40 mm thick, bare steel edge, warmer sand; drift mounds too big (removed in 8).
8. drifts shrunk, seat .48: qa pass (1 warn, NO SKY), value_register ok (vivid .374, grey .019).

## Still weak (for a rework)
- The cobalt plate still reads as a flat saturated blue slab: paint texture (scuffs, sand dust, worn edges) does not survive the
  grade at this distance. A rework could tone the plate down, add visible chips/weld seams, or swap to the cylinders standing on
  wet sand / a real tailgate.
- The sand under the type goes mauve under the navy seat; the moulds read lavender (env reflection) more than translucent.
- Paste splashes read as pebbles; trowel blade lavender.

## Rework r1 (2026-12-26, second artist), per r1-slide-02.json, flow.json, gates.md DECIDED
Rebuilt, not nudged: dropped TXT.sky, CH.beach, CH.sea and the cobalt steel plate. Now TXT.studio(R, CH.studioOpts() + w16, d fitted,
radius .5, floor 0x3c63cf so everything past the bench is cobalt) with a worn oiled fir plank site bench at 0.86 m (four canvas plank
materials: grain, latewood bands, knots, cathedral arcs, scuffs, water rings, old concrete crust; bump; txSurface wood; 1 cm plank gaps;
rounded 7 mm arrises). Camera FOV 30, tilt 35 down, fitted so the block spans .84 of width centred on y 575; bench back edge raycast to
y 255, planks bleed both sides and the foot. Pitch opened 0.205 -> 0.27 m so the 24 units separate at 432 px. New moulds: thin wall,
rolled lip, foot ring, two seams, no ribs (no more paint pails). Key az -50 el 38, shadow box 3.2. Labels: both `lab plain`, Required
with color #FFCC00 inline (no inline background). Type unchanged bottom left; trowel lower right beside the headline, clear of text.
Checks kept: FIG keys, whole rows, filled in front row, drawn counts == FIG, block >= 1/3 height, block clear of type, back row below
the bench edge. Motion: cap glow fn + three mould swings (sea swash removed); probe ok, changed_share 0.0174.
Renders: 1 rebuild (grain too streaky, crust read as white puddles, pink top band from orange cove under the seat, trowel on "requires");
2 grain/crust toned down, cobalt floor, trowel moved (kicker contrast warns gone); 3 trowel contact rectangle removed, bearers hidden,
gaps widened; 4 moulds cooler, splashes larger. qa pass (0 fail, 1 warn ROOM IN FRAME verdict), value_register ok (vivid .437, grey .057).
Still weak: the moulds read opaque lilac white more than translucent; the bench grain under the type softens to streaks; concrete
cylinders' mottle is a little blotchy (kit test_cylinder).

## Rebuild r3 (2026-12-26, third artist), per critiques/rebuild.md and r2-slide-02.json
r2 kept at out/2026-12-26/work/slide-02.r2.html (and slides_r2/). New staging: THE CURING FLOOR. No bench, no far edge:
24 units stand on the painted floor of the deck's studio (TXT.studio, w/d fitted so the top ray lands on floor, throws if the
wall would enter), long lens FOV 20, tilt 62 down, block 8 wide x 3 deep (PX .31, PZ .45) fitted to FIT_W .82, centre y 562,
inside the primary box x 60..1020 y 300..830 (throws otherwise). Own unitRect (projected rims, not Box3 corners) + a check that
every neighbour gap is >= 36 px across and 30 px down (thumb cell of the layout gate is ~18 px). Floor: own plane, canvas
power troweled paint (fine mottle only, swirl sweeps, hairline cracks, ring stains, grit), FLOOR 0x38397a, chosen near the
deck's navy seat so the layout gate's ground median (outside the rect is all washed) matches the floor inside (dLab ~8).
Moulds: transmission .78, emissive 0x1ec8ff .42 (pale cyan, lit from within), inner glow disc, plus a 30 px screen glow in
develop kept inside each outline. Concrete albedo pushed to 0xf2f0b0 so it renders cream, not pink. Key az -14 el 66:
short casts fall back into the row gap. TXT.contact after the floor, opacity .3 (0.5 bridged the rows: pieces fell to 4).
Motion: cap glow fn, mould inner light fn (opacity + emissive), three mould swings. Probe ok, changed_share 0.0569.
Measured silhouette [60,300,960,530]: 26 pieces, largest share .043, coverage .37 (r2 was 1 piece, .95).
Renders 1..7 (one over the cap: 6 had the glow fix, 7 reverted contact .5 -> .3 which was the real bridge). Saw cut joints
tried in render 4: read as tile grid and bridged pieces, removed.
Gates: qa pass (0 fail, 2 warns: top-loaded 73% bottom density, ROOM IN FRAME verdict); value_register ok (vivid .894, grey .001).
Still weak: the floor is one saturated violet field that a stranger could still call a card or backdrop; hairline cracks read
as scribbles; moulds read as pale cyan cups more than translucent plastic; contact under units faint (slight float).
