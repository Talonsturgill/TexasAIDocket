import json, yaml, pathlib
D = "2026-12-17"
F = json.load(open(f"out/{D}/figures.json"))
def fv(k): return F[k]["value"]
def n(k):  # display numeral with thousands separator, from figures
    v = fv(k); return f"{v:,}" if isinstance(v, int) else str(v)
ACC = "#E0956A"
PAL = "wonder tone cobalt zenith over peach horizon, honey key from the left, violet-navy shadows; Tesla-coded cobalt satin, Waymo-coded limestone pearl, others mesquite green, dusk gold only for the net rise between the December 1st and December 14th reports"
VAL = "LOOK V2 wonder tone. A honey key and a cobalt sky light the subject, shadows lean violet and navy, no near black field, the subject at least half the frame."
BESP = "BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md)."
def num(*keys): return [{"value": n(k), "value_from": f"figures.{k}"} for k in keys]
S = []
S.append(dict(slide=1, layout="FULL_BLEED", shot="WIDE",
  subject="A sensor-roofed electric crossover, 4.68 m, nose toward the camera in a freshly striped stall, with parallel rows of identical crossovers receding across an asphalt lot to a peach horizon",
  model="K.make('crossover', { sensors: true }) as the hero in cobalt satin clearcoat, the field as kit model fleet_lot instanced, asphalt ground with wear, contact shadows, thermoplastic stripes 7 mm proud",
  bleeds=["left","right","bottom"], accent="none", claims=["c116","c117","c118","c137"],
  type=dict(kicker="Texas, December 14th", hook=f"Texas has authorized {n('dec14_total')} automated vehicles. Whose are they?", dek="The state's December 14th report counts every automated vehicle authorized to run here. Each stall in this lot holds one of them."),
  job="Feel the size of the list before reading it. Know the state now lists this many authorized automated vehicles.",
  numerals=num("dec14_total"),
  bands=("Top third, the cobalt sky with the hook, over the far rows fogging into the peach horizon. Middle third, the receding rows of parked crossovers in perfect stall order. Bottom third, the lead crossover nose on at 0.9 m camera height, its sensor roof catching the honey key and its contact shadow on fresh striping."),
  focal="The lead crossover in the lower half, its coated glass carrying the cobalt sky",
  tech="txthree", why="A real lot at stall level makes 4,678 a place a reader stands in before it is a number, so a spatial scene carries the cover.",
  dia=dict(figure="dec14_total", drives="instance count of parked crossovers placed in the lot, every one present in the scene even where it fogs out, with a check that throws"),
  acc=["the lead crossover owns at least half the frame width and reads as a modelled car at 432 px","the receding rows read as identical stalls to the horizon","the type is seated with CH.seat in the sky, never on a plate","no legible text, logo, plate number or brand mark is drawn in the art"]))
S.append(dict(slide=2, layout="GRID", shot="AERIAL",
  subject="The whole lot from above at a raking axonometric, about 210 m across, every stall holding one low-detail crossover, in three contiguous blocks in report order",
  model="kit model fleet_lot with three blocks (cobalt, limestone, mesquite) and the newest 532 stalls striped in the accent along the fill edge; orthographic camera at 35 degrees; a strip of wonder sky along the top edge",
  bleeds=["left","right"], accent=ACC, claims=["c119","c136","c117","c118"],
  type=dict(kicker="Who holds them", hook=f"Tesla Robotaxi lists {n('dec14_tesla')}. Waymo lists {n('dec14_waymo')}.", dek=f"The other {n('others_count')} companies hold {n('others_total_dec14')} together. One stall per vehicle at one scale. The {n('total_add_2wk')} in gold are the net rise since December 1st."),
  job="Know the split at a glance. One company holds about half the lot.",
  numerals=num("dec14_tesla","dec14_waymo","others_count","others_total_dec14","total_add_2wk"),
  bands="Top third, a thin band of cobalt sky and the far edge of the lot. Middle third, the three blocks of cars with lit roofs and cast shadows, the Tesla block largest. Bottom third, the nearest rows lit by the honey key, each car with a cast shadow on textured asphalt, and the gold-striped fill edge beside an open apron for the type.",
  focal="The cobalt Tesla-coded block against the limestone and mesquite blocks, split by value as well as hue",
  tech="txthree", why="An axonometric lot keeps every vehicle the same size, so the share is read as area without a chart.",
  dia=dict(figure="dec14_tesla", drives="count of cobalt cars in the first block, with dec14_waymo and others_total_dec14 setting the other blocks and total_add_2wk the gold stripes"),
  acc=["the three blocks separate by value at 432 px","every car has a lit roof and a cast shadow","the gold stripes cover under 8 percent of the frame","the type is seated with CH.seat where this picture made quiet for it","no legible text or logo is drawn in the art"]))
