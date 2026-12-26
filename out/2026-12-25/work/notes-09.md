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
