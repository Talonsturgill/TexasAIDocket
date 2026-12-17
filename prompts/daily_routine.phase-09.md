## PHASE 9 — DIRECTORS ROOM (the planning phase that earns the deck)

### Optional weekly presentation feedback

Before assigning the director/planner, if the private repository is not already attached,
use Claude's built-in `mcp__claude-code-remote__add_repo` for exactly
`talonsturgill/social-content-feedback` with `access: read` through the existing GitHub connection. This grants no new account
permissions and installs no credentials. If attachment is unsupported or denied, continue
without an action; do not seek another identity or workaround. After successful attachment, run
`python3 scripts/read_social_feedback.py --generator texas_carousel --repo-dir .`.
Use only its sanitized output, never the private brief or fetched repository. `[]`, denied
access, malformed/expired advice or a timeout means continue normally without an experiment.
Do not install credentials, widen access, retry through another identity or block production.
Pass a valid action to the existing director/planner and only the relevant copy/visual agent.
It is one optional creative experiment for the current ISO week, not a new assignment or gate.
Read this week's earlier `runs/carousel/<date>/social_feedback.json` records before adoption. Reuse the same action
when suitable; never switch to a different action during that week or add a second experiment.
Facts, sourcing, quality, privacy, voice, rights, production, schedule and distribution rules
always win. Do not retrofit locked production or change a sourced claim to fit the advice.
The planner makes an explicit apply/decline decision; the relevant agent carries an accepted
action into its existing plan and the final artifact is checked for actual adoption.
Track that decision in the existing run planning state. At the normal archive step, write
`runs/carousel/<date>/social_feedback.json` as `[]` when there was no valid action, otherwise a one-item JSON list
containing only the reader's `field`, `change`, `week`, `brief_sha256`, plus `status`
(`applied` or `not_applied`) and `reason` (`applied`, `guardrail_conflict`, `not_relevant`,
`production_locked` or `weekly_action_locked`). Mark applied only after checking the released
artifact; keep the final disposition with the shipped run for next week's outcome comparison.
No free-text rationale, private metrics, evidence IDs, raw reports or copied brief belongs in
public run records, prompts, PRs, captions or worker packets. Do not change any delivery step.

**From October 17th onward, read `prompts/carousel_studio.md` before assigning the directors.**
It defines the two physical render routes, the hardest-frame audition and reuse of unchanged
visual reviews. Its route rules replace the GPU and single-object quotas below. Every factual,
source, numeral, layout, value, bespoke-art and final-panel gate still runs. The studio plan is
written before the copy room or the remaining slides. Record actual phase times with
`scripts/carousel/studio_clock.py`; a target is a scheduling signal and never a reason to skip a gate.

**BEFORE ANY DIRECTOR IS SPAWNED, hand each one the current rotation rule.** Their own definition
carried the superseded numbers until a maintainer session replaced them with a pointer to
`ILLUSTRATION_SYSTEM.md` on 2026-09-23, and these agents run before everything else, so a stale
pitch here is a deck the later phases can only argue with. The paragraph travels with the brief
anyway, because it is the one copy of the rule no later edit can strand. It is in Phase 12 under
the flow critic and is the same one. **They also name the deck's
continuity devices**, at least two from `ILLUSTRATION_SYSTEM.md`, because `layout_check --require`
refuses a storyboard that declares fewer and the directors are who decide them.

First, ask the machine what it has learned:

```
python3 scripts/carousel/instincts.py --top 5
```

Hand whatever it prints to the directors and to the copy chamber. **If it prints nothing, hand
them nothing.** An instinct reaches that list by surviving three runs without being contradicted,
and a lesson no run has confirmed is worth less than the director's own judgement. Decks have
shipped here since August 16th and the ledger carries confirmed instincts, so an EMPTY list is no
longer the expected case. It means the ledger stopped being confirmed, and that is a line in the
run record and a job for Phase 17's `--confirm` and `--contradict`.

## THE ARTWORK IS RENDERED. THE PRINT SCREEN IS DELETED. (AUTHORITATIVE, owner, 2026-09-23)

