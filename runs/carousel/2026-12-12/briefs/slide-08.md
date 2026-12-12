# Slide brief, frame 8 of 9, 2026-12-12 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
BUILT TO TRAVEL. Feel that it was built to be picked up. Know the methods were built in PyTorch and JAX, which the department says helped them move into Google's pipeline, and Shakkottai says it became the top trending project on Hugging Face. c13 c15. Figure framework_count. Picture: a cutaway wye fitting, two inlets merging into one outlet.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): see the dossier below. Type place suggested: bottom left under the fitting (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `Built to travel`
- counter: `08 / 09`
- headline (verbatim): `The methods were built in both PyTorch and JAX.`
- dek (verbatim): `The department says that helped them move directly into Google's product pipeline. Shakkottai says it became the top trending project on Hugging Face.`
- claim ids (the `src` furniture): `c13 c15`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, and add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 3 only. Every other sentence stays word for word.
Honesty: UT Austin's account names Pixel phones and NO single feature (c23). Never draw a phone showing an interface, an editing app, an object being erased, or any Google or Pixel mark, logo or camera bar. The people are generic kit people, never a likeness of Shakkottai, Caramanis, Rout or Dimakis: backs, hands, three quarters away, small. The tiles are the deck's own creek photograph, painted in code by `CH.picture(u, v)` and drawn by the chassis model `pixel_tile_field`, so every tile frame shows the SAME picture. No legible text, logo or numeral in the art.
LOOK V2, win tone: vivid colour, cerulean sky, butter key, teal fill, violet and navy shadows, never black; round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register. The cure is the light, never a darker grade.
THE ACCENT is predicted ember #F6913E and means ONE thing: the pixels the model predicted rather than saw. Use `CH.accentMat(K)` or the `predicted` option of `pixel_tile_field`, only on tiles the model predicted. Never on water, stone, sand, a phone, a label or the type.

## The figures (window.FIG, exactly)
`{"framework_count": 2}`

What the art must carry: the drawn parameter named in the dossier data_in_art, read from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## The dossier
```yaml
slide: 8
layout: DOCUMENT
primary_image:
  subject: "a machined stainless wye fitting cut away on its near side, two inlet pipes joining one outlet, a glossy stream flowing through both inlets and merging, on a granite plinth"
  rect: [0, 340, 1080, 980]
  bleeds: [left]
accent: 'none'
claims: [c13, c15]
type:
  kicker: "Built to travel"
  hook: "The methods were built in both PyTorch and JAX."
  dek: "The department says that helped them move directly into Google's product pipeline. Shakkottai says it became the top trending project on Hugging Face."
job: "BUILT TO TRAVEL. Feel that it was built to be picked up. Know the methods were built in PyTorch and JAX, which the department says helped them move into Google's pipeline, and Shakkottai says it became the top trending project on Hugging Face. c13 c15. Figure framework_count. Picture: a cutaway wye fitting, two inlets merging into one outlet."
numerals: []
depth:
  eye: 0.5
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, AERIAL, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, the sweep wall in teal. Middle third, the cutaway wye fitting with its two inlets merging. Bottom third, the granite plinth with a machined edge and the fitting's contact shadow."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "a machined stainless wye fitting cut away on its near side"
art:
  technique: "txthree, TXT.studio(R,{tone:'win'}), CH wye_fitting with FIG.framework_count inlets via TXT.lathe and TXT.tube, TXLOOK.css pills naming the inlets"
  why_this_technique: "BUILT TO TRAVEL. Feel that it was built to be picked up. Know the methods were built in PyTorch and JAX, which the department says helped them move into Google's pipeline, and Shakkottai says it became the top trending project on Hugging Face. c13 c15. Figure framework_count. Picture: a cutaway wye fitting, two inlets merging into one outlet."
  palette: win tone cerulean sky, butter key, teal fill, violet and navy shadows, never black; Austin limestone #EDE6D6, live oak green, comal creek blue #2A7A9E; predicted ember #F6913E for the pixels the model predicted rather than saw, only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the largest object, the wye fitting, is present and modelled, never a flat primitive"
- "the largest object, the wye fitting, owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
- "no predicted ember anywhere in the frame"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: framework_count
  drives: "inlet count, the fitting builds FIG.framework_count inlet pipes, throwing on any other count"
```

