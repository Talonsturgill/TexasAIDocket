import json,yaml,os
D='2026-12-26';O=f'out/{D}';CHP=f'assets/js/deck/{D}-pourline-bespoke.js'
F=json.load(open(f'{O}/figures.json'));MEAN="an amount the approved agreements require of SpaceX"
S=[
dict(n=1,lay='FULL_BLEED',k='Starbase, Cameron County',h='SpaceX presented $24 billion. What is required?',d="Starbase's commission approved the tax deal 2 to 0 on December 9th. It covers a gas-fired power plant and a supercomputing facility. The tower is drawn to illustrate.",c='c1 c16 c28 c30',labels=[],fig=['presented_bn','required_bn','pour_ratio'],num={'$24 billion':'presented_bn'},
 beat="Stop the thumb. The whole empty form is what was presented. The concrete in the bottom of it is what is required. The reader senses the answer and swipes for the number.",
 subj="a 24 m tall column of rusty rebar cage and open plywood formwork on Boca Chica sand flats, concrete poured only to figures.pour_ratio of its height, the cast top face painted pile cap yellow, the empty cage rising into a cobalt sky over a peach horizon, two palms small beside it",
 shot='WIDE',craft="the form tower, rusty steel and weathered plywood in golden side light, rebar verticals and ties, plywood panels with steel walers and snap ties, board marked warm concrete below the pour line, sand drift and contact at the foot",
 cam="low three quarter from about 26 m, eye 1.4 m, the tower two thirds of the frame height, 32 mm lens",tech='txthree',why='A form with too little concrete in it is said against done, readable with no words.',
 place='top left in the cobalt sky beside the empty cage',drives='pour height as a fraction of the tower, read from FIG.pour_ratio',dfig='pour_ratio',depth=('exterior',.24,1.4),
 notes="It must read as a measure and never as SpaceX's project: no crane, no site trailer, no workers. Do not print $5 billion anywhere on this frame, the answer waits for slide 2. Hollow is waiting, never derelict."),
dict(n=2,lay='OBJECT_AND_CAPTION',k='The floor',h='The deal requires $5 billion',d="It is due by December 31st, 2030. Each cylinder stands for $1 billion of the $24 billion presented.",c='c16 c30',labels=['Required','Presented'],fig=['presented_bn','required_bn'],num={'$5 billion':'required_bn','$24 billion':'presented_bn'},
 beat="The answer. Five of twenty four, countable in a second.",
 subj="24 concrete test cylinder moulds standing in rows on a painted steel tailgate or a site bench: figures.required_bn of them are filled with real set concrete, capped yellow, the rest are clean empty translucent moulds",
 shot='CLOSE',craft="the 24 cylinders, cast concrete and seamed plastic moulds with rims and lids off, cast concrete with trowel marks and bug holes, slump splashes on the bench",
 cam="a parallel or long lens camera 35 degrees down so every cylinder is one size and the count is fair",tech='txthree',why='Test cylinders are how a site proves its concrete, and one cylinder per billion makes the share countable.',
 place='lower third or a side column, wherever the bench is quiet',drives='number of moulds from FIG.presented_bn and number filled from FIG.required_bn',dfig='required_bn',depth=('interior',.2,1.7),
 notes="Exactly 24 moulds and exactly 5 filled, thrown on a mismatch. Studio sweep or a sunlit bench. No other cylinder shaped thing in frame."),
dict(n=3,lay='CLOSE_CROP',k='The jobs',h='500 jobs presented. 100 required.',d="SpaceX must create the 100 by December 31st, 2030. Employees transferred from its other sites count.",c='c66 c17 c18',labels=[],fig=['jobs_presented','jobs_required'],num={'500':'jobs_presented','100':'jobs_required'},
 beat="The jobs number shrinks the same way.",
 subj="a hard hat wall: a big turquoise painted plywood board with 500 steel hooks on a grid, 100 of them carrying yellow hard hats in a solid block, 400 bare hooks throwing small raked shadows",
 shot='MEDIUM',craft="the hook board, painted plywood with grain and scuffs under raking window light, every hook casting, glossy yellow hard hats with ridges, brims and straps, bent steel hooks, painted plywood with grain, screws and scuffs",
 cam="raked view along the board so the hats are large near the lens and the bare hooks run away, or square on if the count reads better",tech='txthree',why='A hook with no hat is a job nobody is bound to fill, and the eye reads the share without counting.',
 place='over the bare hooks side, or a clear band the board leaves',drives='hook count from FIG.jobs_presented and hat count from FIG.jobs_required',dfig='jobs_required',depth=('interior',.4,1.6),
 notes="Exactly 500 hooks and 100 hats. If all 500 can't be in frame, the count must still be true and the crop honest, so prefer them all in frame. Keep the hats big enough to read as hats at 432 px."),
dict(n=4,lay='DOCUMENT',k='The clause',h='The tax break sets no duty to build',d='"Nothing in this Agreement shall obligate Owner to construct the Improvements", it says. SpaceX must build or fund roads and utilities.',c='c23 c29',labels=[],fig=[],num={},
 beat="The one sentence a Texan should find in any deal.",
 subj="a stapled letter size agreement lying on sand inside an empty square of plywood formwork, held down by a length of rebar, the onshore wind lifting its corner, one line of greeked text underlined by a carpenter's pencil lying beside it",
 shot='CLOSE',craft="the paper agreement, matte stapled sheets under low raking sun with contact shadow, curl, fibre and greeked lines, on wind rippled sand between oiled plywood form walls with snap ties",
 cam="looking down 50 to 60 degrees from 1.2 m, shallow focus, low raking sun",tech='txthree',why='The page lies where the concrete would go. The form is ready and nothing in the page makes anyone fill it.',
 place='on the clean sand above or below the page, never on the paper',drives='',dfig=None,depth=('exterior',.0,1.2),
 notes="Greeked lines only, no legible word in the art. The verbatim sentence is DOM type. No yellow accent here, nothing on this frame is an amount required."),
dict(n=5,lay='DIAGRAM',k='What SpaceX gets',h='10 years abated, grants through 2051',d="City property tax on its buildings and equipment is 100 percent abated from 2027 through 2036. Yearly city grants tied to the tax it pays run from 2027 through 2051.",c='c4 c70 c15',labels=['To 2036','To 2051'],fig=['deal_years','abate_years','grant_only_years'],num={'10':'abate_years','100 percent':None},
 beat="Twenty five years, two methods, one result for the city tax.",
 subj="25 glazed Saltillo and Talavera style tiles laid in mortar on a terrace by the Gulf, one per year from 2027 to 2051, the first figures.abate_years in deep cobalt glaze and the next figures.grant_only_years in turquoise glaze, terracotta edges showing, a trowel on the fresh mortar at the edge",
 shot='CLOSE',craft="the tile field, glossy glaze over terracotta clay under a raking key, 25 hand made tiles with pillowed edges, pooled crackle glaze, terracotta rims and sanded grout with real height",
 cam="raked three quarter from about 3.4 m at 28 degrees down, the terrace curb, the beach and the surf behind the tile field",tech='txthree',why='A tile per year is a calendar you can count, and a change of glaze is a change of method.',
 place='centred high over the surf and the sand, above the tile field',drives='tile count from FIG.deal_years and the colour change from FIG.abate_years',dfig='abate_years',depth=('exterior',.12,1.6),
 notes="Plain glazes only, no lettering and no invented motif that reads as a logo. No yellow anywhere, what SpaceX gets is not what it owes."),
dict(n=6,lay='SPLIT_HORIZON',k='The payment schedule',h='26 payments, $556,397,054 in all',d="They start at $15,000,000 and end at $29,603,798 in 2051. Each piling stands as tall as its payment.",c='c14 c7 c13',labels=[],fig=['payments','payment_count','payment_total'],num={'26':'payment_count','$556,397,054':'payment_total','$15,000,000':'payment_first','$29,603,798':'payment_last'},
 beat="THE SHOWSTOPPER. Twenty five years of money as one line of pilings walking out to sea.",
 subj="26 square precast concrete pilings in one line from the beach out through turquoise surf toward the Gulf horizon, each one's height above the water set by its payment, the second visibly taller, the third dropping back, then a slow climb to the last, every cap painted yellow, breakers wrapping them, wet sand mirroring the near ones",
 shot='WIDE',craft="the row of 26 pilings, chamfered precast concrete with form lines, golden side light and cast shadow on the water, tide stain, barnacles and foam collars, painted caps, in modelled surf with foam lace and wet sand reflections",
 cam="from the beach a little above eye height looking along the line at about 35 degrees off its axis, so all 26 are seen and the near ones are big",tech='txthree',why='A payment schedule is a row of things that arrive one at a time, and pilings into the surf give 25 years a horizon.',
 place='in the sky, upper right or upper left, opposite the near pilings',drives='each piling height from FIG.payments, count from FIG.payment_count',dfig='payment_count',depth=('exterior',.42,2.2),
 notes="All 26 must be in frame and countable at full size. Heights are proportional from one waterline datum. State the scale in code. This is art_plan's hardest frame."),
dict(n=7,lay='CLOSE_CROP',k='The same night',h='The city tax line is in pencil',d="The commission declared a non-binding intent to eliminate the city's property tax in fiscal year 2027. School and county property taxes are not affected.",c='c3 c24 c25 c26',labels=['School','County','City'],fig=['tax_lines'],num={},
 beat="What a homeowner should know. The bill still has all three lines tonight.",
 subj="a property tax statement standing out of an open brick mailbox on a coastal street, three ruled rows of greeked print, two rows in solid ink and the city row's figures written by hand in soft graphite pencil, a pencil resting at the end of the row, a stucco house and palms soft behind",
 shot='MACRO',craft="the paper tax statement, matte bond stock with fold creases, fibre and a worn corner, low side light, contact shadow where it rests in a real mailbox mouth with painted steel lip, hinge and brick column",
 cam="0.6 m from the mailbox, long lens, the statement half the frame, the street a soft coral and green blur",tech='txthree',why='Everyone knows this envelope. A pencil line can be rubbed out, a printed one can not.',
 place='wherever the soft street leaves quiet, a side or the foot',drives='row count from FIG.tax_lines',dfig='tax_lines',depth=('exterior',.5,1.1),
 notes="Greeked print only, the three row labels are DOM pills. The city row is written in pencil and never crossed out, because no rate changed and the intent is non-binding. No yellow accent."),
dict(n=8,lay='OBJECT_AND_CAPTION',k='The way out',h="SpaceX can leave on 6 months' notice",d="The agreement lets it end the deal at any time and for any reason. Leaving that way brings no recapture of the abated tax.",c='c20 c22',labels=[],fig=['exit_months'],num={"6 months'":'exit_months'},
 beat="The exit is a real thing and it is open.",
 subj="a galvanized pipe beach access gate in a cedar slat sand fence on a dune crossover, swung wide open toward the bright turquoise Gulf, its chain hanging loose, one set of tyre tracks running through it to the water",
 shot='MEDIUM',craft="the open pipe beach gate, galvanized steel with rust weeps at the welds, hinge pins and latch, warm backlight, posts sunk in sand with contact shadow, silvered cedar slat fence wired and sagging, tyre tracks pressed in sand, sea oats",
 cam="worm's eye from the sand track, 0.5 m, looking out through the opening, backlit",tech='txthree',why='An open gate says leaving is allowed without saying anyone will.',
 place='in the sky over the opening, or centred high',drives='',dfig=None,depth=('exterior',.45,.5),
 notes="No vehicle and no person. Nothing suggests SpaceX has left or will. No yellow accent."),
dict(n=9,lay='FULL_BLEED',k='Next on the page',h='$25,000,000 is due May 31st, 2027',d="Notice of termination before June 1st, 2027 releases SpaceX from it. The deal is in the city's December 9th packet. What would you ask?",c='c8 c21',labels=[],fig=['payment_second'],num={'$25,000,000':'payment_second'},
 beat="The next piling is in the air. It is not down yet.",
 subj="a yellow capped precast piling hanging from a crane's hook over calm turquoise water at last light, its foot a hand above its own reflection, rings of ripples below where it dripped, the empty form tower of slide 1 tiny on the far shore",
 shot='WIDE',craft="the hanging precast piling, warm board formed concrete with a tide stained foot, rim lit by the low sun, slings, shackles and hook block, water sheeting off it, crane boom lattice cropped by the frame edge, wind rippled water that breaks the reflection into streaks",
 cam="from the water at 1.5 m, the piling half the frame height and off centre, the low sun behind and to one side",tech='txthree',why='A payment that is due and not yet made is a pile that is lifted and not yet driven.',
 place='in the open sky or on the calm water opposite the piling',drives='the piling drawn at the height scale of slide 6 from FIG.payment_second',dfig='payment_second',depth=('exterior',.35,1.5),
 notes="Do not show any other piling already driven, no claim says the first payment was made. No name on the crane."),
]
copy_s=[dict(slide=s['n'],kicker=s['k'],counter=f"{s['n']:02d} / 09",headline=s['h'],dek=s['d'],labels=s['labels'],claims=s['c'].split()) for s in S]
json.dump(copy_s,open(f'{O}/slide_strings.json','w'),indent=1)
acc=dict(hex='#FFCC00',name='pile_cap_yellow',meaning=MEAN,frames=[1,2,3,6,9]);json.dump(acc,open(f'{O}/accent.json','w'),indent=1)
json.dump(dict(hardest_frame=6,visual_argument="Everything SpaceX presented is an empty form and everything the approved agreements require is set concrete capped in yellow, so the size of the difference is something a reader sees before it is read.",build_risk="Twenty six pilings in real surf must read as concrete in water with foam and reflection, all countable, and never as a flat bar chart.",distinct_from_recent="November 11th drew this item at dusk with a sign, survey stakes and dark flats. December 25th was red clay and clinics. This deck is a vivid Gulf shore of concrete, turquoise water and yellow caps."),open(f'{O}/art_plan.json','w'),indent=1)
o=[f"""# Storyboard, December 26th, 2026 (BESPOKE, LOOK V2, tone wonder)

Item: tx-2026-0246. Claims: {O}/claims.json. Figures: {O}/figures.json.
Chassis (spine): {CHP}

## Synthesis
Base treatment: contract (out/{D}/treatments/contract.json), hollow for presented and solid for required. Grafted from taxbill and coast: the 26 pilings into the surf, and the mailbox statement with a pencilled city line. New in the room: the test cylinders for the floor, the page lying in the empty form, and the close, where the next piling hangs from the hook.
Declined: the numerals built in sand (a SAND number is a type trick), the tide staff (a flood reading), the foam campus model (it draws the project).

## Tone
wonder. Golden hour on the Gulf. No verdict on the deal. The words are presented and required, never signed, because the record shows approval and does not show execution.

## Accent
pile_cap_yellow #FFCC00. Meaning (copy word for word into every brief): {MEAN}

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
|---|---|---|"""]
for s in S: o.append(f"| {s['n']:02d} | {s['shot']}, {s['cam']} | {s['craft']} |")
o.append("""
Showstopper frame: 06, the line of 26 yellow capped pilings into the surf with foam, wet sand reflection, deep horizon and contact at every pile
Tonal arc: golden flats on 01, bright bench and board 02 and 03, warm sand 04, saturated glaze 05, turquoise surf 06, soft street 07, backlit dune 08, last light on water 09

VALUE CUT: frame 5, the deck leaves the shore for a field of saturated glaze.

## SLIDE DOSSIERS
""")
class Q(str): pass
OBJ={1:'form tower',2:'cylinder block',3:'hat board',4:'paper agreement',5:'tile field',6:'row of pilings with its surf',7:'paper statement',8:'open gate',9:'hanging piling'}
yaml.add_representer(Q,lambda d,x:d.represent_scalar('tag:yaml.org,2002:str',str(x),style='"'))
for s in S:
  y=dict(slide=s['n'],layout=s['lay'],primary_image=dict(subject=s['subj'],rect=[60,300,960,530] if s['n']==2 else [0,0,1080,1350],bleeds=[] if s['n']==2 else ['top','left','right','bottom']),accent='#FFCC00',claims=s['c'].split(),type=dict(hook=Q(s['h']),dek=Q(s['d'])),job=s['beat'],
   numerals=[dict(value=v,value_from='figures.'+f) for v,f in s['num'].items() if f],
   composition=dict(structure='BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).',bands=f"Top third, sky or quiet ground the type can sit in, with the type {s['place']}. Middle third, {s['subj'][:150]}. Bottom third, modelled ground or water with contact shadow, relief and grain to the frame edge.",focal=s['subj'].split(',')[0]),
   art=dict(technique=s['tech'],why_this_technique=s['why'],palette='wonder tone, Gulf shore, yellow only on an amount required',value_structure='LOOK V2 wonder, shadows lean navy and violet, no near black field, the subject at least half the frame.'),
   verbatim=(['Nothing in this Agreement shall obligate Owner to construct the Improvements'] if s['n']==4 else []),
   acceptance=[f"the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: {s['craft']}",f"the {OBJ[s['n']]} owns at least a third of the frame height","the type is seated with CH.seat where the picture left quiet, never on a plate","no legible text, logo or brand mark is drawn in the art"],
   depth=dict(camera=s['depth'][0],horizon=s['depth'][1],cues=['CAST_SHADOW','OCCLUSION','RELATIVE_SIZE']+(['LINEAR_PERSPECTIVE','AERIAL'] if s['n'] in (1,6,8,9) else []),eye=s['depth'][2]))
  if s['dfig']: y['data_in_art']=dict(figure=s['dfig'],drives=s['drives'])
  o.append('```yaml\n'+yaml.dump(y,sort_keys=False,allow_unicode=True,width=110)+'```\n')
