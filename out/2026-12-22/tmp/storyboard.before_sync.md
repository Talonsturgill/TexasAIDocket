# Storyboard, extra edition in the December 22nd slot, 2026 (BESPOKE, LOOK V2, tone people)

Item: tx-2026-0436. Claims: out/2026-12-22/claims.json, story tamu-dreams (c89, c90, c99 to c134). Figures: out/2026-12-22/figures.json.
Chassis (spine): assets/js/deck/2026-12-22-rolemodel-bespoke.js

## Synthesis
Base treatment: people (out/2026-12-22/treatments/people.json), people tone. The tool's whole idea is that a treatment target arrives as a person who resembles the patient, so likeness is the evidence and the deck never draws the algorithm. It draws one man, the men like him, one doorway that stands for the predicted risk line, and people counted either side of that doorway at one scale.
Grafted from goal: every count acceptance item reads the scene the code built and never the pill, and the hundred are probed first because they are the build risk. Its lime string on a caliche path made the same argument as the doorway with less of the clinic in it.
Grafted from mechanism: frame 4 keeps the patient unplaced, since the source gives no risk number for him, as that pitch's rule frame did with its one loose bead.
Why not mechanism as base: sieves and beads explain a filter, and the source describes a search for people. The pitch needed its people frames to land the result anyway.
Why not goal as base: win would overclaim a proof of concept with no measured outcome.

## Tone
people. The last six decks were watch, wonder, explainer, watch, wonder, explainer. The source opens on a person walking into a doctor's office and the researcher's own test is the person sitting in front of the doctor.

## Accent
bluebonnet #4E5FA8. Meaning (copy word for word into every brief): a clinical role model, a patient like this one whose predicted risk is lower

## Continuity devices
CONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE, EDGE_TEASE

1. Motif evolution. One doorway portal (NEW KIT MODEL `clinic_portal`) is the predicted risk line and changes state with the argument. Frame 1 it is a glazed corridor behind the patient with one bluebonnet figure passing. Frame 4 it is measured, set at 20 of 100 along a corridor. Frame 5 people stand either side of it. Frame 6 the camera stands on the near side looking through. Frame 9 it has become four closed doors.
2. Camera move. Frames 5 and 6 are the same forecourt and the same 100 people, first from a high axonometric and then from eye height inside the 40, so the swipe drops the reader from the count into the crowd.
3. Edge tease. Frame 1's bluebonnet figure is cut by the right edge and completes as the first man of frame 2's lineup. Frame 3's footprint trails run off the right edge toward frame 4's corridor.
4. Value and palette arc. Warm apricot interior, then open studio, then the brightest frame at 5, then plum shade at 6 and 7, then a quiet lit corridor at 9. Monotonic after the peak, never black.

### Palette

| token | hex | role |
|---|---|---|
| accent | #4E5FA8 | bluebonnet, only a role model's shirt or the thread of a role model's trail |
| patient_rust | #B4664F | the patient's shirt on every frame he appears in |
| apricot | #F2D9C4 | people tone walls and sweep |
| sage | #9DB79A | the clinic carpet of frame 3 and non match shirts |
| brass | #C9A24B | door sills and thresholds |
| shade | #5A3A78 | people tone shadows, plum and violet, never black |

