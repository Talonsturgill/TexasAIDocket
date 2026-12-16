# Carousel, December 15th, 2026: the empty seat

## The story, and what the fact check did to it

Kodiak AI announced on December 14th, 2026 (c1) what it calls a daily commercial driverless highway service (c2). Its first driverless route for IKEA ran on Saturday, December 5th, between Dallas and Houston (c3), and it now runs driverless operations for IKEA every day on that lane without a human inside the cab (c4). Inter IKEA Group is its first driverless customer (c5). The lane is 219 miles along Interstate 45 (c27, c37), a leg of IKEA's 292 mile route from its Baytown distribution center to its Frisco store (c38), and Kodiak has hauled it with safety drivers in the cab since 2019 (c34). In September its trucks ran between its Lancaster hub and Houston without human intervention, and the safety observer never touched the wheel (c29, c30). Before launch it says it completed a highway launch safety case, a structured argument supported by evidence (c7, c40), and it tracked an Autonomy Readiness Measure, the share of that case materially complete, at 84, 86, 91, 93 and 96 percent from February to September (c39, c31, c41, c32), expecting 100 (c33). It says it has delivered nearly 1,400 loads and driven more than 800,000 miles carrying IKEA products (c6), completed approximately 300,000 unsupervised miles with no one in the cab (c10), and runs its driverless technology in 37 trucks in an industrial application with no human aboard (c9). Kodiak calls the launch its first step toward scaling long-haul driverless trucking (c12).

The fact check refused: TechCrunch's account that the IKEA service is one truck and five by year end (techcrunch.com disallows this project in robots.txt, so it can't be cited), any IKEA executive quote (the release has none), Interstate 45 as named in the December release (it names Dallas and Houston only, so I-45 comes from the September release, c27), and the 300,000 miles tied to the Permian. Not in any source: how many trucks run the lane, who drives the first and last miles of the IKEA route, where Kodiak's Houston facility sits, and any regulator that reviewed the safety case. Every figure here is the company's own.

Docket item tx-2026-0198, Dallas and Harris counties, moved to decided December 15th.

## Why this story

AI in use on an application beat, on a road millions of Texans drive, announced the day before this run, on a primary source the record already holds. Passed over: In re Hughey at the Supreme Court of Texas (admitted to the record as tx-2026-0424, a courtroom story the December 9th deck already told in Rule 13), ERCOT's Batch Zero audit (admitted as tx-2026-0425, a filing story on the beat the record carries most), Apple's Mac mini assembly in Houston (company release only, not yet in the record), and Parkland Health pausing an AI tool (journalism only). `dedupe_check` cleared tx-2026-0198 against 22 decks in the thirty day window, and `story_guard` cleared it on all nine platforms against 126 posts.

## Why this treatment, and what was grafted

Base: THE EMPTY SEAT. The one fact a Texan feels is that a seat that held a person since 2019 holds nobody since December 5th, and every figure in the deck is measured against that seat. Tone EXPLAINER, not the pitched people, because the deck is an inspection of a company's own claims, people ran December 7th and explainer last ran December 6th. Grafted from THE MEASURED LANE: the readiness measure as machined columns against a 0 to 100 staff with an empty target column (frame 5), and the miles as two separate reels that never nest (frame 7). Grafted from FOLLOW THE LOAD: the county relief with the route inlaid and the driver-out leg raised (frame 3), and the honesty rule that a driverless tractor is drawn only on the claimed leg, never at Baytown or Frisco. Declined: the 1,400 sheet paper pile (a dispatch desk and a hand the claims don't describe), the safety case binder with 100 tabs (illustrative tabs read as a claim that the measure reached 100), the shared Lancaster bookend (two near identical frames on a difference gate), the folded ribbon trays (a third relief).

## The spine

`assets/js/deck/2026-12-15-emptyseat-bespoke.js`. LOOK V2, tone EXPLAINER (v2explainer), bespoke. Cerulean sky, ice blue, near white key, indigo fill, shadows lean indigo, never black.

