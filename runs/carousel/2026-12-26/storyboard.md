# Storyboard, December 26th, 2026 (BESPOKE, LOOK V2, tone wonder)

Item: tx-2026-0246. Claims: out/2026-12-26/claims.json. Figures: out/2026-12-26/figures.json.
Chassis (spine): assets/js/deck/2026-12-26-pourline-bespoke.js

## Synthesis
Base treatment: contract (out/2026-12-26/treatments/contract.json), hollow for presented and solid for required. Grafted from taxbill and coast: the 26 pilings into the surf, and the mailbox statement with a pencilled city line. New in the room: the test cylinders for the floor, the page lying in the empty form, and the close, where the next piling hangs from the hook.
Declined: the numerals built in sand (a SAND number is a type trick), the tide staff (a flood reading), the foam campus model (it draws the project).

## Tone
wonder. Golden hour on the Gulf. No verdict on the deal. The words are presented and required, never signed, because the record shows approval and does not show execution.

## Accent
pile_cap_yellow #FFCC00. Meaning (copy word for word into every brief): an amount the approved agreements require of SpaceX

## Continuity devices
CONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE
(MOTIF_EVOLUTION is concrete and its form: the part filled tower, filled moulds, the page in the empty form, the pilings, the hanging pile. CAMERA_MOVE walks from the flats to the bench, to the sand, to the beach, through the gate, up a street and out onto the water.)
1. Yellow caps recur only on what is required: pour line, cylinders, hats, pilings, the hanging pile.
2. One Gulf shore palette of turquoise water, warm sand, cobalt sky and warm concrete.
3. The form tower of frame 1 returns tiny on the far shore of frame 9.

### Palette

| token | hex | role |
|---|---|---|
| accent | #FFCC00 | only an amount required |
| surf | #1FB5B0 | water |
| sand | #EBCB98 | ground |
| concrete | #D9C3A0 | cast things, kept warm |
| rebar | #8A4A2C | cages |
| ply | #D79A52 | forms |
| cobalt | #1F3FA8 | sky and glaze |

## CRAFT PLAN
| slide | shot | largest object, and how it is modelled |
|---|---|---|
| 01 | WIDE, low three quarter from about 26 m, eye 1.4 m, the tower two thirds of the frame height, 32 mm lens | the form tower, rusty steel and weathered plywood in golden side light, rebar verticals and ties, plywood panels with steel walers and snap ties, board marked warm concrete below the pour line, sand drift and contact at the foot |
| 02 | CLOSE, a parallel or long lens camera 35 degrees down so every cylinder is one size and the count is fair | the 24 cylinders, cast concrete and seamed plastic moulds with rims and lids off, cast concrete with trowel marks and bug holes, slump splashes on the bench |
| 03 | MEDIUM, raked view along the board so the hats are large near the lens and the bare hooks run away, or square on if the count reads better | the hook board, painted plywood with grain and scuffs under raking window light, every hook casting, glossy yellow hard hats with ridges, brims and straps, bent steel hooks, painted plywood with grain, screws and scuffs |
| 04 | CLOSE, looking down 50 to 60 degrees from 1.2 m, shallow focus, low raking sun | the paper agreement, matte stapled sheets under low raking sun with contact shadow, curl, fibre and greeked lines, on wind rippled sand between oiled plywood form walls with snap ties |
| 05 | CLOSE, raked three quarter from about 3.4 m at 28 degrees down, the terrace curb, the beach and the surf behind the tile field | the tile field, glossy glaze over terracotta clay under a raking key, 25 hand made tiles with pillowed edges, pooled crackle glaze, terracotta rims and sanded grout with real height |
| 06 | WIDE, from the beach a little above eye height looking along the line at about 35 degrees off its axis, so all 26 are seen and the near ones are big | the row of 26 pilings, chamfered precast concrete with form lines, golden side light and cast shadow on the water, tide stain, barnacles and foam collars, painted caps, in modelled surf with foam lace and wet sand reflections |
| 07 | MACRO, 0.6 m from the mailbox, long lens, the statement half the frame, the street a soft coral and green blur | the paper tax statement, matte bond stock with fold creases, fibre and a worn corner, low side light, contact shadow where it rests in a real mailbox mouth with painted steel lip, hinge and brick column |
| 08 | MEDIUM, worm's eye from the sand track, 0.5 m, looking out through the opening, backlit | the open pipe beach gate, galvanized steel with rust weeps at the welds, hinge pins and latch, warm backlight, posts sunk in sand with contact shadow, silvered cedar slat fence wired and sagging, tyre tracks pressed in sand, sea oats |
| 09 | WIDE, from the water at 1.5 m, the piling half the frame height and off centre, the low sun behind and to one side | the hanging precast piling, warm board formed concrete with a tide stained foot, rim lit by the low sun, slings, shackles and hook block, water sheeting off it, crane boom lattice cropped by the frame edge, wind rippled water that breaks the reflection into streaks |

