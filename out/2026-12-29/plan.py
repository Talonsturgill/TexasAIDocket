import json,yaml
D="2026-12-29"; O=f"out/{D}/"; R=f"runs/carousel/{D}/"
ACC="#19E3C2"; MEAN="a page built for a screen reader to read"
FIG={k:v["value"] for k,v in json.load(open(O+"figures.json")).items() if k!="_note"}
S=[
dict(k="A reading desk",h="Whose reading needed a desk this big?",d="A UT Austin doctoral student has engineered his own ways to read his whole life. The latest one is now a university tool. The classroom is drawn to illustrate.",c="c2 c10 c13",lab=[],
 beat="A stranger stops at a school desk twice the size it should be and has to know whose it is. The cover asks and does not answer.",
 obj="the oversized_desk with one enlarged_sheet draped over its front edge to the floor, putty laminate with a dark worn edge, steel tube legs, thick matte paper with a curl and a long cast shadow",
 subj="an old Texas classroom in late sun, one enormous reading desk with a single sheet of print so large it pours over the front edge and curls on the floor, an ordinary student desk beside it looking like a toy",
 shot="WIDE and low, three quarter, eye about 1.0 m, 2.3 m back, the big desk filling two thirds of the frame, the small desk cropped at one side for scale",
 world="interior, late afternoon, warm sun raking through tall classroom windows, a deep green chalkboard wiped clean behind",
 kit="CH models oversized_desk, enlarged_sheet; kit student_desk, classroom_window, TXT.interior. Give the chalkboard and floor real wear.",
 seat="the clean upper chalkboard or wall above the desk",why="Everyone has sat at a school desk, so the wrong size reads in half a second.",
 notes="Print on the sheet is abstract heavy bars, no letters. No person. Nothing pitiful, the desk is splendid and a little absurd.",fig=None,acc=False,w="interior",tech="txthree",lay="FULL_BLEED",eye=1.0,hz=.45,job="Asks whose desk it is and holds the answer."),
dict(k="Jaxsen Day",h="He reads by listening",d="Jaxsen Day, 33, has low vision and cerebral palsy. In middle school his readings came as enlarged print. Growing up he leaned on a laptop he called a brick. Now he relies largely on screen readers.",c="c1 c2 c9 c10",lab=[],
 beat="Meet an engineer of his own workarounds, through the machine he wore out and the headphones that read to him.",
 obj="the brick_laptop, matte charcoal ABS worn pale at the corners with a soft highlight along the fat hinge, contact shadow on oiled pecan, the headphones in stitched leatherette leaning on it",
 subj="a thick old laptop like a brick open on a pecan kitchen table with big padded headphones leaning on it, their coiled cord running off the table toward the lens, late sun through a jar of iced tea",
 shot="CLOSE and low across the tabletop, eye 0.35 m above the wood, a longer lens, the laptop's thickness facing the camera and filling the width",
 world="interior, a kitchen table by a window, terracotta and teal in the soft background",
 kit="CH models brick_laptop, headphones. K.make desk or your own pecan top. A glass jar of tea is fine if it earns its place.",
 seat="the soft out of focus wall above or beside the lid",why="A worn tool says engineer. A face would only say patient.",
 notes="No person, no hands needed, never a likeness of Day. No maker's logo on the laptop. The screen glows warm with abstract bars.",fig=None,acc=False,w="interior",tech="txthree",lay="OBJECT_AND_CAPTION",eye=1.1,hz=.4,job="Introduces Day by what he built with."),
dict(k="The old way",h="The wrong paper came up first",d="To show the old way, Day searched a library database with his nose nearly on the screen. The top result was someone else's paper, in Korean. His own AI workflow finds the paper and hands him a link.",c="c6 c7",lab=[],
 beat="Put the reader's own nose on the glass and hand them the wrong paper.",
 obj="a wall of open card like search result slabs rising off a monitor's glass at nose distance, the top one bright coral and clearly the odd one out, thick rounded glass and a deep black free bezel",
 subj="a huge monitor seen from a hand's width away, its search results standing off the glass as thick rounded slabs, the top slab a different colour and rhythm from all the rest, a round magnifier lens on an arm bending one row until it swells",
 shot="MACRO, raked about 35 degrees along the glass, the near slabs enormous and the far ones falling away",
 world="interior at night, the screen itself the key, plum and coral and warm paper light",
 kit="Build the screen in your file. K.make monitor may serve for the frame. TXT.roundedBox for slabs. A magnifier lens with real refraction or a scaled copy behind it.",
 seat="the lower third on the desk or the plain dim margin of the glass",why="At that distance a search page stops being a page and becomes terrain.",
 notes="Not a blue screen. No legible glyphs in any script, only bars, with a denser block rhythm on the top slab. No face. The database is what fails, never the man.",fig=None,acc=False,w="interior",tech="txthree",lay="CLOSE_CROP",eye=1.2,hz=.5,job="Shows the search that failed and the workflow that replaced it."),
dict(k="What goes wrong",h="Two columns, read as one",d="At Texas State his readings came as scans without text recognition. He learned to run it himself and the reading order scrambled. The copper wire here jumps across the two columns on every line.",c="c27",lab=[],
 beat="Let a reader follow with one finger exactly how a page turns to nonsense.",
 obj="a page carved as a cream limestone tablet with two columns of raised chiselled bars and a bright copper wire on brass pins zigzagging straight across both, tarnish and warm specular on the metal, long raking shadows",
 subj="a two column page carved in cream limestone, a bright copper wire strung on brass pins running line by line straight across both columns and back, crossing the gutter every time",
 shot="CLOSE and raked, or a plan relief, the tablet bleeding off at least two edges so the bars are as thick as a thumb",
 world="material, a stone tablet on a deep oxblood or teal ground under one hard low key",
 kit="TXBENCH.relief with measured heights, or txthree with CH.page geometry. The wire's points come from the same bar layout, FIG.columns columns.",
 seat="the uncarved head margin of the tablet or the coloured ground beside it",why="The wrong path is a thing you can trace, so nobody needs the word OCR.",
 notes="Exactly FIG.columns columns. The wire crosses the gutter on every line it reaches. No letters.",fig=("columns","number of text columns carved in the tablet, from FIG.columns"),acc=False,w="TXT.studio",tech="txthree",lay="DOCUMENT",eye=.6,hz=.9,job="Shows how reading order breaks."),
dict(k="The study",h="The trouble was in the papers",d="University of Washington researchers checked 19,997 research PDFs on six accessibility tests. In every hundred, about 75 passed none and 3, the lit ones, passed all six. It's a sample of published papers, not UT's library.",c="c29 c30 c31 c32 c33",lab=[],
 beat="THE TURN. The trouble was never one man's eyes. Walk into a room of a hundred papers where three are lit.",
 obj="the nearest hanging page, matte paper with real translucency and a soft curl on a worn wooden peg, lit from behind by low sun with a cast shadow on the stone floor, ninety nine more running back on their lines",
 subj="a long limestone hall hung with one hundred pages on sagging lines like washing, 75 dark and scrambled, 22 half in order, 3 glowing aqua from within, one of the three right by the lens",
 shot="WIDE from inside the lines, eye about 1.2 m, a wide lens down the diagonal, the nearest page a third of the frame",
 world="interior, tall limestone hall, high windows, dusty apricot sun from behind, violet shade",
 kit="CH.page or CH model research_page with order 0, 0.5 and 1 for the three states, TXT.tube lines, pegs, TXT.interior. Counts from FIG.per100_none, FIG.per100_some, FIG.per100_all.",
 seat="the pale floor in the lower third or a clean run of upper wall",why="A hundred is a number you can stand inside.",
 notes="Showstopper. All 100 pages exist and the three lit ones are countable at 432 px. Not a thin band of small things, the near pages are huge. No letters.",fig=("per100_all","count of lit pages among FIG.per100 hanging pages, with FIG.per100_none dark and FIG.per100_some half ordered"),acc=True,w="interior",tech="txthree",lay="FIGURE_SCALE",eye=1.2,hz=.5,job="Turns the story from one reader to the papers."),
dict(k="The figures",h="What's in the figure? A figure.",d="Just 8.5 percent of the PDFs passed a check for figure descriptions. Of those the authors could read, 95 percent used labels like Image or Figure. That's 19 stamped windows of the 20 here.",c="c35 c36",lab=[],
 beat="One dry joke. Every chart gets the same rubber stamp.",
 obj="a fat rubber_stamp with a turned pecan handle and a wet plum die, caught just above the last unstamped window, its shadow falling on the little chart below",
 subj="a big rubber stamp hovering over a proof sheet of twenty small colourful charts, nineteen already thumped with the same plum block, one bright chart still showing under the stamp's shadow",
 shot="AERIAL, close from above at about 45 degrees down, a short lens near the stamp so it looms over the sheet",
 world="interior, a mustard or green desk blotter under a hard warm lamp",
 kit="CH model rubber_stamp. Build the proof sheet in your file as slightly raised windows, each a different tiny chart in relief, with FIG.windows windows and FIG.windows_stamped stamped.",
 seat="the blotter above the sheet or the sheet's blank head margin",why="A stamp is what a label like Image is, the same mark on every picture.",
 notes="The stamped mark is a plain rounded block with a blank mountain and sun picture icon at most, never a word. Exactly one window unstamped. All twenty visible.",fig=("windows_stamped","count of stamped windows on a sheet of FIG.windows"),acc=False,w="interior",tech="txthree",lay="OBJECT_AND_CAPTION",eye=.6,hz=.95,job="Shows what a screen reader gets for a chart."),
dict(k="The tool",h="One upload comes back three ways",d="UT is scaling Day's workflow into ClearDay. Give it an academic PDF or a photo of a whiteboard and it returns HTML, an Easy-Read PDF or a PDF that keeps its layout. UT says it works best with academic articles today.",c="c13 c22 c23 c24",lab=["HTML","Easy-Read","Layout kept"],
 beat="The fix, shown as a thing that happens on a desk. One messy photo in, three clean pages out.",
 obj="three standing pages in front of the whiteboard, each a different shape of the same content with a glowing aqua edge, thick card stock with soft cast shadows, a phone lying at their feet",
 subj="a whiteboard crowded with colourful marker scrawl filling the back, a phone propped at the front holding a photo of that same scrawl, and three crisp pages standing up from the desk beside it like open cards, each laid out differently",
 shot="MEDIUM, desk height, eye about 1.15 m, the three pages across the middle of the frame and large, the whiteboard behind them",
 world="interior, a faculty office by day, teal wall, coral and yellow and green marker, window sun from the right",
 kit="CH model smartphone (pass a canvas texture of your scrawl), CH.page with layout html, easy and keep, K.make desk. Build the whiteboard in your file with an aluminium frame, tray and ghosting.",
 seat="the whiteboard's own wiped clean area",why="A photo of a whiteboard is the hardest thing you could hand a screen reader, so it is the best before picture.",
 notes="Exactly FIG.outputs pages. The scrawl is loops, arrows and boxes with no legible letters or digits. The three DOM labels sit at the three pages with CH.pin, never on each other. No robot, no sparkle, no logo.",fig=("outputs","number of returned pages, from FIG.outputs"),acc=True,w="interior",tech="txthree",lay="SPLIT_HORIZON",eye=1.15,hz=.45,job="Shows what ClearDay takes and returns."),
dict(k="The deadline",h="The digital ramp is due in April",d="UT News says a federal deadline in April 2027 requires universities to make digital content accessible. ClearDay is open now to UT Austin faculty and staff with a UT EID. The four bare rows are the months left.",c="c14 c19",lab=[],
 beat="Everyone knows what an unfinished ramp beside a flight of steps means. Now it's for documents.",
 obj="a broad limestone ramp, matte cream pavers with chamfered edges and sawn grain worn at the corners, hard sun and contact shadow in every joint, the last four courses still bare raked sand beside worn stone steps",
 subj="a sunny campus walk where a limestone ramp climbs beside old stone steps, paved almost to the top, its last four rows still bare sand between string lines, a mallet and a waiting stack of pavers at the edge",
 shot="WIDE and low from the foot of the ramp, eye about 0.7 m, the ramp running away from the lens and filling the lower two thirds",
 world="exterior, bright midday, deep blue Texas sky, a live oak throwing dapple, cream stone",
 kit="TXT.sky with TXT.V2_WORLD.people tuned to a clear blue noon, live_oak, shrub. Build pavers as TXT.roundedBox courses. The bare rows are FIG.months_left.",
 seat="the open blue sky",why="It is the one outdoor frame and the brightest, and the metaphor is one every campus already knows.",
 notes="A generic campus, never the UT Tower or any real building. Exactly FIG.months_left bare rows, each clearly one row. No person, no wheelchair symbol, no sign text.",fig=("months_left","count of unpaved rows at the top of the ramp, from FIG.months_left"),acc=False,w="exterior",tech="txthree",lay="FULL_BLEED",eye=.7,hz=.4,job="Gives the deadline and who can use the tool now."),
dict(k="Still open",h="Who checks it before a student hears it?",d="The ClearDay page gives no accuracy figure and tells users to check what comes back. It doesn't name students as users. Day interviewed 28 academic librarians for his dissertation. Each lamp is one of them.",c="c11 c19 c20",lab=[],
 beat="End on a chair pulled out and a page nobody has checked yet.",
 obj="the nearest bankers_lamp, emerald glass and warm brass with a pull chain, lit over one page and a pencil, headphones waiting beside it, on honey oak with a deep gloss",
 subj="a long oak reading table in a tall library at dusk, 28 green glass lamps running away in two lines, the near one huge and lit over a single aqua edged page with a pencil lying across it, an empty chair pulled out and headphones waiting",
 shot="CLOSE at the near end and deep behind, eye about 0.4 m above the table top, a wide lens down its length",
 world="interior, dusk through tall arched windows, periwinkle sky, warm lamplight, emerald glass",
 kit="CH models bankers_lamp, headphones, CH.page. Exactly FIG.librarians lamps in all, all visible. Oak table and chair in your file.",
 seat="the dusky window wall above the lamps",why="Twenty eight lamps are twenty eight people who were asked, and the chair is the one still empty.",
 notes="All the lamps lit warm, the near one brightest. No person. The page's bars are clean and its edge carries the accent. No letters. Bright and saturated dusk, never a dark room.",fig=("librarians","count of lamps on the table, from FIG.librarians"),acc=True,w="interior",tech="txthree",lay="FIGURE_SCALE",eye=1.15,hz=.4,job="Closes on who checks the output."),
]
N1=["oversized desk","brick laptop","top search slab","carved page","nearest hanging page","rubber stamp","row of three pages","limestone ramp","nearest reading lamp"]
NN=lambda i:f"{i:02d}"
copy={"slides":{}}
for i,s in enumerate(S,1):
    copy["slides"][f"S{i}"]={"n":i,"counter":f"{NN(i)} / 09","kicker":s["k"],"headline":s["h"],"body":s["d"],"claims":s["c"].split(),"labels":s["lab"],"file":f"slides/slide-{NN(i)}.html","cite":s["c"]}
