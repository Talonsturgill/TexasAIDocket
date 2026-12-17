# TEXAS VELOCITY ROUTINE (standalone, owner, December 10th, 2026; lean rebuild December 11th, 2026)

This file is the whole contract for the **Texas Velocity** routine. The routine's trigger text only
points here. If the two disagree, this file wins.

The owner, December 10th, 2026: "are u capable of building the velocity posts into their own claude
routines? i dont want them to harm the videos quality that we already got", then "Build them". On
December 11th, 2026, after the first runs used most of a week's usage, the owner set the order:
**"your number one priority is to not lose quality... Number two is cut costs."** So every review
the film had is kept, and every token that bought no quality is cut: the 300-line lane section is
not read (each agent's part of it lives in its own file in `.claude/agents/velocity-*.md`), the
room's four critics are one agent holding four seats, the judge keeps the room's record and stays one
agent across rounds, the cut and the pictures are reviewed in one pass, and the run makes no code
changes.

## What this run does, and nothing else

Make and deliver tomorrow's three Texas velocity posts (`velocity-<day>-1` to `-3`), each to every
connected Texas platform, fully autonomously with no human review step. That is the whole job.

- **Never touch the film lane** (Talonsturgill/TexasAIDispatch, its `out/dispatch/`, board, music
  records and branches) and **never the deck** (no carousel, deck Reel, roundup, growth pass, Gmail
  draft or merge of production).
- **Never trigger paid video-generation credits.** No Veo, Sora, Runway, Kling or any video model. The
  Gemini voice and the Lyria turn the lane already uses stay as they are.
- **Never edit the machine.** This run changes no file under `scripts/`, `prompts/`, `.claude/`,
  `assets/`, `knowledge/` or `.github/`, and opens no pull request. A tool that is wrong is reported in
  the final report with its exact error and the post goes on by its next rung; the fix is a separate
  session's job. (December 11th, 2026: both first velocity runs spent most of their tokens rewriting
  the pipeline inside the routine.)
- Every agent runs on `claude-opus-5-5` at `medium`, as `.claude/settings.json` and `.claude/agents/` set.
- **Read only what this file names.** Never read `prompts/daily_routine.md` whole. Print script output
  as summaries (`| tail`, or `python3 -c` picking the fields you need), never a whole JSON or log.

## When it runs

Inside the 11 PM Central nightly deck run (owner, December 16th, 2026: velocity lives inside the Texas
routine). The separate Texas Velocity routine is switched off. The deck run's Velocity lane in
`prompts/daily_routine.md` follows this file from Phase 1 on, with two changes: Phase 0 is skipped (the
deck run is already on its branch and awake), and Phase 1 runs in one fresh `general-purpose` agent
rather than the deck session, whose context is far larger by then. If this file is ever run on its own,
it is exactly as below and `velocity.py plan` targets tomorrow.

## Phase 0, wake

1. `git fetch origin main && git checkout -B claude/daily-velocity-$(TZ=America/Chicago date +%F) origin/main`.
   The `claude/daily-` prefix tells the no-stall hook this is an unattended session. Nothing is pushed.
2. Social preflight: read `prompts/daily_routine.md` section "Route and startup preflight" only
   (`sed -n '/^### Route and startup preflight/,/^### Shipping media and copy/p'`) and run it: `read
   users`, the Facebook and LinkedIn page and pin checks, and `state --initialize`. A missing or
   mismatched account blocks that destination only.
3. Reconcile every earlier velocity post still SCHEDULED whose slot has passed: `read status --query
   job_id=<job-id>` and history, then PUBLISHED with its link or FAILED with the provider error. A failed
   scheduled post is reported, never re-posted. Then the read-back:
   `python3 scripts/caption_gate.py audit --hours 30 --fix --log out/velocity/caption_audit.jsonl | tail -20`.
4. `DAY=$(TZ=America/Chicago date -d tomorrow +%F)`, `python3 scripts/velocity/velocity.py plan --date $DAY`,
   then for each edition ID `python3 scripts/upload_post_rest.py state --repository Talonsturgill/TexasAIDocket --edition-id <id>`.
   An edition with entries is reconciled only, never built or posted again. When all three have
   entries, reconcile them and end the run.
