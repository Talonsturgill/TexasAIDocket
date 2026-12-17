## PHASE 11 — ART BUILD

At this phase entry, stamp `python3 scripts/carousel/studio_clock.py --date <date> --checkpoint audition_done`.

Write the slides. `out/<date>/slides/slide-01.html` and so on, 1080x1350, bespoke per the
dossiers, every one of them loading the chassis Phase 10.5 wrote. **Every engine call, kit model
and library a frame uses is looked up in `knowledge/carousel/ARSENAL.md` first**, with its
signature and options, because a wrong option name is silently a default. **The order of work is
the craft, and it is in `ILLUSTRATION_SYSTEM.md` under that heading. Eight rules from it bind
here:**

1. **After the three-frame audition, build the remaining closing beats first.** Every judged deck was thinnest where the argument
   lands, because the budget ran out there. The close, then the turn, then the open.
2. **Image before type, on every frame.** Draw the image, render it, and read it at 432 px with
   NO type on it. If it is not an image yet, no headline will make it one. Then fit the type,
   measure the line boxes, and hand the reserve to the art.
3. **One visual argument, material vocabulary, light and grade.** The subject and its rendering
   technique follow each claim. Continuity can be a measured scale, a changing motif or one object.
   Use `TXBENCH.relief` for a material evidence field or `TXT` for a spatial scene. There is no screen at all, since
   2026-09-23: the print register is deleted and `print_ban` refuses it.
4. **`TXDECK.finish(cx)` is the last line that touches the art canvas, on every frame.** One
   line, the deck's own grade. It was missing from 204 of 205 shipped slides and that is the
   single largest measured cause of the flat look. A frame may move bloom and aberration and
   nothing else.
5. **No plate, ever.** Type sits in a reserve the art left. If the type needs a box to be
   readable, the art under it was drawn without knowing where the type goes, and the fix is the
   art. A wash under 0.55 alpha is atmosphere and is allowed **only to darken**: a pale wash over
   the art to seat dark type is the faded look the owner rejected on 2026-10-04, and
   `value_register.py` measures the result. `deck_chassis.py` measures the alpha.
6. **A slab is never a subject, and a kit model is never rebuilt.** Every standing thing in a
   rendered frame comes from `K.make` with a model `ARSENAL.md` lists, placed with `TXT.add` and
   seated with `TXT.contact`. A thing the kit lacks is the chassis's kit model from Phase 10.5,
   never geometry written into one frame, and Phase 17 lifts it into `assets/js/kit/`. `TXSCENE.sprite` and the `TXOBJ` catalogue
   are for the rare frame that is not rendered. The bench serves the chassis, never the other way
   round.
7. **None of the model's own defaults without a reason.** Asked for design work without
   direction, the model this routine runs on falls back on a few default styles, and a general
   "avoid a generic look" only swaps one for another. `ILLUSTRATION_SYSTEM.md` names them for
   this brand under "What still fails": a cream or off-white ground, italic accent words in a
   headline, numbered section labels beside the counter, pill-shaped chips (except on a look v2 deck,
where labels ARE accent pills from `TXLOOK.css`). A frame uses one only
   where its dossier argues for it. If the deck reaches for a default that list does not name,
   Phase 17 adds it there.
8. **Every rendered frame stands in a place, and passes THE SHOWSTOPPER TEST before type.**
   An EXTERIOR frame stands in the deck's world: `TXT.sky` before the
   snapshot, a `TXT.ground` surface, scatter kept off the type with `avoid`. An INTERIOR frame, a
   hearing room, an office or a document on a desk, has no sky and never fakes one. It stands in a
   room `TXT.interior` builds (a floor with tooth, walls that take the shadows, a lit window, the
   studio environment), lit by the deck's rig, and never a flat background colour. `print_ban.py`
   requires a spatial frame to call `TXT.sky` or `TXT.interior` before its kept snapshot.
   In a LOOK V2 run an object frame stands in `TXT.studio(R, { tone })` instead of a dark `TXT.interior`, and `TXT.stage` and the dark room are not called.
   A material relief instead uses `TXBENCH.relief` with its measured height, materials and casts. Both get `TXT.contact` under every standing thing, `TXT.stage(R, subject)`,
   `TXT.weather` before the snapshot and a manufactured edge through `TXT.roundedBox`. A room in a
   staged deck is dark around one source, its key through the window and its back wall in shadow.
   Then cover the type and read the frame at 432 px (on a look v2 deck, THE SHOWSTOPPER TEST, LOOK V2
   in `ILLUSTRATION_SYSTEM.md` replaces the dark wording here): one subject filling the frame on a dark field,
   true blacks and one bright edge, weight where things touch the ground. A frame that fails that
   is not finished, and no headline makes it one.

