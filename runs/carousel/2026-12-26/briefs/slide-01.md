# Slide brief, frame 1 of 9, 2026-12-26 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: what SpaceX PRESENTED to Starbase is bigger than what the approved agreements REQUIRE. Hollow means presented, set concrete capped in yellow means required.

## Paths
- slides dir: `out/2026-12-26/slides`, your file `out/2026-12-26/slides/slide-01.html`
- your private render dir: `out/2026-12-26/work/render-01`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-26/slides --render-dir out/2026-12-26/work/render-01 --nn 01`. Never render into `out/2026-12-26/render`.
- concepts: `runs/carousel/2026-12-26/briefs/slide-01.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-26/work/notes-01.md`
- scratch only inside `out/2026-12-26/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-26-pourline-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone wonder, light az -50 el 20, sky v2wonder, accent #FFCC00. Shared kit models installed by `CH.boot`: `form_tower`, `precast_pile`, `test_cylinder`. Shared helpers: `CH.sea` (Gulf water with swell, foam and depth colour), `CH.beach` (sand with a wet, mirroring swash band), `CH.castConcrete`, `CH.plywood`, `CH.rebar`, plus `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it. A shipped bespoke slide for file shape: `runs/carousel/2026-12-25/slides/slide-06.html` (copy the shape, never the picture).

## The beat
Stop the thumb. The whole empty form is what was presented. The concrete in the bottom of it is what is required. The reader senses the answer and swipes for the number.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a 24 m tall column of rusty rebar cage and open plywood formwork on Boca Chica sand flats, concrete poured only to figures.pour_ratio of its height, the cast top face painted pile cap yellow, the empty cage rising into a cobalt sky over a peach horizon, two palms small beside it
- shot: WIDE, low three quarter from about 26 m, eye 1.4 m, the tower two thirds of the frame height, 32 mm lens
- largest object and how it is modelled: the form tower, rusty steel and weathered plywood in golden side light, rebar verticals and ties, plywood panels with steel walers and snap ties, board marked warm concrete below the pour line, sand drift and contact at the foot
- technique: txthree. A form with too little concrete in it is said against done, readable with no words.
- type seat suggested: top left in the cobalt sky beside the empty cage
- hard notes: It must read as a measure and never as SpaceX's project: no crane, no site trailer, no workers. Do not print $5 billion anywhere on this frame, the answer waits for slide 2. Hollow is waiting, never derelict.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `Starbase, Cameron County`
- counter: `01 / 09`
- headline (verbatim): `SpaceX presented $24 billion. What is required?`
- dek (verbatim): `Starbase's commission approved the tax deal 2 to 0 on December 9th. It covers a gas-fired power plant and a supercomputing facility. The tower is drawn to illustrate.`
- labels: []
- claim ids (the `src` furniture): `c1 c16 c28 c30`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone wonder. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.wonder` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy and violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black. CONCRETE GOES GREY FAST: keep it warm (#D9C3A0 family) in golden light and let water, sky, sand and paint carry colour.
- THE ACCENT, pile_cap_yellow #FFCC00, means exactly: an amount the approved agreements require of SpaceX. It appears only on that, never on anything else, and never as a label for something presented.
- Honesty: no logo, no brand, no rocket, no legible text in the art, no likeness of a real person, no project building. Numerals only in DOM type from the copy.

## The neighbours
- frame 2: The answer. Five of twenty four, countable in a second. Picture: 24 concrete test cylinder moulds standing in rows on a painted steel tailgate or a site bench: figures.required_bn of them are filled with real set concrete, capped yellow, the rest are clean empty translucent moulds. Type: lower third or a side column, wherever the bench is quiet
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Nov 11 (this same item): green city limit sign at dusk, tidal flats aerial with a tract square, stacked cube blocks, survey lath and stakes, a gas unit on dark flats, an empty hearing room, a lectern microphone.
- Dec 16: curb pole and camera heads, crosswalk, kitchen window, granite numeral. Dec 17: aerial car lot, plates, striping. Dec 22: clinic corridor, workstation cart. Dec 23: microscope, slides, tally counter, folders. Dec 25: exam room, tape strips, desk with paper piles, caliche road and lit metal building, monitor, clinic models, steel plate, ambulance, glass door.

## The figures (window.FIG, exactly)
`{"presented_bn": 24, "required_bn": 5, "pour_ratio": 0.2083}`
Every count, height or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and reads without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
