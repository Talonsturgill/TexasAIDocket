# Storyboard, December 25th, 2026 (BESPOKE, LOOK V2, tone win)

Item: tx-2026-0437. Claims: out/2026-12-25/claims.json. Figures: out/2026-12-25/figures.json.
Chassis (spine): assets/js/deck/2026-12-25-clinicdoor-bespoke.js

## Synthesis
Base treatment: people (out/2026-12-25/treatments/people.json), win tone. Grafted from paperwork: the adding machine tape for the money beat, drawn as three separate strips with no sum because no claim nests one figure in another.

## Tone
win. The open window is the win, never a result. No outcome or time saved is claimed.

## Accent
grant_green #4FC79A. Meaning (copy word for word into every brief): the $37.5 million Initiative 3 offer and what it can buy

## Continuity devices
CONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE
(MOTIF_EVOLUTION is the grant green recorder ring becoming the green tape strip, the lit window, the lit screen and the light in the open door. CAMERA_MOVE walks outward from the exam room to the road, the region and back to a clinic door.)
1. The grant green light recurs: recorder ring, tape strip, window, screen, door.
2. One red clay and caliche Rolling Plains palette with pickup blue.
3. The walk outward, from one room to the door that is open to apply.

| token | hex | role |
|---|---|---|
| accent | #4FC79A | grant green, only on the offer and what it can buy |
| clay | #A8553A | ground |
| caliche | #E4D8C3 | road and plinths |
| galv | #B9BDC0 | metal |
| mesquite | #6E7A5A | brush |
| cream | #E8DCC4 | clinic walls |
| blue | #3E6E8C | pickup and scrubs |

## CRAFT PLAN
| slide | shot | largest object, and how it is modelled |
|---|---|---|
| 01 | MEDIUM, seated eye in the exam room | the exam table with its paper roll and the two seated people, vinyl and cabinet modelled, window sun and scuffed concrete |
| 02 | CLOSE, parallel camera square to the counter | the adding machine tape, three separate paper strips of true relative length with curl, perforation and contact shadow on a worn billing counter |
| 03 | CLOSE, looking down the desk at 50 degrees | the oak desk with three tall paper piles, edges and top sheets modelled, a clipboard and pen, the clinician's empty resting hands |
| 04 | WIDE, standing eye on a caliche road | the metal community telehealth building with its lit window, corrugated siding, roof, door and grime at the base |
| 05 | MEDIUM, over the shoulder at desk height | the 27 inch monitor and desk with blood pressure cuff and pulse oximeter, bezel, stand, cables and wear modelled |
| 06 | AERIAL, parallel camera at 35 degrees on a studio sweep | ten small clinic buildings on round plinths, six on caliche and four on concrete, roofs, doors and windows modelled, joined by a braided cable |
| 07 | MACRO, plan view of a steel plate | the pressed steel record plate with three cut grooves, stamped headings, corner rivets, brushed grain and blued edge |
| 08 | MEDIUM, standing eye at the ambulance bay | the ambulance back half with open rear doors, diamond plate step, hinges, light bar and road dust |
| 09 | WIDE, eye level across the caliche lot at late sun | the metal clinic with its propped glass storefront door, aluminium frame, push bar, closer arm and rubber wedge, rust streaks on the siding |

Showstopper frame: 04, the walker on the caliche road toward the one lit window, with a deep horizon, long cast shadow, contact and foreground against background
Tonal arc: warm interior 01 to 03, opens to bright sky on 04, calm studio and steel 06 and 07, late gold and green door on 09

## SLIDE DOSSIERS

```yaml
slide: 1
layout: FULL_BLEED
primary_image:
  subject: 'A rural exam room at seated eye height: a clinician and an older patient knee to knee beside an exam table, the grant green ringed recorder large and sharp on the counter in the foreground, afternoon sun through a window on red clay and a mesquite'
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: '#4FC79A'
claims:
- c1
type:
  kicker: The exam room
  hook: $37.5 million for rural AI and telehealth
  dek: HHSC is offering federal grants to rural health networks and cooperatives. Every scene in this deck is drawn to illustrate.
  labels: []
job: Feel the room before the policy. Know HHSC is offering $37.5 million for rural AI and telehealth.
numerals:
- value: $37.5
  value_from: figures.offer_usd
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the headline in the bright wall above the window line. Middle third, the clinician and patient facing each other. Bottom third, the recorder puck modelled with fabric weave and soft contact shadow on a worn laminate counter in raking sun.
  focal: The recorder puck with its green ring
art:
  technique: txthree
  why_this_technique: A real room makes the grant physical before it is read.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the exam table with its paper roll and the two seated people, vinyl and cabinet modelled, window sun and scuffed concrete'
- the exam table and two seated people together own at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: interior
  horizon: 0.3
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.15
```