Showstopper frame: 06, the line of 26 yellow capped pilings into the surf with foam, wet sand reflection, deep horizon and contact at every pile
Tonal arc: golden flats on 01, bright bench and board 02 and 03, warm sand 04, saturated glaze 05, turquoise surf 06, soft street 07, backlit dune 08, last light on water 09

VALUE CUT: frame 5, the deck leaves the shore for a field of saturated glaze.

## SLIDE DOSSIERS

```yaml
slide: 1
layout: FULL_BLEED
primary_image:
  subject: a 24 m tall column of rusty rebar cage and open plywood formwork on Boca Chica sand flats, concrete poured
    only to figures.pour_ratio of its height, the cast top face painted pile cap yellow, the empty cage rising into
    a cobalt sky over a peach horizon, two palms small beside it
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
accent: '#FFCC00'
claims: [c1, c16, c28, c30]
type:
  hook: "SpaceX presented $24 billion. What is required?"
  dek: "Starbase's commission approved the tax deal 2 to 0 on December 9th. It covers a gas-fired power plant and\
    \ a supercomputing facility. The tower is drawn to illustrate."
job: Stop the thumb. The whole empty form is what was presented. The concrete in the bottom of it is what is required.
  The reader senses the answer and swipes for the number.
numerals:
- value: $24 billion
  value_from: figures.presented_bn
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: Top third, sky or quiet ground the type can sit in, with the type top left in the cobalt sky beside the
    empty cage. Middle third, a 24 m tall column of rusty rebar cage and open plywood formwork on Boca Chica sand
    flats, concrete poured only to figures.pour_ratio of its height, t. Bottom third, modelled ground or water with
    contact shadow, relief and grain to the frame edge.
  focal: a 24 m tall column of rusty rebar cage and open plywood formwork on Boca Chica sand flats
art:
  technique: txthree
  why_this_technique: A form with too little concrete in it is said against done, readable with no words.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim: []
acceptance:
- 'the headline reads "SpaceX presented $24 billion. What is required?"'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the form tower,
  rusty steel and weathered plywood in golden side light, rebar verticals and ties, plywood panels with steel walers
  and snap ties, board marked warm concrete below the pour line, sand drift and contact at the foot'
- the form tower owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.24
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  - AERIAL
  eye: 1.4
data_in_art:
  figure: pour_ratio
  drives: pour height as a fraction of the tower, read from FIG.pour_ratio
```

```yaml
slide: 2
layout: OBJECT_AND_CAPTION
primary_image:
  subject: '24 concrete test cylinder moulds standing in rows on a painted steel tailgate or a site bench: figures.required_bn
    of them are filled with real set concrete, capped yellow, the rest are clean empty translucent moulds'
  rect:
  - 60
  - 300
  - 960
  - 530
  bleeds: []
accent: '#FFCC00'
claims: [c16, c30]
type:
  hook: "The deal requires $5 billion"
  dek: "It is due by December 31st, 2030. Each cylinder stands for $1 billion of the $24 billion presented."
job: The answer. Five of twenty four, countable in a second.
numerals:
- value: $5 billion
  value_from: figures.required_bn
- value: $24 billion
  value_from: figures.presented_bn
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: 'Top third, sky or quiet ground the type can sit in, with the type lower third or a side column, wherever
    the bench is quiet. Middle third, 24 concrete test cylinder moulds standing in rows on a painted steel tailgate
    or a site bench: figures.required_bn of them are filled with real set co. Bottom third, modelled ground or water
    with contact shadow, relief and grain to the frame edge.'
  focal: '24 concrete test cylinder moulds standing in rows on a painted steel tailgate or a site bench: figures.required_bn
    of them are filled with real set concrete'
art:
  technique: txthree
  why_this_technique: Test cylinders are how a site proves its concrete, and one cylinder per billion makes the
    share countable.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim: []
acceptance:
- 'the headline reads "The deal requires $5 billion"'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the 24 cylinders,
  cast concrete and seamed plastic moulds with rims and lids off, cast concrete with trowel marks and bug holes,
  slump splashes on the bench'
- the cylinder block owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: interior
  horizon: 0.2
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.7
data_in_art:
  figure: required_bn
  drives: number of moulds from FIG.presented_bn and number filled from FIG.required_bn
```

