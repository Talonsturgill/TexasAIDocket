# Slide brief, frame 4 of 9, 2026-12-30 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: at its Port Arthur refinery TotalEnergies has been piloting a Honeywell AI that warns coker operators of trouble before the alarm does. Some of it worked, one model was dropped, and the results are the companies' own.

## Paths
- slides dir: `out/2026-12-30/slides`, your file `out/2026-12-30/slides/slide-04.html`
- your private render dir: `out/2026-12-30/work/render-04`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-30/slides --render-dir out/2026-12-30/work/render-04 --nn 04`. Never render into `out/2026-12-30/render`.
- concepts: `runs/carousel/2026-12-30/briefs/slide-04.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-30/work/notes-04.md`
- scratch only inside `out/2026-12-30/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-30-earlysteam-bespoke.js` (read it once, its header lists the shared models). A working test on this spine: `out/2026-12-30/work/kit/slides/slide-01.html`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
A crossing is a warning everybody has waited at, and ties are a ruler you can count.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a railroad grade crossing on a dead straight track through coastal prairie, the gate still up, 12 lit crossties running from the crossing toward the headlight of a train still far down the line
- shot: WIDE and low, eye about 0.9 m, standing between the rails, the nearest ties enormous and the track running to a point
- world: exterior, broad blue noon, tall white clouds, gold and green grass, a crossing mast with two round lamps standing large at one side
- largest object and how it is modelled: the nearest lit crossties and rails, matte creosoted timber with split grain, worn steel plates and spikes, contact shadow in the crushed ballast, the accent glowing across the top of each of the 12 ties and spilling onto the ballast
- how to build it: Build track, ties and ballast in the slide. Instance real stones near the lens. Exactly FIG.lead_minutes ties lit, contiguous, countable at 432 px, so plan the spacing and camera height by projection. The train is a small far headlight only.
- type seat suggested: the big sky at the top
- hard notes: No crossing lamp lit and no gate down, because the alarm has not come. No lettering on the crossbuck. Five is in the dek only, so do not draw five of anything.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The first result`
- counter: `04 / 09`
- headline (verbatim): `12 minutes before the alarm`
- dek (verbatim): `TotalEnergies said on November 11th, 2025 that the pilot had forecast five potential events, an average of 12 minutes ahead of an alarm. Each lit tie is one minute.`
- labels: []
- claim ids (the `src` furniture): `c33 c35 c36`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win: bright, clear, optimistic, saturated, butter light, cobalt sky, turquoise and marsh green. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.win` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean teal or violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal pink #FF2E88, means exactly: a warning raised before the alarm. It appears only on that, and never as a label. It IS on this frame, and only here: exactly 12 crossties, one per minute, and nothing else on the frame. It must be visible at thumb size, and take less than eight percent of the frame.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 3: an old style strip chart recorder seen from a hand away, its pen arm drawing a steam line on a long roll of chart paper that pours toward the lens, the line running steady then sagging, with one accent flag pinned on the paper well before the sag. Shot: MACRO, raked low along the paper from the lens end, shallow depth of field, the pen tip and flag huge. Type: the soft out of focus enamel or wall in the top third
- frame 5: a long insulated steam pipe on a steel rack crossing a green marsh channel, seen from high above, the stretch from bay 10 to bay 18 wrapped in an accent sleeve. Shot: AERIAL, about 40 degrees down, orthographic or a very long lens so every bay is the same size, the pipe folding across the whole frame in one big expansion loop. Type: a calm area of open water or grass inside the fold
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 25: exam room, adding machine tapes, paper piles, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps.

## The figures (window.FIG, exactly)
- `FIG.lead_minutes` = 12

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: count of lit crossties, from FIG.lead_minutes
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
