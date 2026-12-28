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
