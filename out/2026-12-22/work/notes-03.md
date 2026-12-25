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

## Rework, round 1 findings (fresh artist, 2026-12-25)
Findings met (r1-slide-03.json, flow.json spine note):
- Kept prints are no longer raised THREAD shapes. They are pressed into the pile like every other print (a little deeper, 7.4 mm), and the
  crushed loops are dyed (buffer A2 carries the dye, PILE albedo mixes to C.dye with the loop light and dark variation kept). The key
  puts a rim shadow in each.
- The thread is a whipstitch of yarn: slanted strands 27 mm pitch, 12.5 mm half width, up to 13 mm high (about 8 mm proud of the loops),
  THREAD material, casting through the relief. The tail into each heel leaves along the walk's heading, so no kink.
- The shoes get a cast marched toward the chassis key (az -55, el 30) in the PILE albedo, tinted plum (C.shade).
- Two of the three kept walks now start at the last sill (KP[1], KP[2]); KP[0] starts at the first. HEELS reordered to match.
- The type no longer sits on a navy seat. `shadeAt` drops the key by 0.62 over the type column through the relief's keyMask and the
  loops there mix toward a deep green, so the pile stays green pile in shade. CH.seat on hook and dek went from a 0.44 fade 130 to
  a 0.2 fade 90. reserveMask pad 70 to 125, so no faded print sits under the type.
- Crush colour nudged (#2f7480). A pass that pulled the pile toward sage was refused by value_register (vivid 0.180), so the pile
  albedos are back to the first artist's.
Renders this round: 7 (the frame as received), 8 (all fixes, value_register refused on the sage pile, the shade read navy and the yarn
kinked at the last tail), 9 (final). Final gates: qa pass, fails 0, warns 2 (two console info lines); value_register ok, median L* 54.0,
near black 0.000, grey mid 0.148, vivid 0.433. Self score 8.3.
Still weak: the kicker and counter seats on the apricot wall are soft plum smudges (not charged on this frame, left alone). The two
walks from the last sill run close and parallel for their first metre. The lowest fifth is quiet pile.
Motion plate (rework): one strict run, stopped at the 12 minute cap before it finished, so there is NO motion verdict for the reworked
frame. The rig is unchanged in kind (stitched-walks pulse, brass-sills blink, door-light pulse, zero at t = 0; the first artist's run
passed in about 20 minutes with acting_share 1.0). `plate/slide-03-plate.mp4` is the partial file of the stopped run and
`plate/slide-03-plate.png` is the first artist's, both stale. The plate needs a run with a timeout over 30 minutes.

## REBUILD round (fresh artist, 2026-12-25): concept 2, THE CARD DRAWERS, built as the deck's relief
The Pick (the carpet) scored 7.6 and 7.8, so this round builds concept 2 whole at the same path. The carpet slide is gone from
`slides/slide-03.html` (kept in out/2026-12-22/critic_r1 and critic_r2).
Picture: two oak index drawers (FIG.data_sources) lifted onto a plum leather desk top, packed with cream record cards on edge, sage
guide tabs. Three cards (CH.ROLE_SEEDS.length) are pulled up in bluebonnet stock, two from the first drawer and one from the last.
One rust card with the same ruling stands on a ramp in a brass holder in front. Pills sit on the desk under each drawer front.
Dek's last sentence (the one that only describes the picture) now reads "Each drawer stands for one source." Every other word is the
copy of record. copy.json still says "door sill", the showrunner has to carry the new sentence there.
How it is built (no three.js, no kit):
- ONE `TXBENCH.relief` plan in metres at 2500 px/m (plan x = camera forward, plan y = X, so the chassis key az -55 el 30 comes
  from behind the camera's left shoulder). Nine materials. Heights: desk grain, oak walls, card packs (4 px a card, tops blended so
  they never beat against the plan raster), guide tabs, cards riding high, the pulled cards on a 10 degree ramp, the rust card on a
  28 degree ramp, the brass holder.
- A pinhole camera (52 degrees down, 1.5 m off, FOC 2100) ray marches the relief's own height buffer HF with a coarse max grid.
  A hit on a top or the desk takes the relief's pixel. A hit well under the top beside it (a face) is shaded by `face()` with the
  same light, tone curve, ambient and a cast marched through HF. Brass pulls are two exact ray spheres.
- Checks that throw: FIG.data_sources integer, labels, drawers, OAKF islands counted from the material buffer equal it, UP islands
  equal the cast, one RUST island, key az/el, rust card at least 60 px wide at 432, pills clear all type, type in the safe margin.
- Motion: window.txMotion (pulled-cards pulse, brass-pulls blink, rust-card sheen), zero at t = 0. The motion plate was NOT run
  this round (showrunner's order).
Renders this round:
10. First look, about 7. Reads at once. Wrong: the first drawer ran off the left edge, the pack tops beat into a wicker hatch
    (cards rotated against the plan raster), comb teeth where faces flipped between relief pixel and face shading, seats as dark
    blobs on an already dark desk, neon brass, rust too salmon. qa pass (warns only), value_register ok (vivid 0.882, grey 0.027).
11. Scene scaled to fit (FOC 2100), cards 4 plan px each with blended tops (the wicker hatch is gone), faces chosen by "hit well under
    the top beside it" instead of the gradient (comb teeth gone), seats cut to 0.1, muted brass, rust darker. About 7.6: subject small.
12. FOC 2200, drawers 0.52 m long, tab in the same place on the rust card and all pulled cards, type column 310 wide. About 8.0.
    qa warned on 22 px pills, so pills went back to 24 px and the type moved up to clear the last pill.
13. Final. softness 6 and no visBlur (cast_fraction 0.419, a true figure, 0.9 with the blur was desk grain), oak grain runs along
    the side walls, rust albedo #8c4a3a so the card lands on rust, a warm pool on the still life.
    Gates: qa pass, fails 0, warns 3 (two console info lines, and one "drawn rule crosses the dek, could not be measured" at
    692,741 281x1, which by eye is desk grain, no edge is there). value_register ok: median L* 37.4, near black 0.000,
    grey mid 0.020, vivid 0.895. Self score 8.2.
Still weak (for anyone after me):
- The desk is one large plum field (median L* 37), the deck's darkest frame beside apricot rooms. Top band and the strip above
  the footer are quiet leather only.
- Cards riding high show small comb ticks on their top edge (a rotated 4 px wall against the plan raster).
- The label holders on the fronts are blank cream, the labels are DOM pills on the desk under each front. The last pill runs
  30 px under the dek column's left edge (26 px of air above it).
- Pulled cards are 10 degree ramps of solid colour with ruling. No gap is modelled behind them in the pack.
- The dek is nine lines in a 310 px column.
- The motion plate has not been run on this picture.
