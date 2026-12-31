# Slide brief, frame 9 of 9, 2026-12-30 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: at its Port Arthur refinery TotalEnergies has been piloting a Honeywell AI that warns coker operators of trouble before the alarm does. Some of it worked, one model was dropped, and the results are the companies' own.

## Paths
- slides dir: `out/2026-12-30/slides`, your file `out/2026-12-30/slides/slide-09.html`
- your private render dir: `out/2026-12-30/work/render-09`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-30/slides --render-dir out/2026-12-30/work/render-09 --nn 09`. Never render into `out/2026-12-30/render`.
- concepts: `runs/carousel/2026-12-30/briefs/slide-09.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-30/work/notes-09.md`
- scratch only inside `out/2026-12-30/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-30-earlysteam-bespoke.js` (read it once, its header lists the shared models). A working test on this spine: `out/2026-12-30/work/kit/slides/slide-01.html`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
The seat is empty because the question is for whoever sits there next.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: one empty operator's chair turned toward us in front of a curved wall of 300 small glowing cream alarm windows, a mug and a headset left on the desk
- shot: WIDE but close behind the desk, eye about 1.2 m, the chair large in the near third and the wall of windows wrapping past both sides
- world: interior, warm, honey and cream light against violet and teal, morning shift change, welcoming and never dim
- largest object and how it is modelled: the high backed chair, soft worn teal leather with piping and a dented seat, chrome base with contact shadow on a glossy floor that mirrors the wall of lights
- how to build it: K.make office_chair is a start, rebuild the back and seat for the close view. The wall is instanced chamfered glass windows, exactly FIG.alarm_tags, each blank, with small differences in glow. Reflect them in the floor and desk.
- type seat suggested: the lower third on the desk front or floor, or the plain wall over the top row
- hard notes: All windows cream and calm, none flashing, none pink. No letters on the windows. No people, no monitors as heroes.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `Still being tested`
- counter: `09 / 09`
- headline (verbatim): `Would you trust it on your shift?`
- dek (verbatim): `In June an alarm guide covering more than 300 coker tags was still in an extended evaluation. Klein said AI on the console isn't plug-and-play and needs support. Every result comes from TotalEnergies or a sponsored article.`
- labels: []
- claim ids (the `src` furniture): `c25 c26 c29 c36`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win: bright, clear, optimistic, saturated, butter light, cobalt sky, turquoise and marsh green. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.win` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean teal or violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal pink #FF2E88, means exactly: a warning raised before the alarm. It appears only on that, and never as a label. It is NOT on this frame. Keep every pink, magenta and rose here clearly away from that hue.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 8: a school slate hung on the post of a Port Arthur back porch, five ruled rows, all blank, a stub of chalk hanging still on its string, and far across the marsh at sundown one small refinery flare burning. Shot: CLOSE, eye 1.5 m, standing on the porch at the slate, a three quarter view with the slate larger than half the frame width and running off one side, the marsh and the far flare small beyond the rail. Type: the open sky beside the slate, or the clean slate itself if it seats with no plate
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 25: exam room, adding machine tapes, paper piles, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps.

## The figures (window.FIG, exactly)
- `FIG.alarm_tags` = 300

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: count of windows in the wall, from FIG.alarm_tags
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
