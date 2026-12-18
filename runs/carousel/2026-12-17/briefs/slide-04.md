# Slide brief, frame 4 of 9, 2026-12-17 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/2026-12-17/slides`, your file `out/2026-12-17/slides/slide-04.html`
- your private render dir: `out/2026-12-17/work/render-04`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-17/slides --out-dir out/2026-12-17/work/render-04 --only 4`. Never render into `out/2026-12-17/render`.
- concepts: `out/2026-12-17/briefs/slide-04.concepts.md` (three concepts, your pick and why)
- notes longer than your hand-back: `out/2026-12-17/work/notes-04.md`
- the spine chassis: `assets/js/deck/2026-12-17-fulllot-bespoke.js` (global `CH`). It declares tone wonder, light az -60 el 24 (a honey key from the left, casts run to the lower right), sky preset v2wonder, accent #E0956A. It builds two kit models the kit lacks, read their header comments before use: `fleet_lot` (options blocks [{n, color}], cols, fresh [from, to), freshColor, wear, tail, stops, cars, carScale; userData.stallAt(i), count, stalls, extent; one 2.7 x 5.5 m stall per vehicle, instanced low detail cars) and `plate_stack` (options bands [{n, color}], pitch 0.001, fan {index, out, flip}; userData.count, height, fan; one 1 mm blank plate per vehicle). It exposes coding paints `CH.TESLA` (cobalt) `CH.WAYMO` (limestone pearl) `CH.OTHERS` (mesquite), `CH.ACCENT`, `CH.accentMat()`, `CH.ASPHALT CH.PAINT CH.BLUEBONNET`, `CH.STALL`, `CH.WOMAN` (the recurring woman: `K.make('person', Object.assign({}, CH.WOMAN, {pose: ...}))`), and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.rig`, `CH.put`, `CH.rectOf`. CH.boot installs the kit models. A smoke render proved both models: `out/2026-12-17/tmp/smoke/slides/slide-01.html`. A shipped bespoke slide for file shape: `runs/carousel/2026-12-16/slides/slide-04.html` (copy the shape, never the picture). The fleet_lot is heavy at full count: instance it once, keep its camera far enough that fog does the far field, and keep every car present.

## The beat
TESLA ROBOTAXI. Feel 2.1 times in 46 days in the body. c104 c101 c119 c116. Figure dec14_tesla. Picture: A woman in a bluebonnet blue shirt between two stacks of blank license plates, one plate per vehicle at one millimetre a plate, the shorter at her hip and the taller above her head.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
A woman in a bluebonnet blue shirt between two stacks of blank license plates, one plate per vehicle at one millimetre a plate, the shorter at her hip and the taller above her head. Largest object and craft: The tall plate stack, K.make('person', { pose look up }) and kit model plate_stack (0.305 by 0.152 m blank plates, brushed aluminium back, white face, no text), TXT.studio wonder sweep, contact shadows. Shot MEDIUM. Render route suggested: txthree. Bleeds: bottom. Why: Two stacks at one scale beside a person put a growth multiple in the body, which a bar chart can't. THIS IS THE SHOWSTOPPER FRAME.

Bands planned: Top third, the top of the tall stack with its gold band above her head against the sweep. Middle third, her face turned up and the short stack's top at her hip. Bottom third, both stacks and her feet on the lit sweep, each with a soft contact shadow and the plate edge texture catching the key.
Focal: The tall stack's gold top band against the peach sweep, with her upturned face

Type place: yours to decide where this picture leaves quiet; the deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `Tesla Robotaxi`
- counter: `04 / 09`
- headline (verbatim): `Tesla Robotaxi's line rose to 2.1 times its size in 46 days.`
- dek (verbatim): `It read 1,080 on October 29th and 2,295 on December 14th. Each plate is one vehicle. The 454 gold plates on top are the net rise since December 1st.`
- labels: ["October 29th", "December 14th"]
- claim ids (the `src` furniture): `c104 c101 c119 c116 c37 c111`

Every sentence stays word for word.