```bash
python3 .claude/skills/carousel-engine/render.py --slides-dir out/<date>/slides --out-dir out/<date>/render
python3 .claude/skills/carousel-engine/qa.py --render-dir out/<date>/render
python3 scripts/carousel/deck_chassis.py --slides-dir out/<date>/slides
python3 scripts/carousel/deck_coherence.py --render-dir out/<date>/render --storyboard out/<date>/storyboard.md
python3 scripts/carousel/layout_check.py --date <date> --require
python3 scripts/carousel/bespoke_check.py --slides-dir out/<date>/slides
python3 scripts/carousel/value_register.py --render-dir out/<date>/render --date <date>
```

**`deck_coherence` red is a rebuild, not a note.** It means the deck strobes, which is the thing
the owner asked to have fixed, and a deck that strobes is not a deck.

Never ship a FAIL. Re-render only what changed with `--only 3,7`. **`layout_check --require`
runs here, before any critic sees a frame**, because a critic's round costs more than a gate's
and the gate is what finds the plate: it measures detail and a silhouette inside each frame's
declared rect at thumb scale, the rotation over the nine layouts, the bleeds, and the one
accent's presence and restraint. A frame it refuses is redrawn, not argued for.

**Read the exit code first, then the QA report.** The exit code is the verdict and a non-zero one
is never shipped. Exit 0 is not the whole answer, because the report names the worst point rather
than the average, and it sees canvas ink that no DOM check can. A slide that draws nothing renders
without error.

## PHASE 12 — PIXEL REVIEW (the taste gate)

At this phase entry, stamp `python3 scripts/carousel/studio_clock.py --date <date> --checkpoint art_done`.


Run `python3 scripts/carousel/critic_brief.py --run-dir out/<date>` and give each assigned
slide's craft block and native crop paths to its critic. The helper rejects changed source
images, changed tiles and incomplete coverage; re-render those frames before review. Critics
read every tile at 100 percent for texture and light, plus the full composition and feed thumb.
Spawn `carousel-pixel-critic` agents in parallel, one per one or two slides. They transcribe every
visible word and grade against the dossier's own checklist, **and against the primary image law:
is the subject the dossier named actually there, at the size it declared, readable as one thing
at 432 px, rendered rather than placed, with no screen on it, AND does it pass THE SHOWSTOPPER
TEST in `ILLUSTRATION_SYSTEM.md` (the LOOK V2 version on a v2 deck, where the field is the tone's
lit colour and never black): one subject filling the frame on a dark field, bold in value with
true blacks and one bright edge, standing somewhere rather than in a void, with contact and
weathering where things meet the ground.** Fix what they
find, re-render ONLY the frames you changed (`render.py --only`), run `qa.py` and
`value_register.py --render-dir out/<date>/render --date <date>`, and re-review ONLY those frames.
A repair that changes an exposure, a wash or a camera can move a deck back into the mid tones, and
the register measures the frames as they are now, not as they were before the round. **At most two pixel rounds.** After the second, keep the best version of any
holdout and name it in the run record for the panel. Then 1 `carousel-flow-critic` on the contact
sheet AND the full renders, with the craft blocks and native crops for its weakest subjects.
It judges the deck as a sequence rather than as nine slides.

**THE PIXEL CRITICS RUN ON THE SMALLER MODEL TIER, AND THE FLOW CRITIC CARRIES THE ART (owner,
2026-10-02).** This is the sibling product's arrangement since September 25th. On September 27th
the smaller tier caught every planted defect, the typo, the wrong figures, the dark dek, the wrong
counter and the em dash, and found 4 of the 14 art defects the judges named where the session's
model found 12 (CLAUDE.md, "Which model a subagent runs"). So the pixel critics are the
mechanical pass, every word and every acceptance item, and the art judgement they miss is the
flow critic's job on the session's model:

