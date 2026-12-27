# Slide brief, frame 5 of 9, 2026-12-26 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: what SpaceX PRESENTED to Starbase is bigger than what the approved agreements REQUIRE. Hollow means presented, set concrete capped in yellow means required.

## Paths
- slides dir: `out/2026-12-26/slides`, your file `out/2026-12-26/slides/slide-05.html`
- your private render dir: `out/2026-12-26/work/render-05`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-26/slides --render-dir out/2026-12-26/work/render-05 --nn 05`. Never render into `out/2026-12-26/render`.
- concepts: `runs/carousel/2026-12-26/briefs/slide-05.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-26/work/notes-05.md`
- scratch only inside `out/2026-12-26/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-26-pourline-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone wonder, light az -50 el 20, sky v2wonder, accent #FFCC00. Shared kit models installed by `CH.boot`: `form_tower`, `precast_pile`, `test_cylinder`. Shared helpers: `CH.sea` (Gulf water with swell, foam and depth colour), `CH.beach` (sand with a wet, mirroring swash band), `CH.castConcrete`, `CH.plywood`, `CH.rebar`, plus `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it. A shipped bespoke slide for file shape: `runs/carousel/2026-12-25/slides/slide-06.html` (copy the shape, never the picture).

## The beat
Twenty five years, two methods, one result for the city tax.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: 25 glazed Saltillo and Talavera style tiles laid in mortar on a terrace by the Gulf, one per year from 2027 to 2051, the first figures.abate_years in deep cobalt glaze and the next figures.grant_only_years in turquoise glaze, terracotta edges showing, a trowel on the fresh mortar at the edge
- shot: CLOSE, raked three quarter from about 3.4 m at 28 degrees down, the terrace curb, the beach and the surf behind the tile field
- largest object and how it is modelled: the tile field, glossy glaze over terracotta clay under a raking key, 25 hand made tiles with pillowed edges, pooled crackle glaze, terracotta rims and sanded grout with real height
- technique: txthree. A tile per year is a calendar you can count, and a change of glaze is a change of method.
- type seat suggested: centred high over the surf and the sand, above the tile field
- hard notes: Plain glazes only, no lettering and no invented motif that reads as a logo. No yellow anywhere, what SpaceX gets is not what it owes.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `What SpaceX gets`
- counter: `05 / 09`
- headline (verbatim): `10 years abated, grants through 2051`
- dek (verbatim): `City property tax on its buildings and equipment is 100 percent abated from 2027 through 2036. Yearly city grants tied to the tax it pays run from 2027 through 2051.`
- labels: ["To 2036", "To 2051"]
- claim ids (the `src` furniture): `c4 c70 c15`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone wonder. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.wonder` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy and violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black. CONCRETE GOES GREY FAST: keep it warm (#D9C3A0 family) in golden light and let water, sky, sand and paint carry colour.
- THE ACCENT, pile_cap_yellow #FFCC00, means exactly: an amount the approved agreements require of SpaceX. It appears only on that, never on anything else, and never as a label for something presented.
- Honesty: no logo, no brand, no rocket, no legible text in the art, no likeness of a real person, no project building. Numerals only in DOM type from the copy.

## The neighbours
- frame 4: The one sentence a Texan should find in any deal. Picture: a stapled letter size agreement lying on sand inside an empty square of plywood formwork, held down by a length of rebar, the onshore wind lifting its corner, one line of greeked text underlined by a carpenter's pencil lying beside it. Type: on the clean sand above or below the page, never on the paper
- frame 6: THE SHOWSTOPPER. Twenty five years of money as one line of pilings walking out to sea. Picture: 26 square precast concrete pilings in one line from the beach out through turquoise surf toward the Gulf horizon, each one's height above the water set by its payment, the second visibly taller, the third dropping back, then a slow climb to the last, every cap painted yellow, breakers wrapping them, wet sand mirroring the near ones. Type: in the sky, upper right or upper left, opposite the near pilings
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Nov 11 (this same item): green city limit sign at dusk, tidal flats aerial with a tract square, stacked cube blocks, survey lath and stakes, a gas unit on dark flats, an empty hearing room, a lectern microphone.
- Dec 16: curb pole and camera heads, crosswalk, kitchen window, granite numeral. Dec 17: aerial car lot, plates, striping. Dec 22: clinic corridor, workstation cart. Dec 23: microscope, slides, tally counter, folders. Dec 25: exam room, tape strips, desk with paper piles, caliche road and lit metal building, monitor, clinic models, steel plate, ambulance, glass door.

## The figures (window.FIG, exactly)
`{"deal_years": 25, "abate_years": 10, "grant_only_years": 15}`
Every count, height or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and reads without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