## Beats
1. COVER. The PATIENT seated on the edge of `exam_table`, pose `sit_read` with `headPitch` down and hands on knees, three quarter from the front, filling the left two thirds of the frame from knee to crown. Room from `TXT.interior(R, { w: 3.6, d: 3.2, h: 2.7, floor: 'concrete', wall: 0xf2d9c4, window: 'left', light: 0.6 })`. Behind his shoulder a glazed corridor wall (`K.finish.glass(0xd9e4ff)` pane 2.4 x 1.4 m in a `clinic_portal` frame, leaf none) and in the corridor one ROLE MODEL (seed 31, pose `walk`) cut in half by the right edge. `TXT.contact` under the table, the step and both figures. Feel: The quiet after a doctor says the words high risk. One ordinary man, close enough to be someone the reader knows. Know: A patient in his early 50s with elevated blood pressure and cholesterol is at high risk of a heart attack or stroke. The cover asks who like him already reached a safer number and holds the answer for later slides. Figure: none. Claims c99, c100. Medium txthree spatial scene, lit interior.
2. THE ROLE MODELS. Four full height figures in `TXT.studio(R, { tone: 'people', w: 9, d: 6, h: 4.5, radius: 1.8 })`. The PATIENT at left, pose `hands_on_hips`, then three ROLE MODELS (seeds 31, 47, 58) in the identical pose at 0.75 m spacing, stepping back in depth so they overlap. Two NON MATCH figures (slim 1.88 m `walk`, medium 1.62 m `read`) leave frame top right, small and in the sweep's soft falloff. The four heads sit on one level line, which is the likeness. Feel: Recognition. The reader looks down a line of men and sees the same man three more times before reading anything. Know: The tool, DreAMS, looks for clinical role models. These are patients who share a similar medical history, health characteristics and lifestyle with the high risk patient and have a lower predicted risk. Figure: none. Claims c102, c103, c104, c112. Medium txthree spatial scene, studio sweep.
3. THE SEARCH. A clinic carpet seen in plan, 4.0 x 5.0 m of ground filling the frame. `TXBENCH.relief` with a height function of loop pile carpet (0 to 6 mm, sage green albedo), shoe prints pressed 3 mm into the pile in many trails, two brass `clinic_portal` threshold bars 12 mm proud at the top edge (one per data source), each with an 8 mm ribbed rubber mat. From each threshold a fan of trails walks down the frame. Most fade into the pile. A handful that share one stride length and shoe size converge on a single pair of rust coloured shoe soles standing at the bottom, and those kept trails are picked out in bluebonnet thread. Lit by `TXLOOK.reliefLight()` from `TXLOOK.sky2d`, the chassis key raking the pile so every print holds a shadow. Feel: A crowd reduced to its traces. Thousands of ordinary walks, and a few that go the way his would. Know: DreAMS combines machine learning and mathematical optimization to search existing patient data. The proof of concept drew on two sources, a clinical trial and a national health survey. Figure: data_sources. Claims c105, c110, c101, c131. Medium txbench material relief (flat in life, so plan is the right view).
4. THE LINE. A dollhouse cutaway of one straight corridor, 10.0 m long, 1.8 m wide, 2.7 m high, front wall removed. Built from `K.box` wall and slab members with `TXT.roundedBox` edges, terrazzo floor in cream. The floor is the scale: its length is 100 units and ONE `clinic_portal` (leaf open, wall both sides) stands at 20 units from the left end, so the room left of it is one fifth of the run. The three ROLE MODELS stand inside that room, pose `stand`, turned toward the door. The PATIENT stands in the long part of the corridor, pose `stand`, facing the door, cut by the right frame edge so his own position reads as beyond the line and no number. A 'predicted' accent pill sits on the door head. Feel: A distance a person could walk. The men like him are in a room he can see into. Know: The target in the case study is a predicted risk of a cardiovascular event under 20%. The tool weighs how far a patient's measurements would have to move and whether a treatment would be unsuitable for him. Figure: risk_ceiling_pct. Claims c89, c103, c106. Medium txthree spatial scene, orthographic cutaway.
5. THE RESULT. A clinic forecourt from above, 16 x 20 m of `TXT.ground(R, { surface: 'concrete' })` with a `lawn` margin and one `K.make('crape_myrtle', { bloom: 'white' })` at the top corner. A canopy wall runs across the frame with ONE `clinic_portal` (leaf none) in it. One hundred individual `K.make('person', { detail: 'low' })` figures, every one a high risk patient in the warm family (rust, ember, dust, apricot shirts, mixed heights and builds, seeded). Sixty stand loose and unranked on the sunlit side past the door, turned every which way, talking. Forty stand on the near side in the canopy's plum shade, facing the door. Loose placement at 0.9 m minimum spacing, never a grid. The door is the only thing between them. No bluebonnet in this frame: nobody here is a role model. Feel: Most of them made it into the sun. Not all. Know: In the proof of concept, meeting the targets the tool found could bring predicted risk under 20% for more than 60% of high risk patients. The university puts that at least 20% ahead of alternative approaches. Figure: patients_per_hundred_floor. Claims c89, c110, c111, c129. Medium txthree spatial scene, outdoor, v2people world. HARDEST FRAME.
6. PREDICTED, NOT LIVED. The same forecourt and the same seeded 100 people as frame 5, from inside the shade. Three near figures from the 40 fill the foreground from the waist up, backs and shoulders to camera, cropped by both side edges. Past them the `clinic_portal` frames the sunlit group beyond, bright apricot through a plum surround. The remaining shade figures stand at mid depth so the whole 40 is in the scene the code builds. Feel: Standing among the ones still waiting, looking through at the others. Know: Up to 40 in every hundred did not get under the line even in the model. The figure is a predicted risk from a risk model that carries its own uncertainty. No patient was treated and no outcome was measured. Figure: remainder_per_hundred_ceiling. Claims c89, c107, c110. Medium txthree spatial scene, outdoor in shade, v2people world.
7. FEWER MATCHES. Frame 2's studio mirrored and cooled. A different patient at right, `K.make('person', { seed: 73, height: 1.60, build: 'slim', shirt: 0xE0956A, pose: 'stand' })`, facing left down the line. Beside her exactly one ROLE MODEL of HER height and build in bluebonnet (seed 88, height 1.61, build 'slim'). Beyond that match the sweep is empty and long, the floor running clean to the left edge with only her own cast shadow lying across it. No empty chairs and no floor marks, the emptiness is the studio itself. Feel: The lineup again, and this time it is nearly empty. Know: A patient who is less well represented in the data may get fewer suitable matches. The researcher says that is why diverse patient data is needed. Figure: none. Claims c108. Medium txthree spatial scene, studio sweep.
8. WHO BUILT IT. `TXT.interior(R, { w: 7, d: 5.5, h: 3, floor: 'concrete', wall: 0xead2bd, window: 'left', light: 0.6 })` with `K.make('conference_table', { seats: 4, shape: 'rect', wood: 'oak', chairs: true, chairStyle: 'task' })`. Four seated `person` figures, role 'official', pose `sit_read`, seeds and builds all different, one per author. Four `K.make('laptop', { open: 105, screen: 'chart' })`, one before each. One `K.make('bound_transcript', { leaves: 0.012 })` in the middle of the table as the paper. Nearest figure's shoulder cropped by the bottom edge so the reader sits at the table. Feel: A working table. Real people built this and signed their names. Know: Dr. Esmaeil Keyvanshokooh of Texas A&M's Mays Business School developed the tool with three co-authors at Georgia Tech, Emory and the University of Washington. The paper ran in Production and Operations Management on July 9th, inside a larger NIH funded project on Type 2 diabetes and hypertension. Figure: authors. Claims c123, c118, c119, c120, c121, c122, c116, c117. Medium txthree spatial scene, lit interior.
9. CLOSE. One corridor at eye height, 14 m long, built as frame 4's corridor in perspective. In the near left foreground, large and cropped by the left and bottom edges, `K.make('workstation_cart', { lit: true, screen: 'chart', yaw: 0.5 })` standing in for the tool. Down the corridor FIG.steps_before_clinic `clinic_portal` models with `leaf: 'closed'`, evenly spaced from 3 m to 11 m, each vision panel glowing warmer than the last. Through the last panel, small and lit, the PATIENT on the `exam_table` from frame 1. Nobody in the corridor. Feel: It is close, and it is not in the room yet. Know: DreAMS is not in clinical use. The university names four steps on the way there. A physician survey, connecting the tool to patient records, a way for physicians to review its suggestions during appointments and evaluating its effect on decisions and patient health over time. Figure: steps_before_clinic. Claims c90, c114, c115, c126. Medium txthree spatial scene, lit interior corridor.

