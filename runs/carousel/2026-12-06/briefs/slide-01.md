# Slide brief, frame 1 of 9, 2026-12-06 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE BOX. Stop. Foxconn in Houston will build the first DSX POD containers, AI factories that arrive finished.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): The kit shipping_container, factory new teal (#1F5E6E), high cube, doors open, filling at least half the frame from a low three quarter (about 1.2 m camera height, 28 to 35 mm) in the explainer studio sweep. Inside, server racks glow with their LEDs, and the cable looms and coolant piping dressed along the rack fronts are the accent gold, the only gold in the frame. A worker in a vest stands at the door sill for scale. Contact shadow and light grime where the container's corner castings meet the floor.
Technique planned: txthree, TXT.studio(R, { tone: 'explainer' }), K.make('shipping_container', { color: 0x1F5E6E, highCube: true, doorsOpen: true, rust: 0, seed: 96 }), K.make('server_rack', { leds: true }) inside, K.make('person', { role: 'worker', vest: true }), TXT.contact, TXT.weather.
Focal: the open doors and the gold finished cabling inside

## The copy (fixed)
- kicker: `Made in Houston`
- counter: `01 / 09`
- headline (verbatim): `Foxconn in Houston will build the first DSX POD containers`
- dek (verbatim): `NVIDIA said on December 1st that Foxconn will make them to its DSX POD design for modular AI factories. They will reach customers integrated and tested.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c1 c11 c2`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 5 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate, to no maker's exact design: no NVIDIA, Foxconn, Wistron or TECO logo, no legible text, no likeness of a real person, no real map. Every figure is a company's own. NEVER assert the Houston plant's size or headcount, a count of racks inside a container, a power rating or the Houston container's dimensions. The kit's container is a 40 ft ISO box: never label or type its size (only frame 7 speaks of the 40 foot concept).
LOOK V2: vivid colour, never black; studio sweeps for objects, round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register.

## The figures (window.FIG, exactly)
`{}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the container owns at least half the frame at 432 px and reads as a shipping container in one second
- the gold accent sits only on the finished cabling or piping inside the container
- a person stands at the container for scale with feet in contact with the floor
- no rack count is asserted: racks recede into the box, none is labelled or counted in type
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- the accent appears only where it means: work Foxconn says is finished on the container before it ships

## The spine
- chassis: `assets/js/deck/2026-12-06-houstonbox-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `explainer`, accent `#F7B83C` meaning: work Foxconn says is finished on the container before it ships). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.project`, `CH.aim`, `CH.put`, `CH.pin`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rigSpec`, `CH.rigOpts`, `CH.svg`, `CH.rectOf`, materials `CH.accentMat` (the accent only), `CH.tealMat`, `CH.galvMat`, `CH.concreteMat`, `CH.epoxyMat`, `CH.copperMat`, `CH.waterMat`, `CH.inkMat`. Read the chassis file for exact signatures.
- shared models: none from the chassis; every model is a kit model in ARSENAL.md (shipping_container, server_rack, server_row, person, crowd, warehouse, padmount_transformer, structural_frame, machine_pad, semi_truck, pickup, live_oak, chain_link_fence). Refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits. Type must sit in a different place from your neighbours' frames where you can (the deck needs type in at least four distinct places).
- file: `out/2026-12-06/slides/slide-01.html`
- your render dir: `out/2026-12-06/work/render-01` (yours alone). Render with `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-12-06/work/src-01 --out-dir out/2026-12-06/work/render-01` after copying only your slide into `out/2026-12-06/work/src-01/`, or `--only 1` on `out/2026-12-06/slides` with your own out-dir. Keep every scratch file inside `out/2026-12-06/`.
- your concepts: `out/2026-12-06/briefs/slide-01.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-05/slides/slide-06.html` (a full txthree studio frame on a bespoke chassis, swap its chassis script for this deck's) and `runs/carousel/2026-12-05/slides/slide-02.html`.

## The neighbours
- frame before: (none, this is the cover)
- frame after: CUT OPEN. Lean in. It will arrive with Vera Rubin gear already integrated and tested, a machine room rather than a crate.

## What already ran, so do not repeat it
Dec 5 a lunar lander over a sunrise plain, an axonometric regolith slab, a sundial of day shadows, a cleanroom footpad. Dec 4 a 345 kV tower footing, a strip chart recorder, a hundred window facade. Dec 3 survey stakes in cotton stubble, a council chamber. Dec 2 concrete levy pillars in a Brazos pasture, a red loam relief. The week's judges charged on every deck: the largest object left unmodelled (a slab, a bare wall, clean clay), no contact or grime where things meet the ground, primitives where a kit model belongs, type fighting the art, objects in a void with no sky, dead empty regions, kit people reading as mannequins up close.
