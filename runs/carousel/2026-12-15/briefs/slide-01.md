# Slide brief, frame 1 of 9, 2026-12-15 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-15/slides`, your file `out/2026-12-15/slides/slide-01.html`
- your private render dir: `out/2026-12-15/work/render-01`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-15/slides --out-dir out/2026-12-15/work/render-01 --only 1` (or render.py into your own dir only). Never render into `out/2026-12-15/render`.
- concepts: `out/2026-12-15/briefs/slide-01.concepts.md`
- the spine chassis: `assets/js/deck/2026-12-15-emptyseat-bespoke.js` (global `CH`). It declares tone explainer, light az -40 el 34, accent #E0956A. It builds four kit models the kit lacks: `air_ride_seat` (options belt, worn, seed, beltMat), `measure_column` (pct, full, radius, empty), `levelling_staff` (length), `driver_logbook` (cover, wear, seed). It exposes `CH.TRUCK` (the one truck: K.make('semi_truck', CH.TRUCK)) and `CH.CAB` (K.make('semi_cab_interior', CH.CAB)), `CH.ACCENT`, `CH.accentMat`, `CH.path`, `CH.seat`, `CH.start`, `CH.studioOpts`. Call `CH.installKit(K, THREE, TXT)` once after initKit. A shipped slide for file shape: `runs/carousel/2026-12-11/slides/slide-03.html` (copy the shape, never the picture).

## The beat
NOBODY IN THE SEAT. Feel the jolt, the wheel is turned and no hand is on it. Know Kodiak now runs driverless for IKEA every day between Dallas and Houston with no human inside the cab, first run December 5th. c4 c3 c2. Figure humans_in_cab_daily_run (zero, so no person is placed and the gold belt hangs slack). Picture: inside a sleeper cab from the passenger seat, the empty driver's seat filling the left, slack gold belt, wheel a few degrees off centre, I-45 concrete and straw verges through the windscreen. The cover opens the question frame 5 and 6 answer: who said it was ready?

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Inside a Class 8 sleeper cab from the passenger seat at seated eye height, looking across at the empty driver's air ride seat filling the left two fifths. The three spoke wheel is turned a few degrees off centre with no hand on it. The unworn belt hangs slack in dusk gold (the accent). Through the windscreen a jointed concrete interstate runs to a cerulean horizon with straw verges and a sedan ahead. Something is already happening: the road is moving. K.make('semi_cab_interior', CH.CAB) for the set (its own seats; replace or overlay the driver seat with K.make('air_ride_seat',{belt:CH.ACCENT, worn:false}) if the kit seat has no belt), K.make('highway'), TXT.sky(R,'v2explainer'). People placed in the driver's seat = FIG.humans_in_cab_daily_run, which is 0; throw if a person would be placed.

Type place suggested: top left, in the windscreen's sky band (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `Nobody in the seat`
- counter: `01 / 09`
- headline (verbatim): `Nobody sits in this driver's seat anymore, so who said the truck was ready?`
- dek (verbatim): `Kodiak says it now runs a daily driverless service for IKEA between Dallas and Houston with no human inside the cab. The first run was Saturday, December 5th.`
- claim ids (the `src` furniture): `c4 c3 c2`

Every sentence stays word for word. "drawn to illustrate" is not printed on this frame.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`: cerulean sky, ice blue, near white key, indigo fill, shadows lean indigo, never black. Colour, never a near black field; grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: no human inside the cab. On this frame: the slack unworn belt only. Never anywhere else, never on type.
- The one truck: bluebonnet #4E5FA8 hull, limestone #EDE6D6 van, no lettering, mirror sensor pods (CH.TRUCK), wherever a truck appears.
- Honesty: no IKEA or Kodiak logo, colours or lettering; no likeness of a real person; no truck count on Interstate 45 (none is published); the 37 trucks are never on a road; the readiness measure is never drawn at 100; no driverless tractor drawn at Baytown or Frisco; no legible text or numeral in the art (numerals go in DOM pills from FIG).

## The neighbours
- frame 0: (none, this is the cover)
- frame 2: SEVEN YEARS WITH A DRIVER. Feel this seat had a person in it. Know Kodiak hauled this lane with safety drivers in the cab since 2019, and the observer never touched the wheel. c34 c30 c29. Figure years_with_driver (seven driver's logbooks stacked on the dash, one per year, read from FIG). Picture: the same cab from the passenger seat, the observer in a work shirt seated, hands in the lap, gaze on the road. No accent.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 11 wonder: wildfire, drones, an unmarked helicopter, mint flight path over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand. Dec 7 people: an index drawer, a seawall, cold case files.

## The figures (window.FIG, exactly)
`{"humans_in_cab_daily_run": 0}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the driver's seat is empty and reads as the subject at 432 px
- the accent appears only on the slack belt
- no hand on the wheel and no person in the driver's seat
- the road beyond the glass reads as a road in daylight
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
