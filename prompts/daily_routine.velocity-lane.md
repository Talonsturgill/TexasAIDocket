### Velocity lane, three fresh-story posts a day — OWNER UPDATE, DECEMBER 6TH, 2026

The owner, December 6th, 2026: "may as well have an automation that puts 3 posts per day on each
brand". They loved the hand-built velocity posts of December 5th (Midland, Abilene, the TCEQ outage,
the Gemini school suit), especially the Texas visuals, and said of format, "I don't know if, like,
the slideshow is really the way to go... you could just make, like, a really good video or just
really good, like, artwork... your call." So every nightly run, after the edition's own delivery,
builds and schedules three more posts, each about a fresh Texas AI story the day's deck and film did
not cover. It is part of this run (no new routine, workflow, cron or scheduled job), fully
autonomous with no human review step, and Texas only. Alaska AI is never read, touched or combined here.

**THE FILM PIPELINE WINS HERE (owner, December 11th, 2026).** Every velocity post, whether this lane or
the Texas Velocity routine builds it, is made by THE FILM PIPELINE, THE BOUNDS and NO FAILURE EXITS in
`prompts/velocity_routine.md`: facts before the script, the script voiced once by `velocity.py timeline`,
full-bleed 1080 by 1920 scenes rigged to its word times with `assets/js/txcue.js`, `textcheck.py`,
`motion_plates.py --height 1920`, `velocity.py reel` (the velocity style of `scripts/deck_reel.py`) with an
empty `upload_gate.blocking_now`, a room of three rounds at most, two picture review rounds and three fix
builds at most, and the per-post spend shares in `scripts/paid_outputs.py`. Where a step below says
otherwise (1080 by 1350 scenes, five rounds, a fix loop with no cap, four critics a round), that file wins.
The agents are the four in `.claude/agents/velocity-*.md` (owner, December 11th, 2026: "number one
priority is to not lose quality... Number two is cut costs"): `velocity-post` makes the post from its
own file, so a brief is the story, its sources, the folder and the edition ID and never this section;
`velocity-room-critic` holds the four critic seats in one pass; `velocity-room-judge` scores and keeps the
room's record and stays one agent across rounds; `velocity-reviewer` reviews the cut and the pictures in
one pass. The critic, the judge and the reviewer are resumed by SendMessage, never spawned again.
The post agent is never resumed: every director round after it (the room's notes, a failed final
build, the reviewer's fixes) is one fresh `velocity-post` that starts from the folder's `director.md`
(December 17th, 2026, measured: resuming the three post agents at 130K to 300K tokens of context cost
about $42 of the lane), and the sealed plan's final render is a command the main session runs.

**Isolation.** The lane starts after every delivery of the daily edition (and on a roundup day the
roundup) has been submitted. Nothing in it ever delays, retries or fails the edition, the roundup,
the merge or the Gmail draft. A lane problem is reworked for that post only, never dropped (the
ladder below); the other posts go on. When the edition did not ship, still run the lane if the social preflight
passed, because it rests on fresh reporting and not on the day's deck. Nothing here commits to the
repository: all of it lives in `out/velocity/<day>/` and the durable social state.

**Plan.** `python3 scripts/velocity/velocity.py plan` prints the Central date the posts go out
(tomorrow for this evening run), the three edition IDs `velocity-<day>-1` to `-3`, each post's
fresh track and its planned slots. Post 1 is the morning post, 2 midday, 3 evening, on every
platform (`VELOCITY_WINDOWS` in `scripts/post_windows.py`). Read
`python3 scripts/upload_post_rest.py state --repository Talonsturgill/TexasAIDocket --edition-id <id>`
for each first: a post that already has entries is reconciled only, never built or posted again.
**This run makes all three, every night (owner, December 16th, 2026, by voice: velocity lives inside
the Texas routine, not a routine of its own).** The separate Texas Velocity routine is switched off
and nothing else makes these posts. When all three already have entries (a person queued them), this
lane reconciles them and ends: no scout, no agents, no render. Otherwise it builds every edition still
missing, so a day is never skipped. The lane is never cut for time, budget or "what this run has left":
the December 15th run ended before it and nothing posted. The Stop hook
(`.claude/hooks/delivery_owed.py`) refuses this run's end while `velocity.py owed` lists a missing edition.
**Lean, because a week of posting must fit the owner's weekly limit (December 16th, 2026).** By here
this session's own context is several hundred thousand tokens, and every turn it takes rereads it. So
the main session only routes: it runs `plan`, `recent` and `owed`, spawns the agents and reads their
short reports. It never spawns a publish agent: each `velocity-post` agent writes its `captions.json` and
checks it with `publish --captions-only` before it hands back, and after `approve` this session publishes with one command,
`velocity.py publish` (section 5). In this run, `prompts/velocity_routine.md` Phase 1 (one research pass) runs in one fresh
`general-purpose` agent, not in this session: hand it that file's path, Phase 1 by name, the output of
`velocity.py recent --days 7` and the post date with its three edition IDs from `plan`. It writes each
pick's fact pack, `out/velocity/<day>/<n>/claims.json`, checked by `velocity.py facts`, and returns only
three lines (folder, story, claim count). Each post's making, room and review stay in the four `velocity-*` agents per
`prompts/velocity_routine.md`, whose files hold the doctrine so nobody pastes this section into a brief.
The main session never reads a frame or a transcript itself, and of a build log only its `SUMMARY` block. Review stays inside the
caps above (three room rounds, two picture rounds) and at no more than a tenth of the lane's spend.
**Cost is a target, never a stop.** No step in this run aborts, skips or throws away finished work for
cost. Everything paid for is kept and posted.

**1. One research pass serves all three posts.** Keep tokens lean: one scout pass, about fifteen
searches and reads, no panel. Find the freshest, most relevant Texas AI stories of the last 72 hours
(news, filings, votes, money, launches, lawsuits, outages, people) from primary sources first, then
strong outlets. Dedupe before you pick: `python3 scripts/velocity/velocity.py recent --days 7` lists
each story the brand told in the last seven days, published or queued, with the platform it ran on and
the names, places and beats the seven day story rule matches on, per platform (owner, December 8th,
2026) (owner, December 7th, 2026: no story and
no topic twice in a week, "unless something is massive"). Today's deck `copy.json` and today's film
title are off limits too; a story the record or a Telegram alert told on fewer than every Texas
platform is a candidate on the platforms it has not reached (owner, December 8th, 2026: "No post
should ever skip platforms"), and `recent` shows which those are. The stories `config/oneoff_reserved.json`
holds for one-off posts stay off limits until its `expires` date (`recent` prints them as `reserved_for_oneoffs`, and
`check-copy` refuses a post on one). Drop anything those already told, even from another angle, and
any story on a beat told this week.
**The story matters most (owner, December 9th, 2026: "make that part of the requirement... the story
matters. It's relevance matters. Timing matters.").** Rank candidates first by what they touch in
Texans' lives right now: their money, power and the grid, jobs, schools, land and water, or a local
fight (a vote, lawsuit, permit or city fight people are taking sides in). Freshness comes second and
novelty, a clever AI angle, last. The sister brand's best post of the week was a plain photo of a
power line and what it means for local bills (25,177 people on Facebook against 9 to 21 for its other
photo posts); its weakest were policy stories that said nothing about who pays or gains. Each post's
`copy.json` carries `"story": {"stakes": [...], "who": "...", "source_date": "YYYY-MM-DD"}`: `stakes`
one or more of `money`, `power`, `jobs`, `schools`, `land_water`, `local_fight`; `who` one plain
sentence on who in Texas is affected and how, naming Texans or a Texas place; `source_date` the
newest source's date, inside the last seven days. `check-copy`, `approve` and `still` refuse a post
without them. The slot is already timed in code: the helper posts only inside each platform's
Central-time velocity windows, when Texans are online.
Pick the three that a Texan who follows this would forward, varied in place and kind, and that can
be shown in pictures (a person, a place, a thing that happened). The lane ships three every night
(owner, December 8th, 2026: "If it has a goal and it's supposed to output 3 stories per day, and it
did not, you need to figure out what the gap is, and why."). When the first pass finds fewer than
three, widen it before anything else: the last seven days instead of 72 hours, the record's items
and alerts that have not reached every platform, and stories that ran on one platform and not the
rest. Never pad with a weak or stale story and never break the seven day rule.
**No exit from the loop (owner, December 9th, 2026: "I've told you a million times that it is a
requirement to put up three quality posts per day. And you keep on finding like an exit from the
loop that does not include getting the job done.").** The night is done only when all three
editions are delivered. Holding, skipping, recording a cause or posting fewer is never an end state.
Every way a post can fail has its next rung, and you climb it the same night:
- **No story:** widen again to the stories that matter to Texans now (their money, power and the
  grid, jobs, schools, land and water, a local fight) from the last seven days, the record's items
  and alerts, and stories that reached only some platforms. The seven day rule still holds.
- **Held by a gate** (sound, picture, room, review, story rule): fix exactly what it named and
  rebuild. On a second refusal, post that story as a still:
  `python3 scripts/velocity/velocity.py still out/velocity/<day>/<n> --edition <id> --cause held_twice --note "<what was refused and tried>"`
  approves the hero art and every scene the reviewer passed, and the helper then takes them as a
  photo post on Instagram, Facebook, TikTok and LinkedIn (the art on X, Bluesky, Telegram and the
  pin on Pinterest as usual). YouTube waits for a remade video.
- **Voice, render or model failure:** the same command with `--cause voice` or `--cause render`.
- **Upload-Post failure:** retry through the helper's paced slot. **Platform cap** (X budget,
  YouTube daily limit): that platform's copy moves to its next paced slot; the post is never dropped.
The still is the bottom rung and needs no voice, render or review room, only reviewed pictures, so
it always exists. A hero art the reviewer failed is redrawn, never posted.
`python3 scripts/velocity/velocity.py short --cause <no_story|held|outage> --note "<what was tried>"`
records what happened for the Texas daily check; it never clears the night. The run's last command,
`paid_outputs.py verify`, runs `velocity.py owed` and exits 4 while any of tonight's three editions
has no delivery claim, whatever was recorded (December 7th claimed one of three and December 8th
none, and nothing failed). Exit 4 prints the next rung: go back to this lane and climb it.
Every velocity post is a coded, voiced video from the painted library by default (owner, December
8th, 2026: "I want, like, video first"); a still is the exception, and the report says why. The scout's research is shared; the
depth that follows is per post.

**Hero-post depth on every velocity post — OWNER UPDATE, DECEMBER 7TH, 2026.** The owner, on the
velocity posts: "I feel like you could put more effort into just all of it... it seems like your
quality drops like 50%" when a task has several posts, and "I want every single post that you do, I
don't care if it's big or small... it has to be just brilliantly polished, it can't just be slop."
A LinkedIn commenter on the Alaska page told them other people cover data centers "without just
doing AI videos", and the owner's read is that the video was not good enough to make the question
irrelevant: "if you just encapsulate people and you just make the quality crazy good, people will
not care that it's AI... if you make videos that just have like AI tells... people will fall back on
saying, oh, this is AI slop." LinkedIn is the hero platform: "that's where I want you to do better
work." So each velocity post is made as if it were the only post of the night, to the standard of
the daily film, and three posts never share one agent's attention. Cost per task stays low by
spending tokens on the post and not on process: the scout is shared, the reviewer reads only files,
and nobody rereads a long doctrine file.

**2. One agent per post.** After the scout picks, spawn one agent per story (in parallel, up to
three). It owns that post end to end: its fact check, its art direction, every scene, the hero art,
the reel and every platform's copy. Hand it the story, its sources, this whole Velocity lane
section, the post's folder `out/velocity/<day>/<n>/`, its edition ID and the stories the other
posts took (so no two posts share a place, a person or a picture). It reports back the folder, the
format it chose and why, and any claim it cut.
- **The film room and the judge are yours, never the post agent's (December 9th, 2026).** A post
  agent is a leaf worker and cannot spawn agents, so on December 9th all three velocity Reels were
  held with no sealed plan and no review. The post agent works `knowledge/shared/video/ROOM.md`
  steps 1 to 5 itself, reading `.claude/agents/film-producer.md` and `film-director.md` as its own
  roles: brief, beats, script and voice, `scene_plan.json` passing `director_room.py check` and
  `timing`, and the animatic. It hands back there. You then run step 6 for each post: spawn
  `film-naive-viewer`, `film-critic-a`, `film-critic-b` and `film-fact-checker` together on that
  post's plan and animatic, then `film-director` with their notes, then `film-judge` and
  `film-moderator`, up to five rounds (the room passes on the bar, or at round five the
  moderator releases the best-scoring round with its hard fails fixed, as ROOM.md step 6 says; there
  is no sixth round and no hold); seal with `director_room.py approve`; render the final with `--plan`; and spawn
  one `film-judge` on the dailies (step 9) for `<video>.review.json`. The independent review below
  follows. Do this for each post before you move to publishing.
- **Fact check, every claim.** Each number, name, date and quote is read in its source today, two
  independent sources for anything contested, and each claim's source kept in `claims.json`. The
  research pass writes that file for each pick (the fact pack, `velocity.py facts`), so the post
  agent starts from it and does not search the story again. A
  claim that cannot be confirmed is cut, never softened. A number that goes on a picture or in a
  caption comes from `claims.json` and nowhere else. This file's rights rules hold for every image
  and quote.
- **The take.** Before drawing, write one sentence a Texan did not know this morning ("Austin's
  permit desk now reads every site plan before a reviewer opens it" is a take, "AI comes to
  permits" is a topic). Every scene and every caption serves it.

**3. The pictures, to the daily film's standard.** Velocity art is story illustration, never a
slideshow, a text card or a template. The idiom is the daily film's look v3, from the
TexasAIDispatch repository's craft notes, summarized here so nobody rereads them:
- **Art direction first**, in `art.json` before any scene: the world in one sentence (where and
  when, which decides the light and props), seven colours taken from that world with one accent
  spent only on what matters, the lettering voice, the light, and the one real object the post is
  remembered for. Never the brand palette pasted on, never the last post's palette or world.
- **Flat, printed, deliberate**, like a page of a well made illustrated magazine: flat fills with
  one shade, ink line work, no gradients, glass, glow, bokeh, lens flare or rim light.
- **Only people have faces.** A drone, model, robot, chart or screen never gets eyes or a mouth. The
  AI is shown by what it does: what goes in, what it compares or counts, what comes out. A person
  reacts. Each person is this story's person (a new face, adult proportions, hands holding what
  they hold, a contact shadow under everything that stands), never a stock or generic face and never
  a real person's likeness or a brand's logo.
- **Every scene is a beat, "X does Y"**, and the picture tells it with the sound off: a person acting,
  a number made physical (the stack of 9,000 site plans, the dial at 72%), a comparison side by
  side, and one **mechanism scene**, a drawn cutaway in three steps (what goes in, what the AI does,
  what comes out). At least two scenes carry a sourced label, `CLAIM · PER SOURCE` (the claim at most
  30 characters, the source at most 24).
- **Image before type.** The picture carries the scene. The words set on it are short: a kicker of
  at most four words and a headline of at most eight. The voiceover and caption band carry the rest.
- **The subject fills a third to two thirds of the frame**, and faces, type and the point of the
  action stay clear of the caption band.
- **First frame already moving**, a short hook question about that picture (at most eight words),
  and the last scene ends on the post's specific question for the reader, never "what do you think"
  and never the hedge "a person still checks".
- **The AI tells that get a post called slop** and that the review refuses: warped or garbled text,
  a generic AI face, broken hands or anatomy, uncanny motion, a filler picture that does not show
  this story, a stock or template look, a text card standing in for a scene, a real likeness or
  brand mark, and a wrong fact on screen. Draw scenes as code (HTML, SVG or canvas rendered at 1080
  by 1350, as the deck does) so lettering is set by the computer and never painted by a model.

The video has **six to ten scenes**, each its own drawing, as `scene-NN.png` with its words,
`scene-NN-plate.png` the same art with no words, and `copy.json` with one `{n, kicker, headline,
body}` per scene in `slides` (the `body` is the narrated line). `velocity.py reel` refuses fewer than
six or more than ten scenes, a kicker or headline over its word count, a missing plate and any two
plates that are the same picture. The hero art (`hero.png` or `hero.jpg`, 1080 by 1350, under 5 MB)
is its own drawing of the signature moment, standing alone with no caption, not a scene reused.
Then `python3 scripts/velocity/velocity.py track --edition <id> --out out/velocity/<day>/<n>/track.json`
and `python3 scripts/velocity/velocity.py reel out/velocity/<day>/<n>/scene-*.png --plates-dir out/velocity/<day>/<n> --copy out/velocity/<day>/<n>/copy.json --track-json out/velocity/<day>/<n>/track.json --out out/velocity/<day>/<n>/reel.mp4 --pinterest-out out/velocity/<day>/<n>/reel_pinterest.mp4`.
That renders through `scripts/deck_reel.py`, so the Reel is readable, carries this post's own fresh
Kevin MacLeod track with its credit on the end card (or, on the one post a day whose `track.json`
says `"lyria": true`, a fresh Lyria beat with no credit), carries the Gemini TTS voiceover wherever
deck_reel narrates, and writes the silent Pinterest cut and the Facebook copy with their sidecars.
Every scene is drawn rigged (`window.txMotion`) and rendered moving with
`python3 scripts/carousel/motion_plates.py out/velocity/<day>/<n>/scene-*.html --out-dir out/velocity/<day>/<n>`
before `reel`, and the finished reel goes through `scripts/video_fix.py check` and its fix loop
(EVERY TEXAS VIDEO PASSES THE SOUND AND MOTION CHECK, above) before review; a fix rebuilds with
`reel ... --fix out/velocity/<day>/<n>/fix.json`.
Watch the finished reel's frames (one every second) before you hand it to review: a frame you would
not put on LinkedIn is redrawn, not explained.
- **Music.** Every video gets a fresh track and never the same track as the post before it. The
  track command downloads it (exact size checked) and falls back on its own; never pick a track by
  hand, never reuse the deck's, the roundup's or the film's, and never pass `--music`. When
  `track.json` carries `fallback`, a local library track was used: name it in the report so the
  rotation log in `scripts/music_rotation.py` gets it. One post a day plays a fresh Lyria beat in a
  LinkedIn lane instead (the reel's JSON `music.source` `lyria`), so its captions credit no music.
  Every track or beat played goes in the report.

**Independent review, then approve.** One more agent per post, one that did not draw it, opens every
`scene-NN.png`, `hero.*` and a frame of the reel per scene at full size, with `claims.json` and
`art.json` and nothing else (no research, no history, so its context stays small), and writes
`review.json`: `{"reviewer": "<who>", "scenes": [{"n": 1, "verdict": "pass" or "redo", "ai_tells":
[...], "story_specific": true, "note": "..."}, ...], "hero": {same fields}}`, naming tells only from
`AI_TELLS` in `scripts/velocity/velocity.py`. Any redo goes to one fresh `velocity-post` director round, which redraws
that scene and renders again, and the reviewer looks again. Then
`python3 scripts/velocity/velocity.py approve out/velocity/<day>/<n> --edition <velocity id>` checks
the scenes and the review and writes `approved.json` with every file's SHA-256. **The upload helper
refuses any velocity media that `approved.json` does not name at that exact hash**, so art changed
after review, or never reviewed, cannot go out.

**4. Copy, written for each platform, at hero depth.** Each platform gets its own words in its own
native style, never the same text pasted and never a headline standing in for a post. The helper
and `check-copy` refuse a velocity post whose body is short of these floors:
- **LinkedIn, the hero platform: 900 characters or more in three or more short paragraphs**, written
  for Texas builders, operators and public officials. The opening paragraph (250 characters or
  more, the caption gate's rule) says what happened in one concrete scene. Then the sourced numbers
  inside the sentences, why it matters to someone running a business, a city or a crew in Texas, and
  the strongest fair point against it at full strength. It ends on one specific question a reader
  can answer from their own work, then at most one hashtag. Professional, confident, no hype.
- **Facebook 300 characters or more in two or more paragraphs**, conversational, with the same
  reporting.
- **Instagram 250 characters or more in two or more paragraphs**, the caption a Reel viewer reads
  after watching.
- TikTok short and spoken, YouTube a title plus a description, X one sharp line, Bluesky plain and
  direct, Telegram a bold headline and two lines, Pinterest a searchable title and description
  (`"pinterest": {"title": ..., "description": ...}`, held to the helper's Pinterest search check).
The post agent writes them in `out/velocity/<day>/<n>/captions.json` (its shape is in the docstring
of `scripts/velocity/publish.py`), and `velocity.py publish` writes `copy_platforms.json` from it as
`{"platforms": {...}}` and runs `python3 scripts/velocity/velocity.py check-copy <copy_platforms.json> --edition <velocity id>` on it;
it must exit 0 before anything uploads. Its `story` line is the seven day story rule, per platform: a
story or beat told in the last seven days on a platform, including by this run's earlier velocity
post, is refused only when every platform in the copy has told it; pick another story. When some
platforms are clear, it passes and the publish helper skips only the platforms that repeat. Only a major new development passes, with `--major "<reason>"` (logged), and the same reason
goes in each of the post's manifests as `story_major` (the agent writes it as `story_major` in
`captions.json` and `publish` does both).
The owner's rules, enforced there and here: no em dashes, colons or semicolons, about 10% fewer
commas than you would use, never the word "pattern", never "it's not X, it's Y", no follow-for-more
or story-every-day line, no link in the post body. No sources line in any post body (owner,
December 6th, 2026, on a LinkedIn post that ended "Sources are...": "I previously told you to put the
sources in as the first comment on the post... that's definitely gonna draw down our engagement").
The sources go in the first comment: put one plain line, "Sources are ...", as `first_comment` in the
LinkedIn, Facebook and YouTube manifests' options, and the helper adds the site link under it. YouTube
may also list them at the end of its description. Every other platform carries no sources line;
attribute inside a sentence only where the claim needs it ("the district's posted agenda lists...").
`check-copy` refuses a sources line on every platform but YouTube, and the helper moves any that
slips through on LinkedIn or Facebook into the first comment.

**5. Route and schedule through the helper.** Who does it (December 17th, 2026): right after `approve`
writes `approved.json`, this session runs
`python3 scripts/velocity/velocity.py publish out/velocity/<day>/<n> > out/velocity/<day>/<n>/tmp/publish.log 2>&1`
in the background over the `captions.json` the post's agent wrote and checked, and reads only the
summary at the end of the log. That one command builds every
manifest this section lists, runs `check-copy`, dry runs them all and, only when every dry run passes,
uploads each through the helper and runs platform coverage, then prints one line per platform. The
main session never spawns a publish agent. When `publish` exits 1, the main session runs the same
command once more (safe: a platform with a durable claim or a receipt is never sent again) and reports
what its summary still lists as owed. One upload per platform, each with the post's edition
ID and segment 0, through `scripts/upload_post_rest.py` exactly as the daily edition's (dry run, then
upload, durable claims, receipts, reconciliation):
- video `reel.mp4` to LinkedIn, Instagram (Reel), TikTok and YouTube (with `youtube_title` and
  `youtube_description`), and `reel_facebook.mp4`, the Reel itself with its music and sidecar, to
  Facebook (Reel). The reel JSON's `music.credit`, when it has one, goes at the foot of every video
  caption (the YouTube description, and the Instagram, LinkedIn, TikTok and Facebook captions), since
  the same CC BY track plays on all of them (2026-12-18, velocity-2026-12-17-1 credited it on two of five);
- Telegram first (owner, December 6th, 2026): submit the Telegram post before every other platform
  of the post (the plan's `submit_order`); the helper gives it that part of the day's earliest slot;
- the hero art to Telegram, X and Bluesky;
- the 2:3 pin to Pinterest, built over the post's own word-free plate with
  `python3 scripts/pinterest_pin.py pin --art out/velocity/<day>/<n>/scene-01-plate.png --title ... --subtitle ... --accent ... --out out/velocity/<day>/<n>/pin.png`,
  never the hero art or a scene as it is, and `reel_pinterest.mp4` only when the pin cannot be built.
  The helper picks its topic board and refuses a pin without a story page, so a post nothing on the
  site covers goes everywhere but Pinterest;
- every manifest of the post names its best page on the site as `site_page` (the record, bill,
  agency purchase, place or topic hub, or article that covers it, checked to exist under `docs/`),
  so the helper's first comment, pin link and Telegram link send readers there (owner, December
  6th, 2026). Leave it out only when nothing on the site covers the story;
- Texas skips Threads for good (owner, December 5th, 2026) and Discord was dropped December 2nd.
The helper puts each post in its own part of the day on every platform, in Central time, and moves it
to the next free velocity slot when one is taken; never pass your own `scheduled_date`. For X it
reads the live count every time (schedule plus history, failed and refused attempts included) and
schedules into the next quarter hour that keeps every rolling 24 hours at the real cap of 10, so a
full window delays the X post rather than dropping it. It skips only when the count cannot be read.

**6. Report.** The Gmail draft and the final report carry "Velocity posts" under its own heading:
per post its story, sources, format and track, then one line per destination with the same states
as the daily edition (SCHEDULED with job ID and slot, PUBLISHED, FAILED, SKIPPED with its reason).
At wake the next night, the velocity posts of the night before are reconciled with the other
"Earlier scheduled posts" exactly as the edition's are, and any FAILED one is reported with its
provider error. A failed or refused destination is never reposted under a new identity; the cause
is named in the report so the Texas daily check can fix it in the lane's code or copy for the next
night, and the story is never posted twice. A destination that failed on a cap that has since
reset (`x_daily_budget_reached`, YouTube's daily upload limit) is not a new post: retry that same
job once the cap resets, through the helper's paced slot, so the story still reaches that platform.

**7. Every story on every platform — OWNER UPDATE, DECEMBER 8TH, 2026.** The owner: "When did I ever
tell you to put stories on only 1 platform and not across all platforms?", "No post should ever skip
platforms" and "if it finds that, it should fix it and make sure the post is going to all
platforms... they don't all have to get posted at the same time, but they at least all have to be
queued." After every upload of the night (edition, alerts, velocity, roundup), run
`python3 scripts/platform_coverage.py --hours 24` (`velocity.py publish` also runs it after each
velocity post and prints the count; a velocity post's missing platform is queued by running
`velocity.py publish` on its folder again, which never resends a claimed platform). It groups every Texas post told or queued in the
last 24 hours into stories and lists, per story, the Texas platforms it has not reached (`missing`)
and those where its beat already ran this week (`blocked`, the seven day rule's own verdict). For
each `missing` platform, open the story's posts, confirm it is the same story and not told there,
and queue that platform's own copy through the helper exactly as step 5 does (the post's media,
copy written for that platform at hero depth, `check-copy`, the helper's paced slot, never your own
`scheduled_date`). A failed destination goes back through retry as above, not as a new post. Then
run the check again. It exits 1 while any story still misses a platform; when the second run still
does, the run fails loudly: the report and the Gmail draft open with `platforms short:` and each
story with its missing platforms and the reason, so the Texas daily check fixes it the next day.
A `blocked` platform is listed in the report, never posted.

