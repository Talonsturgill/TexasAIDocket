# Slide brief, frame 4 of 9, 2026-12-31 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: state law has said for a year that you must be told when AI is used in your care, and Texas health officials now propose that ambulance services file a policy for telling you, on a list that the next paragraph then lifts for many of them.

## Paths
- slides dir: `out/2026-12-31/slides`, your file `out/2026-12-31/slides/slide-04.html`
- your private render dir: `out/2026-12-31/work/render-04`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-31/slides --render-dir out/2026-12-31/work/render-04 --nn 04`. Never render into `out/2026-12-31/render`.
- concepts: `runs/carousel/2026-12-31/briefs/slide-04.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-31/work/notes-04.md`
- scratch only inside `out/2026-12-31/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-31-rideback-bespoke.js` (read its header and its kit once; the header lists the shared models). Working tests on this spine: `out/2026-12-31/work/kit/slides/slide-01.html` (ambulance rear, doors open), `slide-02.html` (ambulance front), `slide-03.html` (cot and monitor), with renders beside them in `out/2026-12-31/work/kit/render/`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible, and put `window.FIG` in the slide from the figures below.

## The beat
These are the actual stickers that go on your chest for a heart tracing, so the score is counted in the thing itself.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: two sheets of round stick on heart monitor pads, 100 pads each in ten rows of ten, with bright snap leads clipped on 71 pads of the first sheet and 92 pads of the second
- shot: CLOSE, three quarter view from above at about 50 degrees, the two sheets filling the frame and running off the edges, near pads thumb sized
- world: a saturated cerulean studio sweep or steel tray with a big soft window light, crisp small shadows
- largest object and how it is modelled: the pads: white foam discs with a soft edge, a clear gel ring and a silver snap stud, and glossy coloured snap clips with short coiled wires clicked on the counted ones
- how to build it: Instance the pads. Two sheets of 100 with clear separation, so the bare ones in each read as one block. Counted clips in one strong cobalt or yellow, never orange. Order the clips row by row so the eye compares 71 with 92.
- type seat suggested: a calm band of the sweep above or between the sheets
- hard notes: Exactly FIG.caught_before clips on one sheet and FIG.caught_with on the other. The label pills name each sheet. Never say or show that a Texas ambulance uses it.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `What AI can read`
- counter: `04 / 09`
- headline (verbatim): `In one study, AI caught more heart attacks`
- dek (verbatim): `One heart tracing AI raised the catch rate from 71 to 92 percent in more than 1,032 hospital patients. False alarms fell. Each clipped pad is one percent.`
- labels: ["Without AI, 71", "With AI, 92"]
- claim ids (the `src` furniture): `c38 c39`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: a clear bright morning, cerulean and cobalt over peach, cream and mint, saturated. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean indigo, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, ember orange #FF5A1F, means exactly: the line that says a patient must be told. It appears only on that, and never as a label. It is NOT on this frame. Draw nothing orange here.
- Honesty: no logo, no brand, no emblem, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 3: what a patient sees lying on the cot inside a moving ambulance: the blanket rising over two knees, a wristband with an orange line lying on it, and past the foot of the cot the two rear door windows full of a highway falling away in the morning. Shot: CLOSE, the patient's own eye, 1.1 m up at the head of the cot, looking toward the rear doors, wide lens, symmetrical but slightly rolled. Type: the dark blue ceiling or the quiet upper wall between lights, or the blanket
- frame 5: a very fat license application packet standing open like a fan on an ambulance station desk, 31 index tabs stepping down its edge, only the last tab orange. Shot: CLOSE, low and close from the tab side, the stack towering, the orange tab nearest the lens. Type: the sunlit wall or bay opening above the packet
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps. Dec 30: kettle, flare over marsh, strip chart recorder, rail crossing with lit ties, pipe from the air, valve handwheel, cut drums, slate on a porch, empty control room.

## The figures (window.FIG, exactly)
- `FIG.caught_with` = 92
- `FIG.caught_before` = 71
- `FIG.patients` = 1032

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and the pad sheet owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: count of clipped pads on the second sheet of 100, from FIG.caught_with, beside FIG.caught_before on the first
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
