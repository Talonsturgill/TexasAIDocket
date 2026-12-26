# Frame 01 notes (artist, 2026-12-25)

Concept (concepts file pick 1): a rural exam room in afternoon sun. Patient on a clay red vinyl exam table (new model
built in the slide: cream cabinet base, two drawers with chrome pulls, pull-out step with rubber tread, two section pad
with raised back, paper roll on a rod and a crinkled paper sheet), clinician on a rolling stool knee to knee, turned
three quarters away. Foreground: the chassis `ambient_recorder` on a mesquite wood counter, grant green ring lit, a laptop
pushed shut (`laptop` open 15, screen off) and a mug. Left wall rebuilt with a real window opening (aluminium frame,
mullion, transom, cream sill); outside red clay plane, scrub and grass scatter, a blue `pickup`, two `mesquite`.

Camera: perspective fov 58 at [1.42, 1.1, 1.98] (near end of the counter), people midpoint aimed to screen (470, 860)
with CH.aim. Recorder placed by unprojecting screen (835, 1100) onto the counter top; throws if it is off the counter or
not 0.3 to 0.9 m from the lens. Key: own light az -95 el 33 (sun low through the left window), CH.KEY_SCALE 1.7,
env intensity 0.55. TXT.interior (w 3.6 d 4.2 h 3.0, blue paint) with its left wall hidden and replaced, a front wall
behind the lens and a casting ceiling so the sun only enters by the window. Cream wainscot and mesquite chair rail.

Type: top left on the plain blue upper wall, hook 2 lines, dek follows (data-follow 24); CH.seat a 0.42 fade 200.
Develop: whole frame blurred 2 px, sharp layer masked round the recorder (lens focus). Furniture seats, footWash.

Acts: ring emissive breathes (fn), point light at the ring blinks, two mesquites swing, dust motes drift in the shaft.
Checks: FIG must be empty; table + two people span at least 1/3 of frame height (throws); the recorder has its ring.

## Renders
1. Camera far too close (fov 46): patient at face scale, counter a pale cyan slab, recorder out of frame, window unseen.
   qa FAIL (dek struck by an edge), vr pass.
2. (failed, recorder 1.19 m from lens) lowered camera to 1.1.
3. Room reads, window/pickup/mesquite at left, recorder sharp bottom right. Weak: counter a dark grey flat slab
   diagonal, no warm sun visible, ceiling strip behind headline, laptop cut at edge. qa WARN (c1 contrast 3.4), vr pass.
   Change for 4: key az -95 el 33 so the patch lands mid floor and on the people, counter shortened to the near end
   and given a lit mesquite grain, room 3.0 high, footer seats stronger, laptop moved beside the recorder.
4. Same as 3 visually: the dark slab is the counter top under the camera (camera stood over it); the sun patch was
   hidden by the counter and the key lit the sides the camera can't see. qa WARN only (sky verdict), vr pass.
   Change for 5: sun moved to the RIGHT (key az 82 el 34) through a right wall window so the lit sides face the lens;
   both side walls rebuilt by one sideWall() helper; camera x 1.12; counter depth computed from the recorder spot.
5. (render 6 by the tool's count) People now lit on the lens side, legs in sun. Still weak: counter top a dark green
   flat slab owning the bottom third, motes read as stars on the wall, blue cast. Change for next: right window made a
   ribbon z -1.45 to 1.75 over the counter so the sun crosses the counter and the recorder; counter roughness 0.62;
   ring point light lowered; motes dimmer and lower.
6. (tool render 7) Sun now crosses the mesquite counter with mullion shadows, recorder in the patch; frame warm and
   readable at 432. Weak: ring barely green under the sun, motes dotted the wall near the hook. qa WARN (sky verdict
   only), vr pass (grey 0.081, vivid 0.334).
7. (tool render 8, last of six) Motes removed; acts now ring emissive breathe (fn), ring point light blink, two
   mesquite swings, the key dimming as a cloud passes (fn on the directional light). Ring emissive 5 plus a breathing
   elliptical green lens glow in develop; laptop brought into frame right behind the recorder. qa WARN (sky verdict
   only), vr pass (grey 0.086, vivid 0.326, near black 0.020).

## Still weak (for a rework artist)
- The recorder's grant green ring still reads faint at 432 px in full sun: the chassis torus is 1.8 mm thick. A fatter
  ring (own torus over the chassis one, or the puck turned to show the ring face) or the puck in the counter's shade
  edge would make the accent sing. This is the weakest point.
- Kit people: patient and clinician read similar (both long hair, similar build); patient does not read older. Faces
  are about 60 px tall, softened by the 2 px lens blur. Seed or role change could vary them.
- Upper blue wall has the surface pass's paint mottle; plain enough for the type. Ceiling strip at the very top.
- Counter is a computed depth (0.45 to 1.0 m) from the recorder spot; changing CAM changes it.

## Rework round 1 (repair artist, 2026-12-26), on r1-slide-01.json (6.0) and flow.json weakest frame 1
Findings: kit people read as mannequins at face scale; recorder small at 432 px; flat saturated blue wall.
Change: same concept, recut so the recorder is the one subject and the people drop under a fifth of the frame.
- Room deepened to RD 7.0 (RH 3.1), camera at counter height [1.05, 1.07, 3.45], fov 72, people aimed to screen
  (430, 735); recorder unprojected to (790, 1085), about 0.25 m from the lens, so it owns the lower right.
- New check: patient and clinician rect heights each throw over 0.20 of H (measured just under after the recut);
  the brief's table+people >= 1/3 check is relaxed to >= 0.15 because the critic's fix (people under a fifth) and
  the standing charge 2 override it. Patient headPitch 0.42, room softened with 3 px blur, sharp mask 300..950.
- Sun window on the right shortened to the counter run (z 0.7..3.42, sill 0.99 so the sun reaches the whole
  counter); key az 100 el 27. Upper cabinets (cream laminate, chrome pulls, mesquite crown) and the base run on
  the solid right wall so it reads exam room, not corridor glass.
- Wall broken up: cream beadboard wainscot (grooved bump), lighter blue ceiling, a framed mesa landscape over the
  table (no text), glove box and dispenser, two warm clay bounce point lights.
- Recorder: ring torus fattened to 3.4 mm tube, glow 1.4 (2.6 and 5 went white); TXT.contact on the recorder
  removed because it laid a dark pool sized from the cable's reach; replaced with an own soft AO disc 0.11 m.
- Dek width 600 (4 to 3 lines unchanged in copy) and hook/dek seat a 0.5: clears the 3.9 worst-point contrast
  warn the narrower window/cabinet produced. Copy verbatim.
Renders this round: 7 (2 failed on the people check). Final: qa WARN 0 fail 1 warn (sky verdict only),
value_register ok (grey 0.098, vivid 0.373, near black 0.006).
Still weak: the kit people are still stiff at small size; upper cabinets plain; counter grain soft in the
near sun; the site line seat reads as a darker smudge on the bright counter.
- Motion plate strict run stopped on the coordinator's finalize order before it finished (slow under nine concurrent plates); acts unchanged from the first build (ring breathe fn, ring light blink, two mesquite swings, cloud fn on the key).
