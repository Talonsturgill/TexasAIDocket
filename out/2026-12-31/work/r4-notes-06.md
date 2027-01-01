# Slide 06, round 4 repair notes

Findings fixed (art_review.r1.json frame 6 refusal, critiques/r2-slide-06.json 7.6): the camera was high and far, so at 432 px the 745 toys read as a white waffle/tray of icons; rigid lattice; empty lower felt.

## What changed (one pass)
- Camera: no longer EL/YAW orbit around the centre. A fixed short-lens position held low off the Gulf, CAM {yaw 28, h 0.82 m, dh 1.58 m}, placed with TXT.frame; the aim point and the angle of view are fitted (80 iterations) so the toy points (every toy's footprint corners at board and roof height) span x 50 to 1030 with the farthest roof at y 190. Fitted fov 86. Throws if the fit misses by 4 px or the fov passes 90.
- Measured toy length at 1080 px: min 19, median 28, max 55 (r2: max 43). Near Rio Grande valley rows now read as little vans at 432 px.
- Offline study (out/2026-12-31/work/tmp06/cam.py, prev.py): with all 745 in frame and Texas spanning the width, the width is binding; max near toy is about 60 to 70 px at 1080 for any lens up to 90 degrees. This is the geometric ceiling of "all in frame"; only cropping would go further.
- Lattice broken: 34 percent of toys turned round (seeded), each twisted up to 0.085 rad and nudged 0.018 L along / 0.05 L across; greedy park with shrinking jitter, then a repair pass puts any touching pair back to its plain bay heading. SAT overlap check throws on any touching pair. Board-edge check now uses rotated corners.
- Packing tightened: KX 1.11, KZ 0.61 (gap check relaxed to 0.15 L across); L 0.0667 m.
- Light: SUN az -80 el 20 (long casts to the right), KEY_SCALE 1.5, toy enamel warmer white 0xfbf1e2. New window-sash SpotLight (gobo map, castShadow) lays a crisp four pane warm patch on the open felt at the lower left (target raycast from screen 180,1085). Felt and studio sweep 40 m so no edge shows under the low lens.
- Type: low right, right aligned at x 1000 (qa safe zone 80 px), hook left 480 width 520 (3 lines), dek left 490 width 510, block foot at y 1196. Furniture seat a 0.56 (counter contrast was 4.3).
- Motion rig unchanged (answering light bars fn + clear lamp blink), TXT.film kept. Probe ok, changed_share 0.0075, weak [].

## Gates (final render, render-06c)
qa pass WARN fails 0 warns 2 (FRAME06 debug line; ROOM IN FRAME verdict). value_register ok (mid 0.611, grey 0.024, vivid 0.772, near black 0.001).

## Still weak
The middle and far fleet (Panhandle, north central) is still a fine white texture at 432 px; only the near third reads as individual vans. The window patch reads lavender-peach on cobalt rather than clearly warm. Hook at 3 lines is a tall column.
