# Slide brief, frame 8 of 9, 2026-12-22 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-22/slides`, your file `out/2026-12-22/slides/slide-08.html`
- your private render dir: `out/2026-12-22/work/render-08`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-22/slides --render-dir out/2026-12-22/work/render-08 --nn 08` (renders through render_one). Never render into `out/2026-12-22/render`.
- concepts: `runs/carousel/2026-12-22/briefs/slide-08.concepts.md` (three concepts, your pick and why)
- notes longer than your hand-back: `out/2026-12-22/work/notes-08.md`
- the spine chassis: `assets/js/deck/2026-12-22-rolemodel-bespoke.js` (global `CH`). It declares tone people, light az -55 el 30, sky preset v2people, accent #4E5FA8. Read its header before use. It builds two models the kit lacks: `clinic_portal` (a door frame 1.1 m clear by 2.1 m, brass sill, hinges; options leaf none|open|closed, swing, wall (metres of wall each side), wallH, wallColor, frame, door, glow (lights the vision panel warm); userData.clear, sill, panel, leaf) and `exam_table` (1.83 x 0.66 m, top at 0.81 m; options vinyl, laminate, head, step, paper; userData.seat, step). It exposes THE CAST: `CH.PATIENT` (the same man on every frame, rust shirt, bare headed: `K.make('person', Object.assign({}, CH.PATIENT, { pose: ... }))`), `CH.roleModel(i)` for i 0 to 2 (three men of his height and build in the accent), `CH.hundred(past, before, opts)` (one seeded list of high risk patients either side of a doorway at the origin, each {x, z, yaw, side, opts}; frames 5 and 6 only), colours `CH.ACCENT CH.RUST CH.TROUSER CH.WALL CH.BRASS CH.ALU CH.SAGE CH.VINYL CH.LAMINATE CH.WARM_SHIRTS`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.unacne CH.aim CH.project CH.pin CH.ortho CH.rectOf CH.canvasTex CH.rng CH.leader CH.pinLabel`. The kit `person` takes build auto|male|female (never 'heavy'), hat none, and the poses ARSENAL.md lists. The models are a starting point at true scale: a frame that shows one up close may add detail around it in its own code, never rebuild it. A probe render proved the chassis, both models and the cast: `out/2026-12-22/tmp/probe/slides/slide-01.html` and `out/2026-12-22/tmp/probe/render/slide-01.png` (note `await TXT.snapshot(R, { stage: false })`, and that a seated person is placed by hand at the table's edge). A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-05.html` (copy the shape, never the picture).

## The beat
THE STUDY. Feel: A working table. Real people built this and signed their names. Know: Dr. Esmaeil Keyvanshokooh of Texas A&M's Mays Business School developed the tool with three co-authors at Georgia Tech, Emory and the University of Washington. The paper ran in Production and Operations Management on July 9th, inside a larger NIH funded project on Type 2 diabetes and hypertension.
The storyboard's beat 8 is in `out/2026-12-22/storyboard.md`.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
`TXT.interior(R, { w: 7, d: 5.5, h: 3, floor: 'concrete', wall: 0xead2bd, window: 'left', light: 0.6 })` with `K.make('conference_table', { seats: 4, shape: 'rect', wood: 'oak', chairs: true, chairStyle: 'task' })`. Four seated `person` figures, role 'official', pose `sit_read`, seeds and builds all different, one per author. Four `K.make('laptop', { open: 105, screen: 'chart' })`, one before each. One `K.make('bound_transcript', { leaves: 0.012 })` in the middle of the table as the paper. Nearest figure's shoulder cropped by the bottom edge so the reader sits at the table.
Camera and light as pitched: Seated eye at 1.2 m from the table's open end, fov 46, key through the window at az -70, el 22 with a plum fill.
Suggested medium: txthree spatial scene, lit interior. The fuller pitch is beat 8 of `out/2026-12-22/treatments/people.json`.
FIG.authors people at the table and FIG.institutions laptops, one per seat, counted in code. Four name labels are in the copy, one pinned to each seated person. No university mark, no logo, no likeness of a real person (kit people with seeded faces are stand-ins and the labels name the researchers, so keep faces small or turned).

Type place as pitched: Top right on the back wall above the far two heads. It is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `The study`
- counter: `08 / 09`
- headline (verbatim): `Four researchers at four institutions.`
- dek (verbatim): `Dr. Esmaeil Keyvanshokooh of Texas A&M's Mays Business School developed the tool. Three co-authors share the study. The paper in Production and Operations Management is dated July 9th. It is part of a larger NIH funded project in the AIM-AHEAD program.`
- labels: ["Dr. Esmaeil Keyvanshokooh, Texas A&M University", "Dr. Che-Yi Liao, Georgia Institute of Technology", "Dr. Francisco Pasquel, Emory University School of Medicine", "Dr. Gian-Gabriel P. Garcia, University of Washington"]
- claim ids (the `src` furniture): `c123 c136 c118 c119 c120 c121 c122 c116 c137`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" is printed once a deck at most, and not by you unless this brief's dek already carries it. Labels are accent free pills from `TXLOOK.css` unless a label names a role model.

## The spine
- Tone people, `TXT.V2_WORLD.people` / `v2people`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`, rooms in a lit `TXT.interior` in the tone's apricot, outdoor frames under `TXT.sky(R, W)`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean plum and violet, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones, vivid share and near black.
- THE ACCENT, bluebonnet #4E5FA8, means exactly: a clinical role model, a patient like this one whose predicted risk is lower. It appears only as a role model's shirt, the thread of a role model's trail, or a role model's label pill. Never on the patient, a counted patient, furniture, a door, the type or anything else. Frames 5, 6, 8 and 9 carry no accent at all.
- THE PATIENT wears rust (`CH.RUST`) on every frame he appears in. Counted patients wear `CH.WARM_SHIRTS`.
- Honesty: research and proof of concept, not in clinical use. No university mark or logo, no legible text in the art, no likeness of a real person, numerals only in DOM type or pills from FIG. Never draw a county, a map or a city.

## The neighbours
- frame 7: FEWER MATCHES. Frame 2's studio mirrored and cooled. A different patient at right, `K.make('person', { seed: 73, height: 1.60, build: 'slim', shirt: 0xE0956A, pose: 'stand' })`, facing left down the line. Beside her exactly one ROLE MODEL of HER height and build in bluebonnet (seed 88, height 1.61, build 'slim'). Beyond that match the sweep is (txthree spatial scene, studio sweep; type Left half, large, in the empty sweep the missing matches would have filled.)
- frame 9: CLOSE, STILL AHEAD. One corridor at eye height, 14 m long, built as frame 4's corridor in perspective. In the near left foreground, large and cropped by the left and bottom edges, `K.make('workstation_cart', { lit: true, screen: 'chart', yaw: 0.5 })` standing in for the tool. Down the corridor three `clinic_portal` models with `leaf: 'closed'` at 3 (txthree spatial scene, lit interior corridor; type Right wall of the corridor, a tall narrow column, with the question and the site)
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
- 2026-12-15 BESPOKE, LOOK V2 explainer tone, nine slide artists, slide critics, an art director audition and three panel rounds. An empty air ride seat facing the wheel with a slack belt and the interstate through the open door (1), a safety observer with hands off the wheel and seven logbooks (2), a county relief with the driver-out leg raised on the route inlay (3), the tractor and van in the next lane with empty seats through the glass (4), five machined columns against a 0 to 100 staff and an empty acrylic sleeve (5), a buckle latched across an empty cushion (6), two tape reels sized by miles on diamond plate (7), a field of 37 empty seats on a studio sweep (8), the tractor head on at dusk with a shade edge at its tyres (9).
- 2026-12-16 BESPOKE, LOOK V2 watch tone, nine slide artists, slide critics, four art director rounds on the evidence frame and three panel rounds. A Falcon box camera on a solar pole at a Round Rock curb with an oncoming sedan (1), a road as calendar with one skip line per year and the Falcon at the 2022 line (2), a specimen tray of Falcon heads with bronze grant plates (3), a crosswalk of fresh bars and ground-off ghosts (4), a man at a kitchen window under a lit lens (5), the Falcon head up close with its three reasons on enamel tags (6), a county relief of the neighbouring towns (7), a granite numeral before the lit Capitol (8), the city limit sign at night with one far lens still recording (9).
- 2026-12-17 BESPOKE, LOOK V2 wonder tone. A sunlit lot of kit crossovers, one stall per listed vehicle, with dusk gold marking only the net rise from December 1st to December 14th: a robotaxi nose on in its stall (1), the whole lot from a parallel camera (2), a striping relief with a curb at each report's total (3), a woman between two plate stacks at one millimetre a plate (4), the striping frontier from a drone (5), an aluminium sheet of company bars on a violet sweep (6), an empty entry checkpoint (7), one blank plate pulled from a stack (8), the far kerb looking back at the full lot (9).
- 2026-12-23 BESPOKE, LOOK V2 explainer tone. A zoom down a scale ladder and back: a phone clamped on a microscope photo tube showing a stained field with large cells boxed in gold (1), a gloved pinch of a fresh smear on a crepe pad (2), the phone's field rebuilt at cell scale with satin anodised detection boxes ending at a coverslip edge (3), a gloved hand on a tally counter beside a monitor (4), a ream pile of one sheet per annotated cell beside a kit person (5), staining racks of 11 and 34 slides (6), a loupe over a stage and a micrometer (7), an archive cabinet with one drawer open (8), a full slide box beside an open empty box in a warm window shaft (9).

December 23rd especially: no microscope, glass slides or ream pile. December 17th: no lot, no aerial grid of identical units, no stacks.

## The figures (window.FIG, exactly)
`{"authors": 4, "institutions": 4, "coauthors": 3}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- "the subject is present and modelled with material and contact at 432 px: Four researchers seated at an oak conference table, one laptop before each and one bound paper in the middle"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the table and its four seated people own at least half of the frame width
- no legible text, logo or brand mark is drawn in the art
- "the count or length the art draws is read from window.FIG.authors in the slide code, with a check that throws on a mismatch"
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
