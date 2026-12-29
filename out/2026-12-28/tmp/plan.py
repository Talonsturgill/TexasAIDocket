# the plan's own data: one dict per slide; writes storyboard.md, art_plan.json, accent.json
import json
A='#C8F22B'
MEAN="a thing the ramp sensor flagged as a wrong-way driver"
S=[
dict(n=1,layout='FULL_BLEED',kick='San Antonio ramps',hook="The WRONG WAY sign lit up. For what?",dek="TxDOT watches San Antonio's freeway exit ramps for wrong-way drivers. In one test, half of what its radar caught was some other vehicle. The ramp is drawn to illustrate.",claims='c1 c26',nums=[],
 subj="a WRONG WAY sign blazing at the edge of a freeway exit ramp, its LED border lit, and thrown across the pale retaining wall beside it the sharp shadow of a big truck with round brushes, its owner out of frame",
 big="the wrong_way_sign close and low, glossy red sheeting, a glowing ring of LED lamps, galvanized posts, lit against a blue sky",
 shot="CLOSE and low, eye about 1 m, near the sign, looking slightly up, the ramp curving away behind it",
 world="exterior, v2explainer morning turned to a low early sun so the shadow runs long",seat="the open sky, top left or top right beside the sign",
 tech="Kit: wrong_way_sign, ramp_detector, road or highway, shrub, live_oak. Cast the shadow with the real street_sweeper standing just outside the camera, on the sun's side",
 why="A lit WRONG WAY sign stops any Texas driver's thumb, and the shadow asks the question.",data=None,acc=False,
 beat="The question. A freeway alarm went off and the thing that set it off isn't in the picture yet.",job="Asks what tripped the sign and holds the answer.",
 notes="The sweeper itself is never in frame, only its shadow. Never a car crash, never headlights bearing down. The answer waits for frame 4.",
 depth=dict(camera='exterior',eye=1.0,horizon=0.7),neigh="a lit WRONG WAY sign close and low against morning sky, a mystery shadow on the ramp"),
dict(n=2,layout='FIGURE_SCALE',kick='The program',hook="227 exit ramps, guarded two ways",dek="About 110 ramps have flashing LED signs. Another 117 have detectors that light the signs and alert TxDOT and police. Each blank here is one ramp.",claims='c1 c2 c5 c7',nums=[('227','ramps'),('110','sign_ramps'),('117','detector_ramps')],
 subj="two tall stacks of aluminium sign blanks on pallets in a bright sign shop, exactly 110 in one and 117 in the other, a finished red sign face lying on top of the first and a detector head on top of the second",
 big="the two stacks of brushed aluminium blanks, every sheet its own rounded edge with a shadow line, on timber pallets",
 shot="MEDIUM, three quarter at stack height, the near corner toward the lens, the stacks filling the lower two thirds",
 world="interior, a sun filled sign shop with painted walls in teal and butter, a roll up door of daylight",seat="the painted shop wall above the stacks",
 tech="Instance the sheets at one pitch from FIG.sign_ramps and FIG.detector_ramps. Lay the real wrong_way_sign face flat on one, set the ramp_detector head and arm on the other. A person in a vest at the second stack gives the scale",
 why="A sign shop stacks blanks exactly like this, so the reader sees a program as a pile you could count.",data=('detector_ramps','count of sheets in the second stack, read from FIG.detector_ramps, and the first from FIG.sign_ramps'),acc=False,
 beat="The size of it. These are real things on real ramps, and there are a lot of them.",job="Sizes the program and names the two kinds of equipment.",
 notes="Both stacks use one pitch so their heights compare honestly. No numbers drawn in the art.",
 depth=dict(camera='interior',eye=1.1,horizon=0.45),neigh="two stacks of aluminium sign blanks in a sunny sign shop, close three quarter"),
dict(n=3,layout='DIAGRAM',kick='The price',hook="One detector ramp costs 15 sign ramps",dek="A flashing sign system costs about $3,000 a ramp. A detection system costs about $45,000. The scale balances the same money.",claims='c3 c6',nums=[('15','signs_per_detector'),('$3,000','sign_cost'),('$45,000','detector_cost')],
 subj="a big brass and enamel beam balance standing level, one pan piled with exactly 15 small WRONG WAY signs, the other pan holding one ramp detector on its pole",
 big="the beam balance, turned brass column, enamelled beam with a knife edge and pointer at centre, chains with real links, two wide pans, warm highlights and a soft tarnish, casts and contact shadow on the sweep",
 shot="MEDIUM and frontal, slightly below the beam, the balance nearly as wide as the frame",
 world="studio sweep in one saturated tone colour, a clear hard key so the chains and pans cast on the sweep",seat="under the beam between the pans, or the clear studio above it",
 tech="Studio with CH.studioOpts. Signs are wrong_way_sign scaled to one size, count from FIG.signs_per_detector, stacked so every one can be counted. The beam is level because the money is equal",
 why="Everybody can read a balance, so 15 to 1 lands before the words do.",data=('signs_per_detector','count of signs in the left pan, read from FIG.signs_per_detector'),acc=False,
 beat="The money. Watching costs far more than warning.",job="Turns two price tags into one ratio a reader can see.",
 notes="Every one of the 15 signs must be countable at full size. The beam is dead level. No dollar signs or numbers in the art.",
 depth=dict(camera='studio',eye=1.5,horizon=0.5),neigh="a big brass beam balance on a studio sweep, 15 small signs against one detector"),
dict(n=4,layout='FULL_BLEED',kick='The answer',hook="The sensor saw a street sweeper",dek="In a test before the AI, radar on 10 Interstate 35 ramps kept flagging vehicles that weren't wrong-way drivers. They included maintenance vehicles, mainly street sweepers.",claims='c25 c26',nums=[('10','test_ramps')],
 subj="a white municipal street sweeper coming straight up an exit ramp toward the lens, brooms spinning, dust lifting, a driver in a hard hat at the wheel, a lime detection ring lit on the asphalt round it",
 big="the street_sweeper, white enamel with a blue stripe, two bristle brooms, chrome lamps, amber beacons, road dust on the skirts, hard morning key, contact and cast shadow under the tyres",
 shot="WIDE and low, three quarter front, eye about 1.1 m, a wide lens, the sweeper filling two thirds of the frame",
 world="exterior, bright v2explainer morning, navy tinted asphalt, green verge, San Antonio far off",seat="the open sky over the hopper",
 tech="Kit: street_sweeper, CH.flag for the ring, ramp_detector in the soft near foreground or on the shoulder, exactly FIG.test_ramps roadside delineator posts along the ramp edge, shrub, streetlight, city_skyline",
 why="The reveal of the cover's shadow, and it is funny because it is so harmless.",data=('test_ramps','count of roadside delineator posts along the ramp, read from FIG.test_ramps'),acc=True,
 beat="The punch line. The menace on the ramp was the crew cleaning it.",job="Answers the cover and explains why the alarms were a problem.",
 notes="This is the showstopper. The joke is on the sensor, never on the driver. Exactly ten posts and all ten visible.",
 depth=dict(camera='exterior',eye=1.1,horizon=0.62),neigh="a white street sweeper coming up the ramp at the lens under morning sky, ringed in lime"),
dict(n=5,layout='FIGURE_SCALE',kick='Before the AI',hook="Meet the ramp sensor's usual suspects",dek="Those 97 radar detections came before the AI. 50 percent were other vehicles and 39 percent real wrong-way drivers. 8 percent were false calls. 3 percent were pedestrians, bicyclists and animals.",claims='c21 c25 c26 c27 c28 c29',nums=[('97','test_alerts'),('50','share_other_vehicles'),('39','share_real'),('8','share_false'),('3','share_animals_people')],
 subj="a lineup wall of painted block with short white height ticks beside each column, four painted columns whose heights are the four shares, a street sweeper in front of the tallest, a sedan at the next, an empty spot at the third, a bicycle with a grackle on its saddle at the shortest",
 big="the lineup_wall, painted block with raked joints and a gloss sheen under a hard top key, four glossy painted columns, contact shadows on a scuffed concrete floor",
 shot="WIDE and straight on at 1.5 m, a longer lens, the whole wall across the frame",
 world="interior or studio stage with a hard overhead key, the wall in one strong blue, columns in coral, teal, yellow and violet",seat="across the top of the wall above the columns",
 tech="Kit: lineup_wall, street_sweeper, sedan, bicycle, grackle, CH.flag rings on the floor under each. Column height is share times one constant in metres, all four from FIG. The long ticks are one per ten percent",
 why="A lineup is what a sensor does. It points at whoever is standing there.",data=('share_other_vehicles','height of the four painted columns, metres per percent from one constant, read from the four FIG shares'),acc=True,
 beat="The whole test on one wall. Half of the suspects were innocent traffic.",job="Shows the four shares of what the radar caught before the AI.",
 notes="The columns must be tall, near and bold, never thin bars in a flat chart. The empty spot is empty on purpose. DOM labels 50%, 39%, 8% and 3% sit at the head of each column. People are never suspects here.",
 labels=['50%','39%','8%','3%'],
 depth=dict(camera='interior',eye=1.5,horizon=0.6),neigh="a lineup wall ruled for height with four columns, a sweeper, a sedan, an empty spot and a bicycle with a bird"),
dict(n=6,layout='SPLIT_HORIZON',kick='Why it exists',hook="Why San Antonio watches its ramps",dek="An intoxicated wrong-way driver killed San Antonio Police Officer Stephanie Brown in March 2011. Officer Brown was answering a 911 call. The program began after.",claims='c12',nums=[],
 subj="first light over a freeway, a white patrol car parked quietly on the shoulder at the foot of an exit ramp, seen from behind its right quarter, the empty ramp climbing away to a red WRONG WAY sign, nobody in the frame",
 big="the patrol_car, white enamel with dew beads and road dust on the sills, a rose rim from the dawn, tyres in contact on the shoulder",
 shot="WIDE and calm, eye 1.6 m, the car and officer large at one side, the empty ramp rising to the light",
 world="exterior, dawn, a peach and rose band under deep blue, lamps still lit, every colour clean and full",seat="the deep blue upper sky",
 tech="Kit: patrol_car, person role official pose look_up, highway or road, streetlight, city_skyline san_antonio, TXT.V2_WORLD tuned to dawn",
 why="A quiet car and a clear ramp give the officer dignity without a crash, a wreath or a tear.",data=None,acc=False,
 beat="The stakes, said once and plainly. The deck stops smiling here.",job="Says why anybody watches the ramps at all.",
 notes="No crash, no wreck, no flowers, no memorial, no portrait. The figure is an officer of today and no real person. The light bar is dark or barely lit. No joke anywhere in this frame.",
 depth=dict(camera='exterior',eye=1.6,horizon=0.55),neigh="a patrol car and an officer at the foot of an empty ramp at dawn, quiet"),
dict(n=7,layout='OBJECT_AND_CAPTION',kick='The change',hook="Now AI takes a second look",dek="Within the past two years TxDOT's program began using AI in video processing. The aim is to set aside anything that isn't a wrong-way driver before an alert goes out.",claims='c10',nums=[],
 subj="from high on the detector pole, over the shoulder of the camera housing, the same street sweeper passing below on the ramp with no lime ring round it",
 big="the camera housing of the ramp_detector huge in the near corner, white enamel, sunshield, glass eye, cable, with the sweeper below it",
 shot="AERIAL, eye about 5 m, just behind and above the camera head looking down the ramp",
 world="exterior, the same bright morning from above, a freeway interchange, a precast retaining wall outside the curve, a concrete barrier inside it, the freeway crossing far behind and an unlit WRONG WAY sign on the shoulder",seat="the empty paved apron inside the curve",
 tech="Kit: ramp_detector at macro scale, street_sweeper, wrong_way_sign, live_oak, a swept retaining wall and barrier, road markings as real raised paint. No accent anywhere",
 why="We stand where the machine stands and see that it is only the sweeper.",data=None,acc=False,
 beat="The turn. The same sweeper goes by and nobody sounds an alarm.",job="Says what the AI is for.",
 notes="No lime anywhere, and that absence is the point. Nothing in the art may claim the AI works perfectly. No lens glow, no brain, no circuit pictures.",
 depth=dict(camera='exterior',eye=5.0,horizon=0.95),neigh="looking down from the detector pole past the camera head at the sweeper, no ring"),
dict(n=8,layout='CLOSE_CROP',kick='The people',hook="The study said a person must check",dek="A January 2024 study said staff must review each event before a response begins. Wrong-way events usually come at night, especially after bars close at 2:00 a.m.",claims='c13 c37',nums=[('2:00','closing_hour'),('2024','study_year')],
 subj="a traffic center operator's forearm and hand coming in from the lower right, resting on a printed camera still of the sweeper with a solid lime ring round it, a warm desk lamp over the desk, dim cool screens and a big wall clock behind reading two o'clock",
 big="the hand and lamp lit cuff on the glossy print, the lime ring round the sweeper large under the fingers, with a mug, a pen and a radio on warm wood",
 shot="CLOSE, from the operator's own seat looking down and across the desk to the wall, eye about 1.35 m",
 world="interior at night but full of colour, violet and teal walls, a warm desk lamp against cool screen light, never a black room",seat="the coloured wall beside the clock",
 tech="Kit: person role worker or official pose sit_read with hands, monitor, desk, office_chair, wall_clock with { hour: FIG.closing_hour, minute: FIG.closing_minute }",
 why="A hand on the picture is a person deciding, and the clock says when.",data=('closing_hour','angle of the wall clock hands, read from FIG.closing_hour and FIG.closing_minute'),acc=False,
 beat="Somebody is awake. The machine points, a person decides.",job="Keeps the human in the story and says when it happens.",
 notes="No head, face or back of a head: the hand on the print is the person. The clock is large enough to read at 432 px. Screens are never legible.",
 depth=dict(camera='interior',eye=1.25,horizon=0.45),neigh="a hand on a printed alert under a desk lamp at two in the morning, a big wall clock"),
dict(n=9,layout='DOCUMENT',kick='Still not public',hook="No count since the AI went in",dek="TxDOT's pages say the AI reduces false alerts. They give no rate and no number of ramps using it. The full drawer holds the old radar test's 97 detections. The AI's drawer is empty.",claims='c19 c25',nums=[('97','test_alerts')],
 subj="two steel card drawers pulled out side by side toward the lens, one packed with exactly 97 upright cards, the other open and completely empty",
 big="the pair of index_drawer drawers, blue enamel worn bright at the edges, chrome pulls, manila card edges, a bare scratched steel floor in the empty one, window light and cast shadow",
 shot="CLOSE, raked from above and in front, about 40 degrees down, both drawers running out of the bottom of the frame",
 world="studio or a warm wooden counter in window light, a leaf shadow across it",seat="the counter or cabinet face above the drawers",
 tech="Kit: index_drawer with count FIG.test_alerts and index_drawer with count 0, set in a cabinet front you build round them. Macro textures on card edges",
 why="An empty drawer beside a full one is what a missing number looks like.",data=('test_alerts','count of upright cards in the full drawer, read from FIG.test_alerts'),acc=False,
 beat="The open question. The old drawer is full and the new one is empty.",job="Says what isn't public, plainly, and leaves the reader wanting it.",
 notes="The empty drawer must be as large as the full one and closer to the lens. No lime. No text on the labels.",
 depth=dict(camera='interior',eye=0.6,horizon=0.95),neigh="two blue steel card drawers close up, one packed, one empty"),
]
#SYNC the fixed copy wins over the plan's early drafts, and each rect is the drawn subject
import os
if os.path.exists('out/2026-12-28/copy.json'):
    _C=json.load(open('out/2026-12-28/copy.json'))['slides']
    for _s in S:
        _c=_C['S%d'%_s['n']]; _s['hook'],_s['dek'],_s['kick'],_s['claims']=_c['headline'],_c['body'],_c['kicker'],_c['cite']
