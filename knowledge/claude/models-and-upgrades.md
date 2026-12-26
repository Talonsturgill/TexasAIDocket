Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

## The routines' model, and what it changed here (2026-09-23)

Both routine triggers were moved to a new model on 2026-09-23. Four things follow from it, each
taken from Anthropic's published guidance for that model and from the Claude Code CLI itself
rather than from memory.

- **Every run and every subagent is on `claude-opus-5-5` at `medium` (owner, 2026-12-09).** His
  words: *"Everything should run on Opus 5.5 medium by default."* and *"Don't ever run anything on
  Fable unless I explicitly say so."* `.claude/settings.json` carries `model: claude-opus-5-5` and
  `effortLevel: medium`, and every file in `.claude/agents/` names the same pair, so no agent
  inherits a different model or level. Never Fable, Sonnet or Haiku, and never a higher level,
  unless the owner names it. "The best possible model" in any rule here means this pair. The
  routine records `$CLAUDE_EFFORT` in `run_state.json` at wake, so every run says whether the
  setting took.
- **It can end a turn on a progress report.** Anthropic's guide says that on long unattended
  tasks some of the model's progress updates end the turn, and in a scheduled run that ends the
  run. `prompts/daily_routine.md` says how a turn ends, under the heading directly after ROLE,
  in wording adapted from the guide rather than invented.
- **It follows named design instructions and not general ones.** "Avoid a generic look" swaps one
  default style for another. The defaults it falls back on are named for this brand in
  `knowledge/carousel/ILLUSTRATION_SYSTEM.md` under "What still fails", and the retro extends the
  list from what a deck actually reached for.
- **It reads charts and screenshots much more precisely.** The pixel critics get that for free.
  It is no reason to drop the thumb transcription, which checks what a reader receives rather
  than what the model can see.

## Which model a subagent runs, measured rather than assumed (2026-09-27)

**Every subagent runs on the session's model, and a cheaper tier was measured and refused.** The
owner asked to cut cost without cutting quality. The two highest volume agents were run on the
smaller tier, at half the per token price, against the session's model, on identical inputs, and
the grading was written down before any result came back. The full account is in the pull
request that added this section.

- `carousel-pixel-critic`, on carousel no. 35. Both tiers caught every planted defect: a typo, two
  wrong figures, a dek near black on black, a wrong counter and an em dash. On the shipped frames
  the round 5 judges' own named defects were found 12 times in 14 by the session's model and 4 in
  14 by the smaller tier. The smaller tier also called the deck's claim id source line debug text
  in three of six reports.
- `carousel-scout`, on two beats. The session's model returned 13 findings, 12 quoted verbatim on
  pages fetched again afterwards and 8 labelled primary. The smaller tier returned 3, all
  journalism.

The smaller tier cost about a third as much per critic and a quarter as much per scout, and it
was still the wrong trade. **Never pin a tier on a cost argument.** A change of tier needs the
same measurement on this repo's own frames or beats, recorded here.

**SUPERSEDED BY THE OWNER, 2026-10-02.** The owner looked at the sibling product's run that day and
asked for its updates here: *"It ran faster, better artwork, and the cost was better. So we got to
resolve all of those things and improve all of those aspects on the Texas one. in the same way
that we did on the Alaska one."* The sibling has run `scout` and `pixel-critic` on `model: sonnet`
since September 25th, so `carousel-scout` and `carousel-pixel-critic` now carry the same pin. The
measurement above stands and is why the rest of the change exists: the smaller tier caught every
planted mechanical defect and missed most art defects, so the art judgement moved to the flow
critic's craft pass, the storyboard's CRAFT PLAN and the CRAFT FLOOR, all on the session's model
(`prompts/daily_routine.md` Phases 9, 12 and 15). The scout risk is fewer and weaker findings, not
wrong ones, because the fact-checker re-fetches every claim on the session's model. **To reverse
either pin, delete its one `model:` line.** Every other agent still inherits the session's model.

**SUPERSEDED AGAIN BY THE OWNER, 2026-12-09.** *"Everything should run on Opus 5.5 medium by
default."* The `sonnet` pins on `carousel-scout` and `carousel-pixel-critic` are gone, and every
agent now names `model: claude-opus-5-5` and `effort: medium` in its own frontmatter.

**The auto-compact window stays on `auto`.** Cache reads were 49 percent of the 2026-09-27 run's
$184.52, so a smaller window looks like a saving. Claude Code's own text calls `auto` "strongly
recommended for the best cost and performance" and warns that overriding it "may result in high
token usage".

