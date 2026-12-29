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

## Repair round (fresh artist, 2026-12-29), rebuilt to the ruling: no person, no birds
Ruling: a parked patrol car keeps watch at the mouth of an empty exit ramp at dawn, warm dome light on, real windows,
a WRONG WAY sign readable at 432 px in the first sun, the ramp curving up and away, deep blue over a peach and rose band.
Build (slide-06.html, world coords, camera looks -z): CAM [0.35,1.25,-1.0] look [-0.2,4.1,-40], fov 50. Key az -48 el 9
(behind the camera's left shoulder, so it lights the sign face and the car nose; the sky in view is the anti-sun side).
- Sky: TXT.sky(W2), then the dome's gradient line is rewritten in its fragment shader (throws if the line is gone):
  peach 0-3 deg, rose, a short cornflower step, blue by 12 deg, deep 0x122f86 at the top. haze peach, horizon rose.
- Ramp: own swept geometry (at(s): straight 30 m, right curve R 90 m through 70 deg, 60 m straight; climbs to 8.2 m by
  smoothstep), F-shape barriers that fade in from s 5 to 16 (slip-form texture with joints, stains), fill walls to SB 58,
  then soffit, abutment, piers with bent caps. First 2.6 m of the ramp uses the street's line-free asphalt (the white
  edge line crossing the site line was the qa strike FAIL). Freeway bridge on piers across the horizon. Red RPMs.
- Car: kit `crossover` (white, no sensors) + navy light bar (lenses emissive 0.14), windows swapped to a tinted
  transparent reflective glass (only meshes taller than 0.2 m, so lamp lenses stay dark), cabin built inside (seats,
  headrests, partition bars, dash, wheel, MDT screen), warm dome lamp + PointLight 7 + a small warm glow sprite. DRL on.
  Dew beads. Door open NOT modelled (crossover is one lofted skin; a fake door would read worse).
- Sign: chassis wrong_way_sign at scale 1.4 with a face texture redrawn in the slide (Archivo 800, wide) set on CH._ww.
- Lamps: kit streetlights on the ramp bridge and freeway with warm glows (s 66 lamp removed, it sat at the dek's end).
- Motion: sign LED border chase (per-LED materials), light bar slow red/blue breath, bridge lamps click off one by one.
  Probe ok, changed_share 0.0023, nothing unrigged or weak.
Renders (repair): 1 car too close and head-on, stop bar strike; 2 car further, colour less violet; 3 crossover, puddle
(read as a flat magenta blob, removed), glass vanished under transmission; 4 glass back to tinted transparent, mouth
split, qa pass; 5 barrier texture, warmer cabin; 6 lamp lenses kept dark.
Gates: qa pass, 0 fails, 2 warns (WRONG raster text from the sign texture; SKY IN FRAME verdict). value_register ok
(mid 0.278, near black 0.057, grey 0.011, vivid 0.742).
Still weak: the crossover's nose is a smooth white mass with a black intake and blank plate, a critic may call it toy;
the warm dome glow is small at 432 px; top sky is a very saturated ultramarine; motion share is small (0.0023).

## Round 3 (final, fresh artist, 2026-12-29): new concept, the car from behind
Ruling: dignity first, no figure, no car face. The patrol car is parked on the ramp's right lane facing up it (kit
`crossover`, rotation PI, at [1.9,0,-11.2]); camera at its rear-left quarter, CAM [-0.1,1.12,-5.0], LOOK [5.6,3.4,-60],
fov 50, so we look along the flank past the roofline and the UNLIT light bar up the empty curving ramp into the dawn band.
Key az -104 el 8 (from the left, a touch ahead), warm rim moved to [-7,4.5,-16] i 2.6.
Built in the slide: light bar rebuilt (navy base on four alu feet, smoked lenses 0x172050/0x4e1422 with zero emission,
reflector rows, end caps, alu centre); glass opaque navy, metalness 0.55, with a PMREM env drawn as this dawn (deep blue
over rose and gold) so side glass carries the band; plate text meshes hidden (plain plate); fuel door (seam + paint panel
seated by raycast on the left rear quarter); corner tail lamp units (bezel, lens, reverse lamp); black valance, hatch shut
line, high stop lamp; dew beads (not on glass). Cabin interior, dome lamp, cabin glow and DRLs removed.
WRONG WAY sign moved to the right shoulder at s 40 (scale 1.85, yawed toward the sun). Right live oak removed.
Ramp edge lines start at MOUTH 7.2 m (at 2.6 the white line struck the site line, qa FAIL).
Motion: `sun-climb` raises the key 8 to 15 deg over 9.5 s (shadows draw in), four rose cloud bands drift low over the
city, sign LED chase and bridge lamps clicking off kept. Light bar breathing removed (bar stays dark).
Renders: 1 too close, car a sliver, strike FAIL; 2 car small, tree blob; 3 closer, flat white rear slab; 4 dawn env glass,
sun from left, boxy bumper (removed); 5 car flank right, ramp centre, strike FAIL; 6 MOUTH 7.2, sign 1.85, seat a 0.42.
Gates final: qa WARN 0 fails 2 warns (WRONG raster text from the sign texture; SKY IN FRAME verdict). value_register ok
(mid 0.315, near black 0.101, grey 0.002, vivid 0.732). Probe ok, changed_share 0.0082, nothing unrigged or weak.
Still weak: the crossover's rear face is a large flat lavender panel cropped by the right edge; the lower left asphalt
is a wide quiet field; the car's long shadow falls right, off frame, so the "long soft shadow" barely reads.
