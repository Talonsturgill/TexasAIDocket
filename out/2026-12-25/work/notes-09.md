# notes-09, frame 9 "Applications close February 2nd, 2027" (Before it closes)

Concept (concepts file pick 1): the rural metal clinic across its empty caliche lot in late sun, the aluminium storefront door
propped open by a rubber wedge, a blank notice inside the sidelight, a strip of grant green light from the room inside
falling over the threshold. Picked because the open door under a going sun is the deadline in one look, and it is a wide
eye level exterior with no people, unlike frame 8's ambulance bay.

Build (all in the slide, chassis only for CH.boot/stage/aim/rigSpec/rigOpts/seat/project/canvasTex/rng):
- world v2win with a warmer horizon and haze, key turned with TXT.deckRig light {az, el} (see renders), key colour warmed 0xffd49a.
- clinic built in the slide: one painted canvas skin (cream R panel, clay wainscot, fasteners, rust streaks under fasteners,
  tea staining from the eave, dust at the foot) mapped in metres onto an extruded front wall with the storefront hole, a
  side wall, and merged geometric ribs every 0.305 m; clay fascia, gutter, downspouts with splash blocks, corner trim,
  slab edge, a clay entry canopy on tie rods, a wall pack, an electric meter.
- storefront: anodized aluminium mullions, transom, sills, glass (opacity 0.2, no shadow), threshold saddle; door leaf
  hinged left, swung out 1.22 rad, stiles, rails, glass, outside pull, inside push bar, closer body + parallel arm to a shoe
  on the transom; rubber wedge extruded under the free edge.
- notice: blank paper with illegible bars and two tape strips, inside the right sidelight.
- lobby behind: vinyl tile, drywall, chair rail, bench, counter, ceiling panel; back wall doorway into a room whose walls
  glow the accent (the recorder's room), a green point light and a green spot out through the door, plus an additive
  green trapezoid on the stoop.
- lot: K pickup (CH.BLUE), concrete wheel stops, K mesquite, K utility_pole with conductors running away, grass + rock scatter.
- film: threshold light breathes, green spot dims, green room glow, door strains at the wedge, notice lifts in the draft,
  mesquite sways.
- checks: FIG must be empty; clinic spans >= a third of frame height; door leaf inside the frame.

## Render log
- r1: camera [-4.3,1.2,10.2] fov 44, key az -58 el 14. qa FAIL: dek struck by the roof's fascia line (roofline rose to the
  left through the type), hook/dek outside the 80 px safe margin. value_register pass (grey mid 0.287, vivid 0.25).
  Looked: mesquite off frame and its shadow turned the whole foreground lot cyan grey, interior blown out, green spill and
  wedge invisible, grass spikes oversized near the lens.
- r2 changes: camera pulled back to [-1.6,1.45,17] fov 36 (flatter roofline, lower building), key az -84 el 13 (grazing the
  facade so ribs rake and interior/green read), warm caliche ground colour, mesquite moved to the near left foreground so
  its long shadow lies across the near lot, smaller grass kept off the centre foreground, lobby light and green glow toned
  down, spill stronger, type to a 2 line right aligned hook (left 120 width 880) and dek (left 400 width 600) inside 80 px.
- r2 result: qa WARN (0 fails), value_register REFUSED (grey mid 0.428, vivid 0.154): grazing key left the facade and lot
  beige grey, pale warm horizon override greyed the sky, mesquite crown cut at top left read as a pine bough.
- r3 changes: key az -66 el 15, colour 0xffc47a x1.25; fill and ambient turned violet (0x6a5ad0, 0x7a70d8) so shadows lean
  violet; sky zenith 0x0f62c0, horizon 0x63b8f2; skin cream warmed to butter, wainscot to a vivid clay; seat a 0.3.
  Result: value pass (grey 0.146, vivid 0.589). Found: nothing built in the slide received or cast shadows (R.scene.add
  skips the flags), so no canopy or pickup shadow.
- r4 changes: traverse sets cast/receive on every built mesh except glass, additive light and the lobby; mesquite moved out
  of frame (only its long shadow lies across the near lot); wedge enlarged 0.19 x 0.058. Result: canopy throws a long
  diagonal shadow down the wall, pickup shadow lands, value pass (grey 0.200).
