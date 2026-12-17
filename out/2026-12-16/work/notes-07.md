# notes, frame 7 (THE NEIGHBOURS), artist round 1

Concept (concepts file pick 1): a TXBENCH plan material relief of Williamson, Travis, Bastrop and Hays from
assets/geo/tx-counties.topo.json (TXGeo Albers, zoomTo so Taylor to Kyle spans the space above the type). Every other county is a
low violet plinth with incised seams. West of the line Georgetown, Round Rock, Austin, Kyle, San Marcos (all TXGeo.place, never
drawn) the four counties are chalk Edwards limestone with Hill Country relief, east of it plum Blackland clay. Colorado River
(TXGeo.river) is a blue groove. Round Rock plus FIG.neighbour_cities stand as limestone columns (RR tallest, h 70 vs 46), Kyle's
column wears a dark navy plum sleeve, Austin is a flush inlay. No accent anywhere (none recording). Labels are .lab.plain pills
placed by TXGeo.mark with a greedy try list round each pin (throws if no seat or >48 px from the town).

Light: chassis key (relief cannot turn it), TXLOOK.reliefLight('watch'), castLength 260 so the columns throw long ESE shadows.
Type: bottom left block, hook 3 lines (fit 60 to 80), dek 3 lines, foot at y 1180, seated with CH.seat a 0.42.
Checks in code: FIG has two keys; list length == count; raised neighbour columns == FIG.neighbour_count; raised columns == count+1;
four named counties present; label distance and overlap.

Render 1: qa FAIL top loaded (bottom third craft 45 percent). Fix: beyond counties became textured plates with deeper seams,
Colorado carried onto the plinth, columns enlarged, split softened, scale up a touch.
Render 2: qa pass (warn bottom third 77 percent), value_register ok (vivid 0.79, near black 0.05). Weak: Hill Country texture is
popcorn noise, column tops read lavender buttons.
Render 3: Hill Country became stepped limestone benches (quantised fbm), column tops warmer chalk with a chisel draft ring.
  qa REFUSED: 'The neighbours' kicker struck by Williamson's west wall (canvas edge at 80,96, 232x1, 1.6:1).
Render 4: relief calmed under kicker and counter (fwAt), kicker seat a 0.58, cluster moved 90 px east so the wall clears the
  kicker. qa pass (WARN), value_register ok.
Render 5: the limestone/clay split became a crisp wandering Balcones contact with a 2.6 px scarp (it casts a small shadow east).
  qa REFUSED: 'Austin' label struck by the scarp edge behind its pill (449,446 92x10, 7.3:1).
Render 6 (final): every pill seated with CH.seat (Austin a 0.62). qa pass, 0 fails 4 warns (top loaded warn: bottom third 79
  percent of the frame's craft density; the other warns are the console logs). value_register ok: mid 0.179, near black 0.059,
  grey 0.004, vivid 0.800.

Self score 7.6. Still weak: the columns read as small studs at 432 px (their height is only in the long ESE shadows; plan view
  cannot show it otherwise); the bottom third under the type is a plain violet plinth; Round Rock is set apart only by size.
Next if reworked: widen the columns or raise castLength so the shadows carry more, give Round Rock a distinct collar, and
  carry Hays and Bastrop farther under the type (larger zoom) to lift the bottom third. Chassis needed no change.

# rework round (r1 critique 6.8: flat coral discs, seven not separated from Round Rock, empty violet right and below)

Copy check: dek already matches copy.json S7 body verbatim (no Austin in the dek; Austin stays a plain inlay on the map).
Backup of the round 1 slide: out/2026-12-16/tmp/slide-07.r1.html.

What changed (one pass, kept the relief, counties, Balcones split, river, label logic, type block):
- CAMERA: the relief is now seen from the south at about 49 degrees, orthographic. TXGeo projection fitted to a 1080 x 1800
  plan sheet; every raster (county ids, seams, river) drawn with setTransform(2,0,0,2*S,0,0), S = 0.75, so screen = (X, S*Y);
  all ground noise and the Balcones line are evaluated in plan Y (Y/S). Because the map is oblique, map_check reads the
  projection as world space (extent y 1800 > 1.25 x 1350) and holds the places by gazetteer provenance; the slide's own
  code checks each pill against its column (gap <= 30 px) and each column stands exactly on its TXGeo.mark point.
- SCALE: Taylor at screen 205, Kyle at ty0-84, cluster centred at x 548; code throws unless the four counties bleed both
  left and right edges (they also bleed top). Bastrop now runs off the right edge.
- COLUMNS: per-pixel shaded drums (2x2 supersampled overlay, painter order north to south) under the chassis key
  (az -70 el 14 turned to world east/north/up), the bench's ambient warmed 42 percent toward #f2e2d6, key x1.4 with a 0.3
  wrap, sky term by normal z, ground bounce, contact AO, Blinn spec. Seven: matte chalk (#f6f0e6), r 15, h 92, bevel 3.2,
  bedding lines and tooth. Round Rock: stepped two-drum plinth (#cfaa9c), fluted honed ivory shaft (14 flutes, spec 0.55),
  wider capital, h 156 (code throws unless > 1.5 x the seven). Kyle: chalk column with a navy plum cloth sleeve (r 17.2,
  folds, hem shadow line) over its top 38 units. Each column keeps a full height disc in the relief heightfield (h*C) so
  the bench throws its long ESE cast, plus a dressed collar where it meets the ground. castLength 520.
- Thin skyMid haze over the far top 300 px.
- Label tries reordered (left, left-low, right, right-low, above) and kept clear of kicker/counter rects.
- Round Rock first came out apricot; moved to ivory and a plum-leaning plinth so nothing reads as the dusk-gold accent.

Renders this round: 5 (1 baseline look, then 4 builds; 3 failed renders on label seats did not count).
Final gates: qa pass WARN, 0 fails, 4 warns (top loaded: bottom third 79 percent of craft density; three console logs).
value_register ok: mid 0.224, near black 0.061, grey 0.008, vivid 0.744.
Self score 8.0. Still weak: the bottom third under the type is a plain violet plinth (qa warn); the seven columns are small
at 432 px; the Pflugerville pill sits right of its column, nearer Hutto's than ideal.
