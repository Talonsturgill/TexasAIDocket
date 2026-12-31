# Slide brief, frame 8 of 9, 2026-12-30 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: at its Port Arthur refinery TotalEnergies has been piloting a Honeywell AI that warns coker operators of trouble before the alarm does. Some of it worked, one model was dropped, and the results are the companies' own.

## Paths
- slides dir: `out/2026-12-30/slides`, your file `out/2026-12-30/slides/slide-08.html`
- your private render dir: `out/2026-12-30/work/render-08`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-30/slides --render-dir out/2026-12-30/work/render-08 --nn 08`. Never render into `out/2026-12-30/render`.
- concepts: `runs/carousel/2026-12-30/briefs/slide-08.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-30/work/notes-08.md`
- scratch only inside `out/2026-12-30/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-30-earlysteam-bespoke.js` (read it once, its header lists the shared models). A working test on this spine: `out/2026-12-30/work/kit/slides/slide-01.html`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
A month becomes a wall you can count, and the repeated lamps say the score is the same.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: the inside of a furnace, a wall of 30 heavy horizontal heater tubes stacked like organ pipes on their side and glowing in firelight, the last three crusted with black coke, the same four lamps set in the brick with three lit
- shot: MEDIUM from inside the firebox, eye about 1.6 m, raked along the tubes so the near ends are as thick as an arm
- world: interior, orange, coral and gold firelight against magenta free plum shadow, never a dark room
- largest object and how it is modelled: the tubes, scaled matte red steel with worn bright returns bent round at the ends, soft contact shadow on the brick, coke crust thick and cracked on tubes 28 to 30, white refractory brick behind, burner flames licking from the floor
- how to build it: Build the coil in the slide with exactly FIG.cycle_hi tubes and U bends, the crust starting at FIG.cycle_lo. TXT.tube for passes, displaced crust geometry, flame lobes from the floor. CH kit score_lamps for the repeat of frame 7.
- type seat suggested: a plain run of pale refractory brick at the top or bottom
- hard notes: Never say or imply this model was kept or that it won. Keep firelight orange and gold, well clear of the hot pink accent. Do not imply the tubes are failing.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The heater tubes`
- counter: `08 / 09`
- headline (verbatim): `About the same score, over a month`
- dek (verbatim): `A third model gives early signs of coke building up in the heater tubes. It reached about 75 percent prediction accuracy over a typical 28 to 30 day cycle. Each tube here is one day. The article doesn't say whether it was kept.`
- labels: []
- claim ids (the `src` furniture): `c23 c24`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win: bright, clear, optimistic, saturated, butter light, cobalt sky, turquoise and marsh green. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.win` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean teal or violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal pink #FF2E88, means exactly: a warning raised before the alarm. It appears only on that, and never as a label. It is NOT on this frame. Keep every pink, magenta and rose here clearly away from that hue.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 7: two giant coke drums cut open side by side like a cutaway model, one half full of black foaming coke, the other being carved clean by a jet of water, a row of four round lamps on the deck between them with three lit and one dark. Shot: MEDIUM and slightly below, eye about 2 m on the model, the two drums filling the frame edge to edge and running past the top. Type: the cobalt sweep above or the quiet steel between the drums
- frame 9: one empty operator's chair turned toward us in front of a curved wall of 300 small glowing cream alarm windows, a mug and a headset left on the desk. Shot: WIDE but close behind the desk, eye about 1.2 m, the chair large in the near third and the wall of windows wrapping past both sides. Type: the lower third on the desk front or floor, or the plain wall over the top row
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 25: exam room, adding machine tapes, paper piles, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps.

## The figures (window.FIG, exactly)
- `FIG.cycle_lo` = 28
- `FIG.cycle_hi` = 30
- `FIG.score_right` = 3
- `FIG.score_of` = 4

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: number of heater tubes, from FIG.cycle_hi, with coke from FIG.cycle_lo on
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