THE ACCENT is dusk gold #E0956A and means ONE thing: no human inside the cab. It is drawn only where a cab or a mile has nobody in it: the slack unworn seat belt, the driver-out leg, the unsupervised miles, the empty seats. Never the observer's miles, never a label colour for anything else, never the type.

### Palette

| token | hex | role |
|---|---|---|
| accent | #E0956A | dusk gold, no human inside the cab, only |
| cerulean | #3F8FD8 | the sky over I-45 |
| indigo | #2A1E78 | shadows and type washes, never black |
| bluebonnet | #4E5FA8 | the tractor, one hull colour on every frame |
| limestone | #EDE6D6 | the 53 ft van |
| straw | #D8B878 | December bermuda verges |
| post oak | #A5552F | post oak savannah and Carrizo sand shoulders |

CONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE, VALUE_ARC
1. MOTIF_EVOLUTION of the seat and its belt: empty at speed with the belt slack in gold (1), occupied by the observer with hands off the wheel (2), seen through glass from the next lane (4), multiplied to 37 empty seats (8), the empty cab glass on the close (9).
2. CAMERA_MOVE: one tractor, seed 15, bluebonnet hull, limestone van, on frames 1, 2, 4 and 9, seen from the passenger seat, from the passenger seat again with the observer, from the next lane, and from the shoulder ahead.
3. VALUE_ARC: bright morning in the cab (1, 2), plan under the key (3), midday on the interstate (4), the studio (5, 8), late afternoon light on the close (9).

## THE NINE BEATS

