# Carousel, November 28th, 2026: the ground is the product

## The story, and what the fact check did to it

Riot Platforms said in its third quarter release of November 4th, 2026 (c11) that it signed a 15 year triple net powered land lease for the whole of its Corsicana campus, 910 MW of critical IT capacity on a contiguous 332 acre parcel, with a leading frontier AI lab it does not name (c1, c2). It calls it the largest lease in its history (c9). Riot delivers the land, the power infrastructure and the powered pads and keeps owning the high and medium voltage equipment (c6). The tenant buys, installs, owns and runs the computing and bears substantially all operating costs, power included (c5). Rent is payable on the full 910 MW irrespective of utilization (c4). Delivery is 400 MW in September 2027, 200 MW in January 2028 and 310 MW in July 2028 (c3). Riot estimates about $28 billion of total contract value and about $1.8 billion of average annual rent (c7), and a capital need of $6 million per IT MW, $5.5 billion overall (c8). The same lab leased at Rockdale earlier this year (c10). The state's accessibility filing for Riot's Corsicana data center building lists Navarro County (c25). The site has a direct 345 kV interconnection (c13) in the ERCOT market (c12). The close carries the utility commission's draft standard agreement for every large load in ERCOT, Project 59999 (c27, c32), which would require water and energy disclosure (c28), with comments due December 14th (c30). The fact check rejected every report naming the tenant.

Docket items tx-2026-0266 (Navarro County, data-centers) and tx-2026-0267 for the close (statewide, power-and-the-grid).

## Why this treatment, and what was grafted

