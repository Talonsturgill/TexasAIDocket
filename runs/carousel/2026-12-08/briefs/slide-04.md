# Slide brief, frame 4 of 9, 2026-12-08 (BESPOKE, LOOK V2 win)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` and `.claude/agents/carousel-slide-artist.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md`.

## The beat
THE EYES. Four cameras feed it, top, bottom and each wrist, and one workstation runs it at 30 Hz.

Planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept): the right wrist and its depth camera close to the lens, the gripper holding a stage 5 Gear Bot, the other three cameras placed where the paper puts them.
Technique planned: txthree, TXT.interior lab with a window key, bimanual_cell with its depth_cameras, gear_bot { stage: 5 }, kit monitor (screen off) and desk behind, the lime tape running off the wrist camera.
Shot: CLOSE. Type place suggested: right column beside the wrist, or low (yours to decide; the deck needs type in at least four distinct places and no more than two neighbours in the same spot).

## The copy (fixed)
- kicker: `The eyes`
- counter: `04 / 09`
- headline (verbatim): `Four cameras feed it, and one workstation runs it`
- dek (verbatim): `A top camera, a bottom camera and one on each wrist watch a two armed tabletop robot. A single workstation with an NVIDIA RTX 5090 GPU controls it at 30 Hz.`
- claim ids (the `src` furniture): `c17 c18`

A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only such a sentence, and add no number, date, name or claim. "drawn to illustrate" is printed once in the deck, on slide 8 only. Every other sentence stays word for word.
Everything drawn is drawn to illustrate, to no maker's exact design: no NVIDIA, Stanford or UT mark or logo, no legible text, no likeness of a real person, no humanoid robot and no face on any machine, nothing that looks like the real YAM robot's exact design. Never draw the robot in a factory or on a Texas street: no deployment exists. Never draw a trophy or anything that says the paper won; it was a finalist.
LOOK V2: vivid colour, never black; studio sweeps for objects, round lit forms, soft contact shadows, the subject filling at least half the frame; grey mid tones and near black are measured and capped by value_register.

## The figures (window.FIG, exactly)
`{"cameras": 4, "hz": 30, "stages": 10}`

What the art must carry: exactly FIG.cameras camera bodies at top, bottom, left wrist and right wrist, counted in code. Every count, length or radius you draw is computed from window.FIG in your code with a check that throws on a mismatch. Never type a figure into the art. 8K at 30 Hz is "about five minutes" in the paper, so draw no minute or second ticks on any tape.

## Acceptance (the critic grades against these)
- the right wrist and its depth camera close to the lens owns at least half the frame area at 432 px
- exactly FIG.cameras camera bodies are built and at least three read in frame
- the wrist camera and gripper own at least half the frame at 432 px
- the monitor shows no legible text
- lime only on the tape
- the type is seated with `CH.seat` where this picture made quiet for it, never on a plate
- no legible text, logo or numeral is drawn in the art
- no numeral on this slide is absent from claims.json or figures.json
- the accent appears only where it means: RoboTTT's own remembered history (the lime memory tape)

## The spine
- chassis: `assets/js/deck/2026-12-08-longmemory-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `win`, accent `#A3E635` meaning: RoboTTT's own remembered history). Load it after `txdeck.js` and `txlook.js`. Helpers as in the 2026-12-07 chassis: `CH.boot`, `CH.bootFlat`, `CH.stage`, `CH.develop`, `CH.seat`, `CH.project`, `CH.aim`, `CH.put`, `CH.pin`, `CH.lampGlow`, `CH.rng`, `CH.canvasTex`, `CH.rigSpec`, `CH.rigOpts`, `CH.unacne`, `CH.svg`, `CH.rectOf`, `CH.ortho`, `CH.studioOpts`, `CH.roomOpts`; materials `CH.accentMat` (the lime tape only), `CH.aluMat`, `CH.paintMat`, `CH.matMat`, `CH.oakMat`, `CH.paperMat`, `CH.inkMat`. Read the chassis file for exact signatures and options.
- models the chassis builds (call `K.make` after `CH.boot`): `desk_arm` (pose [turret, shoulder, elbow, wrist, roll] radians, grip 0..1, userData.tip, wristCam), `bimanual_cell` (w, d, tableH, poseL, poseR, gripL, gripR, mast, bottomCam, legs; userData.top is the work surface height, tipL, tipR, topCam, bottomCam, wristL, wristR), `depth_camera`, `gear_bot` ({ stage: 0..10, stages: 10, accentStage, accentMat }, userData.parts; never paint a toy part lime), `memory_tape` ({ frames, pitch, width, thick, hub, layout: reel | switchback | run | single, folds, gapFold, mat }; the reel's radius is computed from the length; pick `pitch` so a flat layout fits your frame, and pass `mat: CH.accentMat(K)` only for RoboTTT's memory, grey stock otherwise), `tape_reel` ({ hours, areaPerHour, hub, width }, radius from area), `snap_board` ({ seated, lit, n, seed }). Every other model is a kit model in ARSENAL.md (person, desk, monitor, ream_pile, wrapped_ream, office_chair ...). Refine what your camera sees in your own code, never edit the chassis.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours, including where the type sits.
- file: `out/2026-12-08/slides/slide-04.html`
- your render dir: `out/2026-12-08/work/render-04` (yours alone). Render with `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-12-08/work/src-04 --out-dir out/2026-12-08/work/render-04` after copying only your slide into `out/2026-12-08/work/src-04/`. Keep every scratch file inside `out/2026-12-08/`.
- your concepts: `runs/carousel/2026-12-08/briefs/slide-04.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. File shape to copy (never the picture): `runs/carousel/2026-12-07/slides/slide-05.html` (swap its chassis script for this deck's) and `runs/carousel/2026-12-06/slides/slide-03.html`.

## The neighbours
- frame before: THE LENGTH. 8K timesteps, which the paper puts at about five minutes at 30 Hz, laid out where it can be counted against 1K and against one.
- frame after: THE JOB. Gear Bot is ten stages over five minutes. RoboTTT fully completed it, and no baseline ever did.

## What already ran, so do not repeat it
Dec 7 an index card drawer, a seawall, a records room, a night desk (people tone, bluebonnet). Dec 6 a teal shipping container in a studio and a factory bay. Dec 5 a lunar lander and a regolith slab. Dec 4 a 345 kV tower footing, a strip chart, a hundred window facade. Nov 1 a dark foundry robot arm over a glowing crucible (do not repeat that picture). The week's judges charged on every deck: the largest object left unmodelled, no contact or grime where things meet the ground, primitives where a kit model belongs, type fighting the art, objects in a void, dead empty regions, kit people reading as mannequins up close, a hero under a tenth of the frame.
