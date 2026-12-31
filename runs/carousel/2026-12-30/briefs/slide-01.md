# Slide brief, frame 1 of 9, 2026-12-30 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: at its Port Arthur refinery TotalEnergies has been piloting a Honeywell AI that warns coker operators of trouble before the alarm does. Some of it worked, one model was dropped, and the results are the companies' own.

## Paths
- slides dir: `out/2026-12-30/slides`, your file `out/2026-12-30/slides/slide-01.html`
- your private render dir: `out/2026-12-30/work/render-01`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-30/slides --render-dir out/2026-12-30/work/render-01 --nn 01`. Never render into `out/2026-12-30/render`.
- concepts: `runs/carousel/2026-12-30/briefs/slide-01.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-30/work/notes-01.md`
- scratch only inside `out/2026-12-30/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-30-earlysteam-bespoke.js` (read it once, its header lists the shared models). A working test on this spine: `out/2026-12-30/work/kit/slides/slide-01.html`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
Everyone knows the seconds before a kettle goes off, so the idea of an early warning lands with no jargon.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a chrome stovetop kettle on a lit gas burner, its whistle cap still shut, the first curl of steam just leaving the spout
- shot: CLOSE and low at counter height, eye 0.25 m above the range, a normal lens, the kettle filling two thirds of the frame and bleeding off one side
- world: a bright morning kitchen, butter and coral tile, teal rim light, warm and glossy
- largest object and how it is modelled: the kettle, about 0.24 m across, polished chrome body with rounded shoulders and one long highlight and warm kitchen reflections, a black phenolic handle on two posts, a flip cap on the spout, in contact with a worn cast iron grate over a ring of blue flame
- how to build it: Lathe the kettle body finely and give the chrome a real environment to reflect. Cast iron grate, burner cap, enamel range top with crumbs of wear. The steam is soft layered volume or many fine sprites, tinted the accent at its first curl only.
- type seat suggested: the quiet wall above the kettle
- hard notes: The cover asks the question and must not answer it with a number. The whistle has not blown, so no jet of steam and no motion lines.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `Port Arthur, Texas`
- counter: `01 / 09`
- headline (verbatim): `What if you knew before it whistled?`
- dek (verbatim): `At TotalEnergies' Port Arthur refinery, a Honeywell AI pilot has warned operators ahead of an alarm. The kettle is drawn to illustrate.`
- labels: []
- claim ids (the `src` furniture): `c2 c36`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win: bright, clear, optimistic, saturated, butter light, cobalt sky, turquoise and marsh green. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.win` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean teal or violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal pink #FF2E88, means exactly: a warning raised before the alarm. It appears only on that, and never as a label. It IS on this frame, and only here: the first curl of steam at the spout, and only that. It must be visible at thumb size, and take less than eight percent of the frame.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 2: a tall refinery flare burning over Gulf marsh in early morning light, its big orange flame mirrored in a tidal channel, a low refinery skyline far behind. Shot: WIDE and low, eye about 0.5 m in the cordgrass, looking up, the stack and flame owning the upper two thirds. Type: the open sky on the side the flame leans away from
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 25: exam room, adding machine tapes, paper piles, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps.

## The figures (window.FIG, exactly)
None. Draw no count that a viewer could take for data.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