**THE FLOW CRITIC RETURNS `craft`, THE DECK'S ARTWORK TEST (2026-10-03, the sibling's).** It grades
the deck against `artwork_craft` the way the judges will, finds the weakest frame first, and checks
five causes by slide number: one shot on more than three frames, a largest object left least
modelled, a dead region or a hero too small to own its frame, a render artifact, and no tonal arc.
**Repair `craft.weakest_frames` before the panel, one concrete change each**, then re-render those
frames, re-run `qa.py` and re-review them. Use one whole-deck flow pass. Apply its concrete
art repairs and have the pixel critics recheck changed frames. The final panel reads the whole
sequence independently. A failed factual, render or legibility gate still requires a repair and
fresh verification; these polish limits never permit a hard failure. Its `craft` block goes into the run record either way, because the
panel will charge the same frames if they are not fixed.

**TELL THE FLOW CRITIC THE CURRENT ROTATION RULE, IN THE SPAWN PROMPT, EVERY ROUND.** Its own
definition used to say "no two frames in a row laid out the same way, at least five layouts
across nine" and "the print register varies with the layout". Those were the SUPERSEDED rule as
of 2026-09-16, and the print register itself is DELETED as of 2026-09-23, so a critic asking for
one is asking for the look the owner rejected. A maintainer session replaced both sentences with
a pointer to `ILLUSTRATION_SYSTEM.md` on 2026-09-23, and a critic enforcing a superseded rule
argues the deck back toward the defect it was changed to fix, so the rule still travels with the
deck:

> The rotation rule changed on 2026-09-16. Read `knowledge/carousel/ILLUSTRATION_SYSTEM.md`,
> "THE DECK IS THE UNIT", and judge against that. If anything in your own definition disagrees
> with it, this paragraph wins. At most TWO of the same archetype in a row and at least THREE distinct,
> not five. ONE visual argument, ONE light, ONE grade for the whole deck, and no screen at all,
> because the print register is deleted. Judge
> whether the nine frames read as one deck and whether at least two continuity devices are
> doing real work, and treat a deck that turns the page nine different ways as a FAULT.

**AND THE SAME PARAGRAPH GOES TO THE TREATMENT DIRECTORS IN PHASE 9, WHICH MATTERS MORE.** They
run FIRST and their pitches become the dossiers, so a director planning to an old rule seeds a
deck the flow critic can only complain about afterwards. Hand every director the same paragraph
above with its pitch brief.

`scripts/carousel/layout_check.py --prose` reports any surface still carrying the old wording,
the agent definitions included, and a finding there is fixed on the surface, never on the list.
**Pixel critics recheck only the frames changed by a repair.** After the single whole-deck
flow pass, apply its repairs and have the pixel critics recheck those changed frames. On a BESPOKE
run the flow pass runs beside the first slide critic and its repairs join that round's queue, one
artist per frame and one critic for every changed frame (BESPOKE.md step 3). The final
panel reads the complete result. Never start a second whole-deck flow pass for a polish recheck.

When the last round settles, before anything is assembled:

```
python3 scripts/carousel/copy_sync_check.py --date <date>
```

**Run it after every round, not once.** This phase is where display text gets edited straight into
a slide's HTML, because answering a critic that way is faster than going back through `copy.json`.
The moment that happens the record disagrees with the deck, and every artifact downstream, the
email, the ledger, the archive page, is built from the record. In the sibling product a kicker was
hand-edited in the HTML and `copy.json` kept the old string until the scorer caught it at the ship
gate.

It also checks that every claim id a slide cites exists in `claims.json`. `claims_check` proves the
claims file is sound and `aggregate_check` proves the arithmetic on top of it. Neither asks whether
the id a SLIDE points at is one of them, so a slide citing a claim that was dropped during
verification satisfies every other gate in the run.

**Fix `copy.json` to say what the slide says.** Never edit the slide to match a stale record. The
render is what a reader receives.

## PHASE 12b — THE EIGHT GATES ON THE SETTLED FRAMES

Run all eight. This heading used to say four, the ones built after the 2026-08-19 run, and the
list grew under it. Every one of them exists for a defect that reached a published frame.

