# Carousel, December 8th, 2026: a robot that keeps five minutes

## The story, and what the fact check did to it

RoboTTT is a robot model from NVIDIA, Stanford and UT Austin (c5), co-advised by UT Austin's Yuke Zhu (c4), and one of six Best Paper finalists (c7) and one of just 21 orals (c6) at the Conference on Robot Learning, which came to Austin for the first time in 2026 (c1) and drew nearly 5,000 attendees (c2) from a record 2,094 papers submitted and 687 accepted (c3). It scales a robot policy's visuomotor context to 8K timesteps (c9), about five minutes at 30 Hz control by the paper's account (c16), three orders of magnitude beyond state of the art policies (c11), without growing inference latency (c10), by updating some parameters by gradient descent while it runs (c15). On the authors' tasks it improved overall performance by 87% over a single step baseline (c12), beat the same model pretrained with 1K timesteps by 62% (c13) and fully completed a five minute, ten stage assembly no baseline ever finished (c14, c19). It copied a circuit from one human video in 6 of 10 trials (c22, c23) and held 83% of trials under shoves against 53% for the best short context baseline (c24). It ran on a bimanual tabletop robot with four cameras (c17) from one workstation at 30 Hz (c18), trained on 8, 6 and 5 hours of robot recordings (c21), and its authors say longer context costs more to train (c26) and it doesn't handle every failure mode in deployment (c27).

The fact check refused: the award as won (finalist only), any baseline result for one shot imitation, the project page's task durations, the conference dates, any Texas deployment, and any independent confirmation of the results. The deck says finalist, never winner, and frames every result as the authors' own.

Docket item tx-2026-0417, Travis County, admitted today.

## Why this story

A robot learning result with a Texas hand in it, at a conference Austin hosted for the first time, explained by a single picture a reader can hold: how much a robot remembers. `dedupe_check` exited 0 against 26 decks, and `story_guard` cleared it against 339 posts of the week. Refused today: Harmattan AI's DUNE Austin factory (admitted to the record as tx-2026-0418, but a single corporate release with three figures and no picture of what is built), UT's two Defense MURI awards (funding, no result), Terafab's Grimes County site (journalism only, and the item is already tx-2026-0071), the FAA SMART tool at DFW (journalism dated before the window), the Dallas Fed's AI head count line (context, not a decision), and Pflugerville's SAFE technology policy (already tx-2026-0235). research-and-science is 10 of the last 26 decks, which the treatment answers with a bright working bench rather than a lab portrait. view_loop confidence none.

## Why this treatment, and what was grafted

