import json, re, yaml
D="out/2026-12-25"
C=json.load(open(D+"/copy.json")); S={s["n"]:s for s in C["slides"]}
FIG=json.load(open(D+"/figures.json"))
P=json.load(open(D+"/treatments/people.json"))["frames"]; P={f["slide"]:f for f in P}
sb=open(D+"/storyboard.md").read()
dos={}
for b in re.findall(r"```yaml\n(.*?)```",sb,re.S):
    d=yaml.safe_load(b); dos[d["slide"]]=d
MEANING=json.load(open(D+"/accent.json"))["meaning"]
FK={1:[],2:["five_year_usd","two_year_usd","offer_usd","tape_ratio_five","tape_ratio_two","tape_ratio_offer","federal_pct"],3:["paperwork_tasks"],4:[],5:["telehealth_services"],6:["units","rural_units","rural_min_pct"],7:["outcome_measures"],8:["stakeholders"],9:[]}
EXTRA={
2:"REPLACES the treatment's steel wall. Three SEPARATE adding machine tape strips, never joined, summed, nested, bracketed or arrowed into each other, on one common left baseline or head so their lengths compare truly (shoot square, orthographic or near it, no foreshortening of length). Strip lengths come from FIG.tape_ratio_*; the offer strip is very short and is the only green one. No printed legible text on the tape; values are DOM labels pinned beside each strip.",
4:"HARDEST FRAME. Do not claim anything about this person. No claim names a resident with no signal; the picture is illustrative.",
6:"Ten equal clinics, FIG.rural_units on caliche and the rest on concrete, checked in code. No printed count. A minimum of 60% is the claim, the drawing is one example at exactly the minimum.",
7:"Stamped headings must be DOM type set over the plate, not drawn text in the art. The grooves are empty because nothing is measured yet.",
9:"The date and portal are DOM. No people. The blank notice carries no legible text.",
}
BEATS={n:dos[n]["job"] for n in dos}
def short(n): return f"frame {n}: {P[n]['beat'] if n!=2 else 'the money as three adding machine tapes on a billing counter'}; camera and subject: {dos[n]['primary_image']['subject'][:260]}"
RECENT="""- Dec 15 explainer, truck cab: empty air ride seat, logbooks, county route relief, tractor glass, columns, buckle, tape reels, seat field, tractor at dusk.
- Dec 16 watch, Falcon cameras: curb pole, road calendar, camera head tray, crosswalk, man at kitchen window, lens macro, county relief, granite numeral at the Capitol, city limit sign at night.
- Dec 17 wonder, robotaxi lot: aerial lot, plate stacks, striping relief, drone frontier, bars on violet sweep, empty checkpoint, blank plate.
- Dec 22 people, A&M clinic: clinic corridor at plum shade, workstation cart, corridor glass. This deck is daylight and outdoors leaning, no corridor glass, no workstation cart.
- Dec 23 explainer, canine lymphoma: phone on microscope, glass slide macro, stained cell field, tally counter, sheet pile, slide folders, micrometer, county map, slide boxes."""
for n in range(1,10):
    s=S[n]; d=dos[n]; p=P[n]
    nb="\n".join("- "+short(m) for m in (n-1,n+1) if 1<=m<=9)
    fig={k:FIG[k]["value"] for k in FK[n]}
    subject=d["primary_image"]["subject"]
    plan=json.dumps({k:p.get(k) for k in ("subject","hero_state","engine","new_kit","type_seat")},indent=0) if n!=2 else subject
    brief=f"""# Slide brief, frame {n} of 9, 2026-12-25 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `{D}/slides`, your file `{D}/slides/slide-{n:02d}.html`
- your private render dir: `{D}/work/render-{n:02d}`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir {D}/slides --render-dir {D}/work/render-{n:02d} --nn {n:02d}`. Never render into `{D}/render`.
- concepts: `runs/carousel/2026-12-25/briefs/slide-{n:02d}.concepts.md` (three concepts, your pick and why)
- longer notes: `{D}/work/notes-{n:02d}.md`
- the spine chassis: `assets/js/deck/2026-12-25-clinicdoor-bespoke.js` (global `CH`). Read its header. It declares tone win, light az -50 el 36, sky preset v2win, accent #4FC79A. It defines one shared kit model, `ambient_recorder` (84 mm satin puck with a green ring, the deck's carrier), installed by `CH.boot`. It exposes `CH.CLINICIAN CH.PATIENT` (person options for the recurring two), colours `CH.CLAY CH.CALICHE CH.GALV CH.MESQUITE CH.CREAM CH.BLUE CH.ACCENT`, and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.rig CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng`. Any other model your frame needs you build in your own file. A shipped bespoke slide for file shape: `runs/carousel/2026-12-23/slides/slide-02.html` (copy the shape, never the picture).

## The beat
{d['job']}

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
Shot: see the CRAFT PLAN row in `{D}/storyboard.md`. {EXTRA.get(n,'')}
{plan}

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `{d['type']['kicker']}`
- counter: `{n:02d} / 09`
- headline (verbatim): `{s['headline']}`
- dek (verbatim): `{s['dek']}`
- labels: {json.dumps(s['labels'])}
- claim ids (the `src` furniture): `{' '.join(s['claim_ids'])}`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win, `TXT.V2_WORLD.win`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones (at most 0.30), vivid share (at least 0.20) and near black.
- THE ACCENT, grant green #4FC79A, means exactly: {MEANING}. It appears only on that (the offer, the recorder ring, the thing the grant can buy). Never on anything else.
- Palette: red clay, caliche, clinic cream, galvanized, mesquite, pickup blue. Rural North/West Texas Rolling Plains daylight.
- Honesty: no logo or agency mark, no legible text in the art, no likeness of a real person, numerals only in DOM type from the copy or FIG, no outcome or time saved claimed.

## The neighbours
{nb}
Do not pick the same world, camera or medium as either neighbour.

## What the last decks drew (do not repeat)
{RECENT}

## The figures (window.FIG, exactly)
`{json.dumps(fig)}`
Every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
""" + "\n".join("- "+a for a in d["acceptance"]) + """
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
"""
    open(f"runs/carousel/2026-12-25/briefs/slide-{n:02d}.md","w").write(brief)
