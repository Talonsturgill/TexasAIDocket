import json,sys
from pathlib import Path
sys.path.insert(0,'out/2026-12-31/tmp')
from plan import S,ACC,MEAN,ACCF,NAME,CH
C=json.load(open('out/2026-12-31/copy.json'))['slides']; F=json.load(open('out/2026-12-31/figures.json'))
D='2026-12-31'; B=Path(f'runs/carousel/{D}/briefs'); B.mkdir(parents=True,exist_ok=True)
for s in S:
    n=s['n']; nn=f'{n:02d}'; c=C[f'S{n}']; figs=[]
    for k in dict.fromkeys(([s['fig'][0]] if 'fig' in s else [])+[b for _,b in s.get('nums',[])]+(['caught_before'] if n==4 else [])+(['keys_total'] if n==7 else [])): figs.append(f"- `FIG.{k}` = {json.dumps(F[k]['value'])}")
    nb=lambda m: f"- frame {m}: {S[m-1]['subj']}. Shot: {S[m-1]['shot']}, {S[m-1]['cam']}. Type: {S[m-1]['seat']}" if 1<=m<=9 else ''
    acc=(f"It IS on this frame, as the plan above says, and nowhere else on it. It must be visible at thumb size, and take less than eight percent of the frame." if n in ACCF else "It is NOT on this frame. Draw nothing orange here.")
    t=f"""# Slide brief, frame {n} of 9, {D} (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: state law has said for a year that you must be told when AI is used in your care, and Texas health officials now propose that ambulance services file a policy for telling you, on a list that the next paragraph then lifts for many of them.

## Paths
- slides dir: `out/{D}/slides`, your file `out/{D}/slides/slide-{nn}.html`
- your private render dir: `out/{D}/work/render-{nn}`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/{D}/slides --render-dir out/{D}/work/render-{nn} --nn {nn}`. Never render into `out/{D}/render`.
- concepts: `runs/carousel/{D}/briefs/slide-{nn}.concepts.md` (three concepts, your pick and why)
- longer notes: `out/{D}/work/notes-{nn}.md`
- scratch only inside `out/{D}/work/`, never /tmp
- the spine: `{CH}` (read its header and its kit once; the header lists the shared models). Working tests on this spine: `out/{D}/work/kit/slides/slide-01.html` (ambulance rear, doors open), `slide-02.html` (ambulance front), `slide-03.html` (cot and monitor), with renders beside them in `out/{D}/work/kit/render/`. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, {{ stage: false }})`. White clips under a strong key, so keep a shaded side on anything pale. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible, and put `window.FIG` in the slide from the figures below.

## The beat
{s['why']}

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: {s['subj']}
- shot: {s['shot']}, {s['cam']}
- world: {s['world']}
- largest object and how it is modelled: {s['obj']}
- how to build it: {s['build']}
- type seat suggested: {s['seat']}
- hard notes: {s['note']}

What the judges have marked down on every recent deck: art that reads as abstract terrain, a row of small things in a thin band, a flat empty field or wall band holding the type, large areas of blur, a kit figure or kit hand, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `{c['kicker']}`
- counter: `{nn} / 09`
- headline (verbatim): `{c['headline']}`
- dek (verbatim): `{c['body']}`
- labels: {json.dumps(c['labels'])}
- claim ids (the `src` furniture): `{' '.join(c['claims'])}`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: a clear bright morning, cerulean and cobalt over peach, cream and mint, saturated. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean indigo, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, ember orange {ACC}, means exactly: {MEAN}. It appears only on that, and never as a label. {acc}
- Honesty: no logo, no brand, no emblem, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy.

## The neighbours
{nb(n-1)}
{nb(n+1)}
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 26: Gulf beach, cylinders, hook board, pilings, mailbox, gate. Dec 27: city pool, quilt, street lamps, hospital tower, breaker switches, boots, binders, lifeguard stands. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock. Dec 29: oversized desk, laptop and headphones, search slabs, carved tablet, hanging pages, rubber stamp, stone ramp, library lamps. Dec 30: kettle, flare over marsh, strip chart recorder, rail crossing with lit ties, pipe from the air, valve handwheel, cut drums, slate on a porch, empty control room.

## The figures (window.FIG, exactly)
{chr(10).join(figs) or '- none on this frame'}

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and the {NAME[n]} owns at least a third of the frame height
- the picture says its beat without the text
{('- a viewer can count it at full size: '+s['fig'][1]) if 'fig' in s else '- the eye lands on the largest object first'}
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
"""
    (B/f'slide-{nn}.md').write_text(t)
print('ok')
