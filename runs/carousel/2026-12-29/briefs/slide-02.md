# Slide brief, frame 2 of 9, 2026-12-29 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: Jaxsen Day, a UT Austin doctoral student with low vision, built an AI workflow so research papers could be read aloud to him properly, and UT is scaling it into ClearDay because the papers themselves were the problem.

## Paths
- slides dir: `out/2026-12-29/slides`, your file `out/2026-12-29/slides/slide-02.html`
- your private render dir: `out/2026-12-29/work/render-02`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-29/slides --render-dir out/2026-12-29/work/render-02 --nn 02`. Never render into `out/2026-12-29/render`.
- concepts: `runs/carousel/2026-12-29/briefs/slide-02.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-29/work/notes-02.md`
- scratch only inside `out/2026-12-29/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-29-readingroom-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone people, light az -52 el 24, sky v2people, accent #19E3C2. Shared models installed by `CH.boot` and made with `K.make`: `research_page` (layout two, scramble, half, html, easy or keep), `enlarged_sheet`, `oversized_desk`, `brick_laptop`, `headphones`, `rubber_stamp`, `smartphone`, `bankers_lamp` (lod "low" for the far ones). Colour names CH.PAPER INKBAR PECAN OAK LIMESTONE CHALK TERRACOTTA PLUM BRASS TEAL CORAL MUSTARD EMERALD CHARCOAL PUTTY. Helpers include CH.wood CH.woodMat CH.pageBars CH.pageTex CH.stampMark CH.coil CH.rb CH.lathe CH.tubeOf CH.accentMat CH.boot CH.stage CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it.
- working kit tests on this spine: `out/2026-12-29/work/kit/slides/slide-01.html` to `slide-04.html`, renders in `out/2026-12-29/work/kit/r/`. Flat test shots, beat them by a mile. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White paper clips under a strong key, so keep a shaded side on anything white. The headphones' cord starts slightly off the cup, so hide that join or route your own. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
Meet an engineer of his own workarounds, through the machine he wore out and the headphones that read to him.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a thick old laptop like a brick open on a pecan kitchen table with big padded headphones leaning on it, their coiled cord running off the table toward the lens, late sun through a jar of iced tea
- shot: CLOSE and low across the tabletop, eye 0.35 m above the wood, a longer lens, the laptop's thickness facing the camera and filling the width
- world: interior, a kitchen table by a window, terracotta and teal in the soft background
- largest object and how it is modelled: the brick_laptop, matte charcoal ABS worn pale at the corners with a soft highlight along the fat hinge, contact shadow on oiled pecan, the headphones in stitched leatherette leaning on it
- how to build it: CH models brick_laptop, headphones. K.make desk or your own pecan top. A glass jar of tea is fine if it earns its place.
- why: A worn tool says engineer. A face would only say patient.
- type seat suggested: the soft out of focus wall above or beside the lid
- hard notes: No person, no hands needed, never a likeness of Day. No maker's logo on the laptop. The screen glows warm with abstract bars.

What the judges have marked down on every recent deck: a row of small things in a thin band, a flat empty field holding the type, a kit figure seen small and from behind, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `Jaxsen Day`
- counter: `02 / 09`
- headline (verbatim): `He reads by listening`
- dek (verbatim): `Jaxsen Day, 33, has low vision and cerebral palsy. In middle school his readings came as enlarged print. Growing up he leaned on a laptop he called a brick. Now he relies largely on screen readers.`
- labels: []
- claim ids (the `src` furniture): `c1 c2 c9 c10`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone people: warm, close, golden, saturated, apricot and coral and terracotta light against violet shade. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.people` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal aqua #19E3C2, means exactly: a page built for a screen reader to read. It appears only on that, and never as a label. It is NOT on this frame. Keep every teal, green and mint here clearly away from that hue.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy. Disability is never drawn as pitiful, and never with a wheelchair or eye symbol.

## The neighbours
- frame 1: an old Texas classroom in late sun, one enormous reading desk with a single sheet of print so large it pours over the front edge and curls on the floor, an ordinary student desk beside it looking like a toy. Shot: WIDE and low, three quarter, eye about 1.0 m, 2.3 m back, the big desk filling two thirds of the frame, the small desk cropped at one side for scale. Type: the clean upper chalkboard or wall above the desk
- frame 3: a huge monitor seen from a hand's width away, its search results standing off the glass as thick rounded slabs, the top slab a different colour and rhythm from all the rest, a round magnifier lens on an arm bending one row until it swells. Shot: MACRO, raked about 35 degrees along the glass, the near slabs enormous and the far ones falling away. Type: the lower third on the desk or the plain dim margin of the glass
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, page in the sand, tiles, pilings, mailbox, gate. Dec 27: city pool, patchwork quilt, street lamps, hospital tower, breaker switches, boots, door frame, binders, lifeguard stands, coin jar. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock.

## The figures (window.FIG, exactly)
None. Draw no count that a viewer could take for data.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
