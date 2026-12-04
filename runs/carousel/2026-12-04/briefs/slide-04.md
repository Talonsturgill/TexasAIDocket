# Slide brief, frame 4 of 9, 2026-12-04 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
WHY THEY FAILED. Precision. 68% of deficiencies were full or partial load loss, 24% slow recovery, and some failed for both, so the two are separate and never add.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A material relief, plan view: two separate machined channels in a caliche plate, each its own scale of 100 ticks, set apart by a raised wall so nobody reads them as one sum. The left channel fills to load_loss_pct in rust anodised aluminium, the right to slow_recovery_pct in dusty blue anodised aluminium. A third shallow notch links them under the wall (some failed for more than one reason). No accent on this frame.
Technique planned: TXBENCH.relief on TXLOOK.sky2d with TXLOOK.reliefLight() and the chassis key, saturated tone albedos, measured relief heights. The fills are computed from window.FIG.
Focal: the two filled channels side by side.

## The copy (fixed)
- kicker: `Why loads failed`
- counter: `04 / 09`
- headline (verbatim): `Most deficiencies came from load loss`
- dek (verbatim): `ERCOT puts 68% of deficiencies on full or partial load loss. It puts 24% on slow recovery, and some loads may have failed for more than one reason.`
- labels (optional, keep any you use verbatim): ["68% load loss", "24% slow recovery"]
- claim ids (the `src` furniture): `c6 c7 c8`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 2 only. Every other sentence stays word for word. The test ran on each project's computer MODEL: never draw or imply a blackout, an outage, smoke, sparks or a real data center that went dark. No real site, company or county.

## The figures (window.FIG, exactly)
`{"load_loss_pct": 68, "slow_recovery_pct": 24}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- each channel's fill length equals its figure out of 100 on its own scale, computed in code
- the two channels are visibly separate scales, never one bar
- no accent colour appears on this frame
- no numerals are drawn in the art; any labels are DOM pills
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-04-hundredwindows-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `watch`, accent `#E0956A` meaning: a load whose model stayed on through the dip). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.lineMat`/`CH.litMat` (the accent, a load that stayed on through the dip, and nothing else), `CH.calicheMat`, `CH.galvMat`, `CH.glassMat`, `CH.aluMat`, `CH.enamelMat`, `CH.paperMat`, `CH.inkMat`, `CH.steelMat`, `CH.panelMat`.
- shared models you MAY use (never must): `window_wall` (options cols, rows, lit: array of bay indices) and `strip_chart_recorder` from the chassis's `installKit`, plus every kit model in ARSENAL.md (transmission_tower, power_line, h_frame, substation, power_transformer, data_center, checkpoint_gate, caliche_road, chiller, structural_frame, person, desk, document_stack, mesquite).
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-04/slides/slide-04.html`
- your render dir: `out/2026-12-04/work/render-04` (yours alone)
- your concepts: `out/2026-12-04/briefs/slide-04.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-03/slides/slide-01.html` (a txthree frame) or `runs/carousel/2026-12-03/slides/slide-04.html` (a relief).

## The neighbours
- frame before: THE HUNDRED WINDOWS. Recognition. By ERCOT's preliminary count 31 of every 100 tested loads rode through, 69 didn't.
- frame after: NOT ALL TESTED. Honesty. Loads that missed preliminary requirements may not have been tested at all; the 31% counts only tested loads.

## What already ran, so do not repeat it
Dec 3 a Lubbock back fence, survey flagging, a football field in cotton, a sound meter, a water cube. Dec 2 concrete levy pillars in Brazos pasture, a red loam county relief, a board room. Nov 30 a skin patch in tweezers. Nov 29 a Hill Country flood crossing and a limestone relief. Nov 27 a violet server rack and Register pages. Nov 13 pads, cable reels, battery packs and a trench. Judges lately charged: type seated on visible washes that read as plates, a relief that reads as a tray or a chart plate, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, and the accent carrying two meanings.
