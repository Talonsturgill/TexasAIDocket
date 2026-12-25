# Notes, slide 09 (2026-12-22, CLOSE, STILL AHEAD)

## Concept
Concept 1 of `runs/carousel/2026-12-22/briefs/slide-09.concepts.md`: the corridor opened like a section. The directors' plan
(eye height on the corridor axis) cannot show the count, because every closed leaf hides the one behind it (computed in
`out/2026-12-22/work/proj09.py` and `search09*.py`: on the axis the far doors show 20 to 50 percent at best). So the near
wall and ceiling are cut away (a low plum curb marks the cut) and a raised three quarter camera sees all four leaves whole
(visibility 1.0 each in the search). The patient is past the last door in the open sided exam room, not through the
vision panel: a 0.2 m panel at 14 m is 30 px.

## Camera, light, world
- TXT.studio people sweep (w 90, d 46, y -0.1), the floor slab 0.1 m proud of it. Perspective, CAM [7.7, 2.55, 5.9],
  CH.aim puts door 2's middle at (512, 554).
- Key az 52 el 38 (through the cut side, so the far wall and door faces both take it), key x0.62, env 0.5, hemi 0.3.
- Point lights: one spill before each door and one over each bay behind it, warmer and stronger door by door; the room is the warmest.

## Kit and chassis
`clinic_portal` (leaf closed, glow rising), `exam_table`, `person` CH.PATIENT sit_read headPitch 0.12, `workstation_cart`
(screen blank, then my own greeked canvas, no blue in it since frame 9 carries no accent). CH.aim, CH.project, CH.leader,
CH.rectOf, CH.canvasTex, CH.seat. Floor is one ExtrudeGeometry outline (lobby, corridor, room).

## Checks in code (all throw)
FIG.steps_before_clinic integer; pills === N; closed leaves (`rm-leaf`) === N; leaders === N; cart at least a third of the
frame height; nearest door at least 150 px at 432.

## Acting
Door panel, undercut light, spill and bay light swell door by door toward the room; cart screen flicks through three
search states; cart noses 0.16 m toward the first door and back; monitor tilts.

## Renders
1. First build. Structure right (cart, four whole doors, patient). Overexposed: doors and floor white, wall magenta, curb a
   loud purple line, no warm progression. qa pass with tiny-text warns (dek 23 px, labels 20 px). value_register ok.
2. (A failed attempt between 1 and 2 threw on the door size check at fov 37.3, 149 px; fov 36 now.) Key x0.62, env 0.5,
   hemi 0.3, wall 0x6e58c8, labels 24 px in two rows, dek 24 px. Exposure right. Still weak: an orange sunken sweep with a
   loud purple curb read as a tray, headline widow, patient shirt orange, panes all cream. qa warned type outside the
   80 px safe zone.
3. One warm vinyl floor over the whole ground (no sunken sweep), curb in the wall's own plaster and only where a wall was
   cut, type inside 80 px, headline breaks after "steps". qa pass, warns: ROOM IN FRAME verdict, headline worst point
   contrast 4.2. Still weak: last pane rendered yellow, floor blown white at the left, doors washed cream, patient orange.
4. Panes as emissive only, floor rougher and deeper, door 0xcfa377, hook seat. qa pass, one warn (ROOM IN FRAME verdict).
   Still weak: the third pane vanished against the orange door, and the key (az 52) sat almost behind the camera so no
   cast showed anywhere. Fix for 5: key az 28 el 40 radius 6 (casts fall into the bays and beside the cart), bay lamps
   halved so the casts survive, doors pale lilac 0xcabfe0, panes one amber ramped by brightness (lampOf) with a halo.
