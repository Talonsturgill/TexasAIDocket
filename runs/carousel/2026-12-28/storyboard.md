# Storyboard, December 28th, 2026 (BESPOKE, LOOK V2, tone explainer)

Item: tx-2026-0447. Claims: out/2026-12-28/claims.json. Figures: out/2026-12-28/figures.json.
Chassis (spine): assets/js/deck/2026-12-28-rampwatch-bespoke.js

## Synthesis
Base treatment: surprise (mistaken identity), with its lineup wall, its sweeper and its accent. Grafted from evidence: the cover's shadow whose owner is held until frame 4, the 227 sign blanks, the full and the empty card drawer. Grafted from human: the operator's hand on the alert at two in the morning and the quiet patrol car. New in the room: the balance with 15 signs against one detector, and ten roadside posts for the ten test ramps.
Declined: cards sorted face down by the AI (it would print the older test as the AI's result), a phone alert frame (tested, not live), the 117 apprehensions (the count matches the 117 ramps by chance and would confuse), an empty lineup room as the close (too near frame 5).

## Tone
explainer, bright and curious, with one quiet frame at dawn for Officer Stephanie Brown. The joke is on the sensor and never on a person.

## Accent
detector lime #C8F22B. Meaning (copy word for word into every brief): a thing the ramp sensor flagged as a wrong-way driver

## Continuity devices
CONTINUITY: CAMERA_MOVE, MOTIF_EVOLUTION
(MOTIF_EVOLUTION is the sweeper: a shadow, a reveal, a suspect in a lineup, then only a sweeper again. CAMERA_MOVE starts below the sign, comes face to face with the sweeper and climbs to the detector's own eye.)
1. Detector lime recurs only as the ring round a flagged thing, on frames 4 and 5, on the printed alert on 8, and is missing on 7 on purpose.
2. The same white and blue sweeper on 1 (shadow), 4, 5 and 7.
3. One palette of cerulean, navy asphalt, sign red, caliche, mesquite green and broom gold.

### Palette

| token | hex | role |
|---|---|---|
| accent | #C8F22B | only a thing the sensor flagged |
| asphalt | #33467E | the ramp |
| sign red | #D3202F | the WRONG WAY sign |
| broom gold | #F2A63A | bristles, beacons |
| caliche | #EFDCB4 | concrete, ground |
| bluebonnet | #3F5FD0 | stripe, drawers |
| teal | #1BA7A4 | bicycle, walls |

## CRAFT PLAN
| slide | shot | largest object, and how it is modelled |
|---|---|---|
| 01 | CLOSE and low, eye about 1 m, near the sign, looking slightly up, the ramp curving away behind it | the wrong_way_sign close and low, glossy red sheeting, a glowing ring of LED lamps, galvanized posts, lit against a blue sky |
| 02 | MEDIUM, three quarter at stack height, the near corner toward the lens, the stacks filling the lower two thirds | the two stacks of brushed aluminium blanks, every sheet its own rounded edge with a shadow line, on timber pallets |
| 03 | MEDIUM and frontal, slightly below the beam, the balance nearly as wide as the frame | the beam balance, turned brass column, enamelled beam with a knife edge and pointer at centre, chains with real links, two wide pans, warm highlights and a soft tarnish, casts and contact shadow on the sweep |
| 04 | WIDE and low, three quarter front, eye about 1.1 m, a wide lens, the sweeper filling two thirds of the frame | the street_sweeper, white enamel with a blue stripe, two bristle brooms, chrome lamps, amber beacons, road dust on the skirts, hard morning key, contact and cast shadow under the tyres |
| 05 | WIDE and straight on at 1.5 m, a longer lens, the whole wall across the frame | the lineup_wall, painted block with raked joints and a gloss sheen under a hard top key, four glossy painted columns, contact shadows on a scuffed concrete floor |
| 06 | WIDE and calm, eye 1.6 m, the car and officer large at one side, the empty ramp rising to the light | the patrol_car, white enamel with dew beads and road dust on the sills, a rose rim from the dawn, tyres in contact on the shoulder |
| 07 | AERIAL, eye about 5 m, just behind and above the camera head looking down the ramp | the camera housing of the ramp_detector huge in the near corner, white enamel, sunshield, glass eye, cable, with the sweeper below it |
| 08 | CLOSE, from the operator's own seat looking down and across the desk to the wall, eye about 1.35 m | the hand and lamp lit cuff on the glossy print, the lime ring round the sweeper large under the fingers, with a mug, a pen and a radio on warm wood |
| 09 | CLOSE, raked from above and in front, about 40 degrees down, both drawers running out of the bottom of the frame | the pair of index_drawer drawers, blue enamel worn bright at the edges, chrome pulls, manila card edges, a bare scratched steel floor in the empty one, window light and cast shadow |

Showstopper frame: 04, the street sweeper coming up the ramp in its lime ring, its depth made by the detector soft in the foreground, contact and cast shadow under it, and the ramp running back to a hazy horizon
Tonal arc: clear morning and red 01, sunny shop 02, one colour studio 03, bright morning 04, blue wall 05, dawn 06, morning from above 07, violet night office 08, warm counter 09

VALUE CUT: frame 6, the deck leaves the bright lineup for a quiet dawn.

## SLIDE DOSSIERS

```yaml
slide: 1
layout: FULL_BLEED
primary_image:
  subject: "a WRONG WAY sign blazing at the edge of a freeway exit ramp, its LED border lit, and thrown across the pale retaining wall beside it the sharp shadow of a big truck with round brushes, its owner out of frame"
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - top
  - left
  - right
  - bottom
accent: none
claims: [c1, c26]
type:
  hook: "The WRONG WAY sign lit up. For what?"
  dek: "TxDOT watches San Antonio's freeway exit ramps for wrong-way drivers. In one test, half of what its radar caught was some other vehicle. The ramp is drawn to illustrate."
job: "Asks what tripped the sign and holds the answer."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (the open sky, top left or top right beside the sign). Middle third, a WRONG WAY sign blazing at the edge of a freeway exit ramp, its LED border lit, and thrown across the pale retaining wall beside it the sharp shadow . Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "a WRONG WAY sign blazing at the edge of a freeway exit ramp, its LED border lit, and thrown across the pale retaining wall beside it the sharp shadow "
art:
  technique: txthree
  why_this_technique: "A lit WRONG WAY sign stops any Texas driver's thumb, and the shadow asks the question."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads 'The WRONG WAY sign lit up. For what?'"
- "the largest object is present and modelled with material and contact at 432 px: the wrong_way_sign close and low, glossy red sheeting, a glowing ring of LED lamps, galvanized posts, lit against a blue sky"
- the wrong way sign owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: exterior
  eye: 1.0
  horizon: 0.7
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  - AERIAL
```

```yaml
slide: 2
layout: FIGURE_SCALE
primary_image:
  subject: "two tall stacks of aluminium sign blanks on pallets in a bright sign shop, exactly 110 in one and 117 in the other, a finished red sign face lying on top of the first and a detector head on top of the second"
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - top
  - left
  - right
  - bottom
accent: none
claims: [c1, c2, c5, c7]
type:
  hook: "227 exit ramps, guarded two ways"
  dek: "About 110 ramps have flashing LED signs. Another 117 have detectors that light the signs and alert TxDOT and police. Each blank here is one ramp."
job: "Sizes the program and names the two kinds of equipment."
numerals:
- value: "227"
  value_from: figures.ramps
- value: "110"
  value_from: figures.sign_ramps
- value: "117"
  value_from: figures.detector_ramps
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (the painted shop wall above the stacks). Middle third, two tall stacks of aluminium sign blanks on pallets in a bright sign shop, exactly 110 in one and 117 in the other, a finished red sign face lying on . Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "two tall stacks of aluminium sign blanks on pallets in a bright sign shop, exactly 110 in one and 117 in the other, a finished red sign face lying on "
art:
  technique: txthree
  why_this_technique: "A sign shop stacks blanks exactly like this, so the reader sees a program as a pile you could count."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads '227 exit ramps, guarded two ways'"
- "the largest object is present and modelled with material and contact at 432 px: the two stacks of brushed aluminium blanks, every sheet its own rounded edge with a shadow line, on timber pallets"
- the pair of blank stacks owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: interior
  eye: 1.1
  horizon: 0.45
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - FORM_SHADING
data_in_art:
  figure: detector_ramps
  drives: "count of sheets in the second stack, read from FIG.detector_ramps, and the first from FIG.sign_ramps"
```

```yaml
slide: 3
layout: DIAGRAM
primary_image:
  subject: "a big brass and enamel beam balance standing level, one pan piled with exactly 15 small WRONG WAY signs, the other pan holding one ramp detector on its pole"
  rect:
  - 20
  - 180
  - 1060
  - 650
  bleeds:
  - right
accent: none
claims: [c3, c6, c7]
type:
  hook: "One detector ramp costs 15 sign ramps"
  dek: "A flashing sign system costs about $3,000 a ramp. A detection system that also sends alerts costs about $45,000. Both sides of the scale hold the same money."
job: "Turns two price tags into one ratio a reader can see."
numerals:
- value: "15"
  value_from: figures.signs_per_detector
- value: "$3,000"
  value_from: figures.sign_cost
- value: "$45,000"
  value_from: figures.detector_cost
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (under the beam between the pans, or the clear studio above it). Middle third, a big brass and enamel beam balance standing level, one pan piled with exactly 15 small WRONG WAY signs, the other pan holding one ramp detector on it. Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "a big brass and enamel beam balance standing level, one pan piled with exactly 15 small WRONG WAY signs, the other pan holding one ramp detector on it"
art:
  technique: txthree
  why_this_technique: "Everybody can read a balance, so 15 to 1 lands before the words do."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads 'One detector ramp costs 15 sign ramps'"
- "the largest object is present and modelled with material and contact at 432 px: the beam balance, turned brass column, enamelled beam with a knife edge and pointer at centre, chains with real links, two wide pans, warm highlights and a soft tarnish, casts and contact shadow on the sweep"
- the beam balance owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: studio
  eye: 1.5
  horizon: 0.5
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - FORM_SHADING
data_in_art:
  figure: signs_per_detector
  drives: "count of signs in the left pan, read from FIG.signs_per_detector"
```

```yaml
slide: 4
layout: FULL_BLEED
primary_image:
  subject: "a white municipal street sweeper coming straight up an exit ramp toward the lens, brooms spinning, dust lifting, a driver in a hard hat at the wheel, a lime detection ring lit on the asphalt round it"
  rect:
  - 0
  - 520
  - 1080
  - 830
  bleeds:
  - left
  - right
  - bottom
accent: '#C8F22B'
claims: [c21, c25, c26]
type:
  hook: "The sensor saw a street sweeper"
  dek: "In a test before the AI, radar on 10 Interstate 35 ramps kept flagging vehicles that weren't wrong-way drivers. They included maintenance vehicles, mainly street sweepers."
job: "Answers the cover and explains why the alarms were a problem."
numerals:
- value: "10"
  value_from: figures.test_ramps
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (the open sky over the hopper). Middle third, a white municipal street sweeper coming straight up an exit ramp toward the lens, brooms spinning, dust lifting, a driver in a hard hat at the wheel, . Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "a white municipal street sweeper coming straight up an exit ramp toward the lens, brooms spinning, dust lifting, a driver in a hard hat at the wheel, "
art:
  technique: txthree
  why_this_technique: "The reveal of the cover's shadow, and it is funny because it is so harmless."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads 'The sensor saw a street sweeper'"
- "the largest object is present and modelled with material and contact at 432 px: the street_sweeper, white enamel with a blue stripe, two bristle brooms, chrome lamps, amber beacons, road dust on the skirts, hard morning key, contact and cast shadow under the tyres"
- the street sweeper owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: exterior
  eye: 1.1
  horizon: 0.62
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  - AERIAL
data_in_art:
  figure: test_ramps
  drives: "count of roadside delineator posts along the ramp, read from FIG.test_ramps"
```

```yaml
slide: 5
layout: FIGURE_SCALE
primary_image:
  subject: "a lineup wall of painted block with short white height ticks beside each column, four painted columns whose heights are the four shares, a street sweeper in front of the tallest, a sedan at the next, an empty spot at the third, a bicycle with a grackle on its saddle at the shortest"
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - top
  - left
  - right
  - bottom
accent: '#C8F22B'
claims: [c21, c25, c26, c27, c28, c29]
type:
  hook: "Meet the ramp sensor's usual suspects"
  dek: "Those 97 radar detections came before the AI. 50 percent were other vehicles and 39 percent real wrong-way drivers. 8 percent were false calls. 3 percent were pedestrians, bicyclists and animals."
job: "Shows the four shares of what the radar caught before the AI."
numerals:
- value: "97"
  value_from: figures.test_alerts
- value: "50"
  value_from: figures.share_other_vehicles
- value: "39"
  value_from: figures.share_real
- value: "8"
  value_from: figures.share_false
- value: "3"
  value_from: figures.share_animals_people
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (across the top of the wall above the columns). Middle third, a lineup wall of painted block with short white height ticks beside each column, four painted columns whose heights are the four shares, a street swee. Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "a lineup wall of painted block with short white height ticks beside each column, four painted columns whose heights are the four shares, a street swee"
art:
  technique: txthree
  why_this_technique: "A lineup is what a sensor does. It points at whoever is standing there."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads 'Meet the ramp sensor's usual suspects'"
- "the largest object is present and modelled with material and contact at 432 px: the lineup_wall, painted block with raked joints and a gloss sheen under a hard top key, four glossy painted columns, contact shadows on a scuffed concrete floor"
- the lineup wall owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: interior
  eye: 1.5
  horizon: 0.6
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - FORM_SHADING
data_in_art:
  figure: share_other_vehicles
  drives: "height of the four painted columns, metres per percent from one constant, read from the four FIG shares"
```

```yaml
slide: 6
layout: SPLIT_HORIZON
primary_image:
  subject: "first light over a freeway, a white patrol car parked quietly on the shoulder at the foot of an exit ramp, seen from behind its right quarter, the empty ramp climbing away to a red WRONG WAY sign, nobody in the frame"
  rect:
  - 400
  - 520
  - 680
  - 660
  bleeds:
  - right
accent: none
claims: [c12]
type:
  hook: "Why San Antonio watches its ramps"
  dek: "An intoxicated wrong-way driver killed San Antonio Police Officer Stephanie Brown in March 2011. Officer Brown was answering a 911 call. The program began after."
job: "Says why anybody watches the ramps at all."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (the deep blue upper sky). Middle third, first light over a freeway, a white patrol car parked quietly on the shoulder at the foot of an exit ramp, seen from behind its right quarter, the emp. Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "first light over a freeway, a white patrol car parked quietly on the shoulder at the foot of an exit ramp, seen from behind its right quarter, the emp"
art:
  technique: txthree
  why_this_technique: "A quiet car and a clear ramp give the officer dignity without a crash, a wreath or a tear."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads 'Why San Antonio watches its ramps'"
- "the largest object is present and modelled with material and contact at 432 px: the patrol_car, white enamel with dew beads and road dust on the sills, a rose rim from the dawn, tyres in contact on the shoulder"
- the patrol car with its officer owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: exterior
  eye: 1.6
  horizon: 0.55
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  - AERIAL
```

```yaml
slide: 7
layout: OBJECT_AND_CAPTION
primary_image:
  subject: "from high on the detector pole, over the shoulder of the camera housing, the same street sweeper passing below on the ramp with no lime ring round it"
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - top
  - left
  - right
  - bottom
accent: none
claims: [c10]
type:
  hook: "Now AI takes a second look"
  dek: "Within the past two years TxDOT's program began using AI in video processing. The aim is to set aside anything that isn't a wrong-way driver before an alert goes out."
job: "Says what the AI is for."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (the empty paved apron inside the curve). Middle third, from high on the detector pole, over the shoulder of the camera housing, the same street sweeper passing below on the ramp with no lime ring round it. Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "from high on the detector pole, over the shoulder of the camera housing, the same street sweeper passing below on the ramp with no lime ring round it"
art:
  technique: txthree
  why_this_technique: "We stand where the machine stands and see that it is only the sweeper."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads 'Now AI takes a second look'"
- "the largest object is present and modelled with material and contact at 432 px: the camera housing of the ramp_detector huge in the near corner, white enamel, sunshield, glass eye, cable, with the sweeper below it"
- the camera housing owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: exterior
  eye: 5.0
  horizon: 0.95
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  - AERIAL
```

```yaml
slide: 8
layout: CLOSE_CROP
primary_image:
  subject: "a traffic center operator's forearm and hand coming in from the lower right, resting on a printed camera still of the sweeper with a solid lime ring round it, a warm desk lamp over the desk, dim cool screens and a big wall clock behind reading two o'clock"
  rect:
  - 80
  - 580
  - 1000
  - 770
  bleeds:
  - right
  - bottom
accent: '#C8F22B'
claims: [c13, c37]
type:
  hook: "The study said a person must check"
  dek: "Texas A&M researchers wrote in January 2024 that staff must review each event before any response. Wrong-way events usually come at night, especially after bars close at 2:00 a.m."
job: "Keeps the human in the story and says when it happens."
numerals:
- value: "2:00"
  value_from: figures.closing_hour
- value: "2024"
  value_from: figures.study_year
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (the coloured wall beside the clock). Middle third, a traffic center operator's forearm and hand coming in from the lower right, resting on a printed camera still of the sweeper with a solid lime ring r. Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "a traffic center operator's forearm and hand coming in from the lower right, resting on a printed camera still of the sweeper with a solid lime ring r"
art:
  technique: txthree
  why_this_technique: "A hand on the picture is a person deciding, and the clock says when."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads 'The study said a person must check'"
- "the largest object is present and modelled with material and contact at 432 px: the hand and lamp lit cuff on the glossy print, the lime ring round the sweeper large under the fingers, with a mug, a pen and a radio on warm wood"
- the operator owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: interior
  eye: 1.25
  horizon: 0.45
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - FORM_SHADING
data_in_art:
  figure: closing_hour
  drives: "angle of the wall clock hands, read from FIG.closing_hour and FIG.closing_minute"
```

```yaml
slide: 9
layout: DOCUMENT
primary_image:
  subject: "two steel card drawers pulled out side by side toward the lens, one packed with exactly 97 upright cards, the other open and completely empty"
  rect:
  - 0
  - 540
  - 900
  - 660
  bleeds:
  - left
accent: none
claims: [c10, c19, c25]
type:
  hook: "No count since the AI went in"
  dek: "TxDOT's pages say the AI reduces false alerts. They give no rate and no number of ramps using it. The full drawer holds the old radar test's 97 detections. The AI's drawer is empty."
job: "Says what isn't public, plainly, and leaves the reader wanting it."
numerals:
- value: "97"
  value_from: figures.test_alerts
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: "Top third, the setting with real tone and light, and the type where the seat falls (the counter or cabinet face above the drawers). Middle third, two steel card drawers pulled out side by side toward the lens, one packed with exactly 97 upright cards, the other open and completely empty. Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge."
  focal: "two steel card drawers pulled out side by side toward the lens, one packed with exactly 97 upright cards, the other open and completely empty"
art:
  technique: txthree
  why_this_technique: "An empty drawer beside a full one is what a missing number looks like."
  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged
  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.
verbatim: []
acceptance:
- "the headline reads 'No count since the AI went in'"
- "the largest object is present and modelled with material and contact at 432 px: the pair of index_drawer drawers, blue enamel worn bright at the edges, chrome pulls, manila card edges, a bare scratched steel floor in the empty one, window light and cast shadow"
- the pair of card drawers owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
depth:
  camera: interior
  eye: 0.6
  horizon: 0.95
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - FORM_SHADING
data_in_art:
  figure: test_alerts
  drives: "count of upright cards in the full drawer, read from FIG.test_alerts"
```
