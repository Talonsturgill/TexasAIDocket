# Slide brief, frame 1 of 9, 2026-12-03 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE FENCE. Stop. This is somebody's back yard on Lubbock's edge, and the empty field past the fence is where the postponed rules would land.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A silvered cedar privacy fence on the city's edge seen over the shoulder of one anonymous resident (plum jacket, from behind, hands on the fence top, the person kit model), filling the lower left third. Past the fence a harvested cotton field of defoliated stubble on red brown South Plains soil, two or three wrapped round modules far off. A row of lath stakes with flagging pink ribbon stands building_setback_m metres out, placed in code. A pink capped property_pin at the fence foot is the nearest thing to camera. Nothing built anywhere.
Technique planned: txthree outdoor, TXT.sky(R,'v2people'), late afternoon key low from the left (your own azimuth), 35 mm at 1.55 m, long stake shadows raking toward camera. Kit: privacy_fence, person, crop_rows (cotton), cotton_module, lath_stake, property_pin (chassis), TXT.contact on everything standing.
Focal: the pink stake row against the empty field.

## The copy (fixed)
- kicker: `Lubbock City Council`
- counter: `01 / 09`
- headline (verbatim): `Lubbock's mayor wants rules before a data center comes`
- dek (verbatim): `The council voted 6 to 1 on December 1st to postpone its large data center zoning rules to January 26th, 2027. The mayor says data centers can already locate in some districts.`
- labels (optional, keep any you use verbatim): ["6 to 1 to postpone"]
- claim ids (the `src` furniture): `c1 c13 c14`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 6 only. Do not add it here. Every other sentence stays word for word. The draft and the fee are NOT adopted, so never change a "would" into a statement of law.

## The figures (window.FIG, exactly)
`{"building_setback_m": 91, "vote_for": 6, "vote_against": 1}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the resident is seen only from behind, no face
- the stake row stands at building_setback_m from the fence, computed in code from window.FIG
- the pink accent appears only on the stake flagging and the property pin
- no building, machine or logo beyond the fence
- every standing thing casts a contact shadow
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-03-fenceline-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `people`, accent `#FF4FA3` meaning: a line on the ground that the draft's limits are measured along). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat` (the accent pink, the property line and nothing else), `CH.soilMat`, `CH.lintMat`, `CH.chalkMat`, `CH.brickMat`, `CH.cedarMat`, `CH.galvMat`, `CH.brassMat`, `CH.steelMat`, `CH.walnutMat`, `CH.polymerMat`, `CH.foamMat`, `CH.waterMat(K, thickness)`.
- shared models you MAY use (never must): `property_pin`, `goalpost`, `sound_level_meter`, `water_cube` from the chassis's `installKit`, plus every kit model in ARSENAL.md (privacy_fence, person, crop_rows, cotton_module, lath_stake, ranch_house, yard, podium, hearing_dais, public_seating, water_tower, pickup, live_oak, mesquite).
- the recurring anonymous resident: `K.make('person', { role:'resident', seed:7 })` in a plum jacket, always from behind or far off, never a likeness of a real person.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-03/slides/slide-01.html`
- your render dir: `out/2026-12-03/work/render-01` (yours alone)
- your concepts: `out/2026-12-03/briefs/slide-01.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-02/slides/slide-03.html` (a txthree frame) or `runs/carousel/2026-12-02/slides/slide-02.html` (a relief).

## The neighbours
- frame before: (none, this is the cover)
- frame after: THE ROOM. Neighbors got up and asked for something specific: wider setbacks and quiet, and who pays if a facility closes.

## What already ran, so do not repeat it
Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, brick piers, a cobalt plate of milled channels, a walnut weight case, a ranch gate and a board room from the podium. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country low water crossing and a limestone watershed relief. Nov 27 a violet server rack and Register pages. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
