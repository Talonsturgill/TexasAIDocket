# Slide brief, frame 4 of 9, 2026-12-02 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2.

## The beat
THE FIRST INCENTIVE YEAR. In 2032 the estimated levy with the limitation stands beside the levy without it, a short pier beside a tall one, and the reader feels the cut in brick.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): two freestanding brick piers in a school courtyard, 81 courses and 41 courses, a fir story pole between them painted dusk gold over the 40 courses the shorter pier lacks.
Technique planned: txthree outdoor world under TXT.sky v2explainer, a 24 mm worm's eye, a school wing behind from K.make('school'). Why: brick courses are a unit every Texan has counted on a school wall.
Focal: the top course of the short pier where the gold pole runs on.

## The copy (fixed)
- kicker: `The first incentive year`
- counter: `04 / 09`
- headline (verbatim): `The 2032 estimated levy falls from $80,840,252 to $40,558,366`
- dek (verbatim): `Those are the Comptroller's estimates for 2032, without the limitation and with it. Each course of brick stands for a million dollars.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c12 c18`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 1 only. Every other sentence stays word for word.

## The figures (window.FIG, exactly)
`{"pier_without_courses": 81, "pier_with_courses": 41, "pole_gold_courses": 40}`

What the art must carry: pier height in brick courses: the tall pier FIG.pier_without_courses courses, the short pier FIG.pier_with_courses courses, the gold run of the pole FIG.pole_gold_courses courses, counted in code and asserted. Every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (the critic grades against these)
- the tall pier owns at least 60 percent of the frame height
- the tall pier has figures.pier_without_courses courses and the short one figures.pier_with_courses, counted in code with a throw on mismatch
- the story pole is gold over exactly figures.pole_gold_courses courses and the gold run is at least 40 px wide at 1080
- the piers stand on paving with contact shadows
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-02-levy-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `explainer`, accent `#E0956A` meaning: the estimated school levy loss, as the Comptroller's table counts it). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.lossMat` (the accent gold, the loss and nothing else), `CH.concreteMat` (the levy kept), `CH.aluMat`, `CH.enamelMat`, `CH.limeMat`, `CH.paperMat`, `CH.woodMat`, `CH.goldMat`.
- shared models you MAY use (never must): `survey_stake`, `filing_packet`, `chip_die`, `levy_bar` from the chassis's `installKit`. Kit: school (the wing behind). Build the piers course by course.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-02/slides/slide-04.html`
- your render dir: `out/2026-12-02/work/render-04` (yours alone)
- your concepts: `runs/carousel/2026-12-02/briefs/slide-04.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-11-30/slides/slide-09.html`.

## The neighbours
- frame before: THE ASK. One cut. The whole estimated levy as one bar, sawn so the gold offcut is 47 percent of it.
- frame after: BEFORE IT STARTS. The surprise inside the document: the loss starts during construction, before the incentive period.

## What already ran, so do not repeat it
The last decks drew: Nov 30 a skin patch in tweezers, a lab bench of rigs, element field reliefs, seat racks, a shim stack and a dimpled strip. Nov 29 a Hill Country low water crossing, a tiled watershed relief, an iced lattice tower and a liquid cooled hall. Nov 27 a violet server rack, paper reams and a Register page. Nov 26 a turboshaft and a hangar. Nov 14 wafer boats on a lab bench (do NOT draw wafers in a boat). Judges lately charged: flat blocks on a flat field, small heroes leaving dead bands, type over a blurred backdrop, faceted primitives, objects floating above offset shadows, a relief read as hatch at 432 px, and the accent carrying two meanings.