S.append(dict(slide=3, layout="DIAGRAM", shot="AERIAL",
  subject="A plan relief of the lot's striping, stall lines raised as thermoplastic, with four raised concrete curbs marking where the fill stood at each of four reports",
  model="TXBENCH.relief on TXLOOK.sky2d under TXLOOK.reliefLight(), asphalt at 0, stripes 7 mm scaled for read, curbs 150 mm with cast shadows, the last stretch filled in the accent",
  bleeds=["top","bottom"], accent=ACC, claims=["c101","c102","c106","c107","c111","c36","c116","c117"],
  type=dict(kicker="Four reports", hook=f"The list grew by {n('total_add_7wk')} in {n('days_oct29_dec14')} days.", dek=f"Each curb marks the total in a TxDMV report. {n('oct29_total')} on October 29th, {n('nov16_total')} on November 16th, {n('dec01_total')} on December 1st and {n('dec14_total')} on December 14th."),
  job="Know how fast the lot filled, report by report.",
  numerals=num("total_add_7wk","days_oct29_dec14","oct29_total","nov16_total","dec01_total","dec14_total"),
  bands="Top third, the earliest striping under the key with the first curb. Middle third, the second and third curbs with date pills. Bottom third, the last stretch in gold to the fourth curb, its raised relief casting a shadow across the striping, with the type column beside it.",
  focal="The four raised curbs casting shadows across the raised striping",
  tech="txbench", why="A measured relief turns four totals into four distances on one strip, so the additions are read as lengths.",
  dia=dict(figure="dec14_total", drives="curb position along the strip at one stall length per vehicle, with oct29_total, nov16_total and dec01_total setting the earlier curbs"),
  acc=["four curbs stand at the computed stall indices, checked in code","the stripes and curbs cast real shadows under the relief light","the gold covers only the stretch between the last two curbs","no legible text is drawn in the relief"]))
S.append(dict(slide=4, layout="FIGURE_SCALE", shot="MEDIUM",
  subject="A woman in a bluebonnet blue shirt between two stacks of blank license plates, one plate per vehicle at one millimetre a plate, the shorter at her hip and the taller above her head",
  model="K.make('person', { pose look up }) and kit model plate_stack (0.305 by 0.152 m blank plates, brushed aluminium back, white face, no text), TXT.studio wonder sweep, contact shadows",
  bleeds=["bottom"], accent=ACC, claims=["c104","c101","c119","c116","c37"],
  type=dict(kicker="Tesla Robotaxi", hook=f"Tesla's count grew {n('tesla_multiple_7wk')} times in {n('days_oct29_dec14')} days.", dek=f"{n('oct29_tesla')} on October 29th. {n('dec14_tesla')} on December 14th. One plate per vehicle, one millimetre each. The top {n('tesla_add_2wk')} are the net rise since December 1st."),
  job="Feel 2.1 times in 46 days in the body.",
  numerals=num("tesla_multiple_7wk","days_oct29_dec14","oct29_tesla","dec14_tesla","tesla_add_2wk"),
  bands="Top third, the top of the tall stack with its gold band above her head against the sweep. Middle third, her face turned up and the short stack's top at her hip. Bottom third, both stacks and her feet on the lit sweep, each with a soft contact shadow and the plate edge texture catching the key.",
  focal="The tall stack's gold top band against the peach sweep, with her upturned face",
  tech="txthree", why="Two stacks at one scale beside a person put a growth multiple in the body, which a bar chart can't.",
  dia=dict(figure="dec14_tesla", drives="plate count and so stack height at one millimetre per plate, with oct29_tesla setting the short stack and tesla_add_2wk the gold top band"),
  acc=["both stacks and the person stand on the sweep with contact shadows","the tall stack rises above her head and the short one stops near her hip","the gold band is the top of the tall stack only","no legible text, plate number or emblem is drawn"]))
