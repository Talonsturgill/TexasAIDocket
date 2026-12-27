# Slide brief, frame 9 of 9, 2026-12-26 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: what SpaceX PRESENTED to Starbase is bigger than what the approved agreements REQUIRE. Hollow means presented, set concrete capped in yellow means required.

## Paths
- slides dir: `out/2026-12-26/slides`, your file `out/2026-12-26/slides/slide-09.html`
- your private render dir: `out/2026-12-26/work/render-09`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-26/slides --render-dir out/2026-12-26/work/render-09 --nn 09`. Never render into `out/2026-12-26/render`.
- concepts: `runs/carousel/2026-12-26/briefs/slide-09.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-26/work/notes-09.md`
- scratch only inside `out/2026-12-26/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-26-pourline-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone wonder, light az -50 el 20, sky v2wonder, accent #FFCC00. Shared kit models installed by `CH.boot`: `form_tower`, `precast_pile`, `test_cylinder`. Shared helpers: `CH.sea` (Gulf water with swell, foam and depth colour), `CH.beach` (sand with a wet, mirroring swash band), `CH.castConcrete`, `CH.plywood`, `CH.rebar`, plus `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it. A shipped bespoke slide for file shape: `runs/carousel/2026-12-25/slides/slide-06.html` (copy the shape, never the picture).

## The beat
The next piling is in the air. It is not down yet.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a yellow capped precast piling hanging from a barge crane's hook over calm turquoise water at last light, its foot a hand above its own reflection, rings of ripples below where it dripped, the empty form tower of slide 1 tiny on the far shore
- shot: WIDE, from the water at 1.5 m, the piling half the frame height and off centre, the low sun behind and to one side
- largest object and how it is modelled: the hanging precast piling, warm board formed concrete with a tide stained foot, rim lit by the low sun, slings, shackles and hook block, water sheeting off it, crane boom lattice cropped by the frame edge, barge deck corner with fenders
- technique: txthree. A payment that is due and not yet made is a pile that is lifted and not yet driven.
- type seat suggested: in the open sky or on the calm water opposite the piling
- hard notes: Do not show any other piling already driven, no claim says the first payment was made. No name on barge or crane.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `Next on the page`
- counter: `09 / 09`
- headline (verbatim): `$25,000,000 is due May 31st, 2027`
- dek (verbatim): `Notice of termination before June 1st, 2027 releases SpaceX from it. What would you want required if this were your city?`
- labels: []
- claim ids (the `src` furniture): `c8 c21`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone wonder. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.wonder` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy and violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black. CONCRETE GOES GREY FAST: keep it warm (#D9C3A0 family) in golden light and let water, sky, sand and paint carry colour.
- THE ACCENT, pile_cap_yellow #FFCC00, means exactly: an amount the approved agreements require of SpaceX. It appears only on that, never on anything else, and never as a label for something presented.
- Honesty: no logo, no brand, no rocket, no legible text in the art, no likeness of a real person, no project building. Numerals only in DOM type from the copy.

## The neighbours
- frame 8: What a homeowner should know. The bill still has all three lines tonight. Picture: a property tax statement standing out of an open brick mailbox on a coastal street, three ruled rows of greeked print, two rows in solid ink and the city row crossed by one loose graphite pencil stroke, a pencil tucked behind it, a stucco house and palms soft behind. Type: wherever the soft street leaves quiet, a side or the foot
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Nov 11 (this same item): green city limit sign at dusk, tidal flats aerial with a tract square, stacked cube blocks, survey lath and stakes, a gas unit on dark flats, an empty hearing room, a lectern microphone.
- Dec 16: curb pole and camera heads, crosswalk, kitchen window, granite numeral. Dec 17: aerial car lot, plates, striping. Dec 22: clinic corridor, workstation cart. Dec 23: microscope, slides, tally counter, folders. Dec 25: exam room, tape strips, desk with paper piles, caliche road and lit metal building, monitor, clinic models, steel plate, ambulance, glass door.

## The figures (window.FIG, exactly)
`{"payment_second": 25000000}`
Every count, height or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and reads without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
