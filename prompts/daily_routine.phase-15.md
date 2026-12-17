## PHASE 15 — SCORING, BY A PANEL OF THREE

At this phase entry, stamp `python3 scripts/carousel/studio_clock.py --date <date> --checkpoint review_done`.


**`panel_ready.py` must exit 0 before you spawn anything here.** See Phase 14b. A panel is a
check on a deck the run already believes is finished.

### THE ROUND RULE, and it is the most expensive habit this routine has

**THE LADDER, the sibling's gate (owner, 2026-09-24).** The rubric's `ladder` sets the bar each
round must clear, stepping DOWN with the rounds of work the deck has had, and at `max_rounds` the
finished deck ships whatever it scored, with the shortfall named in the email and the run record.
There is no hold and no floor. `panel.py` writes `ship`, `rung` and, under the rung, a
`work_order`: **under the rung means KEEP EDITING**, the judges' named defects, then re-render and
re-score. In the owner's words: *"The deck should always ship"* and *"there's never a reason to
stop editing it to actually just meet the standard."* A deck under the bar is never a failed run.
The scale itself is the sibling's since the same day ("most good work is 7 to 8"), and the rubric's
header carries the measurement that moved it.

**TWO ROUNDS, NOT THREE (owner, 2026-12-17: "do stop after round 2, just make sure the automation
is strong enough to support that with quality still").** Round 1's rung is 8.0 and round 2's is 7.7,
and round 2 is the cap, where the finished deck ships. On the twelve decks of November 27th to
December 16th round 3 moved the total about +0.02 on average and lowered it on four, and the
rubric's header carries the table. Two rules keep a repair from shipping a worse deck:

1. **Back up before you repair.** Before round 1's repair touches a frame, copy that frame's
   module and its rendered PNG to `runs/carousel/<date>/round1/`. After the repair renders, its
   slide critic scores the repaired frame the same way it scored the first draft. **A repaired
   frame that scores under the frame it replaced goes back to the backup**, and the run record
   names it. A repair is evidence, not a promise.
2. **The better scored version ships.** If round 2's weighted total is under round 1's and round 1
   had no hard fail, restore every frame from `round1/`, re-render, and ship round 1's deck with
   round 1's `score.json` as the shipped score. Say so in the email and the run record. A hard
   fail in either round is still repaired before the deck ships, as past any cap.

What round 3 used to buy now comes from the first draft: the panel's four standing charges (a count
or plate read as a tray or chart, a kit person read as a mannequin, a boxy model, a flat wedge) are
in the slide artist's, slide critic's and art director's own briefs, so they are caught at the frame
before three judges are paid to name them.

