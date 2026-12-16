# Slide brief, frame 7 of 9, 2026-12-15 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-15/slides`, your file `out/2026-12-15/slides/slide-07.html`
- your private render dir: `out/2026-12-15/work/render-07`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-15/slides --out-dir out/2026-12-15/work/render-07 --only 7` (or render.py into your own dir only). Never render into `out/2026-12-15/render`.
- concepts: `out/2026-12-15/briefs/slide-07.concepts.md`
- the spine chassis: `assets/js/deck/2026-12-15-emptyseat-bespoke.js` (global `CH`). It declares tone explainer, light az -40 el 34, accent #E0956A. It builds four kit models the kit lacks: `air_ride_seat` (options belt, worn, seed, beltMat), `measure_column` (pct, full, radius, empty), `levelling_staff` (length), `driver_logbook` (cover, wear, seed). It exposes `CH.TRUCK` (the one truck: K.make('semi_truck', CH.TRUCK)) and `CH.CAB` (K.make('semi_cab_interior', CH.CAB)), `CH.ACCENT`, `CH.accentMat`, `CH.path`, `CH.seat`, `CH.start`, `CH.studioOpts`. Call `CH.installKit(K, THREE, TXT)` once after initKit. A shipped slide for file shape: `runs/carousel/2026-12-11/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE MILES BEHIND IT. Know nearly 1,400 loads and more than 800,000 miles carrying IKEA products, and approximately 300,000 unsupervised miles with no one in the cab, two separate tallies. c6 c10 c36. Figures ikea_miles_more_than, unsupervised_miles_approx, ikea_loads_nearly. Picture: a plan relief of two reels of surveyor's steel tape on diamond plate, wound area proportional to the miles (radius from the square root, computed in the slide), the 800,000 tape bright steel, the 300,000 tape gold. Side by side, never nested.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
A plan relief of two reels of surveyor's steel tape lying on a diamond plate trailer floor, side by side and never nested. Wound area proportional to miles: radius r is proportional to the square root of the miles, r800 fixed, r300 = r800 x sqrt(FIG.unsupervised_miles_approx / FIG.ikea_miles_more_than), computed in code with a throw. Each reel has a cast hub, flange and spiral coil grooves; each tape tail runs off an edge. The 800,000 IKEA tape is bright steel (an observer was aboard for those), the 300,000 unsupervised tape is dusk gold. Pills carry more than 800,000, approximately 300,000 and nearly 1,400 loads. The body already says the tallies are separate.

Type place suggested: bottom band (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The miles behind it`
- counter: `07 / 09`
- headline (verbatim): `Kodiak says it has driven more than 800,000 miles and delivered nearly 1,400 loads carrying IKEA products.`
- dek (verbatim): `A separate tally counts approximately 300,000 unsupervised autonomous miles with no one in the cab. The release does not say how the two tallies overlap.`
- claim ids (the `src` furniture): `c6 c10`

Every sentence stays word for word. "drawn to illustrate" is not printed on this frame.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`: cerulean sky, ice blue, near white key, indigo fill, shadows lean indigo, never black. Colour, never a near black field; grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: no human inside the cab. On this frame: the unsupervised miles tape only. Never anywhere else, never on type.
- The one truck: bluebonnet #4E5FA8 hull, limestone #EDE6D6 van, no lettering, mirror sensor pods (CH.TRUCK), wherever a truck appears.
- Honesty: no IKEA or Kodiak logo, colours or lettering; no likeness of a real person; no truck count on Interstate 45 (none is published); the 37 trucks are never on a road; the readiness measure is never drawn at 100; no driverless tractor drawn at Baytown or Frisco; no legible text or numeral in the art (numerals go in DOM pills from FIG).

## The neighbours
- frame 6: THE ARGUMENT IN PLACE OF A DRIVER. Know Kodiak says it completed its highway launch safety case, a structured argument supported by evidence, before launch, and the release names no regulator that reviewed it. c7 c40. Figure none beyond the frame's own count of nothing. Picture: a macro of the empty driver's seat cushion with the gold belt buckled across nothing, the buckle latched and the webbing flat over an empty seat, the dash and wheel soft behind. Absence scoped to the fetched December 14th release.
- frame 8: NOT ONE SEAT. Know Kodiak's driverless technology already runs in 37 trucks in an industrial application with no human aboard, off the highway. c9. Figure industrial_driverless_trucks (37 seats instanced from FIG). Picture: an axonometric field of 37 identical empty air ride seats on the explainer studio sweep, only the belts gold. No truck, no road, no place.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 11 wonder: wildfire, drones, an unmarked helicopter, mint flight path over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand. Dec 7 people: an index drawer, a seawall, cold case files.

## The figures (window.FIG, exactly)
`{"ikea_miles_more_than": 800000, "unsupervised_miles_approx": 300000, "ikea_loads_nearly": 1400}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- reel areas follow the miles from FIG, computed, not typed
- the reels sit side by side, never nested or summed
- only the 300,000 tape is gold
- qualifiers more than, approximately and nearly stay with their figures
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
