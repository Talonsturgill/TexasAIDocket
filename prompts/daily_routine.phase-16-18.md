## PHASE 16 — ASSEMBLE AND OPEN THE PULL REQUEST (no merge yet)

At this phase entry, stamp `python3 scripts/carousel/studio_clock.py --date <date> --checkpoint panel_done`.


Authoritative policy is in `CLAUDE.md` and it wins over any instruction to keep work on a branch
or open a draft.

**The record, visual deck and authored web article ship in the same commit range.**
The site is never built from a record that is half a run old. A carousel without its
standalone article is incomplete, even when the visual release gate passes.

1. Copy artifacts to `runs/carousel/<date>/`, archiving `prompts/NEXT_RUN.md` if it existed.
   Include the final `storyboard.md` and `render_report.json` before encoding. New runs are
   refused before any image write when either layout-verification input is absent.
2. Shrink the shipped images. The review loop needed lossless 2x PNGs, and a reader on a phone off
   a county road needs the page to arrive:

   ```
   python3 scripts/carousel/ship_images.py --run <date>
   ```

   Then bind the delivered images to the accepted three-frame review. This compares the shipped
   encodes to the reviewed PNGs using the same shipping quality floor and records their hashes.
   It refuses a different image or a source edited after review. Keep the working PNGs in `out/`;
   the committed receipt does not need duplicate lossless images.

   ```bash
   python3 scripts/carousel/art_preflight.py --date <date> --archive runs/carousel/<date>
   ```

   It measures what it produced rather than repeating a figure, and refuses any encode under the
   visually lossless floor. Slide 1 also ships as `og.jpg`, because LinkedIn and Slack still handle
   a WebP `og:image` inconsistently and the unfurl is rendered by somebody else's code.

   **Never pass `--all`.** That reaches back into runs that have already shipped, which `CLAUDE.md`
   puts on the short list of things that stop and ask.

   **THIS COMMAND'S EXIT CODE IS A STOP, NOT A NOTE.** On 2026-08-16 it exited 1 saying two
   slides encoded under the quality floor, the run read the message and shipped anyway, and the
   live article page carried two broken images and silently dropped two more slides. The owner
   found it, which is the one way a defect must never be found. If this exits non-zero, the deck
   is not ready to ship and the run's job is to make it exit zero.

   **Then measure what shipped, and again after any frame is re-rendered and re-shipped:**

   ```
   python3 scripts/carousel/measure_shipped.py --run <date>
   ```

   It writes `runs/carousel/<date>/measurements.json` from the shipped frames. `shipped_check
   --self-test` requires every gate to reach the newest deck, so a deck without that file turns
   CI red after it is finished. The 2026-09-26 and 2026-09-27 runs each lost a push and a CI
   cycle to it after the round cap. **Never write a `measure.py` of your own into the run
   folder.** Every run from 2026-09-20 to 2026-09-27 did, each a copy of the one before.
   CI recomputes the newest deck's file and compares it byte for byte. The same check runs here,
   writes nothing, and fails when a frame changed after the file was written. Run it before the
   push if any frame moved, and re-measure rather than editing the file:

   ```
   python3 scripts/carousel/measure_shipped.py --check
   ```

   **Then run CI's own deck verdict here, before the pull request opens** (owner, December 24th,
   2026). CI's `decks` job runs exactly this. On December 23rd the run found four of its red lines
   (dossiers, FIG lines, a typed figure and the preflight) one CI cycle at a time, after midnight:

   ```
   python3 scripts/carousel/shipped_check.py --run <date>
   ```

   A fatal finding is repaired now while the spawn budget still has room. When a finding can't be
   repaired (a frame at the round cap under the critic bar), say so in the first notification, at
   once, with the exact gate line, so an owner decision arrives before the merge window rather
   than after it.
