# Slide brief, frame 6 of 9, 2026-12-31 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: state law has said for a year that you must be told when AI is used in your care, and Texas health officials now propose that ambulance services file a policy for telling you, on a list that the next paragraph then lifts for many of them.

## Paths
- slides dir: `out/2026-12-31/slides`, your file `out/2026-12-31/slides/slide-06.html`
- your private render dir: `out/2026-12-31/work/render-06`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-31/slides --render-dir out/2026-12-31/work/render-06 --nn 06`. Never render into `out/2026-12-31/render`.
- concepts: `runs/carousel/2026-12-31/briefs/slide-06.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-31/work/notes-06.md`
- scratch only inside `out/2026-12-31/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-31-rideback-bespoke.js` (read its header and its kit once; the header lists the shared models). Working tests on this spine: `out/2026-12-31/work/kit/slides/slide-01.html` (ambulance rear, doors open), `slide-02.html` (ambulance front), `slide-03.html` (cot and monitor), with renders beside them in `out/2026-12-31/work/kit/render/`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible, and put `window.FIG` in the slide from the figures below.

## The beat
The state filled with ambulances is one glance and it is a true count.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: 745 little white die cast ambulances parked nose to tail inside the raised outline of Texas on a cobalt play mat, seen from high above with long morning shadows
- shot: AERIAL, high above at 65 to 75 degrees, slightly tilted so the toys keep their sides and shadows, Texas filling the frame width
- world: a sunlit floor or tabletop, saturated cobalt felt or painted wood, warm key from the left
- largest object and how it is modelled: the packed toy ambulances: glossy white bodies, cobalt stripe, tiny black tyres, clear gaps and crisp shadows, inside a raised golden wood or sand coloured Texas
- how to build it: Instance a low detail toy (body, cab, windows, stripe, wheels) FIG.providers times at points packed inside TXGeo's Texas outline, rows that follow the shape. Count them in code and throw if the count is wrong.
- type seat suggested: the open mat at the upper right or lower left, outside the Panhandle
- hard notes: Exactly FIG.providers toys. They stand for a statewide count and not for locations, so pack evenly and never cluster by city. No orange.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `How big this is`
- counter: `06 / 09`
- headline (verbatim): `Texas counts 745 EMS providers`
- dek (verbatim): `By the state's count, EMS gets dispatched somewhere in Texas every 8.4 seconds. Each toy ambulance is one provider.`
- labels: []
- claim ids (the `src` furniture): `c32 c34`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: a clear bright morning, cerulean and cobalt over peach, cream and mint, saturated. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean indigo, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, ember orange #FF5A1F, means exactly: the line that says a patient must be told. It appears only on that, and never as a label. It is NOT on this frame. Draw nothing orange here.
- Honesty: no logo, no brand, no emblem, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 5: a very fat license application packet standing open like a fan on an ambulance station desk, 31 index tabs stepping down its edge, only the last tab orange. Shot: CLOSE, low and close from the tab side, the stack towering, the orange tab nearest the lens. Type: the sunlit wall or bay opening above the packet
- frame 7: a wooden key board on a painted brick station wall with seven big brass hooks and seven ambulance keys, six hanging bare and only one wearing an orange tag. Shot: MEDIUM, straight enough to compare, turned about 20 degrees, close so each key is hand sized, the board running past the frame edges. Type: the painted brick above the board
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps. Dec 30: kettle, flare over marsh, strip chart recorder, rail crossing with lit ties, pipe from the air, valve handwheel, cut drums, slate on a porch, empty control room.

## The figures (window.FIG, exactly)
- `FIG.providers` = 745
- `FIG.dispatch_seconds` = 8.4

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and the field of toy ambulances owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: count of toy ambulances packed inside the Texas outline, from FIG.providers
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
