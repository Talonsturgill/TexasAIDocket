# Slide brief, frame 7 of 9, 2026-12-16 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-16/slides`, your file `out/2026-12-16/slides/slide-07.html`
- your private render dir: `out/2026-12-16/work/render-07`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-16/slides --out-dir out/2026-12-16/work/render-07 --only 7`. Never render into `out/2026-12-16/render`.
- concepts: `out/2026-12-16/briefs/slide-07.concepts.md` (three concepts, your pick and why)
- the spine chassis: `assets/js/deck/2026-12-16-darklens-bespoke.js` (global `CH`). It declares tone watch, light az -70 el 14 (a low coral key from the west), sky preset v2watch, accent #E0956A. It builds one kit model the kit lacks: `grant_tag` (options w, h, a small unlettered brass grant plate). It exposes `CH.POLE` (the one Falcon: `K.make('plate_reader', Object.assign({}, CH.POLE, {state:'on'|'off'}))`, its `userData.lens` is the lens mesh), `CH.CAR` (the one sedan, silver blue: `K.make('sedan', CH.CAR)`), `CH.ACCENT`, `CH.accentMat()` (assign it to a recording lens only), `CH.DARK_LENS`, palette constants `CH.LIMESTONE CH.GRANITE CH.SIGN_GREEN CH.ASPHALT CH.PAINT CH.CLAY CH.OLIVE CH.LED`, and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.lampGlow`, `CH.rig`, `CH.put`, `CH.leader`. Call `CH.installKit(K, THREE, TXT)` once after initKit (CH.boot does it). A shipped bespoke slide for file shape: `runs/carousel/2026-12-15/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE NEIGHBOURS. Feel It's not just Round Rock. Know KUT reports that Pflugerville, Bastrop, Taylor, Hutto, Manor, Sunset Valley and Elgin all recently chose to end Flock. Kyle covered its cameras until a May referendum, and Austin ended its use last year. c67 c68 c69 c66. Figure: 7, the count of towns in the KUT list, computed in figures.json. Pins are placed by TXGeo.place from the gazetteer, never by hand, and map_check runs on the frame.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
The real boundaries of Williamson, Travis, Bastrop and Hays counties from assets/geo, with I-35's corridor implied by the towns. Round Rock and the seven towns KUT names are raised pins, Kyle has a capped pin and Austin is plain. Eight raised pins are each a short limestone column. Round Rock's is the tallest because it is the story's. Kyle's is capped by a dark sleeve because its cameras are covered until May. No pin is lit, because none of these places is recording. TXBENCH.relief with TXGeo.counties for the four counties. Height: county fields +2 mm each in a different Balcones tone, with the Edwards limestone west of I-35 in chalk cream and the Blackland clay east in plum brown. County lines are a 1 mm incised seam. Pins +14 mm, Round Rock +20 mm, and Kyle's sleeve is a darker cap band. Albedo is saturated from TXLOOK tone. Lit by TXLOOK.reliefLight(). Render route suggested: txbench. Bleeds: left, right, top.

Type place suggested: BESPOKE: the four county relief fills the frame edge to edge and is cropped on three sides. The headline sits in the empty Blackland Prairie east of Taylor, and the town labels are accent free pills. (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The neighbours`
- counter: `07 / 09`
- headline (verbatim): `Seven other cities recently chose to end Flock, KUT reports`
- dek (verbatim): `They are Pflugerville, Bastrop, Taylor, Hutto, Manor, Sunset Valley and Elgin. Kyle agreed to cover its cameras until a referendum next May.`
- labels: ["Round Rock", "Pflugerville", "Bastrop", "Taylor", "Hutto", "Manor", "Sunset Valley", "Elgin", "Kyle", "Austin"]
- claim ids (the `src` furniture): `c67 c68`

Every sentence stays word for word.

## The spine
- Tone watch, `TXT.V2_WORLD.watch` / `v2watch`: violet over rose sky, a coral key low in the west, plum fill, shadows lean violet and navy, never black. Night frames are blue violet night under cool LED streetlights, never a black field. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: a Flock lens that is recording. On this frame: none; the accent is ABSENT. Never anywhere else, never a label, never on type.
- The one pole: the kit plate_reader (Falcon), black pole, dual solar panels, no logo. The one car: silver blue sedan CH.CAR. Streetlights are always cool LED (CH.LED).
- Palette: Austin chalk limestone #EDE6D6, Blackland clay, live oak and cedar elm olive, TxDOT sign green #1E6B4A, plum leaned asphalt #4A3C55, bead white paint #F4F1EA, sunset red granite #9A3B2A only at the Capitol.
- Honesty: no Flock logo or lettering; no likeness of a real person (the chief and the lieutenant are never drawn as likenesses); no legible plate number or text in the art; numerals go in DOM pills from FIG; never tie the governor's pause or the comptroller's ban to the chief's decision; no camera location in Round Rock is claimed as a real address.

## The neighbours
- frame 6: THE ANSWER. Know The chief named three reasons. The grant funded contract was expiring, fewer agencies were taking part, and plate reader bills had been filed in the Legislature. Picture: The cover's Falcon head at 1.1 m, seen at its own height of 3.6 m: the camera housing, the dual solar panels and the bracket, with the road and a live oak far below. Render txthree.
- frame 8: THE CAPITOL. Know Five plate reader bills had been filed as of December 4th. One from Austin to Round Rock state Rep. John Bucy would bar law enforcement use altogether. Picture: A numeral 5 about 6 m tall cut from sunset red granite, standing on the Congress Avenue median at 11th Street, with the Texas Capitol lit at the end of the avenue 300 m behind. Render txthree.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 15 explainer: a driverless truck cab, an empty air ride seat, interstate concrete, machined aluminium columns. Dec 11 wonder: wildfire, drones, an unmarked helicopter over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand.

## The figures (window.FIG, exactly)
`{"neighbour_count": 7, "neighbour_cities": ["Pflugerville", "Bastrop", "Taylor", "Hutto", "Manor", "Sunset Valley", "Elgin"]}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the accent appears only as described above, and only as a recording lens
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
