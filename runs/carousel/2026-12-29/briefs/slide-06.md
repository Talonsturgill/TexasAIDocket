# Slide brief, frame 6 of 9, 2026-12-29 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: Jaxsen Day, a UT Austin doctoral student with low vision, built an AI workflow so research papers could be read aloud to him properly, and UT is scaling it into ClearDay because the papers themselves were the problem.

## Paths
- slides dir: `out/2026-12-29/slides`, your file `out/2026-12-29/slides/slide-06.html`
- your private render dir: `out/2026-12-29/work/render-06`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-29/slides --render-dir out/2026-12-29/work/render-06 --nn 06`. Never render into `out/2026-12-29/render`.
- concepts: `runs/carousel/2026-12-29/briefs/slide-06.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-29/work/notes-06.md`
- scratch only inside `out/2026-12-29/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-29-readingroom-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone people, light az -52 el 24, sky v2people, accent #19E3C2. Shared models installed by `CH.boot` and made with `K.make`: `research_page` (layout two, scramble, half, html, easy or keep), `enlarged_sheet`, `oversized_desk`, `brick_laptop`, `headphones`, `rubber_stamp`, `smartphone`, `bankers_lamp` (lod "low" for the far ones). Colour names CH.PAPER INKBAR PECAN OAK LIMESTONE CHALK TERRACOTTA PLUM BRASS TEAL CORAL MUSTARD EMERALD CHARCOAL PUTTY. Helpers include CH.wood CH.woodMat CH.pageBars CH.pageTex CH.stampMark CH.coil CH.rb CH.lathe CH.tubeOf CH.accentMat CH.boot CH.stage CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it.
- working kit tests on this spine: `out/2026-12-29/work/kit/slides/slide-01.html` to `slide-04.html`, renders in `out/2026-12-29/work/kit/r/`. Flat test shots, beat them by a mile. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White paper clips under a strong key, so keep a shaded side on anything white. The headphones' cord starts slightly off the cup, so hide that join or route your own. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
One dry joke. Every chart gets the same rubber stamp.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a big rubber stamp hovering over a proof sheet of twenty small colourful charts, nineteen already thumped with the same plum block, one bright chart still showing under the stamp's shadow
- shot: AERIAL, close from above at about 45 degrees down, a short lens near the stamp so it looms over the sheet
- world: interior, a mustard or green desk blotter under a hard warm lamp
- largest object and how it is modelled: a fat rubber_stamp with a turned pecan handle and a wet plum die, caught just above the last unstamped window, its shadow falling on the little chart below
- how to build it: CH model rubber_stamp. Build the proof sheet in your file as slightly raised windows, each a different tiny chart in relief, with FIG.windows windows and FIG.windows_stamped stamped.
- why: A stamp is what a label like Image is, the same mark on every picture.
- type seat suggested: the blotter above the sheet or the sheet's blank head margin
- hard notes: The stamped mark is a plain rounded block with a blank mountain and sun picture icon at most, never a word. Exactly one window unstamped. All twenty visible.

What the judges have marked down on every recent deck: a row of small things in a thin band, a flat empty field holding the type, a kit figure seen small and from behind, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The figures`
- counter: `06 / 09`
- headline (verbatim): `What's in the figure? A figure.`
- dek (verbatim): `Just 8.5 percent of the PDFs passed a check for figure descriptions. Of those the authors could read, 95 percent used labels like Image or Figure. That's every window on this sheet but one.`
- labels: []
- claim ids (the `src` furniture): `c35 c36`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone people: warm, close, golden, saturated, apricot and coral and terracotta light against violet shade. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.people` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal aqua #19E3C2, means exactly: a page built for a screen reader to read. It appears only on that, and never as a label. It is NOT on this frame. Keep every teal, green and mint here clearly away from that hue.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy. Disability is never drawn as pitiful, and never with a wheelchair or eye symbol.

## The neighbours
- frame 5: a long limestone hall hung with one hundred pages on sagging lines like washing, 75 dark and scrambled, 22 half in order, 3 clean cream sheets hung from aqua pegs, one of the three right by the lens. Shot: WIDE from inside the lines, eye about 1.2 m, a wide lens down the diagonal, the nearest page a third of the frame. Type: the pale floor in the lower third or a clean run of upper wall
- frame 7: a whiteboard crowded with colourful marker scrawl filling the back, a phone propped at the front holding a photo of that same scrawl, and three crisp pages standing up from the desk beside it like open cards, each laid out differently. Shot: MEDIUM, desk height, eye about 1.15 m, the three pages across the middle of the frame and large, the whiteboard behind them. Type: the whiteboard's own wiped clean area
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, page in the sand, tiles, pilings, mailbox, gate. Dec 27: city pool, patchwork quilt, street lamps, hospital tower, breaker switches, boots, door frame, binders, lifeguard stands, coin jar. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock.

## The figures (window.FIG, exactly)
`{"windows": 20, "windows_stamped": 19}`
Every count drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text, and the count drawn matches FIG
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
