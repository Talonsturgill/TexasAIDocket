import json, sys
D='2026-12-16'; R='out/'+D
st=json.load(open(R+'/treatments/street.json')); F={f['slide']:f for f in st['frames']}
cp=json.load(open(R+'/copy.json'))['slides']; C={v['n']:v for v in cp.values()}
fig=json.load(open(R+'/figures.json'))
FIGS={1:[],2:['alpr_since','flock_since','skip_lines'],3:['cameras_total','cameras_grant'],4:['retention_days'],5:[],6:['reasons_count'],7:['neighbour_count','neighbour_cities'],8:['bills_filed'],9:[]}
TITLES={1:'THE DARK LENS, COVER',2:'THE ROAD THROUGH TIME',3:'THE COUNT',4:'THE MEMORY',5:'THE PERSON',6:'THE ANSWER',7:'THE NEIGHBOURS',8:'THE CAPITOL',9:'CLOSE, PAST THE CITY LIMIT'}
ACC={1:'the lit lens of the Falcon at the curb',2:'the lens of the pole standing at the 2022 line',3:'none on this frame (no lens is recording on a count relief); the accent is ABSENT',4:'none on this frame; the accent is ABSENT',5:'the lit lens above the man and his car',6:'none; the lens is DARK (CH.DARK_LENS), and the accent is ABSENT',7:'none; the accent is ABSENT',8:'none; the accent is ABSENT',9:'one small far lens still lit on a state road beyond the sign (illustrative); the near pole is dark'}
for n in range(1,10):
  f=F[n]; c=C[n]; fv={k:fig[k]['value'] for k in FIGS[n]}
  nb=[]
  for m in (n-1,n+1):
    if 1<=m<=9: g=F[m]; nb.append(f"- frame {m}: {TITLES[m]}. Know {g['know']} Picture: {g['subject']}. Render {g['render']}.")
  b=f"""# Slide brief, frame {n} of 9, {D} (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## Paths
- slides dir: `{R}/slides`, your file `{R}/slides/slide-{n:02d}.html`
- your private render dir: `{R}/work/render-{n:02d}`. Render with `python3 scripts/carousel/render_one.py --slides-dir {R}/slides --out-dir {R}/work/render-{n:02d} --only {n}`. Never render into `{R}/render`.
- concepts: `{R}/briefs/slide-{n:02d}.concepts.md` (three concepts, your pick and why)
- the spine chassis: `assets/js/deck/2026-12-16-darklens-bespoke.js` (global `CH`). It declares tone watch, light az -70 el 14 (a low coral key from the west), sky preset v2watch, accent #E0956A. It builds one kit model the kit lacks: `grant_tag` (options w, h, a small unlettered brass grant plate). It exposes `CH.POLE` (the one Falcon: `K.make('plate_reader', Object.assign({{}}, CH.POLE, {{state:'on'|'off'}}))`, its `userData.lens` is the lens mesh), `CH.CAR` (the one sedan, silver blue: `K.make('sedan', CH.CAR)`), `CH.ACCENT`, `CH.accentMat()` (assign it to a recording lens only), `CH.DARK_LENS`, palette constants `CH.LIMESTONE CH.GRANITE CH.SIGN_GREEN CH.ASPHALT CH.PAINT CH.CLAY CH.OLIVE CH.LED`, and the helpers `CH.boot`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.aim`, `CH.project`, `CH.pin`, `CH.lampGlow`, `CH.rig`, `CH.put`, `CH.leader`. Call `CH.installKit(K, THREE, TXT)` once after initKit (CH.boot does it). A shipped bespoke slide for file shape: `runs/carousel/2026-12-15/slides/slide-03.html` (copy the shape, never the picture).

## The beat
{TITLES[n]}. Feel {f['feel']} Know {f['know']} {' '.join(f['claims'])}. Figure: {f['figure']}

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
{f['subject']}. {f['hero_state']} {f['picture']} Render route suggested: {f['render']}. Bleeds: {', '.join(f['bleeds'])}.{' THIS IS THE HARDEST FRAME.' if n==4 else ''}

Type place suggested: {f['layout']} (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `{c['kicker']}`
- counter: `{n:02d} / 09`
- headline (verbatim): `{c['headline']}`
- dek (verbatim): `{c['body']}`
- labels: {json.dumps(c.get('labels',[]))}
- claim ids (the `src` furniture): `{c.get('cite',' '.join(c['claims']))}`

Every sentence stays word for word.

## The spine
- Tone watch, `TXT.V2_WORLD.watch` / `v2watch`: violet over rose sky, a coral key low in the west, plum fill, shadows lean violet and navy, never black. Night frames are blue violet night under cool LED streetlights, never a black field. Grey mid tones and near black are measured by value_register.
- THE ACCENT, dusk gold #E0956A, means exactly: a Flock lens that is recording. On this frame: {ACC[n]}. Never anywhere else, never a label, never on type.
- The one pole: the kit plate_reader (Falcon), black pole, dual solar panels, no logo. The one car: silver blue sedan CH.CAR. Streetlights are always cool LED (CH.LED).
- Palette: Austin chalk limestone #EDE6D6, Blackland clay, live oak and cedar elm olive, TxDOT sign green #1E6B4A, plum leaned asphalt #4A3C55, bead white paint #F4F1EA, sunset red granite #9A3B2A only at the Capitol.
- Honesty: no Flock logo or lettering; no likeness of a real person (the chief and the lieutenant are never drawn as likenesses); no legible plate number or text in the art; numerals go in DOM pills from FIG; never tie the governor's pause or the comptroller's ban to the chief's decision; no camera location in Round Rock is claimed as a real address.

## The neighbours
{chr(10).join(nb)}
Do not pick the same world, camera or medium as either neighbour.

## What the last four decks drew (do not repeat)
Dec 15 explainer: a driverless truck cab, an empty air ride seat, interstate concrete, machined aluminium columns. Dec 11 wonder: wildfire, drones, an unmarked helicopter over Panhandle grass. Dec 9 watch: courtroom paper, a signature line, brass. Dec 8 win: a lab robot hand.

## The figures (window.FIG, exactly)
`{json.dumps(fv)}`

What the art must carry: every count or length drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the accent appears only as described above, and only as a recording lens
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md: could only have been made for this sentence, one idea in a second, composed not placed, crafted to the edges, unlike its neighbours, honest
"""
  open(f'{R}/briefs/slide-{n:02d}.md','w').write(b)
print('ok')