S.append(dict(slide=5, layout="SPLIT_HORIZON", shot="WIDE",
  subject="The newest block of the lot from a drone at 25 m, freshly striped stalls holding cobalt, limestone and one mesquite car, with a striping worker and a line cart on the last stall line",
  model="kit model fleet_lot fresh rows only with older worn rows behind, K.make('pavement_bar') fresh lines in the accent, K.make('person', { worker, vest }), wonder sky band above a high horizon",
  bleeds=["left","right","bottom"], accent=ACC, claims=["c37","c38","c119","c136","c111","c116"],
  type=dict(kicker="The last two weeks", hook=f"The list rose by {n('total_add_2wk')} in {n('days_dec01_dec14')} days. Tesla Robotaxi rose by {n('tesla_add_2wk')}.", dek=f"Waymo rose by {n('waymo_add_2wk')}. All other companies together rose by {n('others_add_2wk')}. That's {n('tesla_add_share_2wk_pct')} percent of the net rise from one company."),
  job="Know that 85 percent of the net rise in the last two weeks was one company.",
  numerals=num("total_add_2wk","days_dec01_dec14","tesla_add_2wk","waymo_add_2wk","others_add_2wk","tesla_add_share_2wk_pct"),
  bands="Top third, a cobalt band of sky above a high horizon with the type. Middle third, the worn older rows beyond the fresh block. Bottom third, the fresh gold-striped stalls lit by the key, the cars with their cast shadow on textured asphalt and the worker with the line cart on the last line.",
  focal="The striping worker on the last fresh line, lit from the camera side",
  tech="txthree", why="A drone oblique over the newest stalls makes the two weeks' additions a block a reader can count, with a worker for scale.",
  dia=dict(figure="total_add_2wk", drives="count of freshly striped stalls, with tesla_add_2wk cobalt cars, waymo_add_2wk limestone cars and others_add_2wk mesquite cars parked in them"),
  acc=["the fresh stripes read brighter than the worn ones behind","the worker stands at least 120 px tall with a contact shadow","the one mesquite car is findable at 432 px","no legible text or logo is drawn in the art"]))
S.append(dict(slide=6, layout="DOCUMENT", shot="CLOSE",
  subject="The December 14th report's company lines stamped into a letter-size aluminium sheet, each line carrying a raised bar one unit per vehicle, the Tesla and Waymo bars running off the right edge",
  model="TXBENCH.relief on TXLOOK.sky2d under TXLOOK.reliefLight(), sheet at 0, bars 1.5 mm proud, brushed aluminium albedo with mesquite bars and cobalt and limestone for the two that leave the sheet",
  bleeds=["right","top"], accent="none", claims=["c117","c120","c121","c122","c123","c124","c125","c126","c127","c128","c129","c130","c131","c132","c133","c134","c135","c136"],
  type=dict(kicker="Everyone else", hook=f"The other {n('others_count')} companies hold {n('others_total_dec14')} together.", dek="Avride lists 344. Aurora lists 91 and Zoox 85. A Volvo autonomous trucking unit lists 1. Tesla's and Waymo's bars run off this sheet."),
  job="Know that the other sixteen hold 848 together and barely moved.",
  numerals=num("others_count","others_total_dec14"),
  bands="Top third, the two long bars leaving the sheet to the right. Middle third, the sixteen shorter bars stepping down. Bottom third, the shortest bars down to a single unit in raised relief, each with its shadow on the brushed sheet, and the type beneath.",
  focal="The single-unit bar at the bottom against Avride's long bar",
  tech="txbench", why="A stamped sheet at one unit per vehicle shows sixteen companies and the two that don't fit on one measured surface.",
  dia=dict(figure="others_total_dec14", drives="bar length per company at one unit per vehicle, from the others_dec14 list, with the two largest bars clipped at the sheet edge"),
  acc=["sixteen bars step down by computed length, checked in code","the two largest bars run off the right edge","every bar casts a shadow under the relief light","no legible company name is drawn in the relief; names are DOM type if used"]))