```yaml
slide: 3
layout: CLOSE_CROP
primary_image:
  subject: 'a hard hat wall: a big turquoise painted plywood board with 500 steel hooks on a grid, 100 of them carrying
    yellow hard hats in a solid block, 400 bare hooks throwing small raked shadows'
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
accent: '#FFCC00'
claims: [c66, c17, c18]
type:
  hook: "500 jobs presented. 100 required."
  dek: "SpaceX must create the 100 by December 31st, 2030. Employees transferred from its other sites count."
job: The jobs number shrinks the same way.
numerals:
- value: '500'
  value_from: figures.jobs_presented
- value: '100'
  value_from: figures.jobs_required
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: 'Top third, sky or quiet ground the type can sit in, with the type over the bare hooks side, or a clear
    band the board leaves. Middle third, a hard hat wall: a big turquoise painted plywood board with 500 steel hooks
    on a grid, 100 of them carrying yellow hard hats in a solid block, 400 bar. Bottom third, modelled ground or
    water with contact shadow, relief and grain to the frame edge.'
  focal: 'a hard hat wall: a big turquoise painted plywood board with 500 steel hooks on a grid'
art:
  technique: txthree
  why_this_technique: A hook with no hat is a job nobody is bound to fill, and the eye reads the share without counting.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim: []
acceptance:
- 'the headline reads "500 jobs presented. 100 required."'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the hook board,
  painted plywood with grain and scuffs under raking window light, every hook casting, glossy yellow hard hats with
  ridges, brims and straps, bent steel hooks, painted plywood with grain, screws and scuffs'
- the hat board owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: interior
  horizon: 0.4
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.6
data_in_art:
  figure: jobs_required
  drives: hook count from FIG.jobs_presented and hat count from FIG.jobs_required
```

```yaml
slide: 4
layout: DOCUMENT
primary_image:
  subject: a stapled letter size agreement lying on sand inside an empty square of plywood formwork, held down by
    a length of rebar, the onshore wind lifting its corner, one line of greeked text underlined by a carpenter's
    pencil lying beside it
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
accent: '#FFCC00'
claims: [c23, c29]
type:
  hook: "The tax break sets no duty to build"
  dek: "\"Nothing in this Agreement shall obligate Owner to construct the Improvements\", it says. SpaceX must build\
    \ or fund roads and utilities."
job: The one sentence a Texan should find in any deal.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: Top third, sky or quiet ground the type can sit in, with the type on the clean sand above or below the
    page, never on the paper. Middle third, a stapled letter size agreement lying on sand inside an empty square
    of plywood formwork, held down by a length of rebar, the onshore wind lifting its. Bottom third, modelled ground
    or water with contact shadow, relief and grain to the frame edge.
  focal: a stapled letter size agreement lying on sand inside an empty square of plywood formwork
art:
  technique: txthree
  why_this_technique: The page lies where the concrete would go. The form is ready and nothing in the page makes
    anyone fill it.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim:
- Nothing in this Agreement shall obligate Owner to construct the Improvements
acceptance:
- 'the headline reads "The tax break sets no duty to build"'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the paper agreement,
  matte stapled sheets under low raking sun with contact shadow, curl, fibre and greeked lines, on wind rippled
  sand between oiled plywood form walls with snap ties'
- the paper agreement owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.0
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.2
```

