# Slide brief, frame 2 of 9, 2026-11-30 (BESPOKE, LOOK V2, tone WONDER)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md`, `.claude/agents/carousel-slide-artist.md`, the LOOK V2 section of `CLAUDE.md` and `knowledge/carousel/ARSENAL.md` first. The deck plan is `out/2026-11-30/storyboard.md` (your dossier is its slide 2 yaml block, which carries your acceptance list; the CRAFT PLAN row is your starting concept). Claims are `out/2026-11-30/claims.json`.

## The story in one line
Rice University announced on November 30th, 2026 that its engineers and a Sungkyunkwan University team in South Korea built a stretchable skin sensor of extremely thin silicon in a soft material that separates stretching, bending and temperature in its own hardware before a deep learning model reads it. Tested on eight objects and stimuli, it was right more than 95% of the time with all three channels against approximately 72% with one mixed signal, told heated from unheated plates in 98 out of 100 measurements, and kept working after 50,000 loading cycles. Published in Science Advances. Rice says it could help robots, prosthetics and wearables, and more work is needed. The deck's argument is THE SKIN THAT SORTS ITS OWN SIGNALS: from a fingertip on the patch, down into its silicon, through every result as a physical count, to the patch still on the bench. RULES: 'more than 95%' and 'approximately 72%' keep their hedges and no difference between them is ever drawn or printed; the patch is never shown worn or installed in any robot, prosthetic or product; the release does not map the three channels to stretch, bend and heat, so no lead or channel is labelled. No logo, no likeness of a real person, no legible text in any art.

## The beat
ONE READING. Recognise the confusion. Know: in a conventional flexible sensor one resistance change can mean stretched, bent or heated. c5.
Planned picture (a strong starting concept, not a cage; pitch three and you may beat it): a lab bench with three rigs, a two jaw stretching jig, a steel mandrel with a strip draped over it and a ceramic hot plate with a strip on it, their three leads twisting into one grey braided cord that drops toward the camera.
Build route: txthree interior, TXT.interior with a window key, rigs built in the frame, kit lab props from ARSENAL.
Camera and largest object: WIDE. a lab bench in TXT.interior with a window, three rigs built in the frame (a two jaw stretching jig on a rail, a steel mandrel, a ceramic hot plate with an ember top), their leads twisting into one grey braided cord in the foreground, contact under every rig
Data in art: none, this frame earns its place by its subject
Planned type seat: see the dossier's composition bands. Put the type where YOUR picture leaves quiet.

## The copy (fixed)
- kicker: `The old problem`
- counter: `02 / 09`
- headline (verbatim): `One reading, three possible causes`
- dek (verbatim, except the one exception below): `In a conventional flexible sensor one change in electrical resistance can mean the material was stretched, bent or heated. Here three rigs share one cord. Nothing on it says which one moved.`
- labels: []
- claim ids (the `src` furniture): `c5`

**The one exception.** A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only that sentence, add no number, date, name or claim. "Drawn to illustrate" is printed on frame 1 ONLY. Every other sentence stays word for word. House rules on any word you set: no em or en dashes, no colons or semicolons, no first person, can't never cannot, no sentence opening with And or But, straight quotes, banned words gap, gaps, matters, pattern, patterns.