S.append(dict(slide=7, layout="OBJECT_AND_CAPTION", shot="MEDIUM",
  subject="The lot's entry checkpoint, a guard booth on its island with the barrier boom raised and the lane empty, the full lot beyond",
  model="K.make('checkpoint_gate', { boom raised, unlit }) with fleet_lot beyond, wonder sky, asphalt ground, contact and weather",
  bleeds=["right","bottom"], accent="none", claims=["c137","c138"],
  type=dict(kicker="The authorization", hook="No fee. No expiry.", dek="TxDMV says no fees are required, and an authorization stays valid until the department revokes it. Companies running commercially since May 28th must hold one."),
  job="Know that authorization costs nothing and never lapses.",
  numerals=[],
  bands="Top third, the raised boom crossing the cobalt sky with the type under it. Middle third, the booth on its island and the full lot beyond. Bottom third, the empty entry lane lit by the honey key with the booth's contact shadow.",
  focal="The raised barrier boom against the sky",
  tech="txthree", why="An open gate with nobody at it shows a permission that charges nothing and never closes, without a verdict.",
  dia=dict(figure="dec14_total", drives="instance count of cars in the lot beyond the gate"),
  acc=["the raised boom spans at least a third of the frame width","the booth and boom carry contact shadows","the lot beyond reads as full","no legible text or logo is drawn in the art"]))
S.append(dict(slide=8, layout="CLOSE_CROP", shot="MACRO",
  subject="One license plate drawn half out of a stack, seen at macro, its back face bare brushed aluminium",
  model="kit model plate_stack with one plate fanned out, TXT.studio wonder sweep, edge striations, a long honey highlight on the bare back",
  bleeds=["top","right"], accent="none", claims=["c141","c142","c139","c140"],
  type=dict(kicker="What the list leaves out", hook="Dallas asked for crash history. The state says it can't require it.", dek="TxDMV answered that the Transportation Code doesn't let it require crash history from authorization holders. It says enforcement is unlikely unless an operation has caused, or is likely to cause, serious bodily injury."),
  job="Know what the list leaves out, crash history, and where the enforcement line sits.",
  numerals=[],
  bands="Top third, the stack's edge striations cropped by the top edge. Middle third, the pulled plate's bare back with the honey highlight. Bottom third, the lit sweep's gradient falloff under the plate's soft shadow, with the type seated in it.",
  focal="The bare back of the pulled plate",
  tech="txthree", why="A blank plate back at macro shows an absence as an object, which is what the record says is missing.",
  dia=None,
  acc=["the pulled plate owns at least a third of the frame","the back face is bare with no mark","the stack edge shows layered striations","no legible text or numeral is drawn"]))
S.append(dict(slide=9, layout="FULL_BLEED", shot="WIDE",
  subject="The whole lot from its far kerb at 3 m, the filled stalls receding, and in the foreground a block of freshly striped empty stalls past the last car, with the same woman walking the kerb",
  model="kit model fleet_lot with an empty striped tail, K.make('person', { walk }) in the bluebonnet shirt from slide 4, wonder sky, asphalt, weather",
  bleeds=["left","right","bottom"], accent="none", claims=["c118","c138","c137"],
  type=dict(kicker="December 14th", hook=f"{n('dec14_total')} on the list. None of them expire.", dek="The empty stalls are illustrative. Every TxDMV report and the record of this program are at texasaidocket.com."),
  job="Feel that the list has no end date. The record keeps counting.",
  numerals=num("dec14_total"),
  bands="Top third, the sky with the hook. Middle third, the filled rows beyond the last car. Bottom third, the empty freshly striped stalls and the woman walking the kerb with her contact shadow.",
  focal="The line where the last parked car meets the empty striped stalls",
  tech="txthree", why="The cover's lot seen from its far end bookends the deck and shows the list as something that keeps growing into space already painted.",
  dia=dict(figure="dec14_total", drives="filled stall count before the empty striped tail, which carries no figure"),
  acc=["the empty striped stalls fill the near ground","the woman reads as the same person as slide 4 at 432 px","the camera faces the opposite way from slide 1","no legible text or logo is drawn in the art"]))

