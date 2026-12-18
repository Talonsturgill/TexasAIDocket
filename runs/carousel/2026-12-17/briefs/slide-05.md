# Slide brief, frame 5 of 9, 2026-12-17 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-17/slides`, your file `out/2026-12-17/slides/slide-05.html`
- your private render dir: `out/2026-12-17/work/render-05`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-17/slides --out-dir out/2026-12-17/work/render-05 --only 5`. Never render into `out/2026-12-17/render`.
- concepts: `out/2026-12-17/briefs/slide-05.concepts.md` (three concepts, your pick and why)
- notes longer than your hand-back: `out/2026-12-17/work/notes-05.md`
- the spine chassis: `assets/js/deck/2026-12-17-fulllot-bespoke.js` (global `CH`). It declares tone wonder, light az -60 el 24 (a honey key from the left, casts run to the lower right), sky preset v2wonder, accent #E0956A. It builds two kit models the kit lacks, read their header comments before use: `fleet_lot` (options blocks [{n, color}], cols, fresh [from, to), freshColor, wear, tail, stops, cars, carScale; userData.stallAt(i), count, stalls, extent; one 2.7 x 5.5 m stall per vehicle, instanced low detail cars) and `plate_stack` (options bands [{n, color}], pitch 0.001, fan {index, out, flip}; userData.count, height, fan; one 1 mm blank plate per vehicle). It exposes coding paints `CH.TESLA` (cobalt) `CH.WAYMO` (limestone pearl) `CH.OTHERS` (mesquite), `CH.ACCENT`, `CH.accentMat()`, `CH.ASPHALT CH.PAINT CH.BLUEBONNET`, `CH.STALL`, `CH.WOMAN` (the recurring woman: `K.make('person', Object.assign({}, CH.WOMAN, {pose: ...}))`), and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.rig`, `CH.put`, `CH.rectOf`. CH.boot installs the kit models. A smoke render proved both models: `out/2026-12-17/tmp/smoke/slides/slide-01.html`. A shipped bespoke slide for file shape: `runs/carousel/2026-12-16/slides/slide-04.html` (copy the shape, never the picture). The fleet_lot is heavy at full count: instance it once, keep its camera far enough that fog does the far field, and keep every car present.

## The beat
THE LAST TWO WEEKS. Know that 85 percent of the net rise in the last two weeks was one company. c37 c38 c119 c120. Figure total_add_2wk. Picture: The newest block of the lot from a drone at 25 m, freshly striped stalls holding cobalt, limestone and one mesquite car, with a striping worker and a line cart on the last stall line.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
The newest block of the lot from a drone at 25 m, freshly striped stalls holding cobalt, limestone and one mesquite car, with a striping worker and a line cart on the last stall line. Largest object and craft: The fresh block of striped stalls, kit model fleet_lot fresh rows only with older worn rows behind, K.make('pavement_bar') fresh lines in the accent, K.make('person', { worker, vest }), wonder sky band above a high horizon. Shot WIDE. Render route suggested: txthree. Bleeds: left, right, bottom. Why: A drone oblique over the newest stalls makes the two weeks' additions a block a reader can count, with a worker for scale. 

Bands planned: Top third, a cobalt band of sky above a high horizon with the type. Middle third, the worn older rows beyond the fresh block. Bottom third, the fresh gold-striped stalls lit by the key, the cars with their cast shadow on textured asphalt and the worker with the line cart on the last line.
Focal: The striping worker on the last fresh line, lit from the camera side

Type place: yours to decide where this picture leaves quiet; the deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `The last two weeks`
- counter: `05 / 09`
- headline (verbatim): `The list rose by 532 in 13 days. Tesla Robotaxi's line rose by 454.`
- dek (verbatim): `Waymo's line rose by 77. All the other lines together rose by a net 1. Tesla Robotaxi's line is 85 percent of that net rise.`
- labels: []
- claim ids (the `src` furniture): `c37 c38 c119 c120 c36 c118 c111 c116`

Every sentence stays word for word.