```
python3 scripts/carousel/plan_render_check.py --date <date>
python3 scripts/carousel/absence_check.py     --date <date>
python3 scripts/carousel/craft_floor.py       --date <date>
python3 scripts/carousel/coherence_check.py   --date <date>
python3 scripts/carousel/texan_check.py       --date <date>
python3 scripts/carousel/noun_trace.py        --date <date>
python3 scripts/carousel/layout_check.py      --date <date> --require
python3 scripts/carousel/print_ban.py         --assets --date <date>
```

**`print_ban` runs again here, on all nine frames.** On the probe it proved the chassis. Here it
proves the deck: at least six frames rendered, five standing in the world, and no frame that calls
`TXT.sky` with its camera pointed where the sky isn't. Until 2026-09-26 the probe was the only
place a run asked, so a frame two to nine that looked straight at the ground reached the panel, and
no. 33's frame 4 spent all five rounds there (Codex, PR 369). `panel_ready` asks the no-sky
question again before every round, because a repair can turn a settled frame toward the ground.
Every snapshot of a frame that stands in the world or a room prints a verdict into the render
report: `TXT: SKY IN FRAME` or `TXT: ROOM IN FRAME` when it shows its place, `TXT: NO SKY IN FRAME`
or `TXT: NO ROOM IN FRAME` when it doesn't. `qa.py` lists a clean verdict as a console warn and
`gate_status` doesn't count it. A frame that stands somewhere and printed no verdict never went
through `TXT.snapshot`, a 2D fallback behind a branch, and both gates fail it.

**`layout_check` runs again here, on the frames the critics settled**, for the same reason
`copy_sync_check` runs after every round: a repair pass edits frames, and a frame repaired into
a plate with a headline on it passes every gate above this line.

**`plan_render_check` — the frame has to be the one the dossier described.** `dossier_check`
proves a plan EXISTS and never that it was executed, and a pixel critic then grades each frame
against that plan, so an unexecuted plan passes every review after it. Slide 5 of 2026-08-19 said
the differing words are marked in pecos and shipped uniform ink for FIVE scoring passes, on the
frame the whole deck turns on.

It also prints the ratio of acceptance items that assert anything a render could contradict. On
the deck that scored 8.03 that ratio was **0 of 46**. If yours is near zero, the acceptance lists
are descriptions rather than tests. `knowledge/carousel/SLIDE_DOSSIER_SPEC.md` says how to write
one a machine can check, and it costs the writing nothing.

**`absence_check` — a negative needs a document behind it.** Every honest absence in three decks
names where it looked. Every fabricated one named nothing. This flags a sentence that says
something is missing without naming the document it is missing from.

**`noun_trace` — a named thing has to come from a source.** The positive half of what
`absence_check` does for negatives. It shipped a county judge renamed ITS EXECUTIVE, a filled
dot in HARRIS COUNTY for a claim carrying no coordinates, and MAP, a product name, on the frame
whose entire claim is that no product is named. It warns and never fails, because a copywriter
legitimately writes a short form the claim spells out in full. Read the list, it takes seconds.

**`craft_floor` — no frame ships that nobody drew.** Per frame, not per deck. Slide 2 of
2026-08-19 shipped at two hundred times flatter than slide 1 and broke no rule because no rule
existed.

**`texan_check` — can a reader tell where this happened and what to do next.** It never fails a
placeless story and it is not a scold. It prints a profile, and the one line to act on is the
closing frame. A story with no county is NOT capped: the 2026-08-19 deck named no Texas place
anywhere and scored the highest story mark of the three. A story with no NEXT STEP is, and the
closing frame is the cheapest frame in the deck to rewrite.

Run `texan_check --text "<the candidate>"` back at SELECTION too. A run that knows on day one it
has no county knows it must carry the score on art and on the closing frame, instead of learning
it from a judge in round four.

## PHASE 13 — AGGREGATE GATE (every number the deck invented)

```
python3 scripts/carousel/aggregate_check.py --date <date>
```

`claims_check` proved each claim has a source. This proves the ARITHMETIC ON TOP of them. A slide
reading "FIVE PUCT FILINGS" is not quoting anything: it is a count the deck computed, and a
computed number is a fresh factual assertion in the largest type on the page.