## The figures (window.FIG, exactly)
`{}`
Every count or length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (from the dossier)
- the lab bench with its three rigs and cord owns at least 45 percent of the frame at 432 px
- three distinct rigs (pull, bend, heat) stand on the bench at 432 px
- exactly one cord leaves the twist where three leads meet
- the hot plate top is the only accent coloured object
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-11-30-skin-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `wonder`, accent dusk ember `#B4664F` meaning HEAT, THE TEMPERATURE THE SENSOR READS APART FROM STRAIN, and nothing else). Load it after `txdeck.js` and `txlook.js`, exactly as `out/2026-11-30/tmp/probe/slides/slide-01.html` loads it (copy that file's head and boot shape, never its picture; its render `out/2026-11-30/tmp/probe/render/slide-01.png` proves the chassis models load, and shows two things to fix in your own frame: the studio there came out near black because its sweep was built too small around the camera, and the clear elastomer read cobalt because it transmitted a dark blue room. Light your own studio wide and bright, and warm the elastomer). Use `CH.develop(await TXT.snapshot(R, {}), gl)`, then seat type with `CH.seat`, footer with `TXLOOK.footWash`, and `TXDECK.finish(cx)` last.
- accent on this frame: YES, #B4664F, only on heat as the dossier gives it
- MATERIAL CODE: clear peach elastomer is the skin (`CH.elastomerMat(K)`). Iridescent violet silicon is a sensing element (`CH.siliconMat(K)`). Gold is a contact or a lead (`CH.goldMat(K)`). Machined steel and aluminium are the lab's instruments (`CH.steelMat(K)`, `CH.aluMat(K)`). Skin `CH.skinMat(K)`. Heat `CH.emberMat(K)`.
- WONDER tone: cobalt zenith, peach horizon, honey key, shadows lean violet and navy, never black. No dark room, no black type band. Grey mid tones fail value_register, so surfaces take saturated colour.
- chassis models (BASIC, true size in metres, refine them inside your own frame but never edit the chassis file): `skin_patch` (explode, layers, leads, w, d), `fingertip` (length, press), `radio_board`, `metal_plate` (heated, size), `sponge`, `eraser`, `pen`, `earbud`, `nail_clipper`, `shim` (t). Helper `CH.serp(len, amp, turns, r, mat)` builds one serpentine ribbon. Helpers `CH.studioOpts`, `CH.rigSpec`, `CH.rigOpts`, `CH.ortho`, `CH.pin`, `CH.project`, `CH.aim`, `CH.canvasTex`, `CH.rng`, `CH.seat`. Plus every kit model in ARSENAL. Anything else you build in your own frame at true size in metres, never as a bare primitive.
- a TXBENCH relief file shape to copy (never its picture): `runs/carousel/2026-11-27/slides/slide-04.html` (CH.bootFlat, TXBENCH.relief under the chassis key).
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours.
- file: `out/2026-11-30/slides/slide-02.html`
- your render dir: `out/2026-11-30/work/render-02` (yours alone): `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-11-30/slides --out-dir out/2026-11-30/work/render-02 --only 2 --timeout 300000`
- your concepts: `out/2026-11-30/briefs/slide-02.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. All scratch stays inside `out/2026-11-30/`; never write under any .claude directory.

## The neighbours
- frame before: THE SKIN. Awe at size. Know: Rice and Sungkyunkwan built a flexible sensor of extremely thin silicon in soft material, aimed at a machine's sense of touch. c1 c8.
- frame after: DIRECTION. The first trick. Know: elements pointed in different directions, some for stretch and bend, some for temperature, read as three channels. c6 c12.

## What already ran, so do not repeat it
November 29th drew a Hill Country low water crossing with a depth gauge, a tiled watershed relief, an iced transmission tower, an unbranded data center with a blank monument sign, a copper cold plate, a stack of 500 teal plates with one pulled, glass forms on a bench, a blued fixture plate with brass slugs and a county relief (win). November 27th drew a violet rack, paper reams, a Register page, a data hall and a desk (watch). November 26th drew a turboshaft on a stand, a recorder foil, a blisk and a hangar door (explainer). November 25th drew glass lungs, manila folders, a card drawer and a family under a live oak (people). Judges lately charged: flat blocks on a flat field, defocus smears, type on blob plates, small heroes leaving dead bands, stiff kit mannequins, luggage tag labels, empty containers read as unfinished, objects floating above offset shadows, grey pill labels, missing contact shadows, a hero under a tenth of the frame, one accent with two meanings. Place your type where THIS picture leaves quiet; neighbours put theirs elsewhere.
