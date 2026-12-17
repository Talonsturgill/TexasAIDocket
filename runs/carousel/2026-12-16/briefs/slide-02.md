# Slide brief, frame 2 of 9, 2026-12-16 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-16/slides`, your file `out/2026-12-16/slides/slide-02.html`
- your private render dir: `out/2026-12-16/work/render-02`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-16/slides --out-dir out/2026-12-16/work/render-02 --only 2`. Never render into `out/2026-12-16/render`.
- concepts: `out/2026-12-16/briefs/slide-02.concepts.md` (three concepts, your pick and why)
- the spine chassis: `assets/js/deck/2026-12-16-darklens-bespoke.js` (global `CH`). It declares tone watch, light az -70 el 14 (a low coral key from the west), sky preset v2watch, accent #E0956A. It builds one kit model the kit lacks: `grant_tag` (options w, h, a small unlettered brass grant plate). It exposes `CH.POLE` (the one Falcon: `K.make('plate_reader', Object.assign({}, CH.POLE, {state:'on'|'off'}))`, its `userData.lens` is the lens mesh), `CH.CAR` (the one sedan, silver blue: `K.make('sedan', CH.CAR)`), `CH.ACCENT`, `CH.accentMat()` (assign it to a recording lens only), `CH.DARK_LENS`, palette constants `CH.LIMESTONE CH.GRANITE CH.SIGN_GREEN CH.ASPHALT CH.PAINT CH.CLAY CH.OLIVE CH.LED`, and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.lampGlow`, `CH.rig`, `CH.put`, `CH.leader`. Call `CH.installKit(K, THREE, TXT)` once after initKit (CH.boot does it). A shipped bespoke slide for file shape: `runs/carousel/2026-12-15/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE ROAD THROUGH TIME. Feel This was here a long time before the black poles. Know Plate readers since 2010, and Flock's since 2022. c53 c56. Figure: 2010 and 2022 as pills on their lines. The count of skip lines is computed in figures.json from 2010 to the decision year, and the line pitch is illustrative and labelled so in the dek.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
A 120 m run of a two lane Round Rock road in raked plan from about 7 m up. White skip lines step up the lane, one per year from 2010 to 2026, and a Falcon pole stands on the verge at the 2022 line. The 2010 line nearest the camera is worn grey. The lines get fresher toward now. The pole at 2022 has its lens lit in the accent and casts a long dusk shadow across the lane. TXT.sky watch, mostly out of frame. K.make('road', { lanes: 2, parkway: true }) along x. Skip lines as K.make('pavement_bar', { wear }) with wear stepped by year from the figure. K.make('plate_reader', { state: 'on' }) at the 2022 bar. K.make('crape_myrtle', { bloom: false }) and K.make('shrub') on the verge for scale. TXT.scatter grass on the verge. Camera 7 m up, 28 mm, pitched 50 degrees down, with the key raking along the lane. Render route suggested: txthree. Bleeds: left, right, bottom.

Type place suggested: BESPOKE: the road runs diagonally from the bottom left up to the top right. The years ride the skip lines as pills, and the headline sits low right on the quiet lane. (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The long road`
- counter: `02 / 09`
- headline (verbatim): `Round Rock police ran plate readers from 2010 and Flock from 2022`
- dek (verbatim): `Each skip line on this road stands for one year, from 2010 to the decision. The spacing between them is illustrative.`
- labels: ["2010", "2022"]
- claim ids (the `src` furniture): `c53 c56`

Every sentence stays word for word.

## The spine
- Tone watch, `TXT.V2_WORLD.watch` / `v2watch`: violet over rose sky, a coral key low in the west, plum fill, shadows lean violet and navy, never black. Night frames are blue violet night under cool LED streetlights, never a black field. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: a Flock lens that is recording. On this frame: the lens of the pole standing at the 2022 line. Never anywhere else, never a label, never on type.
- The one pole: the kit plate_reader (Falcon), black pole, dual solar panels, no logo. The one car: silver blue sedan CH.CAR. Streetlights are always cool LED (CH.LED).
- Palette: Austin chalk limestone #EDE6D6, Blackland clay, live oak and cedar elm olive, TxDOT sign green #1E6B4A, plum leaned asphalt #4A3C55, bead white paint #F4F1EA, sunset red granite #9A3B2A only at the Capitol.
- Honesty: no Flock logo or lettering; no likeness of a real person (the chief and the lieutenant are never drawn as likenesses); no legible plate number or text in the art; numerals go in DOM pills from FIG; never tie the governor's pause or the comptroller's ban to the chief's decision; no camera location in Round Rock is claimed as a real address.

## The neighbours
- frame 1: THE DARK LENS, COVER. Know Round Rock police ended all use of Flock, effective immediately, and the chief made the call. Picture: A Flock Falcon plate reader on its 3.66 m breakaway pole at the parkway edge of a four lane Round Rock arterial, a silver blue sedan passing at 8 m with headlamps on, a limestone ranch house and a live oak behind. Render txthree.
- frame 3: THE COUNT. Know A Motor Vehicle Crime Prevention Authority grant paid for 30 of the 63 cameras, and that authority is a TxDMV division. Picture: 63 Falcon camera heads seen from straight above, each a pair of 21.25 by 28 in solar panels on an aluminium bracket, set at true proportion in a 9 by 7 grid on a dark violet anodised plate. Render txbench.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 15 explainer: a driverless truck cab, an empty air ride seat, interstate concrete, machined aluminium columns. Dec 11 wonder: wildfire, drones, an unmarked helicopter over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand.

## The figures (window.FIG, exactly)
`{"alpr_since": 2010, "flock_since": 2022, "skip_lines": 17}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the accent appears only as described above, and only as a recording lens
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
