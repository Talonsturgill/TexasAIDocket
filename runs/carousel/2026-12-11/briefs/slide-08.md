# Slide brief, frame 8 of 9, 2026-12-11 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
WHAT TEXAS PAID FOR. Know it is a $59.8 million state investment appropriated for FY26 to FY27, formerly ALIAS Texas, built on DARPA and Sikorsky technology. c3 c21 c5 c23. Figure appropriation_musd, fiscal_years. Picture: a 30 cm macro of a survey drone settled on scorched Brazos soil among straw seed heads, a short mint trail curling behind it.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): see the dossier below. Type place suggested: top centre over out of focus seed heads (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `What Texas paid for`
- counter: `08 / 09`
- headline (verbatim): `The Legislature appropriated $59.8 million to the program for FY26 to FY27.`
- dek (verbatim): `The program was formerly ALIAS Texas and builds on technology DARPA and Sikorsky developed. The A&M System's Bush Combat Development Complex runs it.`
- claim ids (the `src` furniture): `c21 c3 c5 c23`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, and add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 7 only. Every other sentence stays word for word.
Honesty: the helicopter is always unmarked (no logo, livery, tail number or insignia) with cockpit glass that reflects sky, never shown crewed and never shown empty, because no source says whether a crew was aboard. The RELLIS demonstration fire was simulated, so frames 3 to 6 at RELLIS show a staked target, never an open wildfire; flame belongs to the Panhandle frames 1 and 7 and the small station on 6 only if staked. No attendee crowd. No legible text, logo, seal or likeness of a real person. People are this story's people at true scale, faces turned to their work or cropped, hands holding what they hold or cropped by an edge, never floating and never a mannequin line up.
LOOK V2, wonder tone: vivid colour, cobalt zenith, peach horizon, honey key, violet shadows, never black; round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register. Smoke is the danger: light it warm (backlit peach and violet), never neutral grey. Char is lifted umber, never a black field. The cure is the light, never a darker grade.

## The figures (window.FIG, exactly)
`{"fiscal_years": 2}`

What the art must carry: the drawn parameter named in the dossier data_in_art, read from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the ingot fills at least half the frame width
- the ingot is one piece across both bands, never two equal halves
- no aircraft is drawn
- no legible text, logo or numeral in the art
- the largest object, the survey_drone, is present and modelled, never a flat primitive
- the largest object, the survey_drone, owns at least a third of the frame height at 432 px
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The dossier
```yaml
slide: 8
layout: FIGURE_SCALE
primary_image:
  subject: "one machined gold ingot for the appropriation lying whole across a stone base cut into one band per fiscal year, a single mint path rising off it toward the far horizon, no aircraft"
  rect: [0, 380, 1080, 970]
  bleeds: [left, right, bottom]
accent: '#36F1CD'
claims: [c21, c3, c5, c23]
type:
  kicker: "What Texas paid for"
  hook: "The Legislature appropriated $59.8 million to the program for FY26 to FY27."
  dek: "The program was formerly ALIAS Texas and builds on technology DARPA and Sikorsky developed. The A&M System's Bush Combat Development Complex runs it."
job: "WHAT TEXAS PAID FOR. Know it is a $59.8 million state investment appropriated for FY26 to FY27, formerly ALIAS Texas, built on DARPA and Sikorsky technology. c3 c21 c5 c23. Figure appropriation_musd, fiscal_years. Picture: a 30 cm macro of a survey drone settled on scorched Brazos soil among straw seed heads, a short mint trail curling behind it."
numerals:
- value: '59.8'
  value_from: figures.appropriation_musd
- value: 'FY26'
  value_from: claims.c21
- value: 'FY27'
  value_from: claims.c21
depth:
  eye: 0.3
  horizon: 0
  cues: [FORM_SHADING, CAST_SHADOW, OCCLUSION, RELATIVE_SIZE, AERIAL, TEXTURE_GRADIENT]
  subject_at: {X: 0, Z: 0}
composition:
  bands: "Top third, open cobalt sky for the type. Middle third, the gold ingot across the banded stone base with the mint path rising off it. Bottom third, grass range with the base contact shadow."
  structure: BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).
  focal: "one machined gold ingot for the appropriation lying whole across a stone base cut into one band per fiscal year"
art:
  technique: "txthree material relief on grass range, a gold ingot and banded stone base built in the frame's own code, v2wonder sky, CH.accentMat path"
  why_this_technique: "WHAT TEXAS PAID FOR. Know it is a $59.8 million state investment appropriated for FY26 to FY27, formerly ALIAS Texas, built on DARPA and Sikorsky technology. c3 c21 c5 c23. Figure appropriation_musd, fiscal_years. Picture: a 30 cm macro of a survey drone settled on scorched Brazos soil among straw seed heads, a short mint trail curling behind it."
  palette: wonder tone cobalt zenith, peach horizon, honey key, violet shadows, never black, rotor tip mint for the path the autonomy flies only
  value_structure: LOOK V2 colour, no near black field, lightest is the key specular on the subject.
verbatim: []
acceptance:
- "the ingot fills at least half the frame width"
- "the ingot is one piece across both bands, never two equal halves"
- "no aircraft is drawn"
- "no legible text, logo or numeral in the art"
- "the largest object, the survey_drone, is present and modelled, never a flat primitive"
- "the largest object, the survey_drone, owns at least a third of the frame height at 432 px"
- "the type is seated with `CH.seat` where this picture made quiet for it, never on a plate"
- "no legible text, logo or numeral is drawn in the art"
- "no numeral on this slide is absent from claims.json or figures.json"
risks:
- the subject reading as a primitive at 432 px
data_in_art:
  figure: fiscal_years
  drives: "band count of the stone base, set to FIG.fiscal_years in code with a check that throws, one ingot lying whole across every band"
```

## The spine
- chassis: `assets/js/deck/2026-12-11-firewatch-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `wonder`, accent `#36F1CD` meaning: the path the autonomy flies). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.follow`, `CH.project`, `CH.aim`, `CH.put`, `CH.pin`, `CH.path` (a mint tube through world points, the ONLY use of the accent), `CH.accentMat`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rig`, `CH.rigSpec`, `CH.rigOpts`, `CH.unacne`, `CH.ortho`, `CH.studioOpts`, `CH.roomOpts`, `CH.leader`, `CH.bearing`, `CH.svg`, `CH.rectOf`, `CH.footWash`, `CH.post`. Read the chassis file for exact signatures and options. Do NOT use `CH.darkRoom`, `CH.pool`, `CH.typeDark` or `CH.dress` (dark-stage helpers, not LOOK V2).
- models the chassis builds (call `K.make` after `CH.boot`): `utility_helicopter` ({ color, rotor 0..1 blur, rotorAng, bucket (line length m), spill 0..1, lights, doors, crew, seed }, size 16.4 x 5.1 x 19.8 m), `survey_drone` ({ color, arms, blur, gimbal, lights }, 0.95 m), `brush_engine` ({ color, tank, lights, seed }), `fire_line` ({ length, height, depth, smoke, seed, burnt, wind }). KIT TEST at `out/2026-12-11/tmp/kittest/render/slide-01.png`: the helicopter is crude up close (blobby red body, flat window slabs), so either keep it at a distance, crop to parts you refine in your own code, set an unmarked grey or deep colour and add detail, or build refinements in your own frame code; the fire_line flame cards leave grey ghost sprites below the ground plane and read as stickers at 432 px, so hide them behind grass occlusion, keep them in the middle ground and lift the smoke warm. Every other model is a kit model in ARSENAL.md (person, pickup, laptop, live_oak, mesquite, lath_stake, caliche_road, vtol_drone, shipping_container, structural_frame, machine_pad, pasture ...). Never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-11/slides/slide-08.html`
- render privately: copy only your slide into `out/2026-12-11/work/src-08/` and run `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-11/work/src-08 --out-dir out/2026-12-11/work/render-08 --only 8`. Never render into `out/2026-12-11/render`. Keep every scratch file inside `out/2026-12-11/`.
- your concepts: `out/2026-12-11/briefs/slide-08.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-09/slides/slide-02.html` (swap its chassis script for this deck's). It shows CH.boot, CH.stage, TXT.studio or TXT.sky, CH.project for type seating, CH.develop, CH.seat, TXLOOK.footWash and TXDECK.finish.

## The neighbours
- frame before: WHAT IT IS FOR. Feel the help arrive. Know the chancellor's words, wind and smoke keep aircraft on the ground, and the Legislature asked the System to help. c11 c12. Figure none. Picture: a close view at bucket height, the unmarked helicopter through a torn hole in the smoke, its tipped bucket pouring onto the fire, frame 1's crew member and engine small in the near straw. The deck's one "drawn to illustrate" line.
- frame after: STILL TO ARRIVE. Feel what is next. Know a hangar that will double as a hardware integration lab is under construction, the first optionally piloted aircraft is still to arrive, and the project director says operations improve going into 2027. c13 c14 c15. Figure ops_year. Picture: an unclad red primer steel frame on a new slab at dusk, an empty taped pad sized from utility_helicopter userData.size, the crew member walking toward it, the mint path ending on the pad. No aircraft.

## What already ran, so do not repeat it
Dec 9 paper, ink and brass in a law library at a rose dusk. Dec 8 a bimanual robot on a bright lab bench. Dec 7 an index card drawer, a seawall, a records room (people tone). Dec 6 a teal shipping container in a studio and a factory bay. Dec 5 a lunar lander and a regolith slab. The week's judges charged on every deck: no contact or grime where things meet the ground (5 of 5 decks), primitives where a kit model belongs (5 of 5), type fighting the art (5 of 5), the largest object left unmodelled (4 of 5), objects in a void, dead empty regions, mannequin people, a hero under a tenth of the frame.
