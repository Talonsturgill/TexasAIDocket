# Slide brief, frame 7 of 9, 2026-11-30 (BESPOKE, LOOK V2, tone WONDER)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md`, `.claude/agents/carousel-slide-artist.md`, the LOOK V2 section of `CLAUDE.md` and `knowledge/carousel/ARSENAL.md` first. The deck plan is `out/2026-11-30/storyboard.md` (your dossier is its slide 7 yaml block, which carries your acceptance list; the CRAFT PLAN row is your starting concept). Claims are `out/2026-11-30/claims.json`.

## The story in one line
Rice University announced on November 30th, 2026 that its engineers and a Sungkyunkwan University team in South Korea built a stretchable skin sensor of extremely thin silicon in a soft material that separates stretching, bending and temperature in its own hardware before a deep learning model reads it. Tested on eight objects and stimuli, it was right more than 95% of the time with all three channels against approximately 72% with one mixed signal, told heated from unheated plates in 98 out of 100 measurements, and kept working after 50,000 loading cycles. Published in Science Advances. Rice says it could help robots, prosthetics and wearables, and more work is needed. The deck's argument is THE SKIN THAT SORTS ITS OWN SIGNALS: from a fingertip on the patch, down into its silicon, through every result as a physical count, to the patch still on the bench. RULES: 'more than 95%' and 'approximately 72%' keep their hedges and no difference between them is ever drawn or printed; the patch is never shown worn or installed in any robot, prosthetic or product; the release does not map the three channels to stretch, bend and heat, so no lead or channel is labelled. No logo, no likeness of a real person, no legible text in any art.

## The beat
HOT OR NOT. Know: 98 out of 100 plate measurements told apart, 2 missed. c14.
Planned picture (a strong starting concept, not a cage; pitch three and you may beat it): a neat stack of 98 thin steel shims beside a heated and an unheated metal plate, two shims lying flat and askew apart from the stack.
Build route: txthree low macro in TXT.studio wonder at tabletop height.
Camera and largest object: MACRO. a stack of 98 thin steel shims at 1 mm each beside the two plates, 2 shims lying apart on the sweep, TXT.studio wonder at tabletop height, the heated plate ember with a refraction shimmer, contact under everything
Data in art: shim count: FIG.plates_right stacked and FIG.plates_wrong apart, FIG.plates_total in all, counted in code
Planned type seat: see the dossier's composition bands. Put the type where YOUR picture leaves quiet.

## The copy (fixed)
- kicker: `Hot or not`
- counter: `07 / 09`
- headline (verbatim): `Heated plate or unheated, right 98 times in 100`
- dek (verbatim, except the one exception below): `In a separate test the system told heated metal plates from unheated ones in 98 out of 100 measurements. The 2 lying apart are the ones it missed.`
- labels: []
- claim ids (the `src` furniture): `c14`

**The one exception.** A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only that sentence, add no number, date, name or claim. "Drawn to illustrate" is printed on frame 1 ONLY. Every other sentence stays word for word. House rules on any word you set: no em or en dashes, no colons or semicolons, no first person, can't never cannot, no sentence opening with And or But, straight quotes, banned words gap, gaps, matters, pattern, patterns.

## The figures (window.FIG, exactly)
`{"plates_right": 98, "plates_total": 100, "plates_wrong": 2}`
Every count or length you draw is computed from window.FIG in your code with a check that throws on a mismatch.

## Acceptance (from the dossier)
- the shim stack stands at least 40 percent of the frame height at 432 px
- the stack holds exactly FIG.plates_right shims and FIG.plates_wrong lie apart, counted in code
- the heated plate carries the accent and the strays do not
- shim edges are countable at full size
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
- file: `out/2026-11-30/slides/slide-07.html`
- your render dir: `out/2026-11-30/work/render-07` (yours alone): `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-11-30/slides --out-dir out/2026-11-30/work/render-07 --only 7 --timeout 300000`
- your concepts: `out/2026-11-30/briefs/slide-07.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. All scratch stays inside `out/2026-11-30/`; never write under any .claude directory.

## The neighbours
- frame before: THE RESULT. Know: more than 95% with all three channels, approximately 72% with one mixed signal. c12 c13.
- frame after: THE WEAR. Know: still working after 50,000 cycles. c9.

## What already ran, so do not repeat it
November 29th drew a Hill Country low water crossing with a depth gauge, a tiled watershed relief, an iced transmission tower, an unbranded data center with a blank monument sign, a copper cold plate, a stack of 500 teal plates with one pulled, glass forms on a bench, a blued fixture plate with brass slugs and a county relief (win). November 27th drew a violet rack, paper reams, a Register page, a data hall and a desk (watch). November 26th drew a turboshaft on a stand, a recorder foil, a blisk and a hangar door (explainer). November 25th drew glass lungs, manila folders, a card drawer and a family under a live oak (people). Judges lately charged: flat blocks on a flat field, defocus smears, type on blob plates, small heroes leaving dead bands, stiff kit mannequins, luggage tag labels, empty containers read as unfinished, objects floating above offset shadows, grey pill labels, missing contact shadows, a hero under a tenth of the frame, one accent with two meanings. Place your type where THIS picture leaves quiet; neighbours put theirs elsewhere.