**THREE ROUNDS, NOT FIVE (owner, 2026-10-02: give this deck the sibling's updates).** That was the
cap until 2026-12-17. The sibling
scores at most twice and then runs one craft cycle. Measured on this deck's own score files from
September 27th to October 2nd, round 5 added 0.003 to the total on average and round 4 added
0.134, and the rubric's header carries the table. That is the price, stated so it stays a choice,
and the CRAFT PLAN, the flow critic's craft pass and the CRAFT FLOOR below are what buy it back
upstream of the panel. **Every repair round leads with `artwork_weakest_frames`**: `panel.py`
merges the three judges' lists into `score.json` and appends the frames to the work order, most
named first, and each gets one concrete change.

`config/carousel/scoring_rubric.yaml` sets `max_rounds`. **Past that cap, a round may repair a
HARD FAIL and nothing else.** Not a craft note, not a one-sentence fix, not a judge's taste. A
hard fail is a claim about a promise this product made in public and it stops the deck at any
round, cap or no cap. Everything else past the cap goes into the run record as work for the next
run and the deck ships at whatever the median is, stated honestly in the email, with the run
record saying it shipped under the bar and by how much.

Maintainer's instruction, 2026-08-27, and the whole reason this section exists:

> After 5 rounds of editing, transition to only fixing the hard fails. We need to spend a session
> improving the agents who are creating the carousel so they can do a better job impressing the
> judges. We don't want them to rely on the judges for design. The judges should just be for
> tweaks, instead of using the editing gloop as a crutch. In 5 rounds they should be able to get
> passing scores, and if not they need to get better.

**Every round after the first is evidence that something upstream of the panel was skipped.** The
2026-08-27 run took six rounds and eighteen judge reports on one deck, and its own post mortem is
the argument: the panel found two things nothing else could have (a filter that had never executed
because its id collided with the element carrying it, and a declared focal the machine had already
measured at near chance), and it also spent fifteen reports on things a careful builder pass would
have found for nothing. Frames shipped without their own declared technique. A membership test
narrated four different wrong ways. A label butted into its own recess.

**So the cheapest round is the one you do not need.** Before spawning, read each frame's own
acceptance list against the render you actually made, and read every universal in the copy against
the code that computed it. That pass costs one agent's worth of tokens. A scoring round costs
three, plus a repair pass, plus a re-render, plus the next round.

**A DEFECT NAMED TWICE IS A COMPOSITION PROBLEM, NEVER A RENDER PROBLEM (owner, 2026-09-26: "fix
the artwork so it stops wasting rounds").** Measured on the score cards of the rendered decks of
September 24th and 26th, most of the art defects still named in round five had been named in round
one. The horizon band was named in all five rounds on the 26th, the cab built from primitives in all
five, and the top-down lawn in all five on the 24th. On both days no judge's artwork score moved
more than half a point from round one to round five, and the 26th's total moved 0.25. Rounds two to
five re-rendered objects the run could not fix. So when the panel names the same art defect in two
rounds running and your repair did not move it, the next round does not re-render that object. **It
recomposes the frame so the defect is not in it:**

- crop the object out of frame, or crop to one part of it you can build well
- move the camera
- replace the object with a kit model (`K.make`)
- build it in the chassis at the detail the kit uses

Say which one in the run record. When the judges name the same thing on frames built different
ways, the defect is the engine's. Write it in the run record with the frames and the rounds, and
recompose around it this run. Phase 17 carries it into `knowledge/carousel/UPGRADE_BACKLOG.md` in
the `upgrade` commit, because that file is `upgrade` lane and the daily lane can't write it.
`knowledge/carousel/ILLUSTRATION_SYSTEM.md` "What still fails" names the ones already met. Read it
before the first render, because a defect it names is a round spent twice.

**Before every round, the first and every one after a repair, run `qa.py`, `print_ban.py`,
`value_register.py` and `panel_ready.py` again, and spawn nothing while any of them is red.**

```
python3 .claude/skills/carousel-engine/qa.py --render-dir out/<date>/render
python3 scripts/carousel/print_ban.py --date <date>
python3 scripts/carousel/value_register.py --render-dir out/<date>/render --date <date>
python3 scripts/carousel/panel_ready.py --date <date>
```

A repair re-renders frames, and Phase 14b ran before any of them. A frame a repair turned toward
the ground, or into a plate over a sentence, reaches three judges unless this runs first. `qa.py`
comes first because the repair's `render.py --only` rewrote the frames and not the QA file, and
`panel_ready` refuses a QA file older than the newest render (Codex, PR 369). `print_ban` runs
because a repair can take a frame out of the world altogether, its `TXT.sky` or `TXT.interior`
removed or moved after the kept snapshot, and `panel_ready` asks for a verdict only from a frame that
still stands somewhere. `print_ban` asks every rendered frame to stand somewhere. All three take
seconds, and a red one saves three model calls.

Spawn **3** `carousel-scorer` agents IN PARALLEL, one per lens, and combine them with a script.
Never one. Never sequentially, because a judge that can see another judge's answer is not a
second reading.

```
lens: integrity   every claim, every numeral, every absence, every noun. Try to REFUTE the deck
lens: craft       the art as a designer sees it. Value structure, focal, detail budget, per frame
lens: reader      a Texan seeing this in the feed once. What do they learn, what can they do
```

Each writes its report card to `out/<date>/score-<lens>.json`, named as `out_file` in its spawn prompt,
and hands back one line with its score (11b). Never save a report card from a hand-back. Then:

```
python3 scripts/carousel/panel.py --date <date> \
    --judges out/<date>/score-integrity.json out/<date>/score-craft.json out/<date>/score-reader.json \
    --out out/<date>/score.json
```

**WHY THREE, AND IT IS THE MOST EXPENSIVE LESSON THIS PROJECT HAS LEARNED.** On 2026-08-19 a
single scorer graded one deck seven times:

    single scorer, 7 rounds    6.51 6.87 6.93 6.82 6.56 6.62 6.71   ZERO hard fails found
    panel of three, 5 rounds   6.53 7.14 7.01 7.44 8.03            FOUR hard fails found

Two of those four were fabrications that had already survived every gate in the suite and a full
pixel review. One grader cleared them seven times. On three separate rounds all three judges
independently named the SAME defect, and twice that defect had been introduced by the previous
round's own fix. A single scorer has no way to tell a real finding from its own taste, because
there is nothing to compare against.

**THE PANEL'S ARITHMETIC IS NOT YOURS TO DO.** `panel.py` takes the median of each CRITERION and
weights it by the rubric, which is not the same as a median of the totals: on the round that
shipped, the judges totalled 8.09, 8.17 and 7.70, whose median is 8.09, and the per-criterion
medians weight out to 8.034. Do not compute this in your head or in the run record. Read
`score.json`.

**ANY ONE JUDGE'S HARD FAIL STOPS THE DECK**, whatever the median is and whatever the other two
said. Two judges failing to notice something is not evidence it did not happen.

**A NUMBER OVER THE BAR IS NOT DONE.** Twice on 2026-08-19 the deck cleared 7.0 and did not
ship, at 7.14 and at 7.44, because all three judges named a defect the previous round's own fix
had created. `run_complete.py` enforces the ladder. Only the panel can tell you the deck is
finished.

### THE CRAFT FLOOR (2026-10-03, the sibling product's)

**A total over its rung no longer finishes the run while the panel's `artwork_craft` median is
under 8.5 and rounds remain.** `panel.py` then writes `ship: false`, `craft_floor: open` and a work
order naming the frames in `artwork_weakest_frames`. Run ONE craft cycle: repair those frames, one
concrete change each, by one fresh slide artist per frame spawned together and ONE slide critic for
all of them on a bespoke run (BESPOKE.md step 4), re-render them, run `qa.py`, `print_ban.py`, `value_register.py` and
`panel_ready.py`, and re-score with three fresh judges. That re-score is a round. `panel.py` closes the cycle on it and
writes `craft_cycle` from its own two medians, so no number in it is typed, and the deck then
ships on the ladder. `run_complete.py` refuses a run whose floor is open or whose record doesn't
hold. One cycle, never more, and at the round cap it stands down and the deck ships as it is. If
the cycle lowers the art median, `score.json` says so in `craft_note`, the repaired frames ship
because the score was measured on them, and the run record names it. The sibling's art moved
+0.25 a cycle across its eight cycles from September 26th: a real lever and a small one.

**Tell every judge to return `artwork_weakest_frames`** whenever it scores `artwork_craft` under
9, by slide number, most damaging first, one concrete change each. Their definition already
requires it. The work order is built from those words, so a vague entry wastes the round.

If `score.json` carries a `note` about spread, the judges disagree by more than 0.75 and the
deck is not understood yet. Read the outlier's reasoning before you touch a frame. If it carries
`contested`, those are the criteria the judges split on, and they are the most useful lines in
the file.

Record it whatever it says.

Before you write a word of the run record, and **again after every render round**:

```
python3 scripts/carousel/gate_status.py --date <date> --sync runs/carousel/<date>/RUN_RECORD.md
```

**Never hand-write the gate rows.** In the sibling product a hand-written reconciliation claimed
zero QA warnings while the artifact on disk said five, and the scorer caught it. The run after that
pasted a correct block once, ran four more render rounds under it, and shipped a record
contradicting its own artifacts on four rows. Printing "do not hand-write this" did not stop
either, which is why this writes the block for you.

`--sync` is idempotent, so running it again after every round costs nothing. **A rule with a cost
is a rule that gets skipped at the exact moment it matters.**

It reads the artifacts and parses them. It never measures a file's size to decide whether it is
valid, because a 196 byte report is valid and a 4 MB truncated PNG is not. A row whose artifact
predates the newest rendered slide reads STALE rather than PASS, which is the row a re-render
creates and nothing else in the run would notice.

