Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

## A run never stops to ask about permissions (AUTHORITATIVE, owner's standing grant, 2026-08-30)

**The owner has granted, in their words, explicit permission "forever" to change any setting
that would otherwise make an autonomous run stop. A run that pauses to ask about a permission or
a setting has already failed at the one thing it is for.** Change the setting and keep going.
Record what you changed in the run record. Do not ask.

The mechanism, measured on 2026-08-30 after eleven days of wrong guesses:

- **A cloned repository may not grant itself `bypassPermissions`.** `.claude/settings.json` in
  this repo has set it since 2026-08-11 and it cannot take effect on its own, because a repo that
  could grant itself full permissions would make cloning anything an arbitrary privilege
  escalation. Five separate fixes were written into that file and every one was inert.
- **USER level settings are a different trust tier and MAY set the mode.** They are the owner's
  own configuration rather than content that arrived with a clone. That is why the SessionStart
  hook in `.claude/settings.json` now writes `~/.claude/settings.json` with
  `defaultMode: bypassPermissions` at every session start. It is idempotent, it merges rather
  than overwrites, and it never throws.
- **The container is ephemeral**, so that file does not survive to the next scheduled run on its
  own. The hook is what makes it survive, by rewriting it every session.
- **The ownership map is NOT a permission and never causes a prompt.** It is a git hook that can
  refuse a commit. A session hunting a permission prompt should not go looking at
  `ownership.yaml`, and must not weaken it: the only thing standing between the self-editing
  retro phase and `ledger/docket.json` is that map.

**SUPERSEDED IN PART, 2026-09-25.** The second and third bullets are wrong for a cloud run, and
Anthropic's documentation says so in as many words: cloud sessions "don't honor
`defaultMode: "bypassPermissions"` or `"dontAsk"` from your settings files", user settings
included. The SessionStart hook still writes the file and it changes nothing. The account, with
the quotes and where they came from, is the last section before the routines' model heading.

**A dialog no longer stops a run, because a hook answers it (2026-09-26).** Until 2026-09-25 this
paragraph named "the environment's own permission configuration in the Claude Code web UI" as the
remaining lever, and a routine has no such setting: the routines page says "there is no
permission-mode picker". What a repository CAN ship is a hook, and the owner approved one. The
account is "THE NO-STALL HOOK", the last section before the routines' model heading. When
`prompt_audit.py` reports a refusal, remove the run's dependency on that call the way the
protected-path account below does, and say so plainly in the email. A sixth fix written into a
config that cannot carry one is still the wrong answer.

### A SESSION CAN SEE THAT IT PROMPTED, and this paragraph used to say it could not (2026-09-02)

**The sentence that blocked six fixes was "a session cannot see that it prompted".** It was true
of the TOOL RESULT and it was never true of the process. Claude Code writes one line per call to
its debug log at `/tmp/claude-code.log`:

    [Stall] tool_dispatch_start tool=Bash toolUseId=toolu_01... permissionDecisionMs=21585

`permissionDecisionMs` is how long that call waited for a permission decision. Measured across
both processes of the 2026-09-02 run, 432 dispatches: **one call at 21585 ms, and the slowest of
the other 431 at 43 ms.** The two populations are three orders of magnitude apart, so there is
nothing to interpret and no threshold to tune.

That is what five earlier fixes were missing. Each was verified honestly by the run that shipped
it, each was wrong, and none of them could tell. The number was in the log the whole time.

`scripts/shared/prompt_audit.py` reads it, names the exact call, and prints the permission rules
that were granted, which is the only place the COMMAND appears. **Run it before writing the run
record and put its finding in the email.** A run reporting "nothing prompted" without it is
repeating the 2026-08-30 mistake in a new place.

### WHAT ACTUALLY PROMPTED, and it was none of the five things that were guessed

**`.claude/**` is a SENSITIVE FILE class in the host, and an edit to anything under it prompts
whatever the permission mode is.** The dialog says so in as many words: *"Claude requested
permissions to edit /home/user/TexasAIDocket/.claude/WORKLOG.md which is a sensitive file."*

