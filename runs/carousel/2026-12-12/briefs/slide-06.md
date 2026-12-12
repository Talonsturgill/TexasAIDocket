# Slide brief, frame 6 of 9, 2026-12-12 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
FOUR TASKS. Know the team built algorithms for inpainting, style transfer, cartoonization and motion blur correction. c11. Figure task_count. Picture: a two by two relief of one block of the creek, one task per cell.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): see the dossier below. Type place suggested: centred across the top band (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `Four tasks`
- counter: `06 / 09`
- headline (verbatim): `The team built algorithms for four image tasks.`
- dek (verbatim): `They are inpainting, style transfer, cartoonization and motion blur correction.`
- claim ids (the `src` furniture): `c11`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, and add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 3 only. Every other sentence stays word for word.
Honesty: UT Austin's account names Pixel phones and NO single feature (c23). Never draw a phone showing an interface, an editing app, an object being erased, or any Google or Pixel mark, logo or camera bar. The people are generic kit people, never a likeness of Shakkottai, Caramanis, Rout or Dimakis: backs, hands, three quarters away, small. The tiles are the deck's own creek photograph, painted in code by `CH.picture(u, v)` and drawn by the chassis model `pixel_tile_field`, so every tile frame shows the SAME picture. No legible text, logo or numeral in the art.
LOOK V2, win tone: vivid colour, cerulean sky, butter key, teal fill, violet and navy shadows, never black; round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register. The cure is the light, never a darker grade.
THE ACCENT is predicted ember #FF7A45 and means ONE thing: the pixels the model predicted rather than saw. Use `CH.accentMat(K)` or the `predicted` option of `pixel_tile_field`, only on tiles the model predicted. Never on water, stone, sand, a phone, a label or the type.

## The figures (window.FIG, exactly)
`{"task_count": 4}`

What the art must carry: the drawn parameter named in the dossier data_in_art, read from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## The dossier
```yaml
slide: 6
layout: GRID
primary_image:
  subject: "a two by two relief of the same block of the creek picture between raised limestone mullions, one cell inpainted with an ember hairline, one restyled in a ceramic glaze, one stepped into flat cartoon terraces, one streaked on its left half and sharp on its right"
  rect: [0, 380, 1080, 940]
  bleeds: [bottom]
accent: '#FF7A45'
claims: [c11]
type:
  kicker: "Four tasks"
  hook: "The team built algorithms for four image tasks."
  dek: "They are inpainting, style transfer, cartoonization and motion blur correction."
job: "FOUR TASKS. Know the team built algorithms for inpainting, style transfer, cartoonization and motion blur correction. c11. Figure task_count. Picture: a two by two relief of one block of the creek, one task per cell."
numerals: []
depth:
  projection: orthographic_relief
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION]
composition:
  bands: "Top third, the sky2d band carrying the hook. Middle third, the top two cells, inpainting and style transfer. Bottom third, the cartoon terraces and the streaked to sharp cell with raised mullions casting shadow."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "a two by two relief of the same block of the creek picture between raised limestone mullions"
art:
  technique: "txbench relief, TXLOOK.reliefLight(), quantised and streaked height fields, limestone mullions, TXLOOK.css pills for the task names"
  why_this_technique: "FOUR TASKS. Know the team built algorithms for inpainting, style transfer, cartoonization and motion blur correction. c11. Figure task_count. Picture: a two by two relief of one block of the creek, one task per cell."
  palette: win tone cerulean sky, butter key, teal fill, violet and navy shadows, never black; Austin limestone #EDE6D6, live oak green, comal creek blue #2A7A9E; predicted ember #FF7A45 for the pixels the model predicted rather than saw, only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the largest object, the four cells and their mullions, is present and modelled, never a flat primitive"
- "the largest object, the four cells and their mullions, owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
- "predicted ember appears only on tiles the model predicted"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: task_count
  drives: "cell count, a grid of FIG.task_count cells laid out by code, throwing if it is not 4 cells in a square"
```

## The spine
- chassis: `assets/js/deck/2026-12-12-creekpixels-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `win`, accent `#FF7A45` meaning: the pixels the model predicted rather than saw). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.follow`, `CH.project`, `CH.put`, `CH.pin`, `CH.accentMat`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rig`, `CH.rigSpec`, `CH.rigOpts`, `CH.unacne`, `CH.ortho`, `CH.studioOpts`, `CH.roomOpts`, `CH.leader`, `CH.bearing`, `CH.svg`, `CH.rectOf`, `CH.footWash`, `CH.post`, `CH.picture(u,v)` (the creek photograph, rgb 0..1), `CH.noise(i,j,seed)`, `CH.tileColour(i,j,cols,rows,t,seed)`. Read the chassis file for exact signatures. Do NOT use `CH.darkRoom`, `CH.pool`, `CH.typeDark` or `CH.dress`.
- models the chassis builds (call `K.make` after `CH.boot`): `pixel_tile_field` ({ cols, rows, pitch, t 0 noise..1 picture, seed, hole [i0,j0,i1,j1] cut to the grout, predicted [box] drawn rimmed in the accent and raised by rise m, heightMin, heightMax, glaze }; userData.tileAt(i,j)), `glass_slab` ({ w, h, t, seed, cols, rows }), `sand_timer` ({ seconds, flow, run 0..1, r, h }; sand volume = seconds x flow), `wye_fitting` ({ inlets, bore, len, spread, cut, flow }), `phone_slab` (dark screen, unbranded), `whiteboard` ({ w, h, squares }). KIT TEST at `out/2026-12-12/tmp/chassis_test/render/slide-01.png`: the tiles read well; the wye is crude up close (refine it in your own frame code or keep it lit and large with real machining detail); the hourglass is plain, so light the glass with a rim and give the oak grain. Every other model is a kit model in ARSENAL.md (person, live_oak, creek, laptop, desk, monitor, server_row, bench, bound_transcript, conference_table ...). Never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-12/slides/slide-06.html`
- render privately: copy only your slide into `out/2026-12-12/work/src-06/` and run `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-12/work/src-06 --out-dir out/2026-12-12/work/render-06 --only 6`. Never render into `out/2026-12-12/render`. Keep every scratch file inside `out/2026-12-12/`.
- your concepts: `out/2026-12-12/briefs/slide-06.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-11/slides/slide-08.html` (swap its chassis script for this deck's). It shows CH.boot, CH.stage, TXT.sky, CH.project, CH.develop, CH.seat, TXLOOK.footWash and TXDECK.finish.

## The neighbours
- frame before: THE PREDICTION. Feel the missing part arrive. Know the team's 2023 arXiv preprint reports outperforming earlier posterior sampling methods on tasks including block inpainting, by its own account. c24 c25. Figure none. Picture: a 30 cm macro of ember rimmed tiles rising into the pit.
- frame after: THIRTY SECONDS. Feel the speed. Know Shakkottai says classic methods take minutes to hours and the team reduced it to 30 seconds. c9 c10. Figure seconds_after. Picture: an hourglass whose sand volume is set from 30 seconds, on Austin limestone.

## What already ran, so do not repeat it
Dec 11 a wildfire range, an unmarked helicopter and mint flight paths under a wonder sky. Dec 9 paper, ink and brass in a law library at a rose dusk. Dec 8 a bimanual robot on a bright lab bench. Dec 7 an index card drawer, a seawall, a records room. The week's judges charged on every deck: no contact or grime where things meet the ground, primitives where a kit model belongs, type fighting the art, the largest object left unmodelled, objects in a void, dead empty regions, mannequin people, a hero under a tenth of the frame.
