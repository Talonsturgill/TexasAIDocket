# Slide brief, frame 3 of 9, 2026-12-16 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-16/slides`, your file `out/2026-12-16/slides/slide-03.html`
- your private render dir: `out/2026-12-16/work/render-03`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-16/slides --out-dir out/2026-12-16/work/render-03 --only 3`. Never render into `out/2026-12-16/render`.
- concepts: `out/2026-12-16/briefs/slide-03.concepts.md` (three concepts, your pick and why)
- the spine chassis: `assets/js/deck/2026-12-16-darklens-bespoke.js` (global `CH`). It declares tone watch, light az -70 el 14 (a low coral key from the west), sky preset v2watch, accent #E0956A. It builds one kit model the kit lacks: `grant_tag` (options w, h, a small unlettered brass grant plate). It exposes `CH.POLE` (the one Falcon: `K.make('plate_reader', Object.assign({}, CH.POLE, {state:'on'|'off'}))`, its `userData.lens` is the lens mesh), `CH.CAR` (the one sedan, silver blue: `K.make('sedan', CH.CAR)`), `CH.ACCENT`, `CH.accentMat()` (assign it to a recording lens only), `CH.DARK_LENS`, palette constants `CH.LIMESTONE CH.GRANITE CH.SIGN_GREEN CH.ASPHALT CH.PAINT CH.CLAY CH.OLIVE CH.LED`, and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.lampGlow`, `CH.rig`, `CH.put`, `CH.leader`. Call `CH.installKit(K, THREE, TXT)` once after initKit (CH.boot does it). A shipped bespoke slide for file shape: `runs/carousel/2026-12-15/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE COUNT. Feel Almost half of these were the state's money. Know A Motor Vehicle Crime Prevention Authority grant paid for 30 of the 63 cameras, and that authority is a TxDMV division. c54 c62. Figure: 63 tiles and 30 grant plates, both read from figures.json in the slide's own code. The figure 33 is computed by subtraction, never typed.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
63 Falcon camera heads seen from straight above, each a pair of 21.25 by 28 in solar panels on an aluminium bracket, set at true proportion in a 9 by 7 grid on a dark violet anodised plate. 30 heads carry a raised brass TxDMV MVCPA grant plate. 33 carry none. Panel glass catches the chassis key as a specular sheet, and each frame edge casts a short shadow. TXBENCH.relief on TXLOOK.sky2d with TXLOOK.reliefLight(). Height: base plate 0, aluminium frame +6 mm, cell glass +4 mm with a 0.5 mm cell grid, grant plate +3 mm stamped. Albedo: cell glass deep navy violet with high specular, frame satin aluminium, grant plate brass, plate field violet anodised. The grid is drawn from the count, row by row. Render route suggested: txbench. Bleeds: left, bottom.

Type place suggested: BESPOKE: the 9 by 7 block of heads sits off centre to the left and bleeds at the bottom. The headline and the 30 of 63 pill sit in a column on the right over smooth anodised field. (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The count`
- counter: `03 / 09`
- headline (verbatim): `A state grant paid for 30 of Round Rock's 63 Flock cameras`
- dek (verbatim): `The grant came from the Motor Vehicle Crime Prevention Authority, a division of the Texas Department of Motor Vehicles. Each head here is one camera, and a brass plate marks a grant camera.`
- labels: ["63 cameras", "30 grant funded"]
- claim ids (the `src` furniture): `c54 c62`

Every sentence stays word for word.

## The spine
- Tone watch, `TXT.V2_WORLD.watch` / `v2watch`: violet over rose sky, a coral key low in the west, plum fill, shadows lean violet and navy, never black. Night frames are blue violet night under cool LED streetlights, never a black field. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: a Flock lens that is recording. On this frame: none on this frame (no lens is recording on a count relief); the accent is ABSENT. Never anywhere else, never a label, never on type.
- The one pole: the kit plate_reader (Falcon), black pole, dual solar panels, no logo. The one car: silver blue sedan CH.CAR. Streetlights are always cool LED (CH.LED).
- Palette: Austin chalk limestone #EDE6D6, Blackland clay, live oak and cedar elm olive, TxDOT sign green #1E6B4A, plum leaned asphalt #4A3C55, bead white paint #F4F1EA, sunset red granite #9A3B2A only at the Capitol.
- Honesty: no Flock logo or lettering; no likeness of a real person (the chief and the lieutenant are never drawn as likenesses); no legible plate number or text in the art; numerals go in DOM pills from FIG; never tie the governor's pause or the comptroller's ban to the chief's decision; no camera location in Round Rock is claimed as a real address.

## The neighbours
- frame 2: THE ROAD THROUGH TIME. Know Plate readers since 2010, and Flock's since 2022. Picture: A 120 m run of a two lane Round Rock road in raked plan from about 7 m up. White skip lines step up the lane, one per year from 2010 to 2026, and a Falcon pole stands on the verge at the 2022 line. Render txthree.
- frame 4: THE MEMORY. Know Round Rock kept plate data seven days, after its safeguards grew to include audits, limited access and restrictive search rules. Picture: A continental crosswalk at a Round Rock intersection, 0.6 m bars 3 m long, shot at 40 cm off the asphalt. The front tyre of the silver blue sedan is stopped at the stop bar on the right edge. Render txthree.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 15 explainer: a driverless truck cab, an empty air ride seat, interstate concrete, machined aluminium columns. Dec 11 wonder: wildfire, drones, an unmarked helicopter over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand.

## The figures (window.FIG, exactly)
`{"cameras_total": 63, "cameras_grant": 30}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the accent appears only as described above, and only as a recording lens
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
