# Slide brief, frame 2 of 9, 2026-11-29 (BESPOKE, LOOK V2, tone WIN)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md`, `.claude/agents/carousel-slide-artist.md`, the LOOK V2 section of `CLAUDE.md` and `knowledge/carousel/ARSENAL.md` first. The deck plan is `out/2026-11-29/storyboard.md` (your dossier is its slide 2 yaml block, which carries your acceptance list; the CRAFT PLAN row is your starting concept). Claims are `out/2026-11-29/claims.json`.

## The story in one line
UT Austin announced on November 17th, 2026 that Horizon, the Texas Advanced Computing Center's new NSF supercomputer, has opened to early users: a first phase of 4,000 GPUs in a new 20 megawatt liquid cooled data center in Round Rock, No. 24 on the November 2026 TOP500 by the university's account, 132 petaflops measured, 180 projected once CPUs arrive in early 2027. UT Austin's research chief named tracing a Hill Country flash flood and stress testing the grid before the next winter storm as its work. The release names no first projects, no count of early users, no route to apply and no owner of the building. The deck's argument is THE MACHINE AND THE CREEK: from what Horizon is for, up the road to the building, through its measured figures in physical counts, to what is still unnamed. RULES: never "fastest in the world"; 10 times Frontera is a design claim; the flood and grid work is a plan, never a result. No company logo, no NVIDIA or Dell product likeness, no real TACC or data center building likeness, no legible text in any art, no likeness of a real person.

## The beat
PHASE ONE. Know: early users get 4,000 GPUs, and TACC holds nearly 5,500 in all. c2 c7.
Planned picture (a strong starting concept, not a cage; pitch three and you may beat it): an illustrative Hill Country watershed in plan as a warm limestone relief, stepped ledge contours and a branching comal creek network, the whole basin cut by fine grout into exactly 4,000 tiles grouped by deeper grout into 40 blocks, the tiles along the main flood path one step proud and lit lime.
Build route: TXBENCH relief in plan under the chassis key with TXLOOK.reliefLight and TXLOOK.sky2d margins. An illustrative watershed height field (fbm plus terraced ledge contours, a dendritic creek network), cut by grout into FIG.gpus_phase1 tiles grouped by deeper grout into FIG.tile_blocks blocks. Flood path tiles proud and lime.
Camera and largest object: WIDE. TXBENCH relief of a tiled limestone basin, grout at measured depth, comal creeks, lime raised path, the chassis key and real casts
Data in art: tile count: the basin is cut into exactly FIG.gpus_phase1 tiles grouped into FIG.tile_blocks blocks of FIG.tile_block, counted in code and asserted
Planned type seat: see the dossier's composition bands. Put the type where YOUR picture leaves quiet.

## The copy (fixed)
- kicker: `Phase one`
- counter: `02 / 09`
- headline (verbatim): `4,000 GPUs, one tile each`
- dek (verbatim, except the one exception below): `Early users get first access to Horizon's first phase of 4,000 GPUs. With Horizon added, the Texas Advanced Computing Center holds nearly 5,500 GPUs.`
- labels: ["One tile, one GPU"]
- claim ids (the `src` furniture): `c2 c7`

**The one exception.** A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only that sentence, add no number, date, name or claim. "Drawn to illustrate" is printed on frame 4 ONLY. Every other sentence stays word for word. House rules on any word you set: no em or en dashes, no colons or semicolons, no first person, can't never cannot, no sentence opening with And or But, straight quotes, banned words gap, gaps, matters, pattern, patterns.

## The figures (window.FIG, exactly)
`{"gpus_phase1": 4000, "tile_block": 100, "tile_blocks": 40, "tacc_gpus": 5500}`
Every count or length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (from the dossier)
- the tiled basin relief owns at least 60 percent of the frame area at 432 px
- the tile counter in code equals FIG.gpus_phase1 and the block counter equals FIG.tile_blocks
- at 432 px the lit flood path reads as one path from the ridges to the outlet
- the relief report shows at least two materials, a real height range and cast shadows
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-11-29-horizon-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `win`, accent lime `#a3e635` meaning A FIGURE MEASURED OR PRINTED FOR HORIZON ITSELF, or the route of the work it is named for, and nothing else). Load it after `txdeck.js` and `txlook.js`, exactly as `out/2026-11-29/tmp/probe/slides/slide-01.html` loads it (copy that file's head and boot shape, never its picture; its render `out/2026-11-29/tmp/probe/render/slide-01.png` proves the chassis models). Use `CH.develop(await TXT.snapshot(R, {}), gl)`, then seat type with `CH.seat`, footer with `TXLOOK.footWash`, and `TXDECK.finish(cx)` last.
- accent on this frame: YES, #a3e635, only on the measured or named thing the dossier gives
- MATERIAL CODE: comal water and coolant are one blue (`CH.COMAL` #2A7A9E, lit surface `CH.COMAL_LIT` #8FE0F0, `CH.coolantMat(K, lit)`). Clear glass (`CH.glassMat(K)`) is a claim or a projection. Limestone (`CH.limestoneMat(K, wet)`) is Texas ground. Copper `CH.copperMat(K)`. Lime `CH.limeMat(K)`.
- WIN tone: cerulean sky, butter key, teal fill, shadows lean teal and navy (#0f4d4a), never black. No dark room, no black type band. Grey mid tones fail value_register, so surfaces take saturated colour.
- chassis models: `low_water_crossing` (culverts, width, length), `depth_gauge` (height, bands), `monument_sign` (width, height, blank panel). Helpers `CH.studioOpts`, `CH.roomOpts`, `CH.rigSpec`, `CH.rigOpts`, `CH.ortho`, `CH.pin`, `CH.project`, `CH.aim`, `CH.canvasTex`, `CH.rng`, `CH.seat`. Plus every kit model in ARSENAL. The chassis models are BASIC geometry; REFINE them inside your own frame but never edit the chassis file. Anything else you build in your own frame at true size in metres, never as a bare primitive.
- a TXBENCH relief file shape to copy (never its picture): `runs/carousel/2026-11-27/slides/slide-04.html` (CH.bootFlat, TXBENCH.relief under the chassis key).
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours.
- file: `out/2026-11-29/slides/slide-02.html`
- your render dir: `out/2026-11-29/work/render-02` (yours alone): `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-11-29/slides --out-dir out/2026-11-29/work/render-02 --only 2 --timeout 300000`
- your concepts: `out/2026-11-29/briefs/slide-02.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. All scratch stays inside `out/2026-11-29/`; never write under any .claude directory.

## The neighbours
- frame before: THE CREEK. Know: Horizon opened to early users, and UT Austin's research chief named tracing a Hill Country flash flood as its work. c1 c12.
- frame after: THE SECOND JOB. Know: stress testing the grid before the next winter storm, and biological data. c13 c14.

## What already ran, so do not repeat it
November 27th drew a violet rack, paper reams, a Register page, a data hall and a desk (watch). November 26th drew a turboshaft on a stand, a recorder foil, a blisk and a hangar door (explainer). November 25th drew glass lungs, manila folders, a card drawer and a family under a live oak (people). November 24th drew drone aerials over roofs and plate racks (wonder). November 10th drew TACC's Frontera as machined node trays in open towers in a dark machine hall, so never draw trays in towers or a machine hall aisle. Judges lately charged: flat blocks on a flat field, defocus smears, type on blob plates, small heroes leaving dead bands, stiff kit mannequins, luggage tag labels, objects floating above offset shadows, grey pill labels, missing contact shadows, a hero under a tenth of the frame. Place your type where THIS picture leaves quiet; neighbours put theirs elsewhere.
