# Slide brief, frame 6 of 9, 2026-12-03 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
ONE DAY OF WATER. Size. The fee would reach a development projected to use at least 100,000 gallons of city water a day, and here is that one day beside a house.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): One cube of clear water, side water_cube_side_m, standing on a caliche lot beside a brick ranch house at the end of a Lubbock street. The resident at its foot for scale. It refracts the house edge and sky, a bright line on its top face, a caustic pool on the ground. A plain pedestal water tower with no name far behind. The property line at the lot's fence may carry the pink pin.
Technique planned: txthree outdoor v2people, 35 mm at eye height, three quarter on the cube's corner, key through the water. water_cube (chassis model) with side from window.FIG, ranch_house, person, water_tower (no name, no star), TXT.contact.
Focal: the cube of water beside the house.

## The copy (fixed)
- kicker: `A separate fee, advanced 7 to 0`
- counter: `06 / 09`
- headline (verbatim): `The fee would start at 100,000 gallons a day`
- dek (verbatim): `It would reach new industrial and manufacturing developments projected to use at least that much city water. The cube is one day of it, drawn to illustrate. The zoning draft would require cooling that avoids continuously drawing city water.`
- labels (optional, keep any you use verbatim): ["100,000 gallons", "one day"]
- claim ids (the `src` furniture): `c17 c8`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. This frame carries the deck's one "drawn to illustrate", in its dek. Every other sentence stays word for word. The draft and the fee are NOT adopted, so never change a "would" into a statement of law.

## The figures (window.FIG, exactly)
`{"water_cube_side_m": 7.23, "water_threshold_m3": 378.54, "water_threshold_gpd": 100000}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the cube's side equals FIG.water_cube_side_m, computed in code, and its volume FIG.water_threshold_m3 is asserted within 1 percent
- the water reads as clear water at 432 px, not a glass box or a blue block
- the house and the person make the scale obvious
- the dek labels the cube as drawn to illustrate
- no logo or name on the tower
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-03-fenceline-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `people`, accent `#FF4FA3` meaning: a line on the ground that the draft's limits are measured along). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat` (the accent pink, the property line and nothing else), `CH.soilMat`, `CH.lintMat`, `CH.chalkMat`, `CH.brickMat`, `CH.cedarMat`, `CH.galvMat`, `CH.brassMat`, `CH.steelMat`, `CH.walnutMat`, `CH.polymerMat`, `CH.foamMat`, `CH.waterMat(K, thickness)`.
- shared models you MAY use (never must): `property_pin`, `goalpost`, `sound_level_meter`, `water_cube` from the chassis's `installKit`, plus every kit model in ARSENAL.md (privacy_fence, person, crop_rows, cotton_module, lath_stake, ranch_house, yard, podium, hearing_dais, public_seating, water_tower, pickup, live_oak, mesquite).
- the recurring anonymous resident: `K.make('person', { role:'resident', seed:7 })` in a plum jacket, always from behind or far off, never a likeness of a real person.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-03/slides/slide-06.html`
- your render dir: `out/2026-12-03/work/render-06` (yours alone)
- your concepts: `out/2026-12-03/briefs/slide-06.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-02/slides/slide-03.html` (a txthree frame) or `runs/carousel/2026-12-02/slides/slide-02.html` (a relief).

## The neighbours
- frame before: THE QUIET. Lean in and listen. The cap would be 57 decibels, measured right here at the property line, and a resident called the noise a quality of life issue.
- frame after: THE FEE. A share held back. The fee would be priced on 20 percent of estimated use, $2,264 a month at the threshold by the staff estimate, and the city keeps it with no permit.

## What already ran, so do not repeat it
Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, brick piers, a cobalt plate of milled channels, a walnut weight case, a ranch gate and a board room from the podium. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country low water crossing and a limestone watershed relief. Nov 27 a violet server rack and Register pages. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