## data_in_art
3 data_sources, 4 risk_ceiling_pct, 5 patients_per_hundred_floor and remainder_per_hundred_ceiling, 6 remainder_per_hundred_ceiling, 8 authors and institutions, 9 steps_before_clinic.

## CRAFT PLAN
| slide | shot | largest object, and how it is modelled |
|---|---|---|
| 01 | MEDIUM, seated eye level in a lit exam room | the patient, kit person at full detail in a rust shirt, apricot window key with a plum shadow side, contact shadows under him and the table |
| 02 | WIDE, low on a studio sweep | the four men, kit person at full detail, one soft key from the right, each with a contact shadow and overlapping the next |
| 03 | AERIAL, plan of a floor | the carpet, a loop pile relief with shoe prints pressed into it, raking light holding a shadow in every print, brass sills proud of the pile |
| 04 | WIDE, parallel cutaway | the corridor, cream terrazzo and painted plaster with the front wall removed, lit by a window key through the cut with contact shadows under every figure, the doorway with lever handle, hinges and brass sill |
| 05 | AERIAL, parallel axonometric over a forecourt | the hundred people, kit person each with a head, shoulders and a long violet cast shadow, sunlit concrete against a plum canopy shade |
| 06 | CLOSE, among the people in shade | the three near figures, kit person at full detail from the waist up, saturated plum shade with apricot rim light from the doorway |
| 07 | WIDE, high on an empty sweep | the slim patient, kit person at full detail in an apricot shirt, key from the left throwing her long shadow across the bare floor |
| 08 | MEDIUM, seated at the table's open end | the conference table, kit oak with four task chairs and four seated people, window key with a plum fill and contact shadows |
| 09 | CLOSE, beside the cart in a corridor | the workstation cart, kit model with a lit screen, cropped large, warm spill from three door vision panels on its edges |
Showstopper frame: 05, one hundred people either side of one doorway, sun against plum shade
Tonal arc: warm and quiet on 01, opens on 02 to 04, lifts to the brightest on 05, drops into plum shade on 06 and 07, settles in a lit corridor on 09

