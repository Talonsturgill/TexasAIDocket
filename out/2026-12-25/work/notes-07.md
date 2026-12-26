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
