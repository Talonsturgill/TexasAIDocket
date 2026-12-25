# Notes, frame 4 of 9, THE LINE (2026-12-22)

## Concept (concept 1 of `runs/carousel/2026-12-22/briefs/slide-04.concepts.md`)
An architect's cutaway model of one clinic corridor (10.0 x 1.8 x 2.7 m, front wall and ceiling lifted off, white board
caps on the cut wall tops) on a violet studio sweep. The terrazzo floor is the scale: its length stands for 100, brass
strips split it into bays of FIG.risk_ceiling_pct, and the one `clinic_portal` stands at FIG.risk_ceiling_pct of 100 from
the room end. Three role models (bluebonnet) in the warm room past the door, the patient (rust) three quarters away far
down the run and cut by the right frame edge, never at a mark. Picked because the parallel camera keeps the length honest
and the patient stays unplaced. Neighbours are a plan relief (3) and an outdoor forecourt from above (5).

## Camera and light
- `CH.ortho(THREE, R, 7.8)`, az 40 (camera on the +x, +z side), el 25, D 60. The look point is settled in a loop so the
  room's top back corner lands at design px (236, 150).
- Key `{ az: -20, el: 38 }` through the removed front wall, `CH.KEY_SCALE = 0.6` (at 1.0 the cream model blew to white),
  hemisphere 0x9a86f2 / 0xf2c9a8 at 0.38, one warm PointLight in the room (4, reach 4.5).
- `TXT.studio` with floor '#6a4794', wall '#7c58a8', top '#6a5cc0', w 60, d 44 (the whole background is sweep floor).

## Kit and chassis
- `clinic_portal` (leaf open, swing 80, wall 0.25 each side, wallH 2.7, door 0xd8b48a), rotated -90 degrees so the hinge
  is on the back wall and the leaf opens into the corridor along the back wall, never hiding the room.
  NOTE: `K.make` recentres a model on its footprint and the open leaf moves that centre by about 0.49 m, so the portal is
  seated by its own sill's world position (the first render threw on exactly this).
- `person` x4 from `CH.roleModel(0..2)` and `CH.PATIENT`, `public_seating` (rows 1, perRow 3) in `CH.VINYL`.
- Own code: slab, walls, caps, room paint panel, sage wainscot, oak rail on brass brackets, baseboards, brass strips,
  four wall lights, terrazzo canvas texture. The terrazzo plane carries `userData.txGround` so `TXT.contact` lands on it.
- Role models must stand at screen x between the room's front left corner and the cross wall's edge, or the wall hides
  them: a point is hidden when (DOOR_X - x) <= (0.9 - z) * tan(40 deg).

## Checks that throw
FIG is a share of 100 and divides the floor into whole bays; strip count is bays minus 2 (the sill is the first mark);
the sill's world x equals L * FIG / 100; the doorway's share of the floor measured ON SCREEN is within 0.05 of FIG;
every role model is past the door and the patient before it; each figure is 150 px or taller (60 at 432) and under a
fifth of the frame; the patient is cut by the right edge; the model owns half the width or more.

## Type
Hook low left (left 80, top 874, width 720, two lines), dek under it at 25 px, on the sweep under the slab's diagonal.
Pills: "Predicted" (plain, above the cross wall), "Role models" (bluebonnet, under the room), "The example patient"
(plain, under the slab by him). Plain pills carry a more opaque plum so they clear contrast on cream.

## Acting
`door-leaf` (fn, the leaf swings 0.62 rad on its hinges, period 4.2 s), `room-lamp` (fn, the room's light and globe
breathe, period 2.4 s), `hall-lamp-0..2` (fn, the corridor lamps come on in turn toward the door). t = 0 is the still.

## Renders
1. (two failed renders before it: the recentred portal, then a bbox height check) First picture. Key too hot, model
   blown white, sweep magenta, role models stacked on one sight line, patient a sliver.
2. Key scale 0.6, deeper sweep, bigger terrazzo chips, role models spread, patient moved in to x 8.72. qa warned on a
   dead lower third.
3. el 22 to 25, door leaf in its own colour, looser role model group, pills moved. qa warned contrast on two pills.
4. Patient pill back under the slab beside him, plain pills more opaque, paler maple leaf. qa pass with one warn
   (`console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect`), value_register ok (grey mid 0.017, vivid 0.713,
   near black 0.004).

## Motion plate
`motion_plates.py ... --strict` passed on the third run: ok true, 285 frames, acting_share 0.574, acting_shot_share 1.0,
no errors. Log at `out/2026-12-22/work/render-04/plate-run.log`. The plate takes about 35 minutes on this machine while
nine artists render (about 7 s a frame), so the first two runs were stopped by the shell's 30 minute background limit
before they finished. Run it with a background timeout of an hour or more.