CP=json.load(open(f"out/{D}/copy.json"))["slides"]
for s_ in S:
    c_=CP[f"S{s_['slide']}"]; s_["type"]=dict(kicker=c_["kicker"], hook=c_["headline"], dek=c_["body"]); s_["claims"]=c_["claims"]
head = f"""# Carousel, December 17th, 2026: the full lot

## The story, and what the fact check did to it

The Texas Department of Motor Vehicles' Automated Vehicle Authorization Program report, data as of December 14th (c116), lists {n('dec14_companies')} companies and {n('dec14_total')} automated vehicles (c117, c118). Tesla Robotaxi lists {n('dec14_tesla')} (c119) and Waymo {n('dec14_waymo')} (c120). The October 29th report listed {n('oct29_total')} (c102) with Tesla at {n('oct29_tesla')} (c104). Between the December 1st and December 14th reports the total rose by {n('total_add_2wk')}, and Tesla Robotaxi rose by {n('tesla_add_2wk')}. Authorization costs no fee and does not expire (c138). Dallas asked for crash history (c141) and TxDMV answered the Transportation Code does not allow it to require that (c142). Enforcement is unlikely below serious bodily injury (c139, c140).

The fact check dropped every claim drawn from robots-disallowed hosts. The deck passes no safety verdict on any company.

Docket item tx-2026-0188, statewide, updated December 17th with the December 14th report.

## Why this story

Dated primary data from a state agency, four reports that can be compared, cleared by story_guard on all nine platforms and dedupe_check. Passed over: Samsung Taylor (release page disallowed by robots.txt), ERCOT Batch Zero (told December 11th), DIR sandbox (dir.texas.gov robots), Texas A&M pediatric printing (no Texas place in the source), UT Pixel (weaker stakes).

## Why this treatment, and what was grafted

Base: THE COUNT. One vehicle is one parking stall and one plate, at one scale through the deck, so 4,678 becomes acres of asphalt and 2.1 times becomes a stack a person looks up at. Tone WONDER: watch is capped (two in seven), explainer carried the driverless truck deck on December 15th, and the spectacle here is the quantity itself. Grafted from THE STREET: one recurring woman in a bluebonnet shirt as the human ruler (slides 4 and 9). Grafted from THE PAPERWORK: the turn at slides 7 and 8 says what the permission is made of, in TxDMV's own words, and the close says none of them expire. Refused from both: an invented crash history column on a report that has none, and a Dallas letter drawn as a document the record does not hold.

## The spine

`assets/js/deck/2026-12-17-fulllot-bespoke.js`. LOOK V2, tone WONDER, bespoke. Cobalt zenith over a peach horizon, honey key from the left, violet and navy shadows, never black.

THE ACCENT is dusk gold {ACC} and means ONE thing: the the net rise between the December 1st and December 14th reports. It appears only on slides 2, 3, 4 and 5, under 8 percent of each frame.

### Palette

| token | hex | role |
|---|---|---|
| accent | {ACC} | dusk gold, the net rise from December 1st to December 14th, only |
| cobalt | #2F5DA8 | Tesla Robotaxi-coded paint (coding, not livery) |
| limestone | #EDE6D6 | Waymo-coded paint and stall stripes |
| mesquite | #5E7A4A | every other company's paint |
| asphalt | #4A4660 | violet-leaned asphalt |
| bluebonnet | #4F6BD8 | the recurring woman's shirt |

CONTINUITY: MOTIF_EVOLUTION, CAMERA_MOVE, EDGE_TEASE
1. MOTIF_EVOLUTION of the lot: full at stall level (1), split into blocks (2), four curbs (3), the newest block being striped (5), full through the gate (7), the empty striped tail (9). The plate stack: two heights (4), one plate pulled bare (8).
2. CAMERA_MOVE: stall level (1), raking aerial (2), plan (3), eye level (4), drone oblique (5), document plan (6), the entry lane (7), macro (8), the far kerb reversed (9) as the cover's bookend, with the same woman on 4 and 9.
3. EDGE_TEASE: Tesla's and Waymo's bars leave slide 6 at the right edge and the open gate on slide 7 lets the lot run off the frame.

## THE NINE BEATS

"""
beats = []
for s in S:
    beats.append(f"{s['slide']}. {s['type']['kicker'].upper()}. {s['job']} {' '.join(s['claims'][:4])}. Figure {s['dia']['figure'] if s['dia'] else 'none'}. Picture: {s['subject']}.")
