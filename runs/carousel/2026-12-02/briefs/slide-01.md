# Slide brief, frame 1 of 9, 2026-12-02 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2.

## The beat
THE RAIL. Stop the scroll on twenty years of a school district's tax standing in a Brazos County field. The reader should see at once that the gold, the estimated loss, is tallest before the incentive period and gone at the far end.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): a rail of twenty cast concrete levy pillars 1.2 m square, 3 m apart, standing in Brazos County pasture on red clay, each as tall as one year's levy without the limitation at one metre per $10 million, concrete up to the levy with it and dusk gold above, a person at the base of the 2032 pillar.
Technique planned: txthree outdoor world, TXT.sky v2explainer, TXT.ground grass on red clay, a 28 mm low three quarter from the 2031 end. Why: the story is a table nobody reads, and a field of pillars read against a person needs no chart.
Focal: the 2031 pillar's gold crown on its concrete stub.

## The copy (fixed)
- kicker: `College Station ISD, Brazos County`
- counter: `01 / 09`
- headline (verbatim): `TSMC asks to limit a school tax, an estimated $354,128,128`
- dek (verbatim): `TSMC Arizona Corporation applied for a JETI school tax limitation with College Station ISD. Each pillar stands for a tax year in the Comptroller's table and is drawn to illustrate. The gold is the estimated loss.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c1 c4 c17 c34 to c50`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 1 only. Every other sentence stays word for word.

## The figures (window.FIG, exactly)
`{"table_years": 20, "loss_by_year": {"2027": 0, "2028": 2519361, "2029": 11408361, "2030": 32702673, "2031": 76944991, "2032": 40281886, "2033": 33945132, "2034": 25957910, "2035": 20810093, "2036": 19116275, "2037": 18589096, "2038": 18333634, "2039": 18083282, "2040": 17837936, "2041": 17597498, "2042": 0, "2043": 0, "2044": 0, "2045": 0, "2046": 0}, "levy_with_by_year": {"2027": 276480, "2028": 276480, "2029": 276480, "2030": 276480, "2031": 276480, "2032": 40558366, "2033": 34221612, "2034": 26234390, "2035": 21086573, "2036": 19392755, "2037": 18865576, "2038": 18610114, "2039": 18359762, "2040": 18114416, "2041": 17873978, "2042": 35000215, "2043": 34538381, "2044": 34085783, "2045": 33642237, "2046": 33207562}, "levy_without_by_year": {"2027": 276480, "2028": 2795841, "2029": 11684841, "2030": 32979153, "2031": 77221471, "2032": 80840252, "2033": 68166744, "2034": 52192300, "2035": 41896666, "2036": 38509029, "2037": 37454673, "2038": 36943749, "2039": 36443044, "2040": 35952352, "2041": 35471475, "2042": 35000215, "2043": 34538381, "2044": 34085783, "2045": 33642237, "2046": 33207562}, "pillar_dollars_per_m": 10000000}`

What the art must carry: gold crown height of each of the twenty pillars is loss_by_year over pillar_dollars_per_m, concrete height levy_with_by_year over the same, read in code and asserted. Every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (the critic grades against these)
- the 2031 and 2032 pillars together own at least 40 percent of the frame height at 432 px
- twenty pillars stand in the frame, counted from figures.table_years in the frame's code with a throw on mismatch
- every pillar's gold crown height equals loss_by_year over pillar_dollars_per_m, and the 2027 and 2042 to 2046 pillars show no gold
- a person stands at a pillar base for scale and is under a fifth of the 2031 pillar's height
- the rail and the person cast shadows onto the ground and touch it
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-02-levy-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `explainer`, accent `#E3A43A` meaning: the estimated school levy loss, as the Comptroller's table counts it). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.lossMat` (the accent gold, the loss and nothing else), `CH.concreteMat` (the levy kept), `CH.aluMat`, `CH.enamelMat`, `CH.limeMat`, `CH.paperMat`, `CH.woodMat`, `CH.goldMat`.
- shared models you MAY use (never must): `survey_stake`, `filing_packet`, `chip_die`, `levy_bar` from the chassis's `installKit`. levy_bar may help as a reference, but build the pillars properly: 1.2 m square concrete shafts with form tie holes and a dusk gold anodised crown via CH.lossMat and CH.concreteMat. Kit: person, pasture, live_oak, cedar_elm, barbed_wire_fence.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-02/slides/slide-01.html`
- your render dir: `out/2026-12-02/work/render-01` (yours alone)
- your concepts: `runs/carousel/2026-12-02/briefs/slide-01.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-11-30/slides/slide-09.html`.

## The neighbours
- frame before: (none, this is the cover)
- frame after: WHERE AND WHAT. Orient. This is Brazos County, College Station's extraterritorial jurisdiction, and the proposal is a chip plant, not a data center.

## What already ran, so do not repeat it
The last decks drew: Nov 30 a skin patch in tweezers, a lab bench of rigs, element field reliefs, seat racks, a shim stack and a dimpled strip. Nov 29 a Hill Country low water crossing, a tiled watershed relief, an iced lattice tower and a liquid cooled hall. Nov 27 a violet server rack, paper reams and a Register page. Nov 26 a turboshaft and a hangar. Nov 14 wafer boats on a lab bench (do NOT draw wafers in a boat). Judges lately charged: flat blocks on a flat field, small heroes leaving dead bands, type over a blurred backdrop, faceted primitives, objects floating above offset shadows, a relief read as hatch at 432 px, and the accent carrying two meanings.
