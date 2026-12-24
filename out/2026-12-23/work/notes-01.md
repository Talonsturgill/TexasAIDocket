# notes-01, cover, 2026-12-23 (first build)

## Concept (concept 1 of runs/carousel/2026-12-23/briefs/slide-01.concepts.md)
The phone on the eyepiece. The chassis `microscope` (phone: true) seen from a raised three quarter at the researcher's eye line, in a blue explainer studio. The clamped phone's screen shows a stained field (CH.cellField painted with boxes:false) and a separate overlay plane draws the detection boxes: gold on the large cells, thin violet on the small ones, plus a camera-app shutter ring and thumbnail (no text). Phone two (violet frame) lies screen up on the bench at lower left. `FIG.smartphones` is checked against the count of `bs-screen` meshes in the scene, and the code throws on a mismatch.

## Camera, light, world
- CAM [0.61, 0.67, 1.00], fov 30. CH.aim puts the clamped phone's screen at (785, 292). Phone two is placed by ray casting the screen point (300, 1035) onto the floor.
- TXT.studio(CH.studioOpts + w 7, d 3, h 2.4, radius 0.45) with floor 0x3d7fda and wall 0x2a6fd0. The tone's peach floor washed to grey and cream (vivid only 0.11 in render 1), so the bench is blue now.
- Key az -40, el 40, CH.KEY_SCALE 0.74 (white enamel was blowing out). Enamel 0xdcd8ea.
- Type: top left column (hook width 480, fit 62 to 84, 4 lines; dek 26 px, width 430), seated with CH.seat on the blue wall. The furniture is seated too, with the site line's seat at a 0.62.

## Detail added around the chassis model (none of it rebuilt)
Matte anodised violet stage (replaces the glossy teal black), a glow disc in the stage aperture, a coaxial XY stage drive under the stage on the right, knurled chrome diopter rings on both eyepiece tubes, knurl ridges on the coarse focus knobs, a navy contact quad under phone two.

## Acting (TXT.act)
The gold boxes re-run on both phones (opacity fn, offset), a capture flash on screen one, both coarse focus knobs swing (amp 1.4, period 4.2, rotation order ZXY), and the stage slide travels ±12 mm.

## Renders
1. A camera too high and close. The tone's peach floor washed out and vivid was 0.11 (value_register refused). Type contrast was low.
2. Blue floor and wall, pulled back. Passed. The toy microscope shows, phone two was cut off at the left edge, the loose glass slides rendered as dark squares, the gold boxes were faint.
3. Closer, with the added details and the camera UI. The slides were removed. The eyepiece now struck the dek, so the scope moved right.
4. Gold boxes thicker, emissive 0.55. qa FAIL: the base's edge struck the site line.
5. Contact quad under phone two. Still a site-line strike.
6. Pulled back 25% so the whole instrument stands above the footer. qa pass (0 fails, 2 contrast warns at 4.3 and 4.5), value_register ok (vivid 0.81, grey mid 0.004, near black 0.02).
After render 6: I fixed a bug in the contact quad's gradient (its centre sat off the drawn rect, so the shadow drew as a clipped hard rectangle). No artist_look render was made after this fix. The motion plate rendered the fixed file.

## Still weak
- The chassis microscope still reads boxy and toy-like: blank white blocks for the head and arm, and a stage slab that seems to float (the bracket is hidden behind). A critic will name it under charges 3 and 4. The real fix is a better microscope model in the chassis (arm casting, a stage on a dovetail bracket, a condenser rack).
- The gold boxes on the 432 px copy are small. A tighter crop on the phone would help, but then the base runs into the footer (renders 4 and 5).
- The type is top left, the old default spot, though here it sits as a column beside a tall subject on the blue wall.
- The second phone's screen reads pale and teal in the frame. Its glow could go lower.

