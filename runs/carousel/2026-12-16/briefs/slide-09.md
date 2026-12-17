# Slide brief, frame 9 of 9, 2026-12-16 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-16/slides`, your file `out/2026-12-16/slides/slide-09.html`
- your private render dir: `out/2026-12-16/work/render-09`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-16/slides --out-dir out/2026-12-16/work/render-09 --only 9`. Never render into `out/2026-12-16/render`.
- concepts: `out/2026-12-16/briefs/slide-09.concepts.md` (three concepts, your pick and why)
- the spine chassis: `assets/js/deck/2026-12-16-darklens-bespoke.js` (global `CH`). It declares tone watch, light az -70 el 14 (a low coral key from the west), sky preset v2watch, accent #E0956A. It builds one kit model the kit lacks: `grant_tag` (options w, h, a small unlettered brass grant plate). It exposes `CH.POLE` (the one Falcon: `K.make('plate_reader', Object.assign({}, CH.POLE, {state:'on'|'off'}))`, its `userData.lens` is the lens mesh), `CH.CAR` (the one sedan, silver blue: `K.make('sedan', CH.CAR)`), `CH.ACCENT`, `CH.accentMat()` (assign it to a recording lens only), `CH.DARK_LENS`, palette constants `CH.LIMESTONE CH.GRANITE CH.SIGN_GREEN CH.ASPHALT CH.PAINT CH.CLAY CH.OLIVE CH.LED`, and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.lampGlow`, `CH.rig`, `CH.put`, `CH.leader`. Call `CH.installKit(K, THREE, TXT)` once after initKit (CH.boot does it). A shipped bespoke slide for file shape: `runs/carousel/2026-12-15/slides/slide-03.html` (copy the shape, never the picture).

## The beat
CLOSE, PAST THE CITY LIMIT. Feel The city stopped. The road didn't. Know Round Rock has shut down its network. DPS still runs Flock on some state owned roads, and the Governor-elect campaigned against the cameras' spread. The closing question is who should decide. c75 c69 c79. Figure: none drawn. The far lens is illustrative and placed nowhere real, and the dek says so.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
A TxDOT style green ROUND ROCK city limit sign on its two posts at the road edge at night. Behind it is the dark Falcon pole, and far beyond, past the limits on a state highway, is one small Falcon lens. The sign's retroreflective face is lit by passing headlamps. The near pole is dark. The single far lens is lit in the accent, small but unmistakable. K.make('city_limit_sign', { legend: 'ROUND ROCK', lit: true }). K.make('plate_reader', { state: 'off' }) at 12 m. K.make('highway', { lanes: 2 }) beyond, with a K.make('plate_reader', { state: 'on' }) at 400 m. K.make('streetlight') with LED heads. K.make('cedar_elm') and TXT.scatter grass on the verge. TXT.sky watch at night in violet, never black. Camera at 1.2 m, 40 mm, from the shoulder. Render route suggested: txthree. Bleeds: left, bottom, right.

Type place suggested: BESPOKE: the green ROUND ROCK sign is on the left third at eye height and the dark pole stands behind it in the middle. The road runs away to a tiny lit lens on the horizon right, and the headline and question sit low right on the road. (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `Past the city limit`
- counter: `09 / 09`
- headline (verbatim): `Round Rock's network is off. DPS still runs Flock on some state owned roads.`
- dek (verbatim): `When lawmakers meet in January, who should decide if those cameras stay on? The distant lit lens is drawn to illustrate.`
- labels: []
- claim ids (the `src` furniture): `c75 c69 c70`

Every sentence stays word for word.

## The spine
- Tone watch, `TXT.V2_WORLD.watch` / `v2watch`: violet over rose sky, a coral key low in the west, plum fill, shadows lean violet and navy, never black. Night frames are blue violet night under cool LED streetlights, never a black field. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: a Flock lens that is recording. On this frame: one small far lens still lit on a state road beyond the sign (illustrative); the near pole is dark. Never anywhere else, never a label, never on type.
- The one pole: the kit plate_reader (Falcon), black pole, dual solar panels, no logo. The one car: silver blue sedan CH.CAR. Streetlights are always cool LED (CH.LED).
- Palette: Austin chalk limestone #EDE6D6, Blackland clay, live oak and cedar elm olive, TxDOT sign green #1E6B4A, plum leaned asphalt #4A3C55, bead white paint #F4F1EA, sunset red granite #9A3B2A only at the Capitol.
- Honesty: no Flock logo or lettering; no likeness of a real person (the chief and the lieutenant are never drawn as likenesses); no legible plate number or text in the art; numerals go in DOM pills from FIG; never tie the governor's pause or the comptroller's ban to the chief's decision; no camera location in Round Rock is claimed as a real address.

## The neighbours
- frame 8: THE CAPITOL. Know Five plate reader bills had been filed as of December 4th. One from Austin to Round Rock state Rep. John Bucy would bar law enforcement use altogether. Picture: A numeral 5 about 6 m tall cut from sunset red granite, standing on the Congress Avenue median at 11th Street, with the Texas Capitol lit at the end of the avenue 300 m behind. Render txthree.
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
