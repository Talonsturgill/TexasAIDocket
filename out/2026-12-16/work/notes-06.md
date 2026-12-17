# Frame 6 notes, THE ANSWER (c64 c55)

## Concept (concepts file: out/2026-12-16/briefs/slide-06.concepts.md, concept 1)
The deck's one Falcon (kit plate_reader, state off, yaw -0.4, tilt 0.15) seen at its own height. The camera head is centre right,
its lens dark glass (CH.DARK_LENS, metal 1, rough 0.1, envMapIntensity 5, plus a shallow convex dome of the same glass so it holds a
sky highlight). The dual panels' undersides bleed off the top, an unlettered brass grant_tag (chassis model) is riveted to the
pole under the head, and the roadside below (lawn, a 2 lane kit road, 4 live oaks, 2 limestone ranch houses, 3 streetlights, the
CH.CAR sedan) is rendered in its own pass and blurred, so the pole stands sharp against a soft violet dusk. No accent anywhere.

## Camera and light
- Camera bearing = CH.bearing(TXT, 28) (looks 28 deg right of the chassis key az -70 el 14, so the head is rimmed coral/rose).
- Pole group rotated so the lens points back toward the camera, turned 32 deg to screen left.
- DIST 1.75 m from the head, camera 0.16 m below it, FOV 40, CH.aim puts the head at (680, 760).
- CH.rig (chassis key), a rose directional fill from camera left (1.7), a rose point light 0.55 m off the lens (1.6, reach 2.2).

## Depth of field (no DOF in txthree, done in three passes)
1. pole and tag hidden, TXT.snapshot -> background canvas; 2. everything but pole and tag hidden, overrideMaterial white basic,
no fog, no tone mapping, R.renderer.render -> mask (luma to alpha); 3. full TXT.snapshot (the verdict pass) masked by it.
Composite: background blurred 28 device px (drawn 80/100 px oversize so no dark border), a violet veil over the background only,
then the sharp pole. CH.develop(shot, composite) draws it and seats the furniture.

## Type
Headline low left (fit 54 to 66, 3 lines, width 640), its block's foot pinned so the dek ends at y 1200. Three plain pills (.lab.plain,
24 px, never the accent) step down the upper pole between the panels and the head, right edges 30 px off the pole at heights
+0.50, +0.37, +0.24 m above the head, projected. Seats: hook+dek 0.6/170, dek 0.55/90, each pill 0.5/50, site 0.4/70, footWash 0.38.

## Honesty checks in code
- FIG must be exactly {reasons_count}; LABELS.length, the pill rungs and the count of .lab elements must equal FIG.reasons_count.
- Pills must stay inside 80 px left, 1016 right, 120 top; the dek must end above 1215.
- Labels are the copy's labels word for word; no numeral drawn.

## Renders
1-2 failed (userData.lens is a point, not a mesh; pill off the safe frame).
3. first image: head too close, panels off frame, red brick house band struck the headline; pill struck by a panel edge.
4. camera lower and farther, panels bleed in at top, limestone houses, separate seats. qa: pill 1 outside safe zone.
5. pole moved right, pills 24 px. qa: dek "struck" (text-shadow halo runs over a brighter blurred band).
6. violet veil on the background, extra dek seat, glossier lens. qa pass, value_register pass (vivid 0.87, near black 0.11).
7. convex lens dome and rose point light: lens now holds a highlight, panel undersides catch rose. qa WARN 0 fails, value_register pass.

## Still weak
- The camera housing is the kit's plain dark boxes and reads small (about 250 px) and in shadow; the subject is the pole more than
  the head. Closer (DIST 1.5) would lose the panels; a rework could drop the panels and go closer, or relight the housing face.
- The blurred oaks are a busy mid band behind the pills; the pills are legible but the upper frame is more sky than story.
- The grant tag sits by the headline, not by the first pill, so the link to reason one is implicit.

## Rework round (r1 critique 6.4, fixes: head as hero with detail; pills hung from built brackets; panels; plum pole with coral rim)
Same concept 1, rebuilt composition. Renders 10 to 16 in work/render-06 (10 failed: pill off safe frame).
- Camera: FOV 30 (about 50 mm), DIST 1.15 m from the head, 0.30 m above it looking down to the road (so the soft background is road,
  car and oaks, which also cleared layout_check detail: 0.16 -> 0.37, measured with out/2026-12-16/tmp/detail06.py, same cells and
  text masking as layout_check). Bearing CH.bearing(TXT, 28); TURN -38 (lens turns toward screen right); HEAD_AT [500, 690].
  Panels cropped out above the frame (only the battery pack corner shows top left). Background blur 6 css px, veil lighter.
- Head detail added in the head group: hood front lip, four hood screws, gasket seam, lens bezel torus + barrel + dark glass + convex
  dome, unlit status lamp (smoky 0x34141f, no emissive) in a bezel, light sensor window, cable gland + hex nut + TubeGeometry cable
  to the pole, a service panel and screws each side, two screws on each hood side rail. Kit hood side rails scaled 0.85 in z and
  pulled back 25 mm so the lens face shows from this side.
