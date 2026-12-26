# Notes, frame 07 (The conditions, "Every funded site will measure outcomes")

## Concept (concept 1 of runs/carousel/2026-12-25/briefs/slide-07.concepts.md)
A pressed brushed steel record plate (0.6 x 0.45 m) on a mesquite bench, raked three quarter with a long lens (never plan,
standing charge 1). Three grooves 6 mm deep, empty, one per FIG.outcome_measures (throws if FIG != headings count). Each groove
has a pressed blank heading tab (2 mm, soft shoulder) at its left carrying the DOM label. Two riveted galvanized strips below
carry "Compliant software only" and "A plan for rural provider independence". Four domed corner rivets, heat blued edge
(temper band straw to violet to navy in the albedo plus a blued side material). A dial indicator on a magnetic base off frame
right reaches in and rests its ruby contact point in groove one: needle at rest, nothing measured. No accent anywhere.

## Camera and light
txthree, perspective fov 15, elevation 36 deg, yaw 5 deg, distance 3.05 m, plate centre aimed to screen (540, 890).
Chassis key (az -50, el 36) via CH.rigSpec/rigOpts, shadow map 4096 at 1.5 m. TXT.studio with warm wall/top for the room,
then a custom PMREM environment (cream dome, butter softbox high left, teal strip behind, lavender panels) so the steel
reads warm silver, not tinted glass. develop(): far bench blurred (lens), sharp from just above the plate down.

## Type
Hook centred, top 150, 2 lines (fit 74 to 98); dek centred under it (data-follow 22). Both over the soft far bench, seated
with CH.seat a 0.4 fade 220; furniture seats a 0.3. Labels are DOM `.lab.stamp` (no pill, navy ink on steel), pinned with
CH.pin and rotated to each surface's projected slope. The code throws if the dek bottom runs onto the plate.

## Motion
needle `swing` (z, amp 0.5, period 2.6), plunger `bob` (0.0012 m), key glint `fn` travelling the plate.

## Renders
1. Steel read as cyan glass/UI tray; tabs overlapped grooves; qa refused 6 strike-throughs (labels taller than tabs, plate
   edge through the site line).
2. Re-laid rows (tab left, groove right, same row), tabs 50 mm deep, plate raised to y 890. qa WARN. Still blue.
3. Custom warm environment: plate read brass. qa WARN 1 (room-in-frame verdict only).
4. Cooler env, tab shoulders, galv strips, dial tilted to camera. qa FAIL 1: strip label struck by the slanted strip edge.
5. Yaw 10 to 5, labels rotated to slope, crystal hidden (read as a pearl). qa WARN, value_register ok.
6. Dial face moved in front of the bezel cap (it was inside the body): ticks and red needle read. qa WARN (fails 0,
   warns 1: console "TXT: ROOM IN FRAME [r1]" verdict), value_register ok (grey 0.105, vivid 0.373, near black 0.007).

## Still weak
- The blurred bench under the headline is very orange and the teal low seats tint it olive near kicker/counter.
- The galvanized strips read a little flat and pale, close to "label cards"; spangle barely shows.
- Plate cast shadow on the wood is thin; contact is mostly the soft patch.
- Labels are horizontal DOM type rotated by about 1 degree; could read as overlaid at full size.

## REWORK r1 (critique out/2026-12-25/critiques/r1-slide-07.json, scored 6.2)
Round one backed up at out/2026-12-25/tmp/slide-07.r1.html. Same concept, rebuilt per the critique:
- Camera: fov 15, el 29 deg, yaw 22 deg (camera front right), dist 3.8, aim (0,0,0.06) to screen (560,880). Plate 16 mm
  (10 mm floor slab + 6 mm cut layer), blued steel sides (blued-steel-edge, banded navy/violet map, clearcoat), no painted
  temper fringe and no ring band (that was the "chromatic fringe").
- Grooves: cut layer extruded with a 1.6 mm bevel (bevelOffset -LIP) so every groove has a rounded machined lip; the cut
  layer's side triangles are regrouped: outer outline gets edgeMat, groove walls and lips get lipMat (polished). Floors
  in floorMat (machined, blue tinted). Count of rows checked against FIG.outcome_measures.
- Tabs removed (raised strips read as form fields). Headings are DOM `.lab.stamp` laid onto the steel with an affine
  fitted to the projected x and z axes (`lay()`), depth axis eased to 0.72 so they read at feed size.
- The two conditions moved off the plate to a separate galvanized tag (spangle + bump, pressed border bead, two rivets,
  brass grommet) lying on the wood in front, square to the lens (rotation.y = YAW) so both lines run level (a sloped tag
  made qa's axis aligned boxes collide: "text collision 81%"). A steel chain (alternating torus links on a Catmull-Rom
  path) runs from a brass grommet at the plate's front left corner over the edge to the tag.