```yaml
slide: 2
layout: DIAGRAM
primary_image:
  subject: 'An adding machine and three separate paper tape strips falling across a clinic billing counter, shot square: a long strip for the five year figure, a shorter one for the two year figure and a short grant green one for the HHSC offer, lengths computed from figures.json, never joined or summed'
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: '#4FC79A'
claims:
- c6
- c7
- c1
- c5
type:
  kicker: The money
  hook: About $1.4 billion over five years
  dek: Texas expects it from the federal Rural Health Transformation Program. Each line on the tape is its own HHSC figure.
  labels:
  - $1.4 billion expected over five years
  - $563,295,386.36 awarded for the first two years
  - $37.5 million offered to rural networks
  - 100% federally funded
job: Know the size of each separate federal figure next to the others.
numerals:
- value: $1.4
  value_from: figures.five_year_usd
- value: $563,295,386.36
  value_from: figures.two_year_usd
- value: $37.5
  value_from: figures.offer_usd
- value: 100%
  value_from: figures.federal_pct
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, headline and dek over the clear counter. Middle third, the adding machine and curling strips. Bottom third, the paper curls with rounded shading, contact shadows and worn wood grain of the billing counter.
  focal: The short green strip
art:
  technique: txbench
  why_this_technique: Three strips at true length let the reader see three separate sizes without a sum.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the adding machine tape, three separate paper strips of true relative length with curl, perforation and contact shadow on a worn billing counter'
- the longest tape spans at least 80 percent of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: ortho
  horizon: 0.2
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.5
data_in_art:
  figure: tape_ratio_two
  drives: strip length from the three tape ratios, checked in code
```

```yaml
slide: 3
layout: CLOSE_CROP
primary_image:
  subject: 'The clinician''s desk from above: three paper piles for documentation, billing and prior authorization, the ringed recorder resting on the nearest pile, two hands flat and empty at the bottom edge, a pool of window sun on the oak'
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: '#4FC79A'
claims:
- c2
- c15
type:
  kicker: The desk
  hook: AI aimed at the clinic's paperwork
  dek: The grants can pay for AI tools for clinical documentation, billing, coding, prior authorization and care coordination.
  labels:
  - Documentation
  - Billing
  - Prior authorization
job: See the work the grant names as the clinician's own desk.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, headline and dek. Middle third, the three piles each with its pill label. Bottom third, two modelled hands with soft knuckle shading and contact shadows on lit oak grain with a sun pool.
  focal: The recorder on the nearest pile
art:
  technique: txthree
  why_this_technique: The named tasks become three things on one desk.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the oak desk with three tall paper piles, edges and top sheets modelled, a clipboard and pen, the clinician''s empty resting hands'
- the oak desk with its paper piles owns at least half of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: interior
  horizon: 0.3
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.3
data_in_art:
  figure: paperwork_tasks
  drives: pile count of three, checked in code
```

```yaml
slide: 4
layout: FULL_BLEED
primary_image:
  subject: A resident walks a pale caliche ranch road toward a small metal community building with one window lit grant green, a blue pickup parked beside it, a utility pole and mesquite on red clay shoulders under a bright afternoon sky
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: '#4FC79A'
claims:
- c4
- c23
type:
  kicker: The access point
  hook: A closer place to be seen
  dek: The grants can set up community telehealth access points for residents with limited broadband or cellular service.
  labels:
  - Community telehealth access point
job: Meet the resident the access point is for.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, headline and dek in the open sky. Middle third, the building with its lit window. Bottom third, the walker modelled large on the rutted caliche road with a long cast shadow and red clay shoulders in relief.
  focal: The lit green window
art:
  technique: txthree
  why_this_technique: An exterior with a real walker gives the access point its distance and scale.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the metal community telehealth building with its lit window, corrugated siding, roof, door and grime at the base'
- the building owns at least a third of the frame width and the walker at least a fifth of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.33
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  eye: 1.6
```

```yaml
slide: 5
layout: OBJECT_AND_CAPTION
primary_image:
  subject: 'Inside the access point: a resident in three quarter from behind at a desk facing a lit monitor with a webcam, a blood pressure cuff and a pulse oximeter on the desk, the caliche lot through the window'
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: '#4FC79A'
claims:
- c20
- c19
- c3
type:
  kicker: The visit
  hook: Telehealth for prevention and chronic care
  dek: Early focus areas include maternal health, behavioral health and preventive screening.
  labels:
  - Behavioral health
  - Maternal health
  - Radiology
  - Chronic disease management
job: Know which care the telehealth names.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, headline and dek against the wall. Middle third, the monitor with four tiles. Bottom third, the cuff, oximeter and the resident's shoulder, rounded and lit with cast shadows on the wood desk.
  focal: The monitor lit grant green
art:
  technique: txthree
  why_this_technique: A visit is a person at a screen with instruments to hand.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the 27 inch monitor and desk with blood pressure cuff and pulse oximeter, bezel, stand, cables and wear modelled'
- the monitor owns at least a third of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: interior
  horizon: 0.3
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.2
data_in_art:
  figure: telehealth_services
  drives: screen tile count, checked in code
```

