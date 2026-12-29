# notes-06, slide 06 "Why San Antonio watches its ramps" (artist round 1)

Concept (concepts file pick 1): first light at the foot of an empty exit ramp, a white patrol car with its light bar dark
on the right shoulder, an officer of today at its tail turned three quarters away looking up the ramp, two WRONG WAY
signs up the slope with their red LED borders lit. Calm, no crash, no memorial, no portrait. Chosen because it is the
only concept carrying police + this road + the program's sign together.

Camera/light: layout built in a ramp-local frame (camera looks local -z) turned onto the world by THETA so the low sun
on the deck's bearing (az -48) stands ahead-left up the ramp (SUN_LOCAL). Key {az -48, el 12} via deckRig light override,
the sky glow sits on the horizon through W2.skyEl. Eye 1.6 m above the shoulder, fov 40.
Kit: exit_ramp (flow 1, grade 0.045, foot behind camera at Z0 26), patrol_car (lit 0.04, light bar lenses dimmed in
slide code), person (official, navy, cap, stand), wrong_way_sign x2, city_skyline san_antonio far, live_oak x3,
TXT.ground grass under at -1.6. Dew: instanced clear beads raycast onto the car's upper painted panels (not glass).
Motion: three grackles (built in slide, extruded wings, flap + drift by TXT.act fn) and both signs' LED borders
flashing (fn on the shared LED material). FIG is {} and the code throws if not.
Type: top left in the sky, hook 2 lines, dek 4 lines (verbatim), seated with CH.seat.

## Renders
1. Lavender haze everywhere, car head-on (toy push bar), streetlamp poles through the type (qa refusal), light bar lit.
2. Car turned to 3/4, lamp pole came out of the car roof, glow sprite showed through the glass. Removed all streetlamps
   (any lamp in mid distance lands in the type block) and replaced the lamp rig with grackles.
3. Birds in; sky still lavender (peach horizon mixed with blue zenith reads violet); car only 27% of frame height;
   qa FAIL on site line struck by the shoulder edge. Next: horizon pale blue + warm glow from the sun, closer camera,
   footWash under the footer.
4. Car closer (34% of height), 3/4 front, nose cropped by the right edge; live oak sat on the car roof; sky still
   lavender (sampled sky top 113,102,207: the peach haze and a wide sun glow mixing into the blue). A 3/4 car at a third
   of the frame height is wider than the frame (geometry), so the nose crop is deliberate. Signs went off frame left.
5. (this render) haze back to pale blue, warm only in the sun glow; push bumper hidden (lookup of the patrol_car group
   inside K.make's wrapper); camera yaw 8.5; signs moved far up the left shoulder into view; trees off the car roof.
5 result: push bumper still drawn (K.make merges or wraps, so hiding by child failed); signs too far and pale; sky
   still periwinkle.
6. Built the patrol car in the slide: kit sedan (white, seed 3) plus a navy light bar with dark lens glass (emissive
   0.06), no push bumper. Deeper zenith (0x0a2ea6, span 0.6), hook seat a 0.44. Near WRONG WAY sign moved onto the
   right shoulder at z -30 so it stands just past the officer's shoulder in her line of sight; second sign far up the
   left shoulder. Birds pulled left into the upper right sky.
   Gates: qa WARN, 0 fails, 3 warns (WRONG raster text from the chassis sign texture; SKY IN FRAME verdict; dek worst
   point contrast 3.1, box mean 4.1). value_register ok (mid 0.705, near black 0.063, grey 0.008, vivid 0.670).
   Motion probe ok, changed_share 0.0024, nothing unrigged or weak.

## Still weak (for a rework artist)
- The sky reads periwinkle and lavender, not a deep blue over a peach and rose band. The type seats (tone shade is
  violet) and the low sun's warm glow mixing into the blue cause it. Next: set the dome uniforms after TXT.sky
  (R._txDome.material.uniforms) or a smaller hook seat, and a warmer, narrower glow band at the horizon.
- The officer is a plain navy kit figure seen from behind at about 22% of frame height. Charge 2 is met (three quarters
  away, key on her visible side), but a critic may still call it a mannequin.
- The sedan is the kit's simple body. The nose is cropped by the right edge on purpose: a 3/4 car at a third of the
  frame height is wider than the frame.
- Lower left is a wide stretch of plain asphalt. A lower camera or a longer lens would cut it.
- The dek's worst point contrast is 3.1, where the last line runs over the bright horizon.