```yaml
slide: 5
layout: DIAGRAM
primary_image:
  subject: 25 glazed Saltillo and Talavera style tiles laid in mortar on a terrace by the Gulf, one per year from
    2027 to 2051, the first figures.abate_years in deep cobalt glaze and the next figures.grant_only_years in turquoise
    glaze, terracotta edges showing, a trowel on the fresh mortar at the edge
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
accent: '#FFCC00'
claims: [c4, c70, c15]
type:
  hook: "10 years abated, grants through 2051"
  dek: "City property tax on its buildings and equipment is 100 percent abated from 2027 through 2036. Yearly city\
    \ grants tied to the tax it pays run from 2027 through 2051."
job: Twenty five years, two methods, one result for the city tax.
numerals:
- value: '10'
  value_from: figures.abate_years
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: Top third, sky or quiet ground the type can sit in, with the type centred high over the surf and the sand,
    above the tile field. Middle third, 25 glazed Saltillo and Talavera style tiles laid in mortar on a terrace
    by the Gulf, one per year from 2027 to 2051, the first figures.abate_years in . Bottom third, modelled ground
    or water with contact shadow, relief and grain to the frame edge.
  focal: 25 glazed Saltillo and Talavera style tiles laid in mortar on a terrace by the Gulf
art:
  technique: txthree
  why_this_technique: A tile per year is a calendar you can count, and a change of glaze is a change of method.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim: []
acceptance:
- 'the headline reads "10 years abated, grants through 2051"'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the tile field,
  glossy glaze over terracotta clay under a raking key, 25 hand made tiles with pillowed edges, pooled crackle glaze,
  terracotta rims and sanded grout with real height'
- the tile field owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.12
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.6
data_in_art:
  figure: abate_years
  drives: tile count from FIG.deal_years and the colour change from FIG.abate_years
```

```yaml
slide: 6
layout: SPLIT_HORIZON
primary_image:
  subject: 26 square precast concrete pilings in one line from the beach out through turquoise surf toward the Gulf
    horizon, each one's height above the water set by its payment, the second visibly taller, the third dropping
    back, then a slow climb to the last, every cap painted yellow, breakers wrapping them, wet sand mirroring the
    near ones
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
accent: '#FFCC00'
claims: [c14, c7, c13]
type:
  hook: "26 payments, $556,397,054 in all"
  dek: "They start at $15,000,000 and end at $29,603,798 in 2051. Each piling stands as tall as its payment."
job: THE SHOWSTOPPER. Twenty five years of money as one line of pilings walking out to sea.
numerals:
- value: '26'
  value_from: figures.payment_count
- value: $556,397,054
  value_from: figures.payment_total
- value: $15,000,000
  value_from: figures.payment_first
- value: $29,603,798
  value_from: figures.payment_last
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: Top third, sky or quiet ground the type can sit in, with the type in the sky, upper right or upper left,
    opposite the near pilings. Middle third, 26 square precast concrete pilings in one line from the beach out through
    turquoise surf toward the Gulf horizon, each one's height above the water se. Bottom third, modelled ground
    or water with contact shadow, relief and grain to the frame edge.
  focal: 26 square precast concrete pilings in one line from the beach out through turquoise surf toward the Gulf
    horizon
art:
  technique: txthree
  why_this_technique: A payment schedule is a row of things that arrive one at a time, and pilings into the surf
    give 25 years a horizon.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim: []
acceptance:
- 'the headline reads "26 payments, $556,397,054 in all"'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the row of 26 pilings,
  chamfered precast concrete with form lines, golden side light and cast shadow on the water, tide stain, barnacles
  and foam collars, painted caps, in modelled surf with foam lace and wet sand reflections'
- the row of pilings with its surf owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.42
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  - AERIAL
  eye: 2.2
data_in_art:
  figure: payment_count
  drives: each piling height from FIG.payments, count from FIG.payment_count
```

```yaml
slide: 7
layout: CLOSE_CROP
primary_image:
  subject: a property tax statement standing out of an open brick mailbox on a coastal street, three ruled rows
    of greeked print, two rows in solid ink and the city row's figures written by hand in soft graphite pencil,
    a pencil resting at the end of the row, a stucco house and palms soft behind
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
accent: '#FFCC00'
claims: [c3, c24, c25, c26]
type:
  hook: "The city tax line is in pencil"
  dek: "The commission declared a non-binding intent to eliminate the city's property tax in fiscal year 2027. School\
    \ and county property taxes are not affected."
job: What a homeowner should know. The bill still has all three lines tonight.
numerals: []
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: Top third, sky or quiet ground the type can sit in, with the type wherever the soft street leaves quiet,
    a side or the foot. Middle third, a property tax statement standing out of an open brick mailbox on a coastal
    street, three ruled rows of greeked print, two rows in solid ink and the c. Bottom third, modelled ground or
    water with contact shadow, relief and grain to the frame edge.
  focal: a property tax statement standing out of an open brick mailbox on a coastal street
art:
  technique: txthree
  why_this_technique: Everyone knows this envelope. A pencil line can be rubbed out, a printed one can not.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim: []
acceptance:
- 'the headline reads "The city tax line is in pencil"'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the paper tax statement,
  matte bond stock with fold creases, fibre and a worn corner, low side light, contact shadow where it rests in
  a real mailbox mouth with painted steel lip, hinge and brick column'
- the paper statement owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.5
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  eye: 1.1
data_in_art:
  figure: tax_lines
  drives: row count from FIG.tax_lines
```

