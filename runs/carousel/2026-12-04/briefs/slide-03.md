# Slide brief, frame 3 of 9, 2026-12-04 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE HUNDRED WINDOWS. Recognition. By ERCOT's preliminary count 31 of every 100 tested loads rode through, 69 didn't.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): One data hall facade as a 10 by 10 wall of window bays (chassis model window_wall). 31 bays lit in the accent, chosen by a seeded shuffle so they scatter and never cluster into a bar; 69 bays in violet glass reflecting the dusk, never near black. A worker (K.make('person',{role:'worker'})) at the foot for scale. A raked near-orthographic view so the grid stays countable at 432 px.
Technique planned: txthree outdoor TXT.sky(R,'v2watch'), OrthographicCamera or 85 mm from distance, raked about 12 degrees. Compute lit indices from window.FIG.pass_per_100 and assert lit.length + dark == 100 == pass_per_100 + fail_per_100 in code. Kit: window_wall (chassis), person, TXT.ground concrete apron, TXT.contact.
Focal: the wall of windows with 31 gold bays.

## The copy (fixed)
- kicker: `Preliminary results`
- counter: `03 / 09`
- headline (verbatim): `31% of tested large computational loads rode through`
- dek (verbatim): `ERCOT's chart shows 69% fail. Each window here stands for one tested load in a hundred, and 31 stay lit.`
- labels (optional, keep any you use verbatim): ["31% pass", "69% fail"]
- claim ids (the `src` furniture): `c4 c5`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 2 only. Every other sentence stays word for word. The test ran on each project's computer MODEL: never draw or imply a blackout, an outage, smoke, sparks or a real data center that went dark. No real site, company or county.

## The figures (window.FIG, exactly)
`{"pass_per_100": 31, "fail_per_100": 69, "pass_pct": 31, "fail_pct_chart": 69}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- exactly pass_per_100 bays are lit, computed in code from window.FIG
- the lit bays are scattered, no row or column holds more than 6 lit bays
- the dark bays read as violet glass, not black, at 432 px
- a person at the foot gives the facade its scale
- reads as a building in one second at 432 px
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-04-hundredwindows-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `watch`, accent `#E0956A` meaning: a load whose model stayed on through the dip). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat`/`CH.litMat` (the accent, a load that stayed on through the dip, and nothing else), `CH.calicheMat`, `CH.galvMat`, `CH.glassMat`, `CH.aluMat`, `CH.enamelMat`, `CH.paperMat`, `CH.inkMat`, `CH.steelMat`, `CH.panelMat`.
- shared models you MAY use (never must): `window_wall` (options cols, rows, lit: array of bay indices) and `strip_chart_recorder` from the chassis's `installKit`, plus every kit model in ARSENAL.md (transmission_tower, power_line, h_frame, substation, power_transformer, data_center, checkpoint_gate, caliche_road, chiller, structural_frame, person, desk, document_stack, mesquite).
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-04/slides/slide-03.html`
- your render dir: `out/2026-12-04/work/render-03` (yours alone)
- your concepts: `out/2026-12-04/briefs/slide-03.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-03/slides/slide-01.html` (a txthree frame) or `runs/carousel/2026-12-03/slides/slide-04.html` (a relief).

## The neighbours
- frame before: THE TEST. Lean in. The tests ran on each project's computer model, from September to November. One trace holds through the dip, one falls.
- frame after: WHY THEY FAILED. Precision. 68% of deficiencies were full or partial load loss, 24% slow recovery, and some failed for both, so the two are separate and never add.

## What already ran, so do not repeat it
Dec 3 a Lubbock back fence, survey flagging, a football field in cotton, a sound meter, a water cube. Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, a board room. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country flood crossing and a limestone relief. Nov 27 a violet server rack and Register pages. Nov 13 pads, cable reels, battery packs and a trench. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
