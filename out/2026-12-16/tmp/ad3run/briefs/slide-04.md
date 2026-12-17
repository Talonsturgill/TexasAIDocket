# Slide brief, frame 4 of 9, 2026-12-16 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-16/slides`, your file `out/2026-12-16/slides/slide-04.html`
- your private render dir: `out/2026-12-16/work/render-04`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-16/slides --out-dir out/2026-12-16/work/render-04 --only 4`. Never render into `out/2026-12-16/render`.
- concepts: `out/2026-12-16/briefs/slide-04.concepts.md` (three concepts, your pick and why)
- the spine chassis: `assets/js/deck/2026-12-16-darklens-bespoke.js` (global `CH`). It declares tone watch, light az -70 el 14 (a low coral key from the west), sky preset v2watch, accent #E0956A. It builds one kit model the kit lacks: `grant_tag` (options w, h, a small unlettered brass grant plate). It exposes `CH.POLE` (the one Falcon: `K.make('plate_reader', Object.assign({}, CH.POLE, {state:'on'|'off'}))`, its `userData.lens` is the lens mesh), `CH.CAR` (the one sedan, silver blue: `K.make('sedan', CH.CAR)`), `CH.ACCENT`, `CH.accentMat()` (assign it to a recording lens only), `CH.DARK_LENS`, palette constants `CH.LIMESTONE CH.GRANITE CH.SIGN_GREEN CH.ASPHALT CH.PAINT CH.CLAY CH.OLIVE CH.LED`, and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.lampGlow`, `CH.rig`, `CH.put`, `CH.leader`. Call `CH.installKit(K, THREE, TXT)` once after initKit (CH.boot does it). A shipped bespoke slide for file shape: `runs/carousel/2026-12-15/slides/slide-03.html` (copy the shape, never the picture).

## The beat
THE MEMORY. Feel A week, then nothing. Know Round Rock kept plate data seven days, after its safeguards grew to include audits, limited access and restrictive search rules. c57 c60 c74. Figure: Seven fresh bars, with n read from figures.json and the remaining bars passed as `bare`. The dek says each bar stands for one day kept.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
A continental crosswalk at a Round Rock intersection, 0.6 m bars 3 m long, shot at 40 cm off the asphalt. The front tyre of the silver blue sedan is stopped at the stop bar on the right edge. Seven bars are fresh bead white thermoplastic with slumped shoulders lit by a raking coral key. Every bar beyond is a grey ghost in a dark grinder scar, which is what removal leaves. K.make('crosswalk', { n: 12, wear: 'fresh', bare: [7, 8, 9, 10, 11] }), with the bare indices computed from the figure. K.make('pavement_marker') at the lane line. A partial K.make('sedan') wheel at the right edge with TXT.contact. TXT.ground asphalt with aggregate bump. The world is watch at last colour. Camera at 0.4 m, 24 mm, raked low along the bars, with the key at 6 degrees elevation from the side so every bar edge casts. Render route suggested: txthree. Bleeds: left, bottom, right. THIS IS THE HARDEST FRAME.

Type place suggested: BESPOKE: the crosswalk runs into the frame from the bottom edge. Seven lit bars fill the lower half, the ghosts fade up into the top third, and the headline sits on the dark asphalt between the ghosts. (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The memory`
- counter: `04 / 09`
- headline (verbatim): `Round Rock kept its plate data for only seven days`
- dek (verbatim): `Its safeguards came to include routine audits, limited access and restrictive search rules. Each fresh bar stands for one day kept.`
- labels: ["7 days kept"]
- claim ids (the `src` furniture): `c74 c57 c60`

Every sentence stays word for word.

## The spine
- Tone watch, `TXT.V2_WORLD.watch` / `v2watch`: violet over rose sky, a coral key low in the west, plum fill, shadows lean violet and navy, never black. Night frames are blue violet night under cool LED streetlights, never a black field. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: a Flock lens that is recording. On this frame: none on this frame; the accent is ABSENT. Never anywhere else, never a label, never on type.
- The one pole: the kit plate_reader (Falcon), black pole, dual solar panels, no logo. The one car: silver blue sedan CH.CAR. Streetlights are always cool LED (CH.LED).
- Palette: Austin chalk limestone #EDE6D6, Blackland clay, live oak and cedar elm olive, TxDOT sign green #1E6B4A, plum leaned asphalt #4A3C55, bead white paint #F4F1EA, sunset red granite #9A3B2A only at the Capitol.
- Honesty: no Flock logo or lettering; no likeness of a real person (the chief and the lieutenant are never drawn as likenesses); no legible plate number or text in the art; numerals go in DOM pills from FIG; never tie the governor's pause or the comptroller's ban to the chief's decision; no camera location in Round Rock is claimed as a real address.

## The neighbours
- frame 3: THE COUNT. Know A Motor Vehicle Crime Prevention Authority grant paid for 30 of the 63 cameras, and that authority is a TxDMV division. Picture: 63 Falcon camera heads seen from straight above, each a pair of 21.25 by 28 in solar panels on an aluminium bracket, set at true proportion in a 9 by 7 grid on a dark violet anodised plate. Render txbench.
- frame 5: THE PERSON. Know The Tribune reports a lieutenant searched for and released images of its reporter's car, and that an internal review found this against policy and led to discipline. Picture: A man of about 1.8 m standing beside his parked sedan at a Round Rock curb under a Falcon pole and an LED streetlight, seen from behind and to one side as he looks up at the lens. Render txthree.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 15 explainer: a driverless truck cab, an empty air ride seat, interstate concrete, machined aluminium columns. Dec 11 wonder: wildfire, drones, an unmarked helicopter over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand.

## The figures (window.FIG, exactly)
`{"retention_days": 7}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the accent appears only as described above, and only as a recording lens
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
