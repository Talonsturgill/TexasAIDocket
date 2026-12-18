import json, re, yaml, pathlib
D="2026-12-17"; ROOT=pathlib.Path(".")
sb=open(f"runs/carousel/{D}/storyboard.md").read()
dos=[yaml.safe_load(b) for b in re.findall(r"```yaml\n(.*?)```", sb, re.S)]
beats={int(m.group(1)):m.group(2) for m in re.finditer(r"^(\d)\. (.*)$", sb.split("## THE NINE BEATS")[1].split("## CRAFT PLAN")[0], re.M)}
craft={int(m.group(1)):(m.group(2),m.group(3)) for m in re.finditer(r"^\| 0(\d) \| (\w+) \| (.*) \|$", sb, re.M)}
F=json.load(open(f"out/{D}/figures.json")); fv=lambda k:F[k]["value"]
cp=json.load(open(f"out/{D}/copy.json")); slides=cp["slides"]
acc=json.load(open(f"out/{D}/accent.json"))
last4=open(f"out/{D}/tmp/last_four.txt").read()
FIGS={1:["dec14_total"],2:["dec14_tesla","dec14_waymo","others_total_dec14","others_count","total_add_2wk","dec14_total"],
 3:["oct29_total","nov16_total","dec01_total","dec14_total","total_add_7wk","days_oct29_dec14"],
 4:["oct29_tesla","dec01_tesla","dec14_tesla","tesla_add_2wk","tesla_multiple_7wk","days_oct29_dec14"],
 5:["total_add_2wk","tesla_add_2wk","waymo_add_2wk","others_add_2wk","days_dec01_dec14","tesla_add_share_2wk_pct"],
 6:["others_dec14","others_total_dec14","others_count","dec14_tesla","dec14_waymo"],
 7:["dec14_total","dec14_tesla","dec14_waymo","others_total_dec14"],8:[],9:["dec14_total","dec14_tesla","dec14_waymo","others_total_dec14"]}
ACCDESC={2:"the stall stripes of the newest stalls, as many as FIG.total_add_2wk, along the fill edge",3:"the relief fill of the stretch between the December 1st and December 14th curbs",4:"the top band of the tall stack, FIG.tesla_add_2wk plates",5:"the fresh stall stripes of the newest block, FIG.total_add_2wk stalls"}
HARD={4:"THIS IS THE SHOWSTOPPER FRAME.",2:"THIS IS THE HARDEST EVIDENCE FRAME (4,678 instanced cars must read as three blocks at 432 px)."}
out=pathlib.Path(f"out/{D}/briefs"); out.mkdir(parents=True,exist_ok=True)
for d in dos:
    k=d["slide"]; s=slides[f"S{k}"]; nn=f"{k:02d}"
    fig={x:fv(x) for x in FIGS[k]}
    nb=[j for j in (k-1,k+1) if 1<=j<=9]
    neigh="\n".join(f"- frame {j}: {beats[j]} Render {dos[j-1]['art']['technique']}." for j in nb)
    accent_line=f"On this frame: {ACCDESC[k]}." if k in ACCDESC else "On this frame: none; the accent is ABSENT."
    txt=f"""# Slide brief, frame {k} of 9, {D} (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `out/{D}/slides`, your file `out/{D}/slides/slide-{nn}.html`
- your private render dir: `out/{D}/work/render-{nn}`. Render with `python3 scripts/carousel/render_one.py --slides-dir out/{D}/slides --out-dir out/{D}/work/render-{nn} --only {k}`. Never render into `out/{D}/render`.
- concepts: `out/{D}/briefs/slide-{nn}.concepts.md` (three concepts, your pick and why)
- notes longer than your hand-back: `out/{D}/work/notes-{nn}.md`
- the spine chassis: `assets/js/deck/{D}-fulllot-bespoke.js` (global `CH`). It declares tone wonder, light az -60 el 24 (a honey key from the left, casts run to the lower right), sky preset v2wonder, accent #E0956A. It builds two kit models the kit lacks, read their header comments before use: `fleet_lot` (options blocks [{{n, color}}], cols, fresh [from, to), freshColor, wear, tail, stops, cars, carScale; userData.stallAt(i), count, stalls, extent; one 2.7 x 5.5 m stall per vehicle, instanced low detail cars) and `plate_stack` (options bands [{{n, color}}], pitch 0.001, fan {{index, out, flip}}; userData.count, height, fan; one 1 mm blank plate per vehicle). It exposes coding paints `CH.TESLA` (cobalt) `CH.WAYMO` (limestone pearl) `CH.OTHERS` (mesquite), `CH.ACCENT`, `CH.accentMat()`, `CH.ASPHALT CH.PAINT CH.BLUEBONNET`, `CH.STALL`, `CH.WOMAN` (the recurring woman: `K.make('person', Object.assign({{}}, CH.WOMAN, {{pose: ...}}))`), and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.rig`, `CH.put`, `CH.rectOf`. CH.boot installs the kit models. A smoke render proved both models: `out/{D}/tmp/smoke/slides/slide-01.html`. A shipped bespoke slide for file shape: `runs/carousel/2026-12-16/slides/slide-04.html` (copy the shape, never the picture). The fleet_lot is heavy at full count: instance it once, keep its camera far enough that fog does the far field, and keep every car present.

## The beat
{beats[k]}

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
{d['primary_image']['subject']}. Largest object and craft: {craft[k][1]}. Shot {craft[k][0]}. Render route suggested: {d['art']['technique']}. Bleeds: {', '.join(d['primary_image']['bleeds'])}. Why: {d['art']['why_this_technique']} {HARD.get(k,'')}

Bands planned: {d['composition']['bands']}
Focal: {d['composition']['focal']}

Type place: yours to decide where this picture leaves quiet; the deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `{s['kicker']}`
- counter: `{nn} / 09`
- headline (verbatim): `{s['headline']}`
- dek (verbatim): `{s['body']}`
- labels: {json.dumps(s.get('labels',[]))}
- claim ids (the `src` furniture): `{s.get('cite',' '.join(s['claims']))}`

Every sentence stays word for word.

## The spine
- Tone wonder, `TXT.V2_WORLD.wonder` / `v2wonder`: cobalt zenith over a peach horizon, a honey key, shadows lean violet and navy, never black. Studio frames stand in `TXT.studio(R, CH.studioOpts())` in the wonder tone. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: {acc['meaning']}. {accent_line} Never anywhere else, never a label, never on type.
- THE SCALE: one vehicle is one stall and one plate, the same dimensions on every frame. Coding paints are a coding, never a company's livery: Tesla Robotaxi cobalt, Waymo limestone pearl, every other company mesquite.
- Palette: cobalt #2F5DA8, limestone #EDE6D6, mesquite #5E7A4A, violet asphalt #4A4660, bead white paint #F4F1EA, bluebonnet #4F6BD8 (the woman's shirt).
- Honesty: no company logo, lettering or recognisable product design (the crossovers are generic); no legible plate number or text in the art; numerals go in DOM type or pills from FIG; no safety verdict on any company; the 532 and 454 are NET rises between two report totals, never "added cars".

## The neighbours
{neigh}
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
{last4}
December 15th especially: no empty driver seat, no cab interior, no hands off a wheel.

## The figures (window.FIG, exactly)
`{json.dumps(fig)}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
""" + "\n".join(f"- {a}" for a in d["acceptance"]) + """
- the accent appears only as described above
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
"""
    (out/f"slide-{nn}.md").write_text(txt)
print("briefs", len(dos))
