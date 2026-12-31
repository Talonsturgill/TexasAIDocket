import json, sys, yaml, re
def fmt(d):
    o=yaml.safe_dump(d,sort_keys=False,width=10000)
    o=re.sub(r'^claims:\n((?:- .*\n)+)',lambda m:'claims: ['+', '.join(re.findall(r'- (\S+)',m.group(1)))+']\n',o,flags=re.M)
    t=d['type'];return re.sub(r'^type:\n(?:  .*\n)+',lambda m:'type:\n  hook: '+json.dumps(t['hook'],ensure_ascii=False)+'\n  dek: '+json.dumps(t['dek'],ensure_ascii=False)+'\n',o,flags=re.M)
from pathlib import Path
D=Path('out/2026-12-30'); DATE='2026-12-30'
ACC='#FF2E88'; MEAN='a warning raised before the alarm'
CH='assets/js/deck/2026-12-30-earlysteam-bespoke.js'
FIG={k:v['value'] for k,v in json.load(open(D/'figures.json')).items() if k!='_note'}
S=[
dict(n=1,layout='FULL_BLEED',kick='Port Arthur, Texas',hook='What if you knew before it whistled?',dek="At TotalEnergies' Port Arthur refinery, a pilot AI warns the people at the controls before an alarm does. The kettle is drawn to illustrate.",claims=['c2','c36'],acc=True,
 subj='a chrome stovetop kettle on a lit gas burner, its whistle cap still shut, the first curl of steam just leaving the spout',
 shot='CLOSE and low at counter height, eye 0.25 m above the range, a normal lens, the kettle filling two thirds of the frame and bleeding off one side',
 big='the kettle, about 0.24 m across, polished chrome body with rounded shoulders and one long highlight and warm kitchen reflections, a black phenolic handle on two posts, a flip cap on the spout, in contact with a worn cast iron grate over a ring of blue flame',
 world='a bright morning kitchen, butter and coral tile, teal rim light, warm and glossy',
 build='Lathe the kettle body finely and give the chrome a real environment to reflect. Cast iron grate, burner cap, enamel range top with crumbs of wear. The steam is soft layered volume or many fine sprites, tinted the accent at its first curl only.',
 why='Everyone knows the seconds before a kettle goes off, so the idea of an early warning lands with no jargon.',
 seat='the quiet wall above the kettle', accuse='the first curl of steam at the spout, and only that',
 note='The cover asks the question and must not answer it with a number. The whistle has not blown, so no jet of steam and no motion lines.',fig=None,nums=[],camera='interior',eye=1.15,hor=0.5,h='the kettle'),
dict(n=2,layout='SPLIT_HORIZON',kick='What a dip does',hook='When steam dips, this can light up',dek='Control Global lists what follows a pressure dip at a coker. Compressors trip, plants shut down and gas gets flared.',claims=['c12','c15'],acc=False,
 subj='a tall refinery flare burning over Gulf marsh in early morning light, its big orange flame mirrored in a tidal channel, a low refinery skyline far behind',
 shot='WIDE and low, eye about 0.5 m in the cordgrass, looking up, the stack and flame owning the upper two thirds',
 big='the flare tip and its flame, a steel stack with a caged ladder, platform ring and wind shroud, the flame large, volumetric and layered from pale yellow core to deep orange edge, blades of cordgrass close enough to touch in front',
 world='exterior, Sabine marsh, cobalt to peach sky, green and gold grass, orange light on the water',
 build='CH kit flare_stack and refinery_skyline. Build the flame in the slide as layered lobes or a raymarched volume with real shape. TXT.scatter grass, with big hand built blades near the lens. The channel is a reflective plane that actually shows the flame.',
 why='The flare is the part of a refinery that neighbours see, so the cost of a steam dip has a face.',
 seat='the open sky on the side the flame leans away from', accuse=None,
 note='General to cokers, not an event at this plant. Do not draw an explosion, a fire on the ground or black smoke.',fig=None,nums=[],camera='exterior',eye=0.5,hor=0.72,h='the flare stack and flame'),
dict(n=3,layout='CLOSE_CROP',kick='The engineer',hook="The engineer says he doesn't do AI",dek="Thomas Klein does process control engineering at the plant. He presented the pilot it launched with Honeywell in October 2024. One of its jobs is spotting the next steam dip.",claims=['c4','c5','c6','c13'],acc=True,
 subj='an old style strip chart recorder seen from a hand away, its pen arm drawing a steam line on a long roll of chart paper that pours toward the lens, the line running steady then sagging, with one accent flag pinned on the paper well before the sag',
 shot='MACRO, raked low along the paper from the lens end, shallow depth of field, the pen tip and flag huge',
 big='the pen arm and nib over a deep loop of chart paper, worn brass and matte cream paper with a printed grid and a contact shadow under the nib, the paper curling in a deep loop, a knurled steel platen roller and sprocket holes along both edges',
 world='a warm workbench, violet and cream with turquoise enamel on the recorder body, late morning window light',
 build='Build the recorder in the slide. The paper is one curved mesh with a drawn grid and a drawn ink line, no digits. The accent flag is a small solid pennant on a pin with a real shadow.',
 why='A pen on moving paper shows what the model reads, one line over time, without another screen.',
 seat='the soft out of focus enamel or wall in the top third', accuse='the one flag standing on the paper ahead of the sag, and only that',
 note='No digits, no letters, no scale values on the chart. The flag sits clearly EARLIER on the paper than the sag, on the side already drawn or ahead of it so time reads one way. No person and no hands.',fig=None,nums=[{'value':'2024','value_from':'figures.launch_year'}],camera='interior',eye=1.0,hor=0.2,h='the pen, paper loop and flag together'),
dict(n=4,layout='FIGURE_SCALE',kick='The first result',hook='12 minutes before the alarm',dek='TotalEnergies said on November 11th, 2025 that the pilot had forecast five potential events, an average of 12 minutes ahead of an alarm. Each lit tie is one minute.',claims=['c33','c35','c36'],acc=True,
 subj='a railroad grade crossing on a dead straight track through coastal prairie, the gate still up, 12 lit crossties running from the crossing toward the headlight of a train still far down the line',
 shot='WIDE and low, eye about 0.9 m, standing between the rails, the nearest ties enormous and the track running to a point',
 big='the nearest lit crossties and rails, matte creosoted timber with split grain, worn steel plates and spikes, contact shadow in the crushed ballast, the accent glowing across the top of each of the 12 ties and spilling onto the ballast',
 world='exterior, broad blue noon, tall white clouds, gold and green grass, a crossing mast with two round lamps standing large at one side',
 build='Build track, ties and ballast in the slide. Instance real stones near the lens. Exactly FIG.lead_minutes ties lit, contiguous, countable at 432 px, so plan the spacing and camera height by projection. The train is a small far headlight only.',
 why='A crossing is a warning everybody has waited at, and ties are a ruler you can count.',
 seat='the big sky at the top', accuse='exactly 12 crossties, one per minute, and nothing else on the frame',
 note='No crossing lamp lit and no gate down, because the alarm has not come. No lettering on the crossbuck. Five is in the dek only, so do not draw five of anything.',fig=('lead_minutes','count of lit crossties, from FIG.lead_minutes'),nums=[{'value':'12','value_from':'figures.lead_minutes'},{'value':'five','value_from':'figures.events'}],camera='exterior',eye=0.9,hor=0.38,h='the run of nearest lit crossties and rails'),
dict(n=5,layout='DIAGRAM',kick='The later models',hook='Then 10 to 18 minutes sooner',dek="A June trade article labeled Sponsored says the models predicted pressure dips 10 to 18 minutes earlier than before. It doesn't define before, so don't add this to the 12. Each bay of pipe is one minute.",claims=['c1','c16','c36','c41'],acc=True,
 subj='a long insulated steam pipe on a steel rack crossing a green marsh channel, seen from high above, the stretch from bay 10 to bay 18 wrapped in an accent sleeve',
 shot='AERIAL, about 40 degrees down, orthographic or a very long lens so every bay is the same size, the pipe folding across the whole frame in one big expansion loop',
 big='the fat steam pipe itself, banded aluminium jacket with crimped seams and stainless straps, on red oxide steel bents with concrete feet, long hard shadows on marsh and water, the accent sleeve thick as a quilt',
 world='exterior from above, emerald marsh, turquoise channel, white shell road, a few egrets for scale',
 build='CH kit jacketed_pipe for the pipe, bents one per minute, FIG.sooner_hi bays in all. The sleeve covers bays FIG.sooner_lo to FIG.sooner_hi exactly. Fold the run so 18 bays stay large, never a thin line across the frame.',
 why='Minutes become steel bays you can count, and the answer is a stretch rather than a point.',
 seat='a calm area of open water or grass inside the fold', accuse='the sleeve on the pipe from bay 10 to bay 18, and only that',
 note='Different measure from frame 4, so no train, no ties, no alarm marker at the end of the pipe. The pipe simply runs on out of frame.',fig=('sooner_hi','number of pipe bays, from FIG.sooner_hi, with the sleeve starting at FIG.sooner_lo'),nums=[{'value':'10','value_from':'figures.sooner_lo'},{'value':'18','value_from':'figures.sooner_hi'},{'value':'12','value_from':'figures.lead_minutes'}],camera='exterior',eye=30.0,hor=0.0,h='the folded pipe run'),
dict(n=6,layout='OBJECT_AND_CAPTION',kick='What people did',hook='At least twice, operators acted on it',dek="Klein said that's how many AI alerts operators had acted on since the steam model went in. The report doesn't say what happened after.",claims=['c19'],acc=True,
 subj='a big red cast iron valve handwheel on a steam line, a thick leather work glove gripping its rim mid turn, two accent tags wired to the wheel and swinging',
 shot='CLOSE, eye level with the wheel, three quarter, the wheel larger than the frame so its rim bleeds off two edges',
 big='the handwheel, about 0.6 m across, chipped glossy red enamel over grey iron with worn bright metal where hands go, a greased brass stem with real thread, bolted bonnet below',
 world='exterior pipe alley, sunlit coral and teal painted pipes thrown out of focus, hard sun',
 build='CH kit gate_valve gives the body, rebuild the wheel for the close up. The glove is a stuffed leather work glove with seams, creases and fat fingers wrapped round the rim, cuff leaving the frame. If the grip fails, drape an empty pair over the rim instead. Exactly FIG.alerts_acted tags.',
 why='The model warns, a person turns the wheel. The glove says whose hands they are.',
 seat='the soft pipes at the top or the side the wheel leaves open', accuse='exactly two tags hanging from the wheel, one per alert acted on',
 note='Tags are blank. No face, no bare skin, no body. The source does not say which valve or what action, so no gauge, no result shown.',fig=('alerts_acted','count of tags on the wheel, from FIG.alerts_acted'),nums=[{'value':'twice','value_from':'figures.alerts_acted'}],camera='exterior',eye=1.4,hor=0.5,h='the handwheel and glove'),
dict(n=7,layout='SPLIT_HORIZON',kick='The one they dropped',hook="It scored 75 percent. They didn't keep it",dek="A second model predicted the level inside the coke drums. Switching drums also depends on conditions outside its scope.",claims=['c21','c38'],acc=False,
 subj='two giant coke drums cut open side by side like a cutaway model, one half full of black foaming coke, the other being carved clean by a jet of water, a row of four round lamps on the deck between them with three lit and one dark',
 shot='MEDIUM and slightly below, eye about 2 m on the model, the two drums filling the frame edge to edge and running past the top',
 big='the two cut drums, matte brushed steel shells with worn paint and contact shadow at the feet, with a bright cut edge, dented banded aluminium jackets outside and glowing warm clay steel inside, coke as a rough porous black violet mass with a foamy top, the water jet a white blade throwing spray',
 world='a studio cutaway on a cobalt sweep with butter floor, clean and toy bright, a small pickup at the foot for scale',
 build='CH kit coke_drum has a cut option, CH kit score_lamps draws FIG.score_right lit of FIG.score_of. Coke needs displaced geometry and real sparkle, not a noise texture on a cylinder.',
 why='You can see inside for once, and what is inside is messy enough to explain why a level guess was not enough.',
 seat='the cobalt sweep above or the quiet steel between the drums', accuse=None,
 note='The four lamps show the score, three of every four. They are warm white, never the accent. The drums are generic, not this plant. Do not draw a person in or near a drum.',fig=('score_right','count of lit lamps among FIG.score_of, from FIG.score_right'),nums=[{'value':'75','value_from':'figures.drum_score'}],camera='TXT.studio',eye=2.0,hor=0.7,h='the two cut drums'),
dict(n=8,layout='FULL_BLEED',kick='',hook='',dek='',claims=[],acc=False,
 subj="a school slate hung on the post of a Port Arthur back porch, five ruled rows, all blank, a stub of chalk hanging still on its string, and far across the marsh at sundown one small refinery flare burning",
 shot='CLOSE, eye 1.5 m, standing on the porch at the slate, a three quarter view with the slate larger than half the frame width and running off one side, the marsh and the far flare small beyond the rail',
 big='the slate, a real green school slate about 0.6 m across in a thick worn oak frame with round corners, brass corner screws, a groove full of chalk dust, old eraser smears with real depth, hung on a nail by a cotton string that casts a shadow on a painted clapboard post, the chalk stub on its own string',
 world='exterior, Gulf coast sundown, honey and coral low sun on turquoise porch paint, cobalt and violet sky over green marsh and gold water, clear and warm, never dark',
 build='CH kit flare_stack for the far flare, small and in focus enough to read at thumb size, with its glow on the water. Build the slate, frame, strings, nail and post in the slide with rounded edges, wood grain, chipped paint and soft contact shadow. A porch rail, one potted plant or a coffee cup on it, for scale. TXT.scatter marsh grass beyond.',
 why="The slate is ready for a count and nobody has written one on it. The flare is what the neighbor can see from here.",
 seat='the open sky beside the slate, or the clean slate itself if it seats with no plate', accuse=None,
 note='The slate stays blank, no tally marks, letters, digits or arrows on it or anywhere. The flare is small, calm and far, no smoke, no fire on the ground. No person. Generic refinery, not this plant. Frame 2 already drew a large flare over water, so the slate owns this one. Frame 1 is a kitchen, so stay outdoors.',fig=('events','count of blank ruled rows on the slate, from FIG.events'),nums=[],camera='exterior',eye=1.5,hor=0.5,h='the slate'),
dict(n=9,layout='FULL_BLEED',kick='Still being tested',hook='Would you trust it on your shift?',dek="An alarm guide covering more than 300 coker tags is still in an extended evaluation. Klein said it isn't plug-and-play and needs support. Every result here is the companies' own account.",claims=['c25','c26','c29','c36'],acc=False,
 subj="one empty operator's chair turned toward us in front of a curved wall of 300 small glowing cream alarm windows, a mug and a headset left on the desk",
 shot='WIDE but close behind the desk, eye about 1.2 m, the chair large in the near third and the wall of windows wrapping past both sides',
 big='the high backed chair, soft worn teal leather with piping and a dented seat, chrome base with contact shadow on a glossy floor that mirrors the wall of lights',
 world='interior, warm, honey and cream light against violet and teal, morning shift change, welcoming and never dim',
 build='K.make office_chair is a start, rebuild the back and seat for the close view. The wall is instanced chamfered glass windows, exactly FIG.alarm_tags, each blank, with small differences in glow. Reflect them in the floor and desk.',
 why='The seat is empty because the question is for whoever sits there next.',
 seat='the lower third on the desk front or floor, or the plain wall over the top row', accuse=None,
 note='All windows cream and calm, none flashing, none pink. No letters on the windows. No people, no monitors as heroes.',fig=('alarm_tags','count of windows in the wall, from FIG.alarm_tags'),nums=[{'value':'300','value_from':'figures.alarm_tags'}],camera='interior',eye=1.2,hor=0.45,h='the chair'),
]
if (D/'copy.json').exists():
    c=json.load(open(D/'copy.json'))['slides']
    for s in S:
        k=c[f"S{s['n']}"]; s['kick'],s['hook'],s['dek'],s['claims']=k['kicker'],k['headline'],k['body'],k['claims']
