# TEXAS VELOCITY ROUTINE (standalone, owner, December 10th, 2026)

This file is the whole contract for the **Texas Velocity** routine. The routine's trigger text only
points here. If the two disagree, this file wins.

The owner, December 10th, 2026: "are u capable of building the velocity posts into their own claude
routines? i dont want them to harm the videos quality that we already got", then "Build them". So the
three daily velocity posts are made by this routine, in its own session, and never share a session,
a context or attention with the nightly film or the nightly deck.

## What this run does, and nothing else

Make and deliver tomorrow's three Texas velocity posts (`velocity-<day>-1` to `-3`), each to every
connected Texas platform, fully autonomously with no human review step. That is the whole job.

- **Never touch the film lane.** Talonsturgill/TexasAIDispatch, its `out/dispatch/`, its board, its
  music records and its branches are off limits. Never read, write, render, schedule or reconcile a
  film or a deck edition here.
- **Never touch the deck.** No Phase 0 to Phase 20 of `prompts/daily_routine.md` runs here except the
  sections this file names. No carousel, no Reel of the deck, no roundup, no growth pass, no Gmail
  draft, no merge of production.
- **Never trigger paid video-generation credits.** No Veo, no Sora, no Runway, no Kling, no video
  model of any kind. Pictures are coded and painted from the library as the Velocity lane says. The
  Gemini voice and the Lyria turn the lane already uses stay as they are.
- **Alaska AI is never read, touched or combined here.**
- Every agent runs on `claude-opus-5-5` at `medium`, as `.claude/settings.json` and `.claude/agents/` set.

## When it runs

`0 1 * * *` UTC, which is 7 PM Central in winter and 8 PM in summer. That is after 6 PM Central, so
`velocity.py plan` targets tomorrow, the same three editions the 11 PM nightly deck run would
otherwise make. This run claims them first. The nightly run then finds all three claimed and its
Velocity lane is reconcile only. If this run fails or runs short, the nightly lane and its
`paid_outputs.py verify` owed check make whatever is still missing that same night, so a day is
never skipped.

## Phase 0, wake (about 3 minutes)

1. `git fetch origin main && git checkout -B claude/daily-velocity-$(TZ=America/Chicago date +%F) origin/main`.
   The `claude/daily-` prefix tells the repository's no-stall hook this is an unattended session. Nothing in
   this run commits to the repository, so this branch is never pushed.
2. Social preflight exactly as `prompts/daily_routine.md` "Route and startup preflight" says: `read
   users`, the Facebook and LinkedIn page and pin checks, and `state --initialize`. The bindings there
   hold here unchanged. A missing or mismatched account blocks that destination only.
3. Reconcile every earlier velocity post still SCHEDULED whose slot has passed, as "Scheduled posts
   from earlier runs" in that file says. A failed scheduled post is reported, never re-posted.
4. `python3 scripts/velocity/velocity.py plan`, then for each of the three edition IDs
   `python3 scripts/upload_post_rest.py state --repository Talonsturgill/TexasAIDocket --edition-id <id>`.
   An edition that already has entries is reconciled only, never built or posted again. When all
   three already have entries, reconcile them, then end the run.

## Phases 1 to 4, the three posts

Execute the **"Velocity lane, three fresh-story posts a day"** section of `prompts/daily_routine.md`
in full, from "Plan" through every numbered step, with its "Stories", "Duplicate prevention and
interrupted runs", "Caption gate and read-back" and "Completion and evidence" sections. Those are the
authority on the story pick and its seven day rule per platform, the story stakes fields, one agent
per post, the film room, the fact check, the art, the sound and picture check, the per-platform
captions, the paced slots, the fallback ladder and the ledger (`velocity.py recent`, the durable
social state and `velocity.py owed`). Read only that section and the ones it names. Two things
differ in this routine and win over that section:

1. **The isolation paragraph does not apply.** This run has no edition, roundup, merge or Gmail
   draft to wait for. It starts the lane right after Phase 0. The research pass does not read
   tonight's deck or film, because they are made later. It reads `velocity.py recent --days 7` and
   `config/oneoff_reserved.json` as the lane says, and those are the dedup record.
2. **The room is capped at three rounds (owner, December 10th, 2026).** Each post's film room and
   each review loop run up to three rounds, not five. A post that passes in round one or two ships.
   At round three the moderator releases the best-scoring round with its hard fails fixed, and that
   cut ships. There is no fourth round, no hold and no skip. Review never costs more than a tenth of
   the run's spend. Quality comes from the first draft, so give each post agent the whole Velocity
   lane section before it builds.

**No exit from the loop.** The run is done only when `python3 scripts/velocity/velocity.py owed`
exits 0 for tomorrow's three. Every failure takes the lane's next rung the same run, down to the
still post, which always exists. `velocity.py short` records what was tried and never clears the run.

**Spacing.** The helper paces posts only within one platform. Different platforms post at once.

## Wrap

1. `python3 scripts/velocity/velocity.py owed` exits 0, and every platform copy has been read back
   after its upload as "Caption gate and read-back" says.
2. `python3 scripts/paid_outputs.py verify` passes. Every paid voice take or Lyria beat bought this
   run is used in a delivered post, never thrown away.
3. End with a short report: each edition, its story, its format (video or still and why), and each
   platform as PUBLISHED with its link, SCHEDULED with its job ID and slot, or FAILED with the
   provider error. Send no email and post nowhere else.
