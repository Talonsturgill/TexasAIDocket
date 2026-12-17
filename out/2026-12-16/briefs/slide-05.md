# Slide brief, frame 5 of 9, 2026-12-16 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-16/slides`, your file `out/2026-12-16/slides/slide-05.html`
- your private render dir: `out/2026-12-16/work/render-05`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-16/slides --out-dir out/2026-12-16/work/render-05 --only 5`. Never render into `out/2026-12-16/render`.
- concepts: `out/2026-12-16/briefs/slide-05.concepts.md` (three concepts, your pick and why)
- the spine chassis: `assets/js/deck/2026-12-16-darklens-bespoke.js` (global `CH`). It declares tone watch, light az -70 el 14 (a low coral key from the west), sky preset v2watch, accent #E0956A. It builds one kit model the kit lacks: `grant_tag` (options w, h, a small unlettered brass grant plate). It exposes `CH.POLE` (the one Falcon: `K.make('plate_reader', Object.assign({}, CH.POLE, {state:'on'|'off'}))`, its `userData.lens` is the lens mesh), `CH.CAR` (the one sedan, silver blue: `K.make('sedan', CH.CAR)`), `CH.ACCENT`, `CH.accentMat()` (assign it to a recording lens only), `CH.DARK_LENS`, palette constants `CH.LIMESTONE CH.GRANITE CH.SIGN_GREEN CH.ASPHALT CH.PAINT CH.CLAY CH.OLIVE CH.LED`, and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.lampGlow`, `CH.rig`, `CH.put`, `CH.leader`. Call `CH.installKit(K, THREE, TXT)` once after initKit (CH.boot does it). A shipped bespoke slide for file shape: `runs/carousel/2026-12-15/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE PERSON. Feel That was somebody's own car. Know The Tribune reports a lieutenant searched for and released images of its reporter's car, and that an internal review found this against policy and led to discipline. c76 c75. Figure: none

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
A man of about 1.8 m standing beside his parked sedan at a Round Rock curb under a Falcon pole and an LED streetlight, seen from behind and to one side as he looks up at the lens. The lens is lit in the accent because it read his plate. The car's rear plate is blank and illustrative. The streetlight lays a cool pool on the sidewalk and the sky stays a deep violet, never black. TXT.sky watch at deep dusk. K.make('person', { role: 'resident', pose: 'look_up', seed: 7, detail: 'full' }) in back three quarter view so the face is turned away and never a mask. K.make('sedan', { color: 0x9fb2c8, seed: 4 }) parked with TXT.contact. K.make('plate_reader', { state: 'on' }). K.make('streetlight'). K.make('road', { sidewalk: true }). K.make('mailbox', { style: 'brick' }) and K.make('ranch_house', { material: 'limestone' }) soft behind. Camera at 1.6 m, 45 mm, 7 m back, with the key from the streetlight above right. Render route suggested: txthree. Bleeds: bottom, left.

Type place suggested: BESPOKE: the man and the car sit in the lower left two thirds, and the pole rises out of the top right. The headline sits across the violet night sky at the top left and the dek runs along the curb line. (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `One car`
- counter: `05 / 09`
- headline (verbatim): `Round Rock police told the Tribune a search for its reporter's car broke policy`
- dek (verbatim): `An internal review found the search and the release of the images inconsistent with policy, and the lieutenant involved was disciplined. The chief's statement doesn't mention the case. The man pictured is not the reporter.`
- labels: []
- claim ids (the `src` furniture): `c76`

Every sentence stays word for word.

## The spine
- Tone watch, `TXT.V2_WORLD.watch` / `v2watch`: violet over rose sky, a coral key low in the west, plum fill, shadows lean violet and navy, never black. Night frames are blue violet night under cool LED streetlights, never a black field. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: a Flock lens that is recording. On this frame: the lit lens above the man and his car. Never anywhere else, never a label, never on type.
- The one pole: the kit plate_reader (Falcon), black pole, dual solar panels, no logo. The one car: silver blue sedan CH.CAR. Streetlights are always cool LED (CH.LED).
- Palette: Austin chalk limestone #EDE6D6, Blackland clay, live oak and cedar elm olive, TxDOT sign green #1E6B4A, plum leaned asphalt #4A3C55, bead white paint #F4F1EA, sunset red granite #9A3B2A only at the Capitol.
- Honesty: no Flock logo or lettering; no likeness of a real person (the chief and the lieutenant are never drawn as likenesses); no legible plate number or text in the art; numerals go in DOM pills from FIG; never tie the governor's pause or the comptroller's ban to the chief's decision; no camera location in Round Rock is claimed as a real address.

## The neighbours
- frame 4: THE MEMORY. Know Round Rock kept plate data seven days, after its safeguards grew to include audits, limited access and restrictive search rules. Picture: A continental crosswalk at a Round Rock intersection, 0.6 m bars 3 m long, shot at 40 cm off the asphalt. The front tyre of the silver blue sedan is stopped at the stop bar on the right edge. Render txthree.
- frame 6: THE ANSWER. Know The chief named three reasons. The grant funded contract was expiring, fewer agencies were taking part, and plate reader bills had been filed in the Legislature. Picture: The cover's Falcon head at 1.1 m, seen at its own height of 3.6 m: the camera housing, the dual solar panels and the bracket, with the road and a live oak far below. Render txthree.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 15 explainer: a driverless truck cab, an empty air ride seat, interstate concrete, machined aluminium columns. Dec 11 wonder: wildfire, drones, an unmarked helicopter over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand.

## The figures (window.FIG, exactly)
`{}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the accent appears only as described above, and only as a recording lens
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
