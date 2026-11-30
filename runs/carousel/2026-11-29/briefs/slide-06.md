# Slide brief, frame 6 of 9, 2026-11-29 (BESPOKE, LOOK V2, tone WIN)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md`, `.claude/agents/carousel-slide-artist.md`, the LOOK V2 section of `CLAUDE.md` and `knowledge/carousel/ARSENAL.md` first. The deck plan is `out/2026-11-29/storyboard.md` (your dossier is its slide 6 yaml block, which carries your acceptance list; the CRAFT PLAN row is your starting concept). Claims are `out/2026-11-29/claims.json`.

## The story in one line
UT Austin announced on November 17th, 2026 that Horizon, the Texas Advanced Computing Center's new NSF supercomputer, has opened to early users: a first phase of 4,000 GPUs in a new 20 megawatt liquid cooled data center in Round Rock, No. 24 on the November 2026 TOP500 by the university's account, 132 petaflops measured, 180 projected once CPUs arrive in early 2027. UT Austin's research chief named tracing a Hill Country flash flood and stress testing the grid before the next winter storm as its work. The release names no first projects, no count of early users, no route to apply and no owner of the building. The deck's argument is THE MACHINE AND THE CREEK: from what Horizon is for, up the road to the building, through its measured figures in physical counts, to what is still unnamed. RULES: never "fastest in the world"; 10 times Frontera is a design claim; the flood and grid work is a plan, never a result. No company logo, no NVIDIA or Dell product likeness, no real TACC or data center building likeness, no legible text in any art, no likeness of a real person.

## The beat
NO. 24. Know: No. 24 on the November 2026 TOP500. c3 c30.
Planned picture (a strong starting concept, not a cage; pitch three and you may beat it): a stack of exactly 500 thin teal anodised aluminium plates on the win studio sweep, every hundredth edge more deeply bevelled so the stack reads in fifths, plate 24 counted from the top slid out like a drawer in lime.
Build route: txthree, TXT.studio win, an orthographic camera raked a little above the side, FIG.list_size thin teal anodised plates built with instancing, every hundredth edge deeper, plate FIG.top500_rank from the top pulled out in CH.limeMat.
Camera and largest object: MEDIUM. 500 instanced anodised plates built in the frame, one pulled lime, TXT.studio win, contact under the stack
Data in art: mark count and position: the stack's plate count is FIG.list_size and the pulled plate's index from the top is FIG.top500_rank, both set in code
Planned type seat: see the dossier's composition bands. Put the type where YOUR picture leaves quiet.

## The copy (fixed)
- kicker: `TOP500`
- counter: `06 / 09`
- headline (verbatim): `No. 24 of 500`
- dek (verbatim, except the one exception below): `UT Austin says Horizon ranks No. 24 on the November 2026 TOP500 list. The list shows a Dell system with NVIDIA GB200 superchips at the Texas Advanced Computing Center.`
- labels: ["No. 24"]
- claim ids (the `src` furniture): `c3 c30`

**The one exception.** A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only that sentence, add no number, date, name or claim. "Drawn to illustrate" is printed on frame 4 ONLY. Every other sentence stays word for word. House rules on any word you set: no em or en dashes, no colons or semicolons, no first person, can't never cannot, no sentence opening with And or But, straight quotes, banned words gap, gaps, matters, pattern, patterns.

## The figures (window.FIG, exactly)
`{"top500_rank": 24, "list_size": 500, "top500_year": 2026}`
Every count or length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (from the dossier)
- the plate stack stands at least 300 px tall at 432 px
- the plate counter equals FIG.list_size and the pulled plate's index equals FIG.top500_rank
- the pulled plate reads at 432 px
- no legible text on any plate
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-11-29-horizon-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `win`, accent lime `#a3e635` meaning A FIGURE MEASURED OR PRINTED FOR HORIZON ITSELF, or the route of the work it is named for, and nothing else). Load it after `txdeck.js` and `txlook.js`, exactly as `out/2026-11-29/tmp/probe/slides/slide-01.html` loads it (copy that file's head and boot shape, never its picture; its render `out/2026-11-29/tmp/probe/render/slide-01.png` proves the chassis models). Use `CH.develop(await TXT.snapshot(R, {}), gl)`, then seat type with `CH.seat`, footer with `TXLOOK.footWash`, and `TXDECK.finish(cx)` last.
- accent on this frame: YES, #a3e635, only on the measured or named thing the dossier gives
- MATERIAL CODE: comal water and coolant are one blue (`CH.COMAL` #2A7A9E, lit surface `CH.COMAL_LIT` #8FE0F0, `CH.coolantMat(K, lit)`). Clear glass (`CH.glassMat(K)`) is a claim or a projection. Limestone (`CH.limestoneMat(K, wet)`) is Texas ground. Copper `CH.copperMat(K)`. Lime `CH.limeMat(K)`.
- WIN tone: cerulean sky, butter key, teal fill, shadows lean teal and navy (#0f4d4a), never black. No dark room, no black type band. Grey mid tones fail value_register, so surfaces take saturated colour.
- chassis models: `low_water_crossing` (culverts, width, length), `depth_gauge` (height, bands), `monument_sign` (width, height, blank panel). Helpers `CH.studioOpts`, `CH.roomOpts`, `CH.rigSpec`, `CH.rigOpts`, `CH.ortho`, `CH.pin`, `CH.project`, `CH.aim`, `CH.canvasTex`, `CH.rng`, `CH.seat`. Plus every kit model in ARSENAL. The chassis models are BASIC geometry; REFINE them inside your own frame but never edit the chassis file. Anything else you build in your own frame at true size in metres, never as a bare primitive.
- a TXBENCH relief file shape to copy (never its picture): `runs/carousel/2026-11-27/slides/slide-04.html` (CH.bootFlat, TXBENCH.relief under the chassis key).
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours.
- file: `out/2026-11-29/slides/slide-06.html`
- your render dir: `out/2026-11-29/work/render-06` (yours alone): `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-11-29/slides --out-dir out/2026-11-29/work/render-06 --only 6 --timeout 300000`
- your concepts: `out/2026-11-29/briefs/slide-06.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. All scratch stays inside `out/2026-11-29/`; never write under any .claude directory.

## The neighbours
- frame before: MEASURED. Know: 132 petaflops measured, 140 peak, 180 projected once CPUs arrive in early 2027. c4 c10 c5.
- frame after: THE GOAL. Know: designed for 10 times Frontera, the university's own target. c8 c21 c22.

## What already ran, so do not repeat it
November 27th drew a violet rack, paper reams, a Register page, a data hall and a desk (watch). November 26th drew a turboshaft on a stand, a recorder foil, a blisk and a hangar door (explainer). November 25th drew glass lungs, manila folders, a card drawer and a family under a live oak (people). November 24th drew drone aerials over roofs and plate racks (wonder). November 10th drew TACC's Frontera as machined node trays in open towers in a dark machine hall, so never draw trays in towers or a machine hall aisle. Judges lately charged: flat blocks on a flat field, defocus smears, type on blob plates, small heroes leaving dead bands, stiff kit mannequins, luggage tag labels, objects floating above offset shadows, grey pill labels, missing contact shadows, a hero under a tenth of the frame. Place your type where THIS picture leaves quiet; neighbours put theirs elsewhere.
