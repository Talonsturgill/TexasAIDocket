Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

## Work in progress (NO ROUTINE WRITES A WORKLOG, 2026-09-03)

**There is no worklog and no routine writes one.** A run's durable plan is
`out/<date>/run_state.json`, which the routine already writes at wake and stamps phase by phase
with its artifact paths. Anything meant to outlive the container goes in the run record under
`runs/carousel/<date>/`, which is committed and pushed as the run goes.

Owner's instruction, 2026-09-03, on being shown that the file had been relocated rather than
removed: *"why dont u just stop doing that as part of the routine?"* That is the same answer the
actor stamp got, and it is the right one for the same reason. The stamp was not made safer, it
was deleted, because the branch already carried what it encoded. `run_state.json` already
carried what this encoded.

**THE COST, STATED SO IT IS A CHOICE RATHER THAN AN OVERSIGHT.** `out/` is gitignored, so
`run_state.json` dies with the container. It covers compaction inside one container, which is
the common case, and it does not cover a container being reclaimed mid run. What covers that is
the branch itself: the routine commits and pushes as it goes, so a fresh container resumes by
reading its own commits and the run record. A committed worklog would resume slightly faster.
That is the whole of what was traded away.

**Do not reintroduce one, at any path.** This one is prose and `ownership.yaml`, deliberately,
and it is worth saying why given how much of this file argues that prose is not enough. A
checker earns its place when the rule's violation causes HARM, and a worklog at a safe path
causes none: it would not prompt, because only `.claude/` is sensitive, and that IS checked by
`scripts/shared/sensitive_paths.py`. A second plan file is untidy rather than dangerous. What
the map does guarantee is the part the owner was explicit about, which is that any `WORKLOG.md`
appearing anywhere is `daily` and never a maintainer's.

### Why it was never a filing preference, and the section below is the sensitive file account

It sat at `.claude/WORKLOG.md` until 2026-09-02 and there it broke two separate rules at once:

- **The host treats `.claude/**` as SENSITIVE FILES and prompts on every edit**, whatever the
  permission mode says and whatever any allow list contains. The dialog names it: *"Claude
  requested permissions to edit /home/user/TexasAIDocket/.claude/WORKLOG.md which is a sensitive
  file."* That guard exists because those paths decide what runs and what is permitted, so it is
  deliberately not bypassable from inside a session. No entry in `.claude/settings.json`, no
  `defaultMode`, and no SessionStart hook can switch it off.
- **`ownership.yaml` defaults every unlisted path to `human`**, so `.claude/WORKLOG.md` was
  `human` lane and the pre-commit hook would have refused the commit even after somebody
  approved the write.

So the old rule told every run to maintain a file it could neither edit unattended nor commit.
Two files in this repo had already worked around it in prose rather than fixing it,
`knowledge/carousel/UPGRADE_BACKLOG.md` and `runs/carousel/2026-08-25/RECUT_PLAN.md`, each
explaining that the natural home was out of reach.

The first fix moved it to `runs/carousel/WORKLOG.md`, which is `daily` and is not sensitive, and
that did clear both rules. It was still a second plan file duplicating `run_state.json`, so the
owner's answer the next day was to remove it rather than rehouse it. Both steps are recorded
because the intermediate one is what proves the diagnosis was right before the file went.

## Ownership (THE LAW — this repo runs several automations at once)

Alaska ran one automation per repo and kept them apart with prose. This repo runs the
carousel, the grid watch, and the ask lane together, and each ends in a phase whose entire
job is editing its own machine. Prose is not a boundary against that. `ownership.yaml` is.

**Every path in this repo has exactly one owning actor.** Before you write, know which actor
you are (`daily`, `upgrade`, `gridwatch`, `ask`, `human`) and write only what that actor owns.

The record and the deck were two routines until 2026-08-12 and are one now, on the owner's call.
One process gets one actor, `daily`. Two actors for one process is a fiction the checker cannot
enforce, because the process stamps one name and then needs the other's lane, and the first thing
it learns is that the stamp is negotiable.

`upgrade` is the exception and it earns its keep. The retro phase's whole job is editing the
machine, and while the carousel was its own actor it could not reach `ledger/docket.json` because
it simply did not own it. Merged, that protection is gone unless it is stated, so the phase stamps
`upgrade`, which owns the machine's own files and nothing else. **A self-editing phase must never
be able to edit the public record.**

- `python3 scripts/shared/ownership_check.py --actor <a> --diff <range>` fails on any
  out-of-lane write. Run it before you commit.
- The `pre-commit` hook runs it automatically off the lane it resolves from the branch. Nothing
  is written to declare that lane. See the rule further down.
- CI runs it on every PR, inferring the actor from the branch prefix.

**A routine's self-upgrade phase is bound by the same map.** An upgrade that needs to touch
another actor's files is not an upgrade this run gets to make. Write it down as a proposal in
the run record and stop.

**`docs/` is generated, never hand-edited.** It is a pure deterministic function of the
ledgers, and `site_fresh_check.py` proves byte equality by rebuilding into a temp dir. Any
actor may trigger a rebuild; none may edit the output. This is what makes it structurally
impossible for a run to corrupt the live site: the worst case is a stale build that a gate
catches, never a broken page.

## Sibling repos

| Repo | Owns |
|---|---|
| `TexasAIDispatch` | the video engine and its renders |
| `TexasAIScanner` | the Bottleneck Scanner: its method, four agents, renderer, and private backend. The public form posts to its Cloudflare Worker, which verifies Turnstile, enforces caps, fires the routine, and keeps private progress in D1. FormSubmit remains the network-failure fallback. The routine puts the report in a Gmail draft for a human to send; requester data never enters this repo or a public page |