RECT={9:[0,540,900,660],6:[400,520,680,660],3:[20,180,1060,650],4:[0,520,1080,830],8:[80,580,1000,770]}
for _s in S: _s['acc']=_s['n'] in (4,5,8)

if __name__=='__main__':
    D='runs/carousel/2026-12-28/'
    o=[f"""# Storyboard, December 28th, 2026 (BESPOKE, LOOK V2, tone explainer)

Item: tx-2026-0447. Claims: out/2026-12-28/claims.json. Figures: out/2026-12-28/figures.json.
Chassis (spine): assets/js/deck/2026-12-28-rampwatch-bespoke.js

## Synthesis
Base treatment: surprise (mistaken identity), with its lineup wall, its sweeper and its accent. Grafted from evidence: the cover's shadow whose owner is held until frame 4, the 227 sign blanks, the full and the empty card drawer. Grafted from human: the operator's hand on the alert at two in the morning and the quiet patrol car. New in the room: the balance with 15 signs against one detector, and ten roadside posts for the ten test ramps.
Declined: cards sorted face down by the AI (it would print the older test as the AI's result), a phone alert frame (tested, not live), the 117 apprehensions (the count matches the 117 ramps by chance and would confuse), an empty lineup room as the close (too near frame 5).

## Tone
explainer, bright and curious, with one quiet frame at dawn for Officer Stephanie Brown. The joke is on the sensor and never on a person.

## Accent
detector lime {A}. Meaning (copy word for word into every brief): {MEAN}

## Continuity devices
CONTINUITY: CAMERA_MOVE, MOTIF_EVOLUTION
(MOTIF_EVOLUTION is the sweeper: a shadow, a reveal, a suspect in a lineup, then only a sweeper again. CAMERA_MOVE starts below the sign, comes face to face with the sweeper and climbs to the detector's own eye.)
1. Detector lime recurs only as the ring round a flagged thing, on frames 4 and 5, on the printed alert on 8, and is missing on 7 on purpose.
2. The same white and blue sweeper on 1 (shadow), 4, 5 and 7.
3. One palette of cerulean, navy asphalt, sign red, caliche, mesquite green and broom gold.

### Palette

| token | hex | role |
|---|---|---|
| accent | {A} | only a thing the sensor flagged |
| asphalt | #33467E | the ramp |
| sign red | #D3202F | the WRONG WAY sign |
| broom gold | #F2A63A | bristles, beacons |
| caliche | #EFDCB4 | concrete, ground |
| bluebonnet | #3F5FD0 | stripe, drawers |
| teal | #1BA7A4 | bicycle, walls |

## CRAFT PLAN
| slide | shot | largest object, and how it is modelled |
|---|---|---|"""]
    for s in S: o.append(f"| 0{s['n']} | {s['shot']} | {s['big']} |")
    o.append("\nShowstopper frame: 04, the street sweeper coming up the ramp in its lime ring, its depth made by the detector soft in the foreground, contact and cast shadow under it, and the ramp running back to a hazy horizon\nTonal arc: clear morning and red 01, sunny shop 02, one colour studio 03, bright morning 04, blue wall 05, dawn 06, morning from above 07, violet night office 08, warm counter 09\n\nVALUE CUT: frame 6, the deck leaves the bright lineup for a quiet dawn.\n\n## SLIDE DOSSIERS\n")
    for s in S:
        d=s['depth']; first=s['subj'][:150]
        L=["```yaml",f"slide: {s['n']}",f"layout: {s['layout']}","primary_image:",f"  subject: {json.dumps(s['subj'])}","  rect:",*[f"  - {v}" for v in RECT.get(s['n'],[0,0,1080,1350])],"  bleeds:",*(lambda r:[f"  - {e}" for e,c in (("top",r[1]<=0),("left",r[0]<=0),("right",r[0]+r[2]>=1080),("bottom",r[1]+r[3]>=1350)) if c] or ["  []"])(RECT.get(s['n'],[0,0,1080,1350])),
        "accent: "+(f"'{A}'" if s['acc'] else 'none'),f"claims: [{', '.join(s['claims'].split())}]","type:",f"  hook: {json.dumps(s['hook'])}",f"  dek: {json.dumps(s['dek'])}",f"job: {json.dumps(s['job'])}"]
        L+= ["numerals: []"] if not s['nums'] else ["numerals:"]+[x for v,k in s['nums'] for x in (f"- value: {json.dumps(v)}",f"  value_from: figures.{k}")]
        L+=["composition:","  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).",
        f"  bands: {json.dumps('Top third, the setting with real tone and light, and the type where the seat falls ('+s['seat']+'). Middle third, '+first+'. Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge.')}",
        f"  focal: {json.dumps(first)}","art:","  technique: txthree",f"  why_this_technique: {json.dumps(s['why'])}","  palette: explainer tone, San Antonio in clear morning, lime only on a thing the sensor flagged","  value_structure: LOOK V2 explainer, shadows lean navy, no near black field, the subject at least half the frame.","verbatim: []","acceptance:",
        f"- {json.dumps('the headline reads '+chr(39)+s['hook']+chr(39))}",f"- {json.dumps('the largest object is present and modelled with material and contact at 432 px: '+s['big'])}","- the "+["wrong way sign","pair of blank stacks","beam balance","street sweeper","lineup wall","patrol car with its officer","camera housing","operator","pair of card drawers"][s["n"]-1]+" owns at least a third of the frame height","- the type is seated with CH.seat where the picture left quiet, never on a plate","- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words","depth:",f"  camera: {d['camera']}",f"  eye: {d['eye']}",f"  horizon: {d['horizon']}","  cues:"]
        L+=["  - CAST_SHADOW","  - OCCLUSION","  - RELATIVE_SIZE"]+(["  - LINEAR_PERSPECTIVE","  - AERIAL"] if d['camera']=='exterior' else ["  - FORM_SHADING"])
        if s['data']: L+=["data_in_art:",f"  figure: {s['data'][0]}",f"  drives: {json.dumps(s['data'][1])}"]
        L+=["```",""]; o.append("\n".join(L))
    t="\n".join(o)
    for p in (D,'out/2026-12-28/'):
        open(p+'storyboard.md','w').write(t)
        json.dump({"hex":A,"name":"detector_lime","meaning":MEAN,"frames":[s['n'] for s in S if s['acc']]},open(p+'accent.json','w'))
        json.dump({"hardest_frame":5,"visual_argument":"A sensor that can't tell a street sweeper from a wrong-way driver is a case of mistaken identity, so the deck hides the culprit in a shadow, unmasks it, runs a lineup, shows the AI looking again and ends on an empty drawer where the new count should be.","build_risk":"The sweeper must read as a sweeper and never a box truck, the lineup's columns must be bold and true to the shares, and the operator needs a real face at 432 px.","distinct_from_recent":"December 23rd was a microscope and slides, December 25th a rural clinic, December 26th a Gulf shore of concrete, December 27th a pool, a quilt and street lamps at dusk. This deck is a freeway ramp in morning light, a sign shop, a balance, a lineup wall, a patrol car at dawn, a night console and two card drawers."},open(p+'art_plan.json','w'))
        json.dump([],open(D+'social_feedback.json','w'))