- r5: warmer lobby light and drywall, casing on the green room doorway, green room floor, counter top, tyre tracks decal.
  Green point light too close blew the green room to white.
- r6: green light back to 9 at (0.7,1.1,-5.4), green wall emissive 0.75: the green room reads mint again. Tracks still
  barely visible. qa WARN 0 fails 3 warns (sky in frame verdict, worst point contrast 4.5 on hook and dek), value pass
  (grey mid 0.198, vivid 0.561, near black 0.008).

## Still weak (for a rework)
- The near lot (bottom third) is a plain caliche field with a tree shadow; the tyre tracks decal does not read. A critic may
  call the foreground empty.
- The glass carries no sky reflection; the lobby reads a little flat lavender.
- The sky reads mid afternoon blue more than late; the gold is on the facade only.
- A small dark diagonal edge right of the pickup's rear wheel near x 1030 y 1200 (probably the tracks plane or the truck
  contact mark).
- Mesquite is not in frame (plan listed it); its shadow stands for it.

## Rework round 1 (r1-slide-09.json 7.6, flow.json craft weakest 7.5; machine_qa worst-point contrast 4.5 on hook and dek)
Backup of the pre-rework slide: work/render-09/slide-09.r6.html.bak.
- r7 to r9 (renders 8 to 10 in the report counter) changes, one pass:
  - door rehung on the RIGHT jamb (group scale.x = -1, rotation.y = OPEN 2.0, about 115 degrees out) so the push bar face,
    closer arm and free edge turn to camera; closer shoe moved to x DOOR.x1 - 0.5; wedge enlarged 0.24 x 0.072 x 0.1, warm
    dark rubber, jammed on the camera side under the free edge (the side the closer pulls toward), plus a violet radial
    contact shadow decal under it. The crop shows the wedge, push bar and closer arm.
  - canopy: front fascia band dropping below the deck, end returns, a drip edge, top cap, vented soffit panels (V grooves,
    perforated strip) with two warm can lights, tie rods into clevis plate pairs with a bolt, bolted wall plates.
  - key lower and warmer: el 9 (was 15), colour 0xffa95a x1.4; horizon deeper blue 0x52a8ee (no gold horizon, it would
    sit behind the white dek).
  - green spill: spot 170 (was 70) aimed out to (-0.9, 0, 3.6); strip now one fan painted for z 0 to 5.6, laid as two
    planes (stoop top, lot), each a normal-blend green tint (0x1f9a68, 0.62) under an additive glow (0.72), so it reads
    green on sunlit caliche at 432 px. Film act drives both opacities.
  - lot: tyre tracks repainted (ruts with a lit lip, tread hatch, thrown caliche), plane moved to the visible lot (z 2.2
    to 12.2); a loose concrete wheel stop with rebar pins at (-2.3, 4.9); 18 flat caliche cobbles z 2.6 to 6.8, kept off
    the footer.
  - camera [-2.2, 1.35, 15.4] (closer). Type seats: hook+dek a 0.4 (was 0.3), dek a 0.34 (was 0.22).
- Result r9: qa WARN 0 fails 1 warn (sky in frame verdict only; both contrast warns gone), value_register ok (grey mid
  0.172, vivid 0.537, near black 0.005). Self score 8.2.
- Still weak: door leaf is still a narrow slice of the frame (about a tenth of its width); cobbles are low poly; the
  sky reads afternoon blue, the late hour is carried by the low gold key and long shadows only.