`TexasAIDispatch` writes exactly one file here, `docs/videos/videos.json`, via its publish
step. Nothing else in this repo may write it, and no build here may reformat it.

The Alaska repos (`alaskaaicarousels`, `alaska-ai-weekly`, `alaska-ai-scanner`) are REFERENCE
ONLY. Never write to them from a session working here. Their ledger memory must never be
copied into this repo: the dedupe and divergence gates compare against recent history, and
Alaska's history would poison them.

## The actor stamp is never written (AUTHORITATIVE, 2026-08-30)

**No routine writes a lane stamp. Nothing is written to declare an actor, by any tool, at any
path.** The branch already says which lane is acting, and `resolve_actor()` in
`scripts/shared/ownership_check.py` is what both hooks ask.

    TXDOCKET_ACTOR in the environment   a phase narrowing its own lane for one command
    an ACTOR file in the git dir        honoured if some other process left one
    the branch prefix                   `claude/daily-` is `daily`. The ordinary path
    human                               a maintainer on an unprefixed branch, as before

A phase needing a NARROWER lane than its branch declares it on the commit it is already making,
which costs no extra tool call at all. Git exports the variable to both hooks.

```
TXDOCKET_ACTOR=upgrade git commit -m "..."
```

**This replaced a file write that stopped six unattended runs**, on August 20th, 26th, 27th,
28th, 29th and 30th, and the owner was interrupted every one of those days. Five fixes were tried
and all five aimed at HOW the file was written: an allow list of exact command strings, then more
strings, then the compound forms, then a prose rule against chaining, then the Write tool. The
last of those was still wrong on the day after it shipped.

**The diagnosis under all five was wrong, and it was wrong in the same way each time.** Every one
of them assumed the Bash sandbox was refusing a write into `.git/`, and that `bypassPermissions`
in `.claude/settings.json` was otherwise carrying the run. What is actually true, measured on
2026-08-30 rather than reasoned about:

- **This repo's permission grant is inert in the scheduled runner.** The file is loaded, and the
  diagnostics log confirms it: four settings sources, no errors. A cloned repository is simply not
  permitted to grant itself `bypassPermissions`. If it were, cloning any repository would be
  arbitrary privilege escalation, so this is a security property rather than a bug to route
  around. The only grant in force came from the host's own launcher settings, which allowed one
  tool.
- **The tool does not matter and the path does not matter.** Four writes were tested side by side
  in one scheduled session and all four prompted: a shell redirect into `.git/ACTOR`, a Write call
  to the same path, a Write call to an ordinary new file in the working tree, and a shell redirect
  to that same ordinary file. Every fix before this one assumed the Bash sandbox and the `.git/`
  path were the cause. Neither is.
- **A session cannot see that it prompted.** The tool result reads `File created successfully`
  whether it was auto-approved or a human tapped approve on a phone an hour later. That is the
  second half of why this recurred five times: each run verified its own fix, honestly, and was
  wrong. Treat any claim that a run "did not prompt" as unevidenced, because no run can know.

**SUPERSEDED IN PART, 2026-09-25.** The second and third bullets, and the "not established"
paragraph under them, no longer describe a cloud run, and each is answered by something measured.
**The path DOES matter:** Anthropic's documentation says a cloud session pre-approves ordinary
file edits inside the working tree and prompts on a protected path, and the runs of September
21st, 23rd and 24th made 1,571, 2,841 and 1,861 tool calls, ordinary working-tree writes among
them, and `prompt_audit.py` found none that waited. The 2026-08-30 probe that
saw an ordinary working-tree write prompt is a reading of the runner as it was that day and is not
repeated since. **A session CAN see that it prompted:** `prompt_audit.py` reads the wait off the
debug log, as the 2026-09-02 section above says. The protected-path account in "A run never stops
to ask about permissions" is the current one. The lesson this section draws, remove the
dependency rather than reword the rule, stands unchanged.

**WHAT IS NOT ESTABLISHED, and do not write it down as though it were.** Whether EVERY write
prompts, or only the first of its kind in a session, or only until a human approves one. Runs have
shipped here with hundreds of writes, so it is plainly not true that each one stops the run. The
pattern fitting all six wedged days is that the Phase 0 stamp was the FIRST write each run made,
and the first gated call is what stops a session with nobody in it. **That is a hypothesis and it
has not been tested.** The push defect above is the precedent: an earlier attempt committed a
confident explanation that the next push falsified, and a wrong explanation in this file is worse
than none, because the next session inherits it and stops looking.

**So this fix is necessary and it may not be sufficient.** It removes two to three writes from
every run, and the branch already carried what they encoded, so it is right on its own terms. But
if the first-gated-write hypothesis holds, a run will stop at whatever write comes next, and **the
durable fix is host-side rather than in this repo**: the environment the schedule runs in has to
be configured to allow the run's tools. Nothing in `.claude/settings.json` can do it, and a sixth
attempt in that file would be the fifth mistake again.

The lesson that does generalise: **a rule that makes an unattended run depend on a permission it
cannot grant itself is not fixable by rewording the rule**, by enumerating command strings, or by
changing which tool makes the call. Remove the dependency where one exists. Here it was a file
nobody needed, because CI had been reading the lane off the branch since 2026-08-16.

`scripts/shared/actor_stamp_shape.py` reads `CLAUDE.md`, `prompts/*.md` and the skill and agent
files and **fails the build** if any of them tells a session to write the stamp by any means, the
Write tool now included. That gate used to bless the Write tool, which is to say the gate itself
carried the fifth failed fix. Prose is what the earlier attempts were, and prose is what the
session read and then contradicted. GATE_LESSONS' oldest shape is a rule stated in config with
nothing in between checking it.
