# Slide brief, frame 3 of 9, 2026-12-09 (BESPOKE, LOOK V2 watch)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THREE BECOMES FOUR. Know that a trial filing's signature covers citations, quotations and holdings, and an appellate filing's adds record citations.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): two letter leaves side by side in plan on a violet felt blotter, three raised bars on one and four on the other.
Technique planned: TXBENCH.relief in plan under the chassis key, starting from TXLOOK.sky2d with TXLOOK.reliefLight(), paper 0.1 mm, bars 0.3 mm, the fourth 0.5 mm, ink ticks glossy.
Largest object and how it is modelled: two cream leaves with letterpress bars in warm graphite and cyan ink ticks with a wet gloss, on violet felt, every bar casting under the key.
Shot: AERIAL. Type place suggested: a centre band between and above the two leaves (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `Three becomes four`
- counter: `03 / 09`
- headline (verbatim): `An appellate filing adds record citations to the list`
- dek (verbatim): `In a civil trial court the verification covers legal citations, quotations and holdings. An appellate filing adds record citations.`
- claim ids (the `src` furniture): `c5 c6 c7`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, and add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 2 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate: no seal, emblem or logo of any real court, no legible text, no real case name, no likeness of a real person or justice, no gavel cliche, no judge handing down a sanction (the rule is not in effect yet and nobody has been sanctioned under it). Paper shows greeked rows only. People are this story's people at true scale, faces turned to their work or cropped, hands holding what they hold or cropped by an edge, never floating and never reading as a mannequin.
LOOK V2, watch tone: vivid colour, coral key, violet shade, rose sky, never black; round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register. Paper under paper goes grey, so the cure is the light (coral key, violet shadows, saturated walnut, buckram, plum and brass), never a darker grade.

## The figures (window.FIG, exactly)
`{"certified_civil": 3, "certified_appellate": 4}`

What the art must carry: raised letterpress bars, FIG.certified_civil on the trial leaf and FIG.certified_appellate on the appellate leaf, the fourth set proud, each with one cyan ink tick, counts read in code. Every count, length or radius you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the subject, two letter leaves side by side in plan on a violet felt blotter, owns at least half the frame area at 432 px
- exactly FIG.certified_civil raised bars on the trial leaf and FIG.certified_appellate on the appellate leaf are visible, counted in code with a check that throws
- the two leaves stands at least 300 px tall at 432 px and is modelled, never a flat primitive
- cyan appears only as the signer's ink
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json

## The spine
- chassis: `assets/js/deck/2026-12-09-signatureline-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `watch`, accent `#1EB6F0` meaning: the signer's ink, the mark a person lays on a filing after checking it). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.project`, `CH.aim`, `CH.put`, `CH.pin`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rigSpec`, `CH.rigOpts`, `CH.unacne`, `CH.svg`, `CH.rectOf`, `CH.ortho`, `CH.studioOpts`, `CH.roomOpts`, `CH.pageTex`; materials `CH.accentMat` (the signer's ink ONLY), `CH.brassMat`, `CH.walnutMat`, `CH.paperMat`, `CH.feltMat`, `CH.steelMat`. Read the chassis file for exact signatures and options.
- models the chassis builds (call `K.make` after `CH.boot`): `fountain_pen` ({ capped, posted, wet }, lies along +x, nib at +x, userData.tip), `desk_lamp` ({ reach, lift, light, color, angle, shadeColor }, a brass lamp whose bulb carries a shadow casting spot, userData.bulb, userData.spot), `filing_leaf` ({ rows, marginTicks, tickRows, sigLines, sigNames, signed, redline, curl, seed, top }, a flat letter sheet, front +z, userData.ticks and userData.lines count the meshes), `reporter_volume` ({ ghost, thick, color, seed }), `bookshelf` ({ w, h, shelves, ghostAt: [shelf, slot], gapAt, seed }, userData.ghost), `day_calendar` ({ sheets, pitch }, exactly `sheets` leaf slabs, throws without a count), `steel_rule` ({ length, units, every, stops: [unit positions], notch, width }, along +x, userData.stops, userData.pitch). Every other model is a kit model in ARSENAL.md (person, desk, conference_table, index_card_drawer, filing_cabinet, hearing_dais, flags_pair, laptop, document_stack, office_chair, ream_pile ...). A kit model test render is at `out/2026-12-09/tmp/kittest/render/slide-01.png`: TXT.contact under a flat leaf throws a dark blob, so seat paper with a low opacity contact or none, and the studio's coral reddens brass, so tune materials for your light. Refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-09/slides/slide-03.html`
- render privately: copy only your slide into `out/2026-12-09/work/src-03/` and run `python3 scripts/carousel/render_one.py --slides-dir out/2026-12-09/work/src-03 --out-dir out/2026-12-09/work/render-03 --only 3`. Never render into `out/2026-12-09/render`. Keep every scratch file inside `out/2026-12-09/`.
- your concepts: `out/2026-12-09/briefs/slide-03.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-08/slides/slide-09.html` (swap its chassis script for this deck's) and `runs/carousel/2026-12-07/slides/slide-05.html`.

## The neighbours
- frame before: WHY THE COURT DID IT. Feel that the court named AI out loud. Know the comment says the rule was adopted principally because of improper AI use in filings, and that verifying is important whether or not AI was used.
- frame after: TWO WAYS TO VOUCH. Know the signer verified the filing, or ensured another attorney did. Say both.

## What already ran, so do not repeat it
Dec 8 a bimanual robot on a bright lab bench with a lime tape, paper piles, tape reels. Dec 7 an index card drawer, a seawall, a records room, a night desk (people tone, bluebonnet). Dec 6 a teal shipping container in a studio and a factory bay. Dec 5 a lunar lander and a regolith slab. The week's judges charged on every deck: the largest object left unmodelled, no contact or grime where things meet the ground, primitives where a kit model belongs, type fighting the art, objects in a void, dead empty regions, kit people reading as mannequins up close, a hero under a tenth of the frame.