## The spine
- Tone wonder, `TXT.V2_WORLD.wonder` / `v2wonder`: cobalt zenith over a peach horizon, a honey key, shadows lean violet and navy, never black. Studio frames stand in `TXT.studio(R, CH.studioOpts())` in the wonder tone. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: the net rise between the December 1st and December 14th reports. On this frame: the fresh stall stripes of the newest block, FIG.total_add_2wk stalls. Never anywhere else, never a label, never on type.
- THE SCALE: one vehicle is one stall and one plate, the same dimensions on every frame. Coding paints are a coding, never a company's livery: Tesla Robotaxi cobalt, Waymo limestone pearl, every other company mesquite.
- Palette: cobalt #2F5DA8, limestone #EDE6D6, mesquite #5E7A4A, violet asphalt #4A4660, bead white paint #F4F1EA, bluebonnet #4F6BD8 (the woman's shirt).
- Honesty: no company logo, lettering or recognisable product design (the crossovers are generic); no legible plate number or text in the art; numerals go in DOM type or pills from FIG; no safety verdict on any company; the 532 and 454 are NET rises between two report totals, never "added cars".

## The neighbours
- frame 4: TESLA ROBOTAXI. Feel 2.1 times in 46 days in the body. c104 c101 c119 c116. Figure dec14_tesla. Picture: A woman in a bluebonnet blue shirt between two stacks of blank license plates, one plate per vehicle at one millimetre a plate, the shorter at her hip and the taller above her head. Render txthree.
- frame 6: EVERYONE ELSE. Know that the other sixteen hold 848 together and barely moved. c117 c119 c120 c121. Figure others_total_dec14. Picture: The December 14th report's company lines stamped into a letter-size aluminium sheet, each line carrying a raised bar one unit per vehicle, the Tesla and Waymo bars running off the right edge. Render txbench.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
- 2026-12-09 BESPOKE, LOOK V2 watch tone, nine slide artists, a flow pass, an art director audition over three repairs and three panel rounds. A wet cyan nib on a signature line with three margin ticks (1), an oxblood reporter bay with one clear glass volume (2), a plan relief of two leaves with three against four raised rows (3), two attorneys at one desk under two lamps (4), two card drawers with six and seven guide tabs (5), a paper trail of notice, response and embossed order on violet felt (6), two orders on buckram folders on a walnut hearing table (7), an orthographic steel rule with three brass stop blocks corner to corner on felt (8), a fanned tear-off calendar of 23 leaves beside a signed filing on pine (9).
- 2026-12-11 BESPOKE, LOOK V2 wonder tone, nine slide artists, an art director audition over three repairs and three panel rounds. A crew member under a violet smoke lid with a windsock and skid unit (1), a plan relief of nested burned squares drawn to area (2), a helicopter in hover with its mint track to a staked ring (3), four craft with one mint tube each converging on a target (4), a laptop map on a tailgate with a mint route climbing off the screen (5), five job stations on a range under a hovering helicopter (6), a bucket drop through torn smoke (7), a gold ingot across a two band limestone base (8), an unclad red primer hangar frame with the mint path landing on an empty pad (9).
- 2026-12-15 BESPOKE, LOOK V2 explainer tone, nine slide artists, slide critics, an art director audition and three panel rounds. An empty air ride seat facing the wheel with a slack belt and the interstate through the open door (1), a safety observer with hands off the wheel and seven logbooks (2), a county relief with the driver-out leg raised on the route inlay (3), the tractor and van in the next lane with empty seats through the glass (4), five machined columns against a 0 to 100 staff and an empty acrylic sleeve (5), a buckle latched across an empty cushion (6), two tape reels sized by miles on diamond plate (7), a field of 37 empty seats on a studio sweep (8), the tractor head on at dusk with a shade edge at its tyres (9).
- 2026-12-16 BESPOKE, LOOK V2 watch tone, nine slide artists, slide critics, four art director rounds on the evidence frame and three panel rounds. A Falcon box camera on a solar pole at a Round Rock curb with an oncoming sedan (1), a road as calendar with one skip line per year and the Falcon at the 2022 line (2), a specimen tray of Falcon heads with bronze grant plates (3), a crosswalk of fresh bars and ground-off ghosts (4), a man at a kitchen window under a lit lens (5), the Falcon head up close with its three reasons on enamel tags (6), a county relief of the neighbouring towns (7), a granite numeral before the lit Capitol (8), the city limit sign at night with one far lens still recording (9).

December 15th especially: no empty driver seat, no cab interior, no hands off a wheel.

## The figures (window.FIG, exactly)
`{"total_add_2wk": 532, "tesla_add_2wk": 454, "waymo_add_2wk": 77, "others_add_2wk": 1, "days_dec01_dec14": 13, "tesla_add_share_2wk_pct": 85}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the fresh block of striped stalls is present and modelled with material and contact, and owns at least half the frame height at 432 px
- the fresh stripes read brighter than the worn ones behind
- the worker stands at least 120 px tall with a contact shadow
- the one mesquite car is findable at 432 px
- no legible text or logo is drawn in the art
- the accent appears only as described above
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
