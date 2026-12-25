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
