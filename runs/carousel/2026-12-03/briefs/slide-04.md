# Slide brief, frame 4 of 9, 2026-12-03 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE PLAT. Calm precision. On-site generation would sit 500 feet back, 1.7 times the building setback, and the postponed motion carried 1,000 feet, twice the draft's.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A TXBENCH plan relief of the parcel edge. At the bottom three ranch house roofs and yards and the fence. The pink property line as a raised ridge. A pale caliche band to the 300 foot line, cotton row corduroy beyond, and two copper grooves at the 500 and 1,000 foot lines. Offsets computed in metres from the FIG values on one scale.
Technique planned: TXBENCH.relief over TXLOOK.sky2d with TXLOOK.reliefLight(), plan only under the chassis key. At least four materials: brick roofs, caliche, red soil rows, copper, the pink ridge. Heights measured in mm and stated in the code comment.
Focal: the two copper grooves, the far one exactly twice as far from the pink line as the near.

## The copy (fixed)
- kicker: `On-site power generation`
- counter: `04 / 09`
- headline (verbatim): `On-site power would sit 500 feet back`
- dek (verbatim): `That is 1.7 times the building line. The motion under discussion included a 1,000 foot setback, twice the draft. It would have allowed data centers as a limited use and given up to five years to secure grid interconnection.`
- labels (optional, keep any you use verbatim): ["300 feet", "500 feet", "1,000 feet"]
- claim ids (the `src` furniture): `c6 c7 c9 c10 c11`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 6 only. Do not add it here. Every other sentence stays word for word. The draft and the fee are NOT adopted, so never change a "would" into a statement of law.

## The figures (window.FIG, exactly)
`{"building_setback_m": 91, "gen_setback_m": 152, "motion_gen_setback_m": 305, "gen_over_building": 1.7, "motion_gen_multiple": 2, "building_setback_ft": 300, "gen_setback_ft": 500, "motion_gen_setback_ft": 1000}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the three line offsets are computed from window.FIG on one metres scale and asserted
- the 1,000 ft groove sits twice as far from the pink line as the 500 ft groove
- the pink accent is only the property line ridge
- cast shadows read at every step at 432 px
- no legible text or numerals in the relief
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-03-fenceline-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `people`, accent `#FF4FA3` meaning: a line on the ground that the draft's limits are measured along). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat` (the accent pink, the property line and nothing else), `CH.soilMat`, `CH.lintMat`, `CH.chalkMat`, `CH.brickMat`, `CH.cedarMat`, `CH.galvMat`, `CH.brassMat`, `CH.steelMat`, `CH.walnutMat`, `CH.polymerMat`, `CH.foamMat`, `CH.waterMat(K, thickness)`.
- shared models you MAY use (never must): `property_pin`, `goalpost`, `sound_level_meter`, `water_cube` from the chassis's `installKit`, plus every kit model in ARSENAL.md (privacy_fence, person, crop_rows, cotton_module, lath_stake, ranch_house, yard, podium, hearing_dais, public_seating, water_tower, pickup, live_oak, mesquite).
- the recurring anonymous resident: `K.make('person', { role:'resident', seed:7 })` in a plum jacket, always from behind or far off, never a likeness of a real person.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-03/slides/slide-04.html`
- your render dir: `out/2026-12-03/work/render-04` (yours alone)
- your concepts: `out/2026-12-03/briefs/slide-04.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-02/slides/slide-03.html` (a txthree frame) or `runs/carousel/2026-12-02/slides/slide-02.html` (a relief).

## The neighbours
- frame before: ONE FIELD. Recognition. 300 feet is 100 yards, exactly one football field between the goal lines, counted from the neighbor's property line.
- frame after: THE QUIET. Lean in and listen. The cap would be 57 decibels, measured right here at the property line, and a resident called the noise a quality of life issue.

## What already ran, so do not repeat it
Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, brick piers, a cobalt plate of milled channels, a walnut weight case, a ranch gate and a board room from the podium. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country low water crossing and a limestone watershed relief. Nov 27 a violet server rack and Register pages. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
