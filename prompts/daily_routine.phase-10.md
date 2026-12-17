## PHASE 10 — COPY CHAMBER (the caption room)



Read `knowledge/carousel/CAPTION_CRAFT.md`. It holds the menus, the banned furniture and the
anti-template law, which is the one rule no linter can check: **if yesterday's nouns can be
swapped into today's caption and it still reads correctly, it was a template.**

Take the exclusions from `ledger/carousel/captions.json` before anybody writes. Opening moves from
the last six runs are off the menu, structures from the last three. **Hand the room what is off
the table before it writes, never after**, because a director told no afterwards just defends what
they already wrote.

When `out/views/directive.json` sets `lean_opening`, one of the two assigned opening moves takes
that form if the exclusions leave one that does. When it names a platform in `hold_platforms`,
the cover line opens the question the deck answers, and the answer waits for a later slide, as
`prompts/view_loop.md` says.

Spawn 2 `carousel-caption-director` agents with different assigned opening moves, then 1
`carousel-caption-critic` to judge against the craft doctrine. One rewrite maximum. Then 1
`carousel-copywriter` to carry the winner verbatim and set the slide strings. Each writes its own
file (11b). Hand the critic the two candidates' paths. Write the winner's caption to
`out/<date>/caption.txt` from its file, never by retyping it:
`python3 -c "import json,sys; open(sys.argv[2],'w').write(json.load(open(sys.argv[1]))['caption'])" <winner file> out/<date>/caption.txt`.
The copywriter reads that and writes `out/<date>/copy.json`.

```bash
python3 scripts/carousel/caption_check.py --file out/<date>/caption.txt
```

## BESPOKE MODE (owner, 2026-11-14), for a run dated on or after `config/carousel/bespoke.json` `bespoke_from`

*"I want like bespoke artwork on every single slide, because that's where we can separate ourselves
from everyone else. Everyone else is just going to use some stupid template. We can have an agent,
you know, create masterful artwork on every single slide separately."*

Read `python3 -c "import json;print(json.load(open('config/carousel/bespoke.json'))['bespoke_from'])"`.
When it is null or later than the run's date, skip this section. Otherwise
`knowledge/carousel/BESPOKE.md` is the art doctrine for this run and **wins over every rule in Phases
9 to 12, in `ILLUSTRATION_SYSTEM.md` and in the agent files that asks for one world, one light, one
rig, one layout rotation, a fixed headline position or a frame built by the showrunner.** LOOK V2
still sets the colour. Every integrity gate still stands. The phases then run like this:

1. **Phase 9, the directors** pitch the deck's visual argument, tone and nine BEATS (what each frame
   must make a reader feel and know), not nine layouts from an archetype menu. The showrunner keeps
   the storyboard's beats and figures and drops the archetype, rect and depth-block fields.
2. **Phase 10, the copy chamber** runs as now. A dek sentence that only describes the picture is
   marked as the artist's to rewrite (BESPOKE.md).
3. **Phase 10.5, the SPINE.** The chassis declares `look: "v2"`, the tone, `bespoke: true`, the grade
   and the accent, mounts the type faces and the furniture, exposes `CH.seat` (`TXLOOK.typeSeat`) and
   builds any models the story needs. It sets no headline position and no world for every frame.
   There is no three-frame audition.
4. **Phase 11, the slide artists.** Write one brief per frame to `out/<date>/briefs/slide-NN.md` with
   the beat, the exact copy, the figures, the claim ids, the spine, both neighbours' beats and what
   the last four decks drew (`examples/bespoke-proof/2026-11-14/briefs/` is the worked shape). Spawn
   nine `carousel-slide-artist` agents IN ONE MESSAGE, one per frame, each with its own render dir
   `out/<date>/work/render-NN`. Each conceives three pictures, builds one, renders, looks and reworks
   until it scores 8.5 or spends six renders. The showrunner draws nothing.
5. **Phase 12, one review round and one repair queue.** Render the whole deck once into
   `out/<date>/render`, then spawn, in ONE message, ONE `carousel-slide-critic` for all nine frames
   and the ONE `carousel-flow-critic`. A frame is queued when its critique is under 8.0 or the flow
   critic names it, and each queued frame goes to ONE fresh `carousel-slide-artist` that reads every
   finding file about it, never to its first artist resumed by SendMessage (BESPOKE.md step 3 says
   what its spawn prompt holds). ONE critic then re-scores only the changed frames, handed each
   frame's earlier critique, and judges first whether those fixes landed, so the bar does not move
   between rounds. A frame still under 8.0 is rebuilt from the second concept in
   `runs/carousel/<date>/briefs/slide-NN.concepts.md` by another fresh artist, once, and one critic
   re-scores the rebuilt frames. After the rebuild round a frame ships at its score and the panel
   decides; there is no third round and no second flow pass. A gate failure rides the same queue.