The sibling shipped exactly that. A slide printed FIVE where the answer was four, because a
federal notice had been counted as a state posting, and slide 09 of the same deck said four.
Machine QA passed, the copy gate passed, the claims gate passed. A human caught it by reading, and
the same run's fact-checker had already rejected an "eight days" span for this very error.

Declare every count, span, duration and ratio in `out/<date>/aggregates.json` with the claim ids it
was computed from. An undeclared aggregate fails, which is deliberate: "I did not notice it was an
aggregate" is precisely how the sibling's five got rendered.

## PHASE 14 — FINAL ASSEMBLY

```bash
python3 .claude/skills/carousel-engine/assemble.py --slides-dir out/<date>/slides \
    --render-dir out/<date>/render --out-dir out/<date>/final --title "<document title>"
```

Confirm `assemble_report.json` says `pdf_mode: "vector"`.

## PHASE 14b — READY FOR THE PANEL (run this before you spawn a single scorer)

```
python3 .claude/skills/carousel-engine/qa.py --render-dir out/<date>/render
python3 scripts/carousel/print_ban.py --date <date>
python3 scripts/carousel/value_register.py --render-dir out/<date>/render --date <date>
python3 scripts/carousel/panel_ready.py --date <date>
```

**`qa.py` runs first, every time.** `panel_ready` reads contrast off `machine_qa.json`, and every
frame re-rendered since Phase 11 left that file describing a frame it replaced. `panel_ready`
refuses a QA file older than the newest render, missing a frame or missing altogether, so a run
that skips the first line gets a red second line rather than a reading of the old deck.

**A frame edited after its render is not ready either.** `panel_ready` holds each PNG and the
render report to the frame's own HTML and to the deck chassis it loads from `assets/js/deck/`. A
repair whose `render.py --only` named the wrong frame, or died before reaching it, leaves the
pixels from before the repair, and `qa.py` would measure those and call them fresh (Codex, PR
369). Render the frame the message names, run `qa.py`, then this again.

**Non-zero means the deck is not ready to be SCORED.** It does not mean the deck is unshippable.
Fix the frame and run it again. Do not spawn a scorer while this is red.

**WHY THIS PHASE EXISTS, and it is the owner's own diagnosis, given twice in two days.**

> judges are becoming a token burning crutch masking your inefficiencies

That is correct and `scoring_rubric.yaml` already carries it. Carousel no. 7 was scored FIFTEEN
times in one run, going sideways rather than up across a night of work. Carousel no. 8 the next
day was scored THREE times, and every one of those panels spent itself finding things a
measurement finds for nothing:

| round | what three judges were paid to discover |
|---|---|
| 1 | a fabricated board quotation, and a record saying a board acted while citing the document that only asked it to |
| 2 | a first comment pointing readers at a frame rebuilt out from under it, and a MODELED disclosure rendering as a broken sentence behind an opaque plate |
| 3 | six text nodes still exempt from the occlusion and contrast checks, after the run had reported the exemption removed |

**A PANEL IS A CHECK ON A DECK THE RUN ALREADY BELIEVES IS FINISHED.** It is not a design loop and
it is not a proofreader. A run that ships a half-considered frame into three scorers is paying
three model calls to be told what one measurement would have said, and then paying again next
round because the fix introduced the next defect. Both of round 2's hard fails were manufactured
by round 1's own repairs.

The six things this gate measures are the six that kept REACHING the judges because nothing else
was looking. **It does not measure taste and it never will.** Composition, story, stakes, voice and
variety are exactly what the panel is for, and this gate exists so the panel spends itself on
those rather than on a plate sitting on top of a sentence.

The sharpest of the six is worth stating here because it will happen again under another name.
`qa.py` returns early on any node marked `data-decorative`, BEFORE the occlusion and contrast
checks. On 2026-08-26 the deck carried that attribute on every `MODELED` disclosure and every
source attribution, so **the deck had exempted its own honesty labels from its own gates**. A line
whose whole job is saying what the record does not give is the opposite of decoration. Any
mechanism that lets a frame opt out of being measured will eventually be pointed at the thing that
most needs measuring.

**Before you run it, do the pass yourself.** Open the nine thumbs at feed size and read them as a
stranger would. The gate is a floor under that pass, not a substitute for it.

