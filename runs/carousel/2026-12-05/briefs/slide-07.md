# Slide brief, frame 7 of 9, 2026-12-05 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE EYE COMES HOME. The turn. Firefly says it is integrating the vision navigation and hazard avoidance system across its spacecraft, now in full production.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): A macro, about 30 cm from a lander's vision sensor head on its integration stand in a white cleanroom (white epoxy floor, soft panel light, cobalt reflections). The curved front glass fills about two thirds of the frame and holds a reflected sunrise crater field with one lemon cell in it. A gloved hand at the frame edge. The room falls soft behind. The Moon inside a lens in a Texas room.
Technique planned: txthree in TXT.interior or TXT.studio. Hardest frame. Fallback after one failed attempt: render a small crater field to a texture and use it as the glass's envMap or a lit disc inside the glass. Keep the white room out of grey mid tones by colour (cobalt fill, honey key), never by darkening.
Focal: the lemon cell inside the curved glass

## The copy (fixed)
- kicker: `Across the spacecraft`
- counter: `07 / 09`
- headline (verbatim): `That vision system is going across Firefly's spacecraft`
- dek (verbatim): `Ray Allensworth says Firefly is integrating its vision navigation and hazard avoidance system now. The company says it is moving into full production of the south pole lander and Elytra.`
- labels (optional, keep any you use verbatim): ["Vision navigation system"]
- claim ids (the `src` furniture): `c14 c7`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 5 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate, to no maker's exact design: no logo, no legible text, no likeness of a real person, no real map. Every figure is Firefly's own. NEVER draw the vision system as credited with the first landing's accuracy (no accent ring of accuracy, no bullseye). NEVER label a room as the place the south pole lander is built.
LOOK V2: a real lunar sky is black, and v2 caps near black at 0.25 of any frame (0.12 deck mean). Hold any lunar sky to a thin deep cobalt band, or point the camera so the ground fills the frame. Regolith is warm honey in the key and violet in shade, never neutral grey (value_register fails grey mid tones over 0.30 of a frame).

## The figures (window.FIG, exactly)
`{}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the reflected crater field is legible at 432 px
- exactly one lemon cell, inside the reflection
- the room reads as a cleanroom, not a grey void
- no legible text or logo
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- the accent appears only where it means: the ground a machine has judged safe to set down on

## The spine
- chassis: `assets/js/deck/2026-12-05-southpole-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `wonder`, accent `#FFCC00` meaning: the ground a machine has judged safe to set down on). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.rigSpec`, `CH.rigOpts`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.ortho`, `CH.leader`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, materials `CH.accentMat` (the accent only), `CH.foilMat`, `CH.silverFoilMat`, `CH.cellMat`, `CH.regolithMat`, `CH.whiteMat`, `CH.aluMat`, `CH.steelMat`, `CH.paperMat`, `CH.inkMat`, `CH.panelMat`, `CH.lensMat`.
- shared models you MAY use (never must): `lunar_lander` (options legs, rovers, lensGlow), `lunar_rover`, `regolith_boulder` (options s, seed) from the chassis's `installKit`, plus every kit model in ARSENAL.md (person, machine_pad, structural_frame, desk and the rest). The chassis models are BASIC: refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-05/slides/slide-07.html`
- your render dir: `out/2026-12-05/work/render-07` (yours alone). Render with `python3 .claude/skills/carousel-engine/render.py --slides-dir <a dir holding only your slide> --out-dir out/2026-12-05/work/render-07` or `--only 7` on out/2026-12-05/slides with your own out-dir.
- your concepts: `out/2026-12-05/briefs/slide-07.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `out/2026-12-05/probe/slide-01.html` (a minimal txthree frame on this chassis) and `runs/carousel/2026-12-04/slides/slide-09.html` (a full txthree frame).

## The neighbours
- frame before: WHAT IT CARRIES. Stakes. Two rovers and three NASA science instruments, the instruments run more than 12 days, and Elytra places the lander in orbit and relays its communications.
- frame after: THE ROOM. Scale. Firefly says its newly expanded cleanroom enables an assembly line of up to 12 lunar landers and orbital vehicles, and that its new Cedar Park cleanroom is four times the size of its existing one, funded by a Texas Space Commission grant.

## What already ran, so do not repeat it
Dec 4 a dusk transmission line, a strip chart recorder, a hundred window facade, a chiller in a studio. Dec 3 a Lubbock back fence, survey flagging, a water cube. Dec 2 concrete levy pillars in Brazos pasture, a red loam relief, a board room. Nov 30 a skin patch in tweezers. Judges lately charged: type seated on visible washes that read as plates, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, primitive models left as primitives, and the accent carrying two meanings.
