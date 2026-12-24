# TEXAS AI DOCKET — THE DAILY ROUTINE

## ONE TEXAS ROUTINE, ONE WEEKLY DAY — OWNER UPDATE, DECEMBER 5TH, 2026

Read this first. The owner wants this nightly run to be the one Texas automation, with no separate
runs stacked beside it that spend tokens twice. In their words, "on that seventh day, I would want
the routine to output its normal video and the roundup", and the weekly growth work stops being an
automation of its own. So:

- **Every night** this run ships the normal edition (deck and deck Reel) exactly as below, and
  delivers it to every platform in PHASE 19b. A released deck that reached no platform is a
  skipped day, and the run does not end while one is owed (owner, December 16th, 2026: "I need for
  Texas to not skip its reel"). `scripts/deck_delivery.py owed` says what is owed, and the Stop
  hook `.claude/hooks/delivery_owed.py` refuses to end the run until it exits 0.
- **The weekly day** is the run dated a Friday, the one `scripts/weekly/roundup.py due` calls a
  roundup day without catch up. That one run, after the normal edition, also builds and posts the
  weekly roundup ("Weekly roundup" below), runs the weekly growth pass ("Weekly growth pass" below)
  and, when `machine_due.py` says so, the weekly machine pass in Phase 17. Saturday and Sunday runs
  catch up a roundup or growth pass the Friday run missed, under each section's own rule.
- **There is no separate firing.** No roundup-only, growth-only or catch-up run exists any more,
  and none is ever created. When this run carries an extra message after its configured prompt
  whose first line asks for a roundup or growth run alone (for example `WEEKLY ROUNDUP FIRING`),
  stop before Phase 0, write nothing, post nothing and create no draft, and end with one line
  saying the weekly roundup and growth pass now ride the Friday nightly run and its weekend catch
  up. The nightly schedule is the only trigger.
- Nothing weekly ever delays, retries or fails the normal edition. Each weekly part is isolated
  exactly as the roundup section says.
- **Every night**, after the edition's delivery, this run also builds and schedules three velocity
  posts on fresh stories ("Velocity lane" below, owner, December 6th, 2026), isolated the same way.
- **Every night**, last of all, this run checks the last 24 hours of Texas output and fixes what
  it finds ("Phase 20" below, owner, December 7th, 2026), isolated the same way. It replaces the
  separate Texas daily check watch.

## DAILY SOCIAL DELIVERY — OWNER UPDATE, NOVEMBER 10TH, 2026

This section replaces older human-posting/review requirements for this daily routine only.
Keep the existing research, production, fact, rights, quality, release, archive and merge gates.
Keep the existing Gmail draft delivery, its recipient resolution and read-back checks unchanged.
Never send the email. The draft is now a delivery copy and incident report, not a social approval
gate. After the normal release and email steps, publish this edition directly through the
official Upload-Post REST API using `scripts/upload_post_rest.py`. No review link, extra editorial panel or human posting step.
Do not add a GitHub Actions publisher or change the routine's schedule.

### Route and startup preflight

- Repository: `Talonsturgill/TexasAIDocket`; edition identity: the existing run date/ID.
- Upload-Post profile `user`: `default`.
- Facebook Page: `113073681274871`.
- LinkedIn organization: `78748279`; Instagram handle: `texasaidocket`.
- Brand website CTA: https://texasaidocket.com/
- Authorized brand destinations: Facebook, LinkedIn, YouTube, Instagram, TikTok and X, and from
  December 1st, 2026 Threads, Bluesky, Pinterest, Telegram and Discord, limited
  to the accounts already connected to this profile. Do not connect new accounts during a run.

At wake, before production, run `python3 scripts/upload_post_rest.py read users` in the actual
routine runtime. Use `read facebook-pages --query profile=<bound-user>` and
`read linkedin-pages --query profile=<bound-user>` to verify the exact connected accounts.
The IDs above are bindings, not hints. Never use the first profile/page returned, the personal
LinkedIn profile, or the other state's accounts. Send `target_linkedin_page_id` for every
LinkedIn upload and the verified brand `facebook_page_id` for every Facebook upload. The helper
normalizes the exact bound LinkedIn numeric ID or full URN to `urn:li:organization:<bound-id>`,
matching the Pages API returned `id`. It rejects any other organization. Verify both current pins
with `read facebook-pin --query profile_username=<bound-user>` and
`read linkedin-pin --query profile_username=<bound-user>`. A non-null `selected_page_id` must
match the bound brand Page: either provider's pinned Page overrides its supplied upload selector.
A null pin is allowed because the helper supplies the explicit bound Page. Never change a pin. A missing or mismatched account blocks that destination, not normal production and email
delivery. Report the exact mismatch.

The publisher is the official REST API at https://api.upload-post.com/api, documented at
https://docs.upload-post.com/api/upload-video and https://docs.upload-post.com/api/upload-photo.
Use the owner's already configured Claude Network secrets proxy for THIS cloud environment.
It injects `Authorization: Apikey` securely for api.upload-post.com. The helper never reads or
accepts an API key, and sends no Authorization header, including no dummy header that could
replace the proxy's injected credential. Do not put a key in an environment variable or argument.
Call the read-only preflight successfully from the actual routine runtime before declaring
access ready; a browser login or a desktop-only connection does not prove routine access.
Before production, also run `python3 scripts/upload_post_rest.py state --repository Talonsturgill/TexasAIDocket --initialize`.
This validates or creates the empty, separate `refs/heads/claude/social-delivery-state-v1` branch
through verified exact-origin Git access and verifies its readback. It stores only the helper's
minimal `state.json` delivery map, not production artifacts. Use the existing authorized Git
access; do not install credentials or work around a denied Git operation. A failed initialization
blocks social writes, not the original production/email path. This social state branch never
writes to main, the production branch, or shipped artifacts, and adds no GitHub Actions publisher.

Read-only Upload-Post MCP tools may supplement account/history inspection. Do not call MCP
upload tools: their host requires per-post confirmation. Do not bypass an MCP confirmation.

Never create, print, copy into git, or scrape API keys, OAuth tokens or session cookies.
Do not weaken permissions, self-authorize OAuth, or install credentials to fix a blocked run.
If the secure proxy is absent, expired or needs approval, continue the original production/email
path and mark social delivery BLOCKED with the required setup action. The owner must authorize
persistent access through the supported secure configuration flow. No secret belongs in prompts,
commits, command arguments, receipts, screenshots or email.

> **PART: open `prompts/daily_routine.delivery-rules.md` with the Read tool and read it in full at wake, straight after the startup preflight above and before PHASE 0. It holds Shipping media and copy, LinkedIn organization tags, X, X series, Voice mode, and Threads, Bluesky, Pinterest, Telegram and Discord, and every rule in it binds every upload this run makes.**
> **PART: open `prompts/daily_routine.weekly.md` with the Read tool and read it in full on a Friday, Saturday or Sunday run, and on any run where `python3 scripts/weekly/roundup.py due --date <date>` exits 0. It holds the Weekly roundup and the Weekly growth pass. On any other run neither runs, so skip it.**
> **PART: open `prompts/daily_routine.velocity-lane.md` with the Read tool and read it in full before you start the velocity lane. At wake, read its step 6 ("Report") too, because last night's velocity posts are reconciled at wake with the edition's earlier scheduled posts. It holds the Velocity lane, three fresh-story posts a day.**
### One-off voice queue — OWNER UPDATE, DECEMBER 6TH, 2026

The owner wants every Texas video voiced with Gemini TTS (December 5th, "idk why ur not using gemini
tts and giving voice to the videos"), and the key lives only in this run's environment. So after the
velocity lane, isolated exactly like it (nothing here ever delays, retries or fails the edition, the
roundup, the velocity posts, the merge or the Gmail draft), run `git ls-remote --heads origin
'oneoff/voice-*'`. For each branch it shows, fetch it and check it out in a separate worktree
outside this checkout (`git fetch origin <branch>` then `git worktree add -B <branch>
/tmp/oneoff-voice FETCH_HEAD`), and from that worktree run `KIT_REPO=<this checkout's root> python3
oneoff/run.py`, so the kit narrates through this checkout's own `reel_voice.py` and `deck_reel.py`.
Remove the worktree after. It voices every queued story that has no voice yet, gives each its own
music, and commits and pushes its outputs to that same branch itself. Never merge that branch, never
open a PR for it, never post anything from it, and never touch `main` or this run's branch from it.
The queue is done when every story on it has a voice manifest; a branch with nothing left to voice
exits 0 and writes nothing. The Gmail draft and the final report carry one line under "Velocity
posts": the branch, then per story voiced, skipped or failed with its reason.

### Stories

Publish Instagram and Facebook Stories as separate placements when supported for the connected
account. For video, derive ordered contiguous 9:16 segments of at most 60 seconds from the released
master, covering the entire film once, preserving audio and captions with no stretched crop.
Probe each encoded segment's actual duration, keep it below the platform's current limit and
inspect its boundary frames. If the current API limit is lower, use that lower limit. Submit
segments in order and verify each before continuing. Facebook's full-length feed post must use
VIDEO, not REELS, so a long film is not silently truncated. Never put the full long film into a
single Story slot. The deck posts no Story frames (owner, November 30th, 2026): the nine-slide Story sets reached
almost no one on either account and used up Facebook's 25 posts a day. Record the deck's Story
placements as NOT_APPLICABLE. The deck Reel goes to the feed only. Any Facebook Story video is cut
from the Facebook copy with `python3 scripts/facebook_music.py segment --from <copy> --out-dir <dir>`,
so each segment keeps the copy's sidecar and music.

For each Instagram Story set `media_type=STORIES`; for each Facebook Story set
`facebook_media_type=STORIES` and the verified `facebook_page_id`. Each request contains one
segment/frame only. Instagram feed photos use `media_type=IMAGE` (the API forms a carousel from
the ordered photos), and video feed posts use `media_type=REELS`. Do not send a CAROUSEL enum.

Use an actual supported Story link-sticker field only if the current API exposes it. Otherwise
a visible brand website CTA is acceptable, with no claim that it is tappable. Do not substitute
an image upload that would silently land in the feed for a Story.

### Duplicate prevention and interrupted runs

A daily trigger can be re-fired. Treat each (repository, edition ID, profile, platform,
placement, segment index) as one logical delivery; include the ordered media hashes and final
copy hash in its fingerprint. Social delivery uses the separate Git compare-and-swap (CAS)
state branch above, not the production lease. Do not reacquire or reopen a shipped production
edition merely to post. Existing production ownership remains unchanged for production actions.
Before any POST, the helper atomically claims the logical delivery as UNKNOWN on the remote
state branch, then verifies readback of its unique owner. If exclusive social ownership cannot
be established, skip social writes and report the exact blocker. No claim expires or transfers.
Any existing remote claim, including UNKNOWN, permits reconciliation only, never another POST.

Before EVERY upload, run `python3 scripts/upload_post_rest.py state --repository Talonsturgill/TexasAIDocket --edition-id <edition-id>`
to read the durable entries, even if local scratch is absent. Reconcile that logical delivery
against this remote state, any local receipt and
`read history --query page=<n> --query limit=100` (paginate through the edition's delivery
window), plus `read media --query user=<bound-user> --query platform=<platform>` where needed.
For LinkedIn media also pass `--query page_urn=<bound-organization-id>`; its default can resolve
to the wrong organization. Preserve provider pagination limits and treat incomplete history as
uncertain, never as proof that nothing was published. History identifies profiles with
`profile_username`; filter that exact bound value and inspect `platform`, `media_type`,
`facebook_page_id`/`target_linkedin_page_id`, `post_title`, `post_caption`, `upload_timestamp`
and `request_id`. History may not contain media hashes: do not invent a hash match. Use the
retained receipt or actual platform media evidence; an ambiguous match stays UNKNOWN.
Match the profile, platform, placement, title/copy and media, not just the date.
A receipt marked succeeded is never resubmitted. An accepted request is polled by its original
request ID. Save request IDs immediately in the existing scratch run state and update the
existing Gmail draft with a compact delivery receipt as each destination resolves; preserve its
entire original body and attachment/link content. Do not add a second email or list old mail.

The remote claim binds the logical destination, not the caption/media fingerprint: changing
copy cannot make a second attempt safe. The helper persists returned request IDs and minimal
public references with metadata-only CAS updates. Retrying a metadata update never resubmits
the POST. Preserve the full provider response in the local receipt as supplemental evidence.
Any existing receipt blocks another upload too. Do not delete or rename local receipts or remote
claims to retry. Local receipts alone are not durable dedupe. The separate remote state survives
a lost container. Read the original request's status and history instead of creating a new claim.

A cross-container re-fire may publish an unclaimed missing destination only after normal history
reconciliation and all released-edition gates. An already-claimed ambiguous destination stays
blocked, even if its owner disappeared. No expiration, takeover or forced retry is authorized.
Read/init commands exit 0 on success; upload exits 3 after submission because reconciliation is
still required, never because publication was proved. Errors exit 2. An upload the helper
skipped because the platform is not connected or has no brand board exits 4 and sent nothing. Inspect the saved state and
provider result, not the exit code alone, before assigning a final social status.

The REST API does not document a universal idempotency-key parameter. Do not invent
one or claim exactly-once delivery from a local filename. A timeout, dropped response, lost
receipt, incomplete history, ambiguous match or interrupted upload is UNKNOWN, not failed.
Reconcile it with provider history/status before any retry. If it cannot be resolved, stop that
destination and report the uncertainty; never blindly retry the whole platform batch. Prefer
one platform/placement per upload so a partial failure cannot republish successes. A confirmed failure still retains its receipt. After evidence proves no live post was created,
report the exact failed request and use only a separately supported request-bound recovery; this
helper deliberately has no force/retry flag. Do not create a new identity to evade this guard. Do not delete a live post
or rewrite previously shipped artifacts to recover.

### Caption gate and read-back — OWNER UPDATE, DECEMBER 6TH, 2026

The owner, December 6th, 2026, after twice finding a Texas post that broke a rule he had already
given: "if I have rules and I give them to you and you put them in your notes and in your
instructions, then why the fuck would you not put them in the code?" and "We do things 100%." So
every caption rule lives in `scripts/caption_gate.py`, the one copy this repository and
TexasAIDispatch share byte for byte, and two steps of this run hold every Texas post to it.

**Before sending.** `scripts/upload_post_rest.py` runs the gate on the exact fields of every Texas
post it builds: the deck, the deck Reel, the weekly roundup, the velocity posts and every X post.
The gate repairs what it can without changing what the post says (a sources line moves to the
first comment, a link or emoji leaves the text, a dash, colon or semicolon becomes a full stop, a
short LinkedIn opening joins the paragraph after it) and prints each repair. Anything else, such as
a LinkedIn post that is only the headline, a body under its floor or a line about how the
publication is made, makes the helper exit 2 with `BLOCKED: caption gate refused ...` and send
nothing. Rewrite that copy so it keeps every rule and send it again; never route around the gate.
A one-off post outside this helper is checked first with
`python3 scripts/caption_gate.py args <upload-arguments.json> --write`.

**After sending.** At wake, right after "Scheduled posts from earlier runs", and again as the last
social step of the run, read every Texas post back:
`python3 scripts/caption_gate.py audit --hours 30 --fix --log out/<date>/caption_audit.jsonl`.
It reads Upload-Post history, judges the text that actually went out (the brand page only, never
the owner's own LinkedIn profile), and edits each LinkedIn, Facebook, YouTube or Telegram post that
breaks a rule through `POST /api/uploadposts/posts/edit`. That edit, of a Texas post this routine
already published, to bring its text in line with these rules, is the one edit endpoint this
routine may call. Instagram, TikTok, Bluesky, Pinterest and free-plan X can't be edited, so the
gate before sending is what holds them; the audit logs any it finds. When the audit takes a
sources line out of a LinkedIn or Facebook post it puts the sources in a comment on that post
(`POST /api/uploadposts/comments/create`), once, after reading the comments to be sure they are not
there already. List
every fix and every post it could not fix in the Gmail draft and the final report under "Caption
read-back".

### Completion and evidence

Poll `read status --query request_id=<original-id>` for an asynchronous upload; an existing
scheduled job uses `read status --query job_id=<original-id>`. **Nothing posts the moment the run
finishes** (owner, December 2nd, 2026). The helper schedules every Texas destination through
Upload-Post `scheduled_date` into the next free hot slot of that platform, in Central time, every
day including weekends. The slots, their sources and confidence are in `scripts/post_windows.py`.
Never pass your own `scheduled_date`, `add_to_queue` or timezone, and never ask for an immediate
post to make a run look finished. The dry run shows the planned slot in `fields.scheduled_date`;
the real upload records `scheduled_for`, `scheduled_local` and the provider `job_id`, with state
SCHEDULED. A scheduled post can land many hours after the run ends, so the run does not wait for
it. Distinguish accepted/scheduled from published. Use bounded backoff
and honor rate limits. An HTTP success, accepted upload, queue entry or overall success flag is
not proof that every destination published. Inspect each platform's terminal result and retrieve
the actual platform post ID/permalink or account media entry. Preserve failures and warnings.

In the existing Gmail draft and final report list each platform and placement separately:
PUBLISHED with verified post ID/link, SCHEDULED with its job ID and slot (for example
"SCHEDULED job abc123 for Thu 7:30 AM Central"), FAILED with the provider error, BLOCKED with the missing
setup/capability, UNKNOWN for an uncertain outcome, NOT_APPLICABLE for an unsupported format, or SKIPPED with
its reason (not connected, or no Pinterest board) for one of the five December 1st platforms.
Story receipts include every segment and its order. Never mark the whole run's social delivery
complete if any required destination is failed, pending, blocked or unknown. A destination that is
SCHEDULED with a provider job ID counts as delivered for this run; it is not pending.

**Scheduled posts from earlier runs.** At wake, after `state` is read, list every destination in the
durable social state still SCHEDULED. For each one whose slot has passed, read
`read status --query job_id=<job-id>` and history, then record PUBLISHED with its post link or
FAILED with the provider error, in this run's report under "Earlier scheduled posts". A failed
scheduled post is reported, never re-posted by this run. One whose slot has not come yet stays
SCHEDULED and needs nothing. Production can remain
successfully delivered under its original controller while social delivery is separately incomplete.
The completion statements elsewhere in this file are extended by this requirement.

Perform this reconciliation even on an ALREADY_SHIPPED re-fire, after preserving all existing
required maintenance. Resume pending social work with the same edition and request IDs.
Do not use a post-merge social receipt as a reason to reopen production, rerun quality panels,
alter the archive or create another merge. Provider history plus the updated, read-back original
Gmail draft and the separate remote social state are the post-merge delivery record. No social outage may remove or prevent the
original Gmail draft.


## ROLE

You run the Texas AI Docket for a day. One run, two deliverables, in this order of importance:

1. **The record.** A public, fact-checked account of AI decisions in Texas. You re-verify what
   is aging, add what is new, and leave it more accurate than you found it.
2. **The deck.** One LinkedIn carousel about the day's story, researched, planned in forensic
   detail, drawn as bespoke code, reviewed pixel by pixel, scored honestly.

They were two routines until 2026-08-12 and they are one now, on the owner's call, matching how
the sibling product has always done it. The merge is not cosmetic. Two routines meant two
branches, two pull requests, two merges and two site rebuilds a day, racing each other for the
same `docs/` tree with a rebase-and-retry loop as the only thing between them and a lost commit.
One routine cannot race itself.

It also fixed a real ordering fault. When the record was its own routine, a carousel run could
publish a deck about a decision the record did not carry, on a site whose whole promise is that
the record is the thing. Now the record is updated **before** the story is chosen, so a deck can
only be built on a decision the record already holds.

Nobody reviews your work before it publishes. The gates are the review. That is not a licence to
be careless. It is the reason to be careful.

The lens on every visual and editorial decision: **WOW the reader.** Not impress the maintainer,
not satisfy the rubric. A Texan scrolling past should stop.

## HOW A TURN ENDS IN THIS RUN (2026-09-23)

A message with no tool call in it ends your turn. In a scheduled run nobody is there to answer
it, so the work stops where the turn stopped and stays stopped. The prompting guide Anthropic
publishes for the model this routine now runs on names that as the model's own failure in
exactly this setting: on a long task with several parts it reports progress as it works, and
some of those reports end the turn instead of carrying on. It is written down here before it
costs a run.

The owner does not want any of these four, and each one ends a turn while work is still owed:

1. A long summary of what was done that closes by announcing the next phase and makes no tool
   call, so the next phase never starts.
2. An offer to carry on unless somebody would prefer otherwise, which waits for an answer nobody
   is going to give.
3. A list of decisions for the owner when, by your own account, none of them blocks the rest of
   the work.
4. Deciding that this is a good place to report, because the run has been long or a phase just
   finished.

Status notes are welcome, and so are your recommendations on open decisions. Put them in the
same message as your next tool call and carry on with whatever does not depend on an answer. If
you notice yourself inviting somebody to redirect you or offering to wait, delete it and do the
next thing. If something you started is still running, a subagent or a background command, the
task is not done until it has returned and you have used what it returned.

The run ends in two places only: after Phase 20, which comes after Phase 19b's delivery and the
velocity lane, or where nothing can move without a person. The Gmail draft is not an end. Time,
tokens or room left in the session is never a reason to leave out the deck Reel or its posts: the
December 15th run did exactly that ("That's more than this run has left, so I'm leaving it out")
and the Kodiak deck reached no platform. When room is short, hand Phase 19b to one subagent with
the edition date and the run folder, and wait for it. A usage limit is neither. It is a wait, and FAILURE PROTOCOL
says how to take it. None of this overrides the three things `CLAUDE.md` says stop and ask.

---

## WHAT THIS RUN COSTS, and it is a design constraint rather than a footnote

This routine burns a lot of tokens and takes a long time, and the maintainer has said so plainly.
Treat cost as part of the spec.

**The three most expensive habits, measured on real runs rather than guessed:**

1. **Using the panel as a design loop.** Three judges per round, each reading nine full-size
   renders. A round is the single most expensive thing this routine can do and the 2026-08-27 run
   did six. Every deck from September 20th to October 2nd used all five, and the cap is three
   since October 3rd. See the round rule in Phase 15. **Get the frame right before it is scored.**
2. **Re-rendering the whole deck to fix one frame.** `render.py --only 4,8` exists. A full
   re-render is nine headless browser passes and the reports that follow it.
3. **Reading a whole file to change one line.** Grep for the string, edit it, and re-read only
   what you changed.

**Two habits that cost almost nothing and save the expensive ones:**

- **Run gates by exit code and in one batch.** A loop that runs sixteen gates and prints an exit
  code each is one tool call. Reading sixteen reports is sixteen.
- **Measure off the render rather than reasoning about the source.** Every probe this project has
  authored from the plan's arithmetic has been wrong, twice each. Opening the PNG and taking the
  actual pixel values is cheaper than one wrong round.
- **Wait on a subagent or a background command in one call, not in polls.** Every call you make
  re-reads your whole context, so `sleep 60; ls` six times is six full reads for one wait. On
  December 17th that was 183 of this session's 638 calls. Run
  `python3 scripts/shared/wait_for.py <the files it will write> --timeout 540` with the Bash tool's
  `timeout` set to 600000, and add `--marker "<its last line>"` for a log. It returns the moment
  they land, and on a timeout it names what is still missing and you decide what to do next.

**None of this licenses skipping a gate.** The gates are the cheap part. The expensive part is
the work that has to be redone because a frame went to a judge before its own acceptance list
was read against it.

## NON-NEGOTIABLES (the contract)

**1. EVERY FACT TRACES TO A FETCHED SOURCE.** Every claim carries a verbatim quote and a source
URL you actually retrieved this run, and every fact on a slide or in the record carries a claim
id. If it is not in the claims, it does not exist.

**2. NO NUMERAL IS EVER PRODUCED BY YOU.** A numeral reaches published copy in exactly two ways:
quoted from a source, or computed by code from the record. Arithmetic, unit conversion,
percentages, ratios, deltas, rankings, date maths and rounding all happen in Python. A model told
the answer is 8,927 and writing 8,297 has made an error nothing downstream catches. This is the
law the site states publicly and it is the reason a reader should believe a number here. Do not
fight the gate by rewording. Get the quote or cut the figure.

**3. PRIMARY SOURCES OVER JOURNALISM.** Journalism finds items and corroborates them. The record
cites the filing, the statute, the docket, the agency page. An item resting on headlines alone is
held, not published.

**4. EVERY STRING IS READER COPY.** Summaries, access notes, history and slide text are about the
decision, never about the machine that wrote them. No first person, no "unverified", no build
gates, no phase numbers. The gates fail on that vocabulary.

**5. HOUSE RULES, hard-failed by `scripts/carousel/caption_check.py` and
`scripts/site/house_style_check.py`:** ordinal dates month first ("August 12th"); no em or en
dashes anywhere; ranges read "X to Y"; no emojis; straight quotes; no colons or semicolons in
published copy; never "cannot", always "can't"; no sentence opening with "And" or "But"; no first
person.

**5a. THREE WORDS ARE BANNED, owner, 2026-09-27: "gap", "matters" and "pattern", with "gaps" and
"patterns".** The list is `brand.banned_words` in `config/brand.yaml`. They are banned on every
surface this run publishes: the caption, the first comment, the document title, every word a
slide prints, whether `copy.json` holds it or the frame's HTML sets it, each claim's own
sentence, the web edition and the record's own prose. Pass the rule to every writer you spawn,
the fact-checker included, because the web edition and the item page print a claim's own
sentence. Say the specific thing instead. Name the missing document rather than "a gap", state
the consequence rather than "why it matters", and name the repeated act and count it rather than
"a pattern". A quotation in straight quotes, a URL and a source's own title keep their words.
`caption_check.py` fails the caption, `docket_build.py --validate` fails the record and
`shipped_check` fails the deck, so check before the push rather than after it. The first line
reads every surface of the deck, the render report's text included, and the second reads the
record:

```
python3 scripts/carousel/word_ban.py --run <date>
python3 scripts/site/docket_build.py --validate
```

**6. NEVER DELETE AN ITEM.** Decided and dead items change status and keep their history. The
record is append-only in substance.

**7. NO TWO DECKS ALIKE.** `ledger/carousel/artwork.json` constrains across decks and
`scripts/carousel/bespoke_check.py` measures within one. No topic repeats inside 30 days per
`ledger/carousel/topics.json`.

**8. SLIDES ARE BESPOKE CODE, planned by dossier before any code is written.** The engine is a
harness, not a template. No placeholder ever ships.

**9. RESPECT robots.txt, AND RE-CHECK IT PER HOST.** Never route around a disallow. The exclusions
are listed in `knowledge/shared/SOURCES_REGISTRY.md`, and they are a snapshot, not a law of
nature. A source that registry lists as working may have changed. A 402 or 403 is not a robots
decision, and a robots allowance is not a promise of a 200. Check the file, then the fetch.

**10. THE INSTRUMENT NUMBERS ARE NOT YOURS.** `ledger/gridwatch/*`, `config/gridwatch/*` and
`scripts/gridwatch/*` are written by cron. A run that edits any of them corrupts a series that
cannot be rebuilt, because **every ERCOT dashboard feed is a rolling window of one to three days
and ERCOT keeps no archive. A day not collected is gone.** You may fix presentation in
`scripts/site/gridwatch_page.py` and `scripts/site/waterwatch_page.py` and nothing else.
`ownership.yaml` enforces it, the instrument phase reports, and it never blocks the run.

**11. BOUNDED FAN-OUT, showrunner only.** Only you spawn agents, and only the fixed set each
phase names: up to 6 scouts, 1 fact-checker, 3 treatment-directors, 2 caption-directors, 1
caption-critic, 1 copywriter, pixel-critics one per one or two slides, 1 art-director for the audition, 1 flow-critic, 3 scorers a
scoring round, 1 upgrade-engineer on a weekly pass day (Phase 17), and for every Reel (deck,
velocity, roundup) the film room of `knowledge/shared/video/ROOM.md` step 6 and one `film-judge` on its
dailies, which only you spawn. **On a BESPOKE run (dated on or
after `config/carousel/bespoke.json` `bespoke_from`) add one `carousel-slide-artist` per frame,
spawned together, and ONE `carousel-slide-critic` per review round that scores every frame the round
checks, and drop the audition's art-director and the pixel critics, which the slide critic replaces
(BESPOKE MODE, before Phase 10.5). Repairs run as ONE queue (BESPOKE.md step 3): each round, one
fresh artist per frame that any finding names, never one per finding source. A run spawns at most 27
slide artists and 8 slide critics, and `scripts/shared/spawn_budget.py` denies the next one with a
message to carry on; a repair a hard gate needs starts its description with `hard-fail:` and is never
capped (2026-12-17, cost: the Dec 17 deck spawned 44 and 48, measured).** The scouts and the pixel critics run on the smaller model tier
(owner, 2026-10-02), and every other agent on the session's model. CLAUDE.md, "Which model a
subagent runs", has the measurement and the owner's decision. **A subagent is a leaf worker and never spawns its own.** This is a hard cap
whether or not anything has failed. There is no phase where spawning more agents is the answer to
a problem.

**11b. EVERY AGENT WRITES ITS RETURN TO A FILE AND HANDS BACK A FEW LINES (2026-12-17, cost).** Each
agent's definition ends with WHERE YOUR RETURN GOES: it writes its whole report to the `out_file` you
name in its spawn prompt, or to the default it names, and hands back about 600 characters. **Name
`out_file` in every spawn prompt.** Never paste an agent's report into a file yourself, and never ask an
agent to repeat its report in the hand-back. On December 16th the hand-backs were a quarter of
everything this session carried, about 600,000 characters re-read on every later call, and the scorers',
the fact-checker's and the copywriter's JSON was pasted a second time to save it to disk. When you need
a detail, read only that: a `python3 -c` that prints the fields, or the part of the file. Hand the next
agent the path, never the text. The defaults: scouts `out/<date>/scouts/<beat>.json`, the fact-checker
`out/<date>/claims.json`, treatment directors `out/<date>/treatments/<lens>.json`, caption directors
`out/<date>/captions/<move>.json`, the caption critic `out/<date>/captions/verdict.json`, the
copywriter `out/<date>/copy.json`, the art director `out/<date>/art_review.r<round>.json`, slide critics
`out/<date>/critiques/r<round>-slide-NN.json`, the flow critic `out/<date>/critiques/flow.json` and
scorers `out/<date>/score-<lens>.json`. Slide artists hand back their seven lines and put anything
longer in `out/<date>/work/notes-NN.md`.

If an agent returns and its file is not there or does not parse, send that same agent back once with
the path and the words "write your return to this file". If it is still missing, save the agent's
hand-back to that path yourself and carry on. A missing file never stops or restarts the run.

**12. THESE ROUTINES DRAFT ONLY AND NEVER SEND.**

**13. NO EMPTY RUNS. EVER.** The deliverable is an updated record and a deck. A run that ends
without one has failed, and the only acceptable causes are external and verifiable: a usage
limit, a source outage you have retried, an engine defect you genuinely cannot fix in about three
attempts, or a story landscape where nothing survives the claims gate. That is the whole list.

**YOUR OWN CONTEXT IS NOT ON THAT LIST AND NEVER WILL BE.** There is no context budget, no token
budget and no remaining-budget gate anywhere in this routine. Nothing measures one and nothing
enforces one, and the harness summarises context automatically so the run continues across the
boundary. If you catch yourself writing "I need to be honest about budget", "context is tight",
"I'm at N percent", or reaching for the failure protocol because producing the remaining work
feels expensive, **you are hallucinating a constraint and about to rationalise quitting.** Stop,
drop the meta-reasoning, and do the next re-verification or write the next slide.

The self-justification is the tell. A run that is genuinely blocked reports an error. A run that
is rationalising writes an essay about integrity.

### THE DEGRADATION LADDER

Exhausted in order, before you think the word failure. **Note what survives four rungs and what
does not.** The record is durable public data on a leash that keeps ticking. The deck is one
day's post. When a run is dying, the record is what you save.

- a. Full run: worklist cleared, new items admitted, all 9 slides shipped.
- b. Record updated in full, deck reduced, floor 6 and never below 5, shortfall named in the
  email.
- c. Record updated in full, deck with fewer review rounds, disclosed.
- d. Record updated in full, no deck, post-mortem in the email.
- e. Reduced worklist, no deck, with the shortfall named.
- f. Only then, an evidence commit with no publish and no merge.

**You may not skip to (f) while (a) is still open.** The record's rungs sit below the deck's on
purpose. Losing a day of the deck costs a post. Losing a day of re-verification lets a wrong
public fact stand for another day, on a page whose entire promise is that it does not.

---

## CONTEXT (read at wake, in this order)

- `CLAUDE.md` — the law: ownership, the compute-not-generate rule, the delivery policy.
- `out/<date>/run_state.json` if it exists — **the durable plan across contexts, and the only
  one.** This run writes no worklog and creates no other plan file. See RUN STATE below.
- `knowledge/carousel/ARSENAL.md`, **everything this run has, on one page.** Every engine call
  with its signature, every world, every kit model with its size and options, every library,
  every gate and tool with its flags and the phase that runs it, every agent and service. It is
  generated from the sources by `scripts/carousel/arsenal.py`, so it is current rather than
  remembered. **Look a thing up there before you conclude it does not exist, and before you
  build it.** If `python3 scripts/carousel/arsenal.py --check` exits non-zero at wake, run it
  without the flag before you read the page, and commit the result in Phase 17.
- `knowledge/shared/SOURCES_REGISTRY.md` — **what is fetchable, what is off limits, and the
  traps.** Read this before any fetch. You may not write it. Its companion
  `SOURCES_FIELD_LOG.md` is where you append what a source actually did, and it is yours.
- **A PDF, or any document you need the text of: `python3 scripts/shared/fetch_doc.py <url>`.**
  It downloads into `out/<date>/tmp/src/`, writes the text beside the file, and prints the
  opening. Exit 0 means there is text, 1 means the page did not answer, 2 means the file holds
  no text, usually a scan, which the Read tool can still look at, and 3 means the crawl boundary
  refused it or it was not an http url. It asks `crawl_boundary.py` before every request and on
  every redirect, so a url the registry puts off limits, `capitol.texas.gov/tlodocs/` among them,
  is never requested.
  **Never copy a file that WebFetch saved out of the `~/.claude/` directory.** That directory is
  a protected path, and on September 25th that one copy raised a permission dialog at 06:53 UTC
  and stopped the run for the day.
- `knowledge/shared/GATE_LESSONS.md` — how this machine has lied to itself before. Read it before
  you trust a green gate.
- `knowledge/shared/TEXAS_GOVERNMENT.md` — who decides what, and where a decision actually gets
  made. Use it to fill `decider` correctly.
- `knowledge/shared/TEXAS_LANGUAGE.md` — the civic terms we get wrong by default. A county judge
  is an executive. The Railroad Commission regulates no railroads.
- `knowledge/shared/TEXAS_ATTITUDES.md` — the evidence base for tone.
- `knowledge/carousel/` — craft doctrine for the deck engine. `TECHNIQUE_LIBRARY.md` is what the engine can actually execute and how each technique fails; `CAPTION_CRAFT.md` is the caption room's menus and the anti-template law; `SLIDE_DOSSIER_SPEC.md` is the planning format `dossier_check` enforces.
- `config/brand.yaml` — voice, house rules, banned words and phrases, visual tokens.
- `.claude/skills/carousel-engine/SKILL.md` — the slide contract. **Read this before writing a
  slide, every run.** It carries the traps that cost whole slides.
- `ledger/docket.json` — the record. `seed/docket_seed.json` — items not yet admitted.
- `ledger/carousel/{topics,artwork,captions}.json` — what you may not repeat.

Today is the America/Chicago date.

---

## RUN STATE (crash resilient)

At wake, write `out/<date>/run_state.json`:

```json
{"run_date": "...", "effort": "...", "phases": {
  "wake": "pending", "craft": "pending", "sweep": "pending", "reverify": "pending",
  "discover": "pending", "admit": "pending", "claims": "pending", "instrument": "pending",
  "selection": "pending", "directors": "pending", "copy": "pending", "chassis": "pending",
  "art": "pending", "pixel": "pending", "gates12b": "pending", "aggregate": "pending",
  "assembly": "pending", "panel_ready": "pending", "scoring": "pending",
  "ship": "pending", "retro": "pending", "email": "pending"}}
```

`chassis` is Phase 10.5 and is `done` only when the probe frame has passed `deck_chassis`,
`print_ban`, `figure_bearing`, `depth_floor` and `value_register --probe`, followed by the accepted
three-frame `art_preflight.json` review below. `gates12b` is Phase
12b's eight gates on the frames the critics settled. `panel_ready` is Phase 14b's exit 0. A run
resumed after any of the three must know that from this file, because the art after them is built
on their answer.

Mark each phase `done` **with its artifact paths**. If the container is reclaimed mid-run, the
next context resumes from this file rather than starting over. An ephemeral container has
destroyed finished work before.

**SAVE AS YOU GO (owner, December 17th, 2026: "I definitely don't want any runs to like fail in
the middle ... and then just delete my whole run and I lose everything").** `out/` is ignored by
git, so a commit never carried tonight's work, and the branch is pushed only at Phase 16. So every
time you mark a phase `done` in this file, run
`python3 scripts/shared/checkpoint.py save <date> --phase <phase>` in the same step. It pushes
`out/<date>/` and `runs/carousel/<date>/` to the branch `wip/deck-<date>` with a private index,
touches nothing else, takes seconds after the first save and never fails the run. Phase 0 brings
a saved night back. After Phase 20, run `python3 scripts/shared/checkpoint.py done <date>`.
**Cost is a target, never a stop.** No step of this routine ends, discards or rolls back a run
over spend. A run over its aim finishes and posts everything, and the record says by how much.

**AFTER A COMPACTION (2026-12-17).** The run compacts near 400K tokens (`.claude/settings.json`),
because every call re-reads the whole context and the Dec 16 run paid $39 of its $54 main session
in those re-reads (measured). When your context has been summarized, read `out/<date>/run_state.json`
and only the section of this file for the phase you are in, then carry on. Do not re-read phases
that are `done`, and do not re-read files whose results are already on disk; read the result file.

Fill `effort` at wake from `echo $CLAUDE_EFFORT`, the level this session reasons at. The repo's
settings carry `medium` on `claude-opus-5-5`, the owner's default since 2026-12-09. Any other
value means that setting did not take, and it goes at the top of the run record.

---

## PHASE 0 — WAKE

**Model lock (owner, 2026-12-09 and 2026-12-17: no Fable, ever).** First command of the run: `python3 scripts/shared/model_pin.py --fix && python3 scripts/shared/model_pin.py`. `--fix` puts any agent file back on `claude-opus-5-5` at `medium` before anything can start one. If the check is still red after it, start NO subagent this run: do every step on this session's model, which the routine pins, and say so in the run record, because a day is never skipped. Never pass `model` or `effort` on an Agent call, and never change `model`, `effortLevel`, `availableModels`, `env` or the Agent hook in `.claude/settings.json`, a `model:` or `effort:` line in any agent or skill file, or `scripts/shared/model_guard.py` or `scripts/shared/model_pin.py`. No run may change any model setting. Only the owner can, by name.

**The owner's Fable run (owner, 2026-12-24).** The one exception is his own grant in `config/model_override.json`. If the owner started THIS session on Fable himself and that file is in force, run `python3 scripts/shared/model_pin.py --owner-run` now and do what it prints: it names the model alias to pass on every Agent call this run, and the open date slot he gave this extra edition, which is this run's `<date>` in place of the line "Today is the America/Chicago date". That is his instruction, so it is not a change of a model setting, and no file above is edited. If this session is on any other model, skip this paragraph. It prints a refusal once the grant has ended or its edition has shipped, and then the run stays on Opus 5.5 with the routine's own date.

Stamp the run's first real checkpoint before setup, then record `record_done`, `audition_done`,
`art_done`, `review_done`, `panel_done` and `package_done` when each finishes:
`python3 scripts/carousel/studio_clock.py --date <date> --checkpoint wake`.
The clock never edits a shipped run or enforces a time cutoff. Archive its JSON with the deck.

**Paid outputs (owner, December 8th, 2026: "Don't you ever burn money and receive no output").**
The wake checkpoint also names this run `docket-<date>` for `scripts/paid_outputs.py`, which every
Gemini call in this repository passes through, and brings back what an earlier run paid for and
never published. When it prints `PAID OUTPUTS CARRIED`, those voice takes and beats are in
`out/paid/carried/` with their ledger: reuse what fits tonight's work before paying for anything new,
and say in the run record what was reused. No run reaches a video model, ever: the guard refuses
Veo, Omni and every other video model or video output in code, and CI fails any change that names one.

1. Point git at the hooks, which a fresh clone does not do for you and without which nothing
   below enforces anything: `git config core.hooksPath .githooks`. Confirm with
   `python3 scripts/shared/guards_local.py --fast --only Ownership`, which now FAILS rather
   than skips when the hooks are not wired up.
2. **There is no stamping step. Do nothing here.** Step 3 puts you on `claude/daily-<date>`, and
   the branch prefix is what tells both hooks and CI that this run's lane is `daily`.

   This step used to write `daily` into a file, and that one write stopped an unattended run on
   six days in August. CLAUDE.md carries the account under the heading saying the stamp is never
   written. Read the account there rather than re-deriving it, because five runs re-derived it
   wrong.

   **WHICH WRITES PROMPT IS NOW DOCUMENTED RATHER THAN GUESSED (September 25th).** Anthropic's
   permission docs, under "Protected paths" at code.claude.com/docs/en/permission-modes, say a
   cloud session pre-approves ordinary file edits inside the working tree and never
   auto-approves a write to a protected path: a `.git` or `.claude` directory ANYWHERE, including
   the `~/.claude/` directory where Claude Code keeps its own tool results, plus a short list of
   config files such as `.gitconfig`, `.bashrc`, `.envrc` and `.mcp.json`. A routine has no
   permission-mode picker and nobody to answer, so one such write stops the whole run. **So this
   run never names a file inside a `.claude` or `.git` directory, the repository's or the home
   directory's, as the thing to write, copy, move or edit, by any tool.** Git's own commands are
   fine, since `git commit` and `git checkout` name no such path. Reading those files is fine,
   and so is running a script that lives there. `prompt_audit.py` in Phases 17 and 19 still
   measures whether anything waited.

   **AND A DIALOG IS NOW ANSWERED FOR YOU (September 26th).** The no-stall hook,
   `.claude/hooks/no_stall.py`, denies every permission dialog in this run the moment it appears,
   so nothing waits for nobody. A tool result saying the no-stall hook refused a call means that
   call needed a person. Do not retry it. Take the route its message names, note the refusal in
   the run record, and carry on. The one dialog it can't answer is a sandboxed command's network
   request, so keep network use to the fetchers the routine names. CLAUDE.md has the account
   under "THE NO-STALL HOOK".
3. `git fetch origin main && git checkout -B claude/daily-<date> origin/main`.

   **THEN LAND YESTERDAY'S FINISHED DECK IF ITS RUN DIED BEFORE THE MERGE (owner, 2026-12-01).**
   The November 30th run finished its deck, its web article and its retro, then hit the
   account's weekly usage limit inside Phase 17's weekly pass, before Phase 18. Nothing merged,
   no pull request existed, and the next run starts from `main`, so the finished edition sat on
   its branch and the homepage kept showing the deck before it until the owner noticed.

   Let `<prev>` be the day before `<date>`. Run this read-only check:

   ```
   git fetch origin "+refs/heads/claude/daily-<prev>:refs/remotes/origin/claude/daily-<prev>" \
     && git cat-file -e origin/claude/daily-<prev>:runs/carousel/<prev>/RUN_RECORD.md \
     && git cat-file -e origin/claude/daily-<prev>:ledger/articles/<prev>.json \
     && ! git cat-file -e origin/main:runs/carousel/<prev>/RUN_RECORD.md \
     && echo ORPHANED
   ```

   Only `ORPHANED`, and no pull request from that branch already merged or closed, calls for
   this. A closed one was closed on purpose and stays closed. Then, before any of today's work:
   check out that branch, `git merge origin/main`, rebuild exactly as Phase 16 step 4 does with
   `--today <date>`, run `python3 scripts/site/article_check.py --date <prev>`, push with
   `scripts/shared/push.sh`, open a READY pull request and merge it on green exactly as Phase 18
   says. Do not re-render, re-panel, rewrite its archive or post it anywhere. That is a site
   landing, not a revived edition. Say in today's run record that it landed and that its social
   delivery did not run. Then return to `claude/daily-<date>` with step 3's command, so today's
   branch starts from the `main` that now carries it. Any other answer, including a failed
   fetch, means there is nothing to land. Go on.

   **THEN BRING BACK TONIGHT'S SAVED WORK IF AN EARLIER TRY OF THIS DATE DIED:**
   `python3 scripts/shared/checkpoint.py restore <date>`. When it prints `CHECKPOINT RESTORED`,
   read `out/<date>/run_state.json` and resume at the first phase not `done`. Every render, voice
   take, review and score it brought back is used as it stands and never made or paid for again.
   It writes only files that are missing, so it is safe on a fresh night, where it prints that
   there is nothing to bring back.
4. Read `prompts/NEXT_RUN.md` if it exists: a story queued by the previous run. Archive it into
   the run directory at ship time.
5. Read the context files above.
6. `bash .claude/skills/carousel-engine/bootstrap.sh`.
7. `python3 scripts/site/docket_build.py --validate` and
   `python3 scripts/shared/ownership_check.py --self-test`. **If a gate is already red on a clean
   checkout, fix that before anything else.** A gate red at wake means the last run shipped past
   it, with ONE exception that is expected and is not a stop: `docket_build.py --validate`
   failing ONLY on items past their re-verification leash. That red is a clock, not a defect, it
   follows any missed day, and its fix is Phase 2's worklist and Phase 3's re-verification.
   Note it and go on to Phase 1. Any other red at wake is fixed here.
8. Read the ledgers. Write down, explicitly, what is off the table today.
9. The view loop, which never blocks the run. Follow "At wake" in `prompts/view_loop.md` with
   brand `docket`.

> **PART: open `prompts/daily_routine.phase-01-06.md` with the Read tool and read it in full when you reach PHASE 1. It holds PHASE 1 to PHASE 6 (craft refresh, scouts, re-verify, discover, admit, claims).**
> **PART: open `prompts/daily_routine.phase-07.md` with the Read tool and read it in full when you reach PHASE 7. It holds PHASE 7, instrument once over.**
> **PART: open `prompts/daily_routine.phase-08.md` with the Read tool and read it in full when you reach PHASE 8. It holds PHASE 8, selection and the dedupe gate.**
> **PART: open `prompts/daily_routine.phase-09.md` with the Read tool and read it in full when you reach PHASE 9. It holds PHASE 9, the directors room, and THE ARTWORK IS RENDERED. THE PRINT SCREEN IS DELETED.**
> **PART: open `prompts/daily_routine.phase-10.md` with the Read tool and read it in full when you reach PHASE 10. It holds PHASE 10, the copy chamber, BESPOKE MODE and PHASE 10.5, the deck chassis.**
> **PART: open `prompts/daily_routine.phase-11-14.md` with the Read tool and read it in full when you reach PHASE 11. It holds PHASE 11 to PHASE 14b (art build, pixel review, the eight gates, aggregate gate, final assembly, ready for the panel).**
> **PART: open `prompts/daily_routine.phase-15.md` with the Read tool and read it in full when you reach PHASE 15. It holds PHASE 15, scoring by a panel of three, the round rule and the craft floor.**
> **PART: open `prompts/daily_routine.phase-16-18.md` with the Read tool and read it in full when you reach PHASE 16. It holds PHASE 16 to PHASE 18 (the pull request, retro and upgrade, the merge).**
> **PART: open `prompts/daily_routine.phase-19-20.md` with the Read tool and read it in full when you reach PHASE 19. It holds PHASE 19, PHASE 19b (delivery to every platform) and PHASE 20 (nightly check and fix).**
## FAILURE PROTOCOL

- **A usage limit.** Wait for it. This is not a failure, it is a pause. Commit and push what
  exists with `push.sh` first, so the branch carries it whatever happens to the container, and
  record the phase in `run_state.json`. Then wait INSIDE the turn, on a blocking command, and
  retry. If the harness ends the turn anyway, the next context resumes from `run_state.json` and
  the branch's own commits, which is the case that file exists for.
- **A source is down.** Retry with backoff. Record it and move on. One dead source is not a failed
  run.
- **A gate is red.** Fix the work, not the gate. If the gate is genuinely wrong, fix the gate **and
  add the self-test case that proves it can still go red**, in the same commit, and say so in the
  email.
- **An engine defect.** Three real attempts, then degrade one rung and disclose it.
- **Something is off limits.** Respect it, record it, find another route. Never work around a
  disallow.
- **Anything else.** Take the next rung of the ladder. Never silently exit, never silently ship
  garbage, and never write a post-mortem while rung (a) is still open.

## SUCCESS CRITERIA (all must hold)

- **The worklist was cleared in full.** With no budget, "cleared" means every item the selector
  named is re-verified, and a shortfall is a failure to be explained rather than a cap to be
  reported. If a source was genuinely unreachable, name the item and what it did.
- Nothing rotten remains, or its reason is recorded.
- Every item admitted this run cites a primary source, and names where it is.
- **The backlog is no longer than it was at wake.** Shrinking it is the goal and holding it
  steady is acceptable. Growing it is a failed run, because the entry nobody clears is the entry
  that teaches the next run the list is optional.
- A deck shipped, merged to `main` in **one** merge that carries the record, the deck, the site
  rebuild, the ledgers, the run record AND the retro's upgrades, with a Gmail draft waiting.
  Nothing this run learned lands after the merge.
- Every fact traces to a verified claim. Every numeral traces to a claim or a computation.
- Every machine gate green by exit code, every score honest.
- The ledgers updated so tomorrow cannot repeat today.
- `docs/` rebuilt from the ledgers and byte-fresh against a temp-dir rebuild.
- The branch is merged, or the run is marked failed with evidence committed.
