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