## SLIDE DOSSIERS

Bespoke: each artist composes its own picture and places its type. The type strings below are the directors' working lines until the copy chamber fixes them.

```yaml
slide: 1
layout: FULL_BLEED
primary_image:
  subject: "The patient, a heavy set man in a rust shirt, seated on the edge of an exam table with a glazed corridor behind him and one bluebonnet figure passing"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - left
  - right
  - bottom
accent: '#4E5FA8'
claims: [c99, c100]
type:
  kicker: "Cover"
  hook: "Who like him already got there?"
  dek: "A patient in his early 50s with elevated blood pressure and cholesterol is at high risk of a heart attack or stroke. The cover asks who like him already reached a safer number and holds the answer for later slides."
job: "Feel: The quiet after a doctor says the words high risk. One ordinary man, close enough to be someone the reader knows. Know: A patient in his early 50s with elevated blood pressure and cholesterol is at high risk of a heart attack or stroke. The cover asks who like him already reached a safer number and holds the answer for later slides."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the patient's head and shoulders against the glazed corridor with the bluebonnet figure passing at right. Middle third, his torso and hands on his knees on the exam table. Bottom third, his shoes on the pull out step and the table's laminate base lit apricot by the window with a plum contact shadow on the floor, the hook and dek seated low right over the shaded cabinet front.
  focal: "The patient, a heavy set man in a rust shirt, seated on the edge of an exam table with a glazed corridor behind him and one bluebonnet figure passing"
art:
  technique: txthree
  why_this_technique: "Bodies at human scale carry the likeness and the count, which needs a camera, a ground and cast shadows."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: The patient, a heavy set man in a rust shirt, seated on the edge of an exam table with a glazed corridor behind him and one bluebonnet figure passing"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the seated patient stands at least 240 px tall at 432px
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: medium
  eye: 1.15
  horizon: 520
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - LINEAR_PERSPECTIVE
```