```yaml
slide: 6
layout: FIGURE_SCALE
primary_image:
  subject: A diorama of ten small clinic buildings on round plinths joined by one braided cable, six on pale caliche for rural members and four on grey concrete, one small person at a door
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
- c13
- c14
type:
  kicker: Who can apply
  hook: At least 60% rural members
  dek: Clinically integrated networks, accountable care organizations and similar cooperatives qualify. HHSC will fund two or more through a competitive request for applications.
  labels:
  - Rural member
  - Other member
job: Know a network must be at least 60% rural members.
numerals:
- value: 60%
  value_from: figures.rural_min_pct
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, headline and dek. Middle third, the ten modelled clinics. Bottom third, the front plinths with their soft contact shadows, roof shading and lit caliche texture.
  focal: The six caliche plinths
art:
  technique: txthree
  why_this_technique: Equal units make a minimum share countable.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: ten small clinic buildings on round plinths, six on caliche and four on concrete, roofs, doors and windows modelled, joined by a braided cable'
- the ten clinics together span at least 80 percent of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: interior
  horizon: 0.3
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 4.0
data_in_art:
  figure: rural_units
  drives: caliche plinth count and concrete plinth count, checked in code
```

```yaml
slide: 7
layout: DOCUMENT
primary_image:
  subject: A brushed steel record plate in plan with stamped headings for clinical quality, patient experience and cost reduction over three long empty grooves, a riveted strip below for compliant software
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
- c18
- c16
- c17
- c21
type:
  kicker: The conditions
  hook: Every funded site will measure outcomes
  dek: Software and hardware must fully comply with CMS Health Tech Ecosystem criteria. CMS Early Adopters get priority.
  labels:
  - Clinical quality
  - Patient experience
  - Cost reduction
  - Compliant software only
  - A plan for rural provider independence
job: Know what each funded site will have to measure.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, headline and dek. Middle third, the three empty grooves with their headings. Bottom third, a raised riveted steel strip with brushed grain, domed rivets and cast shadows on the plate's blued edge.
  focal: The empty grooves
art:
  technique: txbench
  why_this_technique: Empty grooves show measures that are asked for and not yet filled.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the pressed steel record plate with three cut grooves, stamped headings, corner rivets, brushed grain and blued edge'
- the plate owns at least three quarters of the frame width
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: ortho
  horizon: 0.2
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.5
data_in_art:
  figure: outcome_measures
  drives: groove count, checked in code
```

```yaml
slide: 8
layout: SPLIT_HORIZON
primary_image:
  subject: 'A small rural hospital ambulance bay at mid afternoon: an ambulance backed in with rear doors open, a paramedic and a clinic nurse talking at the tailgate, the hospital entry behind'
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
- c22
- c24
type:
  kicker: The neighbours
  hook: Hospitals, clinics and EMS are named
  dek: Recipients must set up a way for providers using the tools to share best practices and troubleshoot challenges.
  labels:
  - Rural hospital
  - Rural health clinic
  - EMS provider
job: Know hospitals, clinics and EMS are named.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, headline and dek in the sky. Middle third, the two people at the open doors. Bottom third, the ribbed bumper step and concrete bay with tyre scuffs, the two rounded figures each with a long cast shadow across it, texture on the worn lit concrete.
  focal: The two people talking at the tailgate
art:
  technique: txthree
  why_this_technique: Two people in conversation show the named stakeholders sharing what works.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the ambulance back half with open rear doors, diamond plate step, hinges, light bar and road dust'
- the ambulance owns at least half of the frame width and each person at least a quarter of the height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.33
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  eye: 1.6
data_in_art:
  figure: stakeholders
  drives: person and pill count, checked in code
```

```yaml
slide: 9
layout: FULL_BLEED
primary_image:
  subject: A single storey metal clinic seen across its caliche lot with the glass front door propped open by a rubber wedge, a strip of grant green light falling across the threshold, a blank notice inside the glass, a pickup, mesquite and a utility pole, long late sun
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - bottom
accent: '#4FC79A'
claims:
- c12
- c11
- c9
type:
  kicker: Before it closes
  hook: Applications close February 2nd, 2027
  dek: They opened December 17th on the HHSC Grants Portal. Which rural network will apply?
  labels:
  - HHSC Grants Portal
  - texasaidocket.com
job: Know applications close February 2nd, 2027 through the HHSC Grants Portal.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, headline and dek in the sky. Middle third, the open door. Bottom third, the pebbled caliche lot with relief, long cast shadows and the green light spilling over the worn threshold.
  focal: The propped open door
art:
  technique: txthree
  why_this_technique: An open door with nobody in it leaves the next step to the reader.
  palette: win tone, red clay, caliche, cream and pickup blue, grant green only on the offer and what it can buy
  value_structure: LOOK V2 win tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the metal clinic with its propped glass storefront door, aluminium frame, push bar, closer arm and rubber wedge, rust streaks on the siding'
- the clinic with its open door owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.33
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  eye: 1.6
```