- Motion plate (motion_plates.py --strict) NOT finished: stopped at the 30 minute background limit with about a third of
  the frames written, the GPU shared with eight other plate renders. The rig kept its six acts (threshold light now drives
  both spill layers' opacity, green spot, green wall glow, door at the wedge, notice, mesquite sway and leaves); rerun the
  strict command when the GPU is free.

## Rebuild round 2 (r2-slide-09.json 7.8: door too narrow, wedge tiny, faceted pebbles, plain curb stop, canopy a plank)
Concept 4 appended to the concepts file (THE DOOR AT THE STOOP: concept 1 walked in). Backup of the pre-rebuild slide:
work/render-09/slide-09.r2-rework.html.bak. Four renders (report counter 11 to 14). Motion plate NOT run (showrunner's order).
- Camera [-2.9, 1.45, 9.8] fov 40, threshold aimed to (540, 1080). Key unchanged az -64 el 9.
- Eave lowered to WALL_H 3.2 (storefront top 2.55, canopy deck centre CY 2.67, tie rods to WALL_H - 0.12, wall pack moved to x -2.4)
  so the sky band above the roof keeps the type: hook top 124 right aligned 2 lines, dek left 120 width 880 2 lines (follow 18).
- Door rehung on the LEFT jamb, rotation.y = -OPEN, OPEN 1.4 (about 80 degrees out toward the lens; 1.22 read as a pane standing
  in the opening). Closer shoe at DOOR.x0 + 0.45. Door strain act cut to 0.03 rad (it would cut into the wedge).
- Wedge: yellow rubber shop wedge 0.27 x 0.08 x 0.12 with five moulded ribs, toe under the bottom rail, heel toward the lens,
  tight violet contact shadow and a shadow line under the leaf foot. Reads at 432 px.
- Green room doorway moved to x 1.0 to 2.0 (seen through the opening from this camera), both green side walls, light, spot moved;
  spill fan repainted to lean toward the lens; spot 85, penumbra 1.0; stoop tint opacity 0.42 (own material, breathes in the film).
- Lot: loose wheel stop and faceted cobbles removed; 16 rounded half sunk caliche stones (24x16 spheres, 5 tints), fine rock grit
  260 at 6 to 18 mm; grass kept away from the lens. Pickup moved out of frame (x 6.8).
- Stoop: warmed 0xe6cfae, broom finish decal, two tooled joints (shadowed and lit wall). Canopy: half round gutter with end caps,
  galv hangers and a leader at the right end.
- footWash a 0.56 height 210 (site line contrast warn 3.5 then 4.1, gone at r13).
- Final r14: qa WARN 0 fails 1 warn (sky in frame verdict), value_register ok (grey mid 0.141, vivid 0.544, near black 0.000).
- Door now spans about 30 percent of the frame height (was about 21). Self score 8.0.
- Still weak: the leaf at 80 degrees reads slim and edge on; the stoop is a broad pale slab with flat cyan light shafts; canopy
  front band still a large smooth red face.

## Hard gate repair (r3-slide-09.json 7.9: door opens shallow from a square camera; rural cue lost; mint spill into footer)
Backup of the r3 slide: out/2026-12-25/tmp/slide-09.r3.html.bak. Three renders. Motion plate NOT run (order).
- Camera moved to [-4.3, 1.45, 9.2] (about 25 degrees left of the door axis), key intensity x1.6 (was 1.4).
- Render A: left camera with the leaf still on the LEFT jamb at 60 degrees read as a closed door (on the hinge side the
  leaf projects straight over its own opening). Also a second mesquite for a siding shadow: read as a soft smear, cut.
- Fix: leaf rehung on the RIGHT jamb (door.scale.x = -1, rotation.y = +OPEN, OPEN 1.92, about 110 degrees out). The open
  doorway is now clear, the leaf stands foreshortened in front of the right sidelight with its push bar face turned to
  the lens and lit by the low sun. Closer body, spindle and shoe moved to the push face; wedge heel and contact shadow
  turned with WROT = atan2(nOut.z, -nOut.x); door strain act sign flipped. Notice moved to the left sidelight.
- Spill fan gradient now fades out by 0.7 of its length (lot no longer glows up into the footer).
- Rural cue: utility pole with transformer moved to (0.2, 0, -14) so it rises behind the roof at upper left, a sagging
  service drop to a galv weatherhead mast on the roof at x -2.7.
- Final: qa WARN 0 fails 1 warn (SKY IN FRAME verdict), value_register ok (grey mid 0.177, vivid 0.527, near black 0.001).
  Self score 8.2. Still weak: the near lot below the stoop is a cool teal grey field; drop cable thin at 432 px.
