# notes-04, frame 4 "Somebody was on duty and saw it"

Concept (1 of 3 in runs/carousel/2026-12-27/briefs/slide-04.concepts.md): the guard on duty. Low from behind and beside the
chassis lifeguard_chair, a kit person (resident, sit_drive with hands: left `press` pointing at the tower, right `rest` on the
arm rail, red shirt CH.GUARD_RED, white cap, navy trousers) leans forward 0.16 rad off the slats. Beyond a sliver of pool
(lane floats, coping) and a coral stucco wall, a generic hospital slab with exactly FIG.beds lit windows (InstancedMesh,
count asserted), the other slots dark violet glass, a red roof beacon.

Camera: perspective fov 46 from [2.3, 1.35, -3.5], CH.aim puts the seat at (800, 700). Tower placed by binary search along the
ray through x 300 so its roof lands at y 690 (throws if off by > 2 px). Key: deckRig light az 105 el 14 (camera side, so
the guard is lit where seen), plus a weak warm directional on the far tower.
Type: top left in the violet sky, hook 3 lines width 560, dek under it (data-follow), CH.seat a 0.42.
Film: roof beacon blink + glow, rescue tube swing, crape myrtle sway, pool ripple (normal map offset).
Checks: FIG keys, lit count == FIG.beds, dark count, guard >= 1/3 frame height, dek bottom above the tower roof.

## Renders
1. First look. Arm ran into the dek, tower a thin far skyscraper with unreadable windows, hedge near black, palms behind type.
   qa: 4 warns, drawn rule crossing dek (palm trunk / arm). value_register ok (vivid 0.71).
2. (pending) tower wider and shorter (40+18 columns, 18 floors), rose facade so the warm windows pop, hand aims at the tower
   (foreshortened, out of the type), coral stucco wall and lavender crape myrtles replace hedge and palms.
2. Tower wider (40+18 columns, ceil(983*1.07/58) = 18 floors, 1044 slots, 983 lit), rose facade, wall and crape myrtles. A
   crape myrtle stood in front of the tower (screen left is -x far ahead in this camera). qa pass (warn: SKY IN FRAME verdict).
3. Fog 0.0011, tower roof at y 662, darker glass: windows read as a grid. Tree still occluded the tower.
4. Arm aimed higher; still foreshortened (the tower lies near the view axis from behind), read as a hand at the chest.
5. Camera moved to the side [3.4, 1.35, -2.5], chair yaw 0.05, seat at (850, 700), dek width 505, tower roof y 684:
   the arm now reaches out left-forward toward the tower. (one failed render first: dek bottom 678 ran into tower check.)
6. Trees placed through the lens (screen x 640 behind the stand and 1040 at the right edge) so the whole window grid shows;
   rescue tube scaled 0.85. qa pass, fails 0 warns 1 (SKY IN FRAME verdict); value_register ok (vivid ~0.80, near black 0.01).
Probe: motion_plates --probe ok, changed_share 0.078, no unrigged or weak parts.

## Still weak (for a rework)
- The guard: the cap and a sliver of cheek/ear profile show at about 108 to 126 degrees from his front; the chair's back slats
  cut across his torso; the pointing hand is small at 432 px. A critic may call him a kit figure. Next: lean further (0.25),
  drop the top two back slats from view by lowering the camera a touch, or a sun hat.
- The coral stucco wall is a plain band across the frame (not focal but large); could take pilasters or a tile course.
- The rescue tube is a large red capsule in the centre foreground.
Self score 7.5.

## Rework, round 2 (fresh artist, 2026-12-28)
Findings: r1 critique 6.3 (mannequin guard checking a watch, flat tower on pink plinth, washed pool, lane ropes echo frame 1),
flow must_fix (lean and point at the tower, whistle cord), showrunner note (one line guard face and arm to tower, 983 kept).
What changed:
- Camera is now derived from the guard's left shoulder (BACK 1.9, SIDE_OFF 1.35, DROP 1.0, FOV 60), CH.aim puts the shoulder at
  (825, 490). Guard turned on the seat YAW0 -0.5 (away from camera, three quarters from behind, face hidden), lean 0.2, headPitch
  -0.12. Key az = camera bearing + 30, el 15, so his back is lit where seen.
- Left arm: hands target 1.2 m along shoulder->tower (straight arm, press hand). KIT DEFECT FOUND: the person's shirt field is
  clipped at the collar height (people.js bb.max.y = shirtTop), so an arm raised above the shoulder line loses its forearm sleeve
  (floating cuff and hand). Fix in slide: dirL.y clamped <= -0.04 in the person's frame. Worth a MACHINE_QUEUE item.