1. NOBODY IN THE SEAT. Feel the jolt, the wheel is turned and no hand is on it. Know Kodiak now runs driverless for IKEA every day between Dallas and Houston with no human inside the cab, first run December 5th. c4 c3 c2. Figure humans_in_cab_daily_run (zero, so no person is placed and the gold belt hangs slack). Picture: inside a sleeper cab from the passenger seat, the empty driver's seat filling the left, slack gold belt, wheel a few degrees off centre, I-45 concrete and straw verges through the windscreen. The cover opens the question frame 5 and 6 answer: who said it was ready?
2. SEVEN YEARS WITH A DRIVER. Feel this seat had a person in it. Know Kodiak hauled this lane with safety drivers in the cab since 2019, and the observer never touched the wheel. c34 c30 c29. Figure years_with_driver (seven driver's logbooks stacked on the dash, one per year, read from FIG). Picture: the same cab from the passenger seat, the observer in a work shirt seated, hands in the lap, gaze on the road. No accent.
3. THREE QUARTERS OF THE ROUTE. Know the driver-out leg is 219 miles of IKEA's 292 mile route from Baytown to Frisco. c37 c38 c27 c29. Figures lane_miles, ikea_route_miles, driverless_share_of_route_pct. Picture: a plan material relief of the real counties from Collin and Denton to Harris and Chambers, the whole route a steel inlay, the 219 mile leg raised in gold, pins at Baytown, Houston, Lancaster, Dallas and Frisco. The leg's ends are labelled as areas, never addresses.
4. THE NEXT LANE. Feel that could be my car. Know this runs every day on the interstate Texans drive between Dallas and Houston. c4 c27. Figure interstate (the route shield's number, read from FIG). Picture: I-45 at road level from the left lane, the bluebonnet tractor and limestone van at speed three quarter front in the right lane, the empty seat and gold belt readable through the side glass, a pickup's rear quarter bleeding off left with its driver's head turned toward the truck.
5. THE YARDSTICK. Know Kodiak's Autonomy Readiness Measure, the share of its safety case materially complete, went 84, 86, 91, 93 and 96 percent from February to September, toward 100. It is Kodiak's own measure. c39 c31 c41 c32 c33. Figures arm_series, arm_target_pct. Picture: five machined aluminium columns at true month spacing on one rail, heights read from FIG, against a surveyor's staff with 0 and 100, and an empty clear acrylic column at 100. Nothing filled to 100.
6. THE ARGUMENT IN PLACE OF A DRIVER. Know Kodiak says it completed its highway launch safety case, a structured argument supported by evidence, before launch, and the release names no regulator that reviewed it. c7 c40. Figure none beyond the frame's own count of nothing. Picture: a macro of the empty driver's seat cushion with the gold belt buckled across nothing, the buckle latched and the webbing flat over an empty seat, the dash and wheel soft behind. Absence scoped to the fetched December 14th release.
7. THE MILES BEHIND IT. Know nearly 1,400 loads and more than 800,000 miles carrying IKEA products, and approximately 300,000 unsupervised miles with no one in the cab, two separate tallies. c6 c10 c36. Figures ikea_miles_more_than, unsupervised_miles_approx, ikea_loads_nearly. Picture: a plan relief of two reels of surveyor's steel tape on diamond plate, wound area proportional to the miles (radius from the square root, computed in the slide), the 800,000 tape bright steel, the 300,000 tape gold. Side by side, never nested.
8. NOT ONE SEAT. Know Kodiak's driverless technology already runs in 37 trucks in an industrial application with no human aboard, off the highway. c9. Figure industrial_driverless_trucks (37 seats instanced from FIG). Picture: an axonometric field of 37 identical empty air ride seats on the explainer studio sweep, only the belts gold. No truck, no road, no place.
9. THE FIRST STEP. Feel what comes next. Know Kodiak calls the IKEA launch its first step toward scaling long-haul driverless trucking, and its chief executive says driverless long haul has moved from promise to reality. c12 c11 c2. Figure none. Picture: low on the shoulder ahead of the tractor, a worm's eye at the bumper, grille and sensor pods, the windscreen showing the empty seat, the lane running out behind under late light.

## CRAFT PLAN

VALUE CUT: frame 5. The deck turns from the road to the studio and back.

| slide | shot | largest object, and how it is modelled |
|---|---|---|
| 01 | MEDIUM | the empty driver's air ride seat in semi_cab_interior, charcoal vinyl with stitched bolsters, a slack gold webbing belt from the B pillar retractor, the wheel turned, glass carrying sky, sun through the windscreen |
| 02 | MEDIUM | the observer seated, kit person, hands in the lap, seven logbooks on the dash with worn edges, the same cab under the same morning |
| 03 | AERIAL | real county plates as a material relief, plaster and seams, a steel inlay route, a raised gold enamel leg, brass pins casting under the chassis key |
| 04 | WIDE | the bluebonnet tractor and limestone van, clearcoat with road film, sensor pods, contact shadow on jointed concrete, straw verges, a pickup in the near lane |
| 05 | CLOSE | five turned aluminium columns with chamfered caps, anodised base rail, an acrylic target column, a surveyor's staff, soft contact on the studio sweep |
| 06 | MACRO | the seat cushion and latched buckle, vinyl grain, gold webbing weave, a stitched seam, the key raking across it |
| 07 | AERIAL | two steel tape reels on diamond plate, cast hubs and flanges, spiral coil grooves, a gold tape and a steel tape bleeding off the edges |
| 08 | WIDE | 37 air ride seats on the studio sweep, rubber bellows, scissor bases, gold belts, each with a contact shadow |
| 09 | CLOSE | the tractor's nose at bumper height, chrome grille, sensor pods, road film, the empty seat behind the glass, the lane running out |

Showstopper frame: 04, its depth made by linear perspective along the lanes, occlusion of the van by the tractor, aerial fade toward the horizon, contact and cast shadow on the concrete, and a texture gradient in the verge grass
Tonal arc: bright morning in the cab, plan under the key, midday on the interstate, the studio, late light on the close.

## SLIDE DOSSIERS

Bespoke: the artist composed each picture and placed its type; rects are the frame as built.

```yaml
slide: 1
layout: CLOSE_CROP
primary_image:
  subject: "the empty driver's air ride seat seen from the sleeper, the turned wheel and Interstate 45 through the windscreen, a slack dusk gold belt"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'slack belt only'
claims: [c4, c3, c2]
type:
  kicker: "Nobody in the seat"
  hook: "Nobody sits in this driver's seat anymore, so who said the truck was ready?"
  dek: "Kodiak says it now runs a daily driverless service for IKEA between Dallas and Houston with no human inside the cab. The first run was Saturday, December 5th."
job: "NOBODY IN THE SEAT. Feel the jolt, the wheel is turned and no hand is on it. Know Kodiak now runs driverless for IKEA every day between Dallas and Houston with no human inside the cab, first run December 5th. c4 c3 c2. Figure humans_in_cab_daily_run (zero, so no person is placed and the gold belt hangs slack). Picture: inside a sleeper cab from the passenger seat, the empty driver's seat filling the left, slack gold belt, wheel a few degrees off centre, I-45 concrete and straw verges through the windscreen. The cover opens the question frame 5 and 6 answer: who said it was ready?"
numerals:
- value: '5th'
  value_from: figures.first_driverless_date
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the windscreen's cerulean sky band over the interstate, quiet for the headline and dek. Middle third, the road running north through the glass, a sedan ahead, the wheel turned with no hand on it. Bottom third, the seat cushion and bolsters lit by the key, the dusk gold belt hanging slack across the vinyl, contact shadows into the footwell."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "the empty driver's air ride seat seen from the sleeper, the turned wheel and Interstate 45 through the windscreen, a slack dusk gold belt"
art:
  technique: "txthree, semi_cab_interior and kit models under TXT.sky v2explainer"
  why_this_technique: "NOBODY IN THE SEAT. Feel the jolt, the wheel is turned and no hand is on it. Know Kodiak now runs driverless for IKEA every day between Dallas and Houston with no human inside the cab, first run Decem"
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "the empty driver's air ride seat in semi_cab_interior, charcoal vinyl with stitc is present and modelled, never a flat primitive"
- "the empty driver's air ride seat in semi_cab_interior, charcoal vinyl with stitc owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: humans_in_cab_daily_run
  drives: "occupant mark count, the number of person models placed in the driver's seat, set to FIG.humans_in_cab_daily_run with a check that throws"
```

```yaml
slide: 2
layout: FIGURE_SCALE
primary_image:
  subject: "the safety observer seated with hands off the wheel and seven logbooks on the dash, in the same cab"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'none'
claims: [c34, c29, c30]
type:
  kicker: "A driver since 2019"
  hook: "Kodiak hauled freight on the Dallas to Houston route with safety drivers in the cab since 2019."
  dek: "Ahead of launch, Kodiak said its trucks were completing deliveries between its Lancaster hub and Houston without human intervention. The safety observer never touched the wheel."
job: "SEVEN YEARS WITH A DRIVER. Feel this seat had a person in it. Know Kodiak hauled this lane with safety drivers in the cab since 2019, and the observer never touched the wheel. c34 c30 c29. Figure years_with_driver (seven driver's logbooks stacked on the dash, one per year, read from FIG). Picture: the same cab from the passenger seat, the observer in a work shirt seated, hands in the lap, gaze on the road. No accent."
numerals:
- value: '2019'
  value_from: figures.lane_since_year
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the windscreen with I-45 concrete and straw verges and the logbooks on the lit dash. Middle third, the observer's hands resting in his lap with air between them and the wheel rim. Bottom third, a lit foreground of his work trousers, the seat cushion texture and the passenger side carrying the headline column, each with a contact shadow."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "the safety observer seated with hands off the wheel and seven logbooks on the dash, in the same cab"
art:
  technique: "txthree, semi_cab_interior and kit models under TXT.sky v2explainer"
  why_this_technique: "SEVEN YEARS WITH A DRIVER. Feel this seat had a person in it. Know Kodiak hauled this lane with safety drivers in the cab since 2019, and the observer never touched the wheel. c34 c30 c29. Figure year"
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "the observer seated, kit person, hands in the lap, seven logbooks on the dash wi is present and modelled, never a flat primitive"
- "the observer seated, kit person, hands in the lap, seven logbooks on the dash wi owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: years_with_driver
  drives: "logbook count on the dash set to FIG.years_with_driver in code with a check that throws"
```

```yaml
slide: 3
layout: MAP
primary_image:
  subject: "a plan material relief of the counties from Collin and Denton to Harris and Chambers with the route inlaid in steel and the driver-out leg raised in dusk gold"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'raised driver-out leg only'
claims: [c37, c38, c27]
type:
  kicker: "The driver-out leg"
  hook: "The driver-out leg is 219 miles of IKEA's 292 mile route from Baytown to Frisco."
  dek: "That leg runs primarily along Interstate 45 between Kodiak's Houston and Dallas-area facilities. It is 75 percent of the route by distance."
job: "THREE QUARTERS OF THE ROUTE. Know the driver-out leg is 219 miles of IKEA's 292 mile route from Baytown to Frisco. c37 c38 c27 c29. Figures lane_miles, ikea_route_miles, driverless_share_of_route_pct. Picture: a plan material relief of the real counties from Collin and Denton to Harris and Chambers, the whole route a steel inlay, the 219 mile leg raised in gold, pins at Baytown, Houston, Lancaster, Dallas and Frisco. The leg's ends are labelled as areas, never addresses."
numerals:
- value: '219'
  value_from: figures.lane_miles
- value: '292'
  value_from: figures.ikea_route_miles
- value: '45'
  value_from: figures.interstate
- value: '75'
  value_from: figures.driverless_share_of_route_pct
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the Blackland county plates of Collin, Denton and Dallas with their pins and engraved seams. Middle third, the steel route channel on its diagonal with the raised gold leg and its long cast shadow. Bottom third, the coastal relief of Harris and Chambers in green grain, the Baytown pin's cast shadow, the satin bay at a lower depth and the western counties carrying the type."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "a plan material relief of the counties from Collin and Denton to Harris and Chambers with the route inlaid in steel and the driver-out leg raised in dusk gold"
art:
  technique: "TXBENCH.relief plan relief under the chassis key"
  why_this_technique: "THREE QUARTERS OF THE ROUTE. Know the driver-out leg is 219 miles of IKEA's 292 mile route from Baytown to Frisco. c37 c38 c27 c29. Figures lane_miles, ikea_route_miles, driverless_share_of_route_pct."
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "real county plates as a material relief, plaster and seams, a steel inlay route is present and modelled, never a flat primitive"
- "real county plates as a material relief, plaster and seams, a steel inlay route owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: driverless_share_of_route_pct
  drives: "the gold leg's drawn length as FIG.lane_miles over FIG.ikea_route_miles of the steel inlay, checked against FIG.driverless_share_of_route_pct, throws on mismatch"
```

```yaml
slide: 4
layout: FULL_BLEED
primary_image:
  subject: "the bluebonnet tractor and limestone van at road level on Interstate 45, two empty seats and a slack gold belt seen through clear side glass, a pickup driver looking over"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'slack belt seen through the glass only'
claims: [c4, c27, c37]
type:
  kicker: "The next lane"
  hook: "Kodiak's driverless IKEA run happens every day on a lane that runs primarily along Interstate 45."
  dek: "The lane connects the Dallas-Fort Worth and Houston metropolitan areas. Drivers on that interstate now share it with a cab nobody sits in."
job: "THE NEXT LANE. Feel that could be my car. Know this runs every day on the interstate Texans drive between Dallas and Houston. c4 c27. Figure interstate (the route shield's number, read from FIG). Picture: I-45 at road level from the left lane, the bluebonnet tractor and limestone van at speed three quarter front in the right lane, the empty seat and gold belt readable through the side glass, a pickup's rear quarter bleeding off left with its driver's head turned toward the truck."
numerals:
- value: '45'
  value_from: figures.interstate
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the open cerulean sky over the van's roofline carrying the headline and dek. Middle third, the bluebonnet tractor three quarter front with the empty seat and gold belt through its glass, the pickup driver looking over. Bottom third, a foreground of jointed concrete lanes with dashed stripes, road film texture, a contact shadow under every tyre and straw verges in raking light."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "the bluebonnet tractor and limestone van at road level on Interstate 45, two empty seats and a slack gold belt seen through clear side glass, a pickup driver looking over"
art:
  technique: "txthree, kit semi_truck (CH.TRUCK) and highway under TXT.sky v2explainer, the cab opened and its seats built in the slide"
  why_this_technique: "THE NEXT LANE. Feel that could be my car. Know this runs every day on the interstate Texans drive between Dallas and Houston. c4 c27. Figure interstate (the route shield's number, read from FIG). Pict"
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "the bluebonnet tractor and limestone van, clearcoat with road film, sensor pods is present and modelled, never a flat primitive"
- "the bluebonnet tractor and limestone van, clearcoat with road film, sensor pods owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
```

```yaml
slide: 5
layout: DIAGRAM
primary_image:
  subject: "five machined aluminium columns at the readiness readings, a surveyor's staff from 0 to 100 and an empty acrylic column at 100"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'none'
claims: [c39, c41, c31, c32, c33]
type:
  kicker: "The yardstick"
  hook: "Kodiak's own readiness measure went from 84 percent in February to 96 percent in September."
  dek: "The measure is the share of its safety case materially complete. It read 86 percent in April, 91 in July and 93 in August. Kodiak expected to reach 100 percent."
job: "THE YARDSTICK. Know Kodiak's Autonomy Readiness Measure, the share of its safety case materially complete, went 84, 86, 91, 93 and 96 percent from February to September, toward 100. It is Kodiak's own measure. c39 c31 c41 c32 c33. Figures arm_series, arm_target_pct. Picture: five machined aluminium columns at true month spacing on one rail, heights read from FIG, against a surveyor's staff with 0 and 100, and an empty clear acrylic column at 100. Nothing filled to 100."
numerals:
- value: '84'
  value_from: figures.arm_series
- value: '96'
  value_from: figures.arm_series
- value: '86'
  value_from: figures.arm_series
- value: '91'
  value_from: figures.arm_series
- value: '93'
  value_from: figures.arm_series
- value: '100'
  value_from: figures.arm_target_pct
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet studio sweep carrying the headline and dek, with the taut white line at 100 under them. Middle third, the five slab columns at their month positions, the staff and the empty acrylic sleeve. Bottom third, the lit base rail and the studio floor in the foreground taking an indigo contact shadow from every column, with the month pills."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "five machined aluminium columns at the readiness readings, a surveyor's staff from 0 to 100 and an empty acrylic column at 100"
art:
  technique: "txthree, TXT.studio explainer sweep"
  why_this_technique: "THE YARDSTICK. Know Kodiak's Autonomy Readiness Measure, the share of its safety case materially complete, went 84, 86, 91, 93 and 96 percent from February to September, toward 100. It is Kodiak's own"
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "five turned aluminium columns with chamfered caps, anodised base rail, an acryli is present and modelled, never a flat primitive"
- "five turned aluminium columns with chamfered caps, anodised base rail, an acryli owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: arm_target_pct
  drives: "column height, the empty target column's height and the staff's top mark at FIG.arm_target_pct, with the five reading columns' heights set to its month's reading from FIG.arm_series on one scale, and the empty column to FIG.arm_target_pct, throws on mismatch"
```

```yaml
slide: 6
layout: CLOSE_CROP
primary_image:
  subject: "a macro of the empty driver's seat with the dusk gold belt latched across nothing"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'latched belt only'
claims: [c7, c40, c1]
type:
  kicker: "No regulator named"
  hook: "In place of a driver, Kodiak offers a safety case it calls a structured argument supported by evidence."
  dek: "Kodiak says it completed that highway launch safety case ahead of launch. The December 14th release names no regulator that reviewed it."
job: "THE ARGUMENT IN PLACE OF A DRIVER. Know Kodiak says it completed its highway launch safety case, a structured argument supported by evidence, before launch, and the release names no regulator that reviewed it. c7 c40. Figure none beyond the frame's own count of nothing. Picture: a macro of the empty driver's seat cushion with the gold belt buckled across nothing, the buckle latched and the webbing flat over an empty seat, the dash and wheel soft behind. Absence scoped to the fetched December 14th release."
numerals:
- value: '14th'
  value_from: figures.release_date
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the soft focus windscreen and wheel rim of the cab carrying the headline column on the right. Middle third, the seat back with the dusk gold shoulder belt running across it. Bottom third, the latched buckle on its stalk and the lap belt lying flat across the cushion with a soft contact shadow."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "a macro of the empty driver's seat with the dusk gold belt latched across nothing"
art:
  technique: "txthree, semi_cab_interior and kit models under TXT.sky v2explainer"
  why_this_technique: "THE ARGUMENT IN PLACE OF A DRIVER. Know Kodiak says it completed its highway launch safety case, a structured argument supported by evidence, before launch, and the release names no regulator that rev"
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "the seat cushion and latched buckle, vinyl grain, gold webbing weave, a stitched is present and modelled, never a flat primitive"
- "the seat cushion and latched buckle, vinyl grain, gold webbing weave, a stitched owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
```

```yaml
slide: 7
layout: OBJECT_AND_CAPTION
primary_image:
  subject: "two surveyor's tape reels on a trailer floor in plan, wound area proportional to the miles, the unsupervised tape in gold"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'unsupervised tape only'
claims: [c6, c10]
type:
  kicker: "The miles behind it"
  hook: "Kodiak says it has driven more than 800,000 miles and delivered nearly 1,400 loads carrying IKEA products."
  dek: "A separate tally counts approximately 300,000 unsupervised autonomous miles with no one in the cab. The release does not say how the two tallies overlap."
job: "THE MILES BEHIND IT. Know nearly 1,400 loads and more than 800,000 miles carrying IKEA products, and approximately 300,000 unsupervised miles with no one in the cab, two separate tallies. c6 c10 c36. Figures ikea_miles_more_than, unsupervised_miles_approx, ikea_loads_nearly. Picture: a plan relief of two reels of surveyor's steel tape on diamond plate, wound area proportional to the miles (radius from the square root, computed in the slide), the 800,000 tape bright steel, the 300,000 tape gold. Side by side, never nested."
numerals:
- value: '800,000'
  value_from: figures.ikea_miles_more_than
- value: '1,400'
  value_from: figures.ikea_loads_nearly
- value: '300,000'
  value_from: figures.unsupervised_miles_approx
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the steel reel and the gold reel side by side on the diamond plate with their cranks and flanges. Middle third, the tape tails leaving each reel with their clipped figure tags. Bottom third, the shaded diamond plate trailer floor under the door light carrying the headline and dek."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "two surveyor's tape reels on a trailer floor in plan, wound area proportional to the miles, the unsupervised tape in gold"
art:
  technique: "TXBENCH.relief plan relief under the chassis key"
  why_this_technique: "THE MILES BEHIND IT. Know nearly 1,400 loads and more than 800,000 miles carrying IKEA products, and approximately 300,000 unsupervised miles with no one in the cab, two separate tallies. c6 c10 c36. "
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "two steel tape reels on diamond plate, cast hubs and flanges, spiral coil groove is present and modelled, never a flat primitive"
- "two steel tape reels on diamond plate, cast hubs and flanges, spiral coil groove owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: unsupervised_miles_approx
  drives: "reel radius, the gold reel's wound radius computed from FIG.unsupervised_miles_approx against the steel reel's FIG.ikea_miles_more_than, checked in code, throws on mismatch"
```

```yaml
slide: 8
layout: GRID
primary_image:
  subject: "an axonometric field of 37 empty air ride seats on the explainer studio sweep, gold belts only"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'belts only'
claims: [c9, c4]
type:
  kicker: "Not one seat"
  hook: "Kodiak's driverless technology already runs in 37 trucks with no human aboard in an industrial application."
  dek: "Those trucks belong to an industrial application, separate from the IKEA lane between Dallas and Houston."
job: "NOT ONE SEAT. Know Kodiak's driverless technology already runs in 37 trucks in an industrial application with no human aboard, off the highway. c9. Figure industrial_driverless_trucks (37 seats instanced from FIG). Picture: an axonometric field of 37 identical empty air ride seats on the explainer studio sweep, only the belts gold. No truck, no road, no place."
numerals:
- value: '37'
  value_from: figures.industrial_driverless_trucks
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the sweep's back wall carrying the headline and dek, the first rank of seats rising into it. Middle third, the ranks of empty seats with their gold belts and long casts. Bottom third, the front ranks standing on the lit floor with tight indigo contact shadows at every pedestal foot."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "an axonometric field of 37 empty air ride seats on the explainer studio sweep, gold belts only"
art:
  technique: "txthree, TXT.studio explainer sweep"
  why_this_technique: "NOT ONE SEAT. Know Kodiak's driverless technology already runs in 37 trucks in an industrial application with no human aboard, off the highway. c9. Figure industrial_driverless_trucks (37 seats instan"
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "37 air ride seats on the studio sweep, rubber bellows, scissor bases, gold belts is present and modelled, never a flat primitive"
- "37 air ride seats on the studio sweep, rubber bellows, scissor bases, gold belts owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: industrial_driverless_trucks
  drives: "seat count set to FIG.industrial_driverless_trucks in code with a check that throws"
```

```yaml
slide: 9
layout: FULL_BLEED
primary_image:
  subject: "the bluebonnet tractor's nose at bumper height, empty seats behind clear windscreen glass, the gold lane line ahead"
  rect: [0, 300, 1080, 1000]
  bleeds: [left, right, bottom]
accent: 'lane line ahead only'
claims: [c12, c11]
type:
  kicker: "The first step"
  hook: "Kodiak calls the IKEA launch its first step toward scaling long-haul driverless trucking."
  dek: "Its chief executive called the launch 'a clear demonstration that driverless long-haul freight has moved from promise to reality'."
job: "THE FIRST STEP. Feel what comes next. Know Kodiak calls the IKEA launch its first step toward scaling long-haul driverless trucking, and its chief executive says driverless long haul has moved from promise to reality. c12 c11 c2. Figure none. Picture: low on the shoulder ahead of the tractor, a worm's eye at the bumper, grille and sensor pods, the windscreen showing the empty seat, the lane running out behind under late light."
numerals: []
depth:
  eye: 1.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the late warm sky and the windscreen of the tractor showing the empty seat and gold belt. Middle third, the grille, chrome and sensor pods catching the low key, the lane running out behind. Bottom third, a foreground of asphalt texture on the shoulder in raking light, a long indigo shadow from each tyre, and the type at lower left."
  structure: BESPOKE. The slide artist composed the picture and placed the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "the bluebonnet tractor's nose at bumper height, empty seats behind clear windscreen glass, the gold lane line ahead"
art:
  technique: "txthree, kit semi_truck (CH.TRUCK) and highway under TXT.sky v2explainer, the cab opened and its seats built in the slide"
  why_this_technique: "THE FIRST STEP. Feel what comes next. Know Kodiak calls the IKEA launch its first step toward scaling long-haul driverless trucking, and its chief executive says driverless long haul has moved from pr"
  palette: explainer tone cerulean, ice blue, near white key, indigo shadows, dusk gold for no human inside the cab only
  value_structure: LOOK V2 colour, no near black field.
verbatim: []
acceptance:
- "the tractor's nose at bumper height, chrome grille and sensor pods, is present and modelled, never a flat primitive"
- "the tractor owns at least a third of the frame height at 432 px"
- "the tractor's nose at bumper height, chrome grille, sensor pods, road film, the is present and modelled, never a flat primitive"
- "the tractor's nose at bumper height, chrome grille, sensor pods, road film, the owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
```