3. Update `ledger/carousel/{topics,artwork,captions}.json`.
   **Write the web edition at `ledger/articles/<date>.json` before rebuilding.** Read
   `ledger/articles/README.md` for the contract and the latest shipped edition for an example.
   Use the final archived `claims.json`, not an earlier director draft. Write a specific dek,
   a clear narrative lead, connected sections, the material limitations or unanswered question,
   and related Docket links. Every factual paragraph must name its supporting claim ids. Link
   key assertions directly through those ids. Numeric values come from the documented source
   tokens. Preserve the distinction between a proposal, an approval, a company claim and a
   measured outcome. No slide transcript, first-comment instructions, filler, invented author,
   invented reporting or fabricated update timestamp. The approved visual deck remains the
   visual edition beside the story; the template supplies attribution, publication date,
   source links, complete expandable verification and the correction route.

   Read the finished article as a reader who has not seen the slides. It must explain what
   happened, why the distinction matters and what the evidence cannot establish. Keep it as
   short as the story supports. Do not imply that a missing document proves no action occurred.
   Reconcile the prose after any final claim change. Do not rewrite a shipped carousel archive.

   ```
   python3 tests/test_article_edition.py
   python3 scripts/site/article_check.py --date <date>
   ```

   A missing or unbound edition stops the build. After the rebuild, run
   `SITE=docs node tests/article_edition.mjs` and inspect the new article at desktop and phone
   widths. The gate covers every archived edition plus gallery, source and correction behavior.
4. **BRING `main` IN BEFORE YOU REBUILD, so the rebuild happens on top of it:**

   ```
   git fetch origin main && git merge origin/main
   python3 scripts/site/site_build.py --out docs --today <date>
   ```

   **THIS ORDER IS THE WHOLE POINT AND IT COST TWO DAYS OF SHIPPING.** `docs/` is generated
   wholesale, about a thousand files, and this run is not the only writer. As of September 17th,
   2026: **three cron workflows run `site_build` and commit `docs/` to `main`, four scheduled
   runs a day between them.** `gridwatch.yml` twice, `datacenters.yml` and `generators.yml` once
   each. `news.yml` runs four times daily but publishes only its independent `news-data` branch,
   and no longer writes `main` or generated site output. So a branch cut at wake and rebuilt
   against that snapshot collides with `main` on generated files **within hours, every day, with
   nobody doing anything wrong.** `CLAUDE.md` carries the same count and is where it is
   corrected first.

   A conflicted pull request is not a pull request with a problem you can see. **GitHub cannot
   build a merge ref for one, so `guards.yml` does not run at all** — not red, ABSENT — and the
   pull request shows an empty check list. On September 12th and 13th both runs read that
   emptiness as something stopping CI, one of them wrote a confident account blaming its own
   credentials, and neither merged until the owner said the word "dirty".

   Merging first costs one fetch and no extra build, because the rebuild you were going to do
   anyway resolves every generated conflict as it goes. **Resolve `docs/` by REBUILDING, never by
   hand.** `docs/videos/videos.json` is the exception inside that tree: it is the append-only
   Dispatch feed, not Docket-generated output, and must be preserved and reconciled on its own
   terms. An authored conflict, a ledger or a script, is likewise read and merged on its own
   terms.
5. Verify, and read the **exit codes**, never the last line of a report:
   - `python3 scripts/site/docket_build.py --validate`
   - `python3 scripts/site/site_fresh_check.py`
   - `python3 scripts/site/house_style_check.py`
   - `python3 scripts/site/schema_check.py`
   - `python3 scripts/shared/port_audit.py`
   - `python3 scripts/shared/ownership_check.py --actor daily --staged`
   - `python3 scripts/site/media_check.py`
   - `python3 scripts/site/seo_check.py`
   - `python3 scripts/site/schema_contract.py`

   **`seo_check` is on this list because the defects it catches are invisible.** A sitemap
   stamping the build date on every url, an article with no article schema, a description too
   short to sell the page. None of those look wrong on the page and none is caught by anything
   else here, and all three shipped while every other gate was green.

   **`schema_check` is on this list and not only in Phase 7**, because Phase 7 never blocks a
   run and this step does. Almost every page carries a `CollectionPage` naming its own children
   and a `BreadcrumbList` since 2026-08-18, so the structured data is no longer one boilerplate
   node that could not really be wrong. It is now the largest machine readable surface the site
   has, it is what an answer engine reads instead of the page, and a broken `@id` reference or
   an item list pointing at a page this build did not write is invisible to every other gate
   here.
