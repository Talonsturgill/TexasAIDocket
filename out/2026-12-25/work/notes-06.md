# notes-06, frame 6 "At least 60% rural members" (c13 c14)

## Concept (concepts file: runs/carousel/2026-12-25/briefs/slide-06.concepts.md, pick 1)
The cooperative diorama: ten equal clinics (kit `ranch_house`, siding, cream walls, blue roof, garage none, scaled to
16.5 m wide) on round lathed plinths in two rows of five. Columns 0..RCOLS-1 (RCOLS = rural_units / 2 = 3) are red clay
plinths with a caliche top (windmill + stock tank on alternate lots, mesquite, two pickups); the other two columns are cast
concrete pads (control joints, painted stalls, a crossover each, pink crape myrtles). One braided three strand cable (blue,
cream, blue) loops all ten: along the front rims, dropping to the floor between plinths. A blank blue monument sign at
each walk (no text). One kit person walking to the door of clinic 1, back to camera, about 10 px tall.

## Camera, light, world
- `CH.ortho` parallel camera, az 16, el 37, D 500; span fitted so the plinths fill 0.94 of the width, centre at (540, 915).
- Studio sweep (`TXT.studio`, accentStrip 0, env 0.5, hemi 0.35) built AFTER the camera fit and placed through the camera
  (`floorHit`) so the curve sits at screen row 645 and the floor runs past the bottom edge. Vertex colours rewritten to a
  cyclorama: gold floor #e6a448, cobalt #1f7cc0 within 9 m of rise, deep #123f78 higher. `R.scene.fog = null`.
- Chassis key (az -50 el 36), `CH.KEY_SCALE = 0.6`, `CH.rigSpec(W, 240, 4096)`.
- LESSON: with the default studio colours, env 0.95, hemi 0.7 and key 1.0 every flat surface blew to a uniform pale butter
  (renders 1 to 3 looked like a flat fill). Darker saturated studio colours and less light fixed it.

## Checks in code
FIG keys exact; units % rows; rural % rows; share == rural_min_pct exactly; plinth count and surface counts vs FIG;
clinics span >= 0.80 of width (measured); plinths inside the frame; a windmill wheel found to spin.

## Motion
`spin` on each windmill wheel (axis z, 3.2 and 3.6 rad/s), `fn` driving ten warm butter signal beads round the braid,
`blink` on the lead bead (shared material, so all beads pulse). No accent anywhere.

## Renders
1. Pale butter everywhere, type contrast refused. 2. Moved studio after camera; no change (overexposure). 3. fog null; no
change. 4. Dark studio colours + KEY 0.6: floor gold, wall showing but olive mid behind the type. 5. Blue wall visible but
muddy transition. 6. Cyclorama vertex colours: blue behind type, gold floor. qa pass (WARN, 0 fails, 2 warns), value_register ok.
Six renders spent; stopped at the cap.

## Still weak (for a rework, in order)
1. The horizon is SLANTED (the wall is parallel to world x, the camera at az 16) and crosses the dek's left half: worst-point
   contrast 3.9 on the dek. Fix: `sweep.rotation.y = az` and position it along dir (sin az, 0, cos az) using a floorHit that
   returns dot(hit, dir); then the horizon is level under the dek.