- Dial indicator stand now in frame on the wood behind the far edge (PX 0.16, PZ -0.315): navy enamel magnetic base,
  chrome sole, switch and lever, knurled post collar, clamp, straight arm, dial above groove one, ruby contact on the
  groove floor (throws if outside groove one). Kept sharp by a focus mask column around the stand.
- Bench: varnished mesquite boards 140 mm with staggered butt joints, real seams, quiet grain, clearcoat sheen. The far end
  falls into a plum violet "shelf shade" plane (0x6a10a8 @0.6): the quiet the type sits in (orange + navy mixed to grey and
  failed value_register at 0.336; plum keeps chroma).
- Type: hook top left (left 72, top 150, width 800, 3 lines), dek left under it (width 660). Seats: hook/dek a 0.46,
  furniture a 0.4. Lens: far bench blur 6 px, sharp from plateTop-50.
- Renders: 7 and 8 failed my own checks (tag into footer, dek onto plate); 9 grey 0.301; 10 grey 0.336 (far shade grey);
  11 tag label boxes collided; 12 tag off left; 13 tag moved right, bead; 14 final: qa WARN fails 0 warns 2 (ROOM IN FRAME
  verdict; dek worst-point contrast 4.1, box mean 5.3), value_register ok (grey 0.255, vivid 0.376, near black 0.008).
- Still weak: the tag square to the lens reads a little like a placed card, and the chain runs straight down screen; the
  steel leans warm toward brass under the warm env; groove lips mirror the wood and read copper.
- Motion: the first strict plate failed ("reads as a slideshow (4% of its frames act, 50% needed)"). The rig is now
  stronger: needle swing amp 1.1 period 1.9, dial face spin 0.55 rad/s (the bezel being zeroed), plunger bob 3 mm, glint
  sweep 0.3 m with an opacity flare, the shelf shade breathing (opacity 0.6 to 0.72), odd chain links shivering. The still
  is unchanged at t = 0 (same value_register numbers).
- Coordinator said finalize: the second strict plate run (stronger rig) was stopped before it finished, so the rig has not been measured yet. Final still: qa WARN fails 0 warns 2, value_register ok. Self score 7.6.

## REBUILD r2 (concept 2, after r2 critique 7.5: grooves printed, chain rigid, thin plate edge)
Round two plate slide backed up at out/2026-12-25/tmp/slide-07.r2.html. New slide: three clear rain gauges (104 mm x 360 mm,
count = FIG.outcome_measures, throws on mismatch with the three heading ids and with the gauges drawn) strapped in
galvanized brackets (back strap, two bands, bolts, screws) to a 2x6 cedar rail on a 4x4 cedar post, all dry. Each has a
funnel collar and cone, an inner measuring tube with tick-only graduations (no numerals), a moulded base cup. Glass reads by
its edge via a fresnel ShaderMaterial skin (bright inside the edge, navy at it). A galvanized tag (pressed bead, brass
grommets, rivets) hangs on two wires under the rail with the two conditions laid on it as DOM type (Manrope 800, affine to the
tag plane). Cup anemometer on the post top. Metal clinic (cream ribs, clay wainscot, blue door) far behind, out of focus.
- Camera: perspective fov 30, from the front right (yaw 17 deg), eye 0.9 m, a little under the gauges, dist 2.5, aim gauge row to (562, 800). Sky: v2win with zenith 0x0d5cb4, horizon 0x5fb8ec. Chassis key az -50 el 36 (deckRig).
- Lens: focus mask rendered once (fence group white on black, override material), blurred 5 px; develop draws the GL frame blurred 9 px then the sharp fence through the mask.
- Type: hook top left 150, 2 lines in the open sky; dek under it (data-follow 24). Measure names as two-line plain navy pills (Manrope) under each gauge. Seats: hook/dek a 0.5, .src and .tx-site a 0.66.
- Motion: anemometer spin 5.5 rad/s (y); glint fn walking the row (fresnel intensity per gauge, phase by index). motion_plates NOT run (coordinator).
- Renders: 16 fail (pills overlapped); 17 pill text overflowed (mono), contrast 3.3; 18 tag lines collided (qa FAIL); 19 Manrope tag, spacing, seat: WARN 2; 20 final: qa WARN fails 0 warns 1 (SKY IN FRAME verdict only), no contrast warnings, value_register ok (grey 0.076, vivid 0.344, near black 0.000).
- Still weak: the pills read a little like UI chips; the far grass blades below the fence are large soft blobs; the tag sits square-ish and can read as a placed card; gauges cast little visible shadow on the rail.