## The spine
- Tone wonder, `TXT.V2_WORLD.wonder` / `v2wonder`: cobalt zenith over a peach horizon, a honey key, shadows lean violet and navy, never black. Studio frames stand in `TXT.studio(R, CH.studioOpts())` in the wonder tone. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: the net rise between the December 1st and December 14th reports. On this frame: the top band of the tall stack, FIG.tesla_add_2wk plates. Never anywhere else, never a label, never on type.
- THE SCALE: one vehicle is one stall and one plate, the same dimensions on every frame. Coding paints are a coding, never a company's livery: Tesla Robotaxi cobalt, Waymo limestone pearl, every other company mesquite.
- Palette: cobalt #2F5DA8, limestone #EDE6D6, mesquite #5E7A4A, violet asphalt #4A4660, bead white paint #F4F1EA, bluebonnet #4F6BD8 (the woman's shirt).
- Honesty: no company logo, lettering or recognisable product design (the crossovers are generic); no legible plate number or text in the art; numerals go in DOM type or pills from FIG; no safety verdict on any company; the 532 and 454 are NET rises between two report totals, never "added cars".

## The neighbours
- frame 3: FOUR REPORTS. Know how fast the lot filled, report by report. c101 c102 c106 c107. Figure dec14_total. Picture: A plan relief of the lot's striping, stall lines raised as thermoplastic, with four raised concrete curbs marking where the fill stood at each of four reports. Render txbench.
- frame 5: THE LAST TWO WEEKS. Know that 85 percent of the net rise in the last two weeks was one company. c37 c38 c119 c120. Figure total_add_2wk. Picture: The newest block of the lot from a drone at 25 m, freshly striped stalls holding cobalt, limestone and one mesquite car, with a striping worker and a line cart on the last stall line. Render txthree.
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
- 2026-12-09 BESPOKE, LOOK V2 watch tone, nine slide artists, a flow pass, an art director audition over three repairs and three panel rounds. A wet cyan nib on a signature line with three margin ticks (1), an oxblood reporter bay with one clear glass volume (2), a plan relief of two leaves with three against four raised rows (3), two attorneys at one desk under two lamps (4), two card drawers with six and seven guide tabs (5), a paper trail of notice, response and embossed order on violet felt (6), two orders on buckram folders on a walnut hearing table (7), an orthographic steel rule with three brass stop blocks corner to corner on felt (8), a fanned tear-off calendar of 23 leaves beside a signed filing on pine (9).
- 2026-12-11 BESPOKE, LOOK V2 wonder tone, nine slide artists, an art director audition over three repairs and three panel rounds. A crew member under a violet smoke lid with a windsock and skid unit (1), a plan relief of nested burned squares drawn to area (2), a helicopter in hover with its mint track to a staked ring (3), four craft with one mint tube each converging on a target (4), a laptop map on a tailgate with a mint route climbing off the screen (5), five job stations on a range under a hovering helicopter (6), a bucket drop through torn smoke (7), a gold ingot across a two band limestone base (8), an unclad red primer hangar frame with the mint path landing on an empty pad (9).
- 2026-12-15 BESPOKE, LOOK V2 explainer tone, nine slide artists, slide critics, an art director audition and three panel rounds. An empty air ride seat facing the wheel with a slack belt and the interstate through the open door (1), a safety observer with hands off the wheel and seven logbooks (2), a county relief with the driver-out leg raised on the route inlay (3), the tractor and van in the next lane with empty seats through the glass (4), five machined columns against a 0 to 100 staff and an empty acrylic sleeve (5), a buckle latched across an empty cushion (6), two tape reels sized by miles on diamond plate (7), a field of 37 empty seats on a studio sweep (8), the tractor head on at dusk with a shade edge at its tyres (9).
- 2026-12-16 BESPOKE, LOOK V2 watch tone, nine slide artists, slide critics, four art director rounds on the evidence frame and three panel rounds. A Falcon box camera on a solar pole at a Round Rock curb with an oncoming sedan (1), a road as calendar with one skip line per year and the Falcon at the 2022 line (2), a specimen tray of Falcon heads with bronze grant plates (3), a crosswalk of fresh bars and ground-off ghosts (4), a man at a kitchen window under a lit lens (5), the Falcon head up close with its three reasons on enamel tags (6), a county relief of the neighbouring towns (7), a granite numeral before the lit Capitol (8), the city limit sign at night with one far lens still recording (9).

December 15th especially: no empty driver seat, no cab interior, no hands off a wheel.

## The figures (window.FIG, exactly)
`{"oct29_tesla": 1080, "dec01_tesla": 1841, "dec14_tesla": 2295, "tesla_add_2wk": 454, "tesla_multiple_7wk": 2.1, "days_oct29_dec14": 46}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the tall plate stack is present and modelled with material and contact, and stands at least 60 percent of the frame height, with the woman at least 45 percent at 432 px
- both stacks and the person stand on the sweep with contact shadows
- the tall stack rises above her head and the short one stops near her hip
- the gold band is the top of the tall stack only
- no legible text, plate number or emblem is drawn
- the accent appears only as described above
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