**The owner, verbatim:** *"delete that fallback bullshit look, make it impossible for me to have
to tell u this again."* And on why: *"a few days ago we made a bunch of updates to the automation
so that it would stop just trying to use like that faded look with the stupid shapes because it
looked bad. And so it would start actually creating like its own artwork for each run. But it's
not doing that. It's reverted back to the same old bullshit artwork on these last runs."*

**`assets/js/txink.js` IS DELETED and `examples/editorial-deck/` IS DELETED.** The print screen,
halftone, line, hatch and stipple, pushed every surface through one engraved texture, and that
texture IS the faded look. It came back on 2026-09-19 because THIS FILE told every run to print:
it said every frame is "printed in paper and ink" and called the editorial deck "what a 7 looks
like". Nothing here says that any more, and `scripts/carousel/print_ban.py` fails the build if
the module, its vocabulary, or a printed frame ever returns.

**Every frame is RENDERED, the way the sister corpus renders it.** Its own doctrine, THE RENDERED
LADDER: *"hero slides should reach for the highest rung the story supports. GPU PBR, real
materials, soft shadow maps, IBL reflections, ACES. The default for object heroes."* Here that is
`assets/js/txthree.js` on `three.module.min.js`, proven in this container on 2026-09-23 at about
six seconds a frame. Concretely:

- **One visual argument carried through the deck**, with subjects or measured marks chosen per frame. For an object-led treatment the sister
  corpus carries a tide staff or a sea ice model through nine frames. Solid, with a real material
  (`TXT.mat.steel`, `clay`, `plastic`, `emissive`), lit by one rig, casting a soft shadow onto a
  ground it touches.
- **At least six of nine frames use a physical renderer, `txthree.js` or `txbench.js`.**
  `print_ban.py` counts them. A frame that avoids the word print by drawing flat 2D shapes has not
  met this either.
- **The figure is built out of geometry**, per THE ARTWORK CARRIES THE DATA: forty engines are
  forty rendered units, a ratio is two rendered lengths at one scale, parallel projection for any
  quantity and perspective only for scenes.
- **Finish with `txpost.js`**, the film grade, never with a screen. Grain is a grade on a render,
  not a substitute for one.
- **Text stays DOM.** Never render type in 3D, because the PDF must keep vector type.
- **Every rendered frame stands in a WORLD** (new 2026-09-24, and it is what no. 32 was missing).
  The owner, the day after the render shipped: *"the artwork hasnt hit the mark yet ever, and it
  needs to be a SHOWSTOPPER every single slide should literally look world reknowned."* No. 32
  rendered all nine frames and still scored 6.8 on craft, because the engine gave every frame a
  flat background colour, hard shadows and a second tone curve. The engine now carries the world:
  `TXT.sky` (a real sky, IBL rendered from it, haze in its horizon hue), `TXT.ground` with a
  `surface`, `TXT.scatter`, `TXT.contact`, `TXT.weather` and `TXT.roundedBox`. **Look at
  `examples/world-proof/compare.webp` before anything else in this phase**: the same model and
  camera as no. 32 frame 6, before and after, differing in the engine alone. `print_ban.py` counts
  frames placed by `TXT.sky`, `TXT.interior` or `TXBENCH.relief`, at least five of nine
  and the probe one of one. A built interior does not need a sky.
  `ILLUSTRATION_SYSTEM.md`, THE WORLD, has the five calls, the table of worlds and THE
  SHOWSTOPPER TEST every critic applies.
- **LOOK V2 SUPERSEDES THE STAGE (owner, 2026-11-14), for every run dated on or after
  `config/carousel/look.json` `v2_from`.** *"make it 10x better, the artwork on the carousels is nowhere
  near the quality it needs to be."* Declare `look: "v2"` and a `tone` (wonder, explainer, win, watch,
  people; at most two `watch` in seven) in `TXDECK.declare`, `grade: TXLOOK.grade(tone)`, sky preset
  `TXT.V2_WORLD[tone]`, load `txlook.js` after `txdeck.js`, stand object frames in `TXT.studio`, seat
  type with `TXLOOK.typeWash`, start reliefs from `TXLOOK.sky2d` with saturated tone albedos. No
  `TXT.stage`, no dark room, no black wash. CLAUDE.md, LOOK V2, is the rule and
  `examples/look-v2-proof/2026-11-14/` the worked example; look at its contact sheet before a director
  is spawned. The paragraph below is history for runs before v2_from.
