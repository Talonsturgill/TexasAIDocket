# Carousel, December 17th, 2026: the full lot

## The story, and what the fact check did to it

The Texas Department of Motor Vehicles' Automated Vehicle Authorization Program report, data as of December 14th (c116), lists 18 companies and 4,678 automated vehicles (c117, c118). Tesla Robotaxi lists 2,295 (c119) and Waymo 1,535 (c120). The October 29th report listed 3,164 (c102) with Tesla at 1,080 (c104). Between the December 1st and December 14th reports the total rose by 532, and Tesla Robotaxi rose by 454. Authorization costs no fee and does not expire (c138). Dallas asked for crash history (c141) and TxDMV answered the Transportation Code does not allow it to require that (c142). Enforcement is unlikely below serious bodily injury (c139, c140).

The fact check dropped every claim drawn from robots-disallowed hosts. The deck passes no safety verdict on any company.

Docket item tx-2026-0188, statewide, updated December 17th with the December 14th report.

## Why this story

Dated primary data from a state agency, four reports that can be compared, cleared by story_guard on all nine platforms and dedupe_check. Passed over: Samsung Taylor (release page disallowed by robots.txt), ERCOT Batch Zero (told December 11th), DIR sandbox (dir.texas.gov robots), Texas A&M pediatric printing (no Texas place in the source), UT Pixel (weaker stakes).

## Why this treatment, and what was grafted

Base: THE COUNT. One vehicle is one parking stall and one plate, at one scale through the deck, so 4,678 becomes acres of asphalt and 2.1 times becomes a stack a person looks up at. Tone WONDER: watch is capped (two in seven), explainer carried the driverless truck deck on December 15th, and the spectacle here is the quantity itself. Grafted from THE STREET: one recurring woman in a bluebonnet shirt as the human ruler (slides 4 and 9). Grafted from THE PAPERWORK: the turn at slides 7 and 8 says what the permission is made of, in TxDMV's own words, and the close says none of them expire. Refused from both: an invented crash history column on a report that has none, and a Dallas letter drawn as a document the record does not hold.

## The spine

`assets/js/deck/2026-12-17-fulllot-bespoke.js`. LOOK V2, tone WONDER, bespoke. Cobalt zenith over a peach horizon, honey key from the left, violet and navy shadows, never black.

THE ACCENT is dusk gold #E0956A and means ONE thing: the the net rise between the December 1st and December 14th reports. It appears only on slides 2, 3, 4 and 5, under 8 percent of each frame.

### Palette

| token | hex | role |
|---|---|---|
| accent | #E0956A | dusk gold, the net rise from December 1st to December 14th, only |
| cobalt | #2F5DA8 | Tesla Robotaxi-coded paint (coding, not livery) |
| limestone | #EDE6D6 | Waymo-coded paint and stall stripes |
| mesquite | #5E7A4A | every other company's paint |
| asphalt | #4A4660 | violet-leaned asphalt |
| bluebonnet | #4F6BD8 | the recurring woman's shirt |

CONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE, EDGE_TEASE
1. MOTIF_EVOLUTION of the lot: full at stall level (1), split into blocks (2), four curbs (3), the newest block being striped (5), full through the gate (7), the empty striped tail (9). The plate stack: two heights (4), one plate pulled bare (8).
2. CAMERA_MOVE: stall level (1), raking aerial (2), plan (3), eye level (4), drone oblique (5), document plan (6), the entry lane (7), macro (8), the far kerb reversed (9) as the cover's bookend, with the same woman on 4 and 9.
3. EDGE_TEASE: Tesla's and Waymo's bars leave slide 6 at the right edge and the open gate on slide 7 lets the lot run off the frame.

## THE NINE BEATS