2. The label pills (.lab.plain, T.low at 0.55) and footer seats go olive over the gold floor. Give the pills an inline navy
   background (#123f78 at 0.85) and darken the floor's front edge toward #c0602c so the footer seats read warm.
3. The clinics read as ranch houses; the blank monument sign is too small to say clinic at 432 px. A canopy at the entry
   or a larger sign would help.
4. Windmills are thin at this scale (scaled 1.6); the wheel spin is small on screen.
qa warns verbatim: "console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect: this snapshot shows its room";
"worst-point contrast 3.9 on 'Clinically integrated networks, accounta' (box mean 5.2) -- below the rubric's 4.5 line
somewhere along the run of the text".

## Rework round 1 (repair artist, 2026-12-26)
Findings: r1-slide-06.json (7.3: floating diorama on a diagonal blue/mustard seam, dek on the seam, olive footer/pills,
ten read as hip roof houses, labels as dark plates under the model), flow.json slide 6 (no ground or horizon, hero a third
of the height), machine_qa worst-point contrast 3.9 on the dek.
Changes in one pass:
- Clinics: kit ranch_house replaced by an in-file `clinic()` (16 x 10 x 4.4 m flat roof metal building, ribbed cream siding
  with bump, blue band stripe, galvanized parapet coping, TPO roof, aluminium storefront with glass door and pull, entry
  canopy on two posts with blue fascia, side and front windows, downspouts, rooftop packaged unit whose fan spins).
  Monument signs removed (canopy says clinic). Stalls and crossover moved clear of the canopy.
- Camera: az 24, el 50 (was 16/37) so the 2x5 grid stands taller; fitted to 0.94 width with the back plinth top at
  dek bottom + 70 px (measured from the DOM). Check throws if the diorama holds under 0.36 of the frame height.
- Ground: sweep rotated by az (level horizon), placed through floorHit along dir; floor vertex colours red clay #b8532c at
  the front, #de8a3e mid, caliche #e9b25a at the curve, then cobalt wall; a textured packed-earth plane
  (`packed-earth-tabletop`, txSurface dirt, grit map + bump) on top of the floor.
- Labels: navy inline pills (rgba(18,63,120,0.9), 26 px), centred on the front rim of each group's middle front plinth.
- footWash dropped (it turned the gold olive); footer seats a 0.4.
- Rig: windmill spins, signal beads fn, lead bead blink, plus rooftop fans spin (axis y).
Render R1 of rework: one flaky GPU black frame (no code change cured it, a re-run rendered). Dek worst-point 3.4 still.
Rework render 2 (after two flaky GPU failures, shader VALIDATE_STATUS and a black frame, both cured by a re-run): horizon
level but a gold band behind the dek's last lines (worst-point 3.4), visible tile seams in the earth map, white roofs.
Rework render 3: zCurve = backReach (back plinth centres - RP - 6), wall blue within 2.2 m of rise, radius 6; seamless
wrapped earth mottle, repeat SW/34; blue painted coping and canopy, warm grey TPO roof; hook/dek seat a 0.5.
qa contrast warn CLEARED. Dark square marks under each plinth showed (TXT.contact's mark).
Rework render 4: TXT.contact removed; own round navy occlusion decal (contact-occlusion, radial alpha, depthWrite off)
under each drum. Squares gone. qa WARN 0 fails 1 warn (ROOM IN FRAME verdict only), value_register ok (vivid 0.56).
Self score 8.0. Still weak: the 2x5 grid runs on a diagonal, leaving empty floor lower left and upper right; clinics
are about 90 px wide at 1080, so at 432 they read as small white boxes with a blue rim; the horizon is a studio wall foot,
not a landscape.
Plate (strict) after rework render 4 FAILED: "the plate is rigged but reads as a slideshow (0% of its frames act, 50%
needed)". Cause: sound_motion_check judges at 270x480, 10 fps, and MASKS rows 0.58 to 0.76 and 0.13 to 0.21 of the height
(y 783 to 1026 and 175 to 283 at 1080 x 1350), which is the middle of the diorama; windmill wheels, beads and roof fans
are too small to change 3% of a 32 px block. Plate renders take about 35 min here with nine plates in flight.
Rework render 5: braided cable strands get an emissive pulse map (warm #ffc870, 18 pulses round the loop) scrolled by
TXT.act fn at 0.9 tiles/s, so travelling light runs the whole braid, back row and front row outside the masked rows.
qa WARN 0 fails 1 warn (ROOM IN FRAME only), value_register ok. Plate re-run in flight.
Coordinator ordered finalize: the plate re-run after render 5 was STOPPED before it finished, so the strict motion check on
the pulse rig is UNVERIFIED. If the Reel check refuses, enlarge or add actors outside rows 783 to 1026 and 175 to 283.
Final self score 8.0. Weakest: diagonal band leaves empty floor lower left and upper right; clinics small at 432 px.