Base: THE BENCH. The work itself is the evidence, and the Gear Bot toy grows on the bench across the deck (stage 3 on the cover, 5 on the eyes, ten states on the job, finished at the close). Grafted from THE MEASURE: the memory tape as the deck's measured carrier, one grey cell for a single step policy (2), eight lime folds of 1K for RoboTTT (3), the same lime tape feeding the grippers wherever the robot works, and the steel rule for 83 against 53 (7). Grafted from THE CITY: the conference's cut as paper piles of exact sheet counts (8), and the tone (all three directors argued for win independently). Declined: an Austin plaza crowd and an aerial of the city (no claim places the robot in Austin, and the deck must not imply it), a pin field for fast weights (the drawing would assert a mechanism the quote doesn't), a pegboard grid for 83 and 53 (the rule says it in one line).

## The spine

`assets/js/deck/2026-12-08-longmemory-bespoke.js`. LOOK V2, tone WIN (`TXT.V2_WORLD.win`, v2win), bespoke. Butter key, teal fill, clear blue sky, teal shade never black.

THE ACCENT is lime #A3E635, the win tone's own, and means ONE thing: RoboTTT's own remembered history. It is the memory tape and nothing else: never a bar, a toy part, a sheet, a person, a camera or the type.

THE MATERIAL CODE: satin cream clearcoat arm links with graphite joint caps, bead blasted aluminium extrusion and plate, a slate blue work mat, glossy toy plastics in butter, sky blue, coral and teal, grey film stock, maple, paper.

CONTINUITY: MOTIF_EVOLUTION, VALUE_ARC
1. MOTIF_EVOLUTION of the Gear Bot: stage 3 (1), stage 5 (4), stages 1 to 10 (5), knocked askew (7), finished (9).
2. VALUE_ARC with the memory as its carrier, from the bright butter bench (1) through the cool teal plan (3, 6) to the amber end of the day (9): one grey cell (2), eight lime folds of 1K beside one grey 1K run (3), the lime tape feeding the grippers (1, 4, 5, 7) and at rest on its reel (9).

### Palette

| token | hex | role |
|---|---|---|
| accent | #A3E635 | lime, RoboTTT's own remembered history, only |
| paint | #E9E6DF | arm links |
| alu | #B9C0C8 | extrusion and plate |
| mat | #3B4A66 | the work mat |
| film | #B9C2BD | grey film stock, a memory that is not RoboTTT's |

## THE NINE BEATS

1. THE BENCH AT WORK. Stop. A robot co-advised at UT Austin keeps its last five minutes of seeing and doing, about 8K timesteps, and it is working at a bench right now. c9 c16 c17 c4 c5. Figure: context_steps, the lime reel's outer radius, computed from FIG.context_steps cells wound at the tape's pitch and thickness; FIG.arms arms and FIG.cameras camera bodies counted in code.
2. ONE MOMENT. Most robot policies act on one step of context, or a short history. Feel how thin that is. c12 c11. Figure: single_step, exactly FIG.single_step grey cell held in the gripper, with FIG.cameras panes on it.
3. THE LENGTH. 8K timesteps, which the paper puts at about five minutes at 30 Hz, laid out where it can be counted against 1K and against one. c9 c16 c13 c11. Figure: context_steps, eight lime runs of FIG.short_context_steps cells each, built from FIG.context_steps and checked equal to it; one grey run of FIG.short_context_steps; FIG.single_step grey cell.
4. THE EYES. Four cameras feed it, top, bottom and each wrist, and one workstation runs it at 30 Hz. c17 c18. Figure: cameras, exactly FIG.cameras camera bodies at top, bottom, left wrist and right wrist, counted in code.
5. THE JOB. Gear Bot is ten stages over five minutes. RoboTTT fully completed it, and no baseline ever did. c14 c19. Figure: stages, exactly FIG.stages gear_bot states, stage k built to k, read in code with a check that throws.
6. ONE VIDEO. Shown one video of a person, it built the circuit in 6 of 10 trials, every run with the same two word instruction. c22 c23. Figure: imitation_trials, FIG.imitation_trials boards, FIG.imitation_success of them seated, read in code.
7. THE SHOVE. Pushed and disturbed, it succeeded in 83% of trials against 53% for the best short memory baseline. c24. Figure: perturb_robottt_pct, two bars on a 100 unit steel rule filled to FIG.perturb_robottt_pct and FIG.perturb_baseline_pct, one hue at one intensity, a bar and never a dial.
8. AUSTIN. The conference came to Austin for the first time. From a record 2,094 papers, 687 were accepted, 21 picked for orals and six named Best Paper finalists, RoboTTT among them. c1 c2 c3 c6 c7. Figure: submitted, kit ream_pile { sheets } at exactly FIG.submitted, FIG.accepted, FIG.orals and FIG.finalists sheets, read in code.
9. THE END OF THE DAY. It trained on 8, 6 and 5 hours of robot recordings, longer memory costs more to train, and the authors say it doesn't handle every failure. These are lab results on toy assemblies. c21 c26 c27. Figure: data_hours, three tape_reel models whose wound area is proportional to FIG.data_hours, radius computed in code, with no task label on any.

## CRAFT PLAN

VALUE CUT: frame 9. The deck turns from bright butter daylight to the warm late window of the end of the day, the lab going amber and teal.

| slide | shot | largest object, and how it is modelled |
|---|---|---|
| 01 | MEDIUM | the bimanual_cell, satin cream clearcoat arm links with graphite joint caps on a bead blasted aluminium frame and a slate mat, lit by a butter window key with a teal fill, contact shadows under every base and foot, fingerprints and a scuff on the mat |
| 02 | MACRO | a two finger parallel jaw's rubber pads and aluminium fingers, a grey film cell between them, a big soft studio key with a teal rim, the cell's shadow on the pad |
| 03 | AERIAL | the lime tape folded flat, satin lime film with debossed cells and punched sprocket rows on teal felt, the chassis key raking the folds so every bend casts |
| 04 | CLOSE | the right wrist depth_camera and gripper, graphite body with two glass lenses, a window key catching the glass, the gear_bot in the jaws with contact where the fingers grip |
| 05 | WIDE | the ten gear_bot states, glossy butter, sky blue, coral and teal toy plastic with rubber tyres on small maple trays, a clear high key so gear teeth catch speculars, a contact shadow under every tray |
| 06 | AERIAL | the ten snap_boards, cream moulded baseboards with aluminium studs and coloured modules, the chassis key in plan so seated modules cast short shadows and loose ones scatter |
| 07 | MEDIUM | the arm's wrist under a person's hand, cream clearcoat link and graphite joint against a shirt cuff and shaded skin, a warm studio key, the steel rule's machined inlays catching the rim |
| 08 | CLOSE | the ream_piles, wrapped and loose letter paper with sheet edges, a raking butter key down the edges, contact under every pile on the sweep |
| 09 | MEDIUM | the parked bimanual_cell and the three tape_reels, cream links, clear polycarbonate flanges and dark wound tape, a low amber window key, long teal shadows and dust on the bench |

Showstopper frame: 01, its depth from the near arm occluding the far one, the window haze behind the cell, and contact and cast shadow under every base. Hardest frame: 05.
Tonal arc: the butter lab at morning (1), the bright macro sweep (2), the teal and lime plan (3), the window lit wrist (4), the long bench in clear light (5), the cool plan grid (6), the warm studio push (7), the butter paper studio (8), the amber end of the day (9).

## SLIDE DOSSIERS

Bespoke: the artist composed each picture and placed its type; rects are planned and updated from each frame as built.

```yaml
slide: 1
layout: FULL_BLEED
primary_image:
  subject: "the two armed tabletop robot mid job on a stage 3 Gear Bot, its lime memory tape winding off a reel and under both grippers"
  rect: [0, 380, 1080, 970]
  bleeds: [left, right, bottom]
accent: '#A3E635'
claims: [c9, c16, c17, c4, c5]
type:
  kicker: "About five minutes of memory"
  hook: "A robot model from NVIDIA, Stanford and UT Austin remembers about five minutes"
  dek: "RoboTTT carries 8K timesteps of what its cameras saw and its arms did. The paper puts that at about five minutes at 30 Hz."
job: "THE BENCH AT WORK. Stop. A robot co-advised at UT Austin keeps its last five minutes of seeing and doing, about 8K timesteps, and it is working at a bench right now."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, LINEAR_PERSPECTIVE, AERIAL]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, the two armed tabletop robot mid job on a stage 3 Gear Bot, its lime memory tape winding off a reel and under both grippers. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "the two armed tabletop robot mid job on a stage 3 Gear Bot"
art:
  technique: "txthree, TXT.interior({ w: 7, d: 6, h: 3.2, window: 'left' }) lit by the v2win sky, CH bimanual_cell, gear_bot { stage: 3 }, memory_tape { layout: 'reel', frames: FIG.context_steps, mat: CH.accentMat(K) }, TXT.contact, TXT.weather"
  why_this_technique: "THE BENCH AT WORK. Stop. A robot co-advised at UT Austin keeps its last five minutes of seeing and doing, about 8K timesteps, and it is working at a bench right now."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the bimanual_cell owns at least half the frame area at 432 px"
- "exactly FIG.arms arms and FIG.cameras camera bodies are built, counted in code with a check that throws"
- "the lime reel's radius is computed from FIG.context_steps, never typed"
- "the arm pair, reel and toy together own at least half the frame at 432 px"
- "lime appears only on the memory tape"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: context_steps
  drives: "radius of the lime reel computed from FIG.context_steps; arm count FIG.arms; camera count FIG.cameras"
```

```yaml
slide: 2
layout: CLOSE_CROP
primary_image:
  subject: "two rubber gripper pads pinching one grey tape frame cut free, its four panes the four cameras' blurred views"
  rect: [120, 300, 960, 1050]
  bleeds: [left, bottom]
accent: none
claims: [c12, c11, c9]
type:
  kicker: "One moment"
  hook: "Its baseline acts on one moment. RoboTTT keeps 8K timesteps"
  dek: "The authors call 8K three orders of magnitude beyond current robot policies. Against the same model with a single step of context they report 87% better overall performance."
job: "ONE MOMENT. Most robot policies act on one step of context, or a short history. Feel how thin that is."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, two rubber gripper pads pinching one grey tape frame cut free, its four panes the four cameras' blurred views. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "two rubber gripper pads pinching one grey tape frame cut free"
art:
  technique: "txthree, TXT.studio(R, { tone: 'win' }) macro, a two finger parallel jaw built in the frame (machined fingers, ribbed rubber pads, carriages on a rail) biting one grey film cell built in the frame with four panes and cut sprocket stubs"
  why_this_technique: "ONE MOMENT. Most robot policies act on one step of context, or a short history. Feel how thin that is."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the desk_arm gripper's rubber pads and aluminium fingers owns at least half the frame area at 432 px"
- "exactly FIG.single_step tape cell is drawn, grey, never lime"
- "the cell shows FIG.cameras panes"
- "the pads and the cell own at least half the frame at 432 px"
- "no lime anywhere on this frame"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: single_step
  drives: "cell count of the grey tape in the gripper (FIG.single_step); pane count FIG.cameras"
```

```yaml
slide: 3
layout: FIGURE_SCALE
primary_image:
  subject: "the whole lime 8K tape laid flat in eight switchback runs of 1K, a grey 1K run beside it and one grey cell at the start"
  rect: [0, 200, 1080, 1150]
  bleeds: [right, bottom]
accent: '#A3E635'
claims: [c9, c16, c13, c11]
type:
  kicker: "The length"
  hook: "8K timesteps against 1K and against one"
  dek: "Each lime cell is one timestep the robot keeps. Trained with 8K, the authors report it beat the same model pretrained with 1K by 62%."
job: "THE LENGTH. 8K timesteps, which the paper puts at about five minutes at 30 Hz, laid out where it can be counted against 1K and against one."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, the whole lime 8K tape laid flat in eight switchback runs of 1K, a grey 1K run beside it and one grey cell at the start. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "the whole lime 8K tape laid flat in eight switchback runs of 1K"
art:
  technique: "txthree, TXT.studio(R, { tone: 'win' }) with a perspective camera, one continuous lime tape path built in the frame (eight straights and seven bent loops of domed cells, cut by cell index so each run holds FIG.short_context_steps), a grey run and one grey cell on a brushed aluminium plinth, on a rubber runway mat"
  why_this_technique: "THE LENGTH. 8K timesteps, which the paper puts at about five minutes at 30 Hz, laid out where it can be counted against 1K and against one."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the lime memory_tape folded flat owns at least half the frame area at 432 px"
- "the lime runs total exactly FIG.context_steps cells and each run holds FIG.short_context_steps, checked in code"
- "the grey run holds FIG.short_context_steps cells and the lone grey cell is visible as a separate object"
- "no minute or second ticks are drawn on any tape"
- "real height and cast shadows on the tape, at least two materials"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: context_steps
  drives: "run count FIG.context_steps / FIG.short_context_steps, cell count per run FIG.short_context_steps, the grey run's length at the same pitch"
```

```yaml
slide: 4
layout: OBJECT_AND_CAPTION
primary_image:
  subject: "the right wrist and its depth camera close to the lens, the gripper holding a stage 5 Gear Bot, the other three cameras placed where the paper puts them"
  rect: [300, 260, 1080, 1100]
  bleeds: [right, bottom]
accent: '#A3E635'
claims: [c17, c18]
type:
  kicker: "The eyes"
  hook: "Four cameras feed it, and one workstation runs it"
  dek: "A top camera, a bottom camera and one on each wrist watch a two armed tabletop robot. A single workstation with an NVIDIA RTX 5090 GPU controls it at 30 Hz."
job: "THE EYES. Four cameras feed it, top, bottom and each wrist, and one workstation runs it at 30 Hz."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, TEXTURE_GRADIENT, LINEAR_PERSPECTIVE]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, the right wrist and its depth camera close to the lens, the gripper holding a stage 5 Gear Bot, the other three cameras placed where the paper puts them. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "the right wrist and its depth camera close to the lens"
art:
  technique: "txthree, TXT.interior lab with a window key, bimanual_cell with its depth_cameras, gear_bot { stage: 5 }, kit monitor (screen off) and desk behind, the lime tape running off the wrist camera"
  why_this_technique: "THE EYES. Four cameras feed it, top, bottom and each wrist, and one workstation runs it at 30 Hz."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the right wrist depth_camera and gripper owns at least half the frame area at 432 px"
- "exactly FIG.cameras camera bodies are built and at least three read in frame"
- "the wrist camera and gripper own at least half the frame at 432 px"
- "the monitor shows no legible text"
- "lime only on the tape"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: cameras
  drives: "camera count FIG.cameras, each body placed at top, bottom and both wrists"
```

```yaml
slide: 5
layout: SPLIT_HORIZON
primary_image:
  subject: "ten Gear Bot states in a row on a long maple bench, stage 1 a bare plate to stage 10 finished, the lime tape spanning the whole row"
  rect: [0, 420, 1080, 1000]
  bleeds: [left, right]
accent: '#A3E635'
claims: [c14, c19]
type:
  kicker: "The job"
  hook: "Ten stages, five minutes, and no baseline ever finished"
  dek: "RoboTTT fully completed the Gear Bot assembly, the longest task in the paper. The stages are drawn evenly and say nothing about how long each one took."
job: "THE JOB. Gear Bot is ten stages over five minutes. RoboTTT fully completed it, and no baseline ever did."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, ten Gear Bot states in a row on a long maple bench, stage 1 a bare plate to stage 10 finished, the lime tape spanning the whole row. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "ten Gear Bot states in a row on a long maple bench"
art:
  technique: "txthree, OrthographicCamera oblique (or a long lens) in a lab interior or studio sweep, gear_bot { stage: k } for k = 1..FIG.stages, memory_tape { layout: 'run' } in lime under the row"
  why_this_technique: "THE JOB. Gear Bot is ten stages over five minutes. RoboTTT fully completed it, and no baseline ever did."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the ten gear_bot states owns at least half the frame area at 432 px"
- "exactly FIG.stages toy states, each one part further built than the last, counted in code"
- "the tenth state is visibly complete and the first is a bare plate"
- "the states read as ten distinct steps at 432 px, never ten similar lumps"
- "the states are evenly spaced and the dek implies no timing per stage"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: stages
  drives: "state count FIG.stages, part count of state k equal to k"
```

```yaml
slide: 6
layout: GRID
primary_image:
  subject: "ten toy snap circuit boards in a two by five grid, six with every module seated and the lamp lit, four with modules lying loose, under one grey film strip standing for the one human video"
  rect: [0, 180, 1080, 1180]
  bleeds: [bottom]
accent: none
claims: [c22, c29, c23]
type:
  kicker: "One video"
  hook: "Shown a person once, it built the circuit in 6 of 10 trials"
  dek: "Every Circuit run used the same two word instruction, assemble circuit. The target came from a single human video."
job: "ONE VIDEO. Shown one video of a person, it built the circuit in 6 of 10 trials, every run with the same two word instruction."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, ten toy snap circuit boards in a two by five grid, six with every module seated and the lamp lit, four with modules lying loose, under one grey film strip standing for the one human video. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "ten toy snap circuit boards in a two by five grid"
art:
  technique: "txthree, TXT.studio(R, { tone: 'win' }) covered by a full bleed cutting mat, raked camera, the chassis snap_board model ten times, and a grey film strip built in the frame for the one human video"
  why_this_technique: "ONE VIDEO. Shown one video of a person, it built the circuit in 6 of 10 trials, every run with the same two word instruction."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the ten snap_boards owns at least half the frame area at 432 px"
- "exactly FIG.imitation_trials boards and FIG.imitation_success seated, counted in code"
- "the four unseated boards show their modules loose beside them"
- "no baseline result is drawn"
- "no lime on this frame"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: imitation_trials
  drives: "board count FIG.imitation_trials, seated board count FIG.imitation_success"
```

```yaml
slide: 7
layout: CLOSE_CROP
primary_image:
  subject: "a person's forearm and hand pushing the robot's wrist sideways mid task, the toy knocked askew, the lime tape still feeding, and a steel rule on the bench edge with two bars filled to 83 and 53 of 100"
  rect: [0, 300, 1080, 1200]
  bleeds: [right, bottom]
accent: '#A3E635'
claims: [c24]
type:
  kicker: "The shove"
  hook: "Pushed mid task, it succeeded in 83% of trials"
  dek: "The best baseline with a short memory succeeded in 53%. Both bars are drawn on one rule in one colour."
job: "THE SHOVE. Pushed and disturbed, it succeeded in 83% of trials against 53% for the best short memory baseline."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, HEIGHT_IN_FIELD]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, a person's forearm and hand pushing the robot's wrist sideways mid task, the toy knocked askew, the lime tape still feeding, and a steel rule on the bench edge with two bars filled to 83 and 53 of 100. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "a person's forearm and hand pushing the robot's wrist sideways mid task"
art:
  technique: "txthree in TXT.studio or a lab interior, kit person cropped at the forearm with no face, bimanual_cell arm, gear_bot askew, memory_tape run in lime, a machined steel rule with two inlaid fills"
  why_this_technique: "THE SHOVE. Pushed and disturbed, it succeeded in 83% of trials against 53% for the best short memory baseline."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the arm's wrist under a person's hand owns at least half the frame area at 432 px"
- "the two bars are drawn to FIG.perturb_robottt_pct and FIG.perturb_baseline_pct of a 100 unit rule, read in code"
- "no face is visible"
- "the fills are one hue at one intensity with no red ramp"
- "lime only on the tape, never on a bar"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: perturb_robottt_pct
  drives: "bar length FIG.perturb_robottt_pct and FIG.perturb_baseline_pct on a rule of one length"
```

```yaml
slide: 8
layout: DOCUMENT
primary_image:
  subject: "four paper piles stepping down on a win studio sweep, 2,094 sheets, 687, 21 and 6, the six sheets nearest the lens"
  rect: [60, 380, 1080, 1200]
  bleeds: [right, bottom]
accent: none
claims: [c1, c3, c6, c7]
type:
  kicker: "Austin"
  hook: "One of six Best Paper finalists from a record 2,094 papers"
  dek: "The Conference on Robot Learning came to Austin for the first time. It accepted 687 papers and picked 21 for orals, RoboTTT among them. Each pile holds one sheet per paper, drawn to illustrate."
job: "AUSTIN. The conference came to Austin for the first time. From a record 2,094 papers, 687 were accepted, 21 picked for orals and six named Best Paper finalists, RoboTTT among them."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, LINEAR_PERSPECTIVE]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, four paper piles stepping down on a win studio sweep, 2,094 sheets, 687, 21 and 6, the six sheets nearest the lens. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "four paper piles stepping down on a win studio sweep"
art:
  technique: "txthree, TXT.studio(R, { tone: 'win' }) low camera at pile height, kit ream_pile and wrapped_ream, a pencil for scale"
  why_this_technique: "AUSTIN. The conference came to Austin for the first time. From a record 2,094 papers, 687 were accepted, 21 picked for orals and six named Best Paper finalists, RoboTTT among them."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the ream_piles owns at least half the frame area at 432 px"
- "four piles of exactly FIG.submitted, FIG.accepted, FIG.orals and FIG.finalists sheets, read in code with a check that throws"
- "the piles own at least half the frame at 432 px"
- "nothing says or draws a winner"
- "no lime on this frame"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: submitted
  drives: "sheet count of each pile, FIG.submitted, FIG.accepted, FIG.orals and FIG.finalists"
```

```yaml
slide: 9
layout: FULL_BLEED
primary_image:
  subject: "the arm pair parked and folded beside the finished Gear Bot, three recording reels whose wound area follows 8, 6 and 5 hours, the lime reel at rest, late window light"
  rect: [0, 360, 1080, 1150]
  bleeds: [left, right, bottom]
accent: '#A3E635'
claims: [c21, c26, c27]
type:
  kicker: "Still a lab result"
  hook: "Trained on 8, 6 and 5 hours of robot recordings, with stated limits"
  dek: "The authors say longer context costs more to train and that RoboTTT doesn't handle every failure mode in deployment. These are their own lab results on toy assemblies."
job: "THE END OF THE DAY. It trained on 8, 6 and 5 hours of robot recordings, longer memory costs more to train, and the authors say it doesn't handle every failure. These are lab results on toy assemblies."
numerals: []
depth:
  eye: 1.2
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, LINEAR_PERSPECTIVE]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the quiet the artist leaves for the headline and dek. Middle third, the arm pair parked and folded beside the finished Gear Bot, three recording reels whose wound area follows 8, 6 and 5 hours, the lime reel at rest, late window light. Bottom third, the subject's contact with its ground, its cast shadow and the site line."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "the arm pair parked and folded beside the finished Gear Bot"
art:
  technique: "txthree, TXT.interior lab at late light, bimanual_cell parked, gear_bot { stage: 10 }, tape_reel { hours } x3, memory_tape reel in lime at rest"
  why_this_technique: "THE END OF THE DAY. It trained on 8, 6 and 5 hours of robot recordings, longer memory costs more to train, and the authors say it doesn't handle every failure. These are lab results on toy assemblies."
  palette: win tone butter key, teal fill, clear blue sky, teal shade never black, lime for RoboTTT's own remembered history only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the parked bimanual_cell and the three tape_reels owns at least half the frame area at 432 px"
- "three reels sized from FIG.data_hours, radius computed in code"
- "no reel carries a task name"
- "the finished toy and parked arms read at 432 px"
- "lime only on the memory reel"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: data_hours
  drives: "reel radius from tape area proportional to FIG.data_hours"
```

