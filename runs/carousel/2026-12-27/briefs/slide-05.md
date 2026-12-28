# Slide brief, frame 5 of 9, 2026-12-27 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: a Texas public hospital keeps somebody on duty to watch its AI after it is switched on, and that is how two problems were caught.

## Paths
- slides dir: `out/2026-12-27/slides`, your file `out/2026-12-27/slides/slide-05.html`
- your private render dir: `out/2026-12-27/work/render-05`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-27/slides --render-dir out/2026-12-27/work/render-05 --nn 05`. Never render into `out/2026-12-27/render`.
- concepts: `runs/carousel/2026-12-27/briefs/slide-05.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-27/work/notes-05.md`
- scratch only inside `out/2026-12-27/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-27-poolguard-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone watch, light az -62 el 16, sky v2watch, accent #4FC79A. Shared kit models installed by `CH.boot`: `lifeguard_chair`, `pool_ring`, `child`. Colour names: CH.WATER CH.DEEP CH.DECK CH.TILE CH.CORAL CH.SUN CH.PLUM CH.PAINT CH.GUARD_RED CH.WOOD CH.RINGS CH.ACCENT CH.accentMat(). Helpers: CH.boot CH.stage CH.rig CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it. A working minimal slide on this spine: `out/2026-12-27/work/kit/slide-01.html` and its render `out/2026-12-27/work/kit/r/slide-01.png`. A shipped bespoke slide for file shape: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: TXT.contact and TXT.ground scatter pebbles beside objects, which is wrong on a pool deck, a porch or indoors, so turn that off or hide it there. The v2watch key turns everything pink, so give surfaces their own strong local colour and turn the key a little warmer or brighter where the picture needs it.

## The beat
They could turn it off, and they did.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: an open breaker panel on a painted brick garage wall, one breaker thrown to off with a green tag tied to it, a hand still on it, the rest on
- shot: CLOSE, eye level, three quarter from the left, the panel large
- largest object and how it is modelled: the breaker panel, powder coated steel with a satin sheen and scuffed worn edges under a warm raking window light, its door open on the hinge, black moulded plastic toggles with real throw, screws and copper glimpsed, a contact shadow on the brick
- how to build it: Build the panel in your file at true scale (0.36 by 0.75 m). Exactly FIG.suspended_tools breaker is thrown to off, and it alone carries the accent: a CH.ACCENT tag tied on with string and its toggle. Do NOT draw 19 breakers (say 12 or 24). Kit person's hand (handDetail high) or a gloved hand on the breaker. The wall is a saturated painted colour, coral, teal or violet, with real brick relief.
- technique: txthree. Everybody has thrown a breaker. It says off, safely, and back on later.
- type seat suggested: the painted wall beside or above the panel
- hard notes: No legible text on tags or labels. One breaker off, asserted. The hand must look like a hand or be left out.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The fix`
- counter: `05 / 09`
- headline (verbatim): `They switched it off and fixed it`
- dek (verbatim): `Parkland suspended the tool, called in the developer and made a fix. Then it turned the tool back on.`
- labels: []
- claim ids (the `src` furniture): `c7 c10`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone watch: a vivid dusk, violet over rose under a coral key. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.watch` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy and violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal_open #4FC79A, means exactly: an AI tool that Parkland's monitoring caught. It appears only on that, never on anything else, and never as a label. It IS on this frame, under eight percent of it.
- Honesty: no logo, no brand, no legible text in the art, no likeness of a real person or of the real hospital. Numerals only in DOM type from the copy. Nobody is hurt or sad: no harm is on the record.

## The neighbours
- frame 4: The answer to the cover. The chair is not empty. A person is looking. Picture: a lifeguard seen from behind and below, up in the lifeguard_chair, leaning forward and pointing, with a hospital tower beyond whose windows are lit, exactly 983 of them. Type: the sunset sky beside the guard
- frame 6: Wrong size. A smile first and then the point lands. Picture: a small child's bare legs standing in a grown up's enormous cowboy boots on a sunlit wooden porch, cropped above the knee. Type: the porch wall or soft yard to one side or above
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 16: curb pole and camera heads, crosswalk of fresh and ground off bars (frame 4), kitchen window, granite numeral, city limit sign. Dec 17: aerial car lot, plates, striping. Dec 22: clinic corridor, four shadows, carpet with shoe prints, doorways, shirts on pegs. Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach at golden hour, cylinders, hook board with hard hats, page in the sand, tiles, pilings in surf, mailbox, gate.

## The figures (window.FIG, exactly)
`{"suspended_tools": 1}`
Every count, height or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and the picture says its beat without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