## Still weak
- The three role models are kit men standing in a loose row, a little stiff at 225 px.
- The background is one flat violet sweep with no horizon, so the top right triangle and the low right are empty.
- The door leaf lies along the back wall and reads as a panel before it reads as a door.
- The dek ends about 25 px above the claim ids.
- Self score 8.1.

# Round 2 rework (fresh artist), 2026-12-22 frame 4

Findings worked: r1-slide-04.json (both fixes), flow.json must_fix 0, weakest_frames 0, cross_frame 1 (seat smudge) and
3 (flat violet fill), gates-r1 All frames. Same concept (1), same model, new camera, ground and type place.
The round 1 slide is kept at `out/2026-12-22/tmp/slide-04.r1.html`.

## What changed
- Camera: still `CH.ortho`, now az -60 (behind the room, on the -x +z side), el 24, SPAN 8.0. The whole 10 m floor is in
  frame end to end along the frame's diagonal. The look point is settled so the model's screen box lands with its right
  edge at 1046 and its bottom at 1198 (`FIT`), and a check throws if any corner of the model leaves the frame.
- Model: the room's end wall is lifted off too (a low board stub is left), a far end wall with wainscot closes the run at
  x = L, the slab stops at the end wall. Floor strips are a satin brass inlay (`brass-inlay-satin`, 75 mm wide) so they
  read at 432 px. Seats moved to 0.7 L. Three hall lamps, not four.
- Cast: role models at (0.42, -0.6), (1.08, -0.42), (0.56, 0.4), all pose `stand`, facing the door, backs three quarter
  to the camera. Their shirt albedo is CH.ACCENT times 0.56 so it lands near the pill's bluebonnet under this key
  (flow spine note). The patient stands WHOLE at 0.9 L, facing the door, at no mark (a check throws within 0.4 m of any
  mark). He is about 17 percent of frame height, so charge 2 holds.
