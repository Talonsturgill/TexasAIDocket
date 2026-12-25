# Notes, slide 06, 2026-12-22

Concept 1 of `runs/carousel/2026-12-22/briefs/slide-06.concepts.md`: at eye height in the canopy's shade among the people who stayed above the line, the one doorway framing the others in the sun.

- World: outdoor, `TXT.sky(R, W)` v2people, `TXT.ground` concrete, lawn strip, kerb and kit `crape_myrtle` (white) on the far side.
- Camera: perspective fov 40, eye 1.6 m at [-0.9, 1.6, 5.95], aimed with `CH.aim` so the door head lands at DOOR_AT.
- Light: key az -88 el 24 (frame 5's elevation, turned along the wall so the shade edge sits at the sill), `CH.KEY_SCALE` 1.5, a violet hemisphere fill, a warm spot through the door (the sunlit concrete's bounce) and a small warm point at the sill.
- Models: chassis `clinic_portal` (leaf none, wall 16, wallH 4.3, plum), a canopy roof slab and posts (out of frame, they make the shade), kit `person` from `CH.hundred(FIG.patients_per_hundred_floor, FIG.remainder_per_hundred_ceiling)`.
- The list's shade side has no three people naturally grouped for a 40 degree lens (a search of camera spots found none), so three of the list step to foreground marks in camera space (NEAR in the slide). The console logs each move. All 40 stay on the camera's side; the code counts people with z > 0 and throws unless it equals FIG.remainder_per_hundred_ceiling, and z < 0 against FIG.patients_per_hundred_floor.
- Far people seen through the door are full detail, and those within 6.5 m of the door are turned away from the camera (kit face at that size is a defect).
- Acting: three near figures shift weight (fn), far visible people turn (swing y), one walks across the opening (fn), the crape myrtle sways, the door bounce breathes.
- Type: upper left on the wall above the door head, two lines, dek under it.

## Renders
1. First build. Wall electric magenta, shade people as bright as the sunlit ones, a blank faced far figure face on in the door, a tube sconce, qa FAIL: site line struck by the wall base edge at y 1248.
2. Wall to a deeper plum, key scale 1.5, sconce and mat removed, far figures near the door turned away, door head lowered to y 628 (clears the site line; qa pass, value_register ok). Still weak: the right near figure (list 24) was a bald head at face scale, the near backs glowed as bright as the sunlit side, far paving grey, a strip of soffit at the top right.
3. Right near figure is now list 0 (a tall woman in ember, hair, not bald), environment 0.5 and a violet hemisphere so the shade reads as shade, pale warm flag paving on the far side, wall and roof to 5.0 m. Shade against sun now reads. qa FAIL again: "text struck by a drawn rule: 'texasaidocket.com' has a canvas edge at 727,1247 273x10" (the bright paving and its shadow stripes ran behind the site line).
4. Door head raised to y 548 (less up tilt): figures taller, sill above the site line. qa FAIL, three low contrast strikes on the site line at y 1251 to 1255 (the ground's own joints on the near floor, 1.3 to 1.5:1).
5. A jointless honed slab under the canopy and a stronger seat on the site line.
   Render 5 still FAILED qa on the site line (y 1247 to 1255, up to 3.2:1): a crop showed the cause was the portal's own TXT.contact band ending on a floor the sill light had made pale, not a joint.
6. Portal contact decal removed, the honed slab darker, the sill light lower and higher off the floor, door head to y 540.
   Render 6: qa pass (0 fails, 1 warn: the SKY IN FRAME verdict line), value_register ok (near black 0.077, grey mid 0.006, vivid 0.844). Six renders spent; the frame stands here.

## State at hand back
- Self score 8.0. NEAR (the three stepped figures): list 28 left, list 0 right, list 30 by the left jamb; the console logs each move in metres.
- Still weak: the kit person's back is smooth and doughy at this size (the middle figure's shirt has no folds and a stray hair strand sits on it); the left near figure is mostly a dark hair mass at the frame edge; the wall above the door is a plain plum field with only the light's falloff in it.
- Ideas not tried: a wall light or a clerestory strip with real detail to the right of the door, a canopy post in frame for depth, a fourth shade figure farther right at mid depth.
- Motion: `motion_plates.py --strict` run after render 6 (see the plate dir `out/2026-12-22/work/render-06/plate`); the plate is slow because a hundred people redraw each frame.
7. No picture change intended: the first motion plate ran over half an hour under the shared load (a hundred people and 1400 grass tufts redrawn 285 times) and a second copy started by mistake clobbered its clip, so both were stopped. Casts are now off for the shade people under the roof and for far people whose shadow can't cross the opening, and the grass is scattered only where the door shows it. Render 7 is the check that the still did not change.
   Render 7: qa pass (0 fails, 1 warn), value_register ok with the same numbers as render 6 to three places (median L* 25.8, near black 0.077, grey mid 0.006, vivid 0.844), so the still did not change.