6. **OPEN THE PAGES YOU JUST PUBLISHED AND LOOK AT THEM.** Not the builders, the output. The
   front page and `docs/articles/<date>/index.html`. Every slide present, the slide count right,
   the story readable as text with the images off. `media_check` is the machine half of this and
   it was written after a run shipped a page with two broken images past a fully green suite. A
   gate that reads the builder's intent cannot see what the product actually says.
7. Stamp `studio_clock.py --date <date> --checkpoint package_done`, then archive
   `studio_clock.json` and `art_plan.json` beside the deck. Run `studio_clock.py --date <date>
   --report` for the measured timing block in the run record. New runs retain these inputs.

7a. Commit, push with `scripts/shared/push.sh claude/daily-<date>`, and open a **ready (not
   draft)** pull request. **Do not merge here.**

   **EVERY PUSH IN THIS RUN GOES THROUGH `push.sh`, never a bare `git push`.** A push that lands
   can still exit non-zero here with `remote rejected ... cannot lock ref`, and `push.sh` answers
   the only question that matters, whether the remote ref now equals the commit pushed. Exit 0
   landed. Non-zero did NOT land and is real. `CLAUDE.md` says why the root cause is still open.

   **Then ask, by exit code, whether the pull request you just opened can even be checked:**

   ```
   python3 scripts/shared/merge_ready.py --fetch
   ```

   Exit 1 means the branch no longer merges, which means no CI run will start on it, which means
   waiting for one is waiting for nothing. A cron push landing between step 4 and this one is
   enough to do it, so this is asked AFTER the push rather than assumed from step 4. The cure is
   step 4 again: merge `main`, rebuild, push with `push.sh`.

   This check does not run in CI and cannot. A branch it would fail on never reaches the runner.

   **THE MERGE MOVED TO PHASE 18 AND THIS IS WHY.** It used to happen at this step, and then
   Phase 17's retro wrote to `ledger/carousel/upgrades.json` and Phase 17's upgrade lane edited
   `scripts/carousel/`, both AFTER the branch had already merged. Every run therefore produced a
   second commit range that either needed a second merge or silently never landed, and an
   unmerged upgrade is worse than no upgrade, because the next run checks out `main`, does not
   get the fix, and the ledger says the machine improved when it did not. **One run, one branch,
   one merge, and the merge is the last thing that touches git.**

   Maintainer's instruction, 2026-08-27: *"the whole automation should finish and then merged, a
   retro should find out what's wrong, then upgrades should happen, then a merge, then just the
   Gmail draft."*

**A failed run commits its evidence to its branch and does NOT merge.**

## PHASE 17 — RETRO + UPGRADE (still on the branch, still before the merge)

Two parts, and the second one changes lane. **Both commit to the run branch and push to the open
pull request** with `scripts/shared/push.sh`, so that everything this run learned is inside
the one commit range Phase 18 merges. Nothing in this phase is allowed to land after the merge.

**DID THIS RUN STOP AND WAIT FOR A HUMAN. Ask, do not assume:**

```
python3 scripts/shared/prompt_audit.py
```

Exit 1 means a call put a dialog in front of somebody who was not there, and the report names the
call and the command that asked, with the arguments withheld. **Put that in the run record**,
because an unattended run that stalls for hours looks from the inside exactly like an unattended
run that did not.

The report ends with the no-stall hook's section: whether it was armed, every call it refused and
any dialog it couldn't answer. A refusal cost no time and still goes in the run record, because it
names a call the run should stop making. `NOT ARMED IN AN UNATTENDED RUN` means nothing guarded
this run, and it goes at the top of the run record.