- Whistle cord: yellow nylon TubeGeometry lanyard, high at the nape, visible from behind.
- Tower: podium removed; violet precast body 0x553a7e, InstancedMesh fins at every bay and spandrel bands every floor (counts
  asserted), recessed crown, two stair cores rising past the roof, cooling towers, air handler, mast with the beacon. Still exactly
  FIG.beds lit windows (assert unchanged). Placed along the ray through x 280 with roof at y 700, whole tower in frame.
- Pool: lane ropes removed, water 0x009cc0 low clearcoat and env so it reads turquoise. Wall gets pilasters and caps. Rescue
  tube scaled 0.6. Fog 0.0008.
Renders this round: 11 (one failed on the 1/3 height check, one qa FAIL on a ladder rung through the site line, both fixed).
Final: qa pass fails 0 warns 1 (SKY IN FRAME verdict), value_register ok (vivid 0.82, near black 0.018). Probe ok, changed 0.126.
Still weak: the arm is foreshortened (about 140 px at 1080) since the tower lies near the view axis; the press hand curls its
index down rather than along the arm; the chair's red tube and white legs crowd the lower right; tower fins barely read at 432.
Self score 7.4.

## rebuild
subject: a generic hospital slab at dusk with exactly 983 lit windows, and on its roof's near corner the deck's lifeguard_chair with a guard in it, leaning over and pointing down the face.
shot: exterior three quarter on the tower's near corner from a camera 5 m under the roof and 70 m off, fov 58, the whole tower and its two streets in frame, the chair against the sky.
noun: hospital tower, rooftop lifeguard chair
depth: exterior, camera eye height about 42 m (roof minus 5), horizon about 0.49 from the top (hidden behind the tower).

Rebuild round 3 (fresh artist, 2026-12-28), concept 2 per out/2026-12-27/work/rebuild-r3.md. The round 2 slide is kept at
out/2026-12-27/work/tmp04/slide-04.r2.html.
- Tower: 11 floors x (57 front + 38 side) = 1045 slots, FIG.beds lit (seeded shuffle), asserted: lit count, bloom count, dark
  count, slots within 12 percent of beds, every slot projects inside the frame, tower inside x 20 to 1060, lowest floor above 1340.
  Lit window = plane with a warm room texture (ceiling light, curtain), per instance tint, plus an additive bloom quad.
  Precast fins (0.4 deep front, shallow mullions on the side so its windows show at 65 degrees), spandrel bands, a cast sill
  under every slot, glass lobby, canopy, parapet ring with coping, penthouse, air handler, beacon mast.
- Chair: K.make lifeguard_chair at CHAIR_SCALE 2.6 (drawn over life size so the guard reads; at 1:1 it was about 25 px),
  set 2.6 m in from the corner facing along the front edge. Guard: kit person sit_drive, lean 0.3, left hand aimed at a window
  three floors up and 22 m along the front face (clamped under the shoulder line for the shirt defect). Checks: guard under a
  fifth of the frame, dek above the roofline, hook above the chair.
- Street: kit road x2 (4 lanes), crape myrtles, streetlights with glows, six crossovers, a paved forecourt.
- Light: deckRig az 70 el 14 (side face lit coral, long front face raked violet), shadow box 70, 4096.
- Type: hook top left 2 lines width 920, dek under it width 600, both in the violet sky; site line seated a 0.78 (the tower base
  edge struck it, qa FAIL in renders 1, 3, 4).
- Film: beacon blink + glow, windsock swing, rescue tube swing, window bloom breathe. Probe ok, changed_share 0.131.
Renders: 1 toy block on an empty floor, pink. 2 streets and trees added, still pink. 3 windows hidden inside the body (planes at
-0.12), fixed. 4 windows lit amber but fins hid the far left and the side face. 5 shallower fins, darker precast, chair 2.6, qa pass.
6 side face mullions shallow (side windows show), guard aim lower. Final: qa pass fails 0 warns 1 (SKY IN FRAME verdict),
value_register ok (vivid 0.898, near black 0.026, grey mid 0.001).
Still weak: the guard's pointing arm is short and reads as a hand held forward, not a clear point down the face; the guard is
about 60 px at 1080. The front face is magenta more than violet, the scene reads a touch like an architectural model from above.
Self score 7.3.
