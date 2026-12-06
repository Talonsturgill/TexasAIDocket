# Slide brief, frame 3 of 9, 2026-12-06 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE HEART. Density. One Vera Rubin NVL72 rack holds 72 Rubin GPUs and 36 Vera CPUs, and NVIDIA publishes no count of racks per container.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A material relief in plan of one rack's compute laid out on an anodised board: exactly FIG.rack_gpus GPU packages and FIG.rack_cpus CPU packages standing proud on copper cold plates with coolant channels cut between them, every package casting its own shadow under the chassis key. GPUs and CPUs differ clearly in size and material. NOT the accent: these are chips, not factory finishing work.
Technique planned: TXBENCH.relief (plan view, the chassis key), or txthree with an OrthographicCamera if you want a raked view. Height field from code: packages a few mm proud, channels cut, at least two materials (silicon/nickel lids, copper, anodised board).
Focal: the field of counted packages

## The copy (fixed)
- kicker: `One rack, counted`
- counter: `03 / 09`
- headline (verbatim): `72 Rubin GPUs and 36 Vera CPUs in one rack`
- dek (verbatim): `That is NVIDIA's count for one Vera Rubin NVL72 rack. No NVIDIA page in the record gives a count of racks per container, so the box's total is unknown.`
- labels (optional, keep any you use verbatim): ["72 Rubin GPUs", "36 Vera CPUs"]
- claim ids (the `src` furniture): `c17`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 5 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate, to no maker's exact design: no NVIDIA, Foxconn, Wistron or TECO logo, no legible text, no likeness of a real person, no real map. Every figure is a company's own. NEVER assert the Houston plant's size or headcount, a count of racks inside a container, a power rating or the Houston container's dimensions. The kit's container is a 40 ft ISO box: never label or type its size (only frame 7 speaks of the 40 foot concept).
LOOK V2: vivid colour, never black; studio sweeps for objects, round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register.

## The figures (window.FIG, exactly)
`{"rack_gpus": 72, "rack_cpus": 36}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- exactly FIG.rack_gpus GPU packages and FIG.rack_cpus CPU packages, counted in code with a check that throws
- the two package kinds are distinguishable at full size by size and material
- the relief shows real height, cast shadows and at least two materials
- no gold accent anywhere in the frame
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- the accent appears only where it means: work Foxconn says is finished on the container before it ships

## The spine
- chassis: `assets/js/deck/2026-12-06-houstonbox-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `explainer`, accent `#F7B83C` meaning: work Foxconn says is finished on the container before it ships). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.project`, `CH.aim`, `CH.put`, `CH.pin`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rigSpec`, `CH.rigOpts`, `CH.svg`, `CH.rectOf`, materials `CH.accentMat` (the accent only), `CH.tealMat`, `CH.galvMat`, `CH.concreteMat`, `CH.epoxyMat`, `CH.copperMat`, `CH.waterMat`, `CH.inkMat`. Read the chassis file for exact signatures.
- shared models: none from the chassis; every model is a kit model in ARSENAL.md (shipping_container, server_rack, server_row, person, crowd, warehouse, padmount_transformer, structural_frame, machine_pad, semi_truck, pickup, live_oak, chain_link_fence). Refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits. Type must sit in a different place from your neighbours' frames where you can (the deck needs type in at least four distinct places).
- file: `out/2026-12-06/slides/slide-03.html`
- your render dir: `out/2026-12-06/work/render-03` (yours alone). Render with `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-12-06/work/src-03 --out-dir out/2026-12-06/work/render-03` after copying only your slide into `out/2026-12-06/work/src-03/`, or `--only 3` on `out/2026-12-06/slides` with your own out-dir. Keep every scratch file inside `out/2026-12-06/`.
- your concepts: `out/2026-12-06/briefs/slide-03.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-05/slides/slide-06.html` (a full txthree studio frame on a bespoke chassis, swap its chassis script for this deck's) and `runs/carousel/2026-12-05/slides/slide-02.html`.

## The neighbours
- frame before: CUT OPEN. Lean in. It will arrive with Vera Rubin gear already integrated and tested, a machine room rather than a crate.
- frame after: HOUSTON FINISHES IT. Hands. Partners finish the rack to rack cabling, wiring, piping and checks before it ships, and NVIDIA named Foxconn in Houston in April 2025.

## What already ran, so do not repeat it
Dec 5 a lunar lander over a sunrise plain, an axonometric regolith slab, a sundial of day shadows, a cleanroom footpad. Dec 4 a 345 kV tower footing, a strip chart recorder, a hundred window facade. Dec 3 survey stakes in cotton stubble, a council chamber. Dec 2 concrete levy pillars in a Brazos pasture, a red loam relief. The week's judges charged on every deck: the largest object left unmodelled (a slab, a bare wall, clean clay), no contact or grime where things meet the ground, primitives where a kit model belongs, type fighting the art, objects in a void with no sky, dead empty regions, kit people reading as mannequins up close.