- Materials: pole plum 0x9a76b8 (metal 0.2, clearcoat 0.85), housing 0x6c5a88, hood 0x7a6694, all remapped by kit material name.
- Three brass arms (torus band on the pole, K.bar arm, gusset, end cap) at UP [0.238, 0.188, 0.138] m above the head; from each hangs
  a chassis grant_tag (keepOrigin, placed from its lower back edge) on two links, cut to its pill: w = (pill width + 58)/ppm,
  h = (pill height + 22)/ppm, ppm projected at the tag. Tag material swapped to brushed brass (rough 0.48) because the glossy
  brass mirrored a horizon line through pill 1 (qa "text struck by a drawn rule", render 13). Kit rivets hidden, one rivet per end.
  Pills (24 px, letter-spacing 0) sit centred on the tag faces; seat a 0.2 fade 22. Checks: UP, tags, pills all == FIG.reasons_count.
- Light: CH.rig size 3 (tight shadows), HemisphereLight 0xb89cff/0x7a4a78 0.9, rose fill 2.4 from camera left, coral rim 4.2 from
  behind left, rose point 1.2 off the lens.
- Type: headline low right (left 420, width 580, fit 48 to 58, 3 lines), dek follows, foot pinned at 1200; check throws if the pole
  (projected at the frame bottom) runs under the headline.
- Final gates (render 16): qa WARN 0 fails (warnings: console FRAME06 logs, NO SKY IN FRAME advisory since the camera looks down);
  value_register pass (near black 0.232, vivid 0.680, grey mid 0.005). Detail share 0.37.
- Still weak: the pole is still close to a near-black bar (the coral rim barely reads); the hood rail's big side face is a flat dark
  plane; the lower service panel reads a little hot magenta; tag 1 runs to x ~1005, close to the right safe edge; near black 0.232
  is near the 0.25 cap, so any darker change will fail value_register.

## Rebuild round (final pass, r2 critique 7.6; renders 17 and 18)
- Root cause found: kit civic.js `mat()` never names its materials, so the earlier name-based remap (pr-pole, pr-housing, pr-hood,
  pr-glass) never fired; the pole stayed kit near black. Now remapped by name or kit colour hex (KITHEX), with a check that throws
  if fewer than 4 meshes are remapped.
- Pole plum anodised 0x3c2a52 (metal 0.5, clearcoat 0.9) now shows a sheen and coral/rose rim; housing 0x4a3c62, hood 0x54466c,
  service panel its own softer plum paint 0x44375c (no hot magenta slab); hood lip radius up.
- Plates: Austin chalk limestone enamel 0xf0ead0 (non-metal, rough 0.5, light clearcoat) on a plum 0x4a3c55 edge plate. Measured
  with out/2026-12-16/tmp/plate_lab06.py on slide-06.png: plate strips Lab about (77 to 83, 28 to 30, -7), dE76 from #E0956A
  mean 42.5 to 43.9, min 39.6. Under the rose light they read pale pink cream, not orange.
- Arms, bands, gussets and drops in pale brass 0xece2b4 (metal 0.55); each arm now ends at the plate's right end (no overshoot);
  each plate hangs on two rods with an eye at the arm and at the plate top.
- Lens: dome deeper (scale 0.55) plus two fake sky reflection bands (MeshBasic violet 0xc8a2f2 and rose 0xf0a8c8, txSurface false)
  over its upper third; status lamp grey plum 0x5d5068, no emissive.
- Gates render 18: qa WARN 0 fails (console FRAME06 logs and NO SKY IN FRAME advisory), value_register pass (near black 0.144,
  vivid 0.829, grey mid 0.003).
- Still weak: housing and pole read strongly purple (candy) rather than near black hardware; plates lean pink under the rose fill.

## Panel round 3 rework (r2 panel fix: crop and blobs; renders in work/panel3-06, 4 renders)
- Crop: HEAD_AT [500,690] -> [548,670] (CAM_UP stays 0.16, sky stays in frame). Pole left edge now about x 290, kicker ends 245 (45 px clear).
- Every small kit part whose bbox reaches above headW.y + 0.255 (top brass arm is +0.238) and is under 0.6 m tall is hidden (31 meshes:
  panels, shelf bracket, battery box); the pole stays. Render 2 used min.y > +0.27 and missed the shelf bracket, which struck the kicker (qa FAIL).
- Pills kept at 24 px (22 px drew tiny-text warns) with letter-spacing -0.04em, padding 7/12; tag margin 58 -> 46 so tag 1 ends by x 1005.
- Type moved right with the pole: hook left 484 width 516, dek 486/514 at 25 px (both now inside the 80 px safe zone).
- Blobs: the frame no longer calls CH.develop (its .kick/.count/.tx-site/.src seats a 0.52 fade 90 drew the dark blobs). It draws the composite
  itself, a smooth full-width tone wash at the top (0.46 to 0 over 200 px) and footWash a 0.5 height 220; the #site seat is gone. Hook/dek seat kept.
- Gates (render 4): qa WARN 0 fails (console FRAME06 logs, SKY IN FRAME verdicts, top-loaded composition advisory); value_register pass
  (near black 0.149, vivid 0.762, grey mid 0.003).
- Still weak: housing and pole still read candy purple; the hook/dek seat still shows a soft dark area under the dek.