## The machine is upgraded weekly, from the week's output (owner, 2026-10-02)

*"Only fix like the things that were broken during the run"*, and once a week spend time
*"addressing the things that really need to be fixed based on the recurring themes that it saw
during the week ... based on actual output."* So a run fixes what broke in it and queues every
other machine change in `knowledge/carousel/MACHINE_QUEUE.md`, and `scripts/carousel/machine_due.py`
decides when the weekly pass runs: seven days after the last, or the next day when a queued defect
has bitten two more runs. The pass reads `scripts/carousel/week_digest.py`'s count of the week's
scores and recurring themes, by runs and by rounds, and works them in `prompts/machine_weekly.md`,
inside that day's run and before its merge. Before this, each run's upgrade engineer saw one run;
the first week counted showed `artwork_craft` lowest on six decks of seven and four art defects
named on six decks of seven.

## The owner's Fable run (2026-12-24)

The owner, December 24th, 2026: "I had previously put a lock on it to make sure that it didn't run Fable because it had burned me one time on the token usage. But I have some extra tokens since it's the holidays and it's double usage ... I want the automation to do an extra run on Fable so that I can see what kind of output we get when tokens aren't an issue ... You have my permission to do so."

He had tried to lift the locks from inside a routine session and it refused, correctly: no run may change a model setting. The locks were opened for him from a maintainer session, as narrowly as they could be.

- `config/model_override.json` is the grant: the model, its alias, and `expires`, the last day it is in force (America/Chicago). Only the owner adds or extends it. After that day it does nothing and nothing needs cleaning up for the locks to hold.
- `.claude/settings.json` `availableModels` also lists Fable 5.2. Claude Code puts a session started on a model outside that list back on the default at startup (code.claude.com/docs/en/model-config), so without this no session could be on Fable at all. The nightly tasks are not started on Fable and `model` still says Opus 5.5, so they are unchanged.
- `scripts/shared/model_guard.py` lets an Agent call name the granted alias only while the grant is in force and the run armed it with `python3 scripts/shared/model_pin.py --owner-run`, which writes `out/model_override/armed.json`. `out/` is never committed and a cloud run is a fresh clone, so one run's arming never reaches another. The per-call model outranks the agent file's pin (code.claude.com/docs/en/sub-agents, "Choose a model"), which is how the agents get onto Fable with no agent file edited.
- Effort did not move. The grant names medium and the guard still denies any other level.
- `scripts/shared/model_pin.py` accepts the allowlist with the granted model after Opus 5.5 while the grant file exists, and nothing else looser. It stays green after the grant ends on purpose: a check that turned red on a date would stop every nightly merge.

- The extra edition takes an open date. The owner: "I want a true second edition" and "You could also just put it in the open slots, because I didn't run the automation for a few days." The pipeline keys one edition to one date, so the grant's `run_date` names an open slot (December 22nd; nothing ran from the 18th to the 22nd) and `--owner-run` prints it. The slot is identity only: story choice, freshness and every figure that depends on today use the real date. Once that slot has a shipped run record the command refuses, so the grant makes one edition.

Not established: that a scheduled task set to Fable starts its session on Fable in the cloud runner. The docs say a startup model outranks the settings `model`. The run's own record of its model at wake is what proves it.

## The scheduled task's model, and what the motion plates cost (2026-12-26)

The owner asked why this automation was slow, burned tokens and was dropped to a lesser model "instead of running normally like all my others".

- **The model.** All four nightly tasks were set to Opus 5.6 on December 25th. This repo's `availableModels` listed only Opus 5.5 and Fable 5.2, and Claude Code replaces a startup model that is not listed (code.claude.com/docs/en/model-config). Reproduced on 2.1.358 with these settings: asked for Opus 5.6, the session started on Opus 5.5. The Alaska repos have no list and started on 5.6. The list now carries 5.6. Not established: the owner saw Sonnet, and the reproduction landed on Opus 5.5, so the step from there to Sonnet was never observed here.
- **The time.** Since December 17th each slide artist rendered a full motion plate every round, nine at once. A frame took 7 to 9 seconds alone on two cores with no GPU, so one slide is about 38 minutes and nine are nearly six hours. From wake to package took 124 to 248 minutes on the 10 decks of December 2nd to 15th, and 286 to 578 on the 4 from December 17th. Artists now run `--probe`, `wait_guard.py` refuses them the full render, deck plates take a lock, and GL is drawn at the plate's size.
