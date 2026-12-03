# Slide brief, frame 8 of 9, 2026-12-03 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE CALENDAR. Time as a length. December 10th the moratorium hearing, January 26th the zoning rules, and two things with no date at all.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A TXBENCH plan relief of a satin steel rule on walnut with one etched tick per day for FIG.rule_days days from December 1st. Brass pins at day 0, FIG.days_to_hearing and FIG.days_to_zoning. A frosted bar lying loose and skewed, unseated, for the moratorium whose start is unclear, and an empty drilled pin hole for the fee's undated second reading.
Technique planned: TXBENCH.relief over TXLOOK.sky2d, TXLOOK.reliefLight(), plan only. Walnut, stainless, brass, frosted acrylic, four materials, heights in mm in the code comment. Dates live in DOM type pills only.
Focal: the two raised pins at December 10th and January 26th.

## The copy (fixed)
- kicker: `Lubbock City Council calendar`
- counter: `08 / 09`
- headline (verbatim): `The moratorium has a public hearing December 10th`
- dek (verbatim): `The zoning rules return January 26th, 2027. The fee's second reading has no date. When the 90 day moratorium would take effect is still unclear.`
- labels (optional, keep any you use verbatim): ["December 1st", "December 10th", "January 26th, 2027", "second reading, no date"]
- claim ids (the `src` furniture): `c1 c3 c23 c24`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 6 only. Do not add it here. Every other sentence stays word for word. The draft and the fee are NOT adopted, so never change a "would" into a statement of law.

## The figures (window.FIG, exactly)
`{"rule_days": 62, "days_to_hearing": 9, "days_to_zoning": 56, "moratorium_days": 90}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- tick count equals FIG.rule_days and pin positions are computed from FIG.days_to_hearing and FIG.days_to_zoning
- no numeral etched in the relief, dates only in DOM type
- the loose bar is visibly unseated and the empty hole visibly empty
- no pink accent on this frame
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-03-fenceline-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `people`, accent `#FF4FA3` meaning: a line on the ground that the draft's limits are measured along). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat` (the accent pink, the property line and nothing else), `CH.soilMat`, `CH.lintMat`, `CH.chalkMat`, `CH.brickMat`, `CH.cedarMat`, `CH.galvMat`, `CH.brassMat`, `CH.steelMat`, `CH.walnutMat`, `CH.polymerMat`, `CH.foamMat`, `CH.waterMat(K, thickness)`.
- shared models you MAY use (never must): `property_pin`, `goalpost`, `sound_level_meter`, `water_cube` from the chassis's `installKit`, plus every kit model in ARSENAL.md (privacy_fence, person, crop_rows, cotton_module, lath_stake, ranch_house, yard, podium, hearing_dais, public_seating, water_tower, pickup, live_oak, mesquite).
- the recurring anonymous resident: `K.make('person', { role:'resident', seed:7 })` in a plum jacket, always from behind or far off, never a likeness of a real person.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-03/slides/slide-08.html`
- your render dir: `out/2026-12-03/work/render-08` (yours alone)
- your concepts: `out/2026-12-03/briefs/slide-08.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-02/slides/slide-03.html` (a txthree frame) or `runs/carousel/2026-12-02/slides/slide-02.html` (a relief).

## The neighbours
- frame before: THE FEE. A share held back. The fee would be priced on 20 percent of estimated use, $2,264 a month at the threshold by the staff estimate, and the city keeps it with no permit.
- frame after: THE WAY IN. Still open. Nothing is adopted, and the neighbors have two dates.

## What already ran, so do not repeat it
Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, brick piers, a cobalt plate of milled channels, a walnut weight case, a ranch gate and a board room from the podium. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country low water crossing and a limestone watershed relief. Nov 27 a violet server rack and Register pages. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
