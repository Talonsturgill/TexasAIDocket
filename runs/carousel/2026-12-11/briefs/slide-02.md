# Slide brief, frame 2 of 9, 2026-12-11 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
WHAT BURNED. Know the 2024 Smokehouse Creek Fire burned more than 1 million acres in the Panhandle, the largest in state history, against more than 2.3 million burned across Texas from 2021 to 2024. c9 c10. Figure smokehouse_share_pct (and the two acreages, square sides computed as square roots). Picture: a material relief of Panhandle survey sections, two nested squares drawn to area, burnt as a measured step down. Dek says drawn to area, not the fire's shape. No accent.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): see the dossier below. Type place suggested: a column beside the relief (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The largest in state history`
- counter: `02 / 09`
- headline (verbatim): `The Smokehouse Creek Fire burned more than 1 million acres of the Panhandle in 2024.`
- dek (verbatim): `More than 2.3 million acres burned across Texas from 2021 to 2024. Both figures are floors, so the squares are drawn to area at those floors, not to the fire's shape.`
- claim ids (the `src` furniture): `c9 c10`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, and add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 7 only. Every other sentence stays word for word.
Honesty: the helicopter is always unmarked (no logo, livery, tail number or insignia) with cockpit glass that reflects sky, never shown crewed and never shown empty, because no source says whether a crew was aboard. The RELLIS demonstration fire was simulated, so frames 3 to 6 at RELLIS show a staked target, never an open wildfire; flame belongs to the Panhandle frames 1 and 7 and the small station on 6 only if staked. No attendee crowd. No legible text, logo, seal or likeness of a real person. People are this story's people at true scale, faces turned to their work or cropped, hands holding what they hold or cropped by an edge, never floating and never a mannequin line up.
LOOK V2, wonder tone: vivid colour, cobalt zenith, peach horizon, honey key, violet shadows, never black; round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register. Smoke is the danger: light it warm (backlit peach and violet), never neutral grey. Char is lifted umber, never a black field. The cure is the light, never a darker grade.

## The figures (window.FIG, exactly)
`{"smokehouse_share_pct": 43}`

What the art must carry: the drawn parameter named in the dossier data_in_art, read from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the nested squares own at least half the frame
- the inner square's area over the outer's equals FIG.smokehouse_share_pct within one percent, computed in code
- no mint anywhere
- the largest object, the nested acreage squares on straw survey sections, is present and modelled, never a flat primitive
- the largest object, the nested acreage squares on straw survey sections, owns at least a third of the frame height at 432 px
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The dossier
```yaml
slide: 2
layout: FIGURE_SCALE
primary_image:
  subject: "Panhandle survey sections as a material relief, two nested squares drawn to area, burnt stubble a measured step below standing straw"
  rect: [0, 380, 1080, 970]
  bleeds: [left, right, bottom]
accent: 'none'
claims: [c9, c10]
type:
  kicker: "The largest in state history"
  hook: "The Smokehouse Creek Fire burned more than 1 million acres of the Panhandle in 2024."
  dek: "More than 2.3 million acres burned across Texas from 2021 to 2024. Both figures are floors, so the squares are drawn to area at those floors, not to the fire's shape."
job: "WHAT BURNED. Know the 2024 Smokehouse Creek Fire burned more than 1 million acres in the Panhandle, the largest in state history, against more than 2.3 million burned across Texas from 2021 to 2024. c9 c10. Figure smokehouse_share_pct (and the two acreages, square sides computed as square roots). Picture: a material relief of Panhandle survey sections, two nested squares drawn to area, burnt as a measured step down. Dek says drawn to area, not the fire's shape. No accent."
numerals:
- value: '1'
  value_from: claims.c9
- value: '2024'
  value_from: claims.c9
- value: '2.3'
  value_from: claims.c10
- value: '2021'
  value_from: claims.c10
depth:
  eye: 30
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, AERIAL, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, standing straw sections with raised fence lines in relief. Middle third, the outer stubble square stepping down with the inner char square inside it. Bottom third, more straw sections in relief, fence lines casting shadow under the key."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "Panhandle survey sections as a material relief"
art:
  technique: "TXBENCH.relief from TXLOOK.sky2d under the chassis key with TXLOOK.reliefLight, straw, stubble and lifted char albedos, raised fence lines"
  why_this_technique: "WHAT BURNED. Know the 2024 Smokehouse Creek Fire burned more than 1 million acres in the Panhandle, the largest in state history, against more than 2.3 million burned across Texas from 2021 to 2024. c9 c10. Figure smokehouse_share_pct (and the two acreages, square sides computed as square roots). Picture: a material relief of Panhandle survey sections, two nested squares drawn to area, burnt as a measured step down. Dek says drawn to area, not the fire's shape. No accent."
  palette: wonder tone cobalt zenith, peach horizon, honey key, violet shadows, never black, rotor tip mint for the path the autonomy flies only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the nested squares own at least half the frame"
- "the inner square's area over the outer's equals FIG.smokehouse_share_pct within one percent, computed in code"
- "no mint anywhere"
- "the largest object, the nested acreage squares on straw survey sections, is present and modelled, never a flat primitive"
- "the largest object, the nested acreage squares on straw survey sections, owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: smokehouse_share_pct
  drives: "inner square side length as the square root of FIG.smokehouse_share_pct over 100 times the outer side, computed in code with a check that throws"
```

