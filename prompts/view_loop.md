# THE VIEW LOOP (owner, December 3rd, 2026: view driven development)

Every night this run reads how every Texas post is doing on every platform and leans the next
edition, a little, toward what reaches people. It is a tie-break and a craft emphasis. It never
blocks the run and never outranks a fact, a source, a quality gate, the schedule, the X cap, the
thirty day rule, the tone or opening rotations, or any owner rule in this file's sibling prompts.

## At wake

From the repository root, after the checkout and before any story research:

    python3 scripts/view_loop.py directive --brand BRAND --out out/views
    nohup python3 scripts/view_loop.py refresh --brand BRAND > out/views/refresh.log 2>&1 &

`BRAND` is `dispatch` in TexasAIDispatch and `docket` in TexasAIDocket. The first command writes
`out/views/directive.json` (labels only) and `out/views/scorecard.md` (numbers, private). The second
live-reads this brand's young posts and its posts at milestone ages in the background, at a pace
inside the provider's limit, and each read stores a dated snapshot with Upload-Post. That snapshot
history is what tomorrow's scorecard compares ages against. Do not wait for it. Neither command
ever stops the run. If either prints an error, carry on. A directive whose `confidence` is `none`
means work exactly as before.

## What the directive asks

- `explore_today` true: an exploration day, about one in four. Do not lean on the directive
  today. Between two candidates that are otherwise equal, take the one outside `lean_topics`, so
  the loop keeps learning about stories it has not tried.
- `lean_topics` and `avoid_topics`: a tie-break at story selection, between candidates that already
  pass every gate. Never take a weaker, older, thinner, less filmable or repeated story for it.
- `lean_opening` (`question` or `statement`): when the opening menu and its exclusions allow it,
  the hook line takes that form. The rotation and the anti-template law still win.
- `hold_platforms`: the platforms where the posts that keep viewers watching longest are the ones
  that reach the most people. When it names a platform this brand posts video to, hold is the
  craft priority for the opening. The first frame shows something already happening, the hook's
  question stays open until the turn and is not answered in the first act, and every line in the
  first third would be missed if cut.
- `length_watch`: advisory, for the owner. `short_band_trailing` means films under sixty seconds are
  reaching fewer people than the longer films did, `short_band_leading` the reverse. The length band
  is the owner's rule of November 30th. Do not change it. Report the label in the last message.

## What stays private

This repository is public. In the run's public record, PR body or archive, write at most one line,
`view_loop: <confidence>, explore <true|false>, applied <labels or none>`. Never copy the
scorecard's numbers, views, rates, post IDs or rankings into records, prompts, PRs, captions,
worker packets or the email draft. `out/` is gitignored and stays the only place they live.

## The last message

Add one line: the directive's labels, and the last line of `out/views/refresh.log` if it exists.
