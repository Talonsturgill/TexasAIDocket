# Slide brief, frame 9 of 9, 2026-12-25 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-25/slides`, your file `out/2026-12-25/slides/slide-09.html`
- your private render dir: `out/2026-12-25/work/render-09`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-25/slides --render-dir out/2026-12-25/work/render-09 --nn 09`. Never render into `out/2026-12-25/render`.
- concepts: `runs/carousel/2026-12-25/briefs/slide-09.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-25/work/notes-09.md`
- the spine chassis: `assets/js/deck/2026-12-25-clinicdoor-bespoke.js` (global `CH`). Read its header. It declares tone win, light az -50 el 36, sky preset v2win, accent #4FC79A. It defines one shared kit model, `ambient_recorder` (84 mm satin puck with a green ring, the deck's carrier), installed by `CH.boot`. It exposes `CH.CLINICIAN CH.PATIENT` (person options for the recurring two), colours `CH.CLAY CH.CALICHE CH.GALV CH.MESQUITE CH.CREAM CH.BLUE CH.ACCENT`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Any other model your frame needs you build in your own file. A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-02.html` (copy the shape, never the picture).

## The beat
Know applications close February 2nd, 2027 through the HHSC Grants Portal.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Shot: see the CRAFT PLAN row in `out/2026-12-25/storyboard.md`. The date and portal are DOM. No people. The blank notice carries no legible text.
{
"subject": "the same clinic from frame 1 seen from its caliche lot, a single storey metal building with its glass front door propped open by a rubber wedge, a notice taped inside the glass, long late sun across the lot, one pickup, a mesquite, a utility pole",
"hero_state": "the open door a third of the frame at 8 m, a strip of interior light falling across the threshold in signal green from the recorder's room, the lot empty of people because the next step is the reader's",
"engine": "TXT.sky(R, TXT.V2_WORLD.win) with the key lowered to 14 degrees for this frame, TXT.ground(R, { surface:'caliche' }), K.make('barn', { material:'metal', open:false }) shell with NEW KIT MODEL glass_storefront_door 1.0 x 2.1 m (aluminium frame, push bar, closer arm, rubber wedge), K.make('pickup'), K.make('mesquite'), K.make('utility_pole'), TXT.weather",
"new_kit": null,
"type_seat": "upper right in the sky over the roofline"
}

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `Before it closes`
- counter: `09 / 09`
- headline (verbatim): `Applications close February 2nd, 2027`
- dek (verbatim): `They opened December 17th on the HHSC Grants Portal. Which rural network will apply?`
- labels: ["HHSC Grants Portal", "texasaidocket.com"]
- claim ids (the `src` furniture): `c12 c11 c9`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win, `TXT.V2_WORLD.win`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones (at most 0.30), vivid share (at least 0.20) and near black.
- THE ACCENT, grant green #4FC79A, means exactly: the $37.5 million Initiative 3 offer and what it can buy. It appears only on that (the offer, the recorder ring, the thing the grant can buy). Never on anything else.
- Palette: red clay, caliche, clinic cream, galvanized, mesquite, pickup blue. Rural North/West Texas Rolling Plains daylight.
- Honesty: no logo or agency mark, no legible text in the art, no likeness of a real person, numerals only in DOM type from the copy or FIG, no outcome or time saved claimed.

## The neighbours
- frame 8: the reader sees that the people named include the ambulance crew and the small hospital, talking to each other; camera and subject: A small rural hospital ambulance bay at mid afternoon: an ambulance backed in with rear doors open, a paramedic and a clinic nurse talking at the tailgate, the hospital entry behind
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
- the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: the metal clinic with its propped glass storefront door, aluminium frame, push bar, closer arm and rubber wedge, rust streaks on the siding
- the clinic with its open door owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
