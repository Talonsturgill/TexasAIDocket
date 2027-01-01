# Slide 01, round 2 rework (2026-12-31)

Findings fixed (r1-slide-01.json score 6.2, flow.json craft slide 1 at 7.0):
- Camera lower and closer: FOV 70, CAM [0.25, 0.95, -7.8], LOOK [0.1, 2.99, -2.2]. Doorway owns the middle, the doors
  (doors 0.85, flipped outward as before) run to both edges, roof cap sits just under the dek in open sky.
- Type seat lightened: hook/dek CH.seat a 0.38 fade 190 (was 0.52/150, read as a cobalt plate); furniture a 0.6 fade 110.
  Hook left 90 top 140 width 900 centred, dek left 120 width 840, 3 lines.
- Body finished in the slide (chassis untouched): rounded roof cap overhanging the rear with three red ID lamps and two
  clear corner lamps, cobalt and cerulean stripe across the rear pillars, chrome hinge leaves and barrels, rubber dock
  bumpers, second tread plate step on posts, vinyl liners on the bench wall and bulkhead, drawer reveals and chrome pulls
  on the lower cabinet, pulls on the upper glass doors, steel counter lip and toe kicks, bench lid seams, green oxygen
  bottle strapped in the front corner. Cot frame recoloured to polished steel (was toy yellow). M.amberOn made a clear
  lens so nothing orange is on the cover.
- Tyres seated: the kit merges all four tyres into one mesh 'v-tyre'; the slide reads the four contact patches off its
  bounds (throws if missing or too small), raycasts the road under each, lifts the body so every tyre presses 12 mm
  into the caliche, and lays two dark indigo radial prints under each tyre. TXT.contact removed (its mark sat under the
  raised road and read as a pink smear).
- Monitor moved onto a chrome arm over the cot head, screen turned to the bulkhead (rotation -0.22): the camera sees its
  navy back, cyan point lights (0.8 and 0.5, decay 1.6) wash the wall round it, halo sprite 0.5x0.4 opacity 0.5.
- Key: az -62 el 30 (was -48/20). Lane in front of and under the step cleared of stray tufts (instances scaled to 0).

Renders in render-01b: 1 baseline, 2 new camera (dek struck by roof cap), 3 lowered (site line struck), 4 to 6 chasing
the site line strike (turned out to be my own broad under-body shade decal, not the sun cast), 7 decal removed: qa pass
0 fails 1 warn (SKY IN FRAME verdict), value_register ok (median L* 58.8, grey mid 0.037, vivid 0.505, near black 0.033).
7 renders, one over the stop rule, spent to clear a qa refusal. Probe: ok, changed_share 0.0344, none weak.

Still weak: the compartment interior is still simple at 432 px (cream cabinets, small cot far back) and the monitor is a
small navy box; its cyan rim reads only at full size. The ceiling LED area is hot. Next: pull the cot a little nearer
the doors, a second monitor glow on the cabinet glass, and dim the ceiling strips further.
