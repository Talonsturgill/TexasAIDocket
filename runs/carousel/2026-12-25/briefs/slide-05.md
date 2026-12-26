# Slide brief, frame 5 of 9, 2026-12-25 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-25/slides`, your file `out/2026-12-25/slides/slide-05.html`
- your private render dir: `out/2026-12-25/work/render-05`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-25/slides --render-dir out/2026-12-25/work/render-05 --nn 05`. Never render into `out/2026-12-25/render`.
- concepts: `runs/carousel/2026-12-25/briefs/slide-05.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-25/work/notes-05.md`
- the spine chassis: `assets/js/deck/2026-12-25-clinicdoor-bespoke.js` (global `CH`). Read its header. It declares tone win, light az -50 el 36, sky preset v2win, accent #4FC79A. It defines one shared kit model, `ambient_recorder` (84 mm satin puck with a green ring, the deck's carrier), installed by `CH.boot`. It exposes `CH.CLINICIAN CH.PATIENT` (person options for the recurring two), colours `CH.CLAY CH.CALICHE CH.GALV CH.MESQUITE CH.CREAM CH.BLUE CH.ACCENT`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Any other model your frame needs you build in your own file. A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-02.html` (copy the shape, never the picture).

## The beat
Know which care the telehealth names.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Shot: see the CRAFT PLAN row in `out/2026-12-25/storyboard.md`. 
{
"subject": "inside the hub: a resident seated at a desk facing a 27 inch monitor with a webcam, a pulse oximeter and a blood pressure cuff on the desk, a privacy screen folded behind, the window showing the caliche lot",
"hero_state": "the monitor lit in the accent with a generic video call layout (no face, no legible text), the resident in three quarter from behind at desk height, the four service names set in DOM type as accent pills",
"engine": "TXT.interior(R, { w:4, d:3.5, h:3, floor:'concrete', wall:0xD9CBB0, window:'right' }), K.make('desk'), K.make('office_chair', { style:'task' }), K.make('monitor', { inches:27, screen:'dash' }), K.make('person', { role:'resident', pose:'sit_read', seed:23 }); NEW KIT MODEL bp_cuff 0.25 x 0.06 x 0.15 m (cuff, tube, bulb) and pulse_oximeter 0.06 x 0.035 x 0.035 m",
"new_kit": null,
"type_seat": "a column on the left against the wall"
}

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `The visit`
- counter: `05 / 09`
- headline (verbatim): `Telehealth for prevention and chronic care`
- dek (verbatim): `Early focus areas include maternal health, behavioral health and preventive screening.`
- labels: ["Behavioral health", "Maternal health", "Radiology", "Chronic disease management"]
- claim ids (the `src` furniture): `c20 c19 c3`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win, `TXT.V2_WORLD.win`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones (at most 0.30), vivid share (at least 0.20) and near black.
- THE ACCENT, grant green #4FC79A, means exactly: the $37.5 million Initiative 3 offer and what it can buy. It appears only on that (the offer, the recorder ring, the thing the grant can buy). Never on anything else.
- Palette: red clay, caliche, clinic cream, galvanized, mesquite, pickup blue. Rural North/West Texas Rolling Plains daylight.
- Honesty: no logo or agency mark, no legible text in the art, no likeness of a real person, numerals only in DOM type from the copy or FIG, no outcome or time saved claimed.

## The neighbours
- frame 4: the reader meets the patient who can't get a video visit at home; camera and subject: A resident walks a pale caliche ranch road toward a small metal community building with one window lit grant green, a blue pickup parked beside it, a utility pole and mesquite on red clay shoulders under a bright afternoon sky
- frame 6: the reader understands who the money is for, a network that is mostly rural; camera and subject: A diorama of ten small clinic buildings on round plinths joined by one braided cable, six on pale caliche for rural members and four on grey concrete, one small person at a door
Do not pick the same world, camera or medium as either neighbour.

## What the last decks drew (do not repeat)
- Dec 15 explainer, truck cab: empty air ride seat, logbooks, county route relief, tractor glass, columns, buckle, tape reels, seat field, tractor at dusk.
- Dec 16 watch, Falcon cameras: curb pole, road calendar, camera head tray, crosswalk, man at kitchen window, lens macro, county relief, granite numeral at the Capitol, city limit sign at night.
- Dec 17 wonder, robotaxi lot: aerial lot, plate stacks, striping relief, drone frontier, bars on violet sweep, empty checkpoint, blank plate.
- Dec 22 people, A&M clinic: clinic corridor at plum shade, workstation cart, corridor glass. This deck is daylight and outdoors leaning, no corridor glass, no workstation cart.
- Dec 23 explainer, canine lymphoma: phone on microscope, glass slide macro, stained cell field, tally counter, sheet pile, slide folders, micrometer, county map, slide boxes.

## The figures (window.FIG, exactly)
`{"telehealth_services": 4}`
Every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: the 27 inch monitor and desk with blood pressure cuff and pulse oximeter, bezel, stand, cables and wear modelled
- the monitor owns at least a third of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
