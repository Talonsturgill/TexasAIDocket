# Slide brief, frame 4 of 9, 2026-12-05 (BESPOKE, LOOK V2 wonder)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
FOURTEEN DAYS OF SHADOW. It worked. Firefly says the first mission completed more than 14 days of surface operations.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): The first lander as a sundial gnomon on regolith from a raking high oblique with the horizon kept. A fan of FIG.m1_days_floor thin cream shadow decals, each the lander's own shadow from one sun position across the lunar day, long at either end of the fan and short in the middle, and one more drawn open (an outline only) for 'more than'. The real key is low on one side. Not the accent: these are days, not ground judged safe.
Technique planned: txthree outdoor, lunar world from v2wonder, thin sky band. Compute each decal as the lander's silhouette projected along a sun direction you step across the sky; count them from FIG and throw if the count differs.
Focal: the fan of day shadows around the lander

## The copy (fixed)
- kicker: `Days on the surface`
- counter: `04 / 09`
- headline (verbatim): `It kept working for more than 14 days`
- dek (verbatim): `Firefly counts the surface operations of its first mission. Each shadow marks a day.`
- labels (optional, keep any you use verbatim): []
- claim ids (the `src` furniture): `c25`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 5 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate, to no maker's exact design: no logo, no legible text, no likeness of a real person, no real map. Every figure is Firefly's own. NEVER draw the vision system as credited with the first landing's accuracy (no accent ring of accuracy, no bullseye). NEVER label a room as the place the south pole lander is built.
LOOK V2: a real lunar sky is black, and v2 caps near black at 0.25 of any frame (0.12 deck mean). Hold any lunar sky to a thin deep cobalt band, or point the camera so the ground fills the frame. Regolith is warm honey in the key and violet in shade, never neutral grey (value_register fails grey mid tones over 0.30 of a frame).

## The figures (window.FIG, exactly)
`{"m1_days_floor": 14}`

What the art must carry: every count and length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- exactly FIG.m1_days_floor filled day shadows plus one open outline, counted in code
- the shadows are cream or pale honey, never lemon
- the fan reads as a sundial at 432 px
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- the accent appears only where it means: the ground a machine has judged safe to set down on

## The spine
- chassis: `assets/js/deck/2026-12-05-southpole-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `wonder`, accent `#FFCC00` meaning: the ground a machine has judged safe to set down on). Load it after `txdeck.js` and `txlook.js`. Helpers: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.rig`, `CH.rigSpec`, `CH.rigOpts`, `CH.develop`, `CH.seat`, `CH.studioOpts`, `CH.roomOpts`, `CH.project`, `CH.aim`, `CH.put`, `CH.ortho`, `CH.leader`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, materials `CH.accentMat` (the accent only), `CH.foilMat`, `CH.silverFoilMat`, `CH.cellMat`, `CH.regolithMat`, `CH.whiteMat`, `CH.aluMat`, `CH.steelMat`, `CH.paperMat`, `CH.inkMat`, `CH.panelMat`, `CH.lensMat`.
- shared models you MAY use (never must): `lunar_lander` (options legs, rovers, lensGlow), `lunar_rover`, `regolith_boulder` (options s, seed) from the chassis's `installKit`, plus every kit model in ARSENAL.md (person, machine_pad, structural_frame, desk and the rest). The chassis models are BASIC: refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-05/slides/slide-04.html`
- your render dir: `out/2026-12-05/work/render-04` (yours alone). Render with `python3 .claude/skills/carousel-engine/render.py --slides-dir <a dir holding only your slide> --out-dir out/2026-12-05/work/render-04` or `--only 4` on out/2026-12-05/slides with your own out-dir.
- your concepts: `out/2026-12-05/briefs/slide-04.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `out/2026-12-05/probe/slide-01.html` (a minimal txthree frame on this chassis) and `runs/carousel/2026-12-04/slides/slide-09.html` (a full txthree frame).

## The neighbours
- frame before: THE FIRST LANDING. Proof. The first Blue Ghost touched down in Mare Crisium carrying 10 NASA instruments, within its 100 meter landing target. Never credit the target to the vision system.
- frame after: THE NEXT SITE. Anticipation. The design review for the south pole flight near Haworth Crater is done, launch no earlier than 2029, landing at sunrise again, and the spot is not chosen yet.

## What already ran, so do not repeat it
Dec 4 a dusk transmission line, a strip chart recorder, a hundred window facade, a chiller in a studio. Dec 3 a Lubbock back fence, survey flagging, a water cube. Dec 2 concrete levy pillars in Brazos pasture, a red loam relief, a board room. Nov 30 a skin patch in tweezers. Judges lately charged: type seated on visible washes that read as plates, flat blocks on a flat field, small heroes leaving dead bands, kit people that read as mannequins within two metres, objects floating above offset shadows, primitive models left as primitives, and the accent carrying two meanings.