1. TEXAS, DECEMBER 14TH. Feel the size of the list before reading it. Know the state now lists this many authorized automated vehicles. c116 c117 c118 c137. Figure dec14_total. Picture: A sensor-roofed electric crossover, 4.68 m, nose toward the camera in a freshly striped stall, with parallel rows of identical crossovers receding across an asphalt lot to a peach horizon.
2. WHO HOLDS THEM. Know the split at a glance. One company holds about half the lot. c119 c120 c117 c118. Figure dec14_tesla. Picture: The whole lot from above at a raking axonometric, about 210 m across, every stall holding one low-detail crossover, in three contiguous blocks in report order.
3. FOUR REPORTS. Know how fast the lot filled, report by report. c101 c102 c106 c107. Figure dec14_total. Picture: A plan relief of the lot's striping, stall lines raised as thermoplastic, with four raised concrete curbs marking where the fill stood at each of four reports.
4. TESLA ROBOTAXI. Feel 2.1 times in 46 days in the body. c104 c101 c119 c116. Figure dec14_tesla. Picture: A woman in a bluebonnet blue shirt between two stacks of blank license plates, one plate per vehicle at one millimetre a plate, the shorter at her hip and the taller above her head.
5. THE LAST TWO WEEKS. Know that 85 percent of the net rise in the last two weeks was one company. c37 c38 c119 c120. Figure total_add_2wk. Picture: The newest block of the lot from a drone at 25 m, freshly striped stalls holding cobalt, limestone and one mesquite car, with a striping worker and a line cart on the last stall line.
6. EVERYONE ELSE. Know that the other sixteen hold 848 together and barely moved. c117 c119 c120 c121. Figure others_total_dec14. Picture: The December 14th report's company lines stamped into a letter-size aluminium sheet, each line carrying a raised bar one unit per vehicle, the Tesla and Waymo bars running off the right edge.
7. THE AUTHORIZATION. Know that authorization costs nothing and never lapses. c137 c138. Figure dec14_total. Picture: The lot's entry checkpoint, a guard booth on its island with the barrier boom raised and the lane empty, the full lot beyond.
8. WHAT THE LIST LEAVES OUT. Know what the list leaves out, crash history, and where the enforcement line sits. c141 c142 c139 c140. Figure none. Picture: One license plate drawn half out of a stack, seen at macro, its back face bare brushed aluminium.
9. DECEMBER 14TH. Feel that the list has no end date. The record keeps counting. c118 c138 c137. Figure dec14_total. Picture: The whole lot from its far kerb at 3 m, the filled stalls receding, and in the foreground a block of freshly striped empty stalls past the last car, with the same woman walking the kerb.

## CRAFT PLAN

VALUE CUT: frame 3. The deck turns from the lot to the relief and back.

| slide | shot | largest object, and how it is modelled |
|---|---|---|
| 01 | WIDE | The lead crossover, K.make('crossover', { sensors: true }) as the hero in cobalt satin clearcoat, the field as kit model fleet_lot instanced, asphalt ground with wear, contact shadows, thermoplastic stripes 7 mm proud |
| 02 | AERIAL | The lot of parked crossovers, kit model fleet_lot with three blocks (cobalt, limestone, mesquite) and the newest 532 stalls striped in the accent along the fill edge; orthographic camera at 35 degrees; a strip of wonder sky along the top edge |
| 03 | AERIAL | The raised striping strip with four curbs, TXBENCH.relief on TXLOOK.sky2d under TXLOOK.reliefLight(), asphalt at 0, stripes 7 mm scaled for read, curbs 150 mm with cast shadows, the last stretch filled in the accent |
| 04 | MEDIUM | The tall plate stack, K.make('person', { pose look up }) and kit model plate_stack (0.305 by 0.152 m blank plates, brushed aluminium back, white face, no text), TXT.studio wonder sweep, contact shadows |
| 05 | WIDE | The fresh block of striped stalls, kit model fleet_lot fresh rows only with older worn rows behind, K.make('pavement_bar') fresh lines in the accent, K.make('person', { worker, vest }), wonder sky band above a high horizon |
| 06 | CLOSE | The stamped aluminium sheet, TXBENCH.relief on TXLOOK.sky2d under TXLOOK.reliefLight(), sheet at 0, bars 1.5 mm proud, brushed aluminium albedo with mesquite bars and cobalt and limestone for the two that leave the sheet |
| 07 | MEDIUM | The raised barrier boom and booth, K.make('checkpoint_gate', { boom raised, unlit }) with fleet_lot beyond, wonder sky, asphalt ground, contact and weather |
| 08 | MACRO | The pulled license plate, kit model plate_stack with one plate fanned out, TXT.studio wonder sweep, edge striations, a long honey highlight on the bare back |
| 09 | WIDE | The empty striped stalls, kit model fleet_lot with an empty striped tail, K.make('person', { walk }) in the bluebonnet shirt from slide 4, wonder sky, asphalt, weather |

