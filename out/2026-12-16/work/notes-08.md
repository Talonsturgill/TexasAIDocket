# Frame 8 notes, THE CAPITOL (artist round 1)

Concept (concepts file no. 1): a granite numeral, the Fraunces glyph of String(FIG.bills_filed) from scripts/site/truetype.py
(outlines extracted by out/2026-12-16/tmp/s08/glyphs.py, all ten digits inlined as window.GLYPHS, the slide picks the FIG digit
and throws on any mismatch), extruded 1.2 m deep, 6.4 m tall, on a limestone plinth on the Congress Avenue median lawn at dusk.
The Capitol (K.make('capitol')) stands at the street's end, 366 m from the stone (rotunda at z -340), dome clear to the
numeral's right. Picked because it ties the count to the place and differs from frame 7 (map relief) and 9 (night roadside sign).

Source template: out/2026-12-16/tmp/s08/slide.tpl.html (+ glyphs_min.json, substituted for @@GLYPHS@@ into the slide).

Camera: [4.2, 1.25, 26] on the median, fov 34 vertical, CH.aim puts the numeral's mid height at screen (400, 905).
Light: chassis key az -70 el 14 (CH.rig, size 60, distance 120), v2watch sky via TXT.sky(R, W), fog 0.0016.
Extra lights: two warm floodlight spots on the Capitol's south front (render 3), LED lamp glows (CH.lampGlow, CH.LED).
Kit: road x2 (3 lanes one way, asphalt tinted plum), capitol, live_oak rows (none west of the stone on the key line),
streetlight pairs, sedan CH.CAR heading north. Scatter grass on the median, TXT.weather, TXT.contact on the monument and car.
Type: headline centred high in the sky, 3 lines (fit 58 to 76), dek under it centred (data-follow 22, 27 px). CH.seat a 0.42.
Pill: "5 bills" (text from FIG) right of the plinth, class lab plain (never the accent). Accent absent, no plate reader.

Render 1: centred 5 hid the dome, granite read as red felt, hay grass, pill outside safe zone.
Render 2: camera to x 4.2, 5 left of centre, dome clear on the right; plinth limestone; short grass; pill clamped. Granite still
  glittery hot crimson (fine high contrast flecks).
Render 3: coarser, softer granite grains, darker base, clearcoat 1.0; brighter LED glows; warm floods on the Capitol.
Render 4: numeral turned -0.3 rad into the west key (reads 3D now); limestone paver plaza added but hidden under the lawn box.
Render 5: plaza raised over the lawn (y 0.045, polygonOffset), polished granite cap band on the plinth, numeral up 0.1.
  Result: pavers now read in the foreground, cap band shows as a thin polished red line. qa pass (0 fails, 3 warns: two
  FRAME08 console logs and the SKY IN FRAME verdict), value_register ok (median L* 36.3, vivid 0.856, near black 0.047).
Self score after render 5: 8.0. Stopped here.
Still weak: the granite face still reads a little sugary/mottled rather than a polished stone with a sky reflection; the
  Capitol's west wing is hidden behind the numeral; the "5 bills" pill sits over the road rather than on the stone's plaza.
Next fixes if reworked: lower the fleck contrast further and raise clearcoat reflection (an env with a brighter rose horizon
  behind the camera), set the pill over the plaza left of the plinth, maybe drop the cap band.
Chassis: no change needed.

# Rework round (r1 critique 7.1: granite read as glitter plastic, plinth a plain box, no plate reader, dead paving band)
The slide HTML is now the source; out/2026-12-16/tmp/s08/slide.tpl.html is stale (do not regenerate from it).
Render R1 (look of the shipped r1 state) then fixes in one pass:
- Granite: one honed MeshStandardMaterial (no clearcoat), canvas ground #9a3b2a, soft red mottle, pale feldspar at two sizes
  (alpha 0.26 and 0.3), smoky quartz, biotite at two sizes; roughness map 0.55 to 0.67 (about 0.6); colour multiplier 0xcfbcb8
  (faces) and 0xc6b2ae (sawn returns, bump 1.2). Name 'sunset-red-granite-honed' so txsurface picks mineral.
