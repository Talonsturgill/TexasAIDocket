# Slide brief, frame 7 of 9, 2026-12-03 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE FEE. A share held back. The fee would be priced on 20 percent of estimated use, $2,264 a month at the threshold by the staff estimate, and the city keeps it with no permit.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A TXBENCH plan relief of a machined aluminium plate milled into equal troughs, the count computed as 100 over FIG.fee_share_pct, exactly one holding water, the rest dry with a bright tool path finish.
Technique planned: TXBENCH.relief over TXLOOK.sky2d, TXLOOK.reliefLight(), plan only. Plate land, trough floors and water surface at measured mm stated in the code comment. Anodised aluminium and water, high specular, cast shadows inside every trough wall.
Focal: the one filled trough.

## The copy (fixed)
- kicker: `Lubbock water reservation fee, first reading`
- counter: `07 / 09`
- headline (verbatim): `$2,264 a month, kept without a permit`
- dek (verbatim): `That is the staff estimate at the threshold, based on 20% of estimated use at the Block 1 rate. About $27,168 a year, computed from the staff estimate. With no building permit within two years of filing, the city would keep it.`
- labels (optional, keep any you use verbatim): ["20% at the Block 1 rate", "at least two years"]
- claim ids (the `src` furniture): `c2 c18 c19 c20 c21`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 6 only. Do not add it here. Every other sentence stays word for word. The draft and the fee are NOT adopted, so never change a "would" into a statement of law.

## The figures (window.FIG, exactly)
`{"fee_share_pct": 20, "fee_month": 2264, "fee_year": 27168}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the trough count is computed from FIG.fee_share_pct in code and asserted
- exactly one trough holds water
- no pink accent on this frame
- no legible text or numeral in the relief
- the dek says the fee would be priced on one fifth, never that it is charged
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-03-fenceline-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `people`, accent `#FF4FA3` meaning: a line on the ground that the draft's limits are measured along). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat` (the accent pink, the property line and nothing else), `CH.soilMat`, `CH.lintMat`, `CH.chalkMat`, `CH.brickMat`, `CH.cedarMat`, `CH.galvMat`, `CH.brassMat`, `CH.steelMat`, `CH.walnutMat`, `CH.polymerMat`, `CH.foamMat`, `CH.waterMat(K, thickness)`.
- shared models you MAY use (never must): `property_pin`, `goalpost`, `sound_level_meter`, `water_cube` from the chassis's `installKit`, plus every kit model in ARSENAL.md (privacy_fence, person, crop_rows, cotton_module, lath_stake, ranch_house, yard, podium, hearing_dais, public_seating, water_tower, pickup, live_oak, mesquite).
- the recurring anonymous resident: `K.make('person', { role:'resident', seed:7 })` in a plum jacket, always from behind or far off, never a likeness of a real person.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-03/slides/slide-07.html`
- your render dir: `out/2026-12-03/work/render-07` (yours alone)
- your concepts: `out/2026-12-03/briefs/slide-07.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-02/slides/slide-03.html` (a txthree frame) or `runs/carousel/2026-12-02/slides/slide-02.html` (a relief).

## The neighbours
- frame before: ONE DAY OF WATER. Size. The fee would reach a development projected to use at least 100,000 gallons of city water a day, and here is that one day beside a house.
- frame after: THE CALENDAR. Time as a length. December 10th the moratorium hearing, January 26th the zoning rules, and two things with no date at all.

## What already ran, so do not repeat it
Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, brick piers, a cobalt plate of milled channels, a walnut weight case, a ranch gate and a board room from the podium. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country low water crossing and a limestone watershed relief. Nov 27 a violet server rack and Register pages. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
