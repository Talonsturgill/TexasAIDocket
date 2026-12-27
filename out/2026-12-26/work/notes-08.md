# notes-07, frame 7 "The way out" (c20 c22), 2026-12-26

## Concept (concept 1 of runs/carousel/2026-12-26/briefs/slide-07.concepts.md)
Worm's eye from the sand track of a dune crossover, 0.4 m off the sand, looking out through an open galvanized pipe
beach gate to the Gulf. Latch post on the left with a loose chain hanging off a hook (open brass snap at its foot), hinge post
right of centre with the leaf swung 95 degrees back toward the camera so it stands in front of the fence and reads whole.
Silvered cedar slat sand fence (instanced slats, three wire rows, stakes every 3 m, sag, drift burial, landward lean) off both
posts; sea oats (custom clumps: arching blades plus nodding panicles of flat spikelets, back-light translucency shader) on
the hummocks. Two tyre ruts in the heightfield through the gap, chevron tread decals on the crest ruts, faded rut decals on
the beach to the swash. No vehicle, no person, no yellow.

## Camera and light
- Local shore frame G (chassis coords, Gulf toward -z) is turned about y so the deck's own key (az -50 el 20, no override)
  stands 26 degrees left of the view, over the water, off the frame's left edge: backlit, long shadows run toward camera right.
  Sky from the deck world W (v2wonder), so the sky glow and the key agree.
- fov 54, camera solved in code: hinge post top at x 760, latch at x 160, horizon row 800; camX in the left rut side (tx - 0.4).
- CH.beach (dune 0) and CH.sea (tint 0x3fe6cf, mid 0x19c2bd, deep 0x1683c8, foam 0.4) are re-parented into G with G.add
  (NOT attach: attach kept them in world coords and broke render 1).
- Own dune heightfield: ridge (1.85 m dune face from z 12.4 to 20.8, then 0.45 m more), mounds beside a cut, ruts.
- Kit: K.make('ranch_gate', {w 2.3, open, fence:false}) at scale 1.3, posts recoloured galvanized, kit chain removed,
  own chain; rust weep stains under welds. Rig: CH.rigSpec(W,16,4096) + CH.rigOpts.

## Figures
FIG {exit_months: 6}. The art draws no count (no honest count exists in an open gate); the code checks FIG's keys and that the
headline prints FIG.exit_months + " months", and throws otherwise. Copy verbatim, no labels.

## Motion
TXT.act: gate leaf swing (y, 0.05 rad, 6.2 s), loose chain swing (x, 0.22, 2.3 s), 18 near sea oat clumps swing.
Probe: ok, changed_share 0.0313, no unrigged, no weak.

## Renders
1. world mismatch (attach bug), gate tiny, dek contrast FAIL 3.0.
2. (failed) camera solve target bug.
3. gate bigger, sea ahead; leaf swung landward off frame right; ruts invisible.
4. leaf aimed seaward, end on behind the post: unreadable.
5. oblique gate, leaf seen behind the fence: cluttered, gate small.
6. narrow 2.3 m leaf swung back toward camera, hinge at 760, latch 160, horizon 800, type lifted. qa WARN fails 0 warns 2,
   value_register ok. FINAL.

## Still weak (for a rework)
- Foreground: the bottom third is plain sand; ruts read only as soft troughs and the chevron tread decals do not show at all
  (check the alphaMap decal, opacity, or press the tread into the heightfield).
- Breaker faces render violet blue (backlit foam and faces under the violet fill); want more turquoise.
- Fence slats read mauve in the back light; sea oats sparse on the left hummock.
- Welds were red blobs in render 5; toned to galvanized brown in 6.
