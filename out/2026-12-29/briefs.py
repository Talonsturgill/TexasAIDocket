import json,os
D="2026-12-29"; p=json.load(open(f"out/{D}/work/plan.json")); S=p["S"]; F=p["FIGS"]
os.makedirs(f"runs/carousel/{D}/briefs",exist_ok=True)
story="Jaxsen Day, a UT Austin doctoral student with low vision, built an AI workflow so research papers could be read aloud to him properly, and UT is scaling it into ClearDay because the papers themselves were the problem."
def figs(i):
    v=F[i] if isinstance(F,list) else F.get(str(i+1),F.get(f"S{i+1}",{}))
    return v
for i,s in enumerate(S):
    n=i+1; nn=f"{n:02d}"
    nb=[f"- frame {m}: {S[m-1]['subj']}. Shot: {S[m-1]['shot']}. Type: {S[m-1]['seat']}" for m in (n-1,n+1) if 1<=m<=9]
    f={k:p["FIG"][k] for k in (figs(i) or [])}
    fig=f"`{json.dumps(f)}`\nEvery count drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art." if f else "None. Draw no count that a viewer could take for data."
    acc=("It IS on this frame, at least half a percent and under eight percent of it, unlit so the grade keeps its hue (CH.accentMat, or the glow and edge options of research_page)." if s["acc"] else "It is NOT on this frame. Keep every teal, green and mint here clearly away from that hue.")
    lab=json.dumps(s["lab"])+(" set as accent-free pills with CH.pin, each beside its own page" if s["lab"] else "")
    t=f"""# Slide brief, frame {n} of 9, {D} (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: {story}

## Paths
- slides dir: `out/{D}/slides`, your file `out/{D}/slides/slide-{nn}.html`
- your private render dir: `out/{D}/work/render-{nn}`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/{D}/slides --render-dir out/{D}/work/render-{nn} --nn {nn}`. Never render into `out/{D}/render`.
- concepts: `runs/carousel/{D}/briefs/slide-{nn}.concepts.md` (three concepts, your pick and why)
- longer notes: `out/{D}/work/notes-{nn}.md`
- scratch only inside `out/{D}/work/`, never /tmp
- the spine chassis: `assets/js/deck/{D}-readingroom-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone people, light az -52 el 24, sky v2people, accent #19E3C2. Shared models installed by `CH.boot` and made with `K.make`: `research_page` (layout two, scramble, half, html, easy or keep), `enlarged_sheet`, `oversized_desk`, `brick_laptop`, `headphones`, `rubber_stamp`, `smartphone`, `bankers_lamp` (lod "low" for the far ones). Colour names CH.PAPER INKBAR PECAN OAK LIMESTONE CHALK TERRACOTTA PLUM BRASS TEAL CORAL MUSTARD EMERALD CHARCOAL PUTTY. Helpers include CH.wood CH.woodMat CH.pageBars CH.pageTex CH.stampMark CH.coil CH.rb CH.lathe CH.tubeOf CH.accentMat CH.boot CH.stage CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file. NEVER edit the chassis, other artists are using it.
- working kit tests on this spine: `out/{D}/work/kit/slides/slide-01.html` to `slide-04.html`, renders in `out/{D}/work/kit/r/`. Flat test shots, beat them by a mile. A shipped bespoke slide for file shape, including the TXT.film call the Reel's motion needs: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: render with `TXT.snapshot(R, {{ stage: false }})`. White paper clips under a strong key, so keep a shaded side on anything white. The headphones' cord starts slightly off the cup, so hide that join or route your own. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Four cores are shared by nine artists, so keep shadow maps and sample counts sensible.

## The beat
{s['beat']}

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: {s['subj']}
- shot: {s['shot']}
- world: {s['world']}
- largest object and how it is modelled: {s['obj']}
- how to build it: {s['kit']}
- why: {s['why']}
- type seat suggested: {s['seat']}
- hard notes: {s['notes']}

What the judges have marked down on every recent deck: a row of small things in a thin band, a flat empty field holding the type, a kit figure seen small and from behind, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `{s['k']}`
- counter: `{nn} / 09`
- headline (verbatim): `{s['h']}`
- dek (verbatim): `{s['d']}`
- labels: {lab}
- claim ids (the `src` furniture): `{s['c']}`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone people: warm, close, golden, saturated, apricot and coral and terracotta light against violet shade. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.people` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean violet, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, signal aqua #19E3C2, means exactly: {p['MEAN']}. It appears only on that, and never as a label. {acc}
- Honesty: no logo, no brand, no real building, no likeness of a real person. No legible words or digits in the art, only bars and marks. Numerals only in DOM type from the copy. Disability is never drawn as pitiful, and never with a wheelchair or eye symbol.

## The neighbours
{chr(10).join(nb)}
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board, page in the sand, tiles, pilings, mailbox, gate. Dec 27: city pool, patchwork quilt, street lamps, hospital tower, breaker switches, boots, door frame, binders, lifeguard stands, coin jar. Dec 28: freeway ramps, street sweeper, brass balance, lineup wall, index drawer, wall clock.

## The figures (window.FIG, exactly)
{fig}

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the picture says its beat without the text{', and the count drawn matches FIG' if f else ''}
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
"""
    open(f"runs/carousel/{D}/briefs/slide-{nn}.md","w").write(t)