- Numeral bevel is now a one step 3.5 cm chamfer (bevelSegments 1).
- Plinth: two chamfered Austin limestone blocks (ExtrudeGeometry, 3.5 cm bevel) with one 12 mm joint off centre at -0.18 PL_W,
  on a chamfered step; the red cap band is gone. Throws if the blocks do not close to PL_W.
- THE POLE: one Falcon, K.make('plate_reader', CH.POLE + state off, yaw 0.45), its lens mesh (CylinderGeometry r 0.019, the kit
  material has no name) recoloured CH.DARK_LENS; throws if no lens found. On the median plaza at z -6, x solved so its foot
  projects at screen x 692 (x 3.00): it stands dark against the Capitol's west wing between the numeral and the dome. No accent.
- Camera [4.2, 1.1, 23], fov 34, CH.aim numeral mid to (380, 895). Logs: dome 750,618; numeral top 385,533; step front 346,1215.
  Throws if the step passes y 1230 (render at z 20 put the plinth top edge through the 'c70 c71 c72' line, qa FAIL strike) or
  the numeral top climbs within 40 px of the dek.
- Pill '5 bills' now hangs off the flag tip of the numeral in the sky (localToWorld of the outline's max x at 0.9 NH), throws if
  it reaches the dek.
Renders this round: baseline look, then 3 failed renders (lens lookup), z 20 (qa FAIL strike, granite still hot), z 23 (pass),
pill move (pass). qa pass 0 fails 3 warns (two FRAME08 logs, SKY IN FRAME), value_register ok (L* 36.6, vivid 0.842, nb 0.061).
Not done and why: the dome cannot sit inside the 5's lower bowl counter at this scale: the counter is about 1.07 m wide, the
dome about 30 m at 366 m, so the camera would need to be within about 10 m, where the 6.4 m numeral fills the whole frame and
runs into the type. The dome stays clear to the right of the bowl instead.
Still weak: a plaza band about 130 px under the step still holds the footer (the step cannot go lower without striking the
footer line); granite reads honed stone now but the chamfer highlight line is faint at feed size.
Self score 8.4.

# Rebuild round (final pass, r2 critique 7.7: granite tomato plastic with one fleck size, faint bevel, paving band, pill on the lantern)
Backup of the r2 slide: out/2026-12-16/tmp/s08r3/slide-08.before.html. Four renders (baseline, then three fixes; one failed throw not counted).
- Granite: canvas ground #8e3a2b; potassium feldspar 14 to 30 px (alpha 0.3), smoky quartz 10 to 22 px, biotite in clusters of 3 to 7
  grains, pale feldspar grains 4 to 9 px, small dark and pale specks; repeat 0.62; face multiplier 0xc6b6b4, returns 0xc8b8b6.
  Reads as deep brick red stone with mixed grains at full size (render 1 of the round at repeat 0.4 and white multiplier was pebbly glitter).
- Bevel 8 cm, two segments (BV); numeral seated at PL_H + BV; plinth PL_W NW+1.6, PL_D ND+1.4.
- Warm coral rim DirectionalLight 0xffb08a 1.6 from (-14, 22, -26), no shadow, so the top bevel takes a thin line. Line is still faint.
- Camera [4.6, 1.0, 24.6] fov 34; aim solved in code so the step front lands at y 1222 (numeral mid at x 432); flag tip check
  throws if it comes within 14 px of the dek (flag 608,530; dek bottom 488).
- Pole solved to screen x 740 (x 3.15). Car moved to the inner lane (MED + 2.1), now under the Capitol portico, not cut at the edge.
- Pill '5 bills' (26 px) in the open violet sky left of the numeral's top left (82,633 to 235,679), throws if it touches the stone or dek.
Not done and why: the dome inside the bowl counter (scale, see above) and the paving band under the footer (the step stops at the
footer line, y 1222; going lower struck the footer text in an earlier round).
Final gates: qa pass 0 fails 4 warns (three FRAME08 logs, SKY IN FRAME), value_register ok (L* 37.4, vivid 0.798, near black 0.061).
Self score 8.2. Weakest: the coral bevel line still reads faint at feed size; the footer paving band remains.