Showstopper frame: 04, a woman looking up at a stack of plates above her head, depth from the contact shadows on the sweep, occlusion of the short stack by her body and the texture gradient of plate striations
Tonal arc: bright noon lot on 1 and 2, the relief under the key on 3, the warm studio on 4, the lot again on 5, the sheet on 6, the gate on 7, the macro studio on 8, late light at the far kerb on 9.

## SLIDE DOSSIERS

Bespoke: the artist composes each picture and places its type; rects are the frame as planned.

```yaml
slide: 1
layout: FULL_BLEED
primary_image:
  subject: A sensor-roofed electric crossover, 4.68 m, nose toward the camera in a freshly striped stall, with parallel rows of identical crossovers receding across an asphalt lot to a peach horizon
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: none
claims:
- c116
- c117
- c118
- c137
type:
  kicker: Texas, December 14th
  hook: Texas has authorized 4,678 automated vehicles. Whose are they?
  dek: TxDMV's December 14th report lists them under 18 companies. Each stall in this lot stands for one vehicle.
job: Feel the size of the list before reading it. Know the state now lists this many authorized automated vehicles.
numerals:
- value: 4,678
  value_from: figures.dec14_total
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the cobalt sky with the hook, over the far rows fogging into the peach horizon. Middle third, the receding rows of parked crossovers in perfect stall order. Bottom third, the lead crossover nose on at 0.9 m camera height, its sensor roof catching the honey key and its contact shadow on fresh striping.
  focal: The lead crossover in the lower half, its coated glass carrying the cobalt sky
art:
  technique: txthree
  why_this_technique: A real lot at stall level makes 4,678 a place a reader stands in before it is a number, so a spatial scene carries the cover.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the lead crossover is present and modelled with material and contact, and owns at least half the frame width at 432 px
- the lead crossover owns at least half the frame width and reads as a modelled car at 432 px
- the receding rows read as identical stalls to the horizon
- the type is seated with CH.seat in the sky, never on a plate
- no legible text, logo, plate number or brand mark is drawn in the art
data_in_art:
  figure: dec14_total
  drives: instance count of parked crossovers placed in the lot, every one present in the scene even where it fogs out, with a check that throws
depth:
  camera: wide
  eye: 0.9
  horizon: 420
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - TEXTURE_GRADIENT
  - AERIAL
```

```yaml
slide: 2
layout: GRID
primary_image:
  subject: The whole lot from above at a raking axonometric, about 210 m across, every stall holding one low-detail crossover, in three contiguous blocks in report order
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
accent: '#E0956A'
claims:
- c119
- c120
- c117
- c118
- c36
- c111
- c121
- c122
- c123
- c124
- c125
- c126
- c127
- c128
- c129
- c130
- c131
- c132
- c133
- c134
- c135
- c136
type:
  kicker: Who holds them
  hook: Tesla Robotaxi lists 2,295. Waymo lists 1,535.
  dek: The other 16 companies list 848 together. Each stall is one vehicle. The 532 gold stalls show the net rise since December 1st.
job: Know the split at a glance. One company holds about half the lot.
numerals:
- value: 2,295
  value_from: figures.dec14_tesla
- value: 1,535
  value_from: figures.dec14_waymo
- value: '16'
  value_from: figures.others_count
- value: '848'
  value_from: figures.others_total_dec14
- value: '532'
  value_from: figures.total_add_2wk
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, a thin band of cobalt sky and the far edge of the lot. Middle third, the three blocks of cars with lit roofs and cast shadows, the Tesla block largest. Bottom third, the nearest rows lit by the honey key, each car with a cast shadow on textured asphalt, and the gold-striped fill edge beside an open apron for the type.
  focal: The cobalt Tesla-coded block against the limestone and mesquite blocks, split by value as well as hue
art:
  technique: txthree
  why_this_technique: An axonometric lot keeps every vehicle the same size, so the share is read as area without a chart.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the lot of parked crossovers is present and modelled with material and contact, and spans the full frame width and at least half the frame height at 432 px
- the three blocks separate by value at 432 px
- every car has a lit roof and a cast shadow
- the gold stripes cover under 8 percent of the frame
- the type is seated with CH.seat where this picture made quiet for it
- no legible text or logo is drawn in the art
data_in_art:
  figure: dec14_tesla
  drives: count of cobalt cars in the first block, with dec14_waymo and others_total_dec14 setting the other blocks and total_add_2wk the gold stripes
depth:
  camera: aerial
  eye: 120
  horizon: 110
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - TEXTURE_GRADIENT
  - AERIAL
```