5. Key turned, panes ramped. The count now reads at 432 px as four panes going from dark amber to lit. Casts still faint.
6. (last) Key x0.68 radius 5, ambient x0.5, fill x0.6, env 0.42, hemi 0.26, spills lower. The cart's plum cast now lies
   beside it. qa pass, fails 0, warns 1 ("console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect: this snapshot
   shows its room"). value_register ok (near black 0.002, grey mid 0.013, vivid 0.564).

## Self score 7.6. Still weak, for whoever takes this over
- The top is busy: four long step pills at 24 px in two rows over the door heads. They can't shrink (qa's 24 px floor).
- The door casts are mostly hidden behind the leaves; only the cart's cast reads. The pale lilac leaves run close to white.
- The patient's rust shirt renders orange under the warm key and the people grade.
- The patient is past the last door in a cut open room, not seen through the last vision panel as the acceptance line says
  (a 0.2 m panel at 14 m is 30 px; from eye height on the axis the closed leaves hide each other).
- The cart's star base is cropped by the bottom edge and sits under the claim id seat.
- Deviation from the plan: `screen: 'chart'` is not a kit option (answer, blank, off); the screen is my own greeked canvas.

## Motion
`python3 scripts/carousel/motion_plates.py out/2026-12-22/slides/slide-09.html --out-dir out/2026-12-22/work/render-09/plate --strict`
Result: ok, 285 frames, acting_share 0.947, acting_shot_share 1.0 (log `out/2026-12-22/work/plate-09.log`).
The plate is SLOW: 2,386 s (40 minutes) for this one slide, about 8 s a frame (4096 shadow map, nine point lights). A first
run was stopped by the 30 minute background limit. To help, the seats are now drawn once on their own layer in `develop`
and laid over each frame; the still's measurements did not move (median L* 48.6, vivid 0.564 before and after).
If the Reel build can't afford 40 minutes here, the next cut is the point lights (merge each door's spill and bay lamp),
which changes the still and needs a new look.

Render count: 6 looked at, plus 1 failed (door size throw) and 1 gate recheck after the seat layer change (not looked at,
same measurements, qa pass fails 0 warns 1, value_register ok).

---

# Round 2 rework (fresh artist), slide 09

## Findings taken
r1-slide-09.json (7.1, rework), flow.json must_fix 2 and cross_frame 1, gates-r1.md Frame 9 and All frames.

## What changed (same concept family, new build of the scene)
- The section cut is gone. ONE corridor at eye height (camera [1.65, 1.5, 0], fov 40, CH.aim puts door 1's head at 216, 332,
  about 5 degrees of pitch, no wide angle lean) under a ceiling (2.84 m, plum, with a lit diffuser between kicker and counter).
- Each of the FIG.steps_before_clinic doors now stands in a WALL TO WALL partition: a plaster jamb to the left wall, a
  plaster bulkhead from head to ceiling right across the corridor, and a glazed sidelight (aluminium sill, head rail, four
  mullions, a 7 percent glass pane) to the right wall. Nobody can walk round a door.
- The camera stands 2.6 m off the doors' line, pitch 4.2 m, first partition at 6.5 m, so the four closed leaves fan out in
  depth and every vision panel clears the door in front (the code throws if one does not). Panels ramp ember, orange,
  amber, pale (lampOf), with the light under each door and a warm spill on the floor before it.
- The patient is seen small through the last sidelight, on the exam table in the warmest room (the code throws if he is
  not inside that glazed opening). A 0.2 m vision panel at 19 m is about 20 px, so the sidelight is the lit panel he is seen
  through. This is the one place the acceptance line ("through the last vision panel") is met loosely.
- Side walls apricot plaster over a plum dado, oak handrail on steel brackets running through on the right wall.
- Door leaves matt lilac laminate (clearcoat off, so no lamp glints), kick plates in satin steel with the relief pass
  off (the pixelated kick plate finding), a door closer and arm on each leaf.
- Labels: two level rows on the first bulkhead (near doors' labels below, far doors' above), each row with one common
  baseline, a straight leader from each pill to the visible part of its own door head. ONE row is not possible: at qa's
  24 px floor in the deck's mono the four labels need about 1,070 px against the 920 px between the 80 px margins.
