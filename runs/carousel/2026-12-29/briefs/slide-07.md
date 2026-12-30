# Slide brief, frame 7 of 9, 2026-12-29 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: Jaxsen Day, a UT Austin doctoral student with low vision, built an AI workflow so research papers could be read aloud to him properly, and UT is scaling it into ClearDay because the papers themselves were the problem.

## Paths
- slides dir: `out/2026-12-29/slides`, your file `out/2026-12-29/slides/slide-07.html`
- your private render dir: `out/2026-12-29/work/render-07`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-29/slides --render-dir out/2026-12-29/work/render-07 --nn 07`. Never render into `out/2026-12-29/render`.
- concepts: `runs/carousel/2026-12-29/briefs/slide-07.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-29/work/notes-07.md`
- scratch only inside `out/2026-12-29/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-29-readingroom-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone people, light az -52 el 24, sky v2people, accent #19E3C2. Shared models installed by `CH.boot` and made with `K.make`: `research_page` (layout two, scramble, half, html, easy or keep), `enlarged_sheet`, `oversized_desk`, `brick_laptop`, `headphones`, `rubber_stamp`, `smartphone`, `bankers_lamp` (lod "low" for the far ones). Colour names CH.PAPER INKBAR PECAN OAK LIMESTONE CHALK TERRACOTTA PLUM BRASS TEAL CORAL MUSTARD EMERALD CHARCOAL PUTTY. Helpers include CH.wood CH.woodMat CH.pageBars CH.pageTex CH.stampMark CH.coil CH.rb CH.lathe CH.tubeOf CH.accentMat CH.boot CH.stage CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it.
- working kit tests on this spine: `out/2026-12-29/work/kit/slides/slide-01.html` to `slide-04.html`, renders in `out/2026-12-29/work/kit/r/`. Flat test shots, beat them by a mile. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White paper clips under a strong key, so keep a shaded side on anything white. The headphones' cord starts slightly off the cup, so hide that join or route your own. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
The fix, shown as a thing that happens on a desk. One messy photo in, three clean pages out.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a whiteboard crowded with colourful marker scrawl filling the back, a phone propped at the front holding a photo of that same scrawl, and three crisp pages standing up from the desk beside it like open cards, each laid out differently
- shot: MEDIUM, desk height, eye about 1.15 m, the three pages across the middle of the frame and large, the whiteboard behind them
- world: interior, a faculty office by day, teal wall, coral and yellow and green marker, window sun from the right
- largest object and how it is modelled: three standing pages in front of the whiteboard, each a different shape of the same content with a glowing aqua edge, thick card stock with soft cast shadows, a phone lying at their feet
- how to build it: CH model smartphone (pass a canvas texture of your scrawl), CH.page with layout html, easy and keep, K.make desk. Build the whiteboard in your file with an aluminium frame, tray and ghosting.
- why: A photo of a whiteboard is the hardest thing you could hand a screen reader, so it is the best before picture.
- type seat suggested: the whiteboard's own wiped clean area
- hard notes: Exactly FIG.outputs pages. The scrawl is loops, arrows and boxes with no legible letters or digits. The three DOM labels sit at the three pages with CH.pin, never on each other. No robot, no sparkle, no logo.

What the judges have marked down on every recent deck: a row of small things in a thin band, a flat empty field holding the type, a kit figure seen small and from behind, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The tool`
- counter: `07 / 09`
- headline (verbatim): `One upload comes back three ways`
- dek (verbatim): `UT is scaling Day's workflow into ClearDay. Give it an academic PDF or a whiteboard photo and it returns HTML, an Easy-Read PDF or a PDF that keeps its layout. UT says it works best with academic articles today.`
- labels: ["HTML", "Easy-Read", "Layout kept"] set as accent-free pills with CH.pin, each beside its own page
- claim ids (the `src` furniture): `c13 c22 c23 c24`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone people: warm, close, golden, saturated, apricot and coral and terracotta light against violet shade. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.people` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal aqua #19E3C2, means exactly: a page built for a screen reader to read. It appears only on that, and never as a label. It IS on this frame, at least half a percent and under eight percent of it, unlit so the grade keeps its hue (CH.accentMat, or the glow and edge options of research_page).
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy. Disability is never drawn as pitiful, and never with a wheelchair or eye symbol.

## The neighbours
- frame 6: a big rubber stamp hovering over a proof sheet of twenty small colourful charts, nineteen already thumped with the same plum block, one bright chart still showing under the stamp's shadow. Shot: AERIAL, close from above at about 45 degrees down, a short lens near the stamp so it looms over the sheet. Type: the blotter above the sheet or the sheet's blank head margin
- frame 8: a sunny campus walk where a limestone ramp climbs beside old stone steps, paved almost to the top, its last four rows still bare sand between string lines, a mallet and a waiting stack of pavers at the edge. Shot: WIDE and low from the foot of the ramp, eye about 0.7 m, the ramp running away from the lens and filling the lower two thirds. Type: the open blue sky
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, page in the sand, tiles, pilings, mailbox, gate. Dec 27: city pool, patchwork quilt, street lamps, hospital tower, breaker switches, boots, door frame, binders, lifeguard stands, coin jar. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock.

## The figures (window.FIG, exactly)
`{"outputs": 3}`
Every count drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text, and the count drawn matches FIG
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