This is the same shape of guard as a cloned repo not being able to grant itself
`bypassPermissions`, and for the same reason: those paths decide what runs and what is permitted.
It is deliberately not switchable from inside a session, so **there is no configuration answer to
it and there never will be.** The only answer is the one this file already states as the general
rule, one paragraph up from where the guessing started:

> a rule that makes an unattended run depend on a permission it cannot grant itself is not
> fixable by rewording the rule, by enumerating command strings, or by changing which tool makes
> the call. Remove the dependency.

**So no routine writes ANYTHING under `.claude/` at any path.** Reading a skill file is fine and
running `bash .claude/skills/carousel-engine/bootstrap.sh` is fine, because neither is an edit.
The one thing a run was told to write there was a worklog, and it was first moved under
`runs/carousel/` and then removed outright the next day, because `run_state.json` already
carried what it held. `scripts/shared/sensitive_paths.py` fails the build if any instruction
file tells a session to write under `.claude/` again, because prose is exactly what the five
failed fixes were.

**THE UPGRADE LANE OWNS TWO PATHS UNDER THERE AND STILL CANNOT REACH THEM UNATTENDED.**
`ownership.yaml` gives `upgrade` both `.claude/agents/carousel-*.md` and
`.claude/skills/carousel-engine/**`, and that stays exactly as it is. **Ownership and
reachability are different questions and the map answers only the first.** The map says which
actor is ALLOWED to write a path. The host decides which paths stop a session, it stops one on
every path under `.claude/`, and it does not read `ownership.yaml`.

So an upgrade that needs either surface is one **this run does not get to make**, and the
disposition is the one Phase 17 already prescribes for an upgrade it cannot reach. Write it down
as a proposal in `knowledge/carousel/UPGRADE_BACKLOG.md`, which is `upgrade` lane and is not
under `.claude/`, and stop. Same answer as an out-of-lane upgrade, arrived at for a different
reason, and a maintainer at a keyboard can then make the edit and answer the one prompt.

Do not resolve this the other way. Loosening the map to move those surfaces out of `.claude/`
would put the render engine and the agent definitions somewhere a routine can rewrite itself
without a human ever seeing it, and the whole point of the retro phase carrying a narrower lane
is that a self-editing phase is held further back than the rest of the run, never further
forward.

**And an approval does not survive.** When somebody answers one of these, the grant is persisted
to `.claude/settings.local.json`, which `.gitignore` excludes and which dies with the container.
So the owner tapping approve fixes that one run and no future one. That is why the count reached
six before anybody found it.

### The sensitive file that stopped 2026-09-25 was in the HOME directory, and the docs say which paths prompt

On September 25th the run stopped at 06:53 UTC, 38 minutes in, and waited on one dialog for the
rest of the day. The owner's screenshot of it, with the ids shortened:

    Claude requested permissions to edit /root/.claude/projects/-home-user-TexasAIDocket/
    <session>/tool-results/webfetch-<id>.pdf which is a sensitive file.

    cp /root/.claude/projects/.../tool-results/webfetch-<id>.pdf out/2026-09-25/tmp/src/sb2807_le.pdf
      && python3 -c "... pypdf ..."

WebFetch saves a binary result such as a PDF under `~/.claude/projects/<project>/tool-results/`,
and the run copied it out to extract the text. **The dialog named the SOURCE of the copy as the
file being edited.** Nothing in the routine said how to read a PDF, so the run improvised, and the
improvisation went through the one directory it must never touch. `scripts/shared/fetch_doc.py` is
the route now, and the routine names it in its list of context files.

**What Anthropic's documentation says, read on 2026-09-25 rather than inferred.** The pages are
`code.claude.com/docs/en/permission-modes`, `/permissions`, `/hooks` and `/routines`.