**THIS READING IS INTERIM AND THE RUN RECORD MUST SAY SO.** Everything after this line can still
prompt, and most of what a run does that a human would want to know about is after this line. The
upgrade worker runs, files are committed and pushed, the pull request is checked and merged, and
the Gmail connector is called. **Phase 19 takes the reading that counts**, immediately before the
email is built, and that is the one a reader acts on. A run record claiming nothing prompted on
the strength of THIS reading is making the 2026-08-30 mistake one phase earlier.

CLAUDE.md said for eleven days that a session cannot see that it prompted. That was true of the
tool RESULT and never true of the process, and the sentence blocked six fixes: each was verified
honestly by the run that shipped it, and each was wrong, because none of them measured this. The
number is `permissionDecisionMs` in the debug log, it is 4 to 43 ms for an auto-approval, and it
was 21585 ms for the one call that stopped the 2026-09-02 run.

Exit 0 with a note about no debug log means the run is UNMEASURED rather than clean. Say that,
rather than reporting a clean run.

**The run record.** Append what the worklist held, what was deferred and why, what was admitted and
what was held, the instrument check's finding, whether anything prompted, and anything a source did
that the registry does not describe. **If a source behaved differently than `SOURCES_REGISTRY.md` says, append the finding to
`knowledge/shared/SOURCES_FIELD_LOG.md` in the same commit.** A registry that drifts from reality
is worse than none, because the next run trusts it.

**Append to the field log, never to the registry, and this is not a formality.** The registry is
`human` owned and stays that way because it carries the crawl boundary, the hosts this project has
decided not to fetch. A run able to edit its own boundary does not have one: it could delete a
disallow and the next fetch would be compliant with a file it had just rewritten. The field log is
yours and is append-only, so you can record anything you saw and remove nothing. A maintainer folds
what is durable up into the registry.

Until 2026-08-16 this instruction named the registry, the map refused the write, and that run's
four source findings survived only because it wrote them longhand into its run record and a
maintainer pasted them across by hand. A finding that survives on somebody remembering to copy it
is a finding the machine loses.

**A disallow you would like to be different is not a field observation.** Never route around one
and never argue with one in the log.

**The craft.** Record what this run learned about making decks, zero to three lessons:

```
python3 scripts/carousel/instincts.py --add --id <kebab-slug> \
    --instinct "<one imperative sentence to the next run>" --evidence "<what taught it>"
python3 scripts/carousel/instincts.py --confirm <id>       # an existing instinct held
python3 scripts/carousel/instincts.py --contradict <id>    # an existing instinct failed
python3 scripts/carousel/instincts.py --prune
```

**You may not write a confidence number and the ledger refuses one.** Record what happened. The
arithmetic decides what the lesson is worth, and it starts every new instinct at 0.50, which is
the honest score for something nothing has tested.

That refusal is not ceremony. The sibling's ledger carries 101 entries, 47 of them at 0.90
confidence, and only 25 have ever been confirmed once. Those numbers were typed by the same model
that had just decided the lesson was worth writing, and they are what chooses which lessons reach
the next run's directors room. **Go back and confirm or contradict the instincts you were handed
in Phase 9**, because an instinct nobody ever revisits is one that will sit in the prompt forever
on the strength of the day it was written.

**THE MACHINE IS UPGRADED ONCE A WEEK, FROM THE WEEK'S OUTPUT (owner, 2026-10-02).** In their
words, the daily automation should "only fix like the things that were broken during the run", and
once a week a run should spend time "addressing the things that really need to be fixed based on
the recurring themes that it saw during the week ... based on actual output". Until that day this
phase spawned the upgrade engineer on every run to make up to three changes from what that ONE run
saw, and one run is one sample. The week said otherwise: from September 26th to October 2nd
`artwork_craft` was the lowest criterion on six decks of seven, and four art defects were named on
six decks of seven, most of them in every round, which no single run's upgrade had reached.