- **And every deck is BOLD, which is THE STAGE (owner, 2026-10-04; runs before look v2 only).** *"the Alaska one, when I look
  at it, it just kind of like wows me ... It's more like bold. The Texas one ... it's just more like
  faded colors."* Measured: 42 percent of a Texas frame sat in the mid tones (L* 30 to 70) against
  the sibling's 13, and 19 percent was near black against 61. The world above was the cause, so
  **start in `lastLight`**, the house register and a STAGED world, or `floodlit`: a dark field, one
  subject filling a third to two thirds of the frame in a pool of light, the world behind it gone
  dark (`TXT.stage`), light type on the dark field, and never a pale wash over the art. Any other
  world is argued for in the treatment and still has to pass `value_register.py`. **Look at
  `examples/bold-proof/` before anything else in this phase**: three shipped decks beside the same
  frames through the staged engine, and the sibling's deck beside them as the standard.

**Read `knowledge/carousel/ILLUSTRATION_SYSTEM.md` first, THE STAGE before THE WORLD, and look at
`examples/bold-proof/README.md` with its sheets, `examples/world-proof/compare.webp` and
`examples/figure-bearing/contact_sheet.webp` before a director is spawned.** The first is a measurement of the engine's light and atmosphere and
never a subject to copy. The second is solid
shaded forms drawing a computed figure, with no screen anywhere, and it is the owner's own worked
example. Hand each director this section, the doctrine and both examples, and have each pitch its
WORLD from the table in THE WORLD, with the reason this story wants that light, and `lastLight` is
the one to argue away from rather than toward. **On a look v2 run the director pitches a TONE and its
`TXT.V2_WORLD[tone]` instead, and never a staged dark world.** **Every frame still
carries one drawn SUBJECT at true scale owning at least thirty percent of the frame, in one of the
LAYOUTS rotated across the deck, and now it is RENDERED rather than printed.**

Then read `knowledge/carousel/TECHNIQUE_LIBRARY.md`. Everything above its SUBJECTS section is a
surface, what a frame is made of, and a technique is chosen because this claim wants it.
`why_this_technique` in the dossier is where that is argued. A cartographic claim wants
cartography. A claim about a quantity over time does not become one by being drawn on a map.

**THEN PLAN FROM THE ARSENAL, BEFORE ANYTHING IS MODELLED.** `knowledge/carousel/ARSENAL.md`
lists what this machine already has: every `TXT` engine call and world, and THE KIT, true scale
Texas models of people, houses, trees, vehicles, the grid, industry, civic buildings, rooms, the
ranch and the land, each with its size and options. Hand its KIT and ENGINE sections to every
director with the brief. **A model the kit has is never rebuilt from primitives.** A capsule
person, a box house or a blob of an oak when `person`, `ranch_house` and `live_oak` exist is the
defect that page exists to end, and it is graded as one. **A model the kit lacks is built into
the kit, not the deck**: once, as a kit model under the kit's own conventions (Phase 10.5 says
where), never as geometry written into one frame.

Spawn 3 `carousel-treatment-director` agents in parallel, each with a different creative lens and
the variety ledger's exclusions. **Each pitches nine SUBJECTS and nine LAYOUTS before it pitches
a surface**, and names every object by its kit model and options from `ARSENAL.md`
(`K.make('pump_jack', { crank: 40 })`), or, only for a thing the kit does not have, says in metres
what it will build instead. Synthesise: pick one, graft the best of the others, and write the
reason down. Each director writes its pitch to `out/<date>/treatments/<lens>.json` and hands back its
concept (11b). Read the pitch you pick whole, and from the others only the parts you graft.

