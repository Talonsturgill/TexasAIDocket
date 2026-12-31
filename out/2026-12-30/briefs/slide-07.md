# Slide brief, frame 7 of 9, 2026-12-30 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: at its Port Arthur refinery TotalEnergies has been piloting a Honeywell AI that warns coker operators of trouble before the alarm does. Some of it worked, one model was dropped, and the results are the companies' own.

## Paths
- slides dir: `out/2026-12-30/slides`, your file `out/2026-12-30/slides/slide-07.html`
- your private render dir: `out/2026-12-30/work/render-07`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-30/slides --render-dir out/2026-12-30/work/render-07 --nn 07`. Never render into `out/2026-12-30/render`.
- concepts: `runs/carousel/2026-12-30/briefs/slide-07.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-30/work/notes-07.md`
- scratch only inside `out/2026-12-30/work/`, never /tmp
- the spine: `assets/js/deck/2026-12-30-earlysteam-bespoke.js` (read it once, its header lists the shared models). A working test on this spine: `out/2026-12-30/work/kit/slides/slide-01.html`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, { stage: false })`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
You can see inside for once, and what is inside is messy enough to explain why a level guess was not enough.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: two giant coke drums cut open side by side like a cutaway model, one half full of black foaming coke, the other being carved clean by a jet of water, a row of four round lamps on the deck between them with three lit and one dark
- shot: MEDIUM and slightly below, eye about 2 m on the model, the two drums filling the frame edge to edge and running past the top
- world: a studio cutaway on a cobalt sweep with butter floor, clean and toy bright, a small pickup at the foot for scale
- largest object and how it is modelled: the two cut drums, matte brushed steel shells with worn paint and contact shadow at the feet, with a bright cut edge, dented banded aluminium jackets outside and glowing warm clay steel inside, coke as a rough porous black violet mass with a foamy top, the water jet a white blade throwing spray
- how to build it: CH kit coke_drum has a cut option, CH kit score_lamps draws FIG.score_right lit of FIG.score_of. Coke needs displaced geometry and real sparkle, not a noise texture on a cylinder.
- type seat suggested: the cobalt sweep above or the quiet steel between the drums
- hard notes: The four lamps show the score, three of every four. They are warm white, never the accent. The drums are generic, not this plant. Do not draw a person in or near a drum.

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The one they dropped`
- counter: `07 / 09`
- headline (verbatim): `It scored 75 percent. They didn't keep it`
- dek (verbatim): `A second model predicted the level inside the coke drums. Switching drums also depends on conditions outside its scope.`
- labels: []
- claim ids (the `src` furniture): `c21 c38`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win: bright, clear, optimistic, saturated, butter light, cobalt sky, turquoise and marsh green. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.win` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean teal or violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal pink #FF2E88, means exactly: a warning raised before the alarm. It appears only on that, and never as a label. It is NOT on this frame. Keep every pink, magenta and rose here clearly away from that hue.
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
- frame 6: a big red cast iron valve handwheel on a steam line, a thick leather work glove gripping its rim mid turn, two accent tags wired to the wheel and swinging. Shot: CLOSE, eye level with the wheel, three quarter, the wheel larger than the frame so its rim bleeds off two edges. Type: the soft pipes at the top or the side the wheel leaves open
- frame 8: a school slate hung on the post of a Port Arthur back porch, five ruled rows, all blank, a stub of chalk hanging still on its string, and far across the marsh at sundown one small refinery flare burning. Shot: CLOSE, eye 1.5 m, standing on the porch at the slate, a three quarter view with the slate larger than half the frame width and running off one side, the marsh and the far flare small beyond the rail. Type: the open sky beside the slate, or the clean slate itself if it seats with no plate
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 25: exam room, adding machine tapes, paper piles, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps.

## The figures (window.FIG, exactly)
- `FIG.score_right` = 3
- `FIG.score_of` = 4

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text
- a viewer can count it at full size: count of lit lamps among FIG.score_of, from FIG.score_right
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
