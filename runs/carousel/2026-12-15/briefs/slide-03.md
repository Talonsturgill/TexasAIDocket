# Slide brief, frame 3 of 9, 2026-12-15 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-15/slides`, your file `out/2026-12-15/slides/slide-03.html`
- your private render dir: `out/2026-12-15/work/render-03`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-15/slides --out-dir out/2026-12-15/work/render-03 --only 3` (or render.py into your own dir only). Never render into `out/2026-12-15/render`.
- concepts: `out/2026-12-15/briefs/slide-03.concepts.md`
- the spine chassis: `assets/js/deck/2026-12-15-emptyseat-bespoke.js` (global `CH`). It declares tone explainer, light az -40 el 34, accent #E0956A. It builds four kit models the kit lacks: `air_ride_seat` (options belt, worn, seed, beltMat), `measure_column` (pct, full, radius, empty), `levelling_staff` (length), `driver_logbook` (cover, wear, seed). It exposes `CH.TRUCK` (the one truck: K.make('semi_truck', CH.TRUCK)) and `CH.CAB` (K.make('semi_cab_interior', CH.CAB)), `CH.ACCENT`, `CH.accentMat`, `CH.path`, `CH.seat`, `CH.start`, `CH.studioOpts`. Call `CH.installKit(K, THREE, TXT)` once after initKit. A shipped slide for file shape: `runs/carousel/2026-12-11/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THREE QUARTERS OF THE ROUTE. Know the driver-out leg is 219 miles of IKEA's 292 mile route from Baytown to Frisco. c37 c38 c27 c29. Figures lane_miles, ikea_route_miles, driverless_share_of_route_pct. Picture: a plan material relief of the real counties from Collin and Denton to Harris and Chambers, the whole route a steel inlay, the 219 mile leg raised in gold, pins at Baytown, Houston, Lancaster, Dallas and Frisco. The leg's ends are labelled as areas, never addresses.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
A plan material relief (TXBENCH.relief, TXLOOK.sky2d, TXLOOK.reliefLight) of the real counties from Collin and Denton down to Harris and Chambers from assets/geo/tx-counties.topo.json (TXGeo). County plates in Blackland umber to the north and coastal gold green to the south, seams engraved, Galveston Bay a lower satin plane. The IKEA route Baytown to Frisco as a steel inlay of length proportional to FIG.ikea_route_miles; the driver-out leg raised in dusk gold enamel, its length FIG.lane_miles on the same scale (share = FIG.driverless_share_of_route_pct, throw on mismatch). No road geometry is claimed: draw the route as a schematic line through the placed towns, never as I-45's real path. Brass pins at Baytown, Houston area, Lancaster, Dallas, Frisco from the gazetteer. Pills may carry 219, 292 and 75 percent.

Type place suggested: left column, over the empty west of the relief (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The driver-out leg`
- counter: `03 / 09`
- headline (verbatim): `Kodiak's planned driver-out leg is 219 miles of IKEA's 292 mile route from Baytown to Frisco.`
- dek (verbatim): `Kodiak said that leg would run primarily along Interstate 45 between its Houston and Dallas-area facilities. It is 75 percent of the route by distance.`
- claim ids (the `src` furniture): `c37 c38 c27`

Every sentence stays word for word. "drawn to illustrate" is not printed on this frame.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`: cerulean sky, ice blue, near white key, indigo fill, shadows lean indigo, never black. Colour, never a near black field; grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: no human inside the cab. On this frame: the raised driver-out leg only. Never anywhere else, never on type.
- The one truck: bluebonnet #4E5FA8 hull, limestone #EDE6D6 van, no lettering, mirror sensor pods (CH.TRUCK), wherever a truck appears.
- Honesty: no IKEA or Kodiak logo, colours or lettering; no likeness of a real person; no truck count on Interstate 45 (none is published); the 37 trucks are never on a road; the readiness measure is never drawn at 100; no driverless tractor drawn at Baytown or Frisco; no legible text or numeral in the art (numerals go in DOM pills from FIG).

## The neighbours
- frame 2: SEVEN YEARS WITH A DRIVER. Feel this seat had a person in it. Know Kodiak hauled this lane with safety drivers in the cab since 2019, and the observer never touched the wheel. c34 c30 c29. Figure years_with_driver (seven driver's logbooks stacked on the dash, one per year, read from FIG). Picture: the same cab from the passenger seat, the observer in a work shirt seated, hands in the lap, gaze on the road. No accent.
- frame 4: THE NEXT LANE. Feel that could be my car. Know this runs every day on the interstate Texans drive between Dallas and Houston. c4 c27. Figure interstate (the route shield's number, read from FIG). Picture: I-45 at road level from the left lane, the bluebonnet tractor and limestone van at speed three quarter front in the right lane, the empty seat and gold belt readable through the side glass, a pickup's rear quarter bleeding off left with its driver's head turned toward the truck.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 11 wonder: wildfire, drones, an unmarked helicopter, mint flight path over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand. Dec 7 people: an index drawer, a seawall, cold case files.

## The figures (window.FIG, exactly)
`{"lane_miles": 219, "ikea_route_miles": 292, "driverless_share_of_route_pct": 75}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- county shapes are real Texas counties
- the gold leg is visibly about three quarters of the steel route, measured from FIG
- the leg's ends are labelled as areas, never addresses
- the relief shows measured height and cast shadows, not a flat map
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