**The rotation is checked before a dossier exists.** Write the nine layouts as a list and run it
through the table in Node:

```
node -e 'require("./assets/js/txlayout.js"); console.log(TXLAYOUT.check(["FULL_BLEED","DOCUMENT","FIGURE_SCALE","OBJECT_AND_CAPTION","GRID","DIAGRAM","CLOSE_CROP","SPLIT_HORIZON","FULL_BLEED"]))'
```

An empty list is a plan. Anything else is rewritten here, where it costs a line, because
`layout_check.py` will refuse the same sequence after nine frames are drawn.

Then write a **dossier per slide** before any code. It OPENS with `layout`, `primary_image`
(the subject, the rect it owns in frame px, the edges it bleeds) and `accent`, then what it
claims, which claim ids, the technique, the composition, the value structure, the palette drawn
from this story's own region, and an acceptance checklist the pixel critic will grade against.
The format is `knowledge/carousel/SLIDE_DOSSIER_SPEC.md`, and `examples/figure-bearing/storyboard.md`
carries dossiers written this way.

**No code is written before the dossiers exist.** A slide planned while it is being coded is a
slide that will be argued for rather than judged.

**Beside the nine dossiers, write the deck's `## CRAFT PLAN` (2026-10-03, the sibling product's).**
One row per frame: its shot, opening with `AERIAL`, `WIDE`, `MEDIUM`, `CLOSE` or `MACRO`, and its
largest object with how that object is modelled, its material, light, contact and weathering.
Then `Showstopper frame: NN` and `Tonal arc:`. No shot carries more than three frames, because one
hero in one world is the law and the camera is what varies. The format and the reasons are THE
CRAFT PLAN in `knowledge/carousel/SLIDE_DOSSIER_SPEC.md`. `dossier_check` below fails a storyboard
without it. On October 2nd the craft judge named a featureless slab of coping and a bare wall, each
the largest thing in its frame, and a hero under a tenth of the frame height on four frames, in
round one and again in round five. Each was a planning decision nobody wrote down.

```
python3 scripts/carousel/dossier_check.py --date <date>
python3 scripts/carousel/figure_bearing.py --date <date> --plan
python3 scripts/carousel/depth_floor.py --plan --date <date>
```

The third asks for the `depth:` block: the camera each frame stands in, and at least two cues it
builds, on enough frames to meet the floor. It is CHECKED here and not merely described, because
the version of this that only described it let a storyboard omit every block and discover that
after nine frames were implemented. A frame conceived flat is not rescued by lighting it better,
which is the same argument the paragraph below makes about rounds.

**THE SECOND ONE IS THE ARTWORK'S CONCEPTION GATE AND IT IS RED UNTIL YOU DO THE WORK.** At least
six of nine frames declare `data_in_art:`, naming a figure from `figures.json` and the drawn
parameter it sets. It is here, before a line of render code exists, because the score history says
quality is set at conception and cannot be added later: the decks of September 14th, 15th and 16th
scored 7.118, 7.578 and 7.492 in ONE round each, and the four after them scored 6.80 to 6.97 in
FIVE and SIX rounds. More rounds produced worse decks. A frame conceived as wallpaper is not
rescued by five rounds of better lighting.

If the gate is red, the fix is never to soften the declaration. It is to CHANGE WHAT THE FRAME
DRAWS, which is cheap now and costs a full redraw after Phase 11. Read THE ARTWORK CARRIES THE
DATA in `knowledge/carousel/ILLUSTRATION_SYSTEM.md` first.

These two are the only gates in the run that fire before anything is drawn, and that is the whole
point of them. **A pixel critic grades each slide against its own dossier, so a bad plan executed
faithfully passes every review that comes after this one.** In the sibling product a dead lower
zone was named by the scorer in six consecutive runs and never fixed, because by the time the only
reviewer who could see it looked, the budget to rebuild four slides was gone. It reached the
scorer six times because the dossier had written the empty bottom band into the plan and every
critic downstream was grading against that plan.

Fix the plan here, where it costs a paragraph.

