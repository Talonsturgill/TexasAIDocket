import re, sys, yaml
P = sys.argv[1]
raw = open(P, encoding="utf-8").read()
ADD = {
1: dict(bands="Top third, the Falcon head and its solar panels against the violet to rose dusk sky. Middle third, the pole on the parkway edge with the live oak and the limestone ranch house behind it, where the type sits. Bottom third, the lit asphalt of the four lane arterial with the sedan's headlamp glow and its contact shadow on the road texture.",
   why="A real street at dusk makes the reader stand at the curb under the camera, which is where the decision lands, so a spatial scene beats a relief here.",
   vs="LOOK V2 watch tone. The coral key lights the sky and the pole head, shadows lean violet, no near black field.",
   acc=["the Falcon head and its dual solar panels read as modelled objects at 432 px",
        "the sedan has headlamps on and a contact shadow on the asphalt",
        "no legible text, logo or numeral is drawn in the art"]),
2: dict(bands="Top third, the far end of the road where the newest skip lines run toward the horizon haze. Middle third, the Falcon pole on the verge at the 2022 skip, carrying the year pills. Bottom third, the nearest skip lines in lit bead white thermoplastic on textured asphalt with mottled lawn and shadow at the verge.",
   why="The skip lines are a count anyone can read as years without a chart, so a raked spatial road carries the timeline inside the picture.",
   vs="LOOK V2 watch tone. The dusk key falls along the lane and shadows lean violet, no near black field.",
   acc=["the number of skip lines drawn equals FIG.skip_lines, checked in code",
        "the Falcon pole stands at the skip for FIG.flock_since",
        "no legible text, logo or numeral is drawn in the art"],
   fig=("skip_lines", "count of skip lines drawn on the lane, one per year, with a check that throws")),
3: dict(bands="Top third, the first rows of camera heads on the anodised plate with brass plates catching the key light. Middle third, the full 9 by 7 grid with the heads that carry a plate set apart from the rest. Bottom third, the last rows and the plate edge in relief with cast shadows under every head.",
   why="A plan relief lets every camera be one countable object at true proportion, so the grant share is seen as heads with and without a brass plate.",
   vs="LOOK V2 watch tone. Raking key across the plate gives each head a cast shadow, shadows lean violet, no near black field.",
   acc=["the heads drawn number FIG.cameras_total in a 9 by 7 grid",
        "brass plates are counted back in code and equal FIG.cameras_grant",
        "each head casts a shadow on the plate at 432 px"],
   fig=("cameras_total", "count of camera heads drawn, as grid rows times columns")),
4: dict(bands="Top third, the far crosswalk bars fading into dusk haze and the intersection beyond. Middle third, the fresh bead white bars raked along the lens line, where the type sits. Bottom third, the nearest bars at 40 cm with asphalt texture, worn older bars and the sedan tyre's contact shadow at the stop bar.",
   why="Seven fresh crosswalk bars against worn ones make a retention window something a reader sees at road level rather than reads in a table.",
   vs="LOOK V2 watch tone. Low dusk key rakes the bar edges, shadows lean violet, no near black field.",
   acc=["the fresh bars number FIG.retention_days, checked in code",
        "the older bars read as worn thermoplastic beside the fresh ones",
        "no legible text, logo or numeral is drawn in the art"],
   fig=("retention_days", "count of fresh bead white bars drawn in the crosswalk")),
5: dict(bands="Top third, the Falcon head and the LED streetlight against the dusk sky. Middle third, the man standing beside his parked sedan looking up at the lens, with the type beside him. Bottom third, the lit curb and sidewalk texture with the man's and the sedan's cast shadows under the streetlight glow.",
   why="A person under the lens puts a human scale on a search that touched a real car, so a spatial street scene carries it.",
   vs="LOOK V2 watch tone. The streetlight glow and the coral key light the figure, shadows lean violet, no near black field.",
   acc=["the man is a modelled figure about 1.8 m tall beside the sedan",
        "the Falcon lens is visible above him on its pole",
        "no legible text, logo or numeral is drawn in the art"]),
6: dict(bands="Top third, the Falcon housing and dual solar panels at their own height against the sky. Middle third, the brass arms holding the reason pills beside the camera. Bottom third, the roadside and the live oak far below in a softened second pass with atmosphere haze and depth.",
   why="Standing at the camera's own height makes the reader face the device the chief switched off, and each reason hangs from it as one drawn arm.",
   vs="LOOK V2 watch tone. Key light on the housing and panels, shadows lean violet, no near black field.",
   acc=["the brass arms and pills drawn number FIG.reasons_count, checked in code",
        "the camera housing and panels read as modelled metal at 432 px",
        "no legible text, logo or numeral is drawn in the art"],
   fig=("reasons_count", "count of brass arms and pills drawn beside the camera")),
7: dict(bands="Top third, the northern counties with Round Rock's raised pin and its neighbours. Middle third, Travis and the towns along the corridor with Kyle's capped pin. Bottom third, Bastrop and Hays in relief with county edge shadows and terrain texture under the pins.",
   why="A material relief of the real counties shows the neighbours as places a reader knows, each a raised column counted from the list.",
   vs="LOOK V2 watch tone. Relief light gives every column a cast shadow, shadows lean violet, no near black field.",
   acc=["the raised neighbour columns number FIG.neighbour_count, checked in code",
        "county boundaries come from assets/geo and read at 432 px",
        "each raised column casts a shadow on the relief"],
   fig=("neighbour_count", "count of raised neighbour columns on the county relief")),
8: dict(bands="Top third, the lit Capitol dome at the end of Congress Avenue in dusk haze. Middle third, the granite numeral standing on the median, where the pill reads it. Bottom third, the median stone, kerb and lit avenue asphalt with the numeral's long cast shadow.",
   why="A numeral cut in sunset red granite in front of the Capitol puts the bill count where the bills will be heard.",
   vs="LOOK V2 watch tone. The Capitol glow and dusk key light the granite, shadows lean violet, no near black field.",
   acc=["the stone numeral is the glyph of FIG.bills_filed, checked in code",
        "the Capitol reads as lit at the end of the avenue",
        "the numeral casts a shadow on the median stone"],
   fig=("bills_filed", "the numeral glyph drawn, and its height of about 6 m on the median")),
9: dict(bands="Top third, the night sky and the far Falcon lens on the state highway past the limits. Middle third, the green city limit sign on its two posts with the dark Falcon pole behind it. Bottom third, the lit road edge and grass verge with the posts' cast shadows and asphalt texture.",
   why="A city limit sign at night says where Round Rock's choice stops, and the lens beyond it shows the state network that keeps running.",
   vs="LOOK V2 watch tone. Night lit in navy and violet with the sign lit by headlamp spill, no near black field.",
   acc=["the city limit sign stands on two posts at the road edge",
        "the far Falcon lens sits beyond the sign on the state highway",
        "the art carries no numeral"]),
}
def fix(m):
    body = m.group(1)
    d = yaml.safe_load(body)
    if not isinstance(d, dict) or "slide" not in d:
        return m.group(0)
    a = ADD[int(d["slide"])]
    comp = d.setdefault("composition", {})
    new = {}
    for k, v in comp.items():
        new[k] = v
        if k == "structure":
            new["bands"] = a["bands"]
    if "bands" not in new: new["bands"] = a["bands"]
    d["composition"] = new
    art = d.setdefault("art", {})
    art2 = {"technique": art.get("technique"), "why_this_technique": a["why"]}
    for k, v in art.items():
        if k != "technique": art2[k] = v
    art2["value_structure"] = a["vs"]
    d["art"] = art2
    acc = list(d.get("acceptance") or [])
    for x in a["acc"]:
        if x not in acc: acc.append(x)
    d["acceptance"] = acc
    d.pop("data_in_art", None)
    if "fig" in a:
        d["data_in_art"] = {"figure": a["fig"][0], "drives": a["fig"][1]}
    return "```yaml\n" + yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=10000) + "```"
out = re.sub(r"```yaml\s*\n(.*?)```", fix, raw, flags=re.S)
open(P, "w", encoding="utf-8").write(out)
