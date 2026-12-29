# Notes, slide 05 (round 1 artist)

## Concept
Concept 1 from runs/carousel/2026-12-28/briefs/slide-05.concepts.md, THE LINEUP WALL. Painted blue block wall (kit `lineup_wall`, its own rules off) with white rules every ten points. Four pilasters stand proud of it (0.56 m deep, rounded, with an enamel coping), each FIG share x K_M (0.09 m per point) tall, coloured coral, teal, yellow and violet. In front of them: `street_sweeper` (driver off, beacons on), a red `sedan`, an empty lime ring (false calls), and a `bicycle` turned side on with a `grackle` (scale 1.8) on its saddle. Every spot has a CH.flag lime ring, because all of them were flagged. DOM `.lab` pills (explainer cyan, not lime) are pinned with CH.pin at each pilaster head.

## Camera, light
Perspective, fov 25.5, eye at (-4.6, 6.6, 31.5), CH.aim puts (XC, 2.3, 0) at screen (548, 442). A raised raking view from the left. Key az -62 el 40, CH.KEY_SCALE 1.45, studio env 0.62 and hemi 0.42 so the pilasters throw casts onto the wall. Four SpotLights (280, angle 0.34) overhead put a pool of light on each spot. The floor is my own scuffed concrete plane (violet 0x8a78ea, tyre arcs, broom swirls, saw cuts, bump) laid over TXT.studio.

## Type
Low: hook (fit 72 to 86, 2 lines) and dek (29 px) over the floor, the foot of the block at y 1178, seated with CH.seat a 0.5. Frames 4 and 6 put their type in the sky.

## Checks in code
FIG keys exact, the shares sum to 100, each label's text equals FIG share + %, each pilaster bbox top = share x K_M within 3 mm, the order runs strictly down, the sweeper has at least two gutter brooms.

## Motion
The gutter brooms spin at plus and minus 4.2 rad/s, the beacons blink (0.9 s), the grackle turns and hops (fn), the four rings pulse. Probe: ok, changed_share 0.0138.

## Renders
1. Too close: the sweeper filled the frame. 2. Pulled back, but the floor was pale peach (low contrast) and the lineup cropped at both sides. 3. Violet floor, K_M 0.09, pitch 2.95, whole lineup in frame. 4. Smaller type, aim lowered. The spotlights did not show. 5. Deeper pilasters, stronger key, lower env, spot 280. The casts and pools now read. 6. fov 25.5, lineup larger, foot wash 0.72.

## Gates (render 6)
qa WARN, fails 0, warns 3: top-loaded composition (bottom third 73% of craft density), ROOM IN FRAME verdict, worst-point contrast 4.3 on the claim ids (box mean 5.2). value_register pass (grey mid 0.002, vivid 0.867, near black 0.018).

