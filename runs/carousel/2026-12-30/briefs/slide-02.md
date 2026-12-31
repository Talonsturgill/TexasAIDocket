# Slide brief, frame 2 of 9, 2026-12-30 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: at its Port Arthur refinery TotalEnergies has been piloting a Honeywell AI that warns coker operators of trouble before the alarm does. Some of it worked, one model was dropped, and the results are the companies' own.

## Paths
- slides dir: `out/2026-12-30/slides`, your file `out/2026-12-30/slides/slide-02.html`
- your private render dir: `out/2026-12-30/work/render-02`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-30/slides --render-dir out/2026-12-30/work/render-02 --nn 02`. Never render into `out/2026-12-30/render`.
- concepts: `runs/carousel/2026-12-30/briefs/slide-02.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-30/work/notes-02.md`
- scratch only inside `out/2026-12-30/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-30-earlysteam-bespoke.js` (read it once, its header lists the shared models). A working test on this spine: `out/2026-12-30/work/kit/slides/slide-01.html`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
The flare is the part of a refinery that neighbours see, so the cost of a steam dip has a face.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a tall refinery flare burning over Gulf marsh in early morning light, its big orange flame mirrored in a tidal channel, a low refinery skyline far behind
- shot: WIDE and low, eye about 0.5 m in the cordgrass, looking up, the stack and flame owning the upper two thirds
- world: exterior, Sabine marsh, cobalt to peach sky, green and gold grass, orange light on the water
- largest object and how it is modelled: the flare tip and its flame, a steel stack with a caged ladder, platform ring and wind shroud, the flame large, volumetric and layered from pale yellow core to deep orange edge, blades of cordgrass close enough to touch in front
- how to build it: CH kit flare_stack and refinery_skyline. Build the flame in the slide as layered lobes or a raymarched volume with real shape. TXT.scatter grass, with big hand built blades near the lens. The channel is a reflective plane that actually shows the flame.
- type seat suggested: the open sky on the side the flame leans away from
- hard notes: General to cokers, not an event at this plant. Do not draw an explosion, a fire on the ground or black smoke.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `What a dip does`
- counter: `02 / 09`
- headline (verbatim): `When steam dips, this can light up`
- dek (verbatim): `Control Global lists what follows a pressure dip at a coker. Compressors can trip. Plants can shut down and flare.`
- labels: []
- claim ids (the `src` furniture): `c12 c15`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win: bright, clear, optimistic, saturated, butter light, cobalt sky, turquoise and marsh green. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.win` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean teal or violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal pink #FF2E88, means exactly: a warning raised before the alarm. It appears only on that, and never as a label. It is NOT on this frame. Keep every pink, magenta and rose here clearly away from that hue.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 1: a chrome stovetop kettle on a lit gas burner, its whistle cap still shut, the first curl of steam just leaving the spout. Shot: CLOSE and low at counter height, eye 0.25 m above the range, a normal lens, the kettle filling two thirds of the frame and bleeding off one side. Type: the quiet wall above the kettle
- frame 3: an old style strip chart recorder seen from a hand away, its pen arm drawing a steam line on a long roll of chart paper that pours toward the lens, the line running steady then sagging, with one accent flag pinned on the paper well before the sag. Shot: MACRO, raked low along the paper from the lens end, shallow depth of field, the pen tip and flag huge. Type: the soft out of focus enamel or wall in the top third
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
