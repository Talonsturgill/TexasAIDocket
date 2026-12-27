# notes-01, frame 1 (The Starbase deal), artist round 1

Concept (concepts file pick 1): one square rebar cage in plywood formwork, full height H = FIG.presented_bn metres, concrete cast to H*FIG.pour_ratio (checked equal to required_bn within 0.01 m, throws otherwise), top face of the pour painted #FFCC00 (the only accent use). Column built in the slide (not the chassis form_tower) so the two front faces (+z, -x) stand open above the pour and the yellow floor shows inside the hollow; back faces (-z, +x) are hung full height with walers, strongbacks, snap ties.
Camera: raised three quarter, from [13, 16.5, TZ+41], column mid height aimed to screen (785, 668), fov 47. Light: chassis key az -50 el 20 via CH.rig (shadow size 90, map 4096). World: deck v2wonder, clouds 0.22. Shore: CH.beach (dune 0.7, duneZ 150), CH.sea calm 0.45.
Contact: sand drifts built from the beach's own material (aD=60 so no wet band) around the column foot and each palm, plus TXT.contact. Palms: K.make('palm') heights 8.5 and 7.2, left of the column.
Detail: sargassum wrack line (instanced flattened dodecahedra) at the high tide mark, foredune hummock mesh in the near sand (same sand material) with instanced sea oat tufts.
Motion: obstruction lamp + glow blink (1.5 s), two palms swing (amp 0.025), sea oats fn sway.
Type: hook top left (76,168) width 600, 3 lines, fit 62-88; dek data-follow width 520 28px; seats hook+dek a .4 and dek a .36.

Renders
1. tower too close, cropped top and bottom, cap top face read cream (clearcoat glare), site line struck by tower base. -> camera back and up, own matte cap paint, sparser thicker rebar.
2. reads: yellow floor inside the hollow. Weak: tower top hit counter, empty flat pink foreground. -> fov 47, wrack line, sea oats.
3. top clear. Weak: tufts sparse sticks, wrack read as brick rubble, foreground still flat. -> foredune hummocks with grass clumps, darker smaller wrack, denser tufts.
4. hummocks were under the camera; moved the hummock field to x -60..28, z 25..68 with geometry wind ripples (0.035 m), humps kept off the camera to column sightline; grass only on taller humps. Foreground now has form and cast shadows.
5. camera block moved before the dunes so tufts under the claim ids and site line are culled by screen position; rebar verticals get a ragged staggered top (every 7th bar at full height, check still H+0.1). Probe: ok, changed_share 0.0426, no unrigged, no weak.
6. .src furniture seat a 0.62 (contrast warn cleared). qa WARN 0 fail 1 warn (SKY IN FRAME verdict only), value_register ok (grey mid 0.046, vivid 0.557, near black 0.001).

Still weak (for a rework): the cage reads as a regular square grid (could read as a "jail"); a soft violet shadow blob of an off-frame hummock sits under the claim ids at bottom left; mid sand between the palms and the column is smooth and pale; the blue strongbacks on the shaded +x face are loud.
Self score 8.0.

## Rework round (r1 critique 6.8, gates.md "presented nearly touches the cage", flow cross_frame 1/6 surf)
Changes, one pass then tuning:
- Type air: hook width 600 -> 572, dek 520 -> 500; camera back a step [TX+15, 18.6, TZ+48], column mid height aimed to (852, 708). Cage's left edge now about 80 px clear of "presented" at 1080.
- Flats, not surf (flow critic): CH.sea calm 0.97, breakers [] (no surf bands), foam 0.35, ripple 0.25; CH.beach slope 0.018, dune 0.4, wet 17. Palms moved back to z 20 and 24.5 off the wet sand; wrack line moved to edgeZ + 15.5.
- Concrete: CH.castConcrete (board stripes read as a plank crate) replaced by a slide-local warm cast concrete (#DCC39E, 2.4 m tile: faint 1.2 m sheet joints with a fin, snap tie cones on a 0.6 m grid, sparse bug holes, light mottle, surface class 'concrete'), plus a darker glossy wet lip (#8E6C50, rough 0.28) 0.34 m tall under the yellow cap.
- Form: tower turned ROT = -0.25 rad so the hung +x face and the open +z face both read three quarter; three faces hung (-x, -z, +x), front open showing the yellow floor. Cobalt walers recoloured rusty steel (#8C4426), strongbacks oiled timber (#C9884A, 0.14 x 0.16). Plywood tints lifted (F7C27C, F0B066, FBD08E). Sand drift rotated with the tower; lamp glow from the lamp's world position.
- Cage: ties every 0.9 m (was 0.6) so it reads less as a square grid.
Renders this round: 6 (baseline look, edits, ROT -0.5 hid the yellow floor, ROT +0.5 flat front-on and shaded grey concrete, ROT -0.25 good, smoother concrete after a crop showed a "cracker" mottle).
Gates (last): qa WARN 0 fail 1 warn (SKY IN FRAME verdict only); value_register ok (grey mid 0.059, vivid 0.619, near black 0.005). Probe ok, changed_share 0.0518, no unrigged, no weak.
Still weak: the cage remains a regular bar grid at 432 px; the near sand foreground is broad and plain; walers on the -x face poke out as small dashes along the left edge; concrete now plain (tie holes faint). Self score 8.0.

## Rebuild round (round 3, r2 critique 7.3; rebuild.md line for 01)
Staging changed per rebuild.md (same concept, new staging): closer, lower hero three quarter, camera [TX+15, 9, TZ+41], tower mid height aimed to (822, 700), FOV 46. Light: chassis key via CH.rig (az -50 el 20), unchanged.
Tower rebuilt in the slide: cast cap CW = TW + 2*0.8 m wider than the form (so its painted top reads from a 9 m eye), board formed concrete (0.3 m boards with grain, joints, tone shifts, tie cone holes on a 1.2 m grid), wet lip 0.42 m (#9A7556, rough 0.22) under a yellow cap slab (color 0xffcc00, emissive 0xffb000 at 0.32, renders near #FFCC00). Forms on all four faces from the cap to FH = 2/3 H in lifts of 5 oiled plywood sheets (tints e8bb80/dcab70/eec690) with visible joints, black double steel walers (0x23242e), galv wedges, plastic tie cones and tie ends. Top third: bare round rebar (r 0.075, 12 sides, #7A361A, metal 0.6, rough 0.42), ties every 0.75 m. Beacon removed.
Checks: cage top = H+0.1 within 0.05; cap top / H = pour_ratio within 0.002; PH = required_bn within 0.01.
Motion: pink survey flagging on a top bar (fn flutter), two palms swing amp 0.03, sea oats sway. Probe ok, changed_share 0.0318, no unrigged, no weak.
Type: hook width 572 -> 540 so the box centre sits in the left third (x 346). Extra .src seat (a 0.5, fade 150) cleared the 4.4 claim id contrast warn; tufts culled in a box under the claim ids.
Renders (6): 1 top cropped through counter, walers touching dek -> camera back; 2 top touched counter -> camera back again; 3 clean; 4 tint + contrast tries; 5 tuft cull too wide (bare foreground); 6 cull narrowed, final.
Gates: qa WARN 0 fail 1 warn (SKY IN FRAME verdict only); value_register ok (grey mid 0.062, vivid 0.558, near black 0.016).
Still weak: walers repeat as identical stripes (no strongbacks, snap tie cones too small to read at 432); right concrete face slightly blotchy; plain sand below the tower foot. Self score 8.2. Better than round 2 (r2 kept in slides_r2).
