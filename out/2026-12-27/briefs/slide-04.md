# Slide brief, frame 4 of 9, 2026-12-27 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: a Texas public hospital keeps somebody on duty to watch its AI after it is switched on, and that is how two problems were caught.

## Paths
- slides dir: `out/2026-12-27/slides`, your file `out/2026-12-27/slides/slide-04.html`
- your private render dir: `out/2026-12-27/work/render-04`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-27/slides --render-dir out/2026-12-27/work/render-04 --nn 04`. Never render into `out/2026-12-27/render`.
- concepts: `runs/carousel/2026-12-27/briefs/slide-04.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-27/work/notes-04.md`
- scratch only inside `out/2026-12-27/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-27-poolguard-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone watch, light az -62 el 16, sky v2watch, accent #4FC79A. Shared kit models installed by `CH.boot`: `lifeguard_chair`, `pool_ring`, `child`. Colour names: CH.WATER CH.DEEP CH.DECK CH.TILE CH.CORAL CH.SUN CH.PLUM CH.PAINT CH.GUARD_RED CH.WOOD CH.RINGS CH.ACCENT CH.accentMat(). Helpers: CH.boot CH.stage CH.rig CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it. A working minimal slide on this spine: `out/2026-12-27/work/kit/slide-01.html` and its render `out/2026-12-27/work/kit/r/slide-01.png`. A shipped bespoke slide for file shape: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: TXT.contact and TXT.ground scatter pebbles beside objects, which is wrong on a pool deck, a porch or indoors, so turn that off or hide it there. The v2watch key turns everything pink, so give surfaces their own strong local colour and turn the key a little warmer or brighter where the picture needs it.

## The beat
The answer to the cover. The chair is not empty. A person is looking.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a lifeguard seen from behind and below, up in the lifeguard_chair, leaning forward and pointing, with a hospital tower beyond whose windows are lit, exactly 983 of them
- shot: MEDIUM, low from behind the chair, the guard large against the sunset, the lit tower across the background
- largest object and how it is modelled: the lifeguard, a kit person in a red guard shirt and shorts or trousers, a wide sun hat or visor and a whistle cord, rim lit by the coral sun, hands and pose clearly alert
- how to build it: Kit: lifeguard_chair (umbrella null or closed so the guard is clear), person with role resident (not worker, no vest, no hard hat), pose point or sit_drive with hands placed, sat at the chair's seat height (the seat is at y 1.93; a sit pose's chair height is about 0.47 so lift the person about 1.45). The tower is a generic slab you build with exactly FIG.beds small emissive windows (InstancedMesh, count asserted), never a likeness of the real hospital and with no sign.
- technique: txthree. One person leaning forward says watching faster than any screen of charts.
- type seat suggested: the sunset sky beside the guard
- hard notes: 983 window instances asserted in code. The guard must read as a lifeguard at 432 px. A different camera, light and crop from frame 1: no wide pool, no rings.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The catch`
- counter: `04 / 09`
- headline (verbatim): `Somebody was on duty and saw it`
- dek (verbatim): `Parkland checks its AI after it goes live, and that is how the change was caught. Each lit window is one of its 983 licensed beds.`
- labels: []
- claim ids (the `src` furniture): `c1 c6 c8`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone watch: a vivid dusk, violet over rose under a coral key. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.watch` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy and violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal_open #4FC79A, means exactly: an AI tool that Parkland's monitoring caught. It appears only on that, never on anything else, and never as a label. It is NOT on this frame. Keep every green clearly away from it (blue green, olive or violet), so nothing here reads as the accent.
- Honesty: no logo, no brand, no legible text in the art, no likeness of a real person or of the real hospital. Numerals only in DOM type from the copy. Nobody is hurt or sad: no harm is on the record.

## The neighbours
- frame 3: Something changed and nothing announced it. One light is a different colour. Picture: a row of street lamps down a Dallas neighbourhood street at blue dusk, all burning warm except one that has turned signal green. Type: the dusk sky at the top or the side the arms leave open
- frame 5: They could turn it off, and they did. Picture: an open breaker panel on a painted brick garage wall, one breaker thrown to off with a green tag tied to it, a hand still on it, the rest on. Type: the painted wall beside or above the panel
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 16: curb pole and camera heads, crosswalk of fresh and ground off bars (frame 4), kitchen window, granite numeral, city limit sign. Dec 17: aerial car lot, plates, striping. Dec 22: clinic corridor, four shadows, carpet with shoe prints, doorways, shirts on pegs. Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach at golden hour, cylinders, hook board with hard hats, page in the sand, tiles, pilings in surf, mailbox, gate.

## The figures (window.FIG, exactly)
`{"beds": 983}`
Every count, height or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and the picture says its beat without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
