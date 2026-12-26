# Slide brief, frame 3 of 9, 2026-12-25 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-25/slides`, your file `out/2026-12-25/slides/slide-03.html`
- your private render dir: `out/2026-12-25/work/render-03`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-25/slides --render-dir out/2026-12-25/work/render-03 --nn 03`. Never render into `out/2026-12-25/render`.
- concepts: `runs/carousel/2026-12-25/briefs/slide-03.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-25/work/notes-03.md`
- the spine chassis: `assets/js/deck/2026-12-25-clinicdoor-bespoke.js` (global `CH`). Read its header. It declares tone win, light az -50 el 36, sky preset v2win, accent #4FC79A. It defines one shared kit model, `ambient_recorder` (84 mm satin puck with a green ring, the deck's carrier), installed by `CH.boot`. It exposes `CH.CLINICIAN CH.PATIENT` (person options for the recurring two), colours `CH.CLAY CH.CALICHE CH.GALV CH.MESQUITE CH.CREAM CH.BLUE CH.ACCENT`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Any other model your frame needs you build in your own file. A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-02.html` (copy the shape, never the picture).

## The beat
See the work the grant names as the clinician's own desk.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Shot: see the CRAFT PLAN row in `out/2026-12-25/storyboard.md`. 
{
"subject": "the clinician's desk at 0.6 m, top down at 50 degrees: three paper piles (K.make('document_stack', { count:3, seed:7 })) tagged documentation, billing and prior authorization, a clipboard, a pen, the ambient_recorder on the nearest pile, the clinician's hands resting flat and empty at the frame's bottom edge",
"hero_state": "piles drawn to illustrate the three tasks (dek says so), the recorder's ring the only accent, a pool of window sun across the oak top",
"engine": "K.make('desk', { wood:'oak', pedestal:'right' }), TXT.interior as frame 1's room seen from above, TXT.contact on every pile",
"new_kit": null,
"type_seat": "lower right, in the clear oak beside the hands"
}

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `The desk`
- counter: `03 / 09`
- headline (verbatim): `AI aimed at the clinic's paperwork`
- dek (verbatim): `The grants can pay for AI tools for clinical documentation, billing, coding, prior authorization and care coordination.`
- labels: ["Documentation", "Billing", "Prior authorization"]
- claim ids (the `src` furniture): `c2 c15`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win, `TXT.V2_WORLD.win`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones (at most 0.30), vivid share (at least 0.20) and near black.
- THE ACCENT, grant green #4FC79A, means exactly: the $37.5 million Initiative 3 offer and what it can buy. It appears only on that (the offer, the recorder ring, the thing the grant can buy). Never on anything else.
- Palette: red clay, caliche, clinic cream, galvanized, mesquite, pickup blue. Rural North/West Texas Rolling Plains daylight.
- Honesty: no logo or agency mark, no legible text in the art, no likeness of a real person, numerals only in DOM type from the copy or FIG, no outcome or time saved claimed.

## The neighbours
- frame 2: the money as three adding machine tapes on a billing counter; camera and subject: An adding machine and three separate paper tape strips falling across a clinic billing counter, shot square: a long strip for the five year figure, a shorter one for the two year figure and a short grant green one for the HHSC offer, lengths computed from figu
- frame 4: the reader meets the patient who can't get a video visit at home; camera and subject: A resident walks a pale caliche ranch road toward a small metal community building with one window lit grant green, a blue pickup parked beside it, a utility pole and mesquite on red clay shoulders under a bright afternoon sky
Do not pick the same world, camera or medium as either neighbour.

## What the last decks drew (do not repeat)
- Dec 15 explainer, truck cab: empty air ride seat, logbooks, county route relief, tractor glass, columns, buckle, tape reels, seat field, tractor at dusk.
- Dec 16 watch, Falcon cameras: curb pole, road calendar, camera head tray, crosswalk, man at kitchen window, lens macro, county relief, granite numeral at the Capitol, city limit sign at night.
- Dec 17 wonder, robotaxi lot: aerial lot, plate stacks, striping relief, drone frontier, bars on violet sweep, empty checkpoint, blank plate.
- Dec 22 people, A&M clinic: clinic corridor at plum shade, workstation cart, corridor glass. This deck is daylight and outdoors leaning, no corridor glass, no workstation cart.
- Dec 23 explainer, canine lymphoma: phone on microscope, glass slide macro, stained cell field, tally counter, sheet pile, slide folders, micrometer, county map, slide boxes.

## The figures (window.FIG, exactly)
`{"paperwork_tasks": 3}`
Every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: the oak desk with three tall paper piles, edges and top sheets modelled, a clipboard and pen, the clinician's empty resting hands
- the oak desk with its paper piles owns at least half of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
