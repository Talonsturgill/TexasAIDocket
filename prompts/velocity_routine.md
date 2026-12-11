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
4. `DAY=$(TZ=America/Chicago date -d tomorrow +%F)` and `python3 scripts/velocity/velocity.py plan --date $DAY`,
   then for each of the three edition IDs
   `python3 scripts/upload_post_rest.py state --repository Talonsturgill/TexasAIDocket --edition-id <id>`.
   An edition that already has entries is reconciled only, never built or posted again. When all
   three already have entries, reconcile them, then end the run. (December 11th, 2026: the trigger
   fired at 5:49 PM Central and the clock planned that same day. Name tomorrow explicitly.)
5. `python3 scripts/paid_outputs.py start --date $DAY` names the run, so its spend caps count from zero.

## Phases 1 to 4, the three posts

Execute the **"Velocity lane, three fresh-story posts a day"** section of `prompts/daily_routine.md`
for the story pick and its seven day rule per platform, the story stakes fields, the fact check, the
per-platform captions, the paced slots and the ledger (`velocity.py recent`, the durable social state and
`velocity.py owed`), with its "Stories", "Duplicate prevention and interrupted runs", "Caption gate and
read-back" and "Completion and evidence" sections. Read only that section and the ones it names. Where
it and this file differ, this file wins. It differs in four places:

1. **The isolation paragraph does not apply.** This run has no edition, roundup, merge or Gmail
   draft to wait for. It starts the lane right after Phase 0. The research pass does not read
   tonight's deck or film, because they are made later. It reads `velocity.py recent --days 7` and
   `config/oneoff_reserved.json` as the lane says, and those are the dedup record.
2. **The film is built by THE FILM PIPELINE below, in its order**, not by the lane's older steps.
3. **The room and every review loop are bounded** as THE BOUNDS below say.
4. **A still is not a way out.** See NO FAILURE EXITS below.

## THE FILM PIPELINE (owner, December 11th, 2026)

The owner, after the first run of this routine went out as three still posts: *"the purpose of this
automation is to make a damn video"*, *"The definition of done is amazing videos, nothing less"*, and
*"The most important thing is outputting a video and not wasting my money... no runaway loops, and we
must keep our cost per task down."* Every reason that run's films were held is now a fixed part of the
engine, so a first draft built in this order clears the bar without the room. Hand each post agent this
whole section, the lane section, `assets/js/txcue.js` and `scripts/velocity/textcheck.py`'s docstring.

1. **Facts first, then the script, then the voice.** The post agent fact checks the story against its
   sources and writes `claims.json` BEFORE it writes a line to be voiced. Every number, name and date
   in the script comes from `claims.json`. Lines are voiced once; a line changed after voicing is a new
   paid take, so the fact check is never left for later. Report only what a source read today says:
   a site that refuses the fetch (robots.txt) is not a source, and its facts are cut, not borrowed.
2. **The script, in `copy.json`.** Six to eight scenes. Each row's `body` is that scene's one spoken
   sentence (one new fact, at most 16 words), `headline` and `kicker` empty (the velocity film sets no
   headline over the picture: the picture and its labels carry it). The whole script is at most 80
   words, about 30 s on screen (playbook L3 20 to 35 s). Beats link by BUT or THEREFORE. The first line
   names the stake a Texan holds; the last line is the post's own question, never a cliffhanger about
   facts the post does not have. Each row may name designed effects:
   `"sfx": [{"kind": "thud", "on": "<a word of that line>", "reason": "<what it lands with>"}]`, or
   `"on": "@cut"` for the scene's first frame. Kinds are in `scripts/sfx.py`; three to five in a film,
   at least 2 s apart, each landing with a visible event.
