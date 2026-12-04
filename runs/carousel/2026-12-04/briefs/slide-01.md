# Slide brief, frame 1 of 9, 2026-12-04 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE LINE. Stop. ERCOT tested about 260 large load projects for whether they stay on through a voltage dip.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): Worm's eye at the foot of a 345 kV lattice transmission tower that fills more than half the frame, glass insulator strings catching the coral dusk, the conductors sagging away across open caliche and mesquite country to a low campus of lit windows on the horizon (the lit windows in the accent). A conductor leaves the frame on the right edge (EDGE_TEASE).
Technique planned: txthree outdoor, TXT.sky(R,'v2watch'), 24 mm from 0.5 m. Kit: transmission_tower {voltage:345, insulator:'glass'}, power_line, data_center (distant, windows lit only where the accent applies, no signage), mesquite, caliche_road or TXT.ground caliche, TXT.scatter scrub, TXT.contact at the footings, TXT.weather.
Focal: the tower against the dusk with the line running to the lit campus.

## The copy (fixed)
- kicker: `ERCOT Batch Zero`
- counter: `01 / 09`
- headline (verbatim): `ERCOT tested about 260 large load projects`
- dek (verbatim): `Each was tested for whether it rides through a voltage disturbance. ERCOT took the results to its Large Load Working Group in November.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c1 c2`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 2 only. Every other sentence stays word for word. The test ran on each project's computer MODEL: never draw or imply a blackout, an outage, smoke, sparks or a real data center that went dark. No real site, company or county.

## The figures (window.FIG, exactly)
`{"projects_tested_approx": 260}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the tower and its footings carry contact shadows and weathering
- the accent appears only on lit windows of the distant campus
- no company sign, logo or legible text anywhere
- the tower fills at least half the frame height at 432 px
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-04-hundredwindows-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `watch`, accent `#E0956A` meaning: a load whose model stayed on through the dip). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat`/`CH.litMat` (the accent, a load that stayed on through the dip, and nothing else), `CH.calicheMat`, `CH.galvMat`, `CH.glassMat`, `CH.aluMat`, `CH.enamelMat`, `CH.paperMat`, `CH.inkMat`, `CH.steelMat`, `CH.panelMat`.
- shared models you MAY use (never must): `window_wall` (options cols, rows, lit: array of bay indices) and `strip_chart_recorder` from the chassis's `installKit`, plus every kit model in ARSENAL.md (transmission_tower, power_line, h_frame, substation, power_transformer, data_center, checkpoint_gate, caliche_road, chiller, structural_frame, person, desk, document_stack, mesquite).
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-04/slides/slide-01.html`
- your render dir: `out/2026-12-04/work/render-01` (yours alone)
- your concepts: `out/2026-12-04/briefs/slide-01.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-03/slides/slide-01.html` (a txthree frame) or `runs/carousel/2026-12-03/slides/slide-04.html` (a relief).

## The neighbours
- frame before: (none, this is the cover)
- frame after: THE TEST. Lean in. The tests ran on each project's computer model, from September to November. One trace holds through the dip, one falls.

## What already ran, so do not repeat it
Dec 3 a Lubbock back fence, survey flagging, a football field in cotton, a sound meter, a water cube. Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, a board room. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country flood crossing and a limestone relief. Nov 27 a violet server rack and Register pages. Nov 13 pads, cable reels, battery packs and a trench. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