5. `python3 scripts/paid_outputs.py start --date $DAY` names the run, so its spend caps count from zero.

## Phase 1, one research pass for all three (one agent when the deck run holds it, else this session)

About fifteen searches and reads, no panel. The freshest Texas AI stories of the last 72 hours (news,
filings, votes, money, launches, lawsuits, outages, people), primary sources first.

- **Dedupe first.** `python3 scripts/velocity/velocity.py recent --days 7` lists what the brand told in
  seven days, per platform, with the names, places and beats the seven day story rule matches. No story
  and no topic twice in a week, "unless something is massive". A story told on fewer than every Texas
  platform is a candidate on the platforms it has not reached. `config/oneoff_reserved.json` stories
  stay off limits until `expires` (`recent` prints them as `reserved_for_oneoffs`).
- **The story is ranked first** (owner, December 9th, 2026) by what it touches in Texans' lives now:
  money, power and the grid, jobs, schools, land and water, or a local fight. Freshness second, a clever
  AI angle last. Pick three a Texan who follows this would forward, varied in place and kind, that can
  be shown in pictures.
- **Fewer than three?** Widen before anything else: seven days instead of 72 hours, the record's items
  and alerts not yet on every platform, stories that ran on one platform only. Never pad with a weak or
  stale story and never break the seven day rule.
- **Write each pick's fact pack** (December 17th, 2026, measured: each post agent re-searched and
  re-fetched its story, sixteen to twenty turns, and carried those pages through 250 more turns). For
  pick n, write `out/velocity/$DAY/<n>/claims.json` from the sources this pass read:
  `{"edition_id": "velocity-$DAY-<n>", "take": "", "story": {"stakes": [...], "who": "...",
  "source_date": "YYYY-MM-DD"}, "claims": [{"id": "c1", "claim": "...", "source": "<url>", "quote":
  "<the source's words>"}], "cut": ["<claim left out and why>"]}`. Every number, name, date and quote
  the story turns on, read in its source today, two independent sources for anything contested. A
  claim that cannot be confirmed goes in `cut`, never in softer words. A site that refuses the fetch
  (robots.txt) is not a source. Leave `take` empty: the post agent writes it. Then
  `python3 scripts/velocity/velocity.py facts out/velocity/$DAY/<n> --edition velocity-$DAY-<n>` until
  it exits 0. Hand back only the three picks, one line each: folder, story, claim count.

## Phases 2 to 4, the three posts (THE FILM PIPELINE)

The owner, after the first run went out as three stills: *"the purpose of this automation is to make a
damn video"*, *"The definition of done is amazing videos, nothing less"*. Each post is made as if it
were the only post of the night, and three posts never share one agent's attention (owner, December
7th, 2026).

1. **One `velocity-post` agent per story**, all three in parallel. Brief each in a few lines: the story,
   `out/velocity/$DAY/<n>/` (its `claims.json`, the fact pack, is already there), its edition ID, and the places, people and pictures the other
   two took. Its agent file is its whole contract; never paste this file or the lane into a brief. It
   hands back with the animatic built and every scripted gate green.
