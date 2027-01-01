# Slide brief, frame 2 of 9, 2026-12-31 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: state law has said for a year that you must be told when AI is used in your care, and Texas health officials now propose that ambulance services file a policy for telling you, on a list that the next paragraph then lifts for many of them.

## Paths
- slides dir: `out/2026-12-31/slides`, your file `out/2026-12-31/slides/slide-02.html`
- your private render dir: `out/2026-12-31/work/render-02`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-31/slides --render-dir out/2026-12-31/work/render-02 --nn 02`. Never render into `out/2026-12-31/render`.
- concepts: `runs/carousel/2026-12-31/briefs/slide-02.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-31/work/notes-02.md`
- scratch only inside `out/2026-12-31/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-31-rideback-bespoke.js` (read its header and its kit once; the header lists the shared models). Working tests on this spine: `out/2026-12-31/work/kit/slides/slide-01.html` (ambulance rear, doors open), `slide-02.html` (ambulance front), `slide-03.html` (cot and monitor), with renders beside them in `out/2026-12-31/work/kit/render/`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible, and put `window.FIG` in the slide from the figures below.

## The beat
A wristband is the one thing every patient takes home, so the law becomes something already on your wrist.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a hospital style wristband unrolled and looping across rumpled white linen, an orange line printed along its whole length, 365 fine raised ticks along that line like a ruler
- shot: MACRO, a few centimetres off the sheet, raked low along the band, the near loop huge and sharp, the far end softening
- world: a bright bed by a window, white linen with cerulean shade, sun raking from one side
- largest object and how it is modelled: the band itself, thick glossy translucent vinyl about 25 mm wide with rounded edges, a blank white label patch with grey bars, a snap closure, ticks standing proud and casting tiny shadows, real linen folds under it
- how to build it: Build the band in the slide as a swept ribbon with thickness along a curve that doubles back in two or three big sweeps so all the ticks fit and the near ones are large. Instance FIG.law_days ticks along it. The orange line runs the length of the strap under the ticks. K.make("patient_wristband") shows the material and snap detail.
- type seat suggested: the quiet linen in the lower left or lower third
- hard notes: Exactly FIG.law_days ticks. No blood, no arm. The orange is the line on the band and nothing else.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `State law`
- counter: `02 / 09`
- headline (verbatim): `State law already says you must be told`
- dek (verbatim): `If AI is used in your care, the provider has to tell you you're interacting with it. That took effect a year ago. Each tick on the band is one day.`
- labels: []
- claim ids (the `src` furniture): `c16 c17 c19`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: a clear bright morning, cerulean and cobalt over peach, cream and mint, saturated. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean indigo, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, ember orange #FF5A1F, means exactly: the line that says a patient must be told. It appears only on that, and never as a label. It IS on this frame, as the plan above says, and nowhere else on it. It must be visible at thumb size, and take less than eight percent of the frame.
- Honesty: no logo, no brand, no emblem, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 1: the back of an ambulance seen from just behind it on a ranch road at first light, both rear doors swung open, the patient compartment glowing warm inside, an empty cot with a rumpled blanket just inside, a heart monitor turned so only its glow shows on the cabinet. Shot: MEDIUM, eye 1.15 m, three metres behind the step, slightly right of centre, lens about 35 mm equivalent, looking a little up, the ambulance filling the frame width and running off one side. Type: the sky above the roof line, or the open sky beside the box
- frame 3: what a patient sees lying on the cot inside a moving ambulance: the blanket rising over two knees, a wristband with an orange line lying on it, and past the foot of the cot the two rear door windows full of a highway falling away in the morning. Shot: CLOSE, the patient's own eye, 1.1 m up at the head of the cot, looking toward the rear doors, wide lens, symmetrical but slightly rolled. Type: the dark blue ceiling or the quiet upper wall between lights, or the blanket
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps. Dec 30: kettle, flare over marsh, strip chart recorder, rail crossing with lit ties, pipe from the air, valve handwheel, cut drums, slate on a porch, empty control room.

## The figures (window.FIG, exactly)
- `FIG.law_days` = 365

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and the band owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: count of raised ticks along the band, from FIG.law_days
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
