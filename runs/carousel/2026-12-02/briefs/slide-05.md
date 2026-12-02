# Slide brief, frame 5 of 9, 2026-12-02 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2.

## The beat
BEFORE IT STARTS. The surprise inside the document: the loss starts during construction, before the incentive period.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): Attachment B, the Comptroller's 20 year table, as a machined aluminium relief plate of twenty milled row channels, each as long as its year's levy without the limitation, a pale inlay to the levy with it and a gold anodised floor for the rest, the first five rows bracketed by a raised rule.
Technique planned: TXBENCH.relief in plan under the chassis key, TXLOOK.sky2d field. Why: the news is inside a table, so the table itself becomes a machined object a reader can read by length.
Focal: the bracket round the first five rows.

## The copy (fixed)
- kicker: `Attachment B, 20-Year Analysis`
- counter: `05 / 09`
- headline (verbatim): `The loss starts before the incentive does`
- dek (verbatim): `Construction is projected for 2027 to 2031. In those years the levy with the limitation stays at $276,480. The table counts $123,575,386 of the estimated loss before 2032.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c10 c11 c12 c34 to c38`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 1 only. Every other sentence stays word for word.

## The figures (window.FIG, exactly)
`{"table_years": 20, "loss_by_year": {"2027": 0, "2028": 2519361, "2029": 11408361, "2030": 32702673, "2031": 76944991, "2032": 40281886, "2033": 33945132, "2034": 25957910, "2035": 20810093, "2036": 19116275, "2037": 18589096, "2038": 18333634, "2039": 18083282, "2040": 17837936, "2041": 17597498, "2042": 0, "2043": 0, "2044": 0, "2045": 0, "2046": 0}, "levy_with_by_year": {"2027": 276480, "2028": 276480, "2029": 276480, "2030": 276480, "2031": 276480, "2032": 40558366, "2033": 34221612, "2034": 26234390, "2035": 21086573, "2036": 19392755, "2037": 18865576, "2038": 18610114, "2039": 18359762, "2040": 18114416, "2041": 17873978, "2042": 35000215, "2043": 34538381, "2044": 34085783, "2045": 33642237, "2046": 33207562}, "levy_without_by_year": {"2027": 276480, "2028": 2795841, "2029": 11684841, "2030": 32979153, "2031": 77221471, "2032": 80840252, "2033": 68166744, "2034": 52192300, "2035": 41896666, "2036": 38509029, "2037": 37454673, "2038": 36943749, "2039": 36443044, "2040": 35952352, "2041": 35471475, "2042": 35000215, "2043": 34538381, "2044": 34085783, "2045": 33642237, "2046": 33207562}, "build_years": 5}`

What the art must carry: row count FIG.table_years, each row's gold floor length loss_by_year on the plate scale, the bracket over FIG.build_years rows, asserted. Every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (the critic grades against these)
- the plate owns at least 60 percent of the frame area
- twenty row channels, counted from figures.table_years with a throw on mismatch
- each row's gold floor length equals loss_by_year on the plate's scale
- rows are at least 40 px tall at 1080 so they never read as hatch
- the first figures.build_years rows sit inside a raised bracket
- no legible text in the art, the year labels are DOM type if any
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-02-levy-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `explainer`, accent `#E3A43A` meaning: the estimated school levy loss, as the Comptroller's table counts it). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.lossMat` (the accent gold, the loss and nothing else), `CH.concreteMat` (the levy kept), `CH.aluMat`, `CH.enamelMat`, `CH.limeMat`, `CH.paperMat`, `CH.woodMat`, `CH.goldMat`.
- shared models you MAY use (never must): `survey_stake`, `filing_packet`, `chip_die`, `levy_bar` from the chassis's `installKit`. TXBENCH.relief plate. Rows tall enough never to read as hatch.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-02/slides/slide-05.html`
- your render dir: `out/2026-12-02/work/render-05` (yours alone)
- your concepts: `runs/carousel/2026-12-02/briefs/slide-05.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-11-30/slides/slide-03.html`.

## The neighbours
- frame before: THE FIRST INCENTIVE YEAR. In 2032 the estimated levy with the limitation stands beside the levy without it, a short pier beside a tall one, and the reader feels the cut in brick.
- frame after: WHERE IT ENDS. Relief. The loss falls to its last year in 2041 and from 2042 the two columns match.

## What already ran, so do not repeat it
The last decks drew: Nov 30 a skin patch in tweezers, a lab bench of rigs, element field reliefs, seat racks, a shim stack and a dimpled strip. Nov 29 a Hill Country low water crossing, a tiled watershed relief, an iced lattice tower and a liquid cooled hall. Nov 27 a violet server rack, paper reams and a Register page. Nov 26 a turboshaft and a hangar. Nov 14 wafer boats on a lab bench (do NOT draw wafers in a boat). Judges lately charged: flat blocks on a flat field, small heroes leaving dead bands, type over a blurred backdrop, faceted primitives, objects floating above offset shadows, a relief read as hatch at 432 px, and the accent carrying two meanings.