- Motion plate, first clean run: stopped by the one hour background limit at frame 259 of 285 (the machine was at load 8 to 11 with the other frames rendering), so `--strict` printed no verdict. The 8.63 s clip it left was measured directly with `sound_motion_check.motion`: acting_share 1.0, slide_share 0.0, still_share 0.0, no problems. A second full run was started after that with a longer limit; its result is the last line of this file if it finished.

## Rework, round 1 (fresh artist, December 25th)
Findings met in one pass, same concept, same camera (fov 40, eye 1.6 m at [-0.9, 1.6, 5.95]) and key (az -88 el 24).
- Dek now ends "The case study ran on existing patient data." as copy.json has it.
- PREDICTION IN THE PICTURE: the doorway carries a glazed leaf standing ajar (SWING 33 degrees inward). It is built in the slide, not the chassis leaf (that one is solid wood with a 0.2 m vision panel and would hide the crowd): narrow aluminium stiles, lock rail, kick plate, lever on a rose, two frosted panes (MeshPhysicalMaterial transmission 1, roughness 0.62, txSurface false or the surface pass mottles it). The sunlit sixty are soft through the glass and sharp only in the gap at the latch edge.
- NEAR FIGURES: all three within 1.05 to 1.5 m, cropped at shoulders and napes. NEAR is list 28 (left edge), list 0 (right edge), list 3 (a short haired man left of the door line). List 30 (braids, stray hair spikes at size) went to mid depth.
- MID DEPTH: MID moves seven more of the forty to marks 3.6 to 5 m ahead, either side of the door, clear of the gap. Ten of the forty are in view; the count checks are unchanged (z > 0 equals FIG.remainder_per_hundred_ceiling) and a mark behind the wall throws.
- FAR FIGURES: everyone seen in the opening is turned away or in profile; only those past the leaf's open edge are full detail.
- WALL: stucco map and bump on every plum panel (cloned material 'stucco-wall-plum'), a warm point light raking it over the door head, hemisphere 0.5, environment 0.38 and a violet side light so backs turn. Type seat a 0.5.
- Canopy post: tried at the right edge, read as an indigo band beside the counter (blue is the role models' colour alone), removed. That part of the critic's fix is not met.
- Acting added: the leaf swings on its hinges (swing y, amp 0.09, period 5.2), the mid figures shift.

Renders this round: 4 (attempts 8 to 11; 8 threw on a mark behind the wall).
- 9: qa FAIL (dek worst-point contrast 4.4 from the wash light), glass mottled, pale post stripe, braided near figure with hair spikes.
- 10: qa pass, 0 fails, 3 warns. Post indigo.
- 11: post removed. qa pass, 0 fails, 3 warns (SKY IN FRAME verdict line, and two "drawn rule crosses the glyph band ... COULD NOT BE MEASURED" on the dek's first line at y 397, nothing visible by eye, it is stucco tooth). value_register ok: near black 0.065, grey mid 0.002, vivid 0.832.

Still weak: the near man's collar has a small kit tab at the nape, backs are still smooth kit cloth, the wall above the door is stucco and falloff with no architecture in it.
- Motion plate, the one strict run of this round: stopped by its 12 minute limit (timeout exit 124) with no verdict printed. It left `out/2026-12-22/work/render-06/plate/slide-06-plate.mp4` at 0 bytes, so the earlier clip is gone and the plate is NOT proven for the reworked frame. Not retried, as instructed. The rig has more acting parts than the one measured before (leaf swing, seven mid figures, three near, far figures, tree, door bounce); the frosted glass adds a transmission pass to every film frame, which makes the plate slower than the first build's.