open(f'{O}/storyboard.md','w').write('\n'.join(o))
FR={k:v['value'] for k,v in F.items() if k!='_note'}
for i,s in enumerate(S):
  nb=[]
  for j in (i-1,i+1):
    if 0<=j<9: nb.append(f"- frame {S[j]['n']}: {S[j]['beat']} Picture: {S[j]['subj']}. Type: {S[j]['place']}")
  n=s['n'];nn=f'{n:02d}'
  b=f"""# Slide brief, frame {n} of 9, {D} (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: what SpaceX PRESENTED to Starbase is bigger than what the approved agreements REQUIRE. Hollow means presented, set concrete capped in yellow means required.

## Paths
- slides dir: `{O}/slides`, your file `{O}/slides/slide-{nn}.html`
- your private render dir: `{O}/work/render-{nn}`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir {O}/slides --render-dir {O}/work/render-{nn} --nn {nn}`. Never render into `{O}/render`.
- concepts: `runs/carousel/{D}/briefs/slide-{nn}.concepts.md` (three concepts, your pick and why)
- longer notes: `{O}/work/notes-{nn}.md`
- scratch only inside `{O}/work/`, never /tmp
- the spine chassis: `{CHP}` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone wonder, light az -50 el 20, sky v2wonder, accent #FFCC00. Shared kit models installed by `CH.boot`: `form_tower`, `precast_pile`, `test_cylinder`. Shared helpers: `CH.sea` (Gulf water with swell, foam and depth colour), `CH.beach` (sand with a wet, mirroring swash band), `CH.castConcrete`, `CH.plywood`, `CH.rebar`, plus `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it. A shipped bespoke slide for file shape: `runs/carousel/2026-12-25/slides/slide-06.html` (copy the shape, never the picture).

## The beat
{s['beat']}

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: {s['subj']}
- shot: {s['shot']}, {s['cam']}
- largest object and how it is modelled: {s['craft']}
- technique: {s['tech']}. {s['why']}
- type seat suggested: {s['place']}
- hard notes: {s['notes']}

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `{s['k']}`
- counter: `{nn} / 09`
- headline (verbatim): `{s['h']}`
- dek (verbatim): `{s['d']}`
- labels: {json.dumps(s['labels'])}
- claim ids (the `src` furniture): `{s['c']}`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone wonder. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.wonder` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy and violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black. CONCRETE GOES GREY FAST: keep it warm (#D9C3A0 family) in golden light and let water, sky, sand and paint carry colour.
- THE ACCENT, pile_cap_yellow #FFCC00, means exactly: {MEAN}. It appears only on that, never on anything else, and never as a label for something presented.
- Honesty: no logo, no brand, no rocket, no legible text in the art, no likeness of a real person, no project building. Numerals only in DOM type from the copy.

## The neighbours
{chr(10).join(nb)}
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Nov 11 (this same item): green city limit sign at dusk, tidal flats aerial with a tract square, stacked cube blocks, survey lath and stakes, a gas unit on dark flats, an empty hearing room, a lectern microphone.
- Dec 16: curb pole and camera heads, crosswalk, kitchen window, granite numeral. Dec 17: aerial car lot, plates, striping. Dec 22: clinic corridor, workstation cart. Dec 23: microscope, slides, tally counter, folders. Dec 25: exam room, tape strips, desk with paper piles, caliche road and lit metal building, monitor, clinic models, steel plate, ambulance, glass door.

## The figures (window.FIG, exactly)
`{json.dumps({k:FR[k] for k in s['fig']})}`
Every count, height or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
{chr(10).join('- '+a for a in y_acc(s)) if False else ''}- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and reads without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
"""
  open(f'runs/carousel/{D}/briefs/slide-{nn}.md','w').write(b)