import os
if os.path.exists(O+"copy.json"):   # the copywriter's strings win once they exist
    c=json.load(open(O+"copy.json"))
    for i,s in enumerate(S,1):
        x=c["slides"][f"S{i}"]; s["k"],s["h"],s["d"],s["lab"],s["c"]=x["kicker"],x["headline"],x["body"],x["labels"],x["cite"]
json.dump(copy,open(O+"copy_draft.json","w"),indent=1)
json.dump({"hex":ACC,"name":"signal_aqua","meaning":MEAN,"frames":[i for i,s in enumerate(S,1) if s["acc"]]},open(O+"accent.json","w"))
json.dump({"hardest_frame":5,"visual_argument":"A desk the wrong size asks whose trouble this is. The deck shows his tools, then a scrambled page, then a hall of a hundred papers where three are lit, so the trouble moves from one reader to the papers. The fix arrives as three clean pages and ends on an empty chair and a page nobody has checked.","build_risk":"Frame 5 must keep its near pages huge and its three lit pages countable at 432 px, and frame 9 needs 28 separable lamps.","distinct_from_recent":"December 25th was a clinic, the 26th a Gulf shore, the 27th a pool and street lamps, the 28th a freeway ramp with a sweeper. This deck is a classroom, a kitchen table, a screen at nose distance, a carved page, a hung hall, a rubber stamp, a whiteboard, a stone ramp and a library at dusk."},open(O+"art_plan.json","w"),indent=1)
L=[f"# Storyboard, December 29th, 2026 (BESPOKE, LOOK V2, tone people)\n\nItem: tx-2026-0455. Claims: {O}claims.json. Figures: {O}figures.json.\nChassis (spine): assets/js/deck/{D}-readingroom-bespoke.js\n",
"""## Synthesis
Base treatment: human, with its oversized desk, brick laptop, hanging hall and closing question. Grafted from evidence: the carved page with the wire that crosses both columns, and the 28 lamps moved to the close. Grafted from surprise: the turn at frame 5, where the trouble moves from one man to the papers, and the rubber stamp. New in the room: the search results as terrain, the whiteboard and three standing pages, and the unfinished stone ramp for the deadline.
Declined: a two metre column of paper (reams were drawn on December 23rd and marked down on the 28th), a cork wall of pages (too near a chart), a title built on the word image (the brand's December 2nd film), six fasteners twice (frame 4 needed one idea), a hand reaching for a badge.

## Tone
people, late sun and lamplight, warm and a little funny. Day is an engineer, never a patient.
""",f"## Accent\nsignal aqua {ACC}. Meaning (copy word for word into every brief): {MEAN}\n",
"""## Continuity devices
CONTINUITY: MOTIF_EVOLUTION, VALUE_ARC
(MOTIF_EVOLUTION is the page. A giant print sheet, a carved scramble, a hundred hung out, a stamped proof, three clean versions, one still unchecked. VALUE_ARC runs from afternoon sun through a night screen and a bright noon to dusk.)
1. Aqua appears only on a page built for a screen reader, on 5, 7 and 9.
2. The headphones on 2 wait on the table at 9.
3. One palette of pecan, cream limestone, chalkboard green, terracotta, plum and brass.

### Palette

| token | hex | role |
|---|---|---|
| accent | #19E3C2 | only a page built for a screen reader |
| pecan | #A5602F | wood |
| limestone | #F1DFBC | walls, stone |
| chalkboard | #1F6B52 | board, lamp glass |
| terracotta | #D9583A | walls, slabs |
| plum | #5B2A86 | shade, stamp ink |
| brass | #D9A03A | metal |

## CRAFT PLAN
| slide | shot | largest object, and how it is modelled |
|---|---|---|"""]
for i,s in enumerate(S,1): L.append(f"| {NN(i)} | {s['shot']} | {s['obj']} |")
L.append("\nShowstopper frame: 05, the hall of a hundred hanging pages with three lit, its depth made by a page close enough to touch, contact and cast shadow on the floor, and lines running back into sun\nTonal arc: late sun 01, kitchen gold 02, night screen 03, carved stone 04, sunlit hall 05, lamplit blotter 06, bright office 07, blue noon 08, library dusk 09\n\nVALUE CUT: frame 3, the deck leaves the sun for a screen at night.\n\n## SLIDE DOSSIERS\n")
import re
for i,s in enumerate(S,1):
    nums=[]
    for n in re.findall(r"\d[\d,.]*\d|\d",s["h"]+" "+s["d"]):
        v=float(n.replace(",","")); hit=[k for k,x in FIG.items() if float(x)==v]
        pref={"3":"per100_all","2027":"deadline_year"}.get(n)
        if hit: nums.append({"value":n,"value_from":"figures."+(pref or hit[0])})
        else: nums.append({"value":n,"value_from":"c2"})
    for w,k in (("Two","columns"),("three","outputs"),("four","months_left"),("six","criteria")):
        if re.search(rf"\b{w}\b",s["h"]+" "+s["d"]): nums.append({"value":w,"value_from":"figures."+k})
    y={"slide":i,"layout":s["lay"],"primary_image":{"subject":s["subj"],"rect":[0,0,1080,1350],"bleeds":["top","left","right","bottom"]},"accent":ACC if s["acc"] else "none","claims":s["c"].split(),"type":{"hook":s["h"],"dek":s["d"]},"job":s["job"],"numerals":nums,
     "composition":{"structure":"BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).","bands":f"Top third, the setting with real tone and light and the type where the seat falls ({s['seat']}). Middle third, {s['subj'][:160]}. Bottom third, modelled ground or surface with contact shadow and grain to the frame edge.","focal":s["obj"]},
     "art":{"technique":s["tech"],"why_this_technique":s["why"],"palette":f"people tone, Austin limestone, pecan and brass, aqua only on {MEAN}","value_structure":"LOOK V2 people, shadows lean plum, no near black field, the subject at least half the frame."},
     "verbatim":[],"acceptance":[f"the headline reads '{s['h']}'",f"the largest object is present and modelled with material and contact at 432 px: {s['obj']}",f"the {N1[i-1]} owns at least a third of the frame height","the type is seated with CH.seat where the picture left quiet, never on a plate","no legible text, logo or brand mark is drawn in the art"],
     "depth":{"camera":s["w"],"eye":s["eye"],"horizon":s["hz"],"cues":["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE","FORM_SHADING"]}}
    if s["fig"]: y["data_in_art"]={"figure":s["fig"][0],"drives":s["fig"][1]}
    L.append("```yaml\n"+yaml.safe_dump(y,sort_keys=False,allow_unicode=True,width=10000)+"```\n")
sb="\n".join(L)
sb=re.sub(r"^claims:\n((?:- c\d+\n)+)",lambda m:"claims: ["+", ".join(m.group(1).replace("- ","").split())+"]\n",sb,flags=re.M)
sb=re.sub(r"^  (hook|dek): (?!['\"])(.*)$",lambda m:f"  {m.group(1)}: "+json.dumps(m.group(2)),sb,flags=re.M)
sb=re.sub(r"^  (hook|dek): '(.*)'$",lambda m:f"  {m.group(1)}: "+json.dumps(m.group(2).replace("''","'")),sb,flags=re.M)
open(O+"storyboard.md","w").write(sb)
FIGS={i:[] for i in range(1,10)}
FIGS.update({4:["columns"],5:["per100","per100_none","per100_some","per100_all"],6:["windows","windows_stamped"],7:["outputs"],8:["months_left"],9:["librarians"]})
json.dump({"S":S,"FIGS":{str(k):v for k,v in FIGS.items()},"FIG":FIG,"ACC":ACC,"MEAN":MEAN},open(O+"work/plan.json","w"))
