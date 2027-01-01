# Slide brief, frame 3 of 9, 2026-12-31 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: state law has said for a year that you must be told when AI is used in your care, and Texas health officials now propose that ambulance services file a policy for telling you, on a list that the next paragraph then lifts for many of them.

## Paths
- slides dir: `out/2026-12-31/slides`, your file `out/2026-12-31/slides/slide-03.html`
- your private render dir: `out/2026-12-31/work/render-03`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-31/slides --render-dir out/2026-12-31/work/render-03 --nn 03`. Never render into `out/2026-12-31/render`.
- concepts: `runs/carousel/2026-12-31/briefs/slide-03.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-31/work/notes-03.md`
- scratch only inside `out/2026-12-31/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-31-rideback-bespoke.js` (read its header and its kit once; the header lists the shared models). Working tests on this spine: `out/2026-12-31/work/kit/slides/slide-01.html` (ambulance rear, doors open), `slide-02.html` (ambulance front), `slide-03.html` (cot and monitor), with renders beside them in `out/2026-12-31/work/kit/render/`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible, and put `window.FIG` in the slide from the figures below.

## The beat
You have been in this spot or can imagine it. The road runs away behind you and the telling comes later.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: what a patient sees lying on the cot inside a moving ambulance: the blanket rising over two knees, a wristband with an orange line lying on it, and past the foot of the cot the two rear door windows full of a highway falling away in the morning
- shot: CLOSE, the patient's own eye, 1.1 m up at the head of the cot, looking toward the rear doors, wide lens, symmetrical but slightly rolled
- world: interior of the patient compartment, warm ceiling light and cerulean daylight through the rear glass, cabinets along both walls, grab rail overhead
- largest object and how it is modelled: the blanket over the knees, thick woven mint wool with deep folds and a stitched hem worn soft at the edge, warm ceiling light on top and indigo shadow in the folds, in contact with the steel cot rails
- how to build it: K.make('ambulance_cot',{back:45}) from its head end, with the blanket, and a compartment built close around the lens: two door panels with rounded windows, cabinets, ceiling light strips, grab rail. Outside, a real K.make('road') on TXT.ground with TXT.sky so the glass shows a true place. The ambulance kit's own interior is small, so build the near compartment at true scale in the slide.
- type seat suggested: the dark blue ceiling or the quiet upper wall between lights, or the blanket
- hard notes: No body part except the blanket shape. No distress. The orange is only the line on the wristband.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `How soon`
- counter: `03 / 09`
- headline (verbatim): `In an emergency, telling you can wait`
- dek (verbatim): `Normally it's due by the date your care starts. In an emergency the law says as soon as reasonably possible. The state's new line says as soon as possible after the response.`
- labels: []
- claim ids (the `src` furniture): `c18 c6`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: a clear bright morning, cerulean and cobalt over peach, cream and mint, saturated. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean indigo, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, ember orange #FF5A1F, means exactly: the line that says a patient must be told. It appears only on that, and never as a label. It IS on this frame, as the plan above says, and nowhere else on it. It must be visible at thumb size, and take less than eight percent of the frame.
- Honesty: no logo, no brand, no emblem, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 2: a hospital style wristband unrolled and looping across rumpled white linen, an orange line printed along its whole length, 365 fine raised ticks along that line like a ruler. Shot: MACRO, a few centimetres off the sheet, raked low along the band, the near loop huge and sharp, the far end softening. Type: the quiet linen in the lower left or lower third
- frame 4: two sheets of round stick on heart monitor pads, 100 pads each in ten rows of ten, with bright snap leads clipped on 71 pads of the first sheet and 92 pads of the second. Shot: CLOSE, three quarter view from above at about 50 degrees, the two sheets filling the frame and running off the edges, near pads thumb sized. Type: a calm band of the sweep above or between the sheets
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps. Dec 30: kettle, flare over marsh, strip chart recorder, rail crossing with lit ties, pipe from the air, valve handwheel, cut drums, slate on a porch, empty control room.

## The figures (window.FIG, exactly)
- none on this frame

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and the blanket owns at least a third of the frame height
- the picture says its beat without the text
- the eye lands on the largest object first
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
