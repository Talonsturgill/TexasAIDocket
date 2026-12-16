# Slide brief, frame 2 of 9, 2026-12-15 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-15/slides`, your file `out/2026-12-15/slides/slide-02.html`
- your private render dir: `out/2026-12-15/work/render-02`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-15/slides --out-dir out/2026-12-15/work/render-02 --only 2` (or render.py into your own dir only). Never render into `out/2026-12-15/render`.
- concepts: `out/2026-12-15/briefs/slide-02.concepts.md`
- the spine chassis: `assets/js/deck/2026-12-15-emptyseat-bespoke.js` (global `CH`). It declares tone explainer, light az -40 el 34, accent #E0956A. It builds four kit models the kit lacks: `air_ride_seat` (options belt, worn, seed, beltMat), `measure_column` (pct, full, radius, empty), `levelling_staff` (length), `driver_logbook` (cover, wear, seed). It exposes `CH.TRUCK` (the one truck: K.make('semi_truck', CH.TRUCK)) and `CH.CAB` (K.make('semi_cab_interior', CH.CAB)), `CH.ACCENT`, `CH.accentMat`, `CH.path`, `CH.seat`, `CH.start`, `CH.studioOpts`. Call `CH.installKit(K, THREE, TXT)` once after initKit. A shipped slide for file shape: `runs/carousel/2026-12-11/slides/slide-03.html` (copy the shape, never the picture).

## The beat
SEVEN YEARS WITH A DRIVER. Feel this seat had a person in it. Know Kodiak hauled this lane with safety drivers in the cab since 2019, and the observer never touched the wheel. c34 c30 c29. Figure years_with_driver (seven driver's logbooks stacked on the dash, one per year, read from FIG). Picture: the same cab from the passenger seat, the observer in a work shirt seated, hands in the lap, gaze on the road. No accent.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
The same cab (CH.CAB) from the passenger seat, the safety observer seated in the driver's seat, an adult in a work shirt, K.make('person',{role:'worker',pose:'sit_drive',hands:<in the lap, never on the wheel>}), face three quarter away and small, gaze on the road. On the dash, a stack of driver logbooks, K.make('driver_logbook'), one per year, count = FIG.years_with_driver with a throw on mismatch. No accent anywhere: a human is in the cab. Different camera from frame 1 (closer, lower, or reversed).

Type place suggested: right column, over the passenger door and window (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `A driver since 2019`
- counter: `02 / 09`
- headline (verbatim): `Kodiak hauled freight on the Dallas to Houston route with safety drivers in the cab since 2019.`
- dek (verbatim): `Ahead of launch, Kodiak said its trucks were completing deliveries between its Lancaster hub and Houston without human intervention. The safety observer never touched the wheel.`
- claim ids (the `src` furniture): `c34 c29 c30`

Every sentence stays word for word. "drawn to illustrate" is not printed on this frame.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`: cerulean sky, ice blue, near white key, indigo fill, shadows lean indigo, never black. Colour, never a near black field; grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: no human inside the cab. On this frame: none (a person is in the cab). Never anywhere else, never on type.
- The one truck: bluebonnet #4E5FA8 hull, limestone #EDE6D6 van, no lettering, mirror sensor pods (CH.TRUCK), wherever a truck appears.
- Honesty: no IKEA or Kodiak logo, colours or lettering; no likeness of a real person; no truck count on Interstate 45 (none is published); the 37 trucks are never on a road; the readiness measure is never drawn at 100; no driverless tractor drawn at Baytown or Frisco; no legible text or numeral in the art (numerals go in DOM pills from FIG).

## The neighbours
- frame 1: NOBODY IN THE SEAT. Feel the jolt, the wheel is turned and no hand is on it. Know Kodiak now runs driverless for IKEA every day between Dallas and Houston with no human inside the cab, first run December 5th. c4 c3 c2. Figure humans_in_cab_daily_run (zero, so no person is placed and the gold belt hangs slack). Picture: inside a sleeper cab from the passenger seat, the empty driver's seat filling the left, slack gold belt, wheel a few degrees off centre, I-45 concrete and straw verges through the windscreen. The cover opens the question frame 5 and 6 answer: who said it was ready?
- frame 3: THREE QUARTERS OF THE ROUTE. Know the driver-out leg is 219 miles of IKEA's 292 mile route from Baytown to Frisco. c37 c38 c27 c29. Figures lane_miles, ikea_route_miles, driverless_share_of_route_pct. Picture: a plan material relief of the real counties from Collin and Denton to Harris and Chambers, the whole route a steel inlay, the 219 mile leg raised in gold, pins at Baytown, Houston, Lancaster, Dallas and Frisco. The leg's ends are labelled as areas, never addresses.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 11 wonder: wildfire, drones, an unmarked helicopter, mint flight path over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand. Dec 7 people: an index drawer, a seawall, cold case files.

## The figures (window.FIG, exactly)
`{"years_with_driver": 7, "lane_since_year": 2019}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- a person sits in the driver's seat with both hands clear of the wheel
- the logbook count equals FIG.years_with_driver
- no dusk gold anywhere in the frame
- the face is three quarter away and small, no mannequin stare
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
