# Slide brief, frame 3 of 9, 2026-12-02 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2.

## The beat
THE ASK. One cut. The whole estimated levy as one bar, sawn so the gold offcut is 47 percent of it.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): a 1.52 m cast bar on two timber saw horses in the explainer studio sweep, sawn through, the offcut in dusk gold slid aside, a steel tape along it.
Technique planned: txthree in TXT.studio explainer, a 35 mm three quarter from above. Why: a sawn bar makes a share a length a reader can see, and a measured bar is never a dial.
Focal: the kerf where the gold offcut parts from the concrete.

## The copy (fixed)
- kicker: `The Comptroller's estimate`
- counter: `03 / 09`
- headline (verbatim): `The limit takes an estimated 47 percent of the levy`
- dek (verbatim): `The Comptroller estimates the school levy at $759,302,247 without the limitation and $405,174,120 with it. The gross benefit is $354,128,128. The limitation percent is 50%.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c14 c15 c16 c17`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 1 only. Every other sentence stays word for word.

## The figures (window.FIG, exactly)
`{"levy_without": 759302247, "levy_with": 405174120, "benefit": 354128128, "benefit_share_pct": 47}`

What the art must carry: the gold offcut's share of the bar length is benefit over levy_without, computed in code and asserted. Every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (the critic grades against these)
- the bar spans at least 70 percent of the frame width
- the gold offcut's length over the whole bar equals benefit over levy_without within 1 percent, computed in code
- the kept part is concrete and the offcut is dusk gold
- both pieces and both saw horses cast contact shadows
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-02-levy-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `explainer`, accent `#E3A43A` meaning: the estimated school levy loss, as the Comptroller's table counts it). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.lossMat` (the accent gold, the loss and nothing else), `CH.concreteMat` (the levy kept), `CH.aluMat`, `CH.enamelMat`, `CH.limeMat`, `CH.paperMat`, `CH.woodMat`, `CH.goldMat`.
- shared models you MAY use (never must): `survey_stake`, `filing_packet`, `chip_die`, `levy_bar` from the chassis's `installKit`. Build the bar and saw horses in the frame. CH.concreteMat for the kept part, CH.lossMat for the offcut.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-02/slides/slide-03.html`
- your render dir: `out/2026-12-02/work/render-03` (yours alone)
- your concepts: `runs/carousel/2026-12-02/briefs/slide-03.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-11-30/slides/slide-09.html`.

## The neighbours
- frame before: WHERE AND WHAT. Orient. This is Brazos County, College Station's extraterritorial jurisdiction, and the proposal is a chip plant, not a data center.
- frame after: THE FIRST INCENTIVE YEAR. In 2032 the estimated levy with the limitation stands beside the levy without it, a short pier beside a tall one, and the reader feels the cut in brick.

## What already ran, so do not repeat it
The last decks drew: Nov 30 a skin patch in tweezers, a lab bench of rigs, element field reliefs, seat racks, a shim stack and a dimpled strip. Nov 29 a Hill Country low water crossing, a tiled watershed relief, an iced lattice tower and a liquid cooled hall. Nov 27 a violet server rack, paper reams and a Register page. Nov 26 a turboshaft and a hangar. Nov 14 wafer boats on a lab bench (do NOT draw wafers in a boat). Judges lately charged: flat blocks on a flat field, small heroes leaving dead bands, type over a blurred backdrop, faceted primitives, objects floating above offset shadows, a relief read as hatch at 432 px, and the accent carrying two meanings.
