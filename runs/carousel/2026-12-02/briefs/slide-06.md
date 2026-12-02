# Slide brief, frame 6 of 9, 2026-12-02 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2.

## The beat
WHERE IT ENDS. Relief. The loss falls to its last year in 2041 and from 2042 the two columns match.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): the rail of twenty levy pillars from its 2046 end, five plain concrete pillars large in the foreground, the gold crowns rising away toward 2031, a barbed wire fence beside it and a person at the 2042 pillar.
Technique planned: txthree outdoor world under TXT.sky v2explainer with the sun reversed from the cover, a 50 mm lens at 1.6 m from the 2046 end. Why: the same rail from its far end is the camera move that shows the loss ending.
Focal: the 2042 pillar, plain concrete, with the person beside it.

## The copy (fixed)
- kicker: `Where it ends`
- counter: `06 / 09`
- headline (verbatim): `From 2042 the estimated loss is $0`
- dek (verbatim): `The estimated loss falls to $17,597,498 in 2041, the last incentive year. From 2042 the table puts the levy at $35,000,215 with the limitation and without it.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c13 c19 c20 c47 to c50`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 1 only. Every other sentence stays word for word.

## The figures (window.FIG, exactly)
`{"table_years": 20, "loss_by_year": {"2027": 0, "2028": 2519361, "2029": 11408361, "2030": 32702673, "2031": 76944991, "2032": 40281886, "2033": 33945132, "2034": 25957910, "2035": 20810093, "2036": 19116275, "2037": 18589096, "2038": 18333634, "2039": 18083282, "2040": 17837936, "2041": 17597498, "2042": 0, "2043": 0, "2044": 0, "2045": 0, "2046": 0}, "levy_with_by_year": {"2027": 276480, "2028": 276480, "2029": 276480, "2030": 276480, "2031": 276480, "2032": 40558366, "2033": 34221612, "2034": 26234390, "2035": 21086573, "2036": 19392755, "2037": 18865576, "2038": 18610114, "2039": 18359762, "2040": 18114416, "2041": 17873978, "2042": 35000215, "2043": 34538381, "2044": 34085783, "2045": 33642237, "2046": 33207562}, "levy_without_by_year": {"2027": 276480, "2028": 2795841, "2029": 11684841, "2030": 32979153, "2031": 77221471, "2032": 80840252, "2033": 68166744, "2034": 52192300, "2035": 41896666, "2036": 38509029, "2037": 37454673, "2038": 36943749, "2039": 36443044, "2040": 35952352, "2041": 35471475, "2042": 35000215, "2043": 34538381, "2044": 34085783, "2045": 33642237, "2046": 33207562}, "pillar_dollars_per_m": 10000000}`

What the art must carry: pillar height: concrete height levy_with_by_year and gold crown height loss_by_year over pillar_dollars_per_m for each of the twenty pillars, read in code and asserted. Every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (the critic grades against these)
- the nearest pillar owns at least 35 percent of the frame height
- the five nearest pillars carry no gold
- the gold crowns behind them match loss_by_year, read in code
- a person stands at the 2042 pillar and touches the ground with a contact shadow
- the camera faces the opposite way from the cover, the sun behind the rail
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-02-levy-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `explainer`, accent `#E3A43A` meaning: the estimated school levy loss, as the Comptroller's table counts it). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.lossMat` (the accent gold, the loss and nothing else), `CH.concreteMat` (the levy kept), `CH.aluMat`, `CH.enamelMat`, `CH.limeMat`, `CH.paperMat`, `CH.woodMat`, `CH.goldMat`.
- shared models you MAY use (never must): `survey_stake`, `filing_packet`, `chip_die`, `levy_bar` from the chassis's `installKit`. Same pillar build as frame 1, from the 2046 end. Kit: person, barbed_wire_fence, pasture.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-02/slides/slide-06.html`
- your render dir: `out/2026-12-02/work/render-06` (yours alone)
- your concepts: `runs/carousel/2026-12-02/briefs/slide-06.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-11-30/slides/slide-09.html`.

## The neighbours
- frame before: BEFORE IT STARTS. The surprise inside the document: the loss starts during construction, before the incentive period.
- frame after: WHAT IT PUTS UP. A tenth. The bond is one of ten equal weights, lifted out.

## What already ran, so do not repeat it
The last decks drew: Nov 30 a skin patch in tweezers, a lab bench of rigs, element field reliefs, seat racks, a shim stack and a dimpled strip. Nov 29 a Hill Country low water crossing, a tiled watershed relief, an iced lattice tower and a liquid cooled hall. Nov 27 a violet server rack, paper reams and a Register page. Nov 26 a turboshaft and a hangar. Nov 14 wafer boats on a lab bench (do NOT draw wafers in a boat). Judges lately charged: flat blocks on a flat field, small heroes leaving dead bands, type over a blurred backdrop, faceted primitives, objects floating above offset shadows, a relief read as hatch at 432 px, and the accent carrying two meanings.
