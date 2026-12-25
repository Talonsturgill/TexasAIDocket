# Notes, frame 03, THE SEARCH (2026-12-22)

## Concept (picked 1 of 3, see runs/carousel/2026-12-22/briefs/slide-03.concepts.md)
The trodden clinic carpet as the deck's one TXBENCH relief, seen from a steep raking camera rather than straight plan.
Why not plan: in a 4 m plan the shoes are 81 px wide at 1080 (acceptance asks 150) and sills read as chart bars (standing charge 1).

## How it is built (no three.js, no kit)
- World in metres: X right, D = distance from the door wall toward the camera (wall face D = 0).
- `TXBENCH.relief` renders ONE plan canvas (MP 520 px/m, plan x = camera forward, plan y = X) so the chassis key (az -55, el 30)
  comes from behind the camera's left shoulder. Heights: loop pile on 0.5 m quarter turn tiles, pressed prints (crush), embroidered
  kept prints and running stitch (THREAD), ribbed rubber mats, brass sills, a heightfield pair of rust shoes (upper, gum sole, laces, opening).
- A camera pass (pinhole, 3.0 m up, 45 degrees down, FOC 1450) reprojects the plan per device pixel. Shoes get a ray march for parallax.
  The wall, door frames, reveals and the corridor floor beyond are shaded analytically with the same light and tone curve (`lit`).
- Counts: doorways, sills, mats and pills all loop over FIG.data_sources; sills and mats are counted back from the material buffer and throw.
- Kept walks = CH.ROLE_SEEDS.length (3), one step length 0.68 m and the shoes' size; other walks never share that step.
- Type: right column x 598 to 1000, y 628 down, prints thinned by TXDECK.reserveMask; CH.seat a 0.44.
- Motion: window.txMotion with develop(c, t): sheen down each stitched walk, sill gleams, doorway light. Zero at t = 0.

## Renders
1. (failed, not counted) shoes 58 px at 432: camera moved lower and closer (HC 3.0, ZC 5.6, FOC 1450).
2. First look, about 6.5. value_register refused: vivid 0.152. Doorways were grey shade, thread read purple, mats moire, prints clumped at mats.
   Changed: saturated pile greens, corridor lit warm cream, wall deeper apricot, thread albedo bluer so it lands on bluebonnet under the warm key,
   mat ribs run with the walk, overlap rejection and more walks, stitch tails curve to the heels, type inside the 80 px margin, pills 24 px.
3. Gates pass (vivid 0.634, grey 0.164). About 7.3. Weak: green too neon, corridor through the doors read as speckled panels, only 58 unkept prints, flat wall.
   Changed: pile pulled back toward sage, corridor gets terrazzo divider strips, softer chips and its far wall with a baseboard (depth), wall mottle and falloff,
   24 walks a door with a tighter overlap rule, stronger seat under kicker and counter (qa worst point contrast 4.0).
4. Gates pass (vivid 0.439, grey 0.213). About 7.8. Corridor now reads as a floor with its far wall. 125 prints.
   Changed: a soft warm pool of the key where the walks arrive (soft light, canvas), wider seat under kicker and counter.
5. Gates pass (qa pass, fails 0, warns 3: two console info lines and "busy art under text" 0.03 under the hook; value_register ok,
   median L* 55.1, near black 0.000, grey mid 0.222, vivid 0.437). Self score 8.0.
6. Same picture; the seats are drawn once on their own layer with CH.seat and composited in develop, because seven canvas blurs a frame
   made the motion plate take over 20 minutes. Metrics identical to render 5.

## Still weak (for a rework artist)
- The wall band is a flat apricot plane with the kicker and counter seats sitting on it as soft plum smudges. It is hand shaded in `wallShade`;
  a wainscot or bumper rail was considered and left out because the right pill is wider than its doorway.
- The running stitch between the embroidered prints can read as a dashed diagram line at 432 px. It is real relief (THREAD material, 6 mm proud).
- The lowest fifth is quiet pile with only the claim ids and site line.
- The light is even: nothing in the room casts a large shadow, so depth comes from perspective and the shoes' cast only.
- Faded prints fan thickly just under each mat and overlap there.
- The thread albedo is #3a5fb6 (not the accent hex) so that it lands near bluebonnet under the apricot key.

## Checks the code makes (all throw)
FIG.data_sources is an integer; labels, doorways, pills equal it; brass sill runs at D = -0.07 and rubber mat runs at D = 0.35 counted from the
material buffer equal it; the chassis key is az -55 el 30; no stitched print inside the type box; the pair of shoes at least 60 px wide at 432
(measured 66); pills clear the kicker, counter, hook and dek; the type inside the 80 px margin; shoe ray march hits over 12000.

## Motion plate (after the last still render)
`motion_plates.py out/2026-12-22/slides/slide-03.html --out-dir out/2026-12-22/work/render-03/plate --strict`: ok true, 285 frames, 9.5 s,
acting_share 1.0, acting_shot_share 1.0, exit 0. It takes about 20 minutes (TXDECK.finish runs on every frame), so run it in the background
with a timeout over 30 minutes. The slide defines window.txMotion itself (no three.js, so no TXT.act or TXT.film), like 2026-12-17 slide 03.