**EVERY RUN: fix what broke, queue the rest.** What broke in this run was fixed in the run, by the
FAILURE PROTOCOL. Every other change to the machine this run found is QUEUED in
`knowledge/carousel/MACHINE_QUEUE.md`, in its one-line format, with the evidence: the last round's
top ranked artwork defect from the craft card, every engine defect the round rule wrote into the
run record with its frames and rounds, every workaround this run made because the machine lacked
something, and every gate that fired wrongly. **A defect already open is never added twice.** Raise
its `repeat` count in place and add this run's date to its evidence, because the count is what
makes a repeat offender jump the week.

**THEN ASK WHETHER THE WEEKLY PASS IS DUE:**

```
python3 scripts/carousel/machine_due.py --date <date>
```

Exit 1: no pass today. The email says how many items are queued and that the pass is weekly, and
the phase moves on. Exit 0: the pass is due, and it does NOT run in this nightly run (owner,
December 11th, 2026: the nightly run lists what is broken and a separate session fixes it, because
every step at the end of a long run re-sends that run's whole context). The **Texas Machine Fix**
routine (`prompts/machine_fix_routine.md`, 9 AM Central) runs the pass the next morning in its own
session, on its own branch and pull request. The email says the pass is due and runs at 9 AM.

```
python3 scripts/carousel/week_digest.py --date <date> --out out/<date>/week_digest.md
```

**The weekly pass (run by `prompts/machine_fix_routine.md`, never by the nightly run).** Spawn 1 `carousel-upgrade-engineer` with `prompts/machine_weekly.md` as its
brief, the digest's path and this paragraph. **The artwork comes first (owner, 2026-09-26):** when
the week's top artwork theme is fixed by a model, the pass lifts the chassis's model into
`assets/js/kit/<family>.js` AT THE JUDGES' NAMED FIX, proves it with `examples/kit/build.py`
rendered through the carousel engine, reads the proof at full size and runs `examples/kit/sizes.py`.
Four repair rounds on no. 34 moved artwork 5.5 to 6.0 because every judge ranked the same kit gap
first in round 1 and in round 5. The engine (`assets/js/txthree.js`) and the registry
(`assets/js/txkit.js`) stay `human`, so a theme that needs either is a backlog proposal with its
counts, at the top of the email under its own heading. At most five changes, each logged to
`ledger/carousel/upgrades.json`, and `config/carousel/machine_pass.json` records the pass. **Rerun
every `verify` command the engineer returns and revert any change that fails it.** The pass's
email lines go in the email under the machine's heading. **Commit the queue, and on a pass day
every change, with the narrower lane declared on the commit itself:**

```
TXDOCKET_ACTOR=upgrade git commit -m "..."
```

Git exports the variable to both hooks, so the pre-commit check judges those files against
`upgrade` and the commit-msg hook writes `Actor: upgrade` for CI to read. There is nothing to set
beforehand and nothing to restore afterwards: the next commit without the variable is `daily`
again, from the branch. **That is the whole mechanism now, and it costs no extra tool call**,
which is exactly why it replaced a pair of file writes that stopped six unattended runs.

That stamp swap is not ceremony. Before the merge, this phase could not reach the public record
because the carousel actor simply did not own it. Now that one actor runs both surfaces, the only
thing standing between a self-editing phase and `ledger/docket.json` is a narrower lane, so it gets
one. **An upgrade needing a file outside that lane is written down as a proposal and stopped.**

**ON THE WEEKLY DAY, THE GROWTH PASS RUNS HERE TOO** (owner, December 5th, 2026), after the
machine pass decision and before the commit, exactly as the "Weekly growth pass" section after the
weekly roundup says. It is skipped on every other night.

**THE ARSENAL IS REBUILT WHENEVER THE MACHINE CHANGED, AND THE CHEAP WAY TO KNOW IS TO REBUILD
IT.** Run it on every run, in this phase, after the upgrade work and before its commit:

```
python3 scripts/carousel/arsenal.py
python3 scripts/carousel/arsenal.py --check
```

It reads the engine, the kit, the libraries, every gate and tool, the agents, the doctrine and
the routine, and it takes a few seconds. When nothing changed it writes the same bytes and there is
nothing to commit. When anything changed, a gate added, a doctrine file written, or engine and kit
work brought in from `main` by Phase 16, `knowledge/carousel/ARSENAL.md` moves and goes into the
`upgrade` commit. **It is generated and never hand-edited.** A stale arsenal is how the next run
fails to find the thing this one built. A model the chassis had to build because the kit lacked
it is QUEUED, and the weekly pass lifts it into `assets/js/kit/<family>.js` at the judges' named fix
when the week shows it recurring. Every engine defect the round rule wrote into the run record, with
its frames and its rounds, is queued too, and the weekly pass writes it up in
`knowledge/carousel/UPGRADE_BACKLOG.md` with the week's counts, because the engine stays `human` and
only a maintainer can make that fix.

**A `claude/daily-` branch may carry `upgrade` commits and this is now stated in the map, not
worked around.** Until 2026-08-16 CI pinned one actor per branch and checked the whole branch
diff, so this phase produced a branch CI refused, and the first run to hit it had to move two
commits onto a separate pull request. `branch_also_allows` in `ownership.yaml` names `upgrade` as
a lane this branch may stamp. Nothing else is added, and `human` can never be.

**Never loosen a gate to make a run pass.**

## PHASE 18 — MERGE (the one merge, and the last thing that touches git)

Everything this run learned is now in one commit range on one branch, behind one open pull
request. This phase lands it and nothing after it writes to the repository.

1. **Name the check runs on the head SHA you are merging and read `success` on each.** Not the
   branch, not an earlier head, not a summary. `CLAUDE.md` carries the full rule and it is the
   product of two separate incidents, so read it there rather than trusting a memory of it.

   **Read them through the GitHub MCP tools, not by guessing at a CLI.** `pull_request_read`
   with method `get` gives the pull request's head SHA and its mergeable state, and method
   `get_check_runs` gives the check runs for that head commit, each with its name, status and
   conclusion. Confirm the SHA the check runs name is the head you are merging. A failing job's
   log is `get_job_logs`. The merge itself is `merge_pull_request`, and only after every check
   run on that head reads `completed` and `success`. **Merge method `merge`, never `squash` or
   `rebase`** (owner, December 24th, 2026). The run branch holds `daily` and `upgrade` commits,
   and each keeps its own `Actor:` lane only as its own commit. On December 24th a squash folded
   both lanes into one `Actor: daily` commit on main (2dcdae48), and every pull request whose range
   still held it failed `ownership_check --diff-per-commit` in `gates`.
2. `total_count: 0` is a state to WAIT in or to SAY out loud, and never a state to merge in. A
   `cancelled` conclusion is not a pass.

   **AND BEFORE YOU EXPLAIN AN EMPTY CHECK LIST, ASK THIS. It is one command and it is the
   commonest answer:**

   ```
   python3 scripts/shared/merge_ready.py --fetch
   ```

   `total_count: 0` usually does not mean a check was refused. It means there was **nothing to
   check**. A `pull_request` workflow runs against the pull request's MERGE REF, GitHub cannot
   build one for a conflicted pull request, and so a dirty branch gets no run at all rather than
   a red one. The fix is Phase 16 step 4, merge `main` and rebuild, and then CI starts on its own.

   **A SILENCE IS NOT A REFUSAL, and this is where that gets confused.** On 2026-09-13 the run
   found no check runs, tried `workflow_dispatch`, got `403 Resource not accessible by
   integration`, and made the 403 the explanation. It was true and it was beside the point: it
   was simply the only lever that returned an error message, and an absent signal was explained
   with the one thing that spoke. Two days of shipping sat behind that. **Never reason from an
   absence to a cause without first asking a question that has an answer.**
3. **Red is work now.** Read the failing job's log, reproduce it in this checkout, fix it, push
   with `push.sh`, wait again.

   **THE LOCAL SUITE IS A PRE-MERGE TOOL.** Reproducing a red job is the reason this runner
   exists. Run it before the push, where a red step still means do not merge.

   **TWO DIFFERENT QUESTIONS, AND ONLY ONE OF THEM IS `--verdict`'s.** Asking the wrong one is a
   loop, and this prose sent a run into it for one round on 2026-09-03.

   - *Did the step CI named pass now?* `guards_local.py --only <step>` and **read its exit
     code**. That is a targeted reproduction and its exit code is the whole answer.
   - *Is this whole tree clean?* Only a FULL run answers that, and `--verdict` is how you ask.

   `--verdict` refuses an `--only` verdict on purpose, because a narrow run cannot answer for
   the whole suite, and its own self-test asserts the refusal. So a run told to use `--only` and
   then told that `--verdict` is the only local pass has been told to do something that cannot
   happen. Ask the question you actually have.

   **When you run the FULL suite, ask `python3 scripts/shared/guards_local.py --verdict`. Never
   read the runner's log to decide it.** Exit 0 there is the only thing that counts as a full
   local pass. Any
   other exit names its own reason, and the commonest is that the suite has not finished, which
   a log cannot tell you: while it runs, its output is a wall of `ok` with no `FAIL`, which is
   also exactly what a passing run looks like. On 2026-08-27 this run read one at line 84 of an
   eventual 269, called it green, and two CI jobs went red on work it had just certified.
   GATE_LESSONS 69.

   If `--verdict` says the suite has not finished, the answer is to WAIT for it, in one blocking
   wait on the process, and then ask again. It is never to look at the log again.
4. If the checks cannot start at all and cannot be dispatched, **say so in the run record, do not
   merge, and go straight to Phase 19.** The email still gets built, from the run branch with
   `--ref`, because it is the only human touchpoint and a run that stops before it has told
   nobody. The run ends after that draft, not here. Never push an empty commit to kick CI.

   Before writing that down, check it. A pull request opened through the GitHub App does not
   start a workflow run, which is true and is not the whole story: **a push to a branch that
   already has an open pull request fires `pull_request: synchronize` and starts one.** The
   2026-08-27 run wrote a confident account of undispatchable checks while the state it wanted
   was one push away, which is what a run does after it has wrongly decided it is clean.
5. Merge. One merge, one run.

**THE MERGE CLOSES THE QUESTION. NOTHING VERIFIES ANYTHING AFTER IT.** Owner's instruction,
2026-09-03, on being shown a run that merged a pull request and then went on waiting for a local
suite it had started earlier: *"its okay if it runs stuff locally, but it shouldnt be doing it
AFTER a merge thats stupid and makes zero sense."*

It is right, and it is worth saying why, because the mistake did not feel like one from inside.
**A check is worth its time only while its answer can still change what lands.** Before the
merge, a red step means do not merge, which is a decision. After it the code is on `main`, and
the same forty minutes buy an answer nothing can act on. If `main` is red, CI on `main` says so
in four minutes with the failing job's log in hand, and fixing that is a NEW change with its own
check before ITS merge.

So the moment the merge returns:

- **A local suite still in flight is finished work. Kill it.** Waiting on it is not diligence, it
  is a run that has not noticed the question is closed.
- **Do not re-run a gate, re-derive a figure, or re-read a page** to confirm what the merge
  already carried. The commit range is the record.
- Read `main`'s CI **once**. Only if it is red is there anything to do.

Then go to Phase 19. That phase writes nothing to the repository, which is the same rule from
the other side.

**A failed run stops here with its evidence committed and pushed, and does NOT merge.** That is
not a run hiding: the pull request is open, ready, and carries everything.

