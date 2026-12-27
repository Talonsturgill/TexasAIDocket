# Slide brief, frame 6 of 9, 2026-12-26 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: what SpaceX PRESENTED to Starbase is bigger than what the approved agreements REQUIRE. Hollow means presented, set concrete capped in yellow means required.

## Paths
- slides dir: `out/2026-12-26/slides`, your file `out/2026-12-26/slides/slide-06.html`
- your private render dir: `out/2026-12-26/work/render-06`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-26/slides --render-dir out/2026-12-26/work/render-06 --nn 06`. Never render into `out/2026-12-26/render`.
- concepts: `runs/carousel/2026-12-26/briefs/slide-06.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-26/work/notes-06.md`
- scratch only inside `out/2026-12-26/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-26-pourline-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone wonder, light az -50 el 20, sky v2wonder, accent #FFCC00. Shared kit models installed by `CH.boot`: `form_tower`, `precast_pile`, `test_cylinder`. Shared helpers: `CH.sea` (Gulf water with swell, foam and depth colour), `CH.beach` (sand with a wet, mirroring swash band), `CH.castConcrete`, `CH.plywood`, `CH.rebar`, plus `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it. A shipped bespoke slide for file shape: `runs/carousel/2026-12-25/slides/slide-06.html` (copy the shape, never the picture).

## The beat
THE SHOWSTOPPER. Twenty five years of money as one line of pilings walking out to sea.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: 26 square precast concrete pilings in one line from the beach out through turquoise surf toward the Gulf horizon, each one's height above the water set by its payment, the second visibly taller, the third dropping back, then a slow climb to the last, every cap painted yellow, breakers wrapping them, wet sand mirroring the near ones
- shot: WIDE, from the beach a little above eye height looking along the line at about 35 degrees off its axis, so all 26 are seen and the near ones are big
- largest object and how it is modelled: the row of 26 pilings, chamfered precast concrete with form lines, golden side light and cast shadow on the water, tide stain, barnacles and foam collars, painted caps, in modelled surf with foam lace and wet sand reflections
- technique: txthree. A payment schedule is a row of things that arrive one at a time, and pilings into the surf give 25 years a horizon.
- type seat suggested: in the sky, upper right or upper left, opposite the near pilings
- hard notes: All 26 must be in frame and countable at full size. Heights are proportional from one waterline datum. State the scale in code. This is art_plan's hardest frame.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The payment schedule`
- counter: `06 / 09`
- headline (verbatim): `26 payments, $556,397,054 in all`
- dek (verbatim): `They start at $15,000,000 and end at $29,603,798 in 2051. Each piling stands as tall as its payment.`
- labels: []
- claim ids (the `src` furniture): `c14 c7 c13`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone wonder. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.wonder` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy and violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black. CONCRETE GOES GREY FAST: keep it warm (#D9C3A0 family) in golden light and let water, sky, sand and paint carry colour.
- THE ACCENT, pile_cap_yellow #FFCC00, means exactly: an amount the approved agreements require of SpaceX. It appears only on that, never on anything else, and never as a label for something presented.
- Honesty: no logo, no brand, no rocket, no legible text in the art, no likeness of a real person, no project building. Numerals only in DOM type from the copy.

## The neighbours
- frame 5: Twenty five years, two methods, one result for the city tax. Picture: 25 glazed Saltillo and Talavera style tiles laid in mortar on a terrace by the Gulf, one per year from 2027 to 2051, the first figures.abate_years in deep cobalt glaze and the next figures.grant_only_years in turquoise glaze, terracotta edges showing, a trowel on the fresh mortar at the edge. Type: centred high over the surf and the sand, above the tile field
- frame 7: What a homeowner should know. The bill still has all three lines tonight. Picture: a property tax statement standing out of an open brick mailbox on a coastal street, three ruled rows of greeked print, two rows in solid ink and the city row's figures written by hand in soft graphite pencil, a pencil resting at the end of the row, a stucco house and palms soft behind. Type: wherever the soft street leaves quiet, a side or the foot
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Nov 11 (this same item): green city limit sign at dusk, tidal flats aerial with a tract square, stacked cube blocks, survey lath and stakes, a gas unit on dark flats, an empty hearing room, a lectern microphone.
- Dec 16: curb pole and camera heads, crosswalk, kitchen window, granite numeral. Dec 17: aerial car lot, plates, striping. Dec 22: clinic corridor, workstation cart. Dec 23: microscope, slides, tally counter, folders. Dec 25: exam room, tape strips, desk with paper piles, caliche road and lit metal building, monitor, clinic models, steel plate, ambulance, glass door.

## The figures (window.FIG, exactly)
`{"payments": [["effective date", 15000000], ["2027", 25000000], ["2028", 15000000], ["2029", 15450000], ["2030", 15913500], ["2031", 16390905], ["2032", 16882632], ["2033", 17389111], ["2034", 17910784], ["2035", 18448108], ["2036", 19001551], ["2037", 19571598], ["2038", 20158746], ["2039", 20763508], ["2040", 21386413], ["2041", 22028006], ["2042", 22688846], ["2043", 23369511], ["2044", 24070597], ["2045", 24792714], ["2046", 25536496], ["2047", 26302591], ["2048", 27091669], ["2049", 27904419], ["2050", 28741551], ["2051", 29603798]], "payment_count": 26, "payment_total": 556397054}`
Every count, height or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and reads without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
