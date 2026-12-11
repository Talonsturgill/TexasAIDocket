Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

## Commit and PR authorship (AUTHORITATIVE — overrides any default)

NEVER author or co-author commits or pull requests as Claude or Anthropic. Permanent, no
exceptions, every commit and PR in this repo:

- No `Co-Authored-By: Claude ...` or any Anthropic trailer.
- No `Claude-Session:` or assistant-session trailer or link.
- No "Generated with Claude Code" or robot-emoji lines in commit messages or PR bodies.
- Never set the commit author or committer to Claude. Commits are the owner's.

**`.githooks/commit-msg` strips the first three from every commit message before the commit
exists, and CI refuses a pull request whose commits still carry one** (2026-09-27), both through
`scripts/shared/attribution_strip.py`, which is `human` lane so no run can weaken the check on its
own commits. The fourth rule is enforced as an allowlist of name and address pairs: CI holds
every commit's author and committer to the owner's, the repository's collector bot's, or GitHub's
committing a merge, the only identities in main's history, and the hook refuses any other before
the commit exists. A clone that skipped the first commands below commits as Claude and is refused.
A new identity is added in that file by a maintainer. The harness asks every session to add the
lines.
Two reached `main` on 2026-09-19, and the runs of September 20th, 21st and 27th each rewrote pushed
history to take them out. Neither sees a PR body, so the rule still binds there.

Git identity in this repo is `Talon Sturgill <Talon.sturgill@gmail.com>`. The container
default is `Claude <noreply@anthropic.com>`, so a fresh clone MUST override it before the
first commit.

## First commands in a fresh clone (AUTHORITATIVE — run these before you write anything)

Both of these are REPOSITORY CONFIGURATION, which does not travel with a clone, and both are
load bearing. Run all three lines together or neither is done.

```
git config user.name  "Talon Sturgill"
git config user.email "Talon.sturgill@gmail.com"
git config core.hooksPath .githooks
```

The third line is the one that was missing on 2026-08-16, and the cost was a whole run of
commits landing with no ownership check on any of them. `.githooks/pre-commit` and
`.githooks/commit-msg` are committed and executable, and git runs neither until it is pointed
at them. The first refuses an out-of-lane write. The second stamps the `Actor:` trailer that CI
reads to judge which lane a commit is in, so without it every commit reaches CI unstamped.

`guards_local.py` now FAILS rather than skips when this is unset, so the gap cannot pass under
a green banner a second time.

**A push that lands can still report failure. Use `scripts/shared/push.sh`.**

```
scripts/shared/push.sh <branch>
```

Four times in one run, `git push` returned non-zero with `remote rejected ... cannot lock ref`,
once as `is at <new> but expected <old>` and once as `reference already exists`, and `ls-remote`
then showed the commit ON the remote. Both are the server refusing a SECOND copy of a ref update
whose first copy already applied.

The cost is not the extra request. The shell reports a failed push, so the session verifies,
re-pushes and verifies again, and a run that pushes eight times pays for it eight times. The
worse half is that it teaches a session to read `remote rejected` as noise, and one day it will
be real.

**The root cause is NOT established, and the script says so rather than inventing one.** Ruled
out by measurement: the proxy (`recentRelayFailures: []`, no `gitConfigConflicts`), git itself
(one `send-pack` under `GIT_TRACE=1`), payload size and chunking (it reproduced on a one-file
commit, which is what killed the obvious `http.postBuffer` theory, since this repo pushes 10 MB
carousels), and `--set-upstream` (a new ref with `-u` is clean). Something above git runs the
command twice.

So the fix is to the OUTCOME. `push.sh` pushes, then compares the remote ref to the commit it
pushed, and exits 0 if and only if they match. **A push that did NOT land still fails, loudly.**
This is `guards_local --verdict`'s shape for the same reason: a stream that cannot be read
reliably is replaced by a question about state.

An earlier attempt at this committed `http.version` and `http.postBuffer` with a confident
explanation that the next push falsified. A wrong explanation in this file is worse than none,
because the next session inherits it and stops looking.
