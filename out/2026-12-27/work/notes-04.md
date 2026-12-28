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