- Ground: plum `TXT.studio` sweep (floor #5a2c8c) and my own `sweep-light-pool` plane, a canvas texture whose colour is
  driven by distance from the slab's footprint (apricot at the slab, rose, clear by 1.9 m) with a painted contact
  occlusion hugging the foot. Blurred once so it has no contour steps (the first try struck the claim ids with them).
- Light: key `{ az: -42, el: 40 }`. NOTE the deck rig's az puts the key at (sin az, cos az): -42 is the camera's side.
  136 backlights the model and throws wall shadows forward on the sweep (render 2, worse, reverted). Shadow box 26.
- Type: headline upper left (left 80, top 158, width 680, two lines), dek under it at 24 px. A floated span `#rag`
  with `shape-outside` makes the dek's right rag follow the model's roofline (computed from the projected wall top,
  38 to 30 px clear). Seats cut to a 0.16 to 0.2, wide feather, the corner is already deep. Pills: Predicted over the
  cross wall, Role models on the room's back wall, The example patient over his head, all clamped to the safe margin.
- Copy, FIG and claim ids unchanged. Acting unchanged (door leaf, room lamp, hall lamps).

## Renders this round (attempts 7 to 10 in the render dir)
1. New camera and ground. qa FAIL twice on the claim ids (pool contour bands read as a rule), pool neon.
2. Key 136 (wrong side), pool blurred, inlay strips. qa pass. Interior in shade, odd shadows on the sweep.
3. Key back to -42, shirts 0.72, dek 24 px. qa pass.
4. Warmer wider pool, shirts 0.56, shadow box 26. qa pass, 0 fails, 1 warn (ROOM IN FRAME verdict). value_register ok
   (grey mid 0.010, vivid 0.710, near black 0.000).

## Still weak
- The slab's real cast shadow falls behind the model and is hidden. What grounds it is the painted light pool and
  contact occlusion, which reads as a magenta glow rim more than an apricot floor.
- A dark navy wedge on the sweep at the far left edge (y 900 to 1050 at 1080 px). Cause not found.
- The first corridor bay behind the cross wall is partly hidden, the mark at 40 shows over about two thirds of its width.
- Figures are about 17 percent of frame height. The whole floor in frame caps them there.
- Self score 8.2.

## Motion plate, round 2
One strict run, stopped by its 12 minute cap (exit 124) before it finished. No verdict. Not retried, as instructed. Log `out/2026-12-22/work/render-04/plate-run-r2.log`. The rig is the round 1 rig, which passed then (acting_share 0.574), on a new camera.

# Rebuild round (fresh artist), 2026-12-22 frame 4: concept 3, THE SURVEYOR'S TAPE

Concept 1 (the cutaway corridor) was built twice and scored 7.7 then 7.5, so this round builds concept 3 of the concepts
file, not the Pick. Concept 2 was passed over because perspective foreshortens the run (the fifth can't be read honestly)
and frame 9 already does a perspective corridor. The round 2 slide is kept at `out/2026-12-22/tmp/slide-04.r2.html`.

## The picture
One tape measure drawn out across a studio floor, blank of numerals. The blade's drawn length (hook to the case's mouth,
5.3 m in a world where people are true size, so it reads either as scale figures on a tape or a giant tape) stands for
100 and is printed in BAYS = 100 / FIG.risk_ceiling_pct equal bays, alternating yellow and cream, with a mark per unit.
The ONE doorway (chassis `clinic_portal`, leaf open 116 degrees, vision panel lit) stands over the blade where the first
bay ends, a brass bar on two knurled posts is clamped across the blade under it, and a brass threshold runs the edge of
the room's sage floor (a 5 cm plinth) on the same line. Three role models in bluebonnet stand on the sage floor at the
hook end, in front of the blade. The patient in rust walks (pose `walk`) toward the door 3 m off the blade, in the dimmer
far side of the light, cut by the right frame edge: off the scale, at no mark. Changed from the concept's pins to the
cast's men so the accent stays a role model's shirt and the men are men.

## Camera, light, ground
- `CH.ortho`, az 50 (camera on the +x, +z side), el 30, 160 px per metre. The look point is settled so the hook lands
  at design px (300, 584). The blade runs upper left to lower right.
- Key `{ az: -15, el: 50 }`, `CH.KEY_SCALE = 0.62`, shadow box 20, hemisphere 0xa890f2 / 0xf2c9a8 at 0.36. Casts run
  right and behind the blade. The leaf is hinged on the far jamb and opens to the long side so it hides no one.
- `TXT.studio` in plum (never seen as a wall) and my own `sweep-floor` plane (txGround, txSurface false): a canvas
  gradient in world z (apricot along the tape, rose, plum by z = 2.3 in front and z = -4 behind) times a falloff in
  world x (plum past the room and past the case), so the light is a long pool along the tape and both corners are plum.
- Type: headline upper right (left 540, top 160, width 460, right aligned, three lines) on the plum behind the door,
  dek lower left (left 82, top 996, width 530, 25 px, no data-follow) on the plum foreground. Seats a 0.14 and 0.2.
  Pills: Role models (bluebonnet) over the men, Predicted over the door head, The example patient left of his chest.

## Kit and own code
`clinic_portal` (seated by its own sill, as before), `person` x4. Own: cupped blade (BufferGeometry, canvas texture of
bays and marks, steel underside), riveted hook, brass clamp, plinth and lino, the tape case (rounded body, cream bumper
band, face disc with steel ring and boss, screws, mouth lip, slide lock, grip ribs, wrist cord on a steel eye).

## Checks that throw
FIG is a share of 100 and makes whole bays; the texture printed BAYS bays and 101 marks; the sill and the clamp stand at
L * FIG / 100; the doorway's share of the drawn blade measured ON SCREEN is within 0.05 of FIG; both blade ends are in
the safe frame; every role model is past the door; the patient is on the long side and more than 1 m off the blade and
cut by the right edge; every figure is 150 px or taller and under a fifth of the frame; the case is whole in frame; the
blade owns half the width or more.

## Acting (plate NOT run, as instructed)
`door-leaf` (fn, swings 0.7 rad, period 4.2 s), `door-panel` (blink), `slide-lock` (bob on x), `tape-hook` (swing).

## Renders (attempts 11 to 15 in the render dir, one failed on a bbox check)
1. First picture. Neon magenta floor, case cut by the right edge and hiding the patient.
2. L 5.3, 160 px per metre, hook lower, patient moved to z -3 and cut by the edge, cream door leaf, calmer ramp, aubergine
   case. qa warned kicker contrast 4.3.
3. Light pool falls off along x too, furniture seat 0.3. qa pass, 1 warn.
4. Case grip ribs and wrist cord. qa pass, 0 fails, 1 warn (`console error: TXT: ROOM IN FRAME [r1]. A verdict, not a
   defect`). value_register ok (grey mid 0.010, vivid 0.825, near black 0.006).

## Not met from the brief's acceptance, by design of the rebuild
The acceptance lines name a cutaway corridor; this is the tape. The dek's picture sentence is kept word for word ("The
doorway stands at that mark on the floor"), which is still true of this picture.

## Still weak
- The violet corners and the rose edge of the light pool are loud, and the pool's straight edges can read as a graphic
  stripe before a lit floor.
- The tape case is a smooth rounded body, a little toy like at full size.
- The first bay is partly behind the near door jamb, so the fifth is read from the four bays after the door.
- Role models stand in a tight clump with heavy contact pads under their shoes.
- Self score 8.3.
