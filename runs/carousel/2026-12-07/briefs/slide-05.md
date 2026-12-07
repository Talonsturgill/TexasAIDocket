# Slide brief, frame 5 of 9, 2026-12-07 (BESPOKE, LOOK V2 people)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
WHAT THE TOOLS DO, by the vendor's account. Veritone says its AI tools transcribe, translate, recognize text and detect objects.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A studio diagram on the people sweep: the kit laptop at the hub, a cassette, a VHS tape and a page tipped up around it, four satin tube leaders to four paper outputs (a transcript strip, a second strip in another script, a clean typed text block, a print of an empty parked car with corner brackets). FIG.ai_tasks pills carry the four verbs, in the tone's ink on its deep wash, NEVER the accent. The laptop screen shows no legible output.
Technique planned: txthree, TXT.studio(R, { tone: 'people' }), K.make('laptop', { screen: 'doc' }), paper outputs as TXT.roundedBox sheets with greeked lines, TXT.tube leaders, TXLOOK.css pills overridden to ink, TXT.contact.
Focal: the laptop and its four outputs
Shot: MEDIUM. Type place suggested: bottom band, away from frame 4's column (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `What the tools do`
- counter: `05 / 09`
- headline (verbatim): `Veritone says its AI transcribes, translates, recognizes text and detects objects`
- dek (verbatim): `That list is Veritone's own account of its tools, from its release on the Galveston selection.`
- labels (optional, keep any you use verbatim): ["transcribe", "translate", "recognize text", "detect objects"]
- claim ids (the `src` furniture): `c4 c1`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 6 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate, to no maker's exact design: no Veritone, police or city logo or badge, no legible text, no likeness of a real person, no face of any person. NEVER draw a solved case, an arrest, a suspect, a victim, a photograph's image content, a face match, a crime scene, police tape, a weapon, or anything marked as found by the AI. A pill or label never says "flagged", "match" or "hit".
LOOK V2: vivid colour, never black; studio sweeps for objects, round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register.

## The figures (window.FIG, exactly)
`{"ai_tasks": 4}`

What the art must carry: every count you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- exactly FIG.ai_tasks leaders, outputs and pills, counted in code with a check that throws
- no screen or output shows a face, a name, a match or a result
- pills are in the tone's ink, never bluebonnet
- the dek attributes the tasks to Veritone
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- the accent appears only where it means: a cold case homicide uploaded to the platform

## The spine
- chassis: `assets/js/deck/2026-12-07-coldcase-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `people`, accent `#4E5FA8` meaning: a cold case homicide uploaded to the platform). Load it after `txdeck.js` and `txlook.js`. Helpers as in the 2026-12-06 chassis: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.project`, `CH.aim`, `CH.put`, `CH.pin`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rigSpec`, `CH.rigOpts`, `CH.rig`, `CH.svg`, `CH.rectOf`, `CH.ortho`, materials `CH.accentMat` (the accent only), `CH.kraftMat`, `CH.steelMat`, `CH.galvMat`, `CH.concreteMat`, `CH.cardMat`, `CH.walnutMat`, `CH.inkMat`. Read the chassis file for exact signatures.
- shared models built by the chassis (call `K.make` after `CH.boot`): `records_box` ({ band, lid: on|ajar|off }), `records_shelf` ({ decks, boxes, fill, empty, bands }), `records_cart` (userData.top is the tray height), `seawall` ({ length, height, walk, stain }; keeps its origin, the face toward +z). Every other model is a kit model in ARSENAL.md. Refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-07/slides/slide-05.html`
- your render dir: `out/2026-12-07/work/render-05` (yours alone). Render with `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-12-07/work/src-05 --out-dir out/2026-12-07/work/render-05` after copying only your slide into `out/2026-12-07/work/src-05/`. Keep every scratch file inside `out/2026-12-07/`.
- your concepts: `out/2026-12-07/briefs/slide-05.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-06/slides/slide-03.html` (swap its chassis script for this deck's) and `runs/carousel/2026-12-06/slides/slide-03.html`.

## The neighbours
- frame before: WHAT GOES IN. Veritone describes one place for audio, video, images and text documents.
- frame after: THE VENDOR'S SENTENCE. 'Hundreds of manhours' is the chief's line in the vendor's release, and the release says results may vary.

## What already ran, so do not repeat it
Dec 6 a teal shipping container in a studio and a factory bay, a calendar relief, a container on a pad. Dec 5 a lunar lander, a regolith slab, a cleanroom footpad. Dec 4 a 345 kV tower footing, a strip chart recorder, a hundred window facade (do not let a shelf of boxes read as that grid). Dec 3 survey stakes in cotton stubble, a council chamber. The week's judges charged on every deck: the largest object left unmodelled, no contact or grime where things meet the ground, primitives where a kit model belongs, type fighting the art, objects in a void, dead empty regions, kit people reading as mannequins up close.
