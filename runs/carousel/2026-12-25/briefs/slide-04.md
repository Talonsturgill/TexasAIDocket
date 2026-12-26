# Slide brief, frame 4 of 9, 2026-12-25 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-25/slides`, your file `out/2026-12-25/slides/slide-04.html`
- your private render dir: `out/2026-12-25/work/render-04`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-25/slides --render-dir out/2026-12-25/work/render-04 --nn 04`. Never render into `out/2026-12-25/render`.
- concepts: `runs/carousel/2026-12-25/briefs/slide-04.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-25/work/notes-04.md`
- the spine chassis: `assets/js/deck/2026-12-25-clinicdoor-bespoke.js` (global `CH`). Read its header. It declares tone win, light az -50 el 36, sky preset v2win, accent #4FC79A. It defines one shared kit model, `ambient_recorder` (84 mm satin puck with a green ring, the deck's carrier), installed by `CH.boot`. It exposes `CH.CLINICIAN CH.PATIENT` (person options for the recurring two), colours `CH.CLAY CH.CALICHE CH.GALV CH.MESQUITE CH.CREAM CH.BLUE CH.ACCENT`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Any other model your frame needs you build in your own file. A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-02.html` (copy the shape, never the picture).

## The beat
Meet the resident the access point is for.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Shot: see the CRAFT PLAN row in `out/2026-12-25/storyboard.md`. HARDEST FRAME. Do not claim anything about this person. No claim names a resident with no signal; the picture is illustrative.
{
"subject": "a resident walking a caliche ranch road toward a small metal community building with a lit window, a pickup parked beside it, a utility pole and mesquite along the verge, red Rolling Plains clay at the shoulders",
"hero_state": "the building a third of the frame at 25 m, the walker at 6 m from the lens and 1.75 m tall so the scale reads, a telehealth sign panel blank, the lit window carrying the accent",
"engine": "TXT.sky(R, TXT.V2_WORLD.win), TXT.ground(R, { surface:'dirt', color:0xA8553A }), K.make('caliche_road', { length:60, curve:0.15 }), K.make('barn', { style:'gable', material:'metal', color:0xE8E2D2, w:10, l:14 }) as the hub shell, K.make('pickup', { color:0x3E6E8C }), K.make('utility_pole', { transformer:true }), K.make('mesquite', { seed:2 }) x3, K.make('person', { role:'resident', pose:'walk', seed:19 }), TXT.scatter grass and scrub, TXT.contact",
"new_kit": null,
"type_seat": "inside the sky, upper left"
}

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `The access point`
- counter: `04 / 09`
- headline (verbatim): `A closer place to be seen`
- dek (verbatim): `The grants can set up community telehealth access points for residents with limited broadband or cellular service.`
- labels: ["Community telehealth access point"]
- claim ids (the `src` furniture): `c4 c23`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win, `TXT.V2_WORLD.win`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones (at most 0.30), vivid share (at least 0.20) and near black.
- THE ACCENT, grant green #4FC79A, means exactly: the $37.5 million Initiative 3 offer and what it can buy. It appears only on that (the offer, the recorder ring, the thing the grant can buy). Never on anything else.
- Palette: red clay, caliche, clinic cream, galvanized, mesquite, pickup blue. Rural North/West Texas Rolling Plains daylight.
- Honesty: no logo or agency mark, no legible text in the art, no likeness of a real person, numerals only in DOM type from the copy or FIG, no outcome or time saved claimed.

## The neighbours
- frame 3: the reader sees the work the grant names, as the clinician's own desk; camera and subject: The clinician's desk from above: three paper piles for documentation, billing and prior authorization, the ringed recorder resting on the nearest pile, two hands flat and empty at the bottom edge, a pool of window sun on the oak
- frame 5: the reader sees what a visit at the hub looks like and which care it is for; camera and subject: Inside the access point: a resident in three quarter from behind at a desk facing a lit monitor with a webcam, a blood pressure cuff and a pulse oximeter on the desk, the caliche lot through the window
Do not pick the same world, camera or medium as either neighbour.

## What the last decks drew (do not repeat)
- Dec 15 explainer, truck cab: empty air ride seat, logbooks, county route relief, tractor glass, columns, buckle, tape reels, seat field, tractor at dusk.
- Dec 16 watch, Falcon cameras: curb pole, road calendar, camera head tray, crosswalk, man at kitchen window, lens macro, county relief, granite numeral at the Capitol, city limit sign at night.
- Dec 17 wonder, robotaxi lot: aerial lot, plate stacks, striping relief, drone frontier, bars on violet sweep, empty checkpoint, blank plate.
- Dec 22 people, A&M clinic: clinic corridor at plum shade, workstation cart, corridor glass. This deck is daylight and outdoors leaning, no corridor glass, no workstation cart.
- Dec 23 explainer, canine lymphoma: phone on microscope, glass slide macro, stained cell field, tally counter, sheet pile, slide folders, micrometer, county map, slide boxes.

## The figures (window.FIG, exactly)
`{}`
Every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: the metal community telehealth building with its lit window, corrugated siding, roof, door and grime at the base
- the building owns at least a third of the frame width and the walker at least a fifth of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