3. **Check the budget, then voice it once.** `python3 scripts/velocity/velocity.py budget --copy
   <copy.json> --edition <id>` prints what voicing would pay for against this post's share
   (`scripts/paid_outputs.py EDITION_CAPS`: 24 voice takes, 8 transcriptions, 2 beats per post; the run
   holds 72, 24 and 3). Then `python3 scripts/velocity/velocity.py timeline --copy <copy.json> --edition
   <id> --out <folder>/timeline.json`. It refuses, before paying for anything, a script over 80 words, a
   sentence over 16, or an effect cued on a word its line does not say. It voices each line, kept takes
   cost nothing, and writes every scene's start, hold, every spoken word's time in scene seconds (aligned
   by whisper.cpp) and every effect's time. Those are the exact times the Reel will use.
4. **Draw every scene full-bleed 9:16 (1080 by 1920), rigged to the timeline.** Each `scene-NN.html`
   loads `@@ASSETS@@/js/txcue.js`, embeds `timeline.json`, and sets
   `window.txMotion = {seconds: cue.hold, frame: async (t) => {...}}`. Every pose, counter, stamp and
   reveal is keyed with `cue.pose(t, cue.at('word'))`, `cue.count(...)`, `cue.blink`, `cue.breath`, never
   `Math.sin(t * k)` on a character: a character acts on the words that name it, holds, and breathes
   (P2, C4, C5). Only people have faces; nobody lip-syncs the narrator. The scene's subject fills a third to
   two thirds of the frame; faces, type and the point of the action stay between y 240 and 1000, above the
   caption band. Labels are 1 to 4 words with their source, at least 48 px; key numbers at least 90 px.
   Keep a visible change at least every 3 s inside every line, a cut on action or a second motion, and
   keep the final scene moving through its payoff hold.
5. **Check the words on every scene before rendering:** `python3 scripts/velocity/textcheck.py
   <folder>/scene-*.html` exits 0 (T4, T5, the caption band). Then render the moving plates:
   `python3 scripts/carousel/motion_plates.py --height 1920 --out-dir <folder> <folder>/scene-*.html`,
   and save each scene's still as `scene-NN.png` (the plate at its strongest moment, 1080 by 1920).
6. **Build the film:** `python3 scripts/velocity/velocity.py track --edition <id> --out <folder>/track.json`,
   then `python3 scripts/velocity/velocity.py reel <folder>/scene-0?.png --plates-dir <folder> --copy
   <folder>/copy.json --track-json <folder>/track.json --out <folder>/reel.mp4 --pinterest-out
   <folder>/reel_pinterest.mp4 > <folder>/reel.json` (list the stills by name, never a glob that also
   matches `-plate.png`). The engine renders the film way: hard cuts with the next line's voice leading
   the picture, the full-bleed scene, the designed effects, music audible from frame 0, every voiced 3 s
   window held 12 to 15 LU over the music, a named payoff hold and the track's real ending. Its JSON
   prints `upload_gate.blocking_now`, the upload helper's own gate on the exact file: it must be empty.
   Then `python3 scripts/video_fix.py check <folder>/reel.mp4 --facts <folder>/reel.json --out
   <folder>/fix.json` exits 0. A rebuild after a fix makes no paid call.
7. **The room, the seal, the final render, the review, the post.** Then the bounds below.

## THE BOUNDS (no runaway loop, owner, December 11th, 2026)

- **The room, three rounds at most** (`scripts/director_room.py` holds a `velocity-` plan to three). Round
  one is one critic agent that writes the naive viewer's, critic A's, critic B's and the fact checker's
  notes (each tagged with its role), then the post agent answers every note as director, then one
  `film-judge` and one `film-moderator`. Rounds two and three are the post agent, the judge and the
  moderator, with the fact checker's notes only when the script or a picture changed a fact. The judge's
  bar is 85; at round three the moderator ends the room at the cap and releases the best round with its
  hard fails fixed (`moderator.fixed`), and that film ships. Seal with `director_room.py approve`.
- **The final render** is the same `velocity.py reel` command with `--plan <folder>/scene_plan.json`. One
  `film-judge` watches it (`python3 scripts/video_gate.py frames <folder>/reel.mp4 --out <folder>/dailies`)
  and writes `reel.mp4.review.json` with `video_sha256`, `plan_sha256`, `frames_seen`, `items` and its
  `score`. Its verdict is `ship` when the cut has no hard fail and scores at least the bar: 85 for a film
  the room passed, the released round's own score for a film released at the cap (the upload gate holds
  it to exactly that, `video_gate.released_at_cap`). A hard fail it finds is fixed and rebuilt (free), once
  or twice, never argued.
