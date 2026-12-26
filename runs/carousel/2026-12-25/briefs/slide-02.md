# Slide brief, frame 2 of 9, 2026-12-25 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-25/slides`, your file `out/2026-12-25/slides/slide-02.html`
- your private render dir: `out/2026-12-25/work/render-02`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-25/slides --render-dir out/2026-12-25/work/render-02 --nn 02`. Never render into `out/2026-12-25/render`.
- concepts: `runs/carousel/2026-12-25/briefs/slide-02.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-25/work/notes-02.md`
- the spine chassis: `assets/js/deck/2026-12-25-clinicdoor-bespoke.js` (global `CH`). Read its header. It declares tone win, light az -50 el 36, sky preset v2win, accent #4FC79A. It defines one shared kit model, `ambient_recorder` (84 mm satin puck with a green ring, the deck's carrier), installed by `CH.boot`. It exposes `CH.CLINICIAN CH.PATIENT` (person options for the recurring two), colours `CH.CLAY CH.CALICHE CH.GALV CH.MESQUITE CH.CREAM CH.BLUE CH.ACCENT`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Any other model your frame needs you build in your own file. A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-02.html` (copy the shape, never the picture).

## The beat
Know the size of each separate federal figure next to the others.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Shot: see the CRAFT PLAN row in `out/2026-12-25/storyboard.md`. REPLACES the treatment's steel wall. Three SEPARATE adding machine tape strips, never joined, summed, nested, bracketed or arrowed into each other, on one common left baseline or head so their lengths compare truly (shoot square, orthographic or near it, no foreshortening of length). Strip lengths come from FIG.tape_ratio_*; the offer strip is very short and is the only green one. No printed legible text on the tape; values are DOM labels pinned beside each strip.
An adding machine and three separate paper tape strips falling across a clinic billing counter, shot square: a long strip for the five year figure, a shorter one for the two year figure and a short grant green one for the HHSC offer, lengths computed from figures.json, never joined or summed

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `The money`
- counter: `02 / 09`
- headline (verbatim): `About $1.4 billion over five years`
- dek (verbatim): `Texas expects it from the federal Rural Health Transformation Program. Each line on the tape is its own HHSC figure.`
- labels: ["$1.4 billion expected over five years", "$563,295,386.36 awarded for the first two years", "$37.5 million offered to rural networks", "100% federally funded"]
- claim ids (the `src` furniture): `c6 c7 c1 c5`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win, `TXT.V2_WORLD.win`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones (at most 0.30), vivid share (at least 0.20) and near black.
- THE ACCENT, grant green #4FC79A, means exactly: the $37.5 million Initiative 3 offer and what it can buy. It appears only on that (the offer, the recorder ring, the thing the grant can buy). Never on anything else.
- Palette: red clay, caliche, clinic cream, galvanized, mesquite, pickup blue. Rural North/West Texas Rolling Plains daylight.
- Honesty: no logo or agency mark, no legible text in the art, no likeness of a real person, numerals only in DOM type from the copy or FIG, no outcome or time saved claimed.

## The neighbours
- frame 1: the reader feels the room before the policy: a doctor turned fully to a patient, nothing between them; camera and subject: A rural exam room at seated eye height: a clinician and an older patient knee to knee beside an exam table, the grant green ringed recorder large and sharp on the counter in the foreground, afternoon sun through a window on red clay and a mesquite
- frame 3: the reader sees the work the grant names, as the clinician's own desk; camera and subject: The clinician's desk from above: three paper piles for documentation, billing and prior authorization, the ringed recorder resting on the nearest pile, two hands flat and empty at the bottom edge, a pool of window sun on the oak
Do not pick the same world, camera or medium as either neighbour.

## What the last decks drew (do not repeat)
- Dec 15 explainer, truck cab: empty air ride seat, logbooks, county route relief, tractor glass, columns, buckle, tape reels, seat field, tractor at dusk.
- Dec 16 watch, Falcon cameras: curb pole, road calendar, camera head tray, crosswalk, man at kitchen window, lens macro, county relief, granite numeral at the Capitol, city limit sign at night.
- Dec 17 wonder, robotaxi lot: aerial lot, plate stacks, striping relief, drone frontier, bars on violet sweep, empty checkpoint, blank plate.
- Dec 22 people, A&M clinic: clinic corridor at plum shade, workstation cart, corridor glass. This deck is daylight and outdoors leaning, no corridor glass, no workstation cart.
- Dec 23 explainer, canine lymphoma: phone on microscope, glass slide macro, stained cell field, tally counter, sheet pile, slide folders, micrometer, county map, slide boxes.

## The figures (window.FIG, exactly)
`{"five_year_usd": 1400000000, "two_year_usd": 563295386.36, "offer_usd": 37500000, "tape_ratio_five": 1.0, "tape_ratio_two": 0.4024, "tape_ratio_offer": 0.0268, "federal_pct": 100}`
Every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: the adding machine tape, three separate paper strips of true relative length with curl, perforation and contact shadow on a worn billing counter
- the longest tape spans at least 80 percent of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