```yaml
slide: 2
layout: FIGURE_SCALE
primary_image:
  subject: "Four men of one height, build and stance on a studio sweep, the patient in rust and three role models in bluebonnet, heads on one level line"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - bottom
  - left
accent: '#4E5FA8'
claims: [c102, c103, c104, c112]
type:
  kicker: "The role models"
  hook: "Men like him, with a lower predicted risk"
  dek: "The tool, DreAMS, looks for clinical role models. These are patients who share a similar medical history, health characteristics and lifestyle with the high risk patient and have a lower predicted risk."
job: "Feel: Recognition. The reader looks down a line of men and sees the same man three more times before reading anything. Know: The tool, DreAMS, looks for clinical role models. These are patients who share a similar medical history, health characteristics and lifestyle with the high risk patient and have a lower predicted risk."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the hook and dek on the sweep's upper wall above the heads. Middle third, four heads on one level line and four pairs of shoulders. Bottom third, four pairs of legs and shoes lit from the right, each casting a soft plum shadow that overlaps the next man's across the apricot sweep.
  focal: "Four men of one height, build and stance on a studio sweep, the patient in rust and three role models in bluebonnet, heads on one level line"
art:
  technique: txthree
  why_this_technique: "Bodies at human scale carry the likeness and the count, which needs a camera, a ground and cast shadows."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: Four men of one height, build and stance on a studio sweep, the patient in rust and three role models in bluebonnet, heads on one level line"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the four men own at least half of the frame height
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: wide
  eye: 0.95
  horizon: 700
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
```

```yaml
slide: 3
layout: DIAGRAM
primary_image:
  subject: "A clinic carpet in plan as a material relief, shoe print trails fanning from two brass door sills, the few kept trails stitched in bluebonnet thread to one pair of rust shoe soles"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - top
  - right
  - bottom
accent: '#4E5FA8'
claims: [c105, c110, c101, c131]
type:
  kicker: "The search"
  hook: "It searches the people already on record"
  dek: "DreAMS combines machine learning and mathematical optimization to search existing patient data. The proof of concept drew on two sources, a clinical trial and a national health survey."
job: "Feel: A crowd reduced to its traces. Thousands of ordinary walks, and a few that go the way his would. Know: DreAMS combines machine learning and mathematical optimization to search existing patient data. The proof of concept drew on two sources, a clinical trial and a national health survey."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, two brass door sills and the fans of shoe prints leaving them. Middle third, trails fading into the carpet pile at left and the type column on quiet pile at right. Bottom third, the kept trails stitched in bluebonnet thread meeting the rust shoe soles, every print holding a raked shadow in the lit sage pile.
  focal: "A clinic carpet in plan as a material relief, shoe print trails fanning from two brass door sills, the few kept trails stitched in bluebonnet thread to one pair of rust shoe soles"
art:
  technique: txbench
  why_this_technique: "Flat in life, footprints on a floor, so a measured relief in plan is the honest view."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: A clinic carpet in plan as a material relief, shoe print trails fanning from two brass door sills, the few kept trails stitched in bluebonnet thread to one pair of rust shoe soles"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the carpet relief owns at least half of the frame and the rust shoe soles stand at least 60 px wide at 432px
- no legible text, logo or brand mark is drawn in the art
- "the count or length the art draws is read from window.FIG.data_sources in the slide code, with a check that throws on a mismatch"
depth:
  camera: aerial
  eye: 5.0
  horizon: 0
  cues:
  - CAST_SHADOW
  - FORM_SHADING
  - TEXTURE_GRADIENT
data_in_art:
  figure: data_sources
  drives: "threshold count, the number of brass door sills the trails enter from"
```

