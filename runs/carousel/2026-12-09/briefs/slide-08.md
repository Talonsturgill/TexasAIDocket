# Slide brief, frame 8 of 9, 2026-12-09 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE ROAD TO JANUARY 1ST. Know the court preliminarily approved the change on June 26th, revised it after comment, gave final approval on December 4th, and it takes effect January 1st. Feel how long the road was and how short the rest is.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): a steel rule on violet felt, three brass stop blocks clamped at the three dates, a small notch for today, the rule ending just past January 1st.
Technique planned: txthree with an OrthographicCamera raked 30 degrees, CH steel_rule { days, stops }, TXT.studio(R, { tone: 'watch' }) sweep under a low coral key so the graduations and blocks cast.
Largest object and how it is modelled: satin steel with engraved graduations every seven days, three machined brass stop blocks with knurled screws, violet felt, long cast shadows.
Shot: CLOSE. Type place suggested: across the top above the rule (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The road to January 1st`
- counter: `08 / 09`
- headline (verbatim): `161 days to final approval, then 28 days to take effect`
- dek (verbatim): `Preliminary approval came June 26th, with a call for public comment. The court revised the amendments, approved them December 4th, and they take effect January 1st, 2027. The notch marks December 9th.`
- claim ids (the `src` furniture): `c21 c22 c3 c4`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, and add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 2 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate: no seal, emblem or logo of any real court, no legible text, no real case name, no likeness of a real person or justice, no gavel cliche, no judge handing down a sanction (the rule is not in effect yet and nobody has been sanctioned under it). Paper shows greeked rows only. People are this story's people at true scale, faces turned to their work or cropped, hands holding what they hold or cropped by an edge, never floating and never reading as a mannequin.
LOOK V2, watch tone: vivid colour, coral key, violet shade, rose sky, never black; round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register. Paper under paper goes grey, so the cure is the light (coral key, violet shadows, saturated walnut, buckram, plum and brass), never a darker grade.

## The figures (window.FIG, exactly)
`{"days_comment_to_final": 161, "days_final_to_effective": 28, "days_run_to_effective": 23}`

What the art must carry: a machinist's steel rule whose length in days is FIG.days_comment_to_final plus FIG.days_final_to_effective at one pitch computed in code, brass stop blocks at June 26th, December 4th and January 1st, a notch FIG.days_run_to_effective days before the last. Every count, length or radius you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the subject, a steel rule on violet felt, owns at least half the frame area at 432 px
- exactly three brass stop blocks are visible, and the June to December span is drawn longer than the December to January span by the ratio of the two day figures, measured in code with a check that throws
- the steel rule and its stop blocks stands at least 300 px tall at 432 px and is modelled, never a flat primitive
- no cyan anywhere in the frame
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-09-signatureline-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `watch`, accent `#1EB6F0` meaning: the signer's ink, the mark a person lays on a filing after checking it). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.project`, `CH.aim`, `CH.put`, `CH.pin`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rigSpec`, `CH.rigOpts`, `CH.unacne`, `CH.svg`, `CH.rectOf`, `CH.ortho`, `CH.studioOpts`, `CH.roomOpts`, `CH.pageTex`; materials `CH.accentMat` (the signer's ink ONLY), `CH.brassMat`, `CH.walnutMat`, `CH.paperMat`, `CH.feltMat`, `CH.steelMat`. Read the chassis file for exact signatures and options.
- models the chassis builds (call `K.make` after `CH.boot`): `fountain_pen` ({ capped, posted, wet }, lies along +x, nib at +x, userData.tip), `desk_lamp` ({ reach, lift, light, color, angle, shadeColor }, a brass lamp whose bulb carries a shadow casting spot, userData.bulb, userData.spot), `filing_leaf` ({ rows, marginTicks, tickRows, sigLines, sigNames, signed, redline, curl, seed, top }, a flat letter sheet, front +z, userData.ticks and userData.lines count the meshes), `reporter_volume` ({ ghost, thick, color, seed }), `bookshelf` ({ w, h, shelves, ghostAt: [shelf, slot], gapAt, seed }, userData.ghost), `day_calendar` ({ sheets, pitch }, exactly `sheets` leaf slabs, throws without a count), `steel_rule` ({ length, units, every, stops: [unit positions], notch, width }, along +x, userData.stops, userData.pitch). Every other model is a kit model in ARSENAL.md (person, desk, conference_table, index_card_drawer, filing_cabinet, hearing_dais, flags_pair, laptop, document_stack, office_chair, ream_pile ...). A kit model test render is at `out/2026-12-09/tmp/kittest/render/slide-01.png`: TXT.contact under a flat leaf throws a dark blob, so seat paper with a low opacity contact or none, and the studio's coral reddens brass, so tune materials for your light. Refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-09/slides/slide-08.html`
- render privately: copy only your slide into `out/2026-12-09/work/src-08/` and run `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-09/work/src-08 --out-dir out/2026-12-09/work/render-08 --only 8`. Never render into `out/2026-12-09/render`. Keep every scratch file inside `out/2026-12-09/`.
- your concepts: `out/2026-12-09/briefs/slide-08.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-08/slides/slide-09.html` (swap its chassis script for this deck's) and `runs/carousel/2026-12-07/slides/slide-05.html`.

## The neighbours
- frame before: TWO COURTS, ONE DAY. Know the Supreme Court gave final approval to Rule 13 and appellate Rules 9 and 52, and the Court of Criminal Appeals approved the appellate amendments, both orders dated December 4th.
- frame after: THE NEXT PAGE YOU SIGN. Feel that this lands on an ordinary Texan, soon. Know that from January 1st every lawyer and every Texan filing without one signs to this, and the State Bar emails the order to every member.

## What already ran, so do not repeat it
Dec 8 a bimanual robot on a bright lab bench with a lime tape, paper piles, tape reels. Dec 7 an index card drawer, a seawall, a records room, a night desk (people tone, bluebonnet). Dec 6 a teal shipping container in a studio and a factory bay. Dec 5 a lunar lander and a regolith slab. The week's judges charged on every deck: the largest object left unmodelled, no contact or grime where things meet the ground, primitives where a kit model belongs, type fighting the art, objects in a void, dead empty regions, kit people reading as mannequins up close, a hero under a tenth of the frame.
