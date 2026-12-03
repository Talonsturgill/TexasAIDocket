# Slide brief, frame 3 of 9, 2026-12-03 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
ONE FIELD. Recognition. 300 feet is 100 yards, exactly one football field between the goal lines, counted from the neighbor's property line.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): From above and behind the brick ranch house roof, chalk yard lines draped across harvested cotton rows (or a mown strip cut through the stubble if the drape moires) for exactly one field, goal line to goal line = building_setback_m. A goalpost (chassis model) stands on each goal line. The near goal line lies on the pink property line at the back fence. The resident small at the back gate for scale. Past the far goalpost only empty field.
Technique planned: txthree outdoor v2people, a higher afternoon sun, 50 mm from about 14 m up and behind the roof, looking down the field's length. Kit: ranch_house (brick), privacy_fence, yard, crop_rows, goalpost (chassis) x2, person, lath_stake, property_pin.
Focal: the field running away from the house to the far goalpost.

## The copy (fixed)
- kicker: `Lubbock zoning draft`
- counter: `03 / 09`
- headline (verbatim): `300 feet back, one football field`
- dek (verbatim): `The draft would set buildings 300 feet back where a site borders property outside the light and general industrial districts. That is 100 yards, goal line to goal line. Large data centers inside those districts would need project by project approval.`
- labels (optional, keep any you use verbatim): ["300 feet", "100 yards"]
- claim ids (the `src` furniture): `c6 c26`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 6 only. Do not add it here. Every other sentence stays word for word. The draft and the fee are NOT adopted, so never change a "would" into a statement of law.

## The figures (window.FIG, exactly)
`{"building_setback_m": 91, "building_setback_yd": 100, "building_setback_ft": 300}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- goal line to goal line equals building_setback_m, computed in code from window.FIG
- yard lines every 5 yards counted from building_setback_yd in code
- both goalposts read at 432 px
- the near goal line is the pink property line
- no stadium, lights, numerals, team colours or logos
- reads as football in one second at 432 px
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-03-fenceline-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `people`, accent `#FF4FA3` meaning: a line on the ground that the draft's limits are measured along). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat` (the accent pink, the property line and nothing else), `CH.soilMat`, `CH.lintMat`, `CH.chalkMat`, `CH.brickMat`, `CH.cedarMat`, `CH.galvMat`, `CH.brassMat`, `CH.steelMat`, `CH.walnutMat`, `CH.polymerMat`, `CH.foamMat`, `CH.waterMat(K, thickness)`.
- shared models you MAY use (never must): `property_pin`, `goalpost`, `sound_level_meter`, `water_cube` from the chassis's `installKit`, plus every kit model in ARSENAL.md (privacy_fence, person, crop_rows, cotton_module, lath_stake, ranch_house, yard, podium, hearing_dais, public_seating, water_tower, pickup, live_oak, mesquite).
- the recurring anonymous resident: `K.make('person', { role:'resident', seed:7 })` in a plum jacket, always from behind or far off, never a likeness of a real person.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-03/slides/slide-03.html`
- your render dir: `out/2026-12-03/work/render-03` (yours alone)
- your concepts: `out/2026-12-03/briefs/slide-03.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-02/slides/slide-03.html` (a txthree frame) or `runs/carousel/2026-12-02/slides/slide-02.html` (a relief).

## The neighbours
- frame before: THE ROOM. Neighbors got up and asked for something specific: wider setbacks and quiet, and who pays if a facility closes.
- frame after: THE PLAT. Calm precision. On-site generation would sit 500 feet back, 1.7 times the building setback, and the postponed motion carried 1,000 feet, twice the draft's.

## What already ran, so do not repeat it
Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, brick piers, a cobalt plate of milled channels, a walnut weight case, a ranch gate and a board room from the podium. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country low water crossing and a limestone watershed relief. Nov 27 a violet server rack and Register pages. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