def story():
    o=f"""# Storyboard, December 30th, 2026 (BESPOKE, LOOK V2, tone win)

Item: tx-2026-0458. Claims: out/{DATE}/claims.json. Figures: out/{DATE}/figures.json.
Chassis (spine): {CH}

## Synthesis
Base treatment: object, with its kettle cover, rail crossing and everyday way in. Grafted from time: one steel bay per minute, the early sleeve on the steam pipe, and the turn where a model with a fair score was dropped. Grafted from place: the flare over the marsh and the empty chair before the alarm wall. New in the room: the strip chart recorder in place of a console and hands, and after the first panel a blank slate on a neighbor's porch in place of the heater tubes.
Declined: a shower head, a pressure cooker and a washer and dryer (three more kitchen jokes would shrink the plant), an operator's hands at a screen (weak kit hands on the last decks), a row of five pipes in plan (a flat chart).

## Tone
win, bright and clear. A thing that worked in part, told plainly, with the part that didn't given its own frame.

## Accent
signal pink {ACC}. Meaning (copy word for word into every brief): {MEAN}

## Continuity devices
CONTINUITY: MOTIF_EVOLUTION, VALUE_ARC
(MOTIF_EVOLUTION is the early signal. Pink steam, a pink flag, pink ties, a pink sleeve, pink tags, then none once the deck reaches the model that was dropped and the results nobody has counted. VALUE_ARC runs from a morning kitchen through noon outdoors to sundown and a warm lit wall.)
1. Pink appears only on a warning raised before the alarm, on 1, 3, 4, 5 and 6.
2. The flare over the marsh comes back small on 8, seen from a neighbor's porch.
3. One palette of butter, turquoise enamel, red oxide, marsh green, cobalt and cream.

### Palette

| token | hex | role |
|---|---|---|
| accent | {ACC} | only a warning raised before the alarm |
| butter | #FFD36A | floors, tile, light |
| turquoise | #1FA7A0 | enamel, water |
| red oxide | #C8452B | structural steel, valve |
| marsh | #3F8F45 | grass |
| cobalt | #1F56C4 | sky, sweep |
| cream | #FBF0D2 | paper, windows, brick |

## CRAFT PLAN
| slide | shot | largest object, and how it is modelled |
|---|---|---|
"""
    for s in S: o+=f"| {s['n']:02d} | {s['shot']} | {s['big']} |\n"
    o+="""
Showstopper frame: 04, the straight track with 12 lit ties, its depth made by stones close enough to touch, contact shadow under every tie, and rails running to a point under a huge sky
Tonal arc: butter kitchen 01, marsh sunrise 02, violet workbench 03, blue noon 04, emerald from above 05, coral alley 06, cobalt studio 07, honey sundown 08, honey control room 09

VALUE CUT: frame 7, the pink goes out and the deck steps indoors to a clean studio cutaway.

## SLIDE DOSSIERS

"""
    for s in S:
        d={'slide':s['n'],'layout':s['layout'],'primary_image':{'subject':s['subj'],'rect':[0,0,1080,1350],'bleeds':['top','left','right','bottom']},'accent':ACC if s['acc'] else 'none','claims':s['claims'],'type':{'hook':s['hook'],'dek':s['dek']},'job':s['why'],'numerals':s['nums']}
        if s['fig']: d['data_in_art']={'figure':s['fig'][0],'drives':s['fig'][1]}
        d['composition']={'structure':'BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).','bands':f"Top third, the setting with real tone and light and the type where the seat falls ({s['seat']}). Middle third, {s['subj'][:150]}. Bottom third, modelled ground or surface with contact shadow and grain to the frame edge.",'focal':s['big']}
        d['art']={'technique':'txthree','why_this_technique':s['why'],'palette':'win tone, butter, turquoise, red oxide, marsh green and cobalt from the Sabine coast, pink only on '+MEAN,'value_structure':'LOOK V2 win, shadows lean teal or violet, no near black field, the subject at least half the frame.'}
        d['verbatim']=[]
        d['acceptance']=[f"the headline reads '{s['hook']}'",f"the largest object is present and modelled with material and contact at 432 px, {s['subj'][:90]}",f"{s['h']} owns at least a third of the frame height, 190 px or more tall at 432 px wide",'the type is seated with CH.seat where the picture left quiet, never on a plate','no legible text, logo or brand mark is drawn in the art']
        if s['fig']: d['acceptance'].append('a viewer can count it at full size: '+s['fig'][1])
        d['risks']=[s['note']]
        d['depth']={'camera':s['camera'],'eye':s['eye'],'horizon':s['hor'],'cues':['CAST_SHADOW','OCCLUSION','RELATIVE_SIZE','FORM_SHADING']}
        o+='```yaml\n'+fmt(d)+'```\n\n'
    (D/'storyboard.md').write_text(o)
    json.dump({'hex':ACC,'name':'signal_pink','meaning':MEAN,'frames':[s['n'] for s in S if s['acc']]},open(D/'accent.json','w'),indent=1)
    json.dump({'hardest_frame':4,'visual_argument':"A kettle about to whistle asks what an early warning is worth. The deck shows what a steam dip can cost, then counts the minutes in railroad ties and pipe bays until a gloved hand acts. Then the pink goes out. One model is dropped, a neighbor's slate waits for a count of flares, and the deck ends on an empty chair.",'build_risk':'Frame 4 must keep 12 lit ties countable at 432 px, frame 5 needs 18 large bays in one fold, and frame 6 needs a glove that grips.','distinct_from_recent':"December 25th was a clinic, the 26th a Gulf beach, the 27th a pool and street lamps, the 28th a freeway ramp, the 29th a reading room. This deck is a kitchen range, a flare over marsh, a chart recorder, a rail crossing, a pipe from the air, a valve wheel, a cutaway, a slate on a porch and an empty control room."},open(D/'art_plan.json','w'),indent=1)