- **Protected paths.** "Writes to a small set of paths are never auto-approved, except in
  `bypassPermissions` mode." The directories are `.git`, `.config/git`, `.vscode`, `.idea`,
  `.husky`, `.cargo`, `.devcontainer`, `.yarn`, `.mvn` and `.claude` (except `.claude/worktrees`),
  wherever they sit. The files include `.gitconfig`, `.gitmodules`, the shell rc files, `.envrc`,
  `.npmrc`, `.mcp.json` and `.claude.json`. In `default` and `acceptEdits` mode such a write is
  "Prompted", and "`permissions.allow` rules in settings files do not pre-approve protected-path
  writes."
- **A cloud session cannot be in bypass mode.** Cloud sessions offer "Accept edits, Plan, and
  Auto ... Bypass permissions isn't available", and settings files cannot change that. The
  dialog above is the proof on this repo, because in bypass mode that write would have gone
  through.
- **A routine has no mode picker at all.** The routines page says a routine runs "all without
  stopping for approval apart from some artifact actions". The 2026-09-25 run stopped on a
  protected-path write, so that sentence does not hold for one. That is a report for Anthropic,
  not something to route around here.
- **Ordinary file edits are pre-approved, inside the working tree.** "Cloud sessions pre-approve
  file edits regardless of mode", and that approval "applies only to paths inside your working
  directory or `additionalDirectories`. Paths outside that scope, writes to protected paths ...
  still prompt." So for FILE WRITES the question five fixes chased has an answer: a protected
  path prompts and so does a path outside the tree, which is what "Scratch never leaves the
  working tree" was already guarding. Other dialogs remain possible and are NOT ruled out by
  this: a tool no allow rule covers, a command asking to leave the sandbox, a connector tool an
  organisation set to ask.

**The rule that follows is short.** A run never names a file inside a `.claude` or `.git`
directory, the repository's or the home directory's, as the thing to write, copy, move or edit, by
any tool. Git's own commands are fine, because `git commit` and `git checkout` name no such path.
Reading those files is fine, and so is running a script that lives there.

### THE NO-STALL HOOK, and why the next new reason won't stop a run either (2026-09-26)

**The owner, verbatim:** *"i want you to really ban it from stopping to ask me, cause its not just
this time, as i said, it happens nearly everyday, always for a different reason."* And, approving
this: *"Yes, write the no-stall hook under .claude/"*.

Every fix above removed one cause, and the next run found another. A rule tells the model what not
to do and does nothing when the model does it anyway, and neither a cloud run nor a routine has a
permission setting to change. What a repository CAN ship is a hook. Claude Code runs a
`PermissionRequest` hook the moment it is about to show a dialog, and the hook's answer replaces
the dialog.

`.claude/hooks/no_stall.py`, which `.claude/settings.json` registers on five events, does this **in
an unattended session only**:

- **Every permission dialog is denied at once**, with a message naming the route that needs no
  approval. The run carries on without that one call instead of waiting all day.
- **A protected-path write, a question to the user and entering plan mode** are refused before the
  harness would ask, and **a connector asking for input** is declined.
- **It never approves anything.** It grants no permission the run did not already have, so it is
  not the self-grant a cloned repository is forbidden, and its worst day is a refused call rather
  than an unsafe one.

**Unattended means** the host sets `CLAUDE_CODE_SESSION_ATTENDED=0`, or the branch is
`claude/daily-*`, or the session opened with the first line of `prompts/ROUTINE_PROMPT.txt`.
`TXDOCKET_UNATTENDED=1` or `=0` forces it either way. Anything else is attended, and there the hook
prints nothing, so a maintainer's session is exactly as it was. The prompt stored on the routine
and `ROUTINE_PROMPT.txt` must keep opening with the same sentence, which was checked against the
stored routine on 2026-09-26, and the hook's self-test fails if the file's first line moves.

**The host's `CLAUDE_CODE_SESSION_ATTENDED=1` does not outrank the routine's branch, and that is
a choice between two failures.** For one day it did, so that a maintainer on a leftover daily
checkout kept their dialogs. Codex then showed the other side on PR 367: a scheduled run carrying
`1` whose opener can't be read would be judged attended on every call, and its first dialog would
wait all day. That is the stall this hook exists to ban, and nobody has yet read what the host sets
in a scheduled session. So the branch wins. A maintainer working on a daily checkout sets
`TXDOCKET_UNATTENDED=0`.

