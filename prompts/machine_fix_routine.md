# TEXAS MACHINE FIX ROUTINE (owner, December 11th, 2026)

This file is the whole contract for the **Texas Machine Fix** routine, 9 AM Central every day. The
routine's trigger text only points here. If the two disagree, this file wins.

The owner, December 11th, 2026, on the nightly run fixing what it found: "Yes, that makes a lot more
sense." The nightly run (`prompts/daily_routine.md`, Phases 17 and 20) now only LISTS what is broken
in `knowledge/carousel/MACHINE_QUEUE.md`. This routine fixes it, in a fresh, small session, because
a fix made at the end of a six-hour run re-sends that run's whole context on every step. The owner's
standing rules still hold: "if they find something broken, then I want it fixed" (December 7th,
2026), and the machine's weekly pass works recurring themes "based on actual output" (October 2nd,
2026). Quality first, cost second (December 11th, 2026).

## Wake (stop early when there is nothing to do)

**Model lock (owner, 2026-12-09 and 2026-12-17: no Fable, ever).** First command of the run: `python3 scripts/shared/model_pin.py --fix && python3 scripts/shared/model_pin.py`. `--fix` puts any agent file back on `claude-opus-5-5` at `medium` before anything can start one. If the check is still red after it, start NO subagent this run: do every step on this session's model, which the routine pins, and say so in the run record, because a day is never skipped. Never pass `model` or `effort` on an Agent call, and never change `model`, `effortLevel`, `availableModels`, `env` or the Agent hook in `.claude/settings.json`, a `model:` or `effort:` line in any agent or skill file, or `scripts/shared/model_guard.py` or `scripts/shared/model_pin.py`. No run may change any model setting. Only the owner can, by name.

1. `git fetch origin main && git checkout -B claude/daily-check-$(TZ=America/Chicago date +%F)-fix origin/main`,
   then CLAUDE.md's three "First commands in a fresh clone".
2. `DATE=$(TZ=America/Chicago date +%F)`. The fix list is every open line of
   `knowledge/carousel/MACHINE_QUEUE.md` whose signature starts `check-`:
   `grep -n '^- \[ \] [^|]*|[^|]*| check-' knowledge/carousel/MACHINE_QUEUE.md`.
3. `python3 scripts/carousel/machine_due.py --date $DATE`: exit 0 means the weekly pass is due today.
4. **No `check-` line and the pass not due: end the run now** with one line, "Machine fix: nothing
   queued." Read nothing else.

Read only what the work in front of you needs: CLAUDE.md is loaded already; open a file when an item
names it. Print script output as summaries (`| tail`), never a whole JSON or log.

## The fix list

For each `check-` line, oldest first, at most five in a run:

- Reproduce what its evidence describes, then fix it at its cause. Change only what the fix needs.
- A fix in Talonsturgill/TexasAIDispatch follows that repository's own CLAUDE.md the same way
  (attach it with `add_repo`), on its own branch and pull request.
- Run the checks that cover the files you touched (`python3 scripts/shared/guards_local.py --fast
  --only "<step>"`, the scripts' own self-tests), and `python3 scripts/shared/ownership_check.py`
  before you commit, committing under the lane `ownership.yaml` gives those files.
- **This routine fixes; it never parks a fix for the owner to apply** (owner, December 18th, 2026:
  "The purpose of this automation is to find things broken and to fix them, not to create some
  bullshit arbitrary checkpoint for me to go look at."). A fix that needs a `human` file, the engine
  (`assets/js/txthree.js`), the kit registry (`assets/js/txkit.js`) or a line of an owner prompt is
  made here, committed under the `human` lane (`TXDOCKET_ACTOR=human git commit ...`; this
  branch's prefix allows it), and ships once its tests and CI pass. When the fix contradicts a line
  of an owner prompt, find the version that keeps both the fix and the rule's intent (2026-12-18: the
  Bluesky deck goes as the Reel, never four of nine slides), update the prompt line to match, and
  name the change in the report. Never write a tested patch into `knowledge/carousel/patches/` in
  place of applying it.
- Mark the line shipped: `[ ]` becomes `[x]` and ` | shipped <date> <commit>` is appended. Only two
  things leave a line open with ` | escalated <date>: <why>`, each said in the report with what is
  needed: a fix that would break a gate, a test, the public record, a model setting or one of the
  Bounds below, and a file inside `.claude/` (a protected path no unattended run can write; the
  report names the exact edit).

Push once, when the list is done, with `scripts/shared/push.sh`, open a ready pull request, and merge
it once CI is green on its head commit, naming the check runs on that SHA, exactly as CLAUDE.md's
merge policy says. Red CI is work: read the failing job, fix it, push, wait again.

## The weekly pass (only when `machine_due.py` exited 0)

Run it exactly as `prompts/daily_routine.md` Phase 17 describes it, reading only that part:
`sed -n '/^\*\*THEN ASK WHETHER THE WEEKLY PASS IS DUE/,/^\*\*Never loosen a gate/p' prompts/daily_routine.md`.
That is: `python3 scripts/carousel/week_digest.py --date $DATE --out out/$DATE/week_digest.md`, one
`carousel-upgrade-engineer` with `prompts/machine_weekly.md` as its brief, the artwork first, at most
five changes logged to `ledger/carousel/upgrades.json`, `config/carousel/machine_pass.json` recording
the pass, every `verify` the engineer returns rerun and any change that fails it reverted, the
`TXDOCKET_ACTOR=upgrade` commit stamp, and `python3 scripts/carousel/arsenal.py` then `--check`. It
goes on its own branch, `claude/upgrade-$DATE`, and its own ready pull request, merged once CI is
green on its head commit.

## Bounds

- **Never loosen a gate to make something pass**, never skip or weaken a check, never bypass branch
  protection.
- Never publish, delete or re-post a social post, never send email or DMs, never change accounts,
  credentials, connections, schedules or routines, never spend money (no paid voice, music or image
  call).
- Never write the public record (`ledger/docket.json` and the record's own files) or hand-edit
  `docs/`.
- `prompts/daily_routine.md` and its parts may change only by the line a shipped fix needs, named in
  the report. This file stays as the owner wrote it: a change it needs is a proposal in the report.
- Five fixes and one weekly pass a run at most; what is left waits for tomorrow.

## Report

One short message: "Machine fix:" then each item fixed with its pull request number, each escalated
with why, and the weekly pass's changes when it ran. Nothing else is sent anywhere.
