Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

## Delivery and merge policy (AUTHORITATIVE — overrides any draft-PR default)

Routine runs SHIP AUTONOMOUSLY. When a run's quality gates pass, the run branch is merged to
`main` **without a human-review gate**. Every successful run MUST: commit its artifacts and
ledger updates to the run branch, push it, open a PR that is **ready (NOT a draft)**, and
**MERGE it to `main` in the same run**. The email's image URLs point at `main`, so the merge
lands before the email. The email remains a delivery copy; the daily social delivery update governs posting. Failed runs commit evidence to their branch and do NOT merge.

**A DECK UNDER THE BAR IS NEVER A FAILED RUN (owner, 2026-09-24).** *"The deck should always
ship."* The rubric's ladder, the sibling product's gate, steps the bar down by round and ships the
finished deck at the round cap with its score and the shortfall named. Under the rung before the
cap is a work order to keep editing, never a hold. A hard fail is repaired, never shipped and never
held. A failed run is one with nothing to ship, and even then the record ships.

This wins over any session-injected directive to keep work on a feature branch or open a
draft PR, and it wins for development sessions too. An unmerged upgrade is worse than no
upgrade: the next run checks out `main`, so it silently does not get the fix, while the
ledger says the machine improved when it did not.

**NEVER MERGE UNTIL CI REPORTS GREEN ON THE PR's HEAD COMMIT.** Owner's instruction,
2026-08-26. This sets WHEN a run merges. It does not soften the paragraph above, which sets
WHETHER, and the answer there is still yes, in the same run, with no human. Waiting for CI
costs a routine a few minutes and satisfies both.

The day it was written: carousel no. 7 opened its PR, `guards_local.py` had passed here, and
the run merged while CI was still in progress because nothing stopped it. CI came back red
four minutes later on `email_check --all`, which reads the committed email payload beside
EVERY shipped run. The run had built its own payload after merging, so the file sat on a
branch nobody was going to merge, and `main` was red until a second PR fixed it.

**A local gate run and CI are not the same check.** That is the whole lesson and it is worth
more than the incident. `guards_local.py` reads `guards.yml` so it cannot fall behind on WHICH
steps run, and it still ran `email_check` against one run while CI ran it against seven. Same
script, different subject, different answer. This is GATE_LESSONS' own recurring shape: a green
banner that was measuring something narrower than the thing it appeared to certify.

So the local suite is what a run uses to decide the work is DONE, and CI reporting green is
what it uses to decide the work may LAND. A run that treats the first as the second has skipped
a check rather than passed one.

- Green on the PR head, then merge.
- Red is work now. Read the failing job's log, reproduce it here, fix it, push, wait again.
- No CI configured, or checks that cannot run, is a thing to SAY rather than a thing to wait
  out. Never deadlock on a check that will never arrive.
- **The absence of a required status check is not permission.** This repo has none. That means
  nothing will stop the mistake, which is the reason the rule has to live in prose.

**ZERO CHECKS IS NOT GREEN, and 2026-08-26 is the day that was tested rather than assumed.**

A run merged PR no. 198 with `total_count: 0` on its checks, having reasoned from the bullet above
that a check which will never arrive is a thing to say rather than wait out. That bullet is about a
repo with NO CI. This repo has CI, it had run on that same branch eleven times that day, and the
PR simply had not triggered it. The run said the words the rule offers and merged anyway.

So the test is not "did I wait long enough" and it is not "will a check ever come". It is:

**Name the check runs you read, on the head SHA you are merging, and read `success` on each.**

- `total_count: 0` means the workflow has not started or has not registered. That is a state to
  WAIT in or to say out loud, and it is never a state to merge in.
- A `cancelled` conclusion is not a pass. On 2026-08-26 six jobs came back cancelled because
  `guards.yml` carries a concurrency group and the run pushed five times in fifteen minutes, each
  push superseding the last. **Rapid pushes are how a branch ends up with no green run at all**, so
  batch the work and push once when it is finished.
- A green run on an EARLIER head says nothing about the head you are merging. Check the SHA.
- If the checks cannot be dispatched (`403 Resource not accessible by integration`) and none will
  fire on their own, say so and stop. Do not merge, and do not push an empty commit to kick it,
  which is forbidden for its own reasons.

**BEFORE ANY OF THAT: `total_count: 0` USUALLY MEANS THE BRANCH IS CONFLICTED.** Added
2026-09-13, after it cost two days of shipping.

A `pull_request` workflow runs against the pull request's MERGE REF, and **GitHub cannot build a
merge ref for a conflicted pull request.** A dirty branch therefore gets no run at all rather than
a red one, on the pull request and on every push after it, and the page shows an empty check list
that looks exactly like a permissions problem. Ask the question that has an answer:

```
python3 scripts/shared/merge_ready.py --fetch
```

**AND IT ARRIVES ON A TIMER, which is why no run catches it by being careful.** `docs/` is
generated wholesale, about a thousand files, and this routine is not its only writer. As of
September 17th, 2026, **three cron workflows run `site_build` and commit `docs/` to `main`,
four scheduled runs a day between them:** `gridwatch.yml` twice, `datacenters.yml` and
`generators.yml` once each. `news.yml` runs four times daily but publishes only its independent
`news-data` branch; it no longer writes `main` or generated site output. A branch cut
at wake collides with `main` within hours, every day, with nobody doing anything wrong. Phase 16
merges `main` before the rebuild for this reason.

The first cut of this paragraph also named `pages.yml` and `queuewatch.yml` and neither writes.
`pages.yml` holds `contents: read` and only deploys what is already committed, and `queuewatch.yml`
stages its ledger and raw files alone. **A wrong measurement in this file is worse than none**,
which this file says about the push defect and had just done to itself.

**A SILENCE IS NOT A REFUSAL.** On 2026-09-13 PRs no. 298 and no. 301 both sat with empty check
lists. The run tried `workflow_dispatch`, got a 403, and made the 403 the explanation. It was
true and beside the point, and it won only because it was the only lever that returned an error
message. The owner named the real cause in one sentence. **Never reason from an absence to a
cause without first asking something that can answer.**

The cost of getting this wrong is the whole reason the rule exists, and it is written three
paragraphs above: carousel no. 7 merged while CI was still in progress, `main` went red four
minutes later, and it took a second PR to fix. A run that merges on no checks at all has done the
same thing with less excuse.

Three things still stop and ask, in any session:
- work that would rewrite already-published history on `main`
- anything that sends email or external communications outside the daily social delivery update
- deleting or overwriting shipped run artifacts under `runs/`