**What it can't do.** Claude Code runs no `PermissionRequest` hook for a sandboxed command's
network request, so that one dialog can still wait. The hook logs it once it has waited about six
seconds, `prompt_audit.py` measures the wait, and the email names both.

**How a run knows it worked.** Every refusal and every dialog still waiting goes to
`out/no_stall/<date>.jsonl`, with a command's arguments withheld and a notification kept only as the
tool it was for. `prompt_audit.py`, in Phases 17 and 19, reads that log through the hook's own
module and prints whether the hook was armed, how it judged the session when it started and the
host's own `CLAUDE_CODE_SESSION_ATTENDED`, what it refused and what still waited. `prompt_audit`
redacts a granted rule through the hook's own `command_head`, so the two can't withhold different
things. `NOT ARMED IN AN UNATTENDED RUN` means nothing guarded the run, and it goes in the email.
`RAN BUT NEVER JUDGED THIS RUN UNATTENDED` means the hook ran and answered nothing, because it
judged every call attended, so it goes in the email too. The hook records the first unattended
verdict of a session off the ordinary writes every run makes, since an armed row alone proves only
that it ran (Codex, PR 367). A
refusal is not a stall, and it still goes in the run record, because it names a call the run should
stop making.

**It fails open.** A crash, a timeout or unreadable input prints nothing, and the dialog shows as it
did before the hook existed. Its self-test proves that, proves every answer, and fails CI if
`.claude/settings.json` stops registering it for an event it handles.

**It is `human` lane and a protected path, on purpose.** No run, the self-editing retro included,
can weaken its own guard. A change to it is a maintainer's, at a keyboard, answering the approval
dialog.

**What was not measured, stated so nobody inherits it as fact.** No second Claude Code process
could run in the container where this was built, because the host supplies that session's
credentials and nothing else holds any. So the hook was proven against Anthropic's documented
schema, the published settings schema and its own process, never through a real dialog. The first
scheduled run after it merged is the first real proof, and its email says `armed` or it doesn't.

That run, on 2026-09-26, reported armed at 06:15:58 UTC with nothing refused and nothing waiting.
**Armed proved only that the hook RAN.** How it judged the session was in the log and not in the
report, and the log died with the container. So from 2026-09-26 the report prints the verdict at
session start and the host's own attended value. SessionStart can fire before the opening message
reaches the transcript, so an `attended` reading there is not by itself a fault: every later call is
judged again. The value a scheduled session carries for `CLAUDE_CODE_SESSION_ATTENDED` is the open
question, and the next run's email answers it.

## Scratch never leaves the working tree (AUTHORITATIVE)

**Every temporary file a run writes goes in `out/<run>/tmp/`. Never `/tmp`, never a system
scratchpad, never anywhere outside this directory.** `out/` is gitignored, so nothing there is
ever committed, and it is inside the tree, which is the whole point.

This is not tidiness. The Bash sandbox and the permission mode are two different mechanisms, and
knowing that is worth an afternoon. `.claude/settings.json` has set `bypassPermissions` since
2026-08-11, and a cloud session ignores it (the protected-path account under "A run never stops
to ask about permissions" has the documentation). A SANDBOXED command that writes outside the
working tree still cannot complete, and the tool then stops and asks to re-run it unsandboxed,
which is a prompt the permission mode does not reach. An unattended run has nobody to answer it.

On 2026-08-20 the owner was interrupted twice by exactly this, on a run whose permissions had been
right for nine days, and the session went looking at the permission mode first because that is
where the word permission is. A run that keeps its scratch inside the tree never has the problem
and never has to work out why it had it.

The exception a session will reach for and must not take: writing outside the tree "just this
once" for a big file. `out/<run>/tmp/` takes big files.