6. **Phase 12b, the gates.** Add `python3 scripts/carousel/distinct_check.py --render-dir
   out/<date>/render`, which must exit 0. `deck_coherence.py`'s value strobe cap and
   `layout_check.py`'s archetype rotation report and never block on a bespoke run, because the turn
   between two worlds is the point. Every other gate runs as now.
7. **Phase 15, the panel**, scores with the rubric's bespoke readings (`scoring_rubric.yaml`,
   `artwork_craft` and `deck_coherence`).

The fan-out for this mode is in NON-NEG 11.

## PHASE 10.5 — THE DECK CHASSIS (new 2026-09-16, and nothing is drawn before it)

**Write `assets/js/deck/<date>-<world>.js` before a single frame exists.** One module, named for this
deck's world, loaded by all nine frames. It is what makes nine frames one deck rather than nine
pictures, and it is the whole answer to the owner's report that the artwork does not flow
together. `knowledge/carousel/ILLUSTRATION_SYSTEM.md`, "THE DECK IS THE UNIT", is the standard
and it outranks every per frame rule in that file.

It holds three things and nothing else:

1. **One light and the world it belongs to**, an azimuth and an elevation, stated in the header
   in words a frame author can check a drawing against ("the key is upper right and every cast runs
   to the lower left"), not only as numbers, and ONE `TXT.worlds` preset (or a tuned copy of one)
   whose elevation range the declared light sits inside, declared as `sky` in the same
   `TXDECK.declare`. Frames read it with `TXT.deckWorld()`, and `TXT.sky` refuses any other. The chassis never paints its own sky,
   writes its own ground texture or develops a frame through a second tone curve. The engine
   carries all three, and a second copy is how they drift.
2. **One material vocabulary**, the ramp and the primitives this deck's world is made of, and
   the deck's hero named as a kit model from `ARSENAL.md`.
3. **One way of seating type**, which is `TXDECK.lineBoxes` plus `reserveMask` and is never a
   plate.

It calls `TXDECK.declare` exactly once, with the deck's light, ground, material, accent and
grade. That is the only declaration in the deck, so nine frames **can't** hold nine lights.

**There is no `drawFrame()` in it and there never will be.** A shared projection helper is house
furniture. A shared draw-the-whole-slide is a template, `deck_chassis.py` refuses one by name,
and the per frame composition is this machine's whole strength. The chassis hands a frame
primitives. The frame decides what to build from them.

**THE THINGS IN THE WORLD COME FROM THE KIT.** Choose every model and every engine call from
`knowledge/carousel/ARSENAL.md` before a line of geometry is written: `K.make` for anything the
kit lists, `TXT.sky`, `TXT.ground`, `TXT.scatter`, `TXT.contact`, `TXT.weather` and
`TXT.interior` for the world around it. **A model the kit has is never rebuilt from primitives.**
**A model it lacks is built into the kit, not the deck**, and because `assets/js/kit/**` is
`upgrade` lane in `ownership.yaml`, which the build phases can't write, the chassis is where this
run builds it first: once, as an
`install(K, THREE, TXT)` function calling `K.define(name, { size, options, note, make })` under
the conventions in the header of `assets/js/txkit.js` (metres, y up, origin on the ground, front
on +z, `K.box`, `K.mat` and `K.tex` rather than raw primitives). Each frame calls it once after
`initKit` and then uses `K.make(name)` like any kit model, so it is shaped to be lifted into
`assets/js/kit/` unchanged. **Phase 17 makes that lift the same day**, so the next run calls it
with `K.make` and never builds it again.

**Render the cover first**, then run the chassis checks before any companion frame:

```bash
python3 .claude/skills/carousel-engine/render.py --slides-dir out/<date>/slides --out-dir out/<date>/render --only 1
python3 scripts/carousel/deck_chassis.py --slides-dir out/<date>/slides
python3 scripts/carousel/figure_bearing.py --date <date>
python3 scripts/carousel/depth_floor.py --slides-dir out/<date>/slides
python3 scripts/carousel/print_ban.py --assets --date <date>
python3 scripts/carousel/value_register.py --render-dir out/<date>/render --probe --date <date>
```

**Then audition THREE finished compositions before building the remaining six.** Keep the cover,
one evidence frame from the middle and frame 9. The evidence frame must draw a computed quantity
or relationship. Another distant view of the same model is insufficient. The close must show the
consequence of the story, with a different composition from the cover. The selected interior
frame is `art_plan.json`'s hardest frame, and `carousel-art-director` reviews the three rendered
frames on the session model before the other six are built. Read the three-frame study
in `examples/art-direction-proof/README.md` and inspect its images at 432px first.

Render those three and run `qa.py`. Then make the proof:

```bash
python3 scripts/carousel/art_preflight.py --date <date> --write
python3 scripts/carousel/critic_brief.py --run-dir out/<date> --slide 1 --slide <hardest> --slide 9
```

Give `art_preflight.webp`, the three full images, `art_preflight.json` and the selected
`critic_brief.py` craft lines and native crop paths to one
`carousel-art-director` on the session's model. The reviewer inspects all three at 432px
and full size, reads every native tile, and returns the review schema in
`prompts/carousel_studio.md` and its agent brief.
It returns a `review`
object with `decision: accept|revise`, an exact copy of the manifest's `inputs` map and three
ordered `frames`. Each frame records `slide`, `role` (cover, evidence, close), `subject`,
`visual_consequence`, `weakness`, `repair`, `encoding_reads`, `dominant_subject_finished`,
`feed_legible` and its own `inputs` digest map. A review of the headline alone is incomplete.
The reviewer names actual visible features rather than giving an aspirational score. Repairs here
precede the remaining art. After one unsuccessful repair, change the representation before
building six dependent frames. The later pixel, flow and panel limits remain in their own phases.

Store that object in `art_preflight.json.review`. If it says revise, rebuild the named composition
before building six more. On a BESPOKE run there is no audition and no art director: the slide
critic's verdicts bind the three frames (BESPOKE.md, "The three-frame art review is bound from the
slide critics"), and a frame that falls to a director is reviewed with every other unbound frame by
one director in one call, its repairs riding the next round of the repair queue. Each later review is a fresh `carousel-art-director` handed the earlier
`art_review.r<round>.json` path, never the earlier reviewer resumed by SendMessage, and each repair is
a fresh `carousel-slide-artist` as BESPOKE.md step 3 says: a resume after the 5-minute prompt cache
ends rewrites the agent's whole context (about $25 of the December 16th run, measured). Re-lighting an unrecognizable subject is insufficient. A kit model is
raw geometry; the camera, light, crop, surface and evidence make the illustration.

```bash
python3 scripts/carousel/art_preflight.py --date <date>
```

Only an accepted review bound to the current source, chassis and three images completes
`chassis`. Re-render and refresh this review when one of those changes. A repair later in the run
uses the same critic's brief recheck and the same editing budget, never an extra scoring panel.
Copy `art_preflight.webp` into the committed run record at ship. Phase 16 exports the review
after image compression, preserving its original render digests and binding the delivered bytes.
The final source and renders must match the accepted record. The existing panel still judges
the complete deck. Neither a dark frame nor this receipt declares the artwork excellent.

**THE THIRD ONE IS THE CAMERA, AND IT IS THE ONE THIS ENGINE KEEPS NOT USING.** At least five
frames of nine are STAGED: placed through a camera at true scale in metres, on a ground, with a
cast shadow from the chassis's declared light. A frame rendered through `txthree.js` that calls
`TXT.frame`, `TXT.ground`, `TXT.deckRig`, `TXT.add` and `TXT.snapshot` is staged, and
`depth_floor.py` reads it that way (its GPU_CUES, since 2026-09-23). That is the default now.
The canvas bench, `TXSCENE.create`, is for the rare frame that is not rendered. `assets/js/txscene.js`
has done all of this since September 11th and 241 frames were drawn in screen pixels anyway, with
54 of them LOADING the bench first. A camera a frame does not place through is a camera it did
not use. Read THE FRAME STANDS IN A PLACE in `knowledge/carousel/ILLUSTRATION_SYSTEM.md`, and
read the signature in `txscene.js` before each call: every option is optional and a wrong name is
silently a default, which has produced a full frame grey wedge and a glow at the origin.

Without `--plan` the second one adds the half a storyboard cannot prove: that the declared figure
reached the DRAWING. It reads the frame's code with the text nodes stripped, so a number that
landed in a headline and never on the canvas fails here even though the dossier declared it.

The run owns `assets/js/deck/**` and nothing else under `assets/`. It may build a world. It may
not edit the workshop.

