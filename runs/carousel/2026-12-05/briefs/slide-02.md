# Slide brief, frame 2 of 9, 2026-12-05 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE SORT. Lean in. On its first descent Firefly reported the vision navigation system tracking craters, slopes and rocks to select a hazard free spot.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A block of lunar terrain lifted out and seen axonometric as a physical slab, cut into a grid of cells. Cells holding a crater, a steep slope or a rock are sunk a few centimetres into the tone's violet shade; one flat cell stays proud and takes the accent. Three DOM accent pills (labels) name crater, slope and rock with leaders that stop short of the type. Low raking key so every relief casts.
Technique planned: txthree with an OrthographicCamera at a raking three quarter view in TXT.studio(R, { tone: 'wonder' }) or a lunar world; the slab built from a seeded heightfield, TXT.roundedBox cell edges, regolith material honey lit. Or TXBENCH.relief if you prefer plan view (it takes the chassis key only).
Focal: the one proud lemon cell among the sunk hazard cells

## The copy (fixed)
- kicker: `The first descent`
- counter: `02 / 09`
- headline (verbatim): `Craters, slopes and rocks, tracked on the way down`
- dek (verbatim): `Firefly reported its vision navigation system selecting a hazard free parking spot within the landing zone.`
- labels (optional, keep any you use verbatim): ["Crater", "Slope", "Rock", "Hazard free spot"]
- claim ids (the `src` furniture): `c24`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 5 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate, to no maker's exact design: no logo, no legible text, no likeness of a real person, no real map. Every figure is Firefly's own. NEVER draw the vision system as credited with the first landing's accuracy (no accent ring of accuracy, no bullseye). NEVER label a room as the place the south pole lander is built.
LOOK V2: a real lunar sky is black, and v2 caps near black at 0.25 of any frame (0.12 deck mean). Hold any lunar sky to a thin deep cobalt band, or point the camera so the ground fills the frame. Regolith is warm honey in the key and violet in shade, never neutral grey (value_register fails grey mid tones over 0.30 of a frame).

## The figures (window.FIG, exactly)
`{}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- exactly one cell carries the accent
- craters, slopes and rocks each appear in sunk cells
- the slab casts a shadow and reads as a physical object at 432 px
- labels, if used, name crater, slope and rock only
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- the accent appears only where it means: the ground a machine has judged safe to set down on

## The spine
- chassis: `assets/js/deck/2026-12-05-southpole-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `wonder`, accent `#FFCC00` meaning: the ground a machine has judged safe to set down on). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.rigSpec`, `CH.rigOpts`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.ortho`, `CH.leader`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, materials `CH.accentMat` (the accent only), `CH.foilMat`, `CH.silverFoilMat`, `CH.cellMat`, `CH.regolithMat`, `CH.whiteMat`, `CH.aluMat`, `CH.steelMat`, `CH.paperMat`, `CH.inkMat`, `CH.panelMat`, `CH.lensMat`.
- shared models you MAY use (never must): `lunar_lander` (options legs, rovers, lensGlow), `lunar_rover`, `regolith_boulder` (options s, seed) from the chassis's `installKit`, plus every kit model in ARSENAL.md (person, machine_pad, structural_frame, desk and the rest). The chassis models are BASIC: refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-05/slides/slide-02.html`
- your render dir: `out/2026-12-05/work/render-02` (yours alone). Render with `python3 .claude/skills/carousel-engine/render.py --slides-dir <a dir holding only your slide> --out-dir out/2026-12-05/work/render-02` or `--only 2` on out/2026-12-05/slides with your own out-dir.
- your concepts: `out/2026-12-05/briefs/slide-02.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `out/2026-12-05/probe/slide-01.html` (a minimal txthree frame on this chassis) and `runs/carousel/2026-12-04/slides/slide-09.html` (a full txthree frame).

## The neighbours
- frame before: THE DESCENT. Stop. The last minutes of a Moon landing are flown by the machine itself, at sunrise, in long shadows, and Firefly's lander is bound for the south pole.
- frame after: THE FIRST LANDING. Proof. The first Blue Ghost touched down in Mare Crisium carrying 10 NASA instruments, within its 100 meter landing target. Never credit the target to the vision system.

## What already ran, so do not repeat it
Dec 4 a dusk transmission line, a strip chart recorder, a hundred window facade, a chiller in a studio. Dec 3 a Lubbock back fence, survey flagging, a water cube. Dec 2 concrete levy pillars in Brazos pasture, a red loam relief, a board room. Nov 30 a skin patch in tweezers. Judges lately charged: type seated on visible washes that read as plates, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, primitive models left as primitives, and the accent carrying two meanings.
