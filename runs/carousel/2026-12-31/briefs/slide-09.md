# Slide brief, frame 9 of 9, 2026-12-31 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: state law has said for a year that you must be told when AI is used in your care, and Texas health officials now propose that ambulance services file a policy for telling you, on a list that the next paragraph then lifts for many of them.

## Paths
- slides dir: `out/2026-12-31/slides`, your file `out/2026-12-31/slides/slide-09.html`
- your private render dir: `out/2026-12-31/work/render-09`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-31/slides --render-dir out/2026-12-31/work/render-09 --nn 09`. Never render into `out/2026-12-31/render`.
- concepts: `runs/carousel/2026-12-31/briefs/slide-09.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-31/work/notes-09.md`
- scratch only inside `out/2026-12-31/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-31-rideback-bespoke.js` (read its header and its kit once; the header lists the shared models). Working tests on this spine: `out/2026-12-31/work/kit/slides/slide-01.html` (ambulance rear, doors open), `slide-02.html` (ambulance front), `slide-03.html` (cot and monitor), with renders beside them in `out/2026-12-31/work/kit/render/`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible, and put `window.FIG` in the slide from the figures below.

## The beat
The ride is over and the last move belongs to the reader.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a roadside mailbox standing big in the foreground with its flag up, a caliche road and a fence of 31 posts running away from it over a green rise, a small ambulance driving off into the morning
- shot: WIDE, low, eye 1 m, mailbox large at one side, the fence line running from beside it to a far point
- world: exterior, wide Hill Country morning under a tall cerulean sky, gold grass, bluebonnet blue shadows
- largest object and how it is modelled: the mailbox: a dented galvanized rural box on a weathered cedar post, red flag up, door just open on a white envelope, rust at the seams, tall grass at its foot
- how to build it: K.make('mailbox') for reference or build a larger dented one, FIG.window_days cedar posts with wire built so all can be counted in perspective (curve the line so far posts separate), K.make('ambulance') small on the road, K.make('live_oak')
- type seat suggested: the tall sky
- hard notes: Exactly FIG.window_days posts. No orange anywhere, so keep the flag a deep red or cobalt. No writing on the box.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `Your turn`
- counter: `09 / 09`
- headline (verbatim): `Tell the state by February 1st`
- dek (verbatim): `Comments close 31 days after the January 1st notice. Mail the Rules Coordination Office, P.O. Box 13247, Mail Code 4102, Austin 78711. Name Proposed Rule 26R019. Each fence post is one day.`
- labels: []
- claim ids (the `src` furniture): `c10 c46 c47`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: a clear bright morning, cerulean and cobalt over peach, cream and mint, saturated. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean indigo, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, ember orange #FF5A1F, means exactly: the line that says a patient must be told. It appears only on that, and never as a label. It is NOT on this frame. Draw nothing orange here.
- Honesty: no logo, no brand, no emblem, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 8: a closed laptop on a low clinic play table with a clipboard lying across its lid, a pen on the signature line, bright wooden blocks and a stacking ring toy around it. Shot: MACRO, close, at a child's eye height across the table top, the clipboard corner and pen huge and sharp. Type: the sunlit wall above or the table front below

Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps. Dec 30: kettle, flare over marsh, strip chart recorder, rail crossing with lit ties, pipe from the air, valve handwheel, cut drums, slate on a porch, empty control room.

## The figures (window.FIG, exactly)
- `FIG.window_days` = 31

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and the mailbox owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: count of fence posts, from FIG.window_days
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