## The spine
- chassis: `assets/js/deck/2026-12-12-creekpixels-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `win`, accent `#F6913E` meaning: the pixels the model predicted rather than saw). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.follow`, `CH.project`, `CH.put`, `CH.pin`, `CH.accentMat`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rig`, `CH.rigSpec`, `CH.rigOpts`, `CH.unacne`, `CH.ortho`, `CH.studioOpts`, `CH.roomOpts`, `CH.leader`, `CH.bearing`, `CH.svg`, `CH.rectOf`, `CH.footWash`, `CH.post`, `CH.picture(u,v)` (the creek photograph, rgb 0..1), `CH.noise(i,j,seed)`, `CH.tileColour(i,j,cols,rows,t,seed)`. Read the chassis file for exact signatures. Do NOT use `CH.darkRoom`, `CH.pool`, `CH.typeDark` or `CH.dress`.
- models the chassis builds (call `K.make` after `CH.boot`): `pixel_tile_field` ({ cols, rows, pitch, t 0 noise..1 picture, seed, hole [i0,j0,i1,j1] cut to the grout, predicted [box] drawn rimmed in the accent and raised by rise m, heightMin, heightMax, glaze }; userData.tileAt(i,j)), `glass_slab` ({ w, h, t, seed, cols, rows }), `sand_timer` ({ seconds, flow, run 0..1, r, h }; sand volume = seconds x flow), `wye_fitting` ({ inlets, bore, len, spread, cut, flow }), `phone_slab` (dark screen, unbranded), `whiteboard` ({ w, h, squares }). KIT TEST at `out/2026-12-12/tmp/chassis_test/render/slide-01.png`: the tiles read well; the wye is crude up close (refine it in your own frame code or keep it lit and large with real machining detail); the hourglass is plain, so light the glass with a rim and give the oak grain. Every other model is a kit model in ARSENAL.md (person, live_oak, creek, laptop, desk, monitor, server_row, bench, bound_transcript, conference_table ...). Never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-12/slides/slide-08.html`
- render privately: copy only your slide into `out/2026-12-12/work/src-08/` and run `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-12/work/src-08 --out-dir out/2026-12-12/work/render-08 --only 8`. Never render into `out/2026-12-12/render`. Keep every scratch file inside `out/2026-12-12/`.
- your concepts: `out/2026-12-12/briefs/slide-08.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-11/slides/slide-08.html` (swap its chassis script for this deck's). It shows CH.boot, CH.stage, TXT.sky, CH.project, CH.develop, CH.seat, TXLOOK.footWash and TXDECK.finish.

## The neighbours
- frame before: THIRTY SECONDS. Feel the speed. Know Shakkottai says classic methods take minutes to hours and the team reduced it to 30 seconds. c9 c10. Figure seconds_after. Picture: an hourglass whose sand volume is set from 30 seconds, on Austin limestone.
- frame after: WHERE IT WENT. Feel it is done and in a Texan's hand. Know Google researchers noticed the paper and invited Rout for an internship, he joined Google DeepMind, the collaboration produced four co-authored papers and the code is on GitHub. c18 c21 c16 c14 c22. Figure papers. Picture: the cover's creek whole, a person on the ledge with a dark phone, four bound papers beside them, the settled block marked by an ember hairline.

## What already ran, so do not repeat it
Dec 11 a wildfire range, an unmarked helicopter and mint flight paths under a wonder sky. Dec 9 paper, ink and brass in a law library at a rose dusk. Dec 8 a bimanual robot on a bright lab bench. Dec 7 an index card drawer, a seawall, a records room. The week's judges charged on every deck: no contact or grime where things meet the ground, primitives where a kit model belongs, type fighting the art, the largest object left unmodelled, objects in a void, dead empty regions, mannequin people, a hero under a tenth of the frame.
