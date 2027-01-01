# Slide brief, frame 1 of 9, 2026-12-31 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: state law has said for a year that you must be told when AI is used in your care, and Texas health officials now propose that ambulance services file a policy for telling you, on a list that the next paragraph then lifts for many of them.

## Paths
- slides dir: `out/2026-12-31/slides`, your file `out/2026-12-31/slides/slide-01.html`
- your private render dir: `out/2026-12-31/work/render-01`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-31/slides --render-dir out/2026-12-31/work/render-01 --nn 01`. Never render into `out/2026-12-31/render`.
- concepts: `runs/carousel/2026-12-31/briefs/slide-01.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-31/work/notes-01.md`
- scratch only inside `out/2026-12-31/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-31-rideback-bespoke.js` (read its header and its kit once; the header lists the shared models). Working tests on this spine: `out/2026-12-31/work/kit/slides/slide-01.html` (ambulance rear, doors open), `slide-02.html` (ambulance front), `slide-03.html` (cot and monitor), with renders beside them in `out/2026-12-31/work/kit/render/`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible, and put `window.FIG` in the slide from the figures below.

## The beat
Everyone can picture looking up into the open back of an ambulance. The screen they can not see is the question.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: the back of an ambulance seen from just behind it on a ranch road at first light, both rear doors swung open, the patient compartment glowing warm inside, an empty cot with a rumpled blanket just inside, a heart monitor turned so only its glow shows on the cabinet
- shot: MEDIUM, eye 1.15 m, three metres behind the step, slightly right of centre, lens about 35 mm equivalent, looking a little up, the ambulance filling the frame width and running off one side
- world: exterior, blue hour turning to cerulean morning, big clean sky with a peach seam at the horizon, caliche road, live oaks far behind
- largest object and how it is modelled: the ambulance rear with its open doors: glossy white panels with a cobalt stripe, hinges, paddle handles, tread plate step, warm light spilling out onto the step and the caliche, soft contact shadow under the tyres
- how to build it: K.make('ambulance',{doors:0.9,lights:false}) turned so its rear (-z) faces the lens, K.make('ambulance_cot',{back:45}) inside at userData.bay.y, K.make('field_monitor') on the bench turned away, K.make('live_oak') far
- type seat suggested: the sky above the roof line, or the open sky beside the box
- hard notes: No accent on this frame: nothing has been answered yet. Nobody in it. No words or emblem on the ambulance. The warm inside against the cool outside is the picture.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `Texas ambulances`
- counter: `01 / 09`
- headline (verbatim): `AI in the ambulance. Will anyone tell you?`
- dek (verbatim): `AI can already read a heart tracing. Texas health officials just proposed what ambulance services should do when it helps treat you. Drawn to illustrate.`
- labels: []
- claim ids (the `src` furniture): `c5 c38 c40`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: a clear bright morning, cerulean and cobalt over peach, cream and mint, saturated. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean indigo, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, ember orange #FF5A1F, means exactly: the line that says a patient must be told. It appears only on that, and never as a label. It is NOT on this frame. Draw nothing orange here.
- Honesty: no logo, no brand, no emblem, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours

- frame 2: a hospital style wristband unrolled and looping across rumpled white linen, an orange line printed along its whole length, 365 fine raised ticks along that line like a ruler. Shot: MACRO, a few centimetres off the sheet, raked low along the band, the near loop huge and sharp, the far end softening. Type: the quiet linen in the lower left or lower third
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps. Dec 30: kettle, flare over marsh, strip chart recorder, rail crossing with lit ties, pipe from the air, valve handwheel, cut drums, slate on a porch, empty control room.

## The figures (window.FIG, exactly)
- none on this frame

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and the ambulance owns at least a third of the frame height
- the picture says its beat without the text
- the eye lands on the largest object first
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