```yaml
slide: 4
layout: SPLIT_HORIZON
primary_image:
  subject: "A cutaway corridor whose floor is the scale, one doorway standing a fifth of the way along, three role models in the room past it and the patient in the long run before it"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - right
  - left
accent: '#4E5FA8'
claims: [c89, c103, c106]
type:
  kicker: "The line"
  hook: "The line is a predicted risk under 20%"
  dek: "The target in the case study is a predicted risk of a cardiovascular event under 20%. The tool weighs how far a patient's measurements would have to move and whether a treatment would be unsuitable for him."
job: "Feel: A distance a person could walk. The men like him are in a room he can see into. Know: The target in the case study is a predicted risk of a cardiovascular event under 20%. The tool weighs how far a patient's measurements would have to move and whether a treatment would be unsuitable for him."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the corridor's back wall and the doorway head. Middle third, the three role models in the short room and the patient in the long run. Bottom third, the lit edge of the terrazzo floor slab with its plum shadow falling below it, and the hook and dek seated under that edge on the tone's wash.
  focal: "A cutaway corridor whose floor is the scale, one doorway standing a fifth of the way along, three role models in the room past it and the patient in the long run before it"
art:
  technique: txthree
  why_this_technique: "Bodies at human scale carry the likeness and the count, which needs a camera, a ground and cast shadows."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: A cutaway corridor whose floor is the scale, one doorway standing a fifth of the way along, three role models in the room past it and the patient in the long run before it"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the corridor cutaway owns at least half of the frame width and each figure stands at least 60 px tall at 432px
- no legible text, logo or brand mark is drawn in the art
- "the count or length the art draws is read from window.FIG.risk_ceiling_pct in the slide code, with a check that throws on a mismatch"
depth:
  camera: wide
  eye: 4.0
  horizon: 420
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
data_in_art:
  figure: risk_ceiling_pct
  drives: "portal position along the corridor, as a length out of 100 units of floor at one scale"
```

```yaml
slide: 5
layout: GRID
primary_image:
  subject: "One hundred people on a clinic forecourt from above, the larger group loose in the sun past one doorway and the smaller group in plum canopy shade before it"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - left
  - right
  - top
  - bottom
accent: none
claims: [c89, c110, c111, c129]
type:
  kicker: "The result"
  hook: "More than 60 in every hundred cross it"
  dek: "In the proof of concept, meeting the targets the tool found could bring predicted risk under 20% for more than 60% of high risk patients. The university puts that at least 20% ahead of alternative approaches."
job: "Feel: Most of them made it into the sun. Not all. Know: In the proof of concept, meeting the targets the tool found could bring predicted risk under 20% for more than 60% of high risk patients. The university puts that at least 20% ahead of alternative approaches."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the larger group loose in the sun with long shadows. Middle third, the canopy roof carrying the type and the one doorway through it. Bottom third, the smaller group standing in the canopy's plum cast shadow facing the door, each lit on the shoulders by sky light with a soft contact shadow.
  focal: "One hundred people on a clinic forecourt from above, the larger group loose in the sun past one doorway and the smaller group in plum canopy shade before it"
art:
  technique: txthree
  why_this_technique: "Bodies at human scale carry the likeness and the count, which needs a camera, a ground and cast shadows."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: One hundred people on a clinic forecourt from above, the larger group loose in the sun past one doorway and the smaller group in plum canopy shade before it"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the hundred people own at least half of the frame and each figure stands at least 18 px tall at 432px
- no legible text, logo or brand mark is drawn in the art
- "the count or length the art draws is read from window.FIG.patients_per_hundred_floor in the slide code, with a check that throws on a mismatch"
depth:
  camera: aerial
  eye: 14.0
  horizon: 120
  cues:
  - CAST_SHADOW
  - OCCLUSION
data_in_art:
  figure: patients_per_hundred_floor
  drives: "count of people standing past the portal. `remainder_per_hundred_ceiling` sets the count before it. One person is one of every hundred high risk patients"
```

