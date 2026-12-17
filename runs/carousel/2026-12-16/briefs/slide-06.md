# Slide brief, frame 6 of 9, 2026-12-16 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-16/slides`, your file `out/2026-12-16/slides/slide-06.html`
- your private render dir: `out/2026-12-16/work/render-06`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-16/slides --out-dir out/2026-12-16/work/render-06 --only 6`. Never render into `out/2026-12-16/render`.
- concepts: `out/2026-12-16/briefs/slide-06.concepts.md` (three concepts, your pick and why)
- the spine chassis: `assets/js/deck/2026-12-16-darklens-bespoke.js` (global `CH`). It declares tone watch, light az -70 el 14 (a low coral key from the west), sky preset v2watch, accent #E0956A. It builds one kit model the kit lacks: `grant_tag` (options w, h, a small unlettered brass grant plate). It exposes `CH.POLE` (the one Falcon: `K.make('plate_reader', Object.assign({}, CH.POLE, {state:'on'|'off'}))`, its `userData.lens` is the lens mesh), `CH.CAR` (the one sedan, silver blue: `K.make('sedan', CH.CAR)`), `CH.ACCENT`, `CH.accentMat()` (assign it to a recording lens only), `CH.DARK_LENS`, palette constants `CH.LIMESTONE CH.GRANITE CH.SIGN_GREEN CH.ASPHALT CH.PAINT CH.CLAY CH.OLIVE CH.LED`, and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.lampGlow`, `CH.rig`, `CH.put`, `CH.leader`. Call `CH.installKit(K, THREE, TXT)` once after initKit (CH.boot does it). A shipped bespoke slide for file shape: `runs/carousel/2026-12-15/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE ANSWER. Feel So that's why. Know The chief named three reasons. The grant funded contract was expiring, fewer agencies were taking part, and plate reader bills had been filed in the Legislature. c64 c55. Figure: 3, the count of reasons, computed from the clauses of c64 in figures.json. Each pill carries the chief's own words.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
The cover's Falcon head at 1.1 m, seen at its own height of 3.6 m: the camera housing, the dual solar panels and the bracket, with the road and a live oak far below. The lens is DARK, unlit glass reflecting the violet sky, and the status lamp is off. This is the only close frame of the hero without the accent. K.make('plate_reader', { state: 'off', ir: false, yaw: -0.4, tilt: -0.15 }), the same seed as frame 1. TXT.sky watch at blue dusk. The road and live oak 4 m below drop out of focus. Camera at 3.7 m, 1.1 m from the head, 50 mm, so this is the cover's camera moved up and around. The key is a cool rim from the west with a rose fill. Render route suggested: txthree. Bleeds: right, top.

Type place suggested: BESPOKE: the Falcon head fills the frame centre and right at head height. Three reason pills step down the pole on the left, and the headline sits low in the soft road and live oak below. (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The answer`
- counter: `06 / 09`
- headline (verbatim): `Chief Allen Banks gave three reasons for ending all Flock use`
- dek (verbatim): `The grant funded contract was expiring and fewer agencies were taking part. Multiple plate reader bills had been filed in the Legislature.`
- labels: ["The grant funded contract expiring", "Fewer participating agencies", "Plate reader bills filed"]
- claim ids (the `src` furniture): `c64 c55`

Every sentence stays word for word.

## The spine
- Tone watch, `TXT.V2_WORLD.watch` / `v2watch`: violet over rose sky, a coral key low in the west, plum fill, shadows lean violet and navy, never black. Night frames are blue violet night under cool LED streetlights, never a black field. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: a Flock lens that is recording. On this frame: none; the lens is DARK (CH.DARK_LENS), and the accent is ABSENT. Never anywhere else, never a label, never on type.
- The one pole: the kit plate_reader (Falcon), black pole, dual solar panels, no logo. The one car: silver blue sedan CH.CAR. Streetlights are always cool LED (CH.LED).
- Palette: Austin chalk limestone #EDE6D6, Blackland clay, live oak and cedar elm olive, TxDOT sign green #1E6B4A, plum leaned asphalt #4A3C55, bead white paint #F4F1EA, sunset red granite #9A3B2A only at the Capitol.
- Honesty: no Flock logo or lettering; no likeness of a real person (the chief and the lieutenant are never drawn as likenesses); no legible plate number or text in the art; numerals go in DOM pills from FIG; never tie the governor's pause or the comptroller's ban to the chief's decision; no camera location in Round Rock is claimed as a real address.

## The neighbours
- frame 5: THE PERSON. Know The Tribune reports a lieutenant searched for and released images of its reporter's car, and that an internal review found this against policy and led to discipline. Picture: A man of about 1.8 m standing beside his parked sedan at a Round Rock curb under a Falcon pole and an LED streetlight, seen from behind and to one side as he looks up at the lens. Render txthree.
- frame 7: THE NEIGHBOURS. Know KUT reports that Pflugerville, Bastrop, Taylor, Hutto, Manor, Sunset Valley and Elgin all recently chose to end Flock. Kyle covered its cameras until a May referendum, and Austin ended its use last year. Picture: The real boundaries of Williamson, Travis, Bastrop and Hays counties from assets/geo, with I-35's corridor implied by the towns. Round Rock and the seven towns KUT names are raised pins, Kyle has a capped pin and Austin is plain. Render txbench.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 15 explainer: a driverless truck cab, an empty air ride seat, interstate concrete, machined aluminium columns. Dec 11 wonder: wildfire, drones, an unmarked helicopter over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand.

## The figures (window.FIG, exactly)
`{"reasons_count": 3}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the accent appears only as described above, and only as a recording lens
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