- Dek is the new three sentences; the question stands on its own line (a block span inside .dek, wording unchanged,
  textContent still reads as the copy of record).
- Type sits lower right on the near floor, which the picture itself makes deep: a flag above the ceiling (out of frame)
  keeps the key off the near right floor. Kicker and counter sit on the plum ceiling. Seats are one wide weak feather
  (furniture a 0.3 fade 150, type a 0.34 fade 240); the doubled seats and the foot wash are gone.
- Shell (walls, ceiling, floor) receives shadows and casts none, so the key (az 22, el 42, x0.68) reads as the
  corridor's own light. TXT.studio is still called; the verdict is now "stands inside something built".

## Checks in code (all throw)
count integer; pills === N; rm-leaf === doors === sidelights === N; each far vision panel clears the nearer door;
patient inside the last sidelight; leaders === N; cart at least a third of frame height; nearest door 150 px at 432.

## Renders this round
0. (failed, not counted) door 4's panel hid behind door 3 at pitch 3.6, caught by the new throw.
1. First full build. qa FAIL: the ceiling line struck through the counter (two "text struck by a drawn rule" fails,
   contrast 4.2), three safe zone warns (margin is 80, not 64).
2. Ceiling 2.84 and head at y 332 so the line falls under the kicker and counter, diffuser moved between them, pills and
   hook inside 80 px, leaves matt. qa pass, fails 0, warns 1.
3. Headline width 452 so it breaks "Four named steps / still ahead.". qa pass, fails 0, warns 1 (ROOM IN FRAME verdict,
   "stands inside something built"). value_register ok: median L* 45.5, near black 0.012, grey mid 0.010, vivid 0.822.

## Self score 8.0. Still weak
- The first bulkhead is one flat apricot plane carrying four big label pills; the top third is still the busiest part.
- The key is frontal, so the door leaves show little cast into the bays; the modelling comes from the warm bay lamps.
- The whole frame is magenta, violet and apricot (vivid 0.82): rich, but the floor reads pink more than rosewood.
- The patient's rust shirt still renders orange under the warm room light.
- The patient is seen through the last sidelight, not the 0.2 m vision panel.

## Motion, round 2
One strict run only, as ordered: `timeout 720 python3 scripts/carousel/motion_plates.py out/2026-12-22/slides/slide-09.html --out-dir out/2026-12-22/work/render-09/plate --strict`
(log `out/2026-12-22/tmp/plate-09-r2.log`). It did NOT finish in 12 minutes and was stopped (exit 124), with no verdict printed.
`render-09/plate/slide-09-plate.mp4` is the partial file from the stopped run and `slide-09-plate.png` is still round 1's
plate, so neither is evidence for this frame. The rig is the round 1 rig unchanged in kind (panel, undercut, spill and bay
light swell door by door; cart screen flicks through three states; cart noses forward; monitor tilts), which passed strict
in round 1 at acting_share 0.947, but that pass was on the old picture. The plate needs a full run (round 1 took 40 minutes).

---

# Rebuild round (fresh artist), slide 09: concept 3, door levers on a bench

