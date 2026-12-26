# Slide brief, frame 6 of 9, 2026-12-25 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-25/slides`, your file `out/2026-12-25/slides/slide-06.html`
- your private render dir: `out/2026-12-25/work/render-06`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-25/slides --render-dir out/2026-12-25/work/render-06 --nn 06`. Never render into `out/2026-12-25/render`.
- concepts: `runs/carousel/2026-12-25/briefs/slide-06.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-25/work/notes-06.md`
- the spine chassis: `assets/js/deck/2026-12-25-clinicdoor-bespoke.js` (global `CH`). Read its header. It declares tone win, light az -50 el 36, sky preset v2win, accent #4FC79A. It defines one shared kit model, `ambient_recorder` (84 mm satin puck with a green ring, the deck's carrier), installed by `CH.boot`. It exposes `CH.CLINICIAN CH.PATIENT` (person options for the recurring two), colours `CH.CLAY CH.CALICHE CH.GALV CH.MESQUITE CH.CREAM CH.BLUE CH.ACCENT`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Any other model your frame needs you build in your own file. A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-02.html` (copy the shape, never the picture).

## The beat
Know a network must be at least 60% rural members.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Shot: see the CRAFT PLAN row in `out/2026-12-25/storyboard.md`. Ten equal clinics, FIG.rural_units on caliche and the rest on concrete, checked in code. No printed count. A minimum of 60% is the claim, the drawing is one example at exactly the minimum.
{
"subject": "an orthographic diorama on a win studio sweep: ten small clinic buildings (K.make('ranch_house', { material:'siding', garage:'none', seed:n }) scaled as clinic shells) on round plinths, six on caliche for rural members and four on concrete, joined by one braided cable into a cooperative, the six and four counted from figures.json",
"hero_state": "all ten whole and evenly lit, the caliche six grouped on the left, a small person at one door for scale, no accent on this frame because nothing here is paid for yet",
"engine": "TXT.studio(R, { tone:'win' }), OrthographicCamera at 35 degrees, TXT.roundedBox plinths, TXT.tube for the cable, TXT.contact under each plinth",
"new_kit": null,
"type_seat": "top centre over the sweep"
}

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `Who can apply`
- counter: `06 / 09`
- headline (verbatim): `At least 60% rural members`
- dek (verbatim): `Clinically integrated networks, accountable care organizations and similar cooperatives qualify. HHSC will fund two or more through a competitive request for applications.`
- labels: ["Rural member", "Other member"]
- claim ids (the `src` furniture): `c13 c14`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win, `TXT.V2_WORLD.win`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones (at most 0.30), vivid share (at least 0.20) and near black.
- THE ACCENT, grant green #4FC79A, means exactly: the $37.5 million Initiative 3 offer and what it can buy. It appears only on that (the offer, the recorder ring, the thing the grant can buy). Never on anything else.
- Palette: red clay, caliche, clinic cream, galvanized, mesquite, pickup blue. Rural North/West Texas Rolling Plains daylight.
- Honesty: no logo or agency mark, no legible text in the art, no likeness of a real person, numerals only in DOM type from the copy or FIG, no outcome or time saved claimed.

## The neighbours
- frame 5: the reader sees what a visit at the hub looks like and which care it is for; camera and subject: Inside the access point: a resident in three quarter from behind at a desk facing a lit monitor with a webcam, a blood pressure cuff and a pulse oximeter on the desk, the caliche lot through the window
- frame 7: the reader sees the conditions as a record the clinic will have to fill in, still empty; camera and subject: A brushed steel record plate in plan with stamped headings for clinical quality, patient experience and cost reduction over three long empty grooves, a riveted strip below for compliant software
Do not pick the same world, camera or medium as either neighbour.

## What the last decks drew (do not repeat)
- Dec 15 explainer, truck cab: empty air ride seat, logbooks, county route relief, tractor glass, columns, buckle, tape reels, seat field, tractor at dusk.
- Dec 16 watch, Falcon cameras: curb pole, road calendar, camera head tray, crosswalk, man at kitchen window, lens macro, county relief, granite numeral at the Capitol, city limit sign at night.
- Dec 17 wonder, robotaxi lot: aerial lot, plate stacks, striping relief, drone frontier, bars on violet sweep, empty checkpoint, blank plate.
- Dec 22 people, A&M clinic: clinic corridor at plum shade, workstation cart, corridor glass. This deck is daylight and outdoors leaning, no corridor glass, no workstation cart.
- Dec 23 explainer, canine lymphoma: phone on microscope, glass slide macro, stained cell field, tally counter, sheet pile, slide folders, micrometer, county map, slide boxes.

## The figures (window.FIG, exactly)
`{"units": 10, "rural_units": 6, "rural_min_pct": 60}`
Every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: ten small clinic buildings on round plinths, six on caliche and four on concrete, roofs, doors and windows modelled, joined by a braided cable
- the ten clinics together span at least 80 percent of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
