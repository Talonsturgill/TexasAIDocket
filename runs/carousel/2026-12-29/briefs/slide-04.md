# Slide brief, frame 4 of 9, 2026-12-29 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: Jaxsen Day, a UT Austin doctoral student with low vision, built an AI workflow so research papers could be read aloud to him properly, and UT is scaling it into ClearDay because the papers themselves were the problem.

## Paths
- slides dir: `out/2026-12-29/slides`, your file `out/2026-12-29/slides/slide-04.html`
- your private render dir: `out/2026-12-29/work/render-04`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-29/slides --render-dir out/2026-12-29/work/render-04 --nn 04`. Never render into `out/2026-12-29/render`.
- concepts: `runs/carousel/2026-12-29/briefs/slide-04.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-29/work/notes-04.md`
- scratch only inside `out/2026-12-29/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-29-readingroom-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone people, light az -52 el 24, sky v2people, accent #19E3C2. Shared models installed by `CH.boot` and made with `K.make`: `research_page` (layout two, scramble, half, html, easy or keep), `enlarged_sheet`, `oversized_desk`, `brick_laptop`, `headphones`, `rubber_stamp`, `smartphone`, `bankers_lamp` (lod "low" for the far ones). Colour names CH.PAPER INKBAR PECAN OAK LIMESTONE CHALK TERRACOTTA PLUM BRASS TEAL CORAL MUSTARD EMERALD CHARCOAL PUTTY. Helpers include CH.wood CH.woodMat CH.pageBars CH.pageTex CH.stampMark CH.coil CH.rb CH.lathe CH.tubeOf CH.accentMat CH.boot CH.stage CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it.
- working kit tests on this spine: `out/2026-12-29/work/kit/slides/slide-01.html` to `slide-04.html`, renders in `out/2026-12-29/work/kit/r/`. Flat test shots, beat them by a mile. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White paper clips under a strong key, so keep a shaded side on anything white. The headphones' cord starts slightly off the cup, so hide that join or route your own. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
Let a reader follow with one finger exactly how a page turns to nonsense.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a two column page carved in cream limestone, a bright copper wire strung on brass pins running line by line straight across both columns and back, crossing the gutter every time
- shot: CLOSE and raked, or a plan relief, the tablet bleeding off at least two edges so the bars are as thick as a thumb
- world: material, a stone tablet on a deep oxblood or teal ground under one hard low key
- largest object and how it is modelled: a page carved as a cream limestone tablet with two columns of raised chiselled bars and a bright copper wire on brass pins zigzagging straight across both, tarnish and warm specular on the metal, long raking shadows
- how to build it: TXBENCH.relief with measured heights, or txthree with CH.page geometry. The wire's points come from the same bar layout, FIG.columns columns.
- why: The wrong path is a thing you can trace, so nobody needs the word OCR.
- type seat suggested: the uncarved head margin of the tablet or the coloured ground beside it
- hard notes: Exactly FIG.columns columns. The wire crosses the gutter on every line it reaches. No letters.

What the judges have marked down on every recent deck: a row of small things in a thin band, a flat empty field holding the type, a kit figure seen small and from behind, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `What goes wrong`
- counter: `04 / 09`
- headline (verbatim): `Two columns, read as one`
- dek (verbatim): `OpenAI's page says Texas State sent him scanned pages without text recognition. He learned the software himself and saw the reading order scramble. The copper wire here jumps across the two columns on every line.`
- labels: []
- claim ids (the `src` furniture): `c27`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone people: warm, close, golden, saturated, apricot and coral and terracotta light against violet shade. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.people` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal aqua #19E3C2, means exactly: a page built for a screen reader to read. It appears only on that, and never as a label. It is NOT on this frame. Keep every teal, green and mint here clearly away from that hue.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy. Disability is never drawn as pitiful, and never with a wheelchair or eye symbol.

## The neighbours
- frame 3: a huge monitor seen from a hand's width away, its search results standing off the glass as thick rounded slabs, the top slab a different colour and rhythm from all the rest, a round magnifier lens on an arm bending one row until it swells. Shot: MACRO, raked about 35 degrees along the glass, the near slabs enormous and the far ones falling away. Type: the lower third on the desk or the plain dim margin of the glass
- frame 5: a long limestone hall hung with one hundred pages on sagging lines like washing, 75 dark and scrambled, 22 half in order, 3 clean cream sheets hung from aqua pegs, one of the three right by the lens. Shot: WIDE from inside the lines, eye about 1.2 m, a wide lens down the diagonal, the nearest page a third of the frame. Type: the pale floor in the lower third or a clean run of upper wall
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, page in the sand, tiles, pilings, mailbox, gate. Dec 27: city pool, patchwork quilt, street lamps, hospital tower, breaker switches, boots, door frame, binders, lifeguard stands, coin jar. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock.

## The figures (window.FIG, exactly)
`{"columns": 2}`
Every count drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text, and the count drawn matches FIG
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