## Why this concept
The Pick (concept 1, the corridor) was built twice and scored 7.1 twice. Of the two left, concept 2 (four panes deep) can't
be counted at 432 px and gives four step labels nothing to stand beside. Concept 3 is a built object with no person in it
(the showrunner's standing charge on this deck is kit people as mannequins) and lets each label stand at its own lever in
step order, which answers the twice charged "four heavy plates stacked over the art". Its own weakness in the concepts file
(nothing says tool) is met by putting the lit workstation cart behind the bench, facing the row.

## The picture
FIG.steps_before_clinic cut sections of a 45 mm clinic door (oak core, violet laminate faces, oak lipping on the latch edge)
stand in a receding row on a stained hardwood bench. Each carries a brass backplate with two screws, a lever on its rose
(TubeGeometry along a filleted path), a lock cylinder with a steel plug and an upright keyway, and on the latch edge two
brass forends with the latch bolt and the deadbolt thrown. No lever is turned. Step one stands nearest the cart, step four
nearest the camera. Behind the bench the kit `workstation_cart` (lit, my greeked search screen, height 0.9 so its worktop
sits at bench level) faces the row with nobody at it. No person is drawn anywhere.

## Camera, light, world
- TXT.studio people sweep (w 26, d 9, h 9, radius 2.2, y -0.92, floor 0x4450c8, wall 0x3646b8, env 0.75, hemi 0.45). The
  bench top is y 0.
- Perspective, fov 30, CAM [0.45, 1.2, 2.7], look [0.15, 0.3, 0.1]: a raised three quarter, every section shows a lit face,
  a top and a latch edge.
- Key az 40 el 40 (from the camera's right shoulder), key x0.85, radius 4, shadow size 5 at 4096. Casts run left and away,
  so the bench under the labels is clean. A violet hemisphere fill at 0.18.
- Sections at P0 [0.265, 0, -0.8] + i * [-0.135, 0, 0.5], yaw 0.34.

## Type
Headline top left on the sweep, two lines ("Four named steps / still ahead."), width 470, dek 25 px under it with the
question on its own line (block span, wording unchanged). Seat a 0.16 fade 320, furniture seats a 0.3 fade 150.
Labels: `.lab.plain.step` 24 px, each shrunk to its own wrapped lines and set on the bench at the foot of its section's
latch edge, so the four read down the frame in step order.

## Checks in code (all throw)
count is an integer; pills === N; lever arms === sections === N; a label never leans on the section behind its own; each
label is below the one before; every label stays inside the safe area.

## Acting (not run, as ordered)
Each lever is tried in turn and springs back (`fn`, rotation about its spindle, rest at t 0), the cart's search screen
flicks through three states, the monitor nods (`swing`). `TXT.film` with the same `develop`. The motion plate was NOT run.

## Renders this round (5 looked at)
1. First build, key from the left, plain sections with a rose and a lever. Read as lilac slabs on a plank floor. qa FAIL
   (a stave seam through label 4).
2. Backplates, lock cylinders, thrown bolts, sections yawed, key turned to az 40, boards running to the camera, oak nosing.
   qa FAIL: the engine's contact (sized footprint + 0.2 m) laid a dark band under label 2.
3. Own narrow contact per section instead of TXT.contact, pills shrunk to their words, deeper sweep, wider row step.
   qa pass. The counter sat on the monitor's top edge.
4. Cart height 0.9 and door 0x7f66d4. qa pass. The cart's worktop went dark: its engine contact lay on the bench plane.
5. (last) `TXT.contact(R, cart, { y: FLOOR })`. qa pass, fails 0, warns 1 ("console error: TXT: ROOM IN FRAME [r1]. A
   verdict, not a defect: this snapshot shows its room"). value_register ok: median L* 46.9, near black 0.000, grey mid
   0.011, vivid 0.893.

## Self score 8.2. Still weak
- The section faces are one flat violet each; only the hardware, the oak top and the latch edge say door.
- The bench's boards run to a far edge against a plain sweep, so it can read as a floor meeting a wall.
- The sweep behind the type is a flat blue violet field.
- The brass takes the bench's red and renders amber orange.
- The acceptance lines in the brief describe the corridor plan (cart a third of the frame, four doors, the patient through
  the last panel). This concept has no doors, corridor or patient by design, so those lines are not met.
- Label 1 touches the foot of the cart's keyboard tray.

---

# Hard-fail repair (fresh artist), slide 09: the round 3 recomposition, four doors in one wall

## Findings taken
gates-r3.md (All, Frame 9), r3-slide-09.json (6.9, crafted 6: flat violet faces, hot red bench, cart cut off), r2-slide-09.json.

## The picture
FIG.steps_before_clinic chassis `clinic_portal` doors (leaf closed) stand in one apricot plaster wall, pitch 1.48 m. Added in
the slide, on each chassis leaf: proud oak stiles and three rails, a raised field in the lower and upper panel, oak grain
maps (straight grain, turned for the rails), a steel lever on a rose on a long plate with two screws, a lock cylinder with a
brass plug above it, a keeper plate with screws on the latch jamb, a satin kick plate. The chassis' own front lever is hidden
so the new set stands on the stile. Frames are lilac anodised aluminium (chassis `frame` option). Plum vinyl floor with a
fleck and no seam, the people sweep turned to stand across the far end (violet, no horizon line).
An out of frame bulkhead (2.6 m up, 1.2 m deep) keeps the key off the leaves above the lock rails, so the top of the frame
falls to plum shade (kicker and counter clear 4.5 with no plate) and the levers stand in the light.
The lit kit `workstation_cart` (height 0.82, my greeked search screen) stands whole at the far end of the row, nobody at it.
Warm light shows under the nearest door only (an emissive strip, a short additive fall on the floor, a small point light,
a dim amber vision pane). The other doors' sills are steel so only that threshold is warm.

## Camera, light, world
Perspective, fov 27.9, CAM [-4.21, 1.19, 1.97], LOOK [5.38, -0.5, -0.47]: lock rail height, looking along the wall, every
leaf cropped by the top edge, the four levers a near level row. Key is the deck's declared az -55 el 32 (x0.62, radius 4),
studio env 0.5, hemi 0.3, violet hemisphere fill 0.2. TXT.studio (w 70, d 44, radius 5, floor 0x5a4572, wall 0x80609e),
rotated -90 degrees and moved to x -5.

## Why the order runs toward the viewer, and the cart is at the far end (the one departure from the critique)
The critique asks for the cart whole in the near corner. From lever height a near cart is as tall as the frame, and the
two long step labels can't stand beside far doors a tenth of the frame wide. So the row is turned round: step one's door
is by the cart at the far end, step four's door is nearest, with the warm light under it. The labels then read top to
bottom in step order, each at the foot of its own door's latch jamb, the long ones where the floor is wide, and the type
closes the row at the bottom. The cart is whole, about 0.28 of the frame height (the brief asks a third, which collides
with the counter above it or the first label below it).

## Type
Headline bottom left on the plum floor, two lines, width 440, top 968. Dek 16 px under it, the question on its own line.
Seats: furniture a 0.3 fade 150, type a 0.3 fade 260. Step pills `.lab.plain.step` 24 px, shrunk to their own lines.

## Checks in code (all throw)
count is an integer; pills === N; rm-leaf === lever arms === doors === N; each step label below the one before; labels in
the safe area and clear of the headline; the cart uncropped and at least 0.28 of the frame height.

## Acting (rigged, motion plate NOT run, as ordered)
Each lever tried in step order and sprung back (`fn`), the light under the last door breathes (`fn`), the cart's search
screen flicks through three states (`fn`), the monitor nods (`swing`). TXT.film with the same develop.

## Renders (5 looked at, two failed renders not counted)
1. First build. qa FAIL: counter on the cart's screen, kicker on bright oak, an edge through the headline from the warm fall.
   Doors blown orange, floor neon.
2. Bulkhead shade, darker palette, steel sills, cart lowered and moved off the counter, smaller fall. qa FAIL (edge and
   contrast on the headline from the spill light).
3. Peach oak, grain maps, dustier floor, spill light cut, headline down 20 px. qa pass.
4. Finer straight grain, spill lower. qa pass.
5. Spill light 0.13. qa pass, fails 0, warns 1 ("console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect: this
   snapshot shows its room"). value_register ok.

## Self score 8.1. Still weak
- The cart is at the far end at about 0.28 of the frame height, not in the near corner at a quarter of the frame.
- The camera is at 1.19 m, a little above the levers, not exactly at lever height.
- The kick plates are plain satin planes, and the plum floor is 45 percent of the frame with only a fleck and a grade.
- The first step's label sits just under the cart's casters.
- The frame is still strongly violet and apricot (vivid about 0.86).
- The brief's acceptance lines for the corridor plan (patient through the last vision panel) are not met by this
  recomposition, as in round 3.

---

# Round 4 small repair (fresh artist), slide 09

## Findings taken
gates-r4.md and r4-slide-09.json (7.8, crafted 7). Same picture, same type, every printed string unchanged, rig unchanged in kind.

## What changed
- THE CORRIDOR NOW ENDS. The door wall runs 0.7 m past the first step's door (XE = wallEnd + 0.7) and meets an end wall
  across the row's far end: lilac paint (0x8379c6) over a plum dado (0x55448c, 0.9 m), a pale dado rail and skirting,
  an oak handrail (K.bar, radius 21 mm, returned to the wall) on steel brackets with roses, a plum floor contact.
  The out of frame bulkhead turns the corner (a 1.8 x 6 m slab at 2.6 m), so the head of the end wall falls to plum shade
  and the counter stands on it. The studio sweep is still built, now hidden beyond the end wall.
- THE CART: height option 0.9 (was 0.82), moved to x = xOf(N-1) + 1.16, z 0.66 (was + 2.1, z 0.78), so about 0.95 m toward
  the camera and against the end wall, where its cast falls on the dado. The code now throws under 0.31 of frame height
  (was 0.28) and throws if the cart box comes within 24 px of the first step's lever. It is NOT the full 1.5 m: at 1.5 m
  the casters stand on the first step's pill and the monitor rises into the counter (projection in out/2026-12-22/tmp/proj9.py).
  The taller worktop makes up the size instead.
- NEAREST DOOR GRAIN: its own leaf, stile, field and rail materials with a quiet map (70 strokes, 5 to 19 px wide, alpha
  0.018 to 0.058, against 260 strokes at 0.04 to 0.14) and txRelief 0.45. The other three doors keep the old grain.
- FLOOR: fleck count 9000 to 5200 at about half the alpha. The warm fall from under the last door is now a 2.0 x 1.25 m
  feathered additive pool (opacity 0.8) running out toward the type, faded to nothing before the headline.
  The rig's breathing drives the new opacity (0.8, swell 0.25).

## Renders this round (3 looked at)
1. End wall 0xb596d2 over 0x7a5596 read hot magenta, pool too faint.
2. End wall 0x8f86d0, dado 0x55448c, lilac trim, pool opacity 0.8. qa warn: worst-point contrast 4.4 on the counter.
3. (last) Bulkhead return 1.8 m, end wall 0x8379c6. qa exit 0, fails 0, warns 1 ("console error: TXT: ROOM IN FRAME [r1].
   A verdict, not a defect: this snapshot shows its room"). value_register ok: median L* 40.5, near black 0.003,
   grey mid 0.004, vivid 0.840. Render sha256 3368ef5f2973894085ce786c30f7ed25691082d4d038c02441dd501a49f715e4
   (out/2026-12-22/work/render-09/slide-09.png). qa ran on a one frame dir, so standing furniture was not compared.

## Self score 8.2. Still weak
- The warm pool is a faint band between the last pill and the headline; the lower right floor is still a large quiet plum field.
- The cart moved about 0.95 m, not 1.5 m, and its casters still sit just above the first step's pill.
- The handrail starts 0.3 m from the corner, right behind the cart's mast.
- The frame is still strongly violet and apricot (vivid 0.84).
- Motion plate NOT run, as ordered. The t = 0 picture changed, so the plate on file is not evidence for this frame.
