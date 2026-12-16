# Slide brief, frame 8 of 9, 2026-12-15 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-15/slides`, your file `out/2026-12-15/slides/slide-08.html`
- your private render dir: `out/2026-12-15/work/render-08`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-15/slides --out-dir out/2026-12-15/work/render-08 --only 8` (or render.py into your own dir only). Never render into `out/2026-12-15/render`.
- concepts: `out/2026-12-15/briefs/slide-08.concepts.md`
- the spine chassis: `assets/js/deck/2026-12-15-emptyseat-bespoke.js` (global `CH`). It declares tone explainer, light az -40 el 34, accent #E0956A. It builds four kit models the kit lacks: `air_ride_seat` (options belt, worn, seed, beltMat), `measure_column` (pct, full, radius, empty), `levelling_staff` (length), `driver_logbook` (cover, wear, seed). It exposes `CH.TRUCK` (the one truck: K.make('semi_truck', CH.TRUCK)) and `CH.CAB` (K.make('semi_cab_interior', CH.CAB)), `CH.ACCENT`, `CH.accentMat`, `CH.path`, `CH.seat`, `CH.start`, `CH.studioOpts`. Call `CH.installKit(K, THREE, TXT)` once after initKit. A shipped slide for file shape: `runs/carousel/2026-12-11/slides/slide-03.html` (copy the shape, never the picture).

## The beat
NOT ONE SEAT. Know Kodiak's driverless technology already runs in 37 trucks in an industrial application with no human aboard, off the highway. c9. Figure industrial_driverless_trucks (37 seats instanced from FIG). Picture: an axonometric field of 37 identical empty air ride seats on the explainer studio sweep, only the belts gold. No truck, no road, no place.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
An axonometric (OrthographicCamera, raking three quarter) field of K.make('air_ride_seat',{belt:CH.ACCENT}) instanced exactly FIG.industrial_driverless_trucks times on the explainer studio sweep, TXT.studio(R, CH.studioOpts({w:..})), every seat empty, each with its contact shadow, only the belts gold. No truck, no road, no place: these trucks are in an industrial application separate from the IKEA lane. Arrange them in loose ranks with a slight seeded jitter, the field filling at least half the frame.

Type place suggested: top centre, on the sweep's back wall (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `Not one seat`
- counter: `08 / 09`
- headline (verbatim): `Kodiak's driverless technology already runs in 37 trucks with no human aboard in an industrial application.`
- dek (verbatim): `Those trucks belong to an industrial application, separate from the IKEA lane between Dallas and Houston.`
- claim ids (the `src` furniture): `c9 c4`

Every sentence stays word for word. "drawn to illustrate" is not printed on this frame.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`: cerulean sky, ice blue, near white key, indigo fill, shadows lean indigo, never black. Colour, never a near black field; grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: no human inside the cab. On this frame: the belts only. Never anywhere else, never on type.
- The one truck: bluebonnet #4E5FA8 hull, limestone #EDE6D6 van, no lettering, mirror sensor pods (CH.TRUCK), wherever a truck appears.
- Honesty: no IKEA or Kodiak logo, colours or lettering; no likeness of a real person; no truck count on Interstate 45 (none is published); the 37 trucks are never on a road; the readiness measure is never drawn at 100; no driverless tractor drawn at Baytown or Frisco; no legible text or numeral in the art (numerals go in DOM pills from FIG).

## The neighbours
- frame 7: THE MILES BEHIND IT. Know nearly 1,400 loads and more than 800,000 miles carrying IKEA products, and approximately 300,000 unsupervised miles with no one in the cab, two separate tallies. c6 c10 c36. Figures ikea_miles_more_than, unsupervised_miles_approx, ikea_loads_nearly. Picture: a plan relief of two reels of surveyor's steel tape on diamond plate, wound area proportional to the miles (radius from the square root, computed in the slide), the 800,000 tape bright steel, the 300,000 tape gold. Side by side, never nested.
- frame 9: THE FIRST STEP. Feel what comes next. Know Kodiak calls the IKEA launch its first step toward scaling long-haul driverless trucking, and its chief executive says driverless long haul has moved from promise to reality. c12 c11 c2. Figure none. Picture: low on the shoulder ahead of the tractor, a worm's eye at the bumper, grille and sensor pods, the windscreen showing the empty seat, the lane running out behind under late light.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 11 wonder: wildfire, drones, an unmarked helicopter, mint flight path over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand. Dec 7 people: an index drawer, a seawall, cold case files.

## The figures (window.FIG, exactly)
`{"industrial_driverless_trucks": 37}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- exactly FIG.industrial_driverless_trucks seats, counted in code
- no truck, road, map or place in the frame
- every seat empty with a contact shadow
- only belts are gold
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