def rot(s,k): return S[k-1] if 1<=k<=9 else None
def briefs():
    FL={1:[],2:[],3:[],4:['lead_minutes'],5:['sooner_lo','sooner_hi'],6:['alerts_acted'],7:['score_right','score_of'],8:[],9:['alarm_tags']}
    for s in S:
        n=s['n'];nn=f'{n:02d}'
        nb=''.join(f"- frame {q['n']}: {q['subj']}. Shot: {q['shot']}. Type: {q['seat']}\n" for q in (rot(s,n-1),rot(s,n+1)) if q)
        acc=(f"It IS on this frame, and only here: {s['accuse']}. It must be visible at thumb size, and take less than eight percent of the frame." if s['acc'] else 'It is NOT on this frame. Keep every pink, magenta and rose here clearly away from that hue.')
        fl='\n'.join(f'- `FIG.{k}` = {FIG[k]}' for k in FL[n]) or 'None. Draw no count that a viewer could take for data.'
        t=f"""# Slide brief, frame {n} of 9, {DATE} (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: at its Port Arthur refinery TotalEnergies has been piloting a Honeywell AI that warns coker operators of trouble before the alarm does. Some of it worked, one model was dropped, and the results are the companies' own.

## Paths
- slides dir: `out/{DATE}/slides`, your file `out/{DATE}/slides/slide-{nn}.html`
- your private render dir: `out/{DATE}/work/render-{nn}`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/{DATE}/slides --render-dir out/{DATE}/work/render-{nn} --nn {nn}`. Never render into `out/{DATE}/render`.
- concepts: `runs/carousel/{DATE}/briefs/slide-{nn}.concepts.md` (three concepts, your pick and why)
- longer notes: `out/{DATE}/work/notes-{nn}.md`
- scratch only inside `out/{DATE}/work/`, never /tmp
- the spine: `{CH}` (read it once, its header lists the shared models). A working test on this spine: `out/{DATE}/work/kit/slides/slide-01.html`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, {{ stage: false }})`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
{s['why']}

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: {s['subj']}
- shot: {s['shot']}
- world: {s['world']}
- largest object and how it is modelled: {s['big']}
- how to build it: {s['build']}
- type seat suggested: {s['seat']}
- hard notes: {s['note']}

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `{s['kick']}`
- counter: `{nn} / 09`
- headline (verbatim): `{s['hook']}`
- dek (verbatim): `{s['dek']}`
- labels: []
- claim ids (the `src` furniture): `{' '.join(s['claims'])}`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone win: bright, clear, optimistic, saturated, butter light, cobalt sky, turquoise and marsh green. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.win` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean teal or violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal pink {ACC}, means exactly: {MEAN}. It appears only on that, and never as a label. {acc}
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
{nb}Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 25: exam room, adding machine tapes, paper piles, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps.

## The figures (window.FIG, exactly)
{fl}

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text
{'- a viewer can count it at full size: '+s['fig'][1]+chr(10) if s['fig'] else ''}- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
"""
        (D/'briefs'/f'slide-{nn}.md').write_text(t)
story()
if 'briefs' in sys.argv: briefs()
