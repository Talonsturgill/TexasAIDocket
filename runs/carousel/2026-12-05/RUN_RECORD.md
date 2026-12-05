# Run record, December 5th, 2026

Effort at wake: `medium`. The repository setting carries `high`, so that setting did not take in this session.

Run date note: the trigger fired at 05:04 UTC, which is 23:04 on December 4th in Chicago. The run is dated December 5th, the scheduled day, as the previous runs were. The December 4th run is on `main`, so the orphan check had nothing to land. December 5th is a Saturday and no roundup entry exists for `weekly-2026-12-04`, so this run builds the catch up roundup at the end.

## Wake

- Hooks wired with `core.hooksPath .githooks`; every commit printed `ownership: OK`. The wake time `guards_local --fast --only Ownership` sat in a full site rebuild and was stopped once the hooks had proved themselves on commits, as on December 2nd to 4th.
- `docket_build.py --validate` clean at wake. `ownership_check.py --self-test` passed. `arsenal.py --check` was stale at wake; regenerated and committed in the `upgrade` lane.
- The engine bootstrap was run late, at Phase 10.5, when the first render found no Python playwright. It installed cleanly and every render after it worked.
- Social preflight: `read users` answered on the basic plan. Profile `default` carries Facebook Page 113073681274871 and LinkedIn organization 78748279, every connected account reads `reauth_required` false, the Facebook pin is the bound Page and the LinkedIn pin is the bound organization. `connected`: Threads, Bluesky, Pinterest (board "Texas AI Docket") and Telegram connected, Discord not connected. The remote social state branch initialised (exit 0).
- Weekly feedback: `talonsturgill/social-content-feedback` attached read only, `read_social_feedback.py` returned `[]`, so no experiment this week.
- Craft refresh: trimmed to the instincts list, no web searches spent on it, because the record's worklist and a Saturday roundup carry the budget. Stated so it is a choice.

## Earlier scheduled posts

The durable state lists every December 4th destination as UNKNOWN with no request id recorded. Upload-Post history read this run shows each one published: LinkedIn document, Instagram Reel, Facebook Reel, YouTube Short, TikTok photos, X main post, X extra 1, Threads, Bluesky (one failed attempt at 15:00 UTC, then a success at 16:06 UTC), Telegram and Pinterest. Nothing was re-posted. No destination in the state reads SCHEDULED. No `weekly-2026-12-04` entry exists, so the December 4th roundup firing left nothing in the state either.