```yaml
slide: 3
layout: DIAGRAM
primary_image:
  subject: A plan relief of the lot's striping, stall lines raised as thermoplastic, with four raised concrete curbs marking where the fill stood at each of four reports
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - top
  - bottom
accent: '#E0956A'
claims:
- c101
- c102
- c106
- c107
- c111
- c36
- c116
- c117
- c118
type:
  kicker: Four reports
  hook: The list's total rose by 1,514 in 46 days.
  dek: Each curb marks the total in one TxDMV report. 3,164 on October 29th, 3,451 on November 16th, 4,146 on December 1st and 4,678 on December 14th.
job: Know how fast the lot filled, report by report.
numerals:
- value: 1,514
  value_from: figures.total_add_7wk
- value: '46'
  value_from: figures.days_oct29_dec14
- value: 3,164
  value_from: figures.oct29_total
- value: 3,451
  value_from: figures.nov16_total
- value: 4,146
  value_from: figures.dec01_total
- value: 4,678
  value_from: figures.dec14_total
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the earliest striping under the key with the first curb. Middle third, the second and third curbs with date pills. Bottom third, the last stretch in gold to the fourth curb, its raised relief casting a shadow across the striping, with the type column beside it.
  focal: The four raised curbs casting shadows across the raised striping
art:
  technique: txbench
  why_this_technique: A measured relief turns four totals into four distances on one strip, so the additions are read as lengths.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the raised striping strip with four curbs is present and modelled with material and contact, and spans at least 80 percent of the frame height at 432 px
- four curbs stand at the computed stall indices, checked in code
- the stripes and curbs cast real shadows under the relief light
- the gold covers only the stretch between the last two curbs
- no legible text is drawn in the relief
data_in_art:
  figure: dec14_total
  drives: curb position along the strip at one stall length per vehicle, with oct29_total, nov16_total and dec01_total setting the earlier curbs
depth:
  camera: aerial
  eye: 30
  horizon: 0
  cues:
  - CAST_SHADOW
  - FORM_SHADING
  - RELATIVE_SIZE
```

```yaml
slide: 4
layout: FIGURE_SCALE
primary_image:
  subject: A woman in a bluebonnet blue shirt between two stacks of blank license plates, one plate per vehicle at one millimetre a plate, the shorter at her hip and the taller above her head
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - bottom
accent: '#E0956A'
claims:
- c104
- c101
- c119
- c116
- c37
- c111
type:
  kicker: Tesla Robotaxi
  hook: Tesla Robotaxi's line rose to 2.1 times its size in 46 days.
  dek: It read 1,080 on October 29th and 2,295 on December 14th. Each plate is one vehicle. The 454 gold plates on top are the net rise since December 1st.
job: Feel 2.1 times in 46 days in the body.
numerals:
- value: '2.1'
  value_from: figures.tesla_multiple_7wk
- value: '46'
  value_from: figures.days_oct29_dec14
- value: 1,080
  value_from: figures.oct29_tesla
- value: 2,295
  value_from: figures.dec14_tesla
- value: '454'
  value_from: figures.tesla_add_2wk
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the top of the tall stack with its gold band above her head against the sweep. Middle third, her face turned up and the short stack's top at her hip. Bottom third, both stacks and her feet on the lit sweep, each with a soft contact shadow and the plate edge texture catching the key.
  focal: The tall stack's gold top band against the peach sweep, with her upturned face
art:
  technique: txthree
  why_this_technique: Two stacks at one scale beside a person put a growth multiple in the body, which a bar chart can't.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the tall plate stack is present and modelled with material and contact, and stands at least 60 percent of the frame height, with the woman at least 45 percent at 432 px
- both stacks and the person stand on the sweep with contact shadows
- the tall stack rises above her head and the short one stops near her hip
- the gold band is the top of the tall stack only
- no legible text, plate number or emblem is drawn
data_in_art:
  figure: dec14_tesla
  drives: plate count and so stack height at one millimetre per plate, with oct29_tesla setting the short stack and tesla_add_2wk the gold top band
depth:
  camera: medium
  eye: 1.1
  horizon: 760
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - TEXTURE_GRADIENT
  - AERIAL
```

