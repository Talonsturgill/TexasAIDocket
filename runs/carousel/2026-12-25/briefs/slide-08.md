# Slide brief, frame 8 of 9, 2026-12-25 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-25/slides`, your file `out/2026-12-25/slides/slide-08.html`
- your private render dir: `out/2026-12-25/work/render-08`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-25/slides --render-dir out/2026-12-25/work/render-08 --nn 08`. Never render into `out/2026-12-25/render`.
- concepts: `runs/carousel/2026-12-25/briefs/slide-08.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-25/work/notes-08.md`
- the spine chassis: `assets/js/deck/2026-12-25-clinicdoor-bespoke.js` (global `CH`). Read its header. It declares tone win, light az -50 el 36, sky preset v2win, accent #4FC79A. It defines one shared kit model, `ambient_recorder` (84 mm satin puck with a green ring, the deck's carrier), installed by `CH.boot`. It exposes `CH.CLINICIAN CH.PATIENT` (person options for the recurring two), colours `CH.CLAY CH.CALICHE CH.GALV CH.MESQUITE CH.CREAM CH.BLUE CH.ACCENT`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Any other model your frame needs you build in your own file. A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-02.html` (copy the shape, never the picture).

## The beat
Know hospitals, clinics and EMS are named.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Shot: see the CRAFT PLAN row in `out/2026-12-25/storyboard.md`. 
{
"subject": "a small rural hospital (K.make('hospital', { floors:2 })) ambulance bay at mid afternoon, an ambulance backed in with its rear doors open, a paramedic and a clinic nurse standing at the tailgate in conversation, one holding a phone",
"hero_state": "the two people and the ambulance's back half filling the lower two thirds at 5 m, the hospital porte cochere behind, horizon at the upper third, the phone screen carrying the accent",
"engine": "TXT.sky(R, TXT.V2_WORLD.win), TXT.ground(R, { surface:'concrete' }), K.make('person', { role:'worker', pose:'stand', vest:true, seed:31 }), K.make('person', { role:'worker', pose:'point', seed:37 }), TXT.contact; NEW KIT MODEL ambulance 6.7 x 2.7 x 2.4 m (Type I box on a cab chassis, rear doors on hinges, diamond plate step, light bar, reflective band, no lettering)",
"new_kit": null,
"type_seat": "inside the sky band on the right"
}

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `The neighbours`
- counter: `08 / 09`
- headline (verbatim): `Hospitals, clinics and EMS are named`
- dek (verbatim): `Recipients must set up a way for providers using the tools to share best practices and troubleshoot challenges.`
- labels: ["Rural hospital", "Rural health clinic", "EMS provider"]
- claim ids (the `src` furniture): `c22 c24`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win, `TXT.V2_WORLD.win`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones (at most 0.30), vivid share (at least 0.20) and near black.
- THE ACCENT, grant green #4FC79A, means exactly: the $37.5 million Initiative 3 offer and what it can buy. It appears only on that (the offer, the recorder ring, the thing the grant can buy). Never on anything else.
- Palette: red clay, caliche, clinic cream, galvanized, mesquite, pickup blue. Rural North/West Texas Rolling Plains daylight.
- Honesty: no logo or agency mark, no legible text in the art, no likeness of a real person, numerals only in DOM type from the copy or FIG, no outcome or time saved claimed.

## The neighbours
- frame 7: the reader sees the conditions as a record the clinic will have to fill in, still empty; camera and subject: A brushed steel record plate in plan with stamped headings for clinical quality, patient experience and cost reduction over three long empty grooves, a riveted strip below for compliant software
- frame 9: the reader is left with the open door and the date it closes; camera and subject: A single storey metal clinic seen across its caliche lot with the glass front door propped open by a rubber wedge, a strip of grant green light falling across the threshold, a blank notice inside the glass, a pickup, mesquite and a utility pole, long late sun
Do not pick the same world, camera or medium as either neighbour.

## What the last decks drew (do not repeat)
- Dec 15 explainer, truck cab: empty air ride seat, logbooks, county route relief, tractor glass, columns, buckle, tape reels, seat field, tractor at dusk.
- Dec 16 watch, Falcon cameras: curb pole, road calendar, camera head tray, crosswalk, man at kitchen window, lens macro, county relief, granite numeral at the Capitol, city limit sign at night.
- Dec 17 wonder, robotaxi lot: aerial lot, plate stacks, striping relief, drone frontier, bars on violet sweep, empty checkpoint, blank plate.
- Dec 22 people, A&M clinic: clinic corridor at plum shade, workstation cart, corridor glass. This deck is daylight and outdoors leaning, no corridor glass, no workstation cart.
- Dec 23 explainer, canine lymphoma: phone on microscope, glass slide macro, stained cell field, tally counter, sheet pile, slide folders, micrometer, county map, slide boxes.

## The figures (window.FIG, exactly)
`{"stakeholders": 3}`
Every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: the ambulance back half with open rear doors, diamond plate step, hinges, light bar and road dust
- the ambulance owns at least half of the frame width and each person at least a quarter of the height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