Base: THE GROUND IS THE PRODUCT (the site lens). Nothing for the tenant is built, so the deck draws the one thing that is leased, an empty powered bay, and changes its state frame by frame. Grafted from THE METER: the open breaker with the leased capacity on its tag as the turn (5), and the three phases as blocks of bays at 10 MW each (6). Grafted from THE LEASE: the exploded pad showing who brings what (4). Declined: a lease signature page (paper decks ran yesterday), copper bus bars sized by dollars (a bar chart), a truck delivering compute (it implies the tenant's equipment), a rule relief for the 60 days.

## The spine

`assets/js/deck/2026-11-28-groundlease-bespoke.js`. LOOK V2, tone WONDER (`TXT.V2_WORLD.wonder`, v2wonder), bespoke. Explainer ran twice in the last seven and watch ran yesterday. Wonder fits an empty, energized field under golden light, awe rather than alarm.

THE ACCENT is wonder yellow #ffcc00 and means ONE thing: THE LEASED CAPACITY THE RENT IS OWED ON. The tape outline of a powered bay (1, 6, 9), the pad's top edge where Riot's part ends (4) and the tag on the bus (5). Never on a person, never decoration, never on type.

THE MATERIAL CODE: warm white chamfered concrete with yellow tape is a powered bay. Umber blackland clay is the ground. Galvanized steel and glass are the power.

CONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE, EDGE_TEASE
1. MOTIF_EVOLUTION of the bay: one empty bay in a field (1), exploded into layers (4), its capacity tagged on the bus (5), counted in three blocks (6), the first block lit (9).
2. CAMERA_MOVE: low on the ground (1), plan over the county (2), up the tower (3), the studio (4), inside the switchgear (5), axonometric (6), at the gate (7), along the boundary (8), high over the first block (9).
3. EDGE_TEASE: the 345 kV line on the horizon of frame 1 is the tower of frame 3.

VALUE CUT: frame 5
(The switchgear interior is the deck's one deliberate drop.)

### Palette

| token | hex | role |
|---|---|---|
| accent | #ffcc00 | wonder yellow, the leased capacity, only |
| concrete | #e8dccb | powered bays |
| clay | #5a4033 | blackland ground |
| grass | #b5683a | little bluestem |
| chalk | #e9e0c9 | roads and aprons |
| steel | #b8c0c8 | galvanized steel |

## THE NINE BEATS

1. CORSICANA. Know: Riot leased its whole Corsicana campus, 910 MW, for 15 years, to an AI lab it does not name. c1 c2.
2. NAVARRO COUNTY. Know: the site is in Navarro County on the ERCOT grid with access to 1 GW of high voltage capacity. c25 c12.
3. 345 KV. Know: the power arrives on a direct 345 kV line. c13.
4. WHO BRINGS WHAT. Know: Riot delivers land, power and pads, the tenant brings and runs the machines and pays to operate them. c6 c5.
5. USED OR NOT. Know: rent is payable on the full 910 MW irrespective of utilization. c4.
6. THREE PHASES. Know: 400 MW in September 2027, 200 MW in January 2028, 310 MW in July 2028, rent within 60 days of each. c3.
7. NO NAME. Know: the tenant is unnamed, it also leased at Rockdale, and Riot has 1,151 MW leased in all. c2 c10 c14.
8. FIFTEEN YEARS. Know: Riot's estimates, about $28 billion total and $1.8 billion a year, $5.5 billion of capital. c7 c1 c8.
9. WHAT COMES NEXT. Know: the first 400 MW is due September 2027, and the commission's draft agreement for every large load is open for comment until December 14th. c3 c27 c28 c30 c32.

## CRAFT PLAN

| slide | shot | largest object, and how it is modelled |
|---|---|---|
| 01 | CLOSE low three quarter, eye 1.1 m | chassis compute_bay, warm white chamfered concrete with yellow tapeLit outline and PVC stubs, v2wonder low sun from the back left, TXT.contact under slab and stubs, clay dust drifted on the slab edge |
| 02 | MEDIUM raked view of a county tray | Navarro County slab extruded in umber clay among lower copper and limestone neighbours on a chalk tray, studio key, cast shadows from the raised walls and the pin, clay crackle on the county face |
| 03 | WIDE worm's eye at 1.4 m | kit power_line 345 kV towers, galvanized lattice with glass insulator strings, low sun behind with a camera side fill, TXT.contact at the concrete footings, galvanizing mottle and rust at the bolts |
| 04 | MEDIUM orthographic three quarter cutaway | exploded pad stack of clay block, red duct bank, rounded concrete pad and kit padmount_transformer, studio softbox upper left with a cool rim, contact between every layer, clay stain on the pad underside |
| 05 | CLOSE at 1.4 m | switchgear pan with one tin plated bus on red epoxy standoffs and one open disconnect blade on a grey rod, cobalt enamel walls, a key from the upper right, contact at every standoff, dust on the sill and the dead bus |
| 06 | AERIAL axonometric raking orthographic | three blocks of chassis compute_bay, warm concrete with yellow tape on umber clay and chalk roads, key at el 30 from the right, contact under every bay, tyre tracks on the roads |
| 07 | MEDIUM eye 1.6 m | kit checkpoint_gate, steel clad booth with glazing and a blank cream sign panel, low side sun, contact under booth and bollards, dust on the caliche drive |
| 08 | WIDE eye level along the line, 1.4 m | kit lath_stake line, pine lath with pink pennants driven into umber clay, sun at el 5 raking along the line, contact and mud at each foot, clay clods and shrink cracks |
| 09 | AERIAL high corner-on oblique at about 47 m | first block of chassis compute_bay, warm white concrete with lit yellow tape on graded clay, low sun at the right of the headline, contact under every bay, grading marks on the later ground |

Showstopper frame: 05. Its depth is the bus running out of both edges past the open breaker to the one yellow tag.
Tonal arc: golden afternoon on the field (1), the bright relief (2), into the sun at the tower (3), the clear studio (4), the dim switchgear drop (5), even light over the blocks (6), side light at the gate (7), the low raking sun on the stakes (8), sunset over the first block (9). Never black.

---
```yaml
slide: 1
layout: FULL_BLEED
primary_image:
  subject: one empty powered bay (chassis compute_bay) close at a low three quarter, warm concrete, capped conduit stubs and glowing yellow tape, with a field of taped bays receding over black clay and copper prairie to a 345 kV line on the horizon
  rect:
  - 0
  - 380
  - 1080
  - 970
  bleeds:
  - left
  - right
  - bottom
accent: '#ffcc00'
data_in_art:
  figure: bays_total
  drives: count of compute_bay instanced in the field behind the hero bay, read from FIG.bays_total in code
job: Stop the thumb on an empty, energized field that an AI lab has rented whole.
claims: [c1, c2]
numerals: []
depth:
  eye: 1.1
  horizon: 0
  cues:
  - FORM_SHADING
  - CAST_SHADOW
  - LINEAR_PERSPECTIVE
  - RELATIVE_SIZE
  - AERIAL
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top, the cobalt wonder sky with the type. Middle, the field of taped bays receding to the 345 kV towers on the horizon. Bottom, the hero bay's chamfered concrete slab with its capped conduit stubs, levelling plates and lit yellow tape corner, with drifted clay dust and a soft contact shadow on the umber ground.
  focal: the hero bay's lit yellow tape corner
art:
  technique: physically based exterior render, TXT.sky v2wonder, TXT.ground blackland clay, chassis compute_bay and pad_row, kit power_line
  why_this_technique: the lease rents powered ground, so the cover shows the ground with nothing on it
  palette: warm white concrete, yellow tape, umber clay, copper grass, cobalt sky
  value_structure: Frame median L* planned at 45.
verbatim: []
acceptance:
- the hero bay owns at least 30 percent of the frame at 432 px
- the bay count in the field equals FIG.bays_total, asserted in code
- no building, machine or logo stands on any bay
- the yellow accent appears only as bay tape
- no numeral on this slide is absent from claims.json or figures.json
risks:
- clay falling to near black, so its albedo stays umber with violet shadow
type:
  kicker: "Corsicana"
  hook: "An AI lab leases Riot's whole Corsicana campus"
  dek: "Riot Platforms says the 15 year powered land lease covers 910 MW of critical IT capacity, with a frontier AI lab it does not name. The empty bays are drawn to illustrate."
```
---
```yaml
slide: 2
layout: MAP
primary_image:
  subject: the county outlines around Corsicana clipped to a round chalk tray and extruded as chamfered slabs on a cobalt studio sweep, Navarro County raised in umber blackland clay among lower neighbours, the 332 acre chip at true scale with a lathed pin at Corsicana inside a thin accent ring on the clay, nothing magnified
  rect:
  - 130
  - 670
  - 840
  - 560
  bleeds: []
accent: none
data_in_art:
  figure: acres
  drives: area of a square parcel chip at true map scale at the Corsicana point, side computed from FIG.acres in code
job: Put the lease in one real Texas county a reader can point to.
claims: [c25, c12]
numerals: []
depth:
  eye: 20
  horizon: 0
  cues:
  - FORM_SHADING
  - CAST_SHADOW
  - OCCLUSION
  - LINEAR_PERSPECTIVE
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top, the cobalt sweep with the headline and dek. Middle, the raised Navarro slab with its lit orange walls, the chip and pin at Corsicana. Bottom, the lower neighbouring county slabs in copper, limestone and ochre, lit by the studio key, each casting a soft shadow on the chalk tray rim with clay texture on its face.
  focal: the chip and pin at Corsicana on the raised Navarro slab
art:
  technique: physically based studio render, txthree, county slabs extruded from the committed geodata, TXT.studio wonder with a cobalt sweep, raked perspective camera
  why_this_technique: the place is the first thing a Texan checks, and a relief makes the county a thing
  palette: umber clay, limestone cream, copper prairie, chalk
  value_structure: Frame median L* planned at 38.
verbatim: []
acceptance:
- Navarro County is raised higher than every neighbour and owns at least 12 percent of the frame
- the Corsicana pin sits inside Navarro County at its gazetteer position
- county shapes come from the committed geodata, never drawn by hand
- no numeral on this slide is absent from claims.json or figures.json
risks:
- a flat map, so the relief carries real height and cast shadows
type:
  kicker: "Navarro County"
  hook: "In Navarro County, on the ERCOT grid"
  dek: "The state's filing for Riot's Corsicana data center building lists Navarro County. Riot says the site has direct access to 1 GW of high voltage capacity in the ERCOT market."
```
---
```yaml
slide: 3
layout: FIGURE_SCALE
primary_image:
  subject: a 345 kV lattice transmission tower (kit power_line, 345 kV, glass insulators) seen low from clumped bunchgrass on umber clay, its conductors running down into the dead-end gantries of a 345 kV substation in the left midground, with a graded terrace of empty powered bays behind
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - top
  - left
  - right
accent: none
data_in_art:
  figure: kv
  drives: the power_line tower voltage option, which sets the insulator count per string, insulator string length and bundle spacing, read from FIG.kv in code
job: Show that the asset is the power, delivered on a line built for it.
claims: [c13]
numerals: []
depth:
  eye: 0.5
  horizon: 0
  cues:
  - FORM_SHADING
  - CAST_SHADOW
  - LINEAR_PERSPECTIVE
  - RELATIVE_SIZE
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top, the lattice rising out of frame with lit glass insulator strings. Middle, the left sky column with the type beside the tower's crossarms and the conductor sweeping right. Bottom, the galvanized legs meeting their concrete footings in copper prairie grass, each footing with a contact shadow, rust at the bolts and a small substation behind.
  focal: the lit glass insulator strings
art:
  technique: physically based exterior render, worm's eye, kit power_line and substation, TXT.sky v2wonder
  why_this_technique: 345 kV is a number a reader can't picture, and the tower is what that voltage looks like
  palette: galvanized lattice, green glass, honey light, cobalt sky
  value_structure: Frame median L* planned at 43.
verbatim: []
acceptance:
- the tower owns at least 40 percent of the frame at 432 px
- the tower is built with voltage FIG.kv, asserted in code
- footings carry contact shadows
- no numeral on this slide is absent from claims.json or figures.json
risks:
- a silhouette against the sun, so a camera side fill keeps the steel's form
type:
  kicker: "345 kV"
  hook: "A direct 345 kV tie to the grid"
  dek: "Riot says the Corsicana site has a direct 345 kV transmission interconnection."
```
---
```yaml
slide: 4
layout: DIAGRAM
primary_image:
  subject: one powered pad exploded vertically in a studio, a cut block of blackland clay with an encased red duct bank in section, a thick chamfered concrete pad with a kit padmount_transformer and a yellow edge line, and above an air gap a frosted glass volume with faint rack-row silhouettes for the tenant's machines
  rect:
  - 40
  - 390
  - 620
  - 720
  bleeds: []
accent: '#ffcc00'
job: Make the split of the deal visible as layers of one pad.
claims: [c6, c5]
numerals: []
depth:
  eye: 1.4
  horizon: 0
  cues:
  - FORM_SHADING
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top, the frosted ghost volume for the tenant's machines above an air gap. Middle, the padmount transformer on the rounded concrete pad with its one yellow top edge line. Bottom, the cut block of umber clay with shrink cracks and the red duct bank in section, standing on the sweep with a soft contact shadow, the type set on the sweep floor beside it.
  focal: the yellow line at the pad's top edge where Riot's part ends
art:
  technique: physically based studio render, TXT.studio wonder, orthographic raked three quarter, kit padmount_transformer, a chamfered concrete pad
  why_this_technique: the lease is a split of ownership, and an exploded pad shows where the line falls
  palette: umber clay, red duct bank, warm concrete, green tank, frosted glass
  value_structure: Frame median L* planned at 57.
verbatim: []
acceptance:
- the exploded stack owns at least 40 percent of the frame
- the tenant volume reads as empty glass, never as a finished machine
- exactly one yellow line marks the pad's top edge
- no numeral on this slide is absent from claims.json or figures.json
risks:
- an infographic of primitives, so every layer carries rounded edges, texture and contact
type:
  kicker: "Who brings what"
  hook: "Riot brings power, the tenant brings machines"
  dek: "Riot delivers the land, the power infrastructure and the powered pads, and keeps owning and maintaining the high and medium voltage equipment. The tenant buys, installs, owns and runs the computing and bears substantially all operating costs, power included."
```
---
```yaml
slide: 5
layout: CLOSE_CROP
primary_image:
  subject: a close view across one switchgear mounting pan, a single tin plated bus crossing at mid height and running off both edges, broken by one disconnect blade thrown wide open, the yellow tag hanging from the open blade's tip over the air gap and the dead side dim and dusty
  rect:
  - 0
  - 680
  - 1080
  - 540
  bleeds:
  - left
  - right
accent: '#ffcc00'
job: Land the turn, the rent runs with the switch open.
claims: [c4]
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues:
  - FORM_SHADING
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top, the switchgear's upper compartment and the three tin plated busbars running off both edges on epoxy standoffs. Middle, the drawout breaker on its rails with the flag showing open, and the yellow tag hanging from the bus. Bottom, the breaker's modelled steel racking rails and the lower bus compartment, lit by the window key with cast shadows and scuffs, the verbatim line seated beside them.
  focal: the yellow tag on the bus beside the open breaker flag
art:
  technique: physically based interior render, TXT.interior e-house, switchgear built in the slide at true size
  why_this_technique: the clause is about paying for capacity not used, and an open breaker is capacity not used
  palette: tin plated bus, grey enamel, epoxy standoffs, one yellow tag
  value_structure: Frame median L* planned at 40.
verbatim:
- Rent is payable on the full 910 MW irrespective of utilization.
acceptance:
- the switchgear bay with its busbars, standoffs and open disconnect blades is drawn and modelled
- the switchgear bay owns at least 45 percent of the frame height at 432 px
- the blades read open without a red or green signal colour
- the tag label is set from FIG.leased_mw, asserted in code
- no numeral on this slide is absent from claims.json or figures.json
risks:
- a primitive box, so standoffs, fasteners and rails are modelled
type:
  kicker: "The clause"
  hook: "Rent is due on all 910 MW, used or not"
  dek: "Riot's release says \"Rent is payable on the full 910 MW irrespective of utilization.\""
```
---
```yaml
slide: 6
layout: FULL_BLEED
primary_image:
  subject: three blocks of empty taped bays on black clay seen axonometrically at a raking three quarter, four full rows, then two, then three rows and one bay, separated by chalk access roads, a date pill at each block
  rect:
  - 0
  - 260
  - 1080
  - 1000
  bleeds:
  - left
  - right
accent: '#ffcc00'
data_in_art:
  figure: bays_p1
  drives: mark count of bays in each of the three blocks, FIG.bays_p1, FIG.bays_p2 and FIG.bays_p3, in rows of FIG.bays_per_row
job: Turn the delivery schedule into ground a reader can count.
claims: [c3]
numerals: []
depth:
  eye: 60
  horizon: 0
  cues:
  - FORM_SHADING
  - CAST_SHADOW
  - RELATIVE_SIZE
  - OCCLUSION
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top right, the type in the clay corner with a strip of sky above. Middle, the first two blocks of taped bays with chalk roads between them and date pills on stakes. Bottom, the third block's three rows and its lone bay, each bay a modelled slab with a lit top, a front face and a cast shadow on the clay.
  focal: the lone bay at the end of the third block
art:
  technique: physically based exterior render, orthographic raked camera, chassis compute_bay instanced, TXT.sky v2wonder kept in frame
  why_this_technique: a schedule drawn as rows of pads is countable and is not a bar chart
  palette: warm concrete, yellow tape, umber clay, chalk roads
  value_structure: Frame median L* planned at 45.
verbatim: []
acceptance:
- the three blocks together span at least 70 percent of the frame width at 432 px
- the three blocks hold exactly FIG.bays_p1, FIG.bays_p2 and FIG.bays_p3 bays, asserted in code
- every bay is one size with a lit top, a front face and a cast
- a strip of sky stays in frame
- no numeral on this slide is absent from claims.json or figures.json
risks:
- reading as a bar chart, so rows, roads and casts carry it
type:
  kicker: "Three phases"
  hook: "Delivered in three phases by July 2028"
  dek: "Riot says 400 MW arrives in September 2027, 200 MW in January 2028 and 310 MW in July 2028. Rent on each phase starts no later than 60 days after its powered pads arrive."
```
---
```yaml
slide: 7
layout: OBJECT_AND_CAPTION
primary_image:
  subject: a site checkpoint gate (kit checkpoint_gate) at the campus entrance at golden hour, its sign panel blank, boom down, a chain link fence running away
  rect:
  - 60
  - 360
  - 960
  - 860
  bleeds: []
accent: none
job: Make the unnamed tenant felt as a blank at the gate.
claims: [c2, c10, c14, c15]
numerals: []
depth:
  eye: 1.6
  horizon: 0
  cues:
  - FORM_SHADING
  - CAST_SHADOW
  - LINEAR_PERSPECTIVE
  - OCCLUSION
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top, the sky with the type. Middle, the gate booth with its glazing and blank cream sign panel and the bollards. Bottom, the striped boom across the caliche drive with tyre ruts, the barrier operator cabinet and the chain link fence running away, all with contact shadows and dust.
  focal: the blank sign panel
art:
  technique: physically based exterior render, kit checkpoint_gate and chain_link_fence, TXT.sky v2wonder
  why_this_technique: a gate is where a tenant's name would go, and it is blank
  palette: steel booth, cream blank sign, caliche drive, copper grass
  value_structure: Frame median L* planned at 40.
verbatim: []
acceptance:
- the gate owns at least 30 percent of the frame
- the sign panel is blank, with no logo or legible word
- no numeral on this slide is absent from claims.json or figures.json
risks:
- a small booth in a wide field, so the camera comes close
type:
  kicker: "No name"
  hook: "Riot names the tenant only as a frontier AI lab"
  dek: "The same lab signed a lease at Riot's Rockdale site earlier this year. Counting that lease and an AMD contract, Riot says it has leased 1,151 MW of critical IT capacity."
```
---
```yaml
slide: 8
layout: SPLIT_HORIZON
primary_image:
  subject: a survey line of fifteen lath stakes, each with one identical pink pennant, across tilled shrink-cracked umber clay at eye level, the low sun ahead throwing fifteen long violet shadows toward the camera
  rect:
  - 0
  - 520
  - 1080
  - 830
  bleeds:
  - left
  - right
  - bottom
accent: none
data_in_art:
  figure: lease_years
  drives: count of lath stakes along the line, one per lease year, read from FIG.lease_years in code
job: Make fifteen years a line a reader can walk.
claims: [c7, c1, c8]
numerals: []
depth:
  eye: 1.4
  horizon: 0
  cues:
  - LINEAR_PERSPECTIVE
  - RELATIVE_SIZE
  - CAST_SHADOW
  - FORM_SHADING
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top, the sky with the type above the vanishing point. Middle, the far stakes converging on the horizon with copper bluestem beyond the line. Bottom, the nearest stakes standing tall in umber clay with mud at their feet, their cream flags lit, and fifteen long parallel shadows crossing the cracked ground toward the camera.
  focal: the nearest stake's flag
art:
  technique: physically based exterior render, kit lath_stake, TXT.ground clay, TXT.sky v2wonder
  why_this_technique: a term of years is a length, and stakes in a line are countable
  palette: pine lath, cream flagging, umber clay, copper grass
  value_structure: Frame median L* planned at 38.
verbatim: []
acceptance:
- the nearest stake stands at least 300 px tall in the 1080 px frame
- the line holds exactly FIG.lease_years stakes, asserted in code
- every stake casts a shadow across the clay
- no numeral on this slide is absent from claims.json or figures.json
risks:
- stakes too thin to count at feed size, so the camera sits along the line
type:
  kicker: "Fifteen years"
  hook: "An average $1.8 billion a year, by Riot's estimate"
  dek: "Riot puts the 15 year lease at about $28 billion of total contract value. Riot estimates its own capital need at $6 million per IT MW, or $5.5 billion overall."
```
---
```yaml
slide: 9
layout: FULL_BLEED
primary_image:
  subject: a low oblique down the first block of bays on chamfered plinths with thick yellow tape toward a sun on the horizon, a 345 kV tower large on the left edge, the later ground graded clay staked only as faint empty string footprints
  rect:
  - 0
  - 420
  - 1080
  - 930
  bleeds:
  - left
  - right
  - bottom
accent: '#ffcc00'
data_in_art:
  figure: bays_p1
  drives: count of lit bays in the first block, read from FIG.bays_p1 in code
job: Give the reader a date to watch and a deadline to act on.
claims: [c3, c27, c28, c30, c32]
numerals: []
depth:
  eye: 22
  horizon: 0
  cues:
  - LINEAR_PERSPECTIVE
  - RELATIVE_SIZE
  - CAST_SHADOW
  - AERIAL
  subject_at:
    X: 0
    Z: 0
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top, the sunset sky with the hook. Middle, the lit first block running into the glow with a transmission tower on the left edge. Bottom, the nearest bays of the first block in close perspective, chamfered concrete and lit tape with contact shadows, and beside them graded clay with string lines and stakes, the dek seated over the clay.
  focal: the lit first block meeting the sun
art:
  technique: physically based exterior render, TXT.sky v2wonder at sunset, chassis compute_bay, kit power_line
  why_this_technique: the first phase is the next dated event, so the close shows it lit and the rest bare
  palette: yellow tape, warm concrete, umber clay, peach horizon
  value_structure: Frame median L* planned at 56.
verbatim: []
acceptance:
- the lit first block spans at least 50 percent of the frame width
- the lit block holds exactly FIG.bays_p1 bays, asserted in code
- the rest of the ground carries no bay tape
- no machine stands on any bay
- no numeral on this slide is absent from claims.json or figures.json
risks:
- reading like a drone aerial, so the horizon and the tower anchor it
type:
  kicker: "What comes next"
  hook: "The first 400 MW is due September 2027"
  dek: "The utility commission's draft standard agreement for large loads connecting to the ERCOT grid would require water and energy disclosure. Comments go through its Interchange in Project 59999 by December 14th."
```