## Motion (after render 6)
- The first strict plate run was stopped at the 30 minute background limit after only 1.97 s of clip. That partial clip measured acting_share 0.0: in the first 2 s only the small knob swing and the slow slide travel moved.
- I re-rigged it. Every actor now starts at once and is at rest at t = 0, so the still is unchanged. The gold boxes fade and return on a 2.4 s cycle on both phones, an AI scan band sweeps down screen one (opacity 0 at t = 0), the capture flash comes every 2.4 s, phone two's screen breathes, the stage aperture lamp pulses, the coarse focus swings (amp 1.6, period 2.6) and the stage slide travels ±20 mm over a 3.2 s period.
- The strict re-run (log out/2026-12-23/tmp/s01-motion.log, plate out/2026-12-23/work/render-01/plate/) was still running when the coordinator stopped all plate re-runs. It is UNVERIFIED. Phase 19b re-runs plates one at a time.
- The contact-quad gradient fix after render 6 shows correctly in the plate's still (soft shadow, no hard rectangle). The changes after render 6 (the contact fix and the rig) were not rendered through artist_look.
- The strict re-run then ended with exit 143 (SIGTERM, stopped from outside) before it measured anything. Motion is still unverified for Phase 19b.

## Round 2 (rework, fresh artist, 2026-12-24)
Findings fixed (r1-slide-01.json fixes 1 and 2; flow.json names slide 1 only as the bench the close bookends, no must_fix on it).
- Boxy microscope (charge 3). In slide code, the study model's slab head, cone nosepiece, cylinder objectives, plain eyepiece puck and flat stage clips are removed (scope.remove, checked to find at least 8 meshes) and replaced at close-up detail: a cast binocular head (bevelled ExtrudeGeometry side profile with a raised prism housing that covers the arm top), an anodised seam and knurled lock screw, an interpupillary bridge on the tubes, a recessed anodised front plate with a filter tab; a lathe revolving nosepiece with a 64 ridge knurled skirt; three stepped lathe objectives (thread collar, body, knurled grip, red, green, blue bands, coated front lens; the working one over the aperture, the others splayed). The base, arm, stage, tubes and knobs stay the chassis model's.
- Stage joined to arm: an enamel carrier block and a toothed chrome rack, the arm's inset side panel in the stage's violet, coaxial XY drive with knurls, condenser iris lever, field lens ring, dimmer wheel on the base.
- Slide on the stage: the stage's surface pass stands its top proud, so the slide and aperture glow were hidden in round 1. Both lifted 4 mm (stageSlide.position.y += 0.004, glow disc y 0.1462). The smear is emissive so it lights over the aperture. A mechanical slide holder (back bar, fixed jaw, curved spring arm with pivot and tip) is a child of the slide and travels with it.
- Phone on a visible eyepiece adapter: clamp collar with thumbscrew round the right eyepiece, ocular cup, plate under the phone, two spring jaws with rubber lips, cross rod and knurled tension knob. Phone moved so its camera island sits over the eyepiece (phone1.position 0.016, 0.0102, 0.054 in the holder). The binocular block and holder swivel 0.5 rad on a pivot at the tube base (a Siedentopf head turns), so the screen faces the camera.
- Gold discipline: chassis chrome (metalness 1) mirrored the warm sky as gold on the objectives and knobs; every metalness 1 mesh now uses a satin chrome (metalness 0.62, 0xe2e6f0). Objective bands are red, green, blue, never yellow.
- Recomposed: camera set from the screen by VIEW az 38, el 25, dist 0.72, fov 30, screen aimed to (895, 450). Phone and head bleed off the right edge, base off the bottom. Phone two on the bench at screen (140, 930), yaw 1.25, with TXT.contact (the hand-drawn quad is gone). Key az -40 el 40 unchanged.
- Type: unchanged place (column upper left on the blue wall), hook width 480 to 460, seat a 0.42 to 0.5. No copy string changed.
Renders (this round): 1 too close (phone struck the dek, objectives gold, slide missing); 2 pulled back, head swivel, satin chrome (site line struck by base edge, phone two hidden under the base); 3 slide lifted, phone two left of base (site line strike); 4 shifted down/right, arm panel, base detail (counter struck by the head top); 5 shifted again, qa pass; 6 head front plate, qa pass (0 fails, 1 warn: ROOM IN FRAME verdict), value_register ok (vivid 0.606, grey mid 0.005, near black 0.076).
Acts unchanged in kind (box re-run on both phones, scan band, capture flash, phone two breathe, stage lamp, coarse focus swing, stage travel). motion_plates NOT run this round by instruction; unverified.
Still weak: the head and arm are still large smooth white enamel masses; the front plate reads as two dark bars on the curved face; phone two sits in the darker shade at left. Self score 7.5.