```yaml
slide: 8
layout: OBJECT_AND_CAPTION
primary_image:
  subject: a galvanized pipe beach access gate in a cedar slat sand fence on a dune crossover, swung wide open toward
    the bright turquoise Gulf, its chain hanging loose, one set of tyre tracks running through it to the water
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
accent: '#FFCC00'
claims: [c20, c22]
type:
  hook: "SpaceX can leave on 6 months' notice"
  dek: "The agreement lets it end the deal at any time and for any reason. Leaving that way brings no recapture\
    \ of the abated tax."
job: The exit is a real thing and it is open.
numerals:
- value: 6 months'
  value_from: figures.exit_months
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: Top third, sky or quiet ground the type can sit in, with the type in the sky over the opening, or centred
    high. Middle third, a galvanized pipe beach access gate in a cedar slat sand fence on a dune crossover, swung
    wide open toward the bright turquoise Gulf, its chain hangin. Bottom third, modelled ground or water with contact
    shadow, relief and grain to the frame edge.
  focal: a galvanized pipe beach access gate in a cedar slat sand fence on a dune crossover
art:
  technique: txthree
  why_this_technique: An open gate says leaving is allowed without saying anyone will.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim: []
acceptance:
- 'the headline reads "SpaceX can leave on 6 months'' notice"'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the open pipe beach
  gate, galvanized steel with rust weeps at the welds, hinge pins and latch, warm backlight, posts sunk in sand
  with contact shadow, silvered cedar slat fence wired and sagging, tyre tracks pressed in sand, sea oats'
- the open gate owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.45
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  - AERIAL
  eye: 0.5
```

```yaml
slide: 9
layout: FULL_BLEED
primary_image:
  subject: a yellow capped precast piling hanging from a crane's hook over calm turquoise water at last light, its
    foot a hand above its own reflection, rings of ripples below where it dripped, the empty form tower of slide
    1 tiny on the far shore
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
accent: '#FFCC00'
claims: [c8, c21]
type:
  hook: "$25,000,000 is due May 31st, 2027"
  dek: "Notice of termination before June 1st, 2027 releases SpaceX from it. The deal is in the city's December\
    \ 9th packet. What would you ask?"
job: The next piling is in the air. It is not down yet.
numerals:
- value: $25,000,000
  value_from: figures.payment_second
composition:
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet
    (knowledge/carousel/BESPOKE.md).
  bands: Top third, sky or quiet ground the type can sit in, with the type in the open sky or on the calm water
    opposite the piling. Middle third, a yellow capped precast piling hanging from a crane's hook over calm turquoise
    water at last light, its foot a hand above its own reflection, rings of. Bottom third, modelled ground or water
    with contact shadow, relief and grain to the frame edge.
  focal: a yellow capped precast piling hanging from a crane's hook over calm turquoise water at last light
art:
  technique: txthree
  why_this_technique: A payment that is due and not yet made is a pile that is lifted and not yet driven.
  palette: wonder tone, Gulf shore, yellow only on an amount required
  value_structure: LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half
    the frame.
verbatim: []
acceptance:
- 'the headline reads "$25,000,000 is due May 31st, 2027"'
- 'the CRAFT PLAN''s largest object is present and modelled with material and contact at 432 px: the hanging precast
  piling, warm board formed concrete with a tide stained foot, rim lit by the low sun, slings, shackles and hook
  block, water sheeting off it, crane boom lattice cropped by the frame edge, wind rippled water that breaks the
  reflection into streaks'
- the hanging piling owns at least a third of the frame height
- the type is seated with CH.seat where the picture left quiet, never on a plate
- no legible text, logo or brand mark is drawn in the art
depth:
  camera: exterior
  horizon: 0.35
  cues:
  - CAST_SHADOW
  - OCCLUSION
  - RELATIVE_SIZE
  - LINEAR_PERSPECTIVE
  - AERIAL
  eye: 1.5
data_in_art:
  figure: payment_second
  drives: the piling drawn at the height scale of slide 6 from FIG.payment_second
```
