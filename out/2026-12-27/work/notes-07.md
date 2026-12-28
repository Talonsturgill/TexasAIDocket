# notes-07, frame 7 "They tested it on kids. It worked." (artist round 1)

Concept: THE CROSSING (concepts file option 1). High oblique over a school crossing: guard in orange vest on the
centre line, blank red octagon paddle up toward a stopped school bus (far lane, right edge), crossover stopped near lane
(left edge, sliver), two children (child model tall 1.02 and 1.16 against a 1.84 guard) with big backpacks and caps
walking away from the lens over white thermoplastic bars (kit crosswalk n 6, fresh) on a brick red paver band.
Why: a grown up stopping everything until it is safe for children, then letting them go, is "checked out for them first".

Camera: perspective, CAM [3.0, 13.5, 21.5], fov 21.5, aimed with CH.aim at the children; the aim is raised in code
until the near curb clears the headline top by 22 px (curbY loop). Light: TXT.deckRig with light az -30 el 16 (from the
camera's left), key warmed 0xffd2a6 i 5, exposure x1.12. Shadows run long up-right across the bars.
Type: bottom left over the near golden lawn, hook 2 lines (width 780, top 902), dek 2 lines, CH.seat a 0.34 fade 180.
Three small live oaks behind the lens (out of frame) shade the near lawn under the type.
World: TXT.sky(v2watch copy), TXT.ground lawn 0xcaa452 wear:false (no pebbles), kit road (sidewalk false), asphalt
recoloured plum 0x9a86c8, TXT.scatter grass on both lawns. Bus canvas lettering planes hidden (no legible text).
Checks: FIG must be {}; crosswalk bar count; child heights vs plan and < 0.72 of the guard; guard projected height
< H/5; no figure in the type box; dek bottom < 1205; near curb above the hook.
Film: bus red warning lamps alternate (fn), crossover hazard lamps blink, children drive -z at 0.24 m/s.

Renders:
- r1 (attempt 3): close camera, worn bars grey, curb and sidewalk edges struck the type and furniture (qa FAIL).
- r2 (attempt 5): higher, sidewalks off, qa only kicker strike; half the frame empty orange lawn, crossing a "red rug".
- r3 (attempt 7): lower oblique, grass scatter, oak shade. qa pass. Oak crowns' shade covered the crossing, no figure shadows.
- r4 (attempt 8): el 16, small oaks close behind lens, vehicles pulled to the line, frame shifted left. Long shadows read. qa pass (warn 3: STOP/SCHOOL BUS raster text in hidden kit planes, no sky in an aerial), value_register ok.
Known: qa warns NO SKY IN FRAME (aerial by design, a warn only).
- r5 (attempt 10): bus roof warning lamps placed from the bus's own roof geometry (they land above the top edge, out of frame), tyre grime overlay on the pavers, smaller near grass. qa pass.
- r6 (attempt 11, last): stop arm deployed with its lettering planes hidden and two flashing lamps on it (it falls out of frame/behind the body, not visible). Grime alpha raised. qa WARN fails 0 warns 3, value_register ok (vivid 0.738, grey mid 0.005, near black 0.044).
Motion probe: ok, changed_share 0.0204, no unrigged or weak (children walking, crossover hazards; bus lamps off frame).

Self score 7.5. Weakest, for the next artist:
- the paver band still reads somewhat as a red mat with a hard rectangle edge (charge 1 risk); a curb ramp at each end, a softer edge, or a lower camera with more road would help.
- the stopped traffic barely reads: the bus is a yellow nose at the right edge, the crossover a sliver at the left; the bus's warning and stop arm lamps are out of frame. Pull the frame wider or move the vehicles closer in x.
- the near lawn is large and plain under the type; grass tufts are sprite-like.
- the guard's free arm hangs near the hip rather than sheltering the children.
qa warns (kept): raster text 'SCHOOL BUS' and 'STOP' are drawn by the kit into planes this slide hides; NO SKY IN FRAME (aerial by design).

## Round 2 rework (fresh artist, 2026-12-28)
Findings fixed: print_ban NO SKY (must_fix), qa lawn edge through headline (must_fix), critic's two fixes (camera, lawn).
- New camera: perspective CAM [4.6, 3.9, 11.6], fov 50, CH.aim puts AIM [0.4,0.7,0] at css (560, 1018). A low oblique
  from the guard's front quarter (camera at +x,+z, guard faces +x toward the bus). Horizon at about y 540, sky in frame.
  The 35 to 40 degree drop the critic asked for can't hold a horizon at any focal length, so the drop is about 17 deg;
  the crossing is seen in true perspective with lit tops and long casts, never plan.
- Type moved to the sky: hook top 156, width 900, 2 lines; dek follows, bottom ~423. CH.seat a 0.40 fade 180.
  New checks: horizon y > dek bottom + 30; oak, row oaks, school, bus rect tops stay under the dek across the type width.
- School moved to (-18,0,-62) with its flagpole removed (it rose into the type); a row of 5 m live oaks at z -24 to -38;
  far sidewalk and a concrete path from the crossing toward the school (conc-walk), mown stripe overlay (mown-turf).
- Lawn recoloured olive gold 0x9eae5c, grass scatter shrunk (scale 0.1 to 0.24) so no sprite tufts.
- Guard: paddle now in the right hand raised toward the bus (GRIP_R [-0.30,1.72,0.52]), left arm held out back
  ([0.66,1.12,-0.34]), rotation PI/2-0.12, at (1.55, -0.75). Kids at (-0.35,0.85) and (0.45,0.15), walking -z.
- Light unchanged: az -30 el 16, warm key. Film unchanged (kids drive, hazards blink, bus/arm lamps fn).
Renders (attempts 12 to 18): 12-15 failed own checks (oak, school/flagpole into type), 16 qa FAIL (src struck by a bar
edge, then site line struck by lane edge line), 17 aim moved down, qa pass, 18 walk, path and mow stripes added.
Final: qa WARN fails 0 warns 3 (SCHOOL BUS/STOP raster text in hidden kit planes; SKY IN FRAME verdict; dek worst-point
contrast warn earlier fixed by a 0.40 seat), value_register ok (vivid 0.689, grey mid 0.005, near black 0.040).
Motion probe ok, changed_share 0.0112.
Self score 7.8. Weakest: the figures are small in a wide frame (guard ~190 px, kids ~120 px) and the guard's sheltering
left arm is hidden behind her body; the oak crowns read dark; the bus windscreen is a black block at the right edge.

## rebuild
subject: a small child stands nose to a painted door jamb in an old house, a big red hardback held flat on their crown against the pencil height ticks.
shot: interior three quarter from the near right of room A at 1.7 m, 49 deg lens, horizontal (no keystone), child seen three quarters from behind.
noun: door jamb growth chart
depth: interior, camera eye height 1.7 m, horizon at about 0.50 from the top (horizontal look; no horizon line drawn)

Round 3 rebuild (fresh artist, 2026-12-28), concept 2 THE GROWTH CHART from rebuild-r3.md. The crossing version is kept at
out/2026-12-27/work/slide-07.r2-crossing.html.
- Plan: partition wall along x (0.26 m thick, coral lime plaster with wrapped trowel mottle texture), doorway 0.9 x 2.03
  centred on x 0, butter enamel trim (jamb boards, casing legs with backband and bead, plinth blocks, head with cap moulding),
  turquoise raised-panel wainscot both sides, honey oak strip floor, room B beyond (TXT.interior w10 d9 h5.2, wall 0x8b7cf0,
  ceiling on) with a turquoise four panel door leaf swung back behind the child, brass knobs.
- The child: chassis `child` tall 1.05, seed 58, rotation -PI/2 (faces the left reveal, back to the camera side). The person
  is built flat, so the head parts (face, hair, brows, eyes) are grown 1.28x about the chin (meshes whose bbox starts above
  the chin or reaches the crown), for child proportions. Checks: height within 7%, < 0.38 of the frame, not in the type box.
- Ticks: 8 older pencil marks (TICKS array, illustrative, climbing, checked) plus today's mark at the measured crown, each
  with an illegible scrawl, on a decal on the reveal face. No numerals.
- Book: built hardback 0.33 x 0.255 x 0.046, cloth boards with weave bump, cream page block with leaf lines, rounded spine,
  yellow headbands; checks it touches the jamb (<4 mm) and sits on the crown (<12 mm). A hex pencil (cedar cone, graphite,
  brass ferrule, pink eraser) lies on it.
- Light: TXT.deckRig light az 58 el 30, key 0xffd6a0 i 5.2, shadow size 5.5 map 4096. Two invisible masks in the key (colorWrite
  off, customDepthMaterial alphaTest): a two over two sash hole 1.3 x 1.6 m (shifted 0.22 m down so the patch stays under
  the type) and a live oak leaf mask. The upper wall stays in violet magenta shade for the type.
- Type: hook top 150 left 72 width 930, 2 lines; dek follows; CH.seat a 0.42 fade 170; src and site line seated a 0.78.
  Check: the door head cap projects at least 16 px under the dek.
- Film: oak leaves stir (fn, the leaf shadows move on the wall, jamb and child), pencil rolls on the book (fn), door leaf drifts (swing).
  Probe ok, changed_share 0.0438, no unrigged or weak.
Renders: 1-2 failed own door-head check; 3 first look (leaf shadows everywhere, qa strikes, child adult); 4-5 failed (head
scale found whole body: person is flat); 6 hook hit counter; 7 hook moved, FOV 49, head 1.28, plaster seams; 8 qa strike =
sun patch under the hook; 9 sash patch lowered, qa pass; 10 leaves moved into the patch, door lighter. Final: qa WARN fails 0
warns 1 (SKY IN FRAME verdict), value_register ok (vivid 0.943, grey mid 0.004, near black 0.005).
Self score 7.8. Weakest: the child still reads a little like a small adult in long jeans (kit body proportions); the door
leaf behind the child is a deep navy slab in shade; the ticks are small at 432 px.