2. **The room**, per post (THE BOUNDS below). Spawn one `velocity-room-critic` (four seats, one pass) and
   one `velocity-room-judge`. Each round: the notes (round one, the critic's `notes-r1.json`; later
   rounds, what the judge's report sends to the director), then ONE fresh `velocity-post` as that
   round's director (its agent file's section 7; brief it in four lines: `director round <k>`, the
   folder, the edition ID and the notes file), then SendMessage the judge to score and record the
   round. SendMessage the critic for its fact checker seat only when the script or a picture changed a
   fact. The judge seals with `director_room.py approve`. **A director round is always a fresh agent,
   never the post agent resumed** (December 17th, 2026, measured: the three post agents were resumed
   eleven times at 130K to 300K tokens of context each, and those rounds cost about $42 of the $87 the
   post agents cost; a fresh director starts from the folder's `director.md`, the plan and the notes).
3. **The final render and review.** Once the plan is sealed, this session renders the final itself,
   because it is one command: `python3 scripts/velocity/velocity.py build out/velocity/$DAY/<n>` with
   `run_in_background: true` (the build adds `--plan` once the plan is sealed), then
   `python3 scripts/shared/wait_for.py out/velocity/$DAY/<n>/tmp/build.log --marker "BUILD DONE" --timeout 540`
   with a Bash timeout of 600000 (again until it returns 0), then read only the summary:
   `sed -n '/^SUMMARY/,$p' out/velocity/$DAY/<n>/tmp/build.log | head -16`. `BUILD DONE 0` goes on to the
   review. Any other exit goes to ONE fresh `velocity-post` director round (`director round final-build`,
   the folder, the edition ID and those summary lines), which fixes it and builds again. Then spawn one
   `velocity-reviewer`; it writes `reel.mp4.review.json` and `review.json` in one pass. A hard fail or a
   redo goes to ONE fresh `velocity-post` director round (`director round review`, the folder, the
   edition ID and the two review files), rebuilt free, and the same reviewer looks again as round two
   (SendMessage).
4. **Approve.** `python3 scripts/velocity/velocity.py approve out/velocity/$DAY/<n> --edition <id>`
   writes `approved.json`. The upload helper refuses any velocity media it does not name at that hash.
5. **Copy and publish.** The post agent already wrote `captions.json` and checked it with
   `velocity.py publish <folder> --captions-only <id>` before it handed back, as its agent file says. Do not resume it
   for this. `publish` writes `copy_platforms.json` and runs `velocity.py check-copy` (it must exit 0). Its
   `story` line is the seven day rule per platform; only a major new development passes, with
   `--major "<reason>"` (logged, the agent's `story_major` in `captions.json`), and that reason goes in each manifest as
   `story_major`.

## Phase 5, publish (this session, with one command)

Right after approve, run `python3 scripts/velocity/velocity.py publish out/velocity/$DAY/<n>` in the background with its output in `tmp/publish.log` (December 17th,
2026: three separate publish agents cost several dollars a night relearning the manifest format). It
does everything below and prints one line per platform. This session spawns no publish agent and writes
no manifest; when `publish` exits 1 it runs the same command once more (a claimed platform is never sent
twice) and reports what is still owed. One upload per platform, edition ID and segment 0, through
`scripts/upload_post_rest.py` (dry run, then upload, durable claims, receipts, reconciliation):

- Telegram first (the plan's `submit_order`), then the rest.
- `reel.mp4` to LinkedIn, Instagram (Reel), TikTok and YouTube (with `youtube_title` and
  `youtube_description`, the reel JSON's `music.credit` in the description when it has one);
  `reel_facebook.mp4` to Facebook (Reel), crediting music only when `music.credit` is non-empty.
- The hero art to Telegram, X and Bluesky. `pin.png` to Pinterest (`reel_pinterest.mp4` only when the
  pin cannot be built); the helper picks its board and refuses a pin without a story page.
- Every manifest names `site_page`, the post's best page under `docs/`, checked to exist; leave it out
  only when nothing on the site covers the story. Sources go in `first_comment` on LinkedIn, Facebook
  and YouTube. `target_linkedin_page_id` and the verified `facebook_page_id` on every such upload.
- Texas skips Threads and Discord. Never pass `scheduled_date`, `add_to_queue` or a timezone: the helper
  schedules each post into its own velocity slot, and for X reads the live count every time.
- The caption gate runs inside the helper; `BLOCKED: caption gate refused` means rewrite that copy and
  send again, never route around it.

Then `python3 scripts/platform_coverage.py --hours 24 | tail -30`. For each `missing` platform, confirm it
is the same story and not told there, and queue that platform's own copy through the helper exactly as
above. Run it again; if a story still misses a platform, the report opens `platforms short:` with each
story and its reason. A `blocked` platform is listed, never posted.

## THE BOUNDS (no runaway loop, owner, December 11th, 2026)

- **The room, three rounds at most** (`scripts/director_room.py` holds a `velocity-` plan to three).
  Round one is one critic agent holding all four seats, each note tagged with its role, then the post
  agent answers every note as director, then the judge scores and records it. The bar is 85; at round
  three the judge ends the room at the cap and releases the best round with its hard fails fixed
  (`moderator.fixed`), and that film ships.
- **The final review**, one `velocity-reviewer`, two rounds at most. Its cut verdict is `ship` at the bar
  (85 for a passed plan, the released round's own score at the cap, as `video_gate.released_at_cap`
  holds the upload to). In round two only `wrong_fact_on_screen`, `real_likeness_or_brand_mark` or `torn_or_blurry_face` still
  blocks a scene; any other tell is reported with the post. A wrong fact is fixed, never shipped.
- **The sound and motion fix loop, three builds at most**, each a free rebuild from kept takes.
- **Money.** `scripts/paid_outputs.py` counts every paid call before it is made, against the run's cap
  and the post's share (24 voice takes, 8 transcriptions, 2 beats a post; 72, 24 and 3 a run), and
  refuses past either. The budget never makes a worse video; it only stops paying twice for the same work.
- **Agents.** Four kinds a post: the post agent, the room critic, the room judge and the reviewer. The
  critic, the judge and the reviewer are each one agent, resumed by SendMessage rather than spawned
  again; never four critic agents. The post agent is never resumed: it makes the post and hands back,
  and every director round after it (a room round, a failed final build, the reviewer's fixes) is one
  fresh `velocity-post` that starts from the folder's `director.md`. The final render is a command this
  session runs, not an agent's turn.

## NO FAILURE EXITS (owner, December 11th, 2026)

*"There is no excuse for failure... we must get a video out... Exiting the loops without success is not
an option."*

| What happens | What the run does |
|---|---|
| The room has not passed by round three | The judge releases the best round at the cap with its hard fails fixed. The film ships. |
| `upload_gate.blocking_now` or `video_fix.py` lists a problem | Fix exactly that and rebuild (free), up to three builds. |
| A scene fails picture review twice for craft | It ships; the tell is reported. A wrong fact is redrawn, never shipped. |
| A voice line misreads | The engine retakes that line once and ships the best take, voiced. |
| A recut would exceed the post's voice budget | Put back the kept wording or merge lines; the film builds from kept takes. |
| Gemini voice is down for the whole run (HTTP 5xx after retries, or 402/403) | The only case for `velocity.py still --cause voice`, after a second try an hour later in the run. |
| Three sound and motion builds still fail on a sealed film | `velocity.py still --cause held_twice` (it refuses until the room has sealed the film and three fix.json files are kept). |
| A tool itself is broken | Report its exact error; take that post's next rung above. Never edit the tool here. |
| An upload fails | Retry through the helper's paced slot; a cap that resets is retried after it resets. |

The run is done only when `python3 scripts/velocity/velocity.py owed --date $DAY` exits 0 for the three
editions, each delivered as its video on every connected platform. `velocity.py short` records what was
tried and never clears the run.

**Nothing to commit.** `story_guard.py --major` appends to `ledger/story_guard/overrides.jsonl`, which the
nightly run commits; this run commits nothing. A stop hook that asks for that untracked file to be
committed is answered once, in the report, and not again.

## Wrap

1. `python3 scripts/velocity/velocity.py owed --date $DAY` exits 0, and the caption read-back of Phase 0
   step 3 has run again over this run's posts.
2. `python3 scripts/paid_outputs.py verify | tail -5` passes.
3. End with a short report: each edition, its story, its length, its judge score and how the room
   ended, the paid calls it used against its share (`out/paid/<run>.budget.json`), the agents it used,
   any tool error met, and each platform as PUBLISHED with its link, SCHEDULED with its job ID and slot,
   or FAILED with the provider error. Send no email and post nowhere else.
