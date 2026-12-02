# Slide brief, frame 2 of 9, 2026-12-02 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2.

## The beat
WHERE AND WHAT. Orient. This is Brazos County, College Station's extraterritorial jurisdiction, and the proposal is a chip plant, not a data center.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): Brazos County's true outline from assets/geo/tx-counties.topo.json raised as a red sandy loam relief, its neighbours a lower dust plinth, College Station a raised limestone cluster.
Technique planned: TXBENCH.relief in plan under the chassis key, TXLOOK.sky2d field. Why: a reader must see where Brazos County is before any figure, and the county's own outline is committed geometry.
Focal: the limestone cluster of College Station.

## The copy (fixed)
- kicker: `Brazos County Precinct 1`
- counter: `02 / 09`
- headline (verbatim): `The county calls it a chip plant, not a data center`
- dek (verbatim): `KCEN reports the site is in College Station's extraterritorial jurisdiction. The application says the plant would make leading-edge logic chips and ties them to the expansion of domestic AI. The county puts the project at $22.6 billion.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c5 c6 c8 c9 c31`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 1 only. Every other sentence stays word for word.

## The figures (window.FIG, exactly)
`{}`

This frame carries no figure in its drawing. It must still be a finished, specific picture.

## Acceptance (the critic grades against these)
- the whole county outline is in frame and the relief owns at least 25 percent of the frame area
- the county relief covers at least 40 percent of the frame
- the county outline is drawn from the committed TopoJSON, not by hand
- no site pin, precinct line or ETJ line is drawn
- at least two materials and cast shadows read at 432 px
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-02-levy-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `explainer`, accent `#E3A43A` meaning: the estimated school levy loss, as the Comptroller's table counts it). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.lossMat` (the accent gold, the loss and nothing else), `CH.concreteMat` (the levy kept), `CH.aluMat`, `CH.enamelMat`, `CH.limeMat`, `CH.paperMat`, `CH.woodMat`, `CH.goldMat`.
- shared models you MAY use (never must): `survey_stake`, `filing_packet`, `chip_die`, `levy_bar` from the chassis's `installKit`. Use assets/geo/tx-counties.topo.json for Brazos County (FIPS 48041) and its neighbours; TXGeo for College Station. No site pin.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-02/slides/slide-02.html`
- your render dir: `out/2026-12-02/work/render-02` (yours alone)
- your concepts: `runs/carousel/2026-12-02/briefs/slide-02.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-11-30/slides/slide-03.html`.

## The neighbours
- frame before: THE RAIL. Stop the scroll on twenty years of a school district's tax standing in a Brazos County field. The reader should see at once that the gold, the estimated loss, is tallest before the incentive period and gone at the far end.
- frame after: THE ASK. One cut. The whole estimated levy as one bar, sawn so the gold offcut is 47 percent of it.

## What already ran, so do not repeat it
The last decks drew: Nov 30 a skin patch in tweezers, a lab bench of rigs, element field reliefs, seat racks, a shim stack and a dimpled strip. Nov 29 a Hill Country low water crossing, a tiled watershed relief, an iced lattice tower and a liquid cooled hall. Nov 27 a violet server rack, paper reams and a Register page. Nov 26 a turboshaft and a hangar. Nov 14 wafer boats on a lab bench (do NOT draw wafers in a boat). Judges lately charged: flat blocks on a flat field, small heroes leaving dead bands, type over a blurred backdrop, faceted primitives, objects floating above offset shadows, a relief read as hatch at 432 px, and the accent carrying two meanings.