```yaml
slide: 6
layout: CLOSE_CROP
primary_image:
  subject: "Shoulders and backs of three people in plum shade filling the foreground, the doorway beyond them framing the sunlit group"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - left
  - right
  - bottom
accent: none
claims: [c89, c107, c110]
type:
  kicker: "Predicted, not lived"
  hook: "Predicted, not yet lived"
  dek: "Up to 40 in every hundred did not get under the line even in the model. The figure is a predicted risk from a risk model that carries its own uncertainty. No patient was treated and no outcome was measured."
job: "Feel: Standing among the ones still waiting, looking through at the others. Know: Up to 40 in every hundred did not get under the line even in the model. The figure is a predicted risk from a risk model that carries its own uncertainty. No patient was treated and no outcome was measured."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the underside of the canopy with the hook and dek upper left. Middle third, three pairs of shoulders and heads against the bright doorway. Bottom third, backs and arms modelled in plum shade with an apricot rim of light from the doorway along each sleeve, cropped by the frame.
  focal: "Shoulders and backs of three people in plum shade filling the foreground, the doorway beyond them framing the sunlit group"
art:
  technique: txthree
  why_this_technique: "Bodies at human scale carry the likeness and the count, which needs a camera, a ground and cast shadows."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: Shoulders and backs of three people in plum shade filling the foreground, the doorway beyond them framing the sunlit group"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the three near figures own at least half of the frame height
- no legible text, logo or brand mark is drawn in the art
- "the count or length the art draws is read from window.FIG.remainder_per_hundred_ceiling in the slide code, with a check that throws on a mismatch"
depth:
  camera: close
  eye: 1.6
  horizon: 560
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
data_in_art:
  figure: remainder_per_hundred_ceiling
  drives: "count of people on the camera's side of the portal, at the same one person scale as frame 5"
```

```yaml
slide: 7
layout: OBJECT_AND_CAPTION
primary_image:
  subject: "A slim patient in an apricot shirt beside exactly one bluebonnet role model of her own height, the rest of the studio sweep empty and long"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - right
  - bottom
accent: '#4E5FA8'
claims: [c108]
type:
  kicker: "Fewer matches"
  hook: "Fewer like you on file, fewer matches"
  dek: "A patient who is less well represented in the data may get fewer suitable matches. The researcher says that is why diverse patient data is needed."
job: "Feel: The lineup again, and this time it is nearly empty. Know: A patient who is less well represented in the data may get fewer suitable matches. The researcher says that is why diverse patient data is needed."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the empty sweep wall above the two heads. Middle third, the patient and her one role model at right and the hook and dek large at left in the empty sweep. Bottom third, her long plum cast shadow raking across the lit apricot sweep floor toward the empty side, with both figures' shoes and contact shadows at right.
  focal: "A slim patient in an apricot shirt beside exactly one bluebonnet role model of her own height, the rest of the studio sweep empty and long"
art:
  technique: txthree
  why_this_technique: "Bodies at human scale carry the likeness and the count, which needs a camera, a ground and cast shadows."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: A slim patient in an apricot shirt beside exactly one bluebonnet role model of her own height, the rest of the studio sweep empty and long"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the patient and her one role model each stand at least 200 px tall at 432px
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: wide
  eye: 1.9
  horizon: 520
  cues:
  - CAST_SHADOW
  - RELATIVE_SIZE
```

