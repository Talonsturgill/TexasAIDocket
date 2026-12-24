# Storyboard, December 23rd, 2026 (BESPOKE, LOOK V2, tone explainer)

Item: tx-2026-0429. Claims: out/2026-12-23/claims.json c1 to c15. Figures: out/2026-12-23/figures.json.
Chassis (spine): assets/js/deck/2026-12-23-bluestain-bespoke.js

## Synthesis
Base treatment: slide-under-the-lens (out/2026-12-23/treatments/slide-under-the-lens.json), explainer tone. The evidence is a size, so the deck is a zoom down a scale ladder (bench, slide, field, cell) and back up through the counts to the limit.
Grafted from the-count: frame 5 is the 25,761 annotated cells stacked as 25,761 sheets beside a whole person (kit ream_pile and person), and the close is a full slide box beside an empty one, the limit made physical, with no dog (the kit has no dog, and the people treatment named a new dog as its hardest risk).
Grafted from waiting-room: the second phone lying on the bench makes the count of 2 physical on the cover.
Why not waiting-room as base: it puts the cover on a dog the kit lacks and spends three frames on the wait, and the story's evidence is the cell.

## Tone
explainer. The last six decks were win, watch, wonder, explainer, watch, wonder. The reader should leave knowing what the tool measures and how far the test reaches.

## Accent
dusk_gold #E0956A. Meaning (copy word for word into every brief): an intermediate-to-large lymphocyte, the cell whose share the AI measures