## The spine
- chassis: `assets/js/deck/2026-12-11-firewatch-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `wonder`, accent `#36F1CD` meaning: the path the autonomy flies). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.follow`, `CH.project`, `CH.aim`, `CH.put`, `CH.pin`, `CH.path` (a mint tube through world points, the ONLY use of the accent), `CH.accentMat`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rig`, `CH.rigSpec`, `CH.rigOpts`, `CH.unacne`, `CH.ortho`, `CH.studioOpts`, `CH.roomOpts`, `CH.leader`, `CH.bearing`, `CH.svg`, `CH.rectOf`, `CH.footWash`, `CH.post`. Read the chassis file for exact signatures and options. Do NOT use `CH.darkRoom`, `CH.pool`, `CH.typeDark` or `CH.dress` (dark-stage helpers, not LOOK V2).
- models the chassis builds (call `K.make` after `CH.boot`): `utility_helicopter` ({ color, rotor 0..1 blur, rotorAng, bucket (line length m), spill 0..1, lights, doors, crew, seed }, size 16.4 x 5.1 x 19.8 m), `survey_drone` ({ color, arms, blur, gimbal, lights }, 0.95 m), `brush_engine` ({ color, tank, lights, seed }), `fire_line` ({ length, height, depth, smoke, seed, burnt, wind }). KIT TEST at `out/2026-12-11/tmp/kittest/render/slide-01.png`: the helicopter is crude up close (blobby red body, flat window slabs), so either keep it at a distance, crop to parts you refine in your own code, set an unmarked grey or deep colour and add detail, or build refinements in your own frame code; the fire_line flame cards leave grey ghost sprites below the ground plane and read as stickers at 432 px, so hide them behind grass occlusion, keep them in the middle ground and lift the smoke warm. Every other model is a kit model in ARSENAL.md (person, pickup, laptop, live_oak, mesquite, lath_stake, caliche_road, vtol_drone, shipping_container, structural_frame, machine_pad, pasture ...). Never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-11/slides/slide-02.html`
- render privately: copy only your slide into `out/2026-12-11/work/src-02/` and run `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-11/work/src-02 --out-dir out/2026-12-11/work/render-02 --only 2`. Never render into `out/2026-12-11/render`. Keep every scratch file inside `out/2026-12-11/`.
- your concepts: `out/2026-12-11/briefs/slide-02.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-09/slides/slide-02.html` (swap its chassis script for this deck's). It shows CH.boot, CH.stage, TXT.studio or TXT.sky, CH.project for type seating, CH.develop, CH.seat, TXLOOK.footWash and TXDECK.finish.

## The neighbours
- frame before: THE EMPTY SKY. Feel the wait. Know wind and smoke too often keep firefighting aircraft on the ground, and Texas is testing aircraft that fly themselves. c11 c1. Figure none. Picture: a Forest Service ground crew member from behind her shoulder at a brush engine in Panhandle straw, a smoke lid over the top third, nothing flying. No accent.
- frame after: TUESDAY AT RELLIS. Know the A&M System flew a combined system against a simulated wildfire at RELLIS in Bryan, and the helicopter was Near Earth Autonomy's RUC-60, an optionally piloted Black Hawk. c1 c2 c7 c18. Figure none. Picture: two ground team members at eye height on the apron edge, the unmarked helicopter over a staked target zone, its mint track. No open flame at RELLIS.

## What already ran, so do not repeat it
Dec 9 paper, ink and brass in a law library at a rose dusk. Dec 8 a bimanual robot on a bright lab bench. Dec 7 an index card drawer, a seawall, a records room (people tone). Dec 6 a teal shipping container in a studio and a factory bay. Dec 5 a lunar lander and a regolith slab. The week's judges charged on every deck: no contact or grime where things meet the ground (5 of 5 decks), primitives where a kit model belongs (5 of 5), type fighting the art (5 of 5), the largest object left unmodelled (4 of 5), objects in a void, dead empty regions, mannequin people, a hero under a tenth of the frame.
