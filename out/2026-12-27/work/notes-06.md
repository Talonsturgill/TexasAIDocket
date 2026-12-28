# notes-06, frame 6 "Built for adults, then used on a child"

## Concept (concepts file: runs/carousel/2026-12-27/briefs/slide-06.concepts.md, pick 1)
A small child's slim legs stand in a grown up's tooled cowboy boots on cedar porch boards at dusk. Worm's eye, 0.165 m off
the boards, near profile of the boots (camera about 12 degrees off the boots' side toward the toes), toes pointing left.
Legs leave the frame top in dark indigo denim shorts with a rolled cuff, so no face. Type top left in the violet sky.

## Camera, light, world
- CAM [-0.27, 0.165, 1.30], fov 38, CH.aim puts the floor point between the boots at (770, 1185).
- Key: TXT.deckRig with light az -60 el 13 (behind the camera's left shoulder), key colour warmed to 0xffcf9a i 4.9,
  shadow size 2.6 m, 4096 map, normalBias 0.012 (0.004 gave acne).
- Sky: v2watch copy (clouds 0.06, fog 0.0085), looking away from the sun so the sky is violet over rose.
- Porch built here: roundedBox boards 89 mm + 5 mm gaps, canvas grain map + bump (uvBox metres), butt joints, nail heads
  (instanced), plum void under the gaps, painted rim joist. Yard plane at y -0.55 (straw). Kit privacy_fence x3 at 16.5 m
  (its top stays under the dek), kit crape_myrtle / live_oak / pecan on the right only.

## The boot (built in the slide, makeBoot)
- vamp: K.loft toe to heel (superellipse n 2.15), bottom clamped to a sole line yb(z) with toe spring, shank, heel seat.
- shaft: K.loft over the heel, widening to a scalloped top (SCAL 0.02, peaks at the sides), DoubleSide with a lining colour
  on back faces (onBeforeCompile gl_FrontFacing).
- UVs reset per ring (u around 0..1, v normalised), textures flipY false. Vamp map: chocolate with burnish, flex creases,
  toe bug stitching, porch dust. Shaft map: caramel, tooled vine border (grooves + leaves in the bump), the green tulip
  inlay #4FC79A (the accent, also in emissiveMap at 0.38) on both side panels.
- real stitch geometry: instanced capsules sampled on the shaft surface: 3 rows under the scallop, inlay outlines, side
  seams; welt stitches; denim hem stitches.
- outsole from the vamp's own footprint (ExtrudeGeometry bent to yb), welt tube, 7 stacked heel lifts tapered and raked;
  side normals smoothed (smoothSides) because faceted walls read as plaid stripes.
- pull straps: lofted flat ribbons at u 0 and 0.5.
- contact: soft plum alpha blob under each boot.

## Checks in code (throw)
- FIG must be {} (brief: no figures).
- leg width at the shaft entry / shaft opening width < 1/3 (0.052 / 0.176 = 0.295).
- each boot carries 300+ stitches; boots stand at least a third of the frame tall (screen box from vertices).
- horizon below the type box + 30 px; no subject vertex inside the hook/dek box.

## Film (TXT.act)
- boot-rock-0 / boot-rock-1: each boot rocks back on its heel (fn, quaternion about the across axis, periods 2.4 / 3.1 s).
- pull-strap swings (fn), inlay-blink (blink on the shaft material's emissive, period 1.6).

## Renders
- r1 (look 1): boots far too big, leg not in its shaft (pivot matrixWorld stale), red plastic look, texture v wrong.
- r2 (look 2): camera back to 1.30 m, near profile, denim shorts; reads at 432. Weak: red toy plastic, C shaped tool marks
  read as letters, sea-like yard, plaid heel.
- r3 (look 3): chocolate vamp + caramel shaft, vine tooling, fence across the yard. Weak: heel/sole plaid banding.
- r4: smoothed sole/heel normals, crape myrtle behind the fence.
- r5: ankle wrinkles and burnish in the shaft maps, fence pushed to 21 m and weathered, darker denim. Weak: fence salmon band.
- r6 (final, look 6): fence tinted into the dusk (material colour x (0.62, 0.56, 0.86)), honey shaft a step browner, leg
  colour cooler at the shin. qa pass (0 fails, 1 warn: "TXT: SKY IN FRAME [r1]", a verdict not a defect);
  value_register ok (mid 0.498, near black 0.037, grey mid 0.003, vivid 0.928).
- motion probe: ok, changed_share 0.1585, nothing unrigged or weak.

## Still weak (for a rework)
- the child's legs and the denim shorts are smooth lofted tubes with no knee showing (the shafts cover it) and the shorts
  read slightly like pyjamas under the violet fill: a knee bump above the shaft, a frayed cut off hem or a darker, more
  textured denim would help.
- the honey shaft is still a saturated orange that can read as a toy; the inlay is a clean teardrop (a more ornate flame
  with scroll would read as hand tooled).
- the hook breaks 4 lines with "child" alone (column 520 px; a wider column would hit the far shaft, which the code checks).
- self score 7.6.