## Continuity devices
CONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE
(MOTIF_EVOLUTION is the glass slide recurring as the deck's unit object. CAMERA_MOVE is the zoom down the scale ladder from bench to cell and back out to the cabinet and the bench.)
1. The glass microscope slide, 75 by 25 mm, recurs as the deck's unit object (frames 1, 2, 3, 6, 7, 9).
2. The stain palette: Romanowsky violet nuclei and rose cytoplasm wherever cells are drawn, gold only on the large cell.
3. A scale ladder: each frame names its distance from the cell, from 10 micrometres to the state of Texas and back.

### Palette

| token | hex | role |
|---|---|---|
| accent | #E0956A | dusk gold, only on the intermediate-to-large lymphocyte and the accent frames |
| stain_violet | #6B35A3 | Romanowsky violet nuclei |
| stain_rose | #E4AEC6 | rose cytoplasm wash |
| ground | #D9D4E6 | the chassis ground, violet-leaned |
| material | #F1EEF6 | the chassis bench material |
| sky_top | #123D8F | explainer studio cobalt |
| sky_mid | #2F8FE0 | explainer studio cerulean |
| shade | #2A1E78 | explainer shadows, violet and navy, never black |

## Beats
1. COVER. A phone clipped to a microscope eyepiece, its screen the brightest thing on the frame, showing violet cells with the large ones ringed gold. A second phone lies on the bench. Feel: curiosity. Know: Texas A&M vets trained an AI on smartphone photos taken through a microscope. Figure: smartphones (2 phones drawn). Claims c1, c12. Medium txthree studio.
2. THE SAMPLE. A glass slide pinched between thumb and finger at macro, its feathered violet smear catching an edge light. Feel: this is a real dog's sample. Know: the slides are lymph node aspirates from dogs. Figure: none. Claims c1, c11. Medium txthree macro.
3. WHAT THE AI SEES. One phone photo's field as a material relief: exactly cells_per_image cells domed on glass, each in a raised box, the intermediate-to-large cells ringed gold. Feel: I can see it. Know: the tool measures the share of small versus larger lymphocytes. Figure: cells_per_image. Claims c4, c10, c12. Medium txbench. HARDEST FRAME.
4. BY HAND. A pathologist at the microscope, head in frame, thumb on a chrome tally counter large in the foreground. Feel: slow, careful human work. Know: in uncertain cases a pathologist may count a few hundred cells by hand. Figure: none. Claims c5. Medium txthree interior.
5. THE TRAINING COUNT. 25,761 sheets in a ream pile, one sheet per annotated cell, taller than the whole person beside it. Feel: scale. Know: the team annotated 25,761 cells across 680 images. Figure: cells_annotated (height in code via ream_pile sheets). Claims c10. Medium txthree studio.
6. THE SAMPLES. Two slide folders in plan, one holding 11 slides (no lymphoma) and one 34 (lymphoma), one slide per lymph node aspirate. Feel: these were real patients. Know: images came from 11 aspirates without lymphoma and 34 with one type of lymphoma, taken with 2 smartphones. The number of dogs is not stated. Figure: aspirates_non_lymphoma, aspirates_lymphoma. Claims c11. Medium txbench.
7. RIGHT AT THE DOG, IMPERFECT AT THE CELL. Two engraved tracks on a stage micrometer slide filled to map50_pct and f1_pct, beside an aspirate marked correct. Feel: honest precision. Know: every test aspirate was called correctly, while single cells still slipped (mAP50 89.33 percent, F1 86.02 percent). Figure: map50_pct, f1_pct. Claims c2, c3, c13, c14. Medium txbench or txthree orthographic.
8. THE COUNTER-IMAGE. Texas as a low clay relief from assets/geo, Brazos County raised and lit, the study's slides all from one place. Feel: the honest limit. Know: PubMed lists the authors at Texas A&M in College Station, and Dr. Candice Chu, the corresponding author, says the study does not show the tool can diagnose every form of lymphoma. Figure: none. Claims c6, c9. Medium txbench map.
9. CLOSE. A full slide box holding aspirates_lymphoma slides, the study's one type of lymphoma, beside an open box whose slots are empty, waiting for other institutions and a broader range of diseases, the microscope behind with no phone on it. Feel: what comes next. Know: before clinical use it needs samples from multiple institutions and a broader range of diseases, plus prospective validation. Figure: aspirates_lymphoma. No total of 45 is drawn or printed anywhere: the abstract gives none. Claims c7, c15. Medium txthree interior.

## data_in_art
1 smartphones, 3 cells_per_image, 5 cells_annotated, 6 aspirates_non_lymphoma and aspirates_lymphoma, 7 map50_pct and f1_pct, 9 aspirates_lymphoma.

## SLIDE DOSSIERS

Bespoke: each artist composed its own picture and placed its type. Subjects are what the artists built (out/2026-12-23/work/notes-NN.md).

```yaml
slide: 1
layout: OBJECT_AND_CAPTION
primary_image:
  subject: A microscope with a smartphone clipped to its eyepiece, the lit screen showing violet cells with the large ones boxed in gold, and a second phone lying lit on a blue bench
  rect:
  - 54
  - 54
  - 1026
  - 1296
  bleeds:
  - right
  - bottom
accent: '#E0956A'
claims: [c1, c11, c12]
type:
  kicker: "College Station, December 23rd"
  hook: "Dog lymphoma, read from a phone photo."
  dek: "Texas A&M veterinary researchers trained an AI to help diagnose canine lymphoma. It learned from microscope photos taken with 2 smartphones."
job: Feel curiosity at a phone doing a lab's work. Know Texas A&M vets trained an AI on smartphone photos taken through a microscope.
numerals:
- value: '2'
  value_from: figures.smartphones
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the kicker and hook on the cobalt sweep at left. Middle third, the dek at left and the phone on the eyepiece at right. Bottom third, the second phone on the bench and the microscope stage with its contact shadow.
  focal: The lit phone screen on the eyepiece, violet cells with the large ones boxed in gold
art:
  technique: txthree
  why_this_technique: A real microscope with a phone clipped on makes the claim physical before it is read, so a spatial scene carries the cover.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: a microscope with a smartphone clipped to its eyepiece'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: wide
  eye: 1.3
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
data_in_art:
  figure: smartphones
  drives: count of smartphones modelled in the scene, one on the eyepiece and one on the bench
```

```yaml
slide: 2
layout: CLOSE_CROP
primary_image:
  subject: A finished violet-to-rose smear on a frosted-end glass slide on a cerulean lab pad, a gloved fingertip steadying the frost and a bead of aspirate under a needle tip
  rect:
  - 0
  - 0
  - 1080
  - 1242
  bleeds:
  - left
  - right
  - top
accent: none
claims: [c1, c11]
type:
  kicker: "The sample"
  hook: "Each smear came from a dog's lymph node."
  dek: "The slides hold aspirates from the peripheral lymph nodes of dogs. Cytologic interpretation confirmed each diagnosis."
job: Feel that this is a real dog's sample. Know the slides are lymph node aspirates from dogs.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the gloved fingertip and the frosted end of the slide. Middle third, the violet smear and the needle bead. Bottom third, the hook and dek seated low left on the cerulean pad, over the soft shadow the glove casts across the lit grid.
  focal: The violet-to-rose smear on the glass, lit along its feathered edge
art:
  technique: txthree
  why_this_technique: A macro of the glass and the gloved hand shows the sample as a held object, which a flat drawing can't do.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: a finished violet-to-rose smear on a frosted-end glass slide on a cerulean lab pad'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: macro
  eye: 0.16
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - LINEAR_PERSPECTIVE
```

```yaml
slide: 3
layout: CLOSE_CROP
primary_image:
  subject: One phone photo's field built in 3D at cell scale, violet lymphocytes among pale red cells on lilac glass, each lymphocyte in a raised box, gold on the larger cells
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - top
  - bottom
accent: '#E0956A'
claims: [c4, c9, c10, c12]
type:
  kicker: "What the AI sees"
  hook: "It sorts small cells from larger ones."
  dek: "The tool measures the share of small and intermediate-to-large lymphocytes. The annotated photos averaged 38 cells each. Gold marks the larger cells, drawn to illustrate."
job: Feel that the AI's view can be seen. Know the tool measures the share of small versus intermediate-to-large lymphocytes.
numerals:
- value: '38'
  value_from: figures.cells_per_image
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, domed cells and the Small lymphocyte pill on lilac glass. Middle third, the gold-railed boxes and the Intermediate-to-large pill, every box casting a shadow. Bottom third, the hook and dek on a violet wash over the field's out of focus foreground cells.
  focal: The gold-railed boxes on the intermediate-to-large lymphocytes
art:
  technique: txthree
  why_this_technique: Cells built in depth at cell scale, each in a raised box, show what the detector marks as objects with height and shadow.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: one phone photo''s field built in 3d at cell scale'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: macro
  eye: 0.0001
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
data_in_art:
  figure: cells_per_image
  drives: instance count of boxed lymphocytes in the field, checked in code
```

```yaml
slide: 4
layout: FIGURE_SCALE
primary_image:
  subject: A pathologist on a lab stool at the microscope, turned three quarters away, a chrome tally counter on the bench edge in front
  rect:
  - 54
  - 162
  - 1026
  - 1188
  bleeds:
  - right
  - bottom
accent: '#E0956A'
claims: [c5]
type:
  kicker: "By hand"
  hook: "A pathologist counts a few hundred."
  dek: "In uncertain cases a pathologist may count a few hundred cells by hand and work out the proportions. The university says an AI system could read images holding thousands of cells."
job: Feel slow, careful human work. Know a pathologist in an uncertain case may count a few hundred cells by hand.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the kicker and the monitor of cells. Middle third, the hook and dek at left and the microscope at right. Bottom third, the hand and white sleeve in the foreground on the chrome tally counter, the pen lit on the bench with its contact shadow.
  focal: The pathologist's hand on the chrome tally counter
art:
  technique: txthree
  why_this_technique: An interior at the bench puts a person's hand on the count, so the scale of hand work reads as labour.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: a pathologist on a lab stool at the microscope'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: interior
  eye: 1.13
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - LINEAR_PERSPECTIVE
```

```yaml
slide: 5
layout: FIGURE_SCALE
primary_image:
  subject: A kraft ream tower of annotated-cell sheets on the studio sweep, far taller than the scientist standing at its foot, a glass slide on top and a phone at the base
  rect:
  - 54
  - 162
  - 918
  - 1080
  bleeds: []
accent: none
claims: [c10]
type:
  kicker: "The annotated count"
  hook: "The team annotated 25,761 cells."
  dek: "They sat across 680 images. One sheet in this stack stands for one annotated cell."
job: Feel scale. Know the team annotated the cells across the study's images.
numerals:
- value: 25,761
  value_from: figures.cells_annotated
- value: '680'
  value_from: figures.images
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the hook and dek at right on the peach sky. Middle third, the ream tower rising past the scientist. Bottom third, the scientist's feet and the phone at the tower's base, each with a contact shadow on the lit studio floor.
  focal: The ream tower, one sheet per annotated cell, beside the standing scientist
art:
  technique: txthree
  why_this_technique: A pile measured sheet by sheet against a standing person turns the count into a height a reader can compare.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: a kraft ream tower of annotated-cell sheets on the studio sweep'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: low
  eye: 1.05
  cues:
  - CAST_SHADOW
  - RELATIVE_SIZE
  - HEIGHT_IN_FIELD
data_in_art:
  figure: cells_annotated
  drives: sheet count of the ream tower, one sheet per annotated cell, checked in code
```

```yaml
slide: 6
layout: DIAGRAM
primary_image:
  subject: Two kraft slide folders on a cobalt bench, 11 and 34 glass slides at one pitch from one start line, so the counts read as two lengths
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - top
  - bottom
accent: none
claims: [c11]
type:
  kicker: "The study set"
  hook: "11 samples without lymphoma. 34 with it."
  dek: "Each was a lymph node aspirate from a dog. Every lymphoma sample was the same type, intermediate-to-large B-cell lymphoma."
job: Feel that these were real patients. Know the images came from aspirates without lymphoma and aspirates with one type of lymphoma.
numerals:
- value: '11'
  value_from: figures.aspirates_non_lymphoma
- value: '34'
  value_from: figures.aspirates_lymphoma
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the kicker, hook and dek at left on the cobalt bench. Middle third, the Lymphoma pill and the long rack of slides. Bottom third, the short rack with its No lymphoma pill and the tray edge in the foreground, casting shadow on the grained cobalt bench.
  focal: The two slide racks at one pitch, read as two lengths
art:
  technique: txthree
  why_this_technique: Slides set at one pitch from one start line make the two counts readable as lengths, which a relief of real glass carries.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: two kraft slide folders on a cobalt bench'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: axonometric
  eye: 0.6
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - LINEAR_PERSPECTIVE
data_in_art:
  figure: aspirates_lymphoma
  drives: slide count in the long folder, with aspirates_non_lymphoma setting the short folder
```

```yaml
slide: 7
layout: DIAGRAM
primary_image:
  subject: A long-lens macro of a violet microscope stage, the aspirate slide ticked behind, a stage micrometer in front with two railed tracks of 100 marks filled by cyan rods
  rect:
  - 0
  - 0
  - 1080
  - 1296
  bleeds:
  - left
  - right
  - top
accent: '#E0956A'
claims: [c2, c3, c13, c14, c11]
type:
  kicker: "The score"
  hook: "Every sample right. Some cells wrong."
  dek: "The system called lymphoma or non-lymphoma correctly in all samples of its independent test set. At the cell level it scored 89.33 and 86.02 percent on two detection measures. The abstract gives no size for the test set."
job: Feel honest precision. Know every test aspirate was called correctly while single cells still slipped.
numerals:
- value: '89.33'
  value_from: figures.map50_pct
- value: '86.02'
  value_from: figures.f1_pct
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the kicker, hook and dek on the violet field. Middle third, the aspirate slide under the lens with its tick. Bottom third, the stage micrometer with the two filled tracks in the foreground, lit along its rails over a violet shadow.
  focal: The two railed tracks on the stage micrometer, filled by cyan rods
art:
  technique: txthree
  why_this_technique: Tracks engraved on a real stage micrometer let the two cell-level scores read as filled lengths on lab glass.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: a long-lens macro of a violet microscope stage'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: macro
  eye: 0.3
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
data_in_art:
  figure: map50_pct
  drives: filled length of the first micrometer track, with f1_pct setting the second
```

```yaml
slide: 8
layout: OBJECT_AND_CAPTION
primary_image:
  subject: A bank of violet enamel pathology slide cabinets, every drawer shut but one, pulled open on a tray of slides that all carry the same violet and rose smear
  rect:
  - 0
  - 0
  - 1080
  - 1350
  bleeds:
  - left
  - right
  - top
  - bottom
accent: none
claims: [c6, c9]
type:
  kicker: "The limit"
  hook: "Not every form of lymphoma."
  dek: "Dr. Candice Chu of the Department of Veterinary Pathobiology says the study doesn't show the system can diagnose every form. PubMed lists the authors at Texas A&M in College Station, with one coauthor at the University of Pennsylvania."
job: Feel the honest limit. Know the study covers one type of lymphoma from one place, and Dr. Chu says it doesn't show every form.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the kicker and hook at right over the cabinet bank. Middle third, the dek at right and the receding drawers at left. Bottom third, the one open drawer in the foreground and its tray of identical smears, lit against the depth of the shut drawers.
  focal: The one open drawer, its tray of slides all carrying the same smear
art:
  technique: txthree
  why_this_technique: A bank of shut cabinets with one drawer open shows how narrow the sample is as a physical archive.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: a bank of violet enamel pathology slide cabinets'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: high
  eye: 1.9
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - LINEAR_PERSPECTIVE
```

```yaml
slide: 9
layout: OBJECT_AND_CAPTION
primary_image:
  subject: A lab bench at last light, a cobalt slide box standing full beside an open milky box whose slots are bare, an idle microscope behind with no phone on it
  rect:
  - 0
  - 0
  - 1080
  - 1296
  bleeds:
  - left
  - right
  - top
accent: none
claims: [c7, c15]
type:
  kicker: "What comes next"
  hook: "Next, samples from other institutions."
  dek: "Before clinical use it would need testing on samples from multiple institutions and a broader range of diseases. The authors also want prospective validation built into the clinical workflow, including outside sites. The full record is at texasaidocket.com."
job: Feel what comes next. Know clinical use would need samples from more institutions and a broader range of diseases.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  bands: Top third, the kicker, hook and dek at left with the idle microscope at right. Middle third, the dek's end and the lit bench. Bottom third, the full cobalt slide box in the foreground beside the open milky box, both lit by the magenta bench light with soft contact shadows.
  focal: The open milky slide box with its bare slots, beside the full one
art:
  technique: txthree
  why_this_technique: Two real boxes on a bench, one full and one empty, make the missing samples a visible absence.
  palette: explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte
  value_structure: LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.
verbatim: []
acceptance:
- 'the subject is present and modelled with material and contact at 432 px: a lab bench at last light'
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: interior
  eye: 1.2
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
data_in_art:
  figure: aspirates_lymphoma
  drives: count of slides standing in the full box, checked in code
```
