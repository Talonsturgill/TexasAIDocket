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
numerals:
- value: '2'
  value_from: figures.smartphones
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
  dek: "The tool measures the share of small and intermediate-to-large lymphocytes. The training photos averaged 38 annotated cells each. Gold marks the larger cells, drawn to illustrate."
numerals:
- value: '38'
  value_from: figures.cells_per_image
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
  kicker: "The training count"
  hook: "The team annotated 25,761 cells."
  dek: "They sat across 680 images. One sheet in this stack stands for one annotated cell."
numerals:
- value: 25,761
  value_from: figures.cells_annotated
- value: '680'
  value_from: figures.images
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
numerals:
- value: '11'
  value_from: figures.aspirates_non_lymphoma
- value: '34'
  value_from: figures.aspirates_lymphoma
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
numerals:
- value: '89.33'
  value_from: figures.map50_pct
- value: '86.02'
  value_from: figures.f1_pct
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
art:
  technique: txthree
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
