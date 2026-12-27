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
