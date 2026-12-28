import re
import json,yaml,os
D='out/2026-12-27'; A='#4FC79A'; MEAN=json.load(open(D+'/accent.json'))['meaning']
S=[
dict(k="Parkland Health, Dallas",h="Who is watching the hospital's AI?",d="Parkland's board heard that 19 AI models are deployed. One ring in the pool for each. The empty chair is drawn to illustrate.",c="c5 c26",lay="FULL_BLEED",
 subj="a city swimming pool at dusk, exactly 19 bright pool_ring swim rings floating on lit turquoise water, and one tall lifeguard_chair standing empty over them",
 beat="Stop the thumb. A full pool and nobody in the guard chair. The question is asked and NOT answered.",job="Asks who checks a hospital's AI once it is on, and holds the answer.",
 shot="WIDE, eye 2.2 to 3 m from the shallow end or a corner, the chair near and tall, the rings running away across the water",
 big="the lifeguard_chair, white steel tube and warm slats under a red and white umbrella, coral dusk key, contact and long cast shadow on the pool deck",
 build="Kit: lifeguard_chair (empty), pool_ring from CH.RINGS colours. Build in your file: the pool, a real basin with tiled waterline, coping, painted lane lines on the floor seen THROUGH refracting turquoise water, underwater lights glowing, soft ripples and caustics, a warm ring reflection on the surface. Beyond it a low fence, trees or roofs against the sunset.",
 seat="the sky above the pool, top left or top centre",hard="All 19 rings in frame, none hidden, counted in code. No green ring: green is the accent and it is not on this frame. No person anywhere.",fig="models",drv="count of pool_ring instances floating, read from FIG.models",tech="txthree",why="A pool with no guard is a danger everybody already understands without words.",depth="exterior",cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE","LINEAR_PERSPECTIVE","AERIAL"],eye=2.4,hor=0.35),
dict(k="The scale",h="About 34.9 million AI predictions",d="That is the figure Parkland's board heard on October 28th. Each patch in the quilt stands for 100,000 of them.",c="c5",lay="FULL_BLEED",
 subj="a bright hand sewn patchwork quilt of exactly 349 small puffed patches running away over a bed, the last patch half sewn with the needle still in it, a thread spool and a tomato pincushion at the working edge",
 beat="The size of it. One look says a lot of answers, made one at a time.",job="Turns a number nobody can feel into something a reader could count.",
 shot="LOW and RAKED across the quilt from its unfinished near edge, the patches running back into soft focus",
 big="the quilt, cotton patches in many Texas prints with puffed batting, sewn seams, stitching in rows, folds and a turned back corner, raking light so every patch has a lit edge and a shaded edge",
 build="TXBENCH.relief is a good fit (measured heights, distinct cloth materials, cast shadows), or txthree with real displaced geometry. 349 is not a rectangle: lay it 19 by 18 or 20 by 17 with a part row, so the unfinished last row is honest. The needle, thread and pincushion are modelled.",
 seat="a plain folded back backing cloth or a wide unfinished border at the top or bottom, one quiet colour",hard="Exactly 349 patches exist, asserted in code, and every one is in frame or honestly cropped by the edge with the count still true. No accent green on any patch. Never a flat grid of rectangles: it must read as cloth at 432 px.",fig="patches",drv="count of quilt patches, read from FIG.patches",tech="txbench relief",why="A quilt is a big thing made of many small decisions, and a Texas house has one.",depth="orthographic_relief",cues=["FORM_SHADING","CAST_SHADOW","OCCLUSION"],eye=2.0,hor=0.0),
dict(k="The change",h="Then an update changed the answers",d="A vendor's software update altered what one algorithm was putting out. The published accounts don't name the tool.",c="c6 c8",lay="DIAGRAM",
 subj="a row of street lamps down a Dallas neighbourhood street at blue dusk, all burning warm except one that has turned signal green",
 beat="Something changed and nothing announced it. One light is a different colour.",job="Shows the fault: an output that is different after an update, with no alarm.",
 shot="WIDE, long lens (a 90 to 140 mm look) at lamp height so the heads stack close and large in the frame, one of the nearest is the green one",
 big="the nearest cobra head streetlight, galvanized arm, glass lens and a visible pool of light, spangled steel with grime, glow and falloff",
 build="Kit: streetlight, ranch_house, two_story_house, live_oak, sedan. Show FEWER THAN TEN lamps, never 19: the record does not say the changed tool is one of the 19, so the picture may not either. Exactly FIG.altered_tools lamp burns CH.ACCENT, its pool of light on the street too.",
 seat="the dusk sky at the top or the side the arms leave open",hard="Exactly one green lamp, nothing else green (trees and lawns go blue violet in the dusk). Warm lamps must read as lit, with glow and pools. Not 19 lamps.",fig="altered_tools",drv="count of lamps burning in the accent, read from FIG.altered_tools",tech="txthree",why="Nobody looks at a streetlight until one burns the wrong colour.",depth="exterior",cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE","LINEAR_PERSPECTIVE","AERIAL"],eye=6,hor=0.55,acc=1),
dict(k="The catch",h="Parkland's own checks caught it",d="Its monitoring flagged the shift and a review found a real problem. Each lit window is one of its 983 licensed beds.",c="c1 c6 c8 c9",lay="FIGURE_SCALE",
 subj="a lifeguard seen from behind and below, up in the lifeguard_chair, turned to watch the water, with a hospital tower beyond whose windows are lit, exactly 983 of them",
 beat="The answer to the cover. The chair is not empty. A person is looking.",job="Answers the cover's question: people were watching.",
 shot="MEDIUM, low from behind the chair, the guard large against the sunset, the lit tower across the background",
 big="the lifeguard, a kit person in a red guard shirt and shorts or trousers, a wide sun hat or visor and a whistle cord, rim lit by the coral sun, hands and pose clearly alert",
 build="Kit: lifeguard_chair (umbrella null or closed so the guard is clear), person with role resident (not worker, no vest, no hard hat), pose point or sit_drive with hands placed, sat at the chair's seat height (the seat is at y 1.93; a sit pose's chair height is about 0.47 so lift the person about 1.45). The tower is a generic slab you build with exactly FIG.beds small emissive windows (InstancedMesh, count asserted), never a likeness of the real hospital and with no sign.",
 seat="the sunset sky beside the guard",hard="983 window instances asserted in code. The guard must read as a lifeguard at 432 px. A different camera, light and crop from frame 1: no wide pool, no rings.",fig="beds",drv="count of lit windows in the tower, read from FIG.beds",tech="txthree",why="One person leaning forward says watching faster than any screen of charts.",depth="exterior",cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE","AERIAL"],eye=1.4,hor=0.8),
dict(k="The fix",h="They switched it off and fixed it",d="Parkland temporarily suspended the tool, consulted the developer and made a fix. Then it turned the tool back on.",c="c7 c10",lay="OBJECT_AND_CAPTION",
 subj="an open breaker panel on a painted brick garage wall, a single column of breakers, one thrown to off with a green tag tied to it, the rest on",
 beat="They could turn it off, and they did.",job="Shows the action: one tool off, everything else kept running.",
 shot="CLOSE, eye level, three quarter from the left, the panel large",
 big="the breaker panel, powder coated steel with a satin sheen and scuffed worn edges under a warm raking window light, its door open on the hinge, black moulded plastic toggles with real throw, screws and copper glimpsed, a contact shadow on the brick",
 build="Build the panel in your file at true scale (0.36 by 0.75 m). Exactly FIG.suspended_tools breaker is thrown to off, and it alone carries the accent: a CH.ACCENT tag tied on with string and its toggle. Do NOT draw 19 breakers (say 12 or 24). The wall is a saturated painted colour, coral, teal or violet, with real brick relief.",
 seat="the painted wall beside or above the panel",hard="No legible text on tags or labels. One breaker off, asserted.",fig="suspended_tools",drv="count of breakers thrown off, read from FIG.suspended_tools",tech="txthree",why="Everybody has thrown a breaker. It says off, safely, and back on later.",depth="interior",cues=["CAST_SHADOW","OCCLUSION","FORM_SHADING"],eye=1.5,hor=0.5,acc=1),
dict(k="A second catch",h="Built for adults, then used on a child",d="A tool flags patients at risk of getting worse. Monitoring showed it had been used on a patient younger than the ages it was tested for.",c="c11 c12 c13 c14",lay="CLOSE_CROP",
 subj="a small child's bare legs standing in a grown up's enormous cowboy boots on a sunlit wooden porch, cropped above the knee",
 beat="Wrong size. A smile first and then the point lands.",job="Makes 'validated on adults, used on a child' instantly visible.",
 shot="CLOSE, camera 0.25 m off the boards, the boots huge, crop at mid thigh so there is no face",
 big="the pair of cowboy boots, tooled leather with stitched shafts, pull straps, stacked heels and pointed toes, creased vamps, dusty welt, warm low key and long shadow down the boards",
 build="Build the boots properly: lofted foot and shaft, welt, heel stack, stitch rows as real geometry, pull straps. The accent is the boots' stitched inlay on the shaft (the tool, built for adults), under eight percent of the frame. The child's legs are slim with small knees, sunk into shafts far too wide, a hem of shorts at the top edge. Porch boards with gaps, nail heads and grain, a house wall or yard in soft colour behind.",
 seat="the porch wall or soft yard to one side or above",hard="Must read as a CHILD in adult boots at 432 px: the legs under a third of the shaft's width. No face, no injury, nothing sad. Accent green nowhere but the boots.",fig=None,drv=None,tech="txthree",why="Every parent has this photo, and it explains validated for adults with no words.",depth="exterior",cues=["CAST_SHADOW","OCCLUSION","FORM_SHADING","RELATIVE_SIZE"],eye=0.25,hor=0.5,acc=1),
dict(k="The recheck",h="They rechecked it for kids. It worked.",d="Parkland stopped using the tool on children first. After it checked out for them, staff were trained again.",c="c15 c16 c17",lay="SPLIT_HORIZON",
 subj="a school crossing in bright low sun with the school behind it, a crossing guard holding up a paddle while two children cross, long shadows across white bars and brick red paving",
 beat="Relief. A grown up stopped the traffic, looked, and then let them cross.",job="Shows the check done in the right order: stop, check, then go.",
 shot="WIDE and raised, looking down on the crossing with the horizon in frame, the school and its trees behind, the stopped cars at both edges",
 big="the crosswalk with the three figures on it, thick thermoplastic bars with worn edges on sun warmed asphalt, the guard in an orange vest with a paddle, two children with bright backpacks, long violet shadows",
 build="Kit: crosswalk or pavement_bar, road, person (the guard), child (chassis model, `tall` 1.15 and 1.3, which keeps adult proportions, so give each a big bright backpack, short trousers and a cap), school_bus or sedan stopped at the line, live_oak shadow. The paddle is a blank octagon in red, no text.",
 seat="the open asphalt or the lawn on one side, a wide quiet area",hard="The children must read as children: half the guard's height and backpacks. No accent green on this frame, keep the lawn blue green or golden. Brighter than its neighbours.",fig=None,drv=None,tech="txthree",why="A crossing guard is the plain picture of stop, look, then go, for children.",depth="exterior",cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE"],eye=11,hor=0.0),
dict(k="The policy",h="The board backed a conservative approach",d="The vote on September 23rd was unanimous. The plan runs five fiscal years, 2027 through 2031. It promises \"a conservative approach to evaluation, deployment and monitoring of AI solutions.\"",c="c2 c3 c25",lay="DOCUMENT",
 subj="a thick bound plan lying open on a walnut boardroom table, five coloured tab dividers fanned from its edge, one for each fiscal year, a red rescue whistle on its cord marking the page",
 beat="It is written down now, for five years.",job="Names the decision on the record: a board vote and a written plan.",
 shot="MACRO, low across the table, shallow focus, the five tabs rising toward the lens",
 big="the bound plan, coated cover, thick block of paper with visible sheets, five saturated tab dividers, low window key raking the page edges, reflection in the walnut",
 build="Exactly FIG.plan_years tabs, asserted, each a distinct saturated colour (not the accent green). Greeked lines only on the page, no legible text in the art. Walnut with grain and a satin lacquer reflection, a soft coloured room behind (violet or coral wall, a window's light), never grey.",
 seat="the quiet wall behind the table, upper half",hard="Five tabs countable at 432 px. The verbatim quote is DOM type only.",fig="plan_years",drv="count of tab dividers, read from FIG.plan_years",tech="txthree",why="Tabs are how a five year plan looks on a real table.",depth="interior",cues=["CAST_SHADOW","OCCLUSION","FORM_SHADING"],eye=0.9,hor=0.4),
dict(k="Who pays",h="Donations helped pay for the watching",d="The authors say most hospitals like Parkland may lack the resources to catch a failure this quiet. The public may speak at Parkland's board meetings.",c="c6 c23 c27",lay="OBJECT_AND_CAPTION",
 subj="a big glass donation jar part full of folded bills and coins on a diner counter at dusk, one bill half in at the mouth, a red rescue whistle on a cord looped round its neck, a soft neon coffee cup in the street beyond the window",
 beat="The guard was paid for by a jar. What about the other hospitals.",job="The consequence, and one thing a reader can do.",
 shot="MEDIUM, counter height, the jar two thirds of the frame height and off centre, the street soft behind",
 big="the glass jar, thick rolled lip and base, real refraction and highlights, crumpled bills and coins inside pressing on the glass, a coral window key through it throwing a coloured caustic on the counter",
 build="Glass with thickness (MeshPhysicalMaterial transmission or layered shells), bills as curled sheets in soft green grey would clash with the accent, so tint them warm (coral light) or show mostly coins and folded paper. The whistle ties back to the guard. Counter in red laminate with a chrome edge. No legible denominations, no portrait, no text on the jar.",
 seat="the dusk window beside or above the jar",hard="It must read as a donation jar at 432 px: slot lid or open mouth with a bill half in. No accent green. The whistle visible.",fig=None,drv=None,tech="txthree",why="A jar on a counter is how a town pays for what no budget covers.",depth="interior",cues=["CAST_SHADOW","OCCLUSION","FORM_SHADING"],eye=1.2,hor=0.5),
]
# round 3 rebuilds: the plan of record follows the pictures that were built
OV={
#2 rebuild scored under the frame it replaced, so the bed quilt ships
3:dict(subj="a row of cobra head street lamps stacked by a long lens down a street at dusk, all burning warm except the nearest, which burns signal green",shot="LONG LENS, a 120 mm look held at lamp height, the masts rising from the bottom edge over the street and its roofs",big="the nearest cobra head, a die cast housing with bolts and a photocell, a ribbed glowing glass lens spilling green on the street tree under it",seat="the top of the dusk sky",eye=7.2,hor=0.85),
4:dict(subj="a generic hospital slab at dusk with exactly 983 lit windows, and on the near corner of its roof the lifeguard_chair with a guard in it looking down over the building",shot="WIDE, exterior three quarter on the near corner from just under the roof line, the whole tower and its streets in frame, the chair against the sky",big="the hospital tower, precast bands and recessed windows glowing warm with sills and fins, a lit face and a second face, the oversized chair crisp on its roof",seat="the violet sky above the roof line, left of the chair",build="983 lit window instances asserted in code. The chair and guard are drawn over life size so the watch reads.",why="A lifeguard on a hospital roof says watching in a second, and the reader smiles.",cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE","LINEAR_PERSPECTIVE"],eye=42,hor=0.49),
5:dict(subj="a row of cobalt safety disconnect switches on a coral painted block wall, the near one's cast lever thrown down to off with one green lockout tag on its hasp, the rest still up",shot="CLOSE, raked three quarter from the handle side at eye level, the near switch large and the row receding in soft focus",big="the near disconnect switch, a folded steel enclosure with a yellow cast lever, a knurled grip, a pivot bolt and a hasp, a hard cast shadow on the block wall",seat="the soft upper wall above the row",build="Exactly FIG.suspended_tools lever is down and tagged, asserted in code.",why="A big lever thrown to off is the plainest picture of switching something off on purpose.",drv="count of levers thrown off, read from FIG.suspended_tools",eye=1.39,hor=0.67),
7:dict(subj="a small child stands against a sunlit door jamb in an old house with a big red hardback flat on their crown, measured against the pencil height ticks",shot="MEDIUM, interior three quarter at standing eye height, the child seen from behind, the doorway tall in the frame",big="the painted door frame with pencil height ticks, thick butter yellow casing catching a window patch with leaf shadows, turquoise wainscot beside it",job="Shows the tool being measured again for a child's size before it is used on children.",seat="the shaded coral plaster above the door head",build="An interior with real panelled wainscot, a cased opening, a hardback with thickness.",why="Every family has a door frame like this one, and it says checked for a child's size.",hard="No legible text on the ticks or the book. No accent green on this frame.",beat="Relief. They measured it again for a child, and it fit.",depth="interior",cues=["CAST_SHADOW","OCCLUSION","LINEAR_PERSPECTIVE"],eye=1.7,hor=0.5),
8:dict(subj="five thick ring binders, one per fiscal year, side by side on a lacquered walnut boardroom credenza, a red rescue whistle hanging from the first binder's finger ring",shot="CLOSE, raked three quarter from above and left of the row, the row receding to the right",big="the row of five binders, saturated vinyl spines with chrome finger rings, blank label pockets, separated paper leaves and metal edge trims, mirrored in the lacquer",seat="the violet wall above the row",build="Exactly FIG.plan_years binders, asserted in code.",why="Five binders on a shelf is how five years of a plan look in a real office.",hard="Five binders countable at 432 px. The verbatim quote is DOM type only.",drv="count of binders, read from FIG.plan_years",eye=0.74,hor=0.3),
9:dict(subj="a long lake beach at dusk where a row of white lifeguard stands runs away along the waterline, only the nearest staffed under a lit umbrella, a big glass jar of coins in the sand in front of it",shot="WIDE, eye height on the sand, the staffed stand left of centre, the jar close to the lens, the bare stands running into the haze",big="the staffed lifeguard stand under a red and white umbrella lit by a lantern, and the glass donation jar of coins with a long cast shadow on raked sand",seat="the open violet sky on the right",build="lifeguard_chair from the kit repeated down the beach, one with a person and an umbrella, a glass jar with modelled coins.",why="One watched stand and a line of empty ones asks the closing question with no words.",hard="Only the nearest stand is staffed. No accent green. It must not look like frame 1.",depth="exterior",cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE","LINEAR_PERSPECTIVE","AERIAL"],eye=1.0,hor=0.6),
}
for k,v in OV.items(): S[k-1].update(v)
NOUN=['the lifeguard chair','the quilt','the nearest street lamp with its row','the hospital tower with the chair on its roof','the near disconnect switch','the pair of boots','the door frame','the row of five binders','the staffed lifeguard stand']
FIG=json.load(open(D+'/figures.json'))
if __name__=='__main__':
  o=["# Storyboard, December 27th, 2026 (BESPOKE, LOOK V2, tone watch)\n\nItem: tx-2026-0445. Claims: out/2026-12-27/claims.json. Figures: out/2026-12-27/figures.json.\nChassis (spine): assets/js/deck/2026-12-27-poolguard-bespoke.js\n\n## Synthesis\nBase treatment: watchers (somebody on duty), with its empty guard chair as the cover. Grafted from counts: the street lamp that burns a different colour and the 983 lights. Grafted from objects: the breaker panel and the donation jar. New in the room: the quilt of 349 patches, the child in grown up boots, and the guard back in the chair on frame 4.\nDeclined: nineteen of a thing with one changed (the record does not say the changed tool is one of the 19), an odometer (it implies a period the minutes do not give), a no lifeguard sign (legible text in the art), a signal tower (too far from most readers).\n\n## Tone\nwatch, at dusk. No verdict on Parkland. One episode ended safely and the other tool worked for children, and both frames say so.\n\n## Accent\nsignal_open %s. Meaning (copy word for word into every brief): %s\n\n## Continuity devices\nCONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE\n(MOTIF_EVOLUTION is the guard: an empty chair, a person in it, a crossing guard, a whistle on the jar that paid for them. CAMERA_MOVE walks from the pool to the bed, the street, the chair, the garage, the porch, the crossing, the boardroom and the counter.)\n1. Signal green recurs only on a tool the monitoring caught: the lamp, the breaker, the boots.\n2. One dusk palette of violet, coral, honey and turquoise.\n3. The guard returns as the crossing guard and as the whistle.\n\n### Palette\n\n| token | hex | role |\n|---|---|---|\n| accent | %s | only a tool the monitoring caught |\n| water | #1593B8 | pool |\n| coral | #FF6F59 | key light and rings |\n| honey | #FFC145 | lamps and windows |\n| plum | #5B2F83 | shadow and sky |\n| guard red | #D9263B | the guard |\n\n## CRAFT PLAN\n| slide | shot | largest object, and how it is modelled |\n|---|---|---|\n"%(A,MEAN,A)]
  for n,s in enumerate(S,1): o.append(f"| {n:02d} | {s['shot']} | {s['big']} |\n")
  o.append("\nShowstopper frame: 01, the lit pool with 19 rings and the empty chair\nTonal arc: turquoise and violet dusk on 01, bright cloth 02, dusk sky 03, lit tower 04, coral wall 05, warm porch 06, bright hallway 07, walnut and violet 08, coral beach at dusk 09\n\nVALUE CUT: frame 2, the deck leaves the pool at dusk for bright cloth.\n\n## SLIDE DOSSIERS\n")
  for n,s in enumerate(S,1):
    d=dict(slide=n,layout=s['lay'],primary_image=dict(subject=s['subj'],rect=[0,0,1080,1350],bleeds=['top','left','right','bottom']),accent=A if s.get('acc') else 'none',claims=s['c'].split(),type=dict(hook=s['h'],dek=s['d']),job=s['job'],
      numerals=[],composition=dict(structure="BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).",bands=f"Top third, the setting's own sky or painted wall with real tone and light, and the type where the seat falls ({s['seat']}). Middle third, {s['subj'][:120]}. Bottom third, modelled ground or surface with contact shadow, relief and grain to the frame edge.",focal=s['subj'][:140]),
      art=dict(technique=s['tech'],why_this_technique=s['why'],palette="watch tone, Dallas at dusk, green only on a tool the monitoring caught",value_structure="LOOK V2 watch, shadows lean violet and navy, no near black field, the subject at least half the frame."),
      verbatim=[{'c2':"a conservative approach to evaluation, deployment and monitoring of AI solutions."}] if n==8 else [],
      acceptance=[f'the headline reads "{s["h"]}"',f"the CRAFT PLAN's largest object is present and modelled with material and contact at 432 px: {s['big']}",f"{NOUN[n-1]} owns at least a third of the frame height","the type is seated with CH.seat where the picture left quiet, never on a plate","no legible text, logo or brand mark is drawn in the art"],
      depth=(dict(projection='orthographic_relief',cues=s['cues']) if s['depth']=='orthographic_relief' else dict(camera=s['depth'],eye=s['eye'],horizon=s['hor'],cues=s['cues'])))
    nums=dict([(1,[('19','models')]),(2,[('34.9 million','predictions_m'),('100,000','per_patch')]),(4,[('983','beds')]),(8,[('five','plan_years'),('2027','plan_first'),('2031','plan_last')])]).get(n,[])
    d['numerals']=[dict(value=v,value_from='figures.'+f) for v,f in nums]
    if s['fig']: d['data_in_art']=dict(figure=s['fig'],drives=s['drv'])
    y=yaml.safe_dump(d,sort_keys=False,width=100000,allow_unicode=True)
    y=re.sub(r"^claims:\n(?:- .*\n)+",lambda m:"claims: ["+", ".join(d["claims"])+"]\n",y,flags=re.M)
    y=re.sub(r"^type:\n(?:  .*\n)+",lambda m:"type:\n  hook: "+json.dumps(d["type"]["hook"])+"\n  dek: "+json.dumps(d["type"]["dek"]).replace('\\"',"'" if False else '\\"')+"\n",y,flags=re.M)
    o.append("\n```yaml\n"+y+"```\n")
  open(D+'/storyboard.md','w').write("".join(o))

  recent="- Dec 16: curb pole and camera heads, crosswalk of fresh and ground off bars (frame 4), kitchen window, granite numeral, city limit sign. Dec 17: aerial car lot, plates, striping. Dec 22: clinic corridor, four shadows, carpet with shoe prints, doorways, shirts on pegs. Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach at golden hour, cylinders, hook board with hard hats, page in the sand, tiles, pilings in surf, mailbox, gate."
  for n,s in enumerate(S,1):
    fg={s['fig']:FIG[s['fig']]['value']} if s['fig'] else {}
    if n==2: fg={'patches':FIG['patches']['value']}
    nb="".join(f"- frame {m}: {S[m-1]['beat']} Picture: {S[m-1]['subj']}. Type: {S[m-1]['seat']}\n" for m in (n-1,n+1) if 1<=m<=9)
    acc=(f"THE ACCENT, signal_open {A}, means exactly: {MEAN}. It appears only on that, never on anything else, and never as a label. "+("It IS on this frame, under eight percent of it." if s.get('acc') else "It is NOT on this frame. Keep every green clearly away from it (blue green, olive or violet), so nothing here reads as the accent."))
    b=f"""# Slide brief, frame {n} of 9, 2026-12-27 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: a Texas public hospital keeps somebody on duty to watch its AI after it is switched on, and that is how two problems were caught.

## Paths
- slides dir: `{D}/slides`, your file `{D}/slides/slide-{n:02d}.html`
- your private render dir: `{D}/work/render-{n:02d}`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir {D}/slides --render-dir {D}/work/render-{n:02d} --nn {n:02d}`. Never render into `{D}/render`.
- concepts: `runs/carousel/2026-12-27/briefs/slide-{n:02d}.concepts.md` (three concepts, your pick and why)
- longer notes: `{D}/work/notes-{n:02d}.md`
- scratch only inside `{D}/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-27-poolguard-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone watch, light az -62 el 16, sky v2watch, accent {A}. Shared kit models installed by `CH.boot`: `lifeguard_chair`, `pool_ring`, `child`. Colour names: CH.WATER CH.DEEP CH.DECK CH.TILE CH.CORAL CH.SUN CH.PLUM CH.PAINT CH.GUARD_RED CH.WOOD CH.RINGS CH.ACCENT CH.accentMat(). Helpers: CH.boot CH.stage CH.rig CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it. A working minimal slide on this spine: `{D}/work/kit/slide-01.html` and its render `{D}/work/kit/r/slide-01.png`. A shipped bespoke slide for file shape: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: TXT.contact and TXT.ground scatter pebbles beside objects, which is wrong on a pool deck, a porch or indoors, so turn that off or hide it there. The v2watch key turns everything pink, so give surfaces their own strong local colour and turn the key a little warmer or brighter where the picture needs it.

## The beat
{s['beat']}

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: {s['subj']}
- shot: {s['shot']}
- largest object and how it is modelled: {s['big']}
- how to build it: {s['build']}
- technique: {s['tech']}. {s['why']}
- type seat suggested: {s['seat']}
- hard notes: {s['hard']}

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `{s['k']}`
- counter: `{n:02d} / 09`
- headline (verbatim): `{s['h']}`
- dek (verbatim): `{s['d']}`
- labels: []
- claim ids (the `src` furniture): `{s['c']}`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone watch: a vivid dusk, violet over rose under a coral key. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.watch` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy and violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- {acc}
- Honesty: no logo, no brand, no legible text in the art, no likeness of a real person or of the real hospital. Numerals only in DOM type from the copy. Nobody is hurt or sad: no harm is on the record.

## The neighbours
{nb}Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
{recent}

## The figures (window.FIG, exactly)
`{json.dumps(fg)}`
Every count, height or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and the picture says its beat without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
"""
    os.makedirs('runs/carousel/2026-12-27/briefs',exist_ok=True)
    for q in ('runs/carousel/2026-12-27/briefs',D+'/briefs'): open(f'{q}/slide-{n:02d}.md','w').write(b)
