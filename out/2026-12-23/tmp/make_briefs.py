import json, re
D="2026-12-23"
copy=json.load(open(f"out/{D}/copy.json"))
F=json.load(open(f"out/{D}/figures.json"))
acc=json.load(open(f"out/{D}/accent.json"))
slides=copy.get("slides") or copy.get("frames")
BEATS={
1:("COVER. A PHONE AT THE MICROSCOPE", ["smartphones"], "txthree studio",
 "A low three quarter close crop at bench height in TXT.studio explainer: the chassis `microscope` with `phone: true` fills two thirds of the frame and bleeds right and bottom, the phone's lit screen (a stained field painted by CH.cellField, large cells ringed gold) the brightest thing on the frame. A second `smartphone` lies screen up on the bench so the count of FIG.smartphones is physical. Gloved fingertips may steady the slide on the stage.",
 ["the microscope and phone own at least half the frame at 432 px", "exactly FIG.smartphones phones are drawn, checked in code", "the phone screen shows violet cells with the large ones boxed in gold"]),
2:("THE SAMPLE", [], "txthree macro",
 "A macro at about 30 cm: one chassis `glass_slide` pinched between a gloved thumb and finger (kit `person` hand or a modelled nitrile glove), raked corner to corner and bleeding left and right, its feathered violet smear catching a cool edge light, the frosted end blank. Shallow depth of field is allowed; the slide's true 75 mm length is set by the fingers.",
 ["the glass slide spans at least 70 percent of the frame width", "the smear reads as a stained smear, violet to rose, at 432 px", "no legible text on the frosted end"]),
3:("WHAT THE AI SEES (the hardest frame)", ["cells_per_image"], "txbench relief",
 "One phone photo's field as a TXBENCH.relief material relief in plan (honest, a smear is flat): exactly FIG.cells_per_image lymphocytes as domes, violet nucleus with chromatin cavity over a lower rose cytoplasm cushion, pale biconcave red cells between, each lymphocyte inside a raised detection box, the intermediate-to-large ones in gold boxes. Real height, at least two materials, cast shadows, carrier over 30 percent of the frame.",
 ["exactly FIG.cells_per_image lymphocytes, counted in code", "large cells boxed in the accent, small cells in a quiet violet box", "the relief report shows two or more materials, real height and casts"]),
4:("BY HAND", [], "txthree interior",
 "A lit pathology bench (TXT.interior, window on the key side, look v2 colour, never a dark room). A pathologist (kit `person`, CH.PERSON, head and face in frame, never cropped at the head) at the chassis `microscope`, eye to the eyepieces, thumb on a chrome tally counter large in the foreground. The counter is modelled with keys and a dial window showing no legible number.",
 ["the person's head is in frame and reads as a person, not a mannequin", "the tally counter is a modelled object, not a box", "the microscope is the chassis model"]),
5:("THE TRAINING COUNT", ["cells_annotated", "images"], "txthree studio",
 "Kit `ream_pile` with sheets: FIG.cells_annotated, one sheet per annotated cell, its height from the kit's 50 mm per 500, beside a whole kit `person` (head in frame) who it stands taller than. One glass slide lies on the top sheet. A low camera in the explainer studio so the stack reads as a height. The 680 images may be a second, smaller object (for example a stack of FIG.images photo prints) only if it reads cleanly; otherwise the dek carries it.",
 ["the ream pile holds exactly FIG.cells_annotated sheets, checked against userData", "the person is whole with head in frame and gives the scale", "the stack fills at least half the frame height"]),
6:("THE SAMPLES", ["aspirates_non_lymphoma", "aspirates_lymphoma"], "txbench relief or txthree orthographic",
 "Two slide folders (or two chassis `slide_box` with an orthographic camera) side by side, one holding FIG.aspirates_non_lymphoma slides and one FIG.aspirates_lymphoma, every slide a raised glass strip with a violet smear, so the two counts read as two lengths. Kraft or polypropylene, real material, cast shadows. One slide is one lymph node aspirate. These are SAMPLES, never dogs: the number of dogs is not stated, so draw no dog and no count of dogs.",
 ["exactly FIG.aspirates_non_lymphoma and FIG.aspirates_lymphoma slides, checked in code", "the two groups read apart at 432 px", "no legible text on any label"]),
7:("RIGHT AT THE DOG, IMPERFECT AT THE CELL", ["map50_pct", "f1_pct"], "txbench or txthree orthographic",
 "A stage micrometer (a glass slide with a chrome-ringed engraved scale of 100 graduations) or two satin aluminium bars on one rail, filled to FIG.map50_pct and FIG.f1_pct of full length, both read in code, one hue at one intensity, never a dial and never a red zone. Beside them the aspirate-level result shown as a whole slide marked correct. The cell-level scores are a length, never a chart.",
 ["the two filled lengths equal FIG.map50_pct and FIG.f1_pct of the scale, checked in code", "no dial, no severity ramp, no red", "the aspirate-level result reads apart from the cell-level scores"]),
8:("THE COUNTER-IMAGE", [], "txbench map relief",
 "Texas as a low clay relief from the committed `assets/geo/` county topology (never an invented boundary). Brazos County, where College Station sits (the record's computed county for this item), raised highest and lit, one glass slide laid on it as a marker. The only place label is the copy's own label, College Station. Never call Dr. Chu the lead author: she is the corresponding author. Every other county low and quiet, so the reader sees every sample came from one place.",
 ["the Texas outline comes from the committed geo file", "Brazos County is the one raised, lit county", "no county name is drawn in the art"]),
9:("CLOSE: WHAT COMES NEXT", ["aspirates_lymphoma"], "txthree interior",
 "A lit lab bench under a window: in the foreground a full chassis `slide_box` holding FIG.aspirates_lymphoma slides (slots and filled both FIG.aspirates_lymphoma), the study's one type of lymphoma, beside an open empty `slide_box` whose ribbed slots wait for samples from other institutions and a broader range of diseases. Never draw or print a total of 45: the abstract gives none. The chassis `microscope` stands behind with no phone on it. Late warm window light, look v2 colour.",
 ["the full box holds exactly FIG.aspirates_lymphoma slides, checked via userData.count", "the empty box's slots read as empty", "the microscope carries no phone"]),
}
LAST4 = open(f"out/{D}/tmp/last4.md").read()
def nb(n):
    if n<1 or n>9: return None
    b=BEATS[n]; return f"frame {n}: {b[0]}. {b[3][:220]}"
