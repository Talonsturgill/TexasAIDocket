# Slide brief, frame 5 of 9, 2026-12-15 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-15/slides`, your file `out/2026-12-15/slides/slide-05.html`
- your private render dir: `out/2026-12-15/work/render-05`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-15/slides --out-dir out/2026-12-15/work/render-05 --only 5` (or render.py into your own dir only). Never render into `out/2026-12-15/render`.
- concepts: `out/2026-12-15/briefs/slide-05.concepts.md`
- the spine chassis: `assets/js/deck/2026-12-15-emptyseat-bespoke.js` (global `CH`). It declares tone explainer, light az -40 el 34, accent #E0956A. It builds four kit models the kit lacks: `air_ride_seat` (options belt, worn, seed, beltMat), `measure_column` (pct, full, radius, empty), `levelling_staff` (length), `driver_logbook` (cover, wear, seed). It exposes `CH.TRUCK` (the one truck: K.make('semi_truck', CH.TRUCK)) and `CH.CAB` (K.make('semi_cab_interior', CH.CAB)), `CH.ACCENT`, `CH.accentMat`, `CH.path`, `CH.seat`, `CH.start`, `CH.studioOpts`. Call `CH.installKit(K, THREE, TXT)` once after initKit. A shipped slide for file shape: `runs/carousel/2026-12-11/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE YARDSTICK. Know Kodiak's Autonomy Readiness Measure, the share of its safety case materially complete, went 84, 86, 91, 93 and 96 percent from February to September, toward 100. It is Kodiak's own measure. c39 c31 c41 c32 c33. Figures arm_series, arm_target_pct. Picture: five machined aluminium columns at true month spacing on one rail, heights read from FIG, against a surveyor's staff with 0 and 100, and an empty clear acrylic column at 100. Nothing filled to 100.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Studio: TXT.studio(R, CH.studioOpts()). Five K.make('measure_column',{pct}) on an anodised base rail at true month spacing (February, April, July, August, September), heights read from FIG.arm_series, plus an empty acrylic K.make('measure_column',{pct:FIG.arm_target_pct, empty:true}) at the year's end. A K.make('levelling_staff') beside them with DOM pills at 0 and 100 at the staff's true heights. Orthographic or long lens raking three quarter so heights compare honestly. Month pills at each foot. No accent (this is a measure, not an empty cab).

Type place suggested: left column (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The yardstick`
- counter: `05 / 09`
- headline (verbatim): `Kodiak's own readiness measure went from 84 percent in February to 96 percent in September.`
- dek (verbatim): `The measure is the share of its safety case materially complete. It read 86 percent in April, 91 in July and 93 in August. Kodiak expected to reach 100 percent.`
- claim ids (the `src` furniture): `c39 c41 c31 c32 c33`

Every sentence stays word for word. "drawn to illustrate" is not printed on this frame.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`: cerulean sky, ice blue, near white key, indigo fill, shadows lean indigo, never black. Colour, never a near black field; grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: no human inside the cab. On this frame: none. Never anywhere else, never on type.
- The one truck: bluebonnet #4E5FA8 hull, limestone #EDE6D6 van, no lettering, mirror sensor pods (CH.TRUCK), wherever a truck appears.
- Honesty: no IKEA or Kodiak logo, colours or lettering; no likeness of a real person; no truck count on Interstate 45 (none is published); the 37 trucks are never on a road; the readiness measure is never drawn at 100; no driverless tractor drawn at Baytown or Frisco; no legible text or numeral in the art (numerals go in DOM pills from FIG).

## The neighbours
- frame 4: THE NEXT LANE. Feel that could be my car. Know this runs every day on the interstate Texans drive between Dallas and Houston. c4 c27. Figure interstate (the route shield's number, read from FIG). Picture: I-45 at road level from the left lane, the bluebonnet tractor and limestone van at speed three quarter front in the right lane, the empty seat and gold belt readable through the side glass, a pickup's rear quarter bleeding off left with its driver's head turned toward the truck.
- frame 6: THE ARGUMENT IN PLACE OF A DRIVER. Know Kodiak says it completed its highway launch safety case, a structured argument supported by evidence, before launch, and the release names no regulator that reviewed it. c7 c40. Figure none beyond the frame's own count of nothing. Picture: a macro of the empty driver's seat cushion with the gold belt buckled across nothing, the buckle latched and the webbing flat over an empty seat, the dash and wheel soft behind. Absence scoped to the fetched December 14th release.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 11 wonder: wildfire, drones, an unmarked helicopter, mint flight path over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand. Dec 7 people: an index drawer, a seawall, cold case files.

## The figures (window.FIG, exactly)
`{"arm_series": [{"month": "February", "pct": 84}, {"month": "April", "pct": 86}, {"month": "July", "pct": 91}, {"month": "August", "pct": 93}, {"month": "September", "pct": 96}], "arm_target_pct": 100}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- column heights match FIG.arm_series on one scale, throw on mismatch
- 0 and 100 anchors are visible on the staff
- the 100 column is empty and clear, never filled
- the five differences read at 432 px
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