- **The independent picture review, two rounds at most.** Round two's `review.json` carries `"round": 2`;
  after it only `wrong_fact_on_screen` or `real_likeness_or_brand_mark` still blocks a scene, and any
  other tell left is reported with the post (`velocity.py approve` enforces this). A wrong fact is fixed,
  never shipped.
- **The sound and motion fix loop, three builds at most**, each a free rebuild from kept takes.
- **Money.** `scripts/paid_outputs.py` counts every paid call before it is made, against the run's cap
  and the post's own share; past either it refuses the call (OverBudget) and nothing is spent. A build
  that would need more voice takes than the post has left refuses BEFORE paying and lists the lines
  without a take: put back a wording that already has a kept take (`velocity.py takes` lists them) or
  fold the change into fewer lines. The film is then built from kept takes, voiced, at full quality. The
  budget never makes a worse video; it only stops paying twice for the same work.
- **Agents.** About seven agents a post: the post agent, the round one critic, one judge and one
  moderator a round, the final-cut judge and the picture reviewer. Never four critics a round, never a
  fresh agent where SendMessage to the post agent would do.

## NO FAILURE EXITS (owner, December 11th, 2026)

*"There is no excuse for failure... we must get a video out... Exiting the loops without success is not
an option."* Every way a post can stall has its next step, the same run:

| What happens | What the run does |
|---|---|
| The room has not passed by round three | The moderator releases the best round at the cap with its hard fails fixed. The film ships. |
| `upload_gate.blocking_now` or `video_fix.py` lists a problem | Fix exactly that in the scene or the copy and rebuild (free), up to three builds. |
| A scene fails picture review twice for craft | It ships; the tell is reported. A wrong fact is redrawn, never shipped. |
| A voice line misreads | The engine retakes that line once and ships the best take, voiced. |
| A recut would exceed the post's voice budget | Put back the kept wording or merge lines; the film builds from kept takes. |
| Gemini voice is down for the whole run (HTTP 5xx after retries, or 402/403) | The only case for `velocity.py still --cause voice`, after a second try an hour later in the run. |
| Three sound and motion builds still fail on a sealed film | `velocity.py still --cause held_twice` (it refuses until the room has sealed the film and three fix.json files are kept). |
| An upload fails | Retry through the helper's paced slot; a cap that resets is retried after it resets. |

The run is done only when `python3 scripts/velocity/velocity.py owed --date $DAY` exits 0 for the three
editions, each delivered as its video on every connected platform. `velocity.py short` records what was
tried and never clears the run.

**Spacing.** The helper paces posts only within one platform. Different platforms post at once.

**Nothing to commit.** `story_guard.py --major` (and the publish helper) writes each override to
`ledger/story_guard/overrides.jsonl`, a gitignored local cache, and saves it at once to the durable
branch `claude/story-guard-overrides-v1`. This run commits nothing to the repository. Before Wrap, run
`python3 scripts/story_guard.py overrides --sync --days 1`: exit 0 means every override of the run is
saved, and exit 1 means a line is still unsaved, so run it again until it exits 0.

## Wrap

1. `python3 scripts/velocity/velocity.py owed --date $DAY` exits 0, and every platform copy has been read back
   after its upload as "Caption gate and read-back" says.
2. `python3 scripts/paid_outputs.py verify` passes. Every paid voice take or Lyria beat bought this
   run is used in a delivered post, never thrown away.
3. End with a short report: each edition, its story, its length, its judge score and how the room
   ended, the paid calls it used against its share (`out/paid/<run>.budget.json`), and each
   platform as PUBLISHED with its link, SCHEDULED with its job ID and slot, or FAILED with the
   provider error. Send no email and post nowhere else.
