# Slide brief, frame 3 of 9, 2026-12-22 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-22/slides`, your file `out/2026-12-22/slides/slide-03.html`
- your private render dir: `out/2026-12-22/work/render-03`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-22/slides --render-dir out/2026-12-22/work/render-03 --nn 03` (renders through render_one). Never render into `out/2026-12-22/render`.
- concepts: `runs/carousel/2026-12-22/briefs/slide-03.concepts.md` (three concepts, your pick and why)
- notes longer than your hand-back: `out/2026-12-22/work/notes-03.md`
- the spine chassis: `assets/js/deck/2026-12-22-rolemodel-bespoke.js` (global `CH`). It declares tone people, light az -55 el 30, sky preset v2people, accent #4E5FA8. Read its header before use. It builds two models the kit lacks: `clinic_portal` (a door frame 1.1 m clear by 2.1 m, brass sill, hinges; options leaf none|open|closed, swing, wall (metres of wall each side), wallH, wallColor, frame, door, glow (lights the vision panel warm); userData.clear, sill, panel, leaf) and `exam_table` (1.83 x 0.66 m, top at 0.81 m; options vinyl, laminate, head, step, paper; userData.seat, step). It exposes THE CAST: `CH.PATIENT` (the same man on every frame, rust shirt, bare headed: `K.make('person', Object.assign({}, CH.PATIENT, { pose: ... }))`), `CH.roleModel(i)` for i 0 to 2 (three men of his height and build in the accent), `CH.hundred(past, before, opts)` (one seeded list of high risk patients either side of a doorway at the origin, each {x, z, yaw, side, opts}; frames 5 and 6 only), colours `CH.ACCENT CH.RUST CH.TROUSER CH.WALL CH.BRASS CH.ALU CH.SAGE CH.VINYL CH.LAMINATE CH.WARM_SHIRTS`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.unacne CH.aim CH.project CH.pin CH.ortho CH.rectOf CH.canvasTex CH.rng CH.leader CH.pinLabel`. The kit `person` takes build auto|male|female (never 'heavy'), hat none, and the poses ARSENAL.md lists. The models are a starting point at true scale: a frame that shows one up close may add detail around it in its own code, never rebuild it. A probe render proved the chassis, both models and the cast: `out/2026-12-22/tmp/probe/slides/slide-01.html` and `out/2026-12-22/tmp/probe/render/slide-01.png` (note `await TXT.snapshot(R, { stage: false })`, and that a seated person is placed by hand at the table's edge). A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-05.html` (copy the shape, never the picture).

## The beat
THE SEARCH. Feel: A crowd reduced to its traces. Thousands of ordinary walks, and a few that go the way his would. Know: DreAMS combines machine learning and mathematical optimization to search existing patient data. The proof of concept drew on two sources, a clinical trial and a national health survey.
The storyboard's beat 3 is in `out/2026-12-22/storyboard.md`.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
A clinic carpet seen in plan, 4.0 x 5.0 m of ground filling the frame. `TXBENCH.relief` with a height function of loop pile carpet (0 to 6 mm, sage green albedo), shoe prints pressed 3 mm into the pile in many trails, two brass `clinic_portal` threshold bars 12 mm proud at the top edge (one per data source), each with an 8 mm ribbed rubber mat. From each threshold a fan of trails walks down the frame. Most fade into the pile. A handful that share one stride length and shoe size converge on a single pair of rust coloured shoe soles standing at the bottom, and those kept trails are picked out in bluebonnet thread. Lit by `TXLOOK.reliefLight()` from `TXLOOK.sky2d`, the chassis key raking the pile so every print holds a shadow.
Camera and light as pitched: Plan, chassis key. Chosen as the deck's one relief because footprints on a floor are flat in life.
Suggested medium: txbench material relief (flat in life, so plan is the right view). The fuller pitch is beat 3 of `out/2026-12-22/treatments/people.json`.
The count of brass door sills is FIG.data_sources, one per source, each with its label pill. The kept trails are stitched in the accent and meet one pair of rust shoe soles. This is the deck's one relief: TXBENCH.relief with real height, two or more materials and cast shadows, carrier over 30 percent of the frame.

Type place as pitched: Right column beside the converging trails, on the quiet pile with prints masked by `TXDECK.reserveMask`. It is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `The search`
- counter: `03 / 09`
- headline (verbatim): `It searches existing patient data.`
- dek (verbatim): `DreAMS combines machine learning and mathematical optimization. The proof of concept case study used data from two sources, a clinical trial and a national health survey. Each door sill stands for one source.`
- labels: ["Clinical trial", "National health survey"]
- claim ids (the `src` furniture): `c105 c110`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" is printed once a deck at most, and not by you unless this brief's dek already carries it. Labels are accent free pills from `TXLOOK.css` unless a label names a role model.

## The spine
- Tone people, `TXT.V2_WORLD.people` / `v2people`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`, rooms in a lit `TXT.interior` in the tone's apricot, outdoor frames under `TXT.sky(R, W)`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean plum and violet, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones, vivid share and near black.
- THE ACCENT, bluebonnet #4E5FA8, means exactly: a clinical role model, a patient like this one whose predicted risk is lower. It appears only as a role model's shirt, the thread of a role model's trail, or a role model's label pill. Never on the patient, a counted patient, furniture, a door, the type or anything else. Frames 5, 6, 8 and 9 carry no accent at all.
- THE PATIENT wears rust (`CH.RUST`) on every frame he appears in. Counted patients wear `CH.WARM_SHIRTS`.
- Honesty: research and proof of concept, not in clinical use. No university mark or logo, no legible text in the art, no likeness of a real person, numerals only in DOM type or pills from FIG. Never draw a county, a map or a city.

## The neighbours
- frame 2: THE ROLE MODELS. Four full height figures in `TXT.studio(R, { tone: 'people', w: 9, d: 6, h: 4.5, radius: 1.8 })`. The PATIENT at left, pose `hands_on_hips`, then three ROLE MODELS (seeds 31, 47, 58) in the identical pose at 0.75 m spacing, stepping back in depth so they overlap. Two NON MATCH figures (slim 1.88 m `walk`, medium 1.62 m `read`) l (txthree spatial scene, studio sweep; type Top band across the sweep's upper wall above the heads.)
- frame 4: THE LINE. A dollhouse cutaway of one straight corridor, 10.0 m long, 1.8 m wide, 2.7 m high, front wall removed. Built from `K.box` wall and slab members with `TXT.roundedBox` edges, terrazzo floor in cream. The floor is the scale: its length is 100 units and ONE `clinic_portal` (leaf open, wall both sides) stands at 20 units from the lef (txthree spatial scene, orthographic cutaway; type Bottom third, under the cutaway's floor slab edge.)
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
- 2026-12-15 BESPOKE, LOOK V2 explainer tone, nine slide artists, slide critics, an art director audition and three panel rounds. An empty air ride seat facing the wheel with a slack belt and the interstate through the open door (1), a safety observer with hands off the wheel and seven logbooks (2), a county relief with the driver-out leg raised on the route inlay (3), the tractor and van in the next lane with empty seats through the glass (4), five machined columns against a 0 to 100 staff and an empty acrylic sleeve (5), a buckle latched across an empty cushion (6), two tape reels sized by miles on diamond plate (7), a field of 37 empty seats on a studio sweep (8), the tractor head on at dusk with a shade edge at its tyres (9).
- 2026-12-16 BESPOKE, LOOK V2 watch tone, nine slide artists, slide critics, four art director rounds on the evidence frame and three panel rounds. A Falcon box camera on a solar pole at a Round Rock curb with an oncoming sedan (1), a road as calendar with one skip line per year and the Falcon at the 2022 line (2), a specimen tray of Falcon heads with bronze grant plates (3), a crosswalk of fresh bars and ground-off ghosts (4), a man at a kitchen window under a lit lens (5), the Falcon head up close with its three reasons on enamel tags (6), a county relief of the neighbouring towns (7), a granite numeral before the lit Capitol (8), the city limit sign at night with one far lens still recording (9).
- 2026-12-17 BESPOKE, LOOK V2 wonder tone. A sunlit lot of kit crossovers, one stall per listed vehicle, with dusk gold marking only the net rise from December 1st to December 14th: a robotaxi nose on in its stall (1), the whole lot from a parallel camera (2), a striping relief with a curb at each report's total (3), a woman between two plate stacks at one millimetre a plate (4), the striping frontier from a drone (5), an aluminium sheet of company bars on a violet sweep (6), an empty entry checkpoint (7), one blank plate pulled from a stack (8), the far kerb looking back at the full lot (9).
- 2026-12-23 BESPOKE, LOOK V2 explainer tone. A zoom down a scale ladder and back: a phone clamped on a microscope photo tube showing a stained field with large cells boxed in gold (1), a gloved pinch of a fresh smear on a crepe pad (2), the phone's field rebuilt at cell scale with satin anodised detection boxes ending at a coverslip edge (3), a gloved hand on a tally counter beside a monitor (4), a ream pile of one sheet per annotated cell beside a kit person (5), staining racks of 11 and 34 slides (6), a loupe over a stage and a micrometer (7), an archive cabinet with one drawer open (8), a full slide box beside an open empty box in a warm window shaft (9).

December 23rd especially: no microscope, glass slides or ream pile. December 17th: no lot, no aerial grid of identical units, no stacks.

## The figures (window.FIG, exactly)
`{"data_sources": 2}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- "the subject is present and modelled with material and contact at 432 px: A clinic carpet in plan as a material relief, shoe print trails fanning from two brass door sills, the few kept trails stitched in bluebonnet thread to one pair of rust shoe soles"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the carpet relief owns at least half of the frame and the rust shoe soles stand at least 60 px wide at 432px
- no legible text, logo or brand mark is drawn in the art
- "the count or length the art draws is read from window.FIG.data_sources in the slide code, with a check that throws on a mismatch"
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
