# Slide brief, frame 9 of 9, 2026-12-15 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-15/slides`, your file `out/2026-12-15/slides/slide-09.html`
- your private render dir: `out/2026-12-15/work/render-09`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-15/slides --out-dir out/2026-12-15/work/render-09 --only 9` (or render.py into your own dir only). Never render into `out/2026-12-15/render`.
- concepts: `out/2026-12-15/briefs/slide-09.concepts.md`
- the spine chassis: `assets/js/deck/2026-12-15-emptyseat-bespoke.js` (global `CH`). It declares tone explainer, light az -40 el 34, accent #E0956A. It builds four kit models the kit lacks: `air_ride_seat` (options belt, worn, seed, beltMat), `measure_column` (pct, full, radius, empty), `levelling_staff` (length), `driver_logbook` (cover, wear, seed). It exposes `CH.TRUCK` (the one truck: K.make('semi_truck', CH.TRUCK)) and `CH.CAB` (K.make('semi_cab_interior', CH.CAB)), `CH.ACCENT`, `CH.accentMat`, `CH.path`, `CH.seat`, `CH.start`, `CH.studioOpts`. Call `CH.installKit(K, THREE, TXT)` once after initKit. A shipped slide for file shape: `runs/carousel/2026-12-11/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE FIRST STEP. Feel what comes next. Know Kodiak calls the IKEA launch its first step toward scaling long-haul driverless trucking, and its chief executive says driverless long haul has moved from promise to reality. c12 c11 c2. Figure none. Picture: low on the shoulder ahead of the tractor, a worm's eye at the bumper, grille and sensor pods, the windscreen showing the empty seat, the lane running out behind under late light.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Low on the shoulder ahead of the tractor, a worm's eye at bumper height: the bluebonnet K.make('semi_truck', CH.TRUCK) nose, chrome grille, mirror sensor pods, road film; through the windscreen the empty driver's seat. The lane runs out behind it under late warm light (lower the key, warmer), a dusk gold lane line ahead of the truck optional. Different world and camera from frame 4.

Type place suggested: lower left, beside the truck's nose (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The first step`
- counter: `09 / 09`
- headline (verbatim): `Kodiak calls the IKEA launch its first step toward scaling long-haul driverless trucking.`
- dek (verbatim): `Its chief executive called the launch "a clear demonstration that driverless long-haul freight has moved from promise to reality".`
- claim ids (the `src` furniture): `c12 c11`

Every sentence stays word for word. "drawn to illustrate" is not printed on this frame.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`: cerulean sky, ice blue, near white key, indigo fill, shadows lean indigo, never black. Colour, never a near black field; grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: no human inside the cab. On this frame: the slack belt behind the glass, or one lane line ahead, not both. Never anywhere else, never on type.
- The one truck: bluebonnet #4E5FA8 hull, limestone #EDE6D6 van, no lettering, mirror sensor pods (CH.TRUCK), wherever a truck appears.
- Honesty: no IKEA or Kodiak logo, colours or lettering; no likeness of a real person; no truck count on Interstate 45 (none is published); the 37 trucks are never on a road; the readiness measure is never drawn at 100; no driverless tractor drawn at Baytown or Frisco; no legible text or numeral in the art (numerals go in DOM pills from FIG).

## The neighbours
- frame 8: NOT ONE SEAT. Know Kodiak's driverless technology already runs in 37 trucks in an industrial application with no human aboard, off the highway. c9. Figure industrial_driverless_trucks (37 seats instanced from FIG). Picture: an axonometric field of 37 identical empty air ride seats on the explainer studio sweep, only the belts gold. No truck, no road, no place.
- frame 10: (none, this is the close)
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 11 wonder: wildfire, drones, an unmarked helicopter, mint flight path over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand. Dec 7 people: an index drawer, a seawall, cold case files.

## The figures (window.FIG, exactly)
`{}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the truck is CH.TRUCK, bluebonnet, no lettering
- the empty seat is readable through the windscreen
- the camera is low at bumper height, unlike frame 4
- late warm light, never a dark field
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
