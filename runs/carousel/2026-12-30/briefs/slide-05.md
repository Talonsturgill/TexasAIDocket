# Slide brief, frame 5 of 9, 2026-12-30 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: at its Port Arthur refinery TotalEnergies has been piloting a Honeywell AI that warns coker operators of trouble before the alarm does. Some of it worked, one model was dropped, and the results are the companies' own.

## Paths
- slides dir: `out/2026-12-30/slides`, your file `out/2026-12-30/slides/slide-05.html`
- your private render dir: `out/2026-12-30/work/render-05`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-30/slides --render-dir out/2026-12-30/work/render-05 --nn 05`. Never render into `out/2026-12-30/render`.
- concepts: `runs/carousel/2026-12-30/briefs/slide-05.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-30/work/notes-05.md`
- scratch only inside `out/2026-12-30/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-30-earlysteam-bespoke.js` (read it once, its header lists the shared models). A working test on this spine: `out/2026-12-30/work/kit/slides/slide-01.html`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
Minutes become steel bays you can count, and the answer is a stretch rather than a point.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a long insulated steam pipe on a steel rack crossing a green marsh channel, seen from high above, the stretch from bay 10 to bay 18 wrapped in an accent sleeve
- shot: AERIAL, about 40 degrees down, orthographic or a very long lens so every bay is the same size, the pipe folding across the whole frame in one big expansion loop
- world: exterior from above, emerald marsh, turquoise channel, white shell road, a few egrets for scale
- largest object and how it is modelled: the fat steam pipe itself, banded aluminium jacket with crimped seams and stainless straps, on red oxide steel bents with concrete feet, long hard shadows on marsh and water, the accent sleeve thick as a quilt
- how to build it: CH kit jacketed_pipe for the pipe, bents one per minute, FIG.sooner_hi bays in all. The sleeve covers bays FIG.sooner_lo to FIG.sooner_hi exactly. Fold the run so 18 bays stay large, never a thin line across the frame.
- type seat suggested: a calm area of open water or grass inside the fold
- hard notes: Different measure from frame 4, so no train, no ties, no alarm marker at the end of the pipe. The pipe simply runs on out of frame.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The June article`
- counter: `05 / 09`
- headline (verbatim): `10 to 18 minutes earlier, by another measure`
- dek (verbatim): `A June trade article labeled Sponsored says the models predicted pressure dips 10 to 18 minutes earlier than before. It never says what before means. This isn't the same measure as the 12. Each bay of pipe is one minute.`
- labels: []
- claim ids (the `src` furniture): `c1 c16 c36 c41`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win: bright, clear, optimistic, saturated, butter light, cobalt sky, turquoise and marsh green. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.win` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean teal or violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal pink #FF2E88, means exactly: a warning raised before the alarm. It appears only on that, and never as a label. It IS on this frame, and only here: the sleeve on the pipe from bay 10 to bay 18, and only that. It must be visible at thumb size, and take less than eight percent of the frame.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 4: a railroad grade crossing on a dead straight track through coastal prairie, the gate still up, 12 lit crossties running from the crossing toward the headlight of a train still far down the line. Shot: WIDE and low, eye about 0.9 m, standing between the rails, the nearest ties enormous and the track running to a point. Type: the big sky at the top
- frame 6: a big red cast iron valve handwheel on a steam line, a thick leather work glove gripping its rim mid turn, two accent tags wired to the wheel and swinging. Shot: CLOSE, eye level with the wheel, three quarter, the wheel larger than the frame so its rim bleeds off two edges. Type: the soft pipes at the top or the side the wheel leaves open
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 25: exam room, adding machine tapes, paper piles, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps.

## The figures (window.FIG, exactly)
- `FIG.sooner_lo` = 10
- `FIG.sooner_hi` = 18

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: number of pipe bays, from FIG.sooner_hi, with the sleeve starting at FIG.sooner_lo
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