```yaml
slide: 8
layout: FULL_BLEED
primary_image:
  subject: "Four researchers seated at an oak conference table, one laptop before each and one bound paper in the middle"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - bottom
  - left
  - right
accent: none
claims: [c123, c118, c119, c120, c121, c122, c116, c117]
type:
  kicker: "Who built it"
  hook: "4 researchers, 4 institutions"
  dek: "Dr. Esmaeil Keyvanshokooh of Texas A&M's Mays Business School developed the tool with three co-authors at Georgia Tech, Emory and the University of Washington. The paper ran in Production and Operations Management on July 9th, inside a larger NIH funded project on Type 2 diabetes and hypertension."
job: "Feel: A working table. Real people built this and signed their names. Know: Dr. Esmaeil Keyvanshokooh of Texas A&M's Mays Business School developed the tool with three co-authors at Georgia Tech, Emory and the University of Washington. The paper ran in Production and Operations Management on July 9th, inside a larger NIH funded project on Type 2 diabetes and hypertension."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the back wall with the hook and dek upper right above the far two heads. Middle third, four seated people and four open laptops. Bottom third, the oak table top lit by the window with the shadow of each laptop across it, the bound paper and the nearest seated shoulder in plum shade.
  focal: "Four researchers seated at an oak conference table, one laptop before each and one bound paper in the middle"
art:
  technique: txthree
  why_this_technique: "Bodies at human scale carry the likeness and the count, which needs a camera, a ground and cast shadows."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: Four researchers seated at an oak conference table, one laptop before each and one bound paper in the middle"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the table and its four seated people own at least half of the frame width
- no legible text, logo or brand mark is drawn in the art
- "the count or length the art draws is read from window.FIG.authors in the slide code, with a check that throws on a mismatch"
depth:
  camera: medium
  eye: 1.2
  horizon: 560
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - LINEAR_PERSPECTIVE
data_in_art:
  figure: authors
  drives: "count of people seated at the table. `institutions` sets the count of laptops, one per seat"
```

```yaml
slide: 9
layout: FULL_BLEED
primary_image:
  subject: "A lit workstation cart in the near corridor and four closed doors receding beyond it, the patient small on the exam table through the last vision panel"
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - left
  - bottom
  - right
accent: none
claims: [c90, c114, c115, c126]
type:
  kicker: "Close"
  hook: "4 doors before it reaches an exam room"
  dek: "DreAMS is not in clinical use. The university names four steps on the way there. A physician survey, connecting the tool to patient records, a way for physicians to review its suggestions during appointments and evaluating its effect on decisions and patient health over time."
job: "Feel: It is close, and it is not in the room yet. Know: DreAMS is not in clinical use. The university names four steps on the way there. A physician survey, connecting the tool to patient records, a way for physicians to review its suggestions during appointments and evaluating its effect on decisions and patient health over time."
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the corridor ceiling and the heads of four closed doors. Middle third, the lit cart screen at left and the four warm vision panels receding, with the type column on the right wall. Bottom third, the cart's lit base and casters casting a soft plum shadow on the corridor floor, with warm light from the door panels pooled along it.
  focal: "A lit workstation cart in the near corridor and four closed doors receding beyond it, the patient small on the exam table through the last vision panel"
art:
  technique: txthree
  why_this_technique: "Bodies at human scale carry the likeness and the count, which needs a camera, a ground and cast shadows."
  palette: people tone, apricot and periwinkle, plum shade, rust on the patient, bluebonnet only on a role model
  value_structure: LOOK V2 people tone, shadows lean plum and violet, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- "the subject is present and modelled with material and contact at 432 px: A lit workstation cart in the near corridor and four closed doors receding beyond it, the patient small on the exam table through the last vision panel"
- the type is seated with CH.seat where the picture left quiet, never on a plate
- the workstation cart owns at least a third of the frame height and the nearest door stands at least 150 px tall at 432px
- no legible text, logo or brand mark is drawn in the art
- "the count or length the art draws is read from window.FIG.steps_before_clinic in the slide code, with a check that throws on a mismatch"
depth:
  camera: medium
  eye: 1.5
  horizon: 600
  cues:
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
data_in_art:
  figure: steps_before_clinic
  drives: "count of closed doors between the cart and the exam room"
```