```yaml
slide: 5
layout: SPLIT_HORIZON
primary_image:
  subject: The newest block of the lot from a drone at 25 m, freshly striped stalls holding cobalt, limestone and one mesquite car, with a striping worker and a line cart on the last stall line
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: '#E0956A'
claims:
- c37
- c38
- c119
- c120
- c36
- c118
- c111
- c116
type:
  kicker: The last two weeks
  hook: The list rose by 532 in 13 days. Tesla Robotaxi's line rose by 454.
  dek: Waymo's line rose by 77. All the other lines together rose by a net 1. Tesla Robotaxi's line is 85 percent of that net rise.
job: Know that 85 percent of the net rise in the last two weeks was one company.
numerals:
- value: '532'
  value_from: figures.total_add_2wk
- value: '13'
  value_from: figures.days_dec01_dec14
- value: '454'
  value_from: figures.tesla_add_2wk
- value: '77'
  value_from: figures.waymo_add_2wk
- value: '1'
  value_from: figures.others_add_2wk
- value: '85'
  value_from: figures.tesla_add_share_2wk_pct
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, a cobalt band of sky above a high horizon with the type. Middle third, the worn older rows beyond the fresh block. Bottom third, the fresh gold-striped stalls lit by the key, the cars with their cast shadow on textured asphalt and the worker with the line cart on the last line.
  focal: The striping worker on the last fresh line, lit from the camera side
art:
  technique: txthree
  why_this_technique: A drone oblique over the newest stalls makes the two weeks' additions a block a reader can count, with a worker for scale.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the fresh block of striped stalls is present and modelled with material and contact, and owns at least half the frame height at 432 px
- the fresh stripes read brighter than the worn ones behind
- the worker stands at least 120 px tall with a contact shadow
- the one mesquite car is findable at 432 px
- no legible text or logo is drawn in the art
data_in_art:
  figure: total_add_2wk
  drives: count of freshly striped stalls, with tesla_add_2wk cobalt cars, waymo_add_2wk limestone cars and others_add_2wk mesquite cars parked in them
depth:
  camera: wide
  eye: 25
  horizon: 260
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - TEXTURE_GRADIENT
  - AERIAL
```

```yaml
slide: 6
layout: DOCUMENT
primary_image:
  subject: The December 14th report's company lines stamped into a letter-size aluminium sheet, each line carrying a raised bar one unit per vehicle, the Tesla and Waymo bars running off the right edge
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - right
  - top
accent: none
claims:
- c117
- c119
- c120
- c121
- c122
- c123
- c124
- c125
- c126
- c127
- c128
- c129
- c130
- c131
- c132
- c133
- c134
- c135
- c136
type:
  kicker: Everyone else
  hook: The other 16 companies list 848 vehicles together.
  dek: Avride lists 344. Aurora lists 91 and Zoox 85. Volvo Autonomous Solutions lists 1. Tesla Robotaxi's and Waymo's bars run off this sheet.
job: Know that the other sixteen hold 848 together and barely moved.
numerals:
- value: '16'
  value_from: figures.others_count
- value: '848'
  value_from: figures.others_total_dec14
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the two long bars leaving the sheet to the right. Middle third, the sixteen shorter bars stepping down. Bottom third, the shortest bars down to a single unit in raised relief, each with its shadow on the brushed sheet, and the type beneath.
  focal: The single-unit bar at the bottom against Avride's long bar
art:
  technique: txbench
  why_this_technique: A stamped sheet at one unit per vehicle shows sixteen companies and the two that don't fit on one measured surface.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the stamped aluminium sheet is present and modelled with material and contact, and owns at least 70 percent of the frame area at 432 px
- sixteen bars step down by computed length, checked in code
- the two largest bars run off the right edge
- every bar casts a shadow under the relief light
- no legible company name is drawn in the relief; names are DOM type if used
data_in_art:
  figure: others_total_dec14
  drives: bar length per company at one unit per vehicle, from the others_dec14 list, with the two largest bars clipped at the sheet edge
depth:
  camera: close
  eye: 0.5
  horizon: 0
  cues:
  - CAST_SHADOW
  - FORM_SHADING
  - RELATIVE_SIZE
```

