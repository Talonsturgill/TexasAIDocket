# Slide brief, frame 3 of 9, 2026-12-23 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/2026-12-23/slides`, your file `out/2026-12-23/slides/slide-03.html`
- your private render dir: `out/2026-12-23/work/render-03`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-23/slides --render-dir out/2026-12-23/work/render-03 --nn 03` (renders through render_one). Never render into `out/2026-12-23/render`.
- concepts: `runs/carousel/2026-12-23/briefs/slide-03.concepts.md` (three concepts, your pick and why)
- notes longer than your hand-back: `out/2026-12-23/work/notes-03.md`
- the spine chassis: `assets/js/deck/2026-12-23-bluestain-bespoke.js` (global `CH`). It declares tone explainer, light az -55 el 38, sky preset v2explainer, accent #E0956A. Read its header and its four models before use: `glass_slide` (75 x 25 x 1 mm, options smear, stain, frost, seed), `smartphone` (72 x 150 mm, screen up, options color, glow, paint(g,w,h), n, large, seed; userData.screen), `microscope` (options enamel, phone, slide, phoneOpts; userData.eyepiece, stage, phone), `slide_box` (options slots, filled, color, lid, smear; userData.count, slots, pitch). It exposes `CH.cellField(g, w, h, {n, large, seed, boxes})` (the deck's one way to paint stained cells in 2D; returns the cells placed), the stain colours `CH.NUCLEUS CH.NUCLEUS_HI CH.CYTO CH.RBC CH.GLASS CH.FROST CH.STEEL CH.ENAMEL CH.PHONE`, `CH.ACCENT`, `CH.PERSON` (the recurring scientist: `K.make('person', Object.assign({}, CH.PERSON, {pose: ...}))`), and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.aim CH.project CH.pin CH.ortho CH.rectOf CH.canvasTex CH.rng`. The models are a starting point at true scale: a frame that shows one up close may add detail around it in its own code, never rebuild it. A probe render proved them: `out/2026-12-23/tmp/probe/slides/slide-01.html` (note `await TXT.snapshot(R, { stage: false })`). A shipped bespoke slide for file shape: `runs/carousel/2026-12-17/slides/slide-04.html` (copy the shape, never the picture).

## The beat
WHAT THE AI SEES (the hardest frame). Read the storyboard's beat 3 in `out/2026-12-23/storyboard.md` for what the reader must feel and know.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
One phone photo's field as a TXBENCH.relief material relief in plan (honest, a smear is flat): exactly FIG.cells_per_image lymphocytes as domes, violet nucleus with chromatin cavity over a lower rose cytoplasm cushion, pale biconcave red cells between, each lymphocyte inside a raised detection box, the intermediate-to-large ones in gold boxes. Real height, at least two materials, cast shadows, carrier over 30 percent of the frame.
Suggested medium: txbench relief. The fuller pitch is beat 3 of `out/2026-12-23/treatments/slide-under-the-lens.json`.

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `What the AI sees`
- counter: `03 / 09`
- headline (verbatim): `It sorts small cells from larger ones.`
- dek (verbatim): `The tool measures the share of small and intermediate-to-large lymphocytes. The training photos averaged 38 annotated cells each. Gold marks the larger cells, drawn to illustrate.`
- labels: ["Intermediate-to-large lymphocyte", "Small lymphocyte"]
- claim ids (the `src` furniture): `c4 c9 c10 c12`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" is printed once a deck at most, and not by you unless this brief's dek already carries it.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones, vivid share and near black.
- THE ACCENT, dusk gold #E0956A, means exactly: an intermediate-to-large lymphocyte, the cell whose share the AI measures. Gold appears only on such a cell, its detection box or its pill. Never on a label, a bar, a dog, a map, the type or anything else.
- THE STAIN: violet nuclei, rose cytoplasm, pale eosin red cells, wherever cells are drawn.
- Honesty: no university mark or logo, no legible text in the art, no likeness of a real person, numerals only in DOM type or pills from FIG, no claim that the tool is in clinical use.

## The neighbours
- frame 2: THE SAMPLE. A macro at about 30 cm: one chassis `glass_slide` pinched between a gloved thumb and finger (kit `person` hand or a modelled nitrile glove), raked corner to corner and bleeding left and right, its feathered violet smear 
- frame 4: BY HAND. A lit pathology bench (TXT.interior, window on the key side, look v2 colour, never a dark room). A pathologist (kit `person`, CH.PERSON, head and face in frame, never cropped at the head) at the chassis `microscope`, eye
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
- 2026-12-11 BESPOKE, LOOK V2 wonder tone, nine slide artists, an art director audition over three repairs and three panel rounds. A crew member under a violet smoke lid with a windsock and skid unit (1), a plan relief of nested burned squares drawn to area (2), a helicopter in hover with its mint track to a staked ring (3), four craft with one mint tube each converging on a target (4), a laptop map on a tailgate with a mint route climbing off the screen (5), five job stations on a range under a hovering helicopter (6), a bucket drop through torn smoke (7), a gold ingot across a two band limestone base (8), an unclad red primer hangar frame with the mint path landing on an empty pad (9).
- 2026-12-15 BESPOKE, LOOK V2 explainer tone, nine slide artists, slide critics, an art director audition and three panel rounds. An empty air ride seat facing the wheel with a slack belt and the interstate through the open door (1), a safety observer with hands off the wheel and seven logbooks (2), a county relief with the driver-out leg raised on the route inlay (3), the tractor and van in the next lane with empty seats through the glass (4), five machined columns against a 0 to 100 staff and an empty acrylic sleeve (5), a buckle latched across an empty cushion (6), two tape reels sized by miles on diamond plate (7), a field of 37 empty seats on a studio sweep (8), the tractor head on at dusk with a shade edge at its tyres (9).
- 2026-12-16 BESPOKE, LOOK V2 watch tone, nine slide artists, slide critics, four art director rounds on the evidence frame and three panel rounds. A Falcon box camera on a solar pole at a Round Rock curb with an oncoming sedan (1), a road as calendar with one skip line per year and the Falcon at the 2022 line (2), a specimen tray of Falcon heads with bronze grant plates (3), a crosswalk of fresh bars and ground-off ghosts (4), a man at a kitchen window under a lit lens (5), the Falcon head up close with its three reasons on enamel tags (6), a county relief of the neighbouring towns (7), a granite numeral before the lit Capitol (8), the city limit sign at night with one far lens still recording (9).
- 2026-12-17 BESPOKE, LOOK V2 wonder tone. A sunlit lot of kit crossovers, one stall per listed vehicle, with dusk gold marking only the net rise from December 1st to December 14th: a robotaxi nose on in its stall (1), the whole lot from a parallel camera (2), a striping relief with a curb at each report's total (3), a woman between two plate stacks at one millimetre a plate (4), the striping frontier from a drone (5), an aluminium sheet of company bars on a violet sweep (6), an empty entry checkpoint (7), one blank plate pulled from a stack (8), the far kerb looking back at the full lot (9).

December 17th especially: no plate stacks, no studio sweep of bars, no lot or aerial grid.

## The figures (window.FIG, exactly)
`{"cells_per_image": 38}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- exactly FIG.cells_per_image lymphocytes, counted in code
- large cells boxed in the accent, small cells in a quiet violet box
- the relief report shows two or more materials, real height and casts
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