for n in range(1,10):
    s=slides[f"S{n}"] if isinstance(slides,dict) else slides[n-1]; b=BEATS[n]
    figs={k:F[k]["value"] for k in b[1]}
    cid=s.get("claims") or s.get("claim_ids") or s.get("src")
    cid=" ".join(cid) if isinstance(cid,list) else cid
    labels=s.get("labels") or []
    txt=f"""# Slide brief, frame {n} of 9, {D} (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARY), each once.

## Paths
- slides dir: `out/{D}/slides`, your file `out/{D}/slides/slide-{n:02d}.html`
- your private render dir: `out/{D}/work/render-{n:02d}`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/{D}/slides --render-dir out/{D}/work/render-{n:02d} --nn {n:02d}` (renders through render_one). Never render into `out/{D}/render`.
- concepts: `runs/carousel/{D}/briefs/slide-{n:02d}.concepts.md` (three concepts, your pick and why)
- notes longer than your hand-back: `out/{D}/work/notes-{n:02d}.md`
- the spine chassis: `assets/js/deck/{D}-bluestain-bespoke.js` (global `CH`). It declares tone explainer, light az -55 el 38, sky preset v2explainer, accent #E0956A. Read its header and its four models before use: `glass_slide` (75 x 25 x 1 mm, options smear, stain, frost, seed), `smartphone` (72 x 150 mm, screen up, options color, glow, paint(g,w,h), n, large, seed; userData.screen), `microscope` (options enamel, phone, slide, phoneOpts; userData.eyepiece, stage, phone), `slide_box` (options slots, filled, color, lid, smear; userData.count, slots, pitch). It exposes `CH.cellField(g, w, h, {{n, large, seed, boxes}})` (the deck's one way to paint stained cells in 2D; returns the cells placed), the stain colours `CH.NUCLEUS CH.NUCLEUS_HI CH.CYTO CH.RBC CH.GLASS CH.FROST CH.STEEL CH.ENAMEL CH.PHONE`, `CH.ACCENT`, `CH.PERSON` (the recurring scientist: `K.make('person', Object.assign({{}}, CH.PERSON, {{pose: ...}}))`), and helpers `CH.boot CH.stage CH.develop CH.dress CH.seat CH.studioOpts CH.rigSpec CH.rigOpts CH.aim CH.project CH.pin CH.ortho CH.rectOf CH.canvasTex CH.rng`. The models are a starting point at true scale: a frame that shows one up close may add detail around it in its own code, never rebuild it. A probe render proved them: `out/{D}/tmp/probe/slides/slide-01.html` (note `await TXT.snapshot(R, {{ stage: false }})`). A shipped bespoke slide for file shape: `runs/carousel/2026-12-17/slides/slide-04.html` (copy the shape, never the picture).

## The beat
{b[0]}. Read the storyboard's beat {n} in `out/{D}/storyboard.md` for what the reader must feel and know.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
{b[3]}
Suggested medium: {b[2]}. The fuller pitch is beat {n} of `out/{D}/treatments/slide-under-the-lens.json`{' (and frame 4 of out/'+D+'/treatments/the-count.json)' if n==5 else ''}{' (and frame 9 of out/'+D+'/treatments/the-count.json)' if n==9 else ''}.

Type place: yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot.

## The copy (fixed)
- kicker: `{s.get('kicker')}`
- counter: `{n:02d} / 09`
- headline (verbatim): `{s.get('headline')}`
- dek (verbatim): `{s.get('dek') or s.get('body')}`
- labels: {json.dumps(labels)}
- claim ids (the `src` furniture): `{cid}`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" is printed once a deck at most, and not by you unless this brief's dek already carries it.

## The spine
- Tone explainer, `TXT.V2_WORLD.explainer` / `v2explainer`. Studio frames stand in `TXT.studio(R, CH.studioOpts())`. Reliefs start from `TXLOOK.sky2d` under `TXLOOK.reliefLight()` with saturated tone albedos. Shadows lean violet or navy, never black. No `TXT.stage`, no dark room, no black type band. value_register measures grey mid tones, vivid share and near black.
- THE ACCENT, dusk gold #E0956A, means exactly: {acc['meaning']}. Gold appears only on such a cell, its detection box or its pill. Never on a label, a bar, a dog, a map, the type or anything else.
- THE STAIN: violet nuclei, rose cytoplasm, pale eosin red cells, wherever cells are drawn.
- Honesty: no university mark or logo, no legible text in the art, no likeness of a real person, numerals only in DOM type or pills from FIG, no claim that the tool is in clinical use.

## The neighbours
- {nb(n-1) or 'none (this is the cover)'}
- {nb(n+1) or 'none (this is the close)'}
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
{LAST4}

## The figures (window.FIG, exactly)
`{json.dumps(figs)}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
""" + "\n".join("- "+a for a in b[4]) + """
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
"""
    for p in (f"runs/carousel/{D}/briefs/slide-{n:02d}.md", f"out/{D}/briefs/slide-{n:02d}.md"):
        open(p,"w").write(txt)
print("ok")
