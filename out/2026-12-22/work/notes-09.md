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
