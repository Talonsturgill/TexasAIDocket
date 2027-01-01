import json, yaml, textwrap
from pathlib import Path
O=Path('out/2026-12-31'); ACC='#FF5A1F'; MEAN='the line that says a patient must be told'
CH='assets/js/deck/2026-12-31-rideback-bespoke.js'
S=[
dict(n=1,layout='FULL_BLEED',kick='Texas ambulances',shot='MEDIUM',h='AI in the ambulance. Will anyone tell you?',
 d="AI can already read a heart tracing. Texas health officials just proposed what ambulance services should do when it helps treat you. Drawn to illustrate.",claims=['c5','c38','c40'],
 subj='the back of an ambulance seen from just behind it on a ranch road at first light, both rear doors swung open, the patient compartment glowing warm inside, an empty cot with a rumpled blanket just inside, a heart monitor turned so only its glow shows on the cabinet',
 why='Everyone can picture looking up into the open back of an ambulance. The screen they can not see is the question.',
 cam='eye 1.15 m, three metres behind the step, slightly right of centre, lens about 35 mm equivalent, looking a little up, the ambulance filling the frame width and running off one side',
 world='exterior, blue hour turning to cerulean morning, big clean sky with a peach seam at the horizon, caliche road, live oaks far behind',
 obj='the ambulance rear with its open doors: glossy white panels with a cobalt stripe, hinges, paddle handles, tread plate step, warm light spilling out onto the step and the caliche, soft contact shadow under the tyres',
 build="K.make('ambulance',{doors:0.9,lights:false}) turned so its rear (-z) faces the lens, K.make('ambulance_cot',{back:45}) inside at userData.bay.y, K.make('field_monitor') on the bench turned away, K.make('live_oak') far",
 seat='the sky above the roof line, or the open sky beside the box',note='No accent on this frame: nothing has been answered yet. Nobody in it. No words or emblem on the ambulance. The warm inside against the cool outside is the picture.',
 dcam='exterior',eye=1.15,hor=.55),
dict(n=2,layout='FIGURE_SCALE',kick='State law',shot='MACRO',h='State law already says you must be told',
 d="If AI is used in your care, the provider has to tell you you're interacting with it. That took effect a year ago. Each tick on the band is one day.",claims=['c16','c17','c19'],
 subj='a hospital style wristband unrolled and looping across rumpled white linen, an orange line printed along its whole length, 365 fine raised ticks along that line like a ruler',
 why='A wristband is the one thing every patient takes home, so the law becomes something already on your wrist.',
 cam='a few centimetres off the sheet, raked low along the band, the near loop huge and sharp, the far end softening',
 world='a bright bed by a window, white linen with cerulean shade, sun raking from one side',
 obj='the band itself, thick glossy translucent vinyl about 25 mm wide with rounded edges, a blank white label patch with grey bars, a snap closure, ticks standing proud and casting tiny shadows, real linen folds under it',
 build='Build the band in the slide as a swept ribbon with thickness along a curve that doubles back in two or three big sweeps so all the ticks fit and the near ones are large. Instance FIG.law_days ticks along it. The orange line runs the length of the strap under the ticks. K.make("patient_wristband") shows the material and snap detail.',
 seat='the quiet linen in the lower left or lower third',note='Exactly FIG.law_days ticks. No blood, no arm. The orange is the line on the band and nothing else.',
 fig=('law_days','count of raised ticks along the band, from FIG.law_days'),nums=[('365','law_days')],dcam='macro',eye=.05,hor=.3),
dict(n=3,layout='SPLIT_HORIZON',kick='How soon',shot='CLOSE',h='In an emergency, telling you can wait',
 d="Normally it's due by the date your care starts. In an emergency the law says as soon as reasonably possible. The state's new line says as soon as possible after the response.",claims=['c18','c6'],
 subj="what a patient sees lying on the cot inside a moving ambulance: the blanket rising over two knees, a wristband with an orange line lying on it, and past the foot of the cot the two rear door windows full of a highway falling away in the morning",
 why='You have been in this spot or can imagine it. The road runs away behind you and the telling comes later.',
 cam='the patient\'s own eye, 1.1 m up at the head of the cot, looking toward the rear doors, wide lens, symmetrical but slightly rolled',
 world='interior of the patient compartment, warm ceiling light and cerulean daylight through the rear glass, cabinets along both walls, grab rail overhead',
 obj='the blanket over the knees, thick woven mint wool with deep folds and a stitched hem worn soft at the edge, warm ceiling light on top and indigo shadow in the folds, in contact with the steel cot rails',
 build="K.make('ambulance_cot',{back:45}) from its head end, with the blanket, and a compartment built close around the lens: two door panels with rounded windows, cabinets, ceiling light strips, grab rail. Outside, a real K.make('road') on TXT.ground with TXT.sky so the glass shows a true place. The ambulance kit's own interior is small, so build the near compartment at true scale in the slide.",
 seat='the dark blue ceiling or the quiet upper wall between lights, or the blanket',note='No body part except the blanket shape. No distress. The orange is only the line on the wristband.',
 dcam='interior',eye=1.1,hor=.45),
dict(n=4,layout='GRID',kick='What AI can read',shot='CLOSE',h='In one study, AI caught more heart attacks',
 d="One heart tracing AI raised the catch rate from 71 to 92 percent in more than 1,032 hospital patients. False alarms fell. Each clipped pad is one percent.",claims=['c38','c39'],
 subj='two sheets of round stick on heart monitor pads, 100 pads each in ten rows of ten, with bright snap leads clipped on 71 pads of the first sheet and 92 pads of the second',
 why='These are the actual stickers that go on your chest for a heart tracing, so the score is counted in the thing itself.',
 cam='three quarter view from above at about 50 degrees, the two sheets filling the frame and running off the edges, near pads thumb sized',
 world='a saturated cerulean studio sweep or steel tray with a big soft window light, crisp small shadows',
 obj='the pads: white foam discs with a soft edge, a clear gel ring and a silver snap stud, and glossy coloured snap clips with short coiled wires clicked on the counted ones',
 build='Instance the pads. Two sheets of 100 with clear separation, so the bare ones in each read as one block. Counted clips in one strong cobalt or yellow, never orange. Order the clips row by row so the eye compares 71 with 92.',
 seat='a calm band of the sweep above or between the sheets',labels=['Without AI, 71','With AI, 92'],note='Exactly FIG.caught_before clips on one sheet and FIG.caught_with on the other. The label pills name each sheet. Never say or show that a Texas ambulance uses it.',
 fig=('caught_with','count of clipped pads on the second sheet of 100, from FIG.caught_with, beside FIG.caught_before on the first'),nums=[('71','caught_before'),('92','caught_with'),('1,032','patients')],dcam='studio',eye=.6,hor=.1),
dict(n=5,layout='DOCUMENT',kick='The new line',shot='CLOSE',h='Now one line would put it in writing',
 d="The state proposes adding a policy for telling patients about AI to the papers for an ambulance service license. It's the last of 31 items.",claims=['c5','c7','c1'],
 subj='a very fat license application packet standing open like a fan on an ambulance station desk, 31 index tabs stepping down its edge, only the last tab orange',
 why='The whole rule is one tab in a thick file, and you can see exactly how small it is.',
 cam='low and close from the tab side, the stack towering, the orange tab nearest the lens',
 world='an ambulance station bay in the morning, the big bay door open behind with sun and a soft cerulean ambulance shape out of focus',
 obj='the packet: hundreds of cream leaves with worn edges between 31 stiff tab dividers, a heavy steel binder clip or ring binding, thick tabs with rounded corners in blues and creams, the last tab orange and largest to the lens',
 build='Build the packet in the slide from curved leaves, never one slab. FIG.list_items tabs, staggered so each can be counted. The last is orange with CH.accentMat or a lit orange plastic.',
 seat='the sunlit wall or bay opening above the packet',note='Exactly FIG.list_items tabs, one orange. Pages carry grey bars only.',
 fig=('list_items','count of index tabs on the packet, from FIG.list_items, the last one in the accent'),nums=[('31','list_items')],dcam='interior',eye=.35,hor=.5),
dict(n=6,layout='FIGURE_SCALE',kick='How big this is',shot='AERIAL',h='Texas counts 745 EMS providers',
 d="By the state's count, EMS gets dispatched somewhere in Texas every 8.4 seconds. Each toy ambulance is one provider.",claims=['c32','c34'],
 subj='745 little white die cast ambulances parked nose to tail inside the raised outline of Texas on a cobalt play mat, seen from high above with long morning shadows',
 why='The state filled with ambulances is one glance and it is a true count.',
 cam='high above at 65 to 75 degrees, slightly tilted so the toys keep their sides and shadows, Texas filling the frame width',
 world='a sunlit floor or tabletop, saturated cobalt felt or painted wood, warm key from the left',
 obj='the packed toy ambulances: glossy white bodies, cobalt stripe, tiny black tyres, clear gaps and crisp shadows, inside a raised golden wood or sand coloured Texas',
 build='Instance a low detail toy (body, cab, windows, stripe, wheels) FIG.providers times at points packed inside TXGeo\'s Texas outline, rows that follow the shape. Count them in code and throw if the count is wrong.',
 seat='the open mat at the upper right or lower left, outside the Panhandle',note='Exactly FIG.providers toys. They stand for a statewide count and not for locations, so pack evenly and never cluster by city. No orange.',
 fig=('providers','count of toy ambulances packed inside the Texas outline, from FIG.providers'),nums=[('745','providers'),('8.4','dispatch_seconds')],dcam='aerial',eye=3.2,hor=0),
dict(n=7,layout='DIAGRAM',kick='The next paragraph',shot='MEDIUM',h='The next paragraph lets these six skip it',
 d="As printed, the list doesn't apply to license renewals or to cities, counties, emergency services districts, hospitals and volunteer groups. The state law itself doesn't change.",claims=['c9','c8','c17'],
 subj='a wooden key board on a painted brick station wall with seven big brass hooks and seven ambulance keys, six hanging bare and only one wearing an orange tag',
 why='Seven sets of keys, one tag. Anyone can see who carries the paperwork and who does not.',
 cam='straight enough to compare, turned about 20 degrees, close so each key is hand sized, the board running past the frame edges',
 world='an ambulance station hallway in raking morning sun from a window, painted brick in teal and cream',
 obj='the keys: big toothed steel and brass vehicle keys with coloured rubber heads on split rings, hanging from turned brass hooks, each throwing its own shadow on varnished oak, one with a thick orange tag on a beaded chain',
 build='Two rows, four over three, with room under each hook for its DOM pill label. FIG.keys_total hooks and keys, FIG.kinds_listed without a tag. Only the key labeled Other first licenses has the tag.',
 labels=['Renewals','Cities','Counties','Emergency districts','Hospitals','Volunteer groups','Other first licenses'],
 seat='the painted brick above the board',note='Exactly seven keys, six bare, one tagged. Labels sit under their own key and stay readable at 432 px. Never imply the law stops for the six.',
 fig=('kinds_listed','count of keys with no tag, from FIG.kinds_listed, beside one tagged key of FIG.keys_total'),nums=[],dcam='interior',eye=1.5,hor=.5),
dict(n=8,layout='OBJECT_AND_CAPTION',kick='Another rule',shot='MACRO',h='Behavior analysts have to ask first',
 d="The ambulance line is about telling you. A different Texas agency adopted a rule that takes effect January 15th. It requires a client's written consent before client data is used by AI.",claims=['c43','c44','c5'],
 subj='a closed laptop on a low clinic play table with a clipboard lying across its lid, a pen on the signature line, bright wooden blocks and a stacking ring toy around it',
 why='Paper on top, machine shut underneath. Nothing opens until the page is signed.',
 cam='close, at a child\'s eye height across the table top, the clipboard corner and pen huge and sharp',
 world='a sunny therapy playroom, buttercup and mint walls, a soft rug, big window light',
 obj='the clipboard and pen: pressed fibreboard with a worn edge, a sprung chrome clip, one cream page with grey bars and an empty signature line, a fat glossy pen, over the brushed metal lid of a closed laptop',
 build='Use the kit laptop if it has one that closes, else a thin rounded clamshell. Blocks in real painted wood with chipped edges.',
 seat='the sunlit wall above or the table front below',note='No orange: this rule is about consent and not the patient line. No letters on the blocks. Nobody in the room.',
 dcam='interior',eye=.75,hor=.6),
dict(n=9,layout='FULL_BLEED',kick='Your turn',shot='WIDE',h='Tell the state by February 1st',
 d="Comments close 31 days after the January 1st notice. Put Comments on Proposed Rule 26R019 in the subject line. Each fence post is one day.",claims=['c10','c46'],
 subj='a roadside mailbox standing big in the foreground with its flag up, a caliche road and a fence of 31 posts running away from it over a green rise, a small ambulance driving off into the morning',
 why='The ride is over and the last move belongs to the reader.',
 cam='low, eye 1 m, mailbox large at one side, the fence line running from beside it to a far point',
 world='exterior, wide Hill Country morning under a tall cerulean sky, gold grass, bluebonnet blue shadows',
 obj='the mailbox: a dented galvanized rural box on a weathered cedar post, red flag up, door just open on a white envelope, rust at the seams, tall grass at its foot',
 build="K.make('mailbox') for reference or build a larger dented one, FIG.window_days cedar posts with wire built so all can be counted in perspective (curve the line so far posts separate), K.make('ambulance') small on the road, K.make('live_oak')",
 seat='the tall sky',note='Exactly FIG.window_days posts. No orange anywhere, so keep the flag a deep red or cobalt. No writing on the box.',
 fig=('window_days','count of fence posts, from FIG.window_days'),nums=[('31','window_days')],dcam='exterior',eye=1.0,hor=.45),
]
ACCF=[2,3,5,7]
NAME={1:'ambulance',2:'band',3:'blanket',4:'pad sheet',5:'packet',6:'field of toy ambulances',7:'key board',8:'clipboard',9:'mailbox'}
if __name__=='__main__':
    json.dump({'hex':ACC,'name':'ember_orange','meaning':MEAN,'frames':ACCF},open(O/'accent.json','w'),indent=1)
    json.dump({'hardest_frame':6,'visual_argument':"You look up into the open back of an ambulance and ask whether anyone will tell you about the AI. The answer starts as an orange line on a wristband, rides with you on the cot, becomes one tab in a thick file, then hangs as a single tag on one key of seven. Two quiet objects, a clipboard on a shut laptop and a mailbox at a ranch road, hand the last move to the reader.",
     'build_risk':'Frame 6 must keep 745 toys as separate toys inside a Texas that reads at 432 px. Frame 2 must keep 365 ticks real. Frame 7 needs seven keys and seven labels readable on a phone.',
     'distinct_from_recent':'December 27th was a pool and street lamps, the 28th a freeway ramp, the 29th a reading room, the 30th a refinery. This deck is an ambulance, a wristband, a ride, electrode pads, a tabbed packet, a floor of toys, a key board, a playroom and a mailbox.'},open(O/'art_plan.json','w'),indent=1)
    L=[f"""# Storyboard, December 31st, 2026 (BESPOKE, LOOK V2, tone explainer)

Item: tx-2026-0464. Claims: out/2026-12-31/claims.json. Figures: out/2026-12-31/figures.json.
Chassis (spine): {CH}

## Synthesis
Base treatment: the patient's eye, with its wristband that carries the law, the cot view down the road and the electrode pads. Grafted from object: the open back step cover and the 745 toy ambulances inside Texas. Grafted from place: the ranch road, the station and the 31 fence posts at the close. New in the room: the key board with one tagged key of seven, in place of a lifted folder and a courthouse square.
Declined: a stopwatch and a wall clock (drawn December 28th), a ream of 365 sheets (sign blanks were stacked December 28th), glass jugs (a chart in a kitchen), a courthouse square of seven ambulances (too small to label on a phone), a chained gate (drawn December 26th).

## Tone
explainer, clear and bright. A plain question about a ride anyone could take, answered one object at a time.

## Accent
ember orange {ACC}. Meaning (copy word for word into every brief): {MEAN}

## Continuity devices
CONTINUITY: MOTIF_EVOLUTION, VALUE_ARC
(MOTIF_EVOLUTION is the orange line. None on the cover, then the line on a wristband, the same band on the blanket, one tab of 31, one tag of seven, then none once the deck turns to another rule and to the reader. VALUE_ARC runs from blue hour outside a lit ambulance to full morning on a ranch road.)
1. Orange appears only on {MEAN}, on 2, 3, 5 and 7.
2. The same white and cobalt ambulance is near on 1, around you on 3, a toy on 6 and small and leaving on 9.
3. One palette of cerulean, cobalt, peach, cream, mint and butter.

### Palette

| token | hex | role |
|---|---|---|
| accent | {ACC} | only {MEAN} |
| cerulean | #2F8FE0 | sky, sweep |
| cobalt | #1F56C4 | stripe, mat, shade |
| peach | #FFC68A | floors, horizon |
| cream | #F1EDE4 | paint, paper, linen |
| mint | #7FD6C2 | walls, blanket |
| butter | #FFD36A | light, toys |

## CRAFT PLAN
| slide | shot | largest object, and how it is modelled |
|---|---|---|"""]
    for s in S: L.append(f"| {s['n']:02d} | {s['shot']}, {s['cam']} | {s['obj']} |")
    L.append("""
Showstopper frame: 06, Texas filled with 745 toy ambulances, each with its own shadow, near ones with wheels and windows you can see
Tonal arc: blue hour with a warm open door 01, white linen morning 02, warm cabin and blue glass 03, cerulean tray 04, sunlit station 05, cobalt floor 06, teal brick 07, butter playroom 08, full morning 09

VALUE CUT: frame 7, the orange shrinks to one tag and the deck moves from counting to who is left out.

## SLIDE DOSSIERS
""")
    for s in S:
        d=dict(slide=s['n'],layout=s['layout'],primary_image=dict(subject=s['subj'],rect=[0,0,1080,1350],bleeds=['top','left','right','bottom']),accent=ACC if s['n'] in ACCF else 'none',claims=s['claims'],type=dict(hook=s['h'],dek=s['d']),job=s['why'],
          numerals=[dict(value=a,value_from='figures.'+b) for a,b in s.get('nums',[])])
        if 'fig' in s: d['data_in_art']=dict(figure=s['fig'][0],drives=s['fig'][1])
        d['composition']=dict(structure='BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).',bands=f"Top third, the setting with real tone and light and the type where the seat falls ({s['seat']}). Middle third, {s['subj'][:150]}. Bottom third, modelled ground or surface with contact shadow and grain to the frame edge.",focal=s['obj'])
        d['art']=dict(technique='txthree',why_this_technique=s['why'],palette='explainer tone, cerulean, cobalt, peach, cream and mint, orange only on '+MEAN,value_structure='LOOK V2 explainer, shadows lean indigo, no near black field, the subject at least half the frame.')
        d['verbatim']=[]
        acc=[f"the headline reads '{s['h']}'",f"the largest object is present and modelled with material and contact at 432 px, {s['subj'][:110]}",f"the {NAME[s['n']]} owns at least a third of the frame height, 190 px or more tall at 432 px wide",'the type is seated with CH.seat where the picture left quiet, never on a plate','no legible text, logo or brand mark is drawn in the art']
        if 'fig' in s: acc.append('a viewer can count it at full size: '+s['fig'][1])
        d['acceptance']=acc; d['risks']=[s['note']]
        d['depth']=dict(camera=s['dcam'],eye=s['eye'],horizon=s['hor'],cues=['CAST_SHADOW','OCCLUSION','RELATIVE_SIZE','FORM_SHADING'])
        L.append('```yaml\n'+yaml.safe_dump(d,sort_keys=False,width=100000,allow_unicode=True)+'```\n')
    (O/'storyboard.md').write_text('\n'.join(L))
