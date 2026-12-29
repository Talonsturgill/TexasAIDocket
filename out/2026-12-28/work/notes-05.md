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
