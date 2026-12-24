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