## Still weak
- The pilasters still lean toward a bar chart read: the camera is near frontal, so their side faces show little.
- The lower 40% is plain floor under the type (qa's dead lower zone).
- The bicycle and grackle are small at 432 px.
- The coral coping is close to blown under its spotlight.
Next: bring the eye lower and further round (about 40 degrees off square) so the pier sides and casts carry. Bring the sweeper forward toward the lower left so it reaches into the type zone. Cut the spot over spot 0.

## Repair round (r1 critique 6.4, flow.json), fresh artist
Ruling: police lineup straight on, long lens, sweeper in side profile, bike and grackle readable, empty lime ring at 8 kept, painted pillars with caps and plinths.
- Camera: level along -z from (XC, 7, 36), fov from frame width (X -1.25 to 10.95 m on the wall plane), lens shifted with camera.setViewOffset so the wall foot lands at y 724. Verticals parallel, one px/m on the wall plane for every pillar (code throws if any pillar draws at another scale, or the shift misses).
- K_M 0.115 m per point (50% = 5.75 m). Rules every 10 points stop at 50 (clear of the kicker, which qa had failed with rules through it), half ticks at 5 to 45.
- Pillars: concrete plinth, gloss enamel shaft (radius 0.07) with two raked flutes, neck ring and bullnosed cap; cap top = HT within 3 mm (checked).
- Wall: kit lineup_wall 30 x 16, joints softened (rw-joint cloned at 0.8 of the wall blue), a transparent paint wear film (faded patches, touch up squares, bumper scuffs, drips under rules, dark base band). Floor saw cuts removed (they ran through the type).
- Suspects: street_sweeper rotated +90 deg (side profile, cab toward the lineup, hopper cropped at the left edge); crossover (red, yaw -0.3, nose to camera) replaces the boxy sedan; bicycle side on beside the 3% stub, grackle at scale 2.3 on the saddle. CH.flag rings w 0.34 round all four; accent measured 0.43% of pixels within RGB 30 of #C8F22B.
- Light: deckRig key az -58 el 38, KEY_SCALE 1.4, four overhead spot lamps.
- Type: bottom left over the floor, hook 2 lines, dek 27 px 3 lines width 920, top computed below the nearest ring.
- Motion: gutter brooms spin +-5, beacons blink, grackle turns 0.9 rad and hops, rings pulse 0.09, crossover emissive lamps blink as hazards. Probe ok, changed_share 0.0101.
- Renders this round: 5. Gates last: qa WARN fails 0 warns 2 (top-loaded composition, ROOM IN FRAME verdict), value_register pass.
- Still weak: the lower third is plain violet floor under the type (qa top-loaded warn); the gutter brooms sit behind the car so their spin reads small; the sweeper's cab glass is mostly clear.

## Round 3 (final) rebuild, fresh artist
Ruling kept: police lineup, straight on level camera with lens shift (one px/m on the wall plane, code throws otherwise), honest pillar heights from FIG x K_M 0.115, DOM pills 50/39/8/3 pinned at each head. Backup of the r2 file: out/2026-12-28/work/slide-05.r2.html.
- Layout: wall foot at BASE_PX 1100 (was 724), frame X -1.4 to 12.0 m, CAM_Y 6.2. Tyres and rings now land about 1110 to 1165 px, footer clear. Pillars SX [1.3, 6.3, 8.25, 9.5].
- Type moved to the top of the wall (hook left 84 top 168, dek follows). A smooth painted plaster header band (y 7.3 m up, bullnosed ledge casting on the block) sits behind the type so no mortar joint strikes a line (qa had failed three strike rules before it). Code throws if the dek bottom comes within 24 px of any pill.
- Suspects at one common scale SUS 0.8: whole sweeper in true side profile (gutter broom, belly broom, cab, tank, hopper all in frame), crossover yaw -0.22, empty ring at 8%, bicycle with grackle at scale 2.6. Code throws if any suspect is cropped by the frame or overlaps its neighbour on screen.
- Floor: sealed scuffed peach concrete 0xdc9276 (tyre streaks, heel scuffs, one saw cut, aggregate, no swirls), roughness 0.42, opacity 0.86 over mirrored clones of wall, pillars and suspects (soft gloss reflection). Studio pushed 24 m down out of the reflection.
- Light: deckRig key az -58 el 38, env 0.42 hemi 0.3; four hard spot lamps (shadow casting, intensities 560/380/230/260) hanging from pivots above the frame, each with an additive air cone that fades to zero at the floor (the cones had turned the lime rings yellow; now lime within 12 Lab = 0.71% of the frame).
- Motion: lamp pivots swing (amp 0.09, about 3.1 to 4.2 s), gutter brooms spin +-5, grackle turns 1.1 rad and hops 0.3 m, beacons and hazards blink, rings pulse. Probe ok, changed_share 0.1277.
- Renders this round: 5 good (3 failed on my own crop/overlap checks, fixed by placement). Gates last: qa WARN fails 0 warns 4 (NO ROOM IN FRAME console note, site line worst point 4.3, claim ids worst point 3.4 box mean 4.3, hook safe zone at 84,168 margin 80), value_register pass (grey mid 0.02, vivid 0.8, near black 0.002).
- Still weak: the bicycle and grackle are small beside the vehicles; the hopper reads as plain white panels at 432 px; the claim id line sits on the busy reflection (contrast 3.4 worst point).