```yaml
slide: 7
layout: OBJECT_AND_CAPTION
primary_image:
  subject: The lot's entry checkpoint, a guard booth on its island with the barrier boom raised and the lane empty, the full lot beyond
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - right
  - bottom
accent: none
claims:
- c137
- c138
type:
  kicker: The authorization
  hook: No fee. No expiry.
  dek: TxDMV says no fees are required and an authorization stays valid until the department revokes it. Every company running automated vehicles commercially on or after May 28th must hold one.
job: Know that authorization costs nothing and never lapses.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the raised boom crossing the cobalt sky with the type under it. Middle third, the booth on its island and the full lot beyond. Bottom third, the empty entry lane lit by the honey key with the booth's contact shadow.
  focal: The raised barrier boom against the sky
art:
  technique: txthree
  why_this_technique: An open gate with nobody at it shows a permission that charges nothing and never closes, without a verdict.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the raised barrier boom and booth is present and modelled with material and contact, and span at least a third of the frame width at 432 px
- the raised boom spans at least a third of the frame width
- the booth and boom carry contact shadows
- the lot beyond reads as full
- no legible text or logo is drawn in the art
data_in_art:
  figure: dec14_total
  drives: instance count of cars in the lot beyond the gate
depth:
  camera: medium
  eye: 1.6
  horizon: 700
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - TEXTURE_GRADIENT
  - AERIAL
```

```yaml
slide: 8
layout: CLOSE_CROP
primary_image:
  subject: One license plate drawn half out of a stack, seen at macro, its back face bare brushed aluminium
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - top
  - right
accent: none
claims:
- c141
- c142
- c139
- c140
type:
  kicker: What the list leaves out
  hook: Dallas asked TxDMV to require crash history. TxDMV says it can't.
  dek: TxDMV answered that the Transportation Code doesn't let it require crash history from authorization holders. It calls administrative enforcement unlikely unless an operation has resulted or is likely to result in serious bodily injury.
job: Know what the list leaves out, crash history, and where the enforcement line sits.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the stack's edge striations cropped by the top edge. Middle third, the pulled plate's bare back with the honey highlight. Bottom third, the lit sweep's gradient falloff under the plate's soft shadow, with the type seated in it.
  focal: The bare back of the pulled plate
art:
  technique: txthree
  why_this_technique: A blank plate back at macro shows an absence as an object, which is what the record says is missing.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the pulled license plate is present and modelled with material and contact, and owns at least a third of the frame height at 432 px
- the pulled plate owns at least a third of the frame
- the back face is bare with no mark
- the stack edge shows layered striations
- no legible text or numeral is drawn
depth:
  camera: macro
  eye: 0.3
  horizon: 620
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - TEXTURE_GRADIENT
  - AERIAL
```

```yaml
slide: 9
layout: FULL_BLEED
primary_image:
  subject: The whole lot from its far kerb at 3 m, the filled stalls receding, and in the foreground a block of freshly striped empty stalls past the last car, with the same woman walking the kerb
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: none
claims:
- c118
- c138
- c137
type:
  kicker: December 14th
  hook: 4,678 on the list. The authorizations don't expire.
  dek: Each stays valid until TxDMV revokes it. The empty stalls are illustrative. The full record is at texasaidocket.com.
job: Feel that the list has no end date. The record keeps counting.
numerals:
- value: 4,678
  value_from: figures.dec14_total
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the sky with the hook. Middle third, the filled rows beyond the last car. Bottom third, the empty freshly striped stalls and the woman walking the kerb with her contact shadow.
  focal: The line where the last parked car meets the empty striped stalls
art:
  technique: txthree
  why_this_technique: The cover's lot seen from its far end bookends the deck and shows the list as something that keeps growing into space already painted.
  palette: wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports
  value_structure: LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- the empty striped stalls is present and modelled with material and contact, and own at least a third of the frame height at 432 px
- the empty striped stalls fill the near ground
- the woman reads as the same person as slide 4 at 432 px
- the camera faces the opposite way from slide 1
- no legible text or logo is drawn in the art
data_in_art:
  figure: dec14_total
  drives: filled stall count before the empty striped tail, which carries no figure
depth:
  camera: wide
  eye: 3.0
  horizon: 520
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - TEXTURE_GRADIENT
  - AERIAL
```