craft = ["", "## CRAFT PLAN", "", "VALUE CUT: frame 3. The deck turns from the lot to the relief and back.", "", "| slide | shot | largest object, and how it is modelled |", "|---|---|---|"]
LARGEST={1:("the lead crossover","owns at least half the frame width"),2:("the lot of parked crossovers","spans the full frame width and at least half the frame height"),3:("the raised striping strip with four curbs","spans at least 80 percent of the frame height"),4:("the tall plate stack","stands at least 60 percent of the frame height, with the woman at least 45 percent"),5:("the fresh block of striped stalls","owns at least half the frame height"),6:("the stamped aluminium sheet","owns at least 70 percent of the frame area"),7:("the raised barrier boom and booth","span at least a third of the frame width"),8:("the pulled license plate","owns at least a third of the frame height"),9:("the empty striped stalls","own at least a third of the frame height")}
CUES={"txthree":["CAST_SHADOW","OCCLUSION","TEXTURE_GRADIENT","AERIAL"],"txbench":["CAST_SHADOW","FORM_SHADING","RELATIVE_SIZE"]}
for s in S:
    lg,fl=LARGEST[s['slide']]
    s['acc'].insert(0, f"{lg} is present and modelled with material and contact, and {fl} at 432 px")
    craft.append(f"| {s['slide']:02d} | {s['shot']} | {lg[0].upper()+lg[1:]}, {s['model']} |")
craft += ["", "Showstopper frame: 04, a woman looking up at a stack of plates above her head, depth from the contact shadows on the sweep, occlusion of the short stack by her body and the texture gradient of plate striations", "Tonal arc: bright noon lot on 1 and 2, the relief under the key on 3, the warm studio on 4, the lot again on 5, the sheet on 6, the gate on 7, the macro studio on 8, late light at the far kerb on 9.", "", "## SLIDE DOSSIERS", "", "Bespoke: the artist composes each picture and places its type; rects are the frame as planned.", ""]
dossiers = []
for s in S:
    d = {"slide": s["slide"], "layout": s["layout"],
         "primary_image": {"subject": s["subject"], "rect": [0,0,1080,1350], "bleeds": s["bleeds"]},
         "accent": s["accent"], "claims": s["claims"], "type": s["type"], "job": s["job"],
         "numerals": s["numerals"],
         "composition": {"structure": BESP, "bands": s["bands"], "focal": s["focal"]},
         "art": {"technique": s["tech"], "why_this_technique": s["why"], "palette": PAL, "value_structure": VAL},
         "verbatim": [], "acceptance": s["acc"]}
    if s["dia"]: d["data_in_art"] = s["dia"]
    EH={1:(0.9,420),2:(120,110),3:(30,0),4:(1.1,760),5:(25,260),6:(0.5,0),7:(1.6,700),8:(0.3,620),9:(3.0,520)}[s["slide"]]
    d["depth"] = {"camera": s["shot"].lower(), "eye": EH[0], "horizon": EH[1], "cues": CUES[s["tech"]]}
    dossiers.append("```yaml\n" + yaml.safe_dump(d, sort_keys=False, allow_unicode=False, width=4000) + "```\n")
out = head + "\n".join(beats) + "\n" + "\n".join(craft) + "\n" + "\n".join(dossiers)
p = pathlib.Path(f"runs/carousel/{D}/storyboard.md"); p.write_text(out)
pathlib.Path(f"out/{D}/storyboard.md").write_text(out)
print("wrote", len(out))
