## PHASE 19 — GMAIL DRAFT

The existing email touchpoint, now a delivery copy rather than a social posting gate. **The merge already happened in Phase 18**,
which is why this phase writes nothing to the repository. It is NOT the end of the run: PHASE
19b delivers the deck and its Reel next, then the velocity lane, then Phase 20's nightly check on
its own branch. If
the merge did NOT happen, say so at the top of the email, pass the run branch to `--ref` so the
image links resolve, and tell the reader in one line what single action clears it. The reader has about ninety
seconds and a phone, and the one thing they must be able to do from this email is **post the
deck** without opening the repository.

**THE EMAIL IS BUILT BY `scripts/carousel/gmail_draft.py`. YOU DO NOT HAND-WRITE IT.** This is
the rule and it is here because run No. 2 broke it. That run hand-wrote a long plaintext essay
about how the day had gone, accurate in every fact, with no post copy, no first comment, no PDF
link and no images, and closed by telling the reader which two files to go open. An essay about
the run is not the artifact this phase produces. The builder assembles the post copy, the first
comment, the PDF, the contact sheet and one thumbnail per rendered slide, verifies every linked
file is on disk, escapes the copy so markup cannot break the mail, and puts the score at the top.
Run it, do not reproduce it by hand:

```bash
# gates, degraded and upgrades are small JSON files you write from this run's own results, and
# notes is a plain text file of the account of the day. All four live in out/<date>/tmp/.
python3 scripts/carousel/gmail_draft.py --run <date> --n <N> --title "<title>" \
  --score <score> \
  --gates-file <gates.json> --degraded-file <degraded.json> --upgrades-file <upgrades.json> \
  --notes-file <notes.txt>
```

`--n` is this deck's carousel number, one more than the newest `carousel_no` in
`ledger/carousel/topics.json`. `--score` is the weighted score as `score.json` states it, copied,
never recomputed. **Pass no `--threshold`**: the builder reads the bar from the rubric itself,
and a bar typed on a command line is the one number a run should never supply. `--gates-file` is
a JSON object of gate name to result, taken from the block `gate_status.py --sync` wrote, never
from memory. `--degraded-file` and `--upgrades-file` are JSON arrays, `[]` when there is nothing.
**There is no `--notes` option, only `--notes-file`.** The account goes in a file and the file's
path goes on the command line. The builder refuses an abbreviated option, because until
2026-09-26 it read `--notes "..."` as a path that did not exist and mailed an empty account
without a word.

**FIRST, TAKE THE READING THAT COUNTS.** Phase 17's was interim and everything since then, the
upgrade worker, the commits, the push, the merge, could have stopped the run:

```
python3 scripts/shared/prompt_audit.py
```

This is the LAST thing a run does before the email, so it is the only reading that covers the
whole run. Exit 1 means a call waited on a human and the report names it. **Say so in the notes
file, naming the tool and how long it waited.** Exit 1 with UNMEASURED means the debug log could not
be parsed, which is not a clean result and is worth a line of its own. **Copy the no-stall hook's
section into the notes file as it prints**: armed or not, and each call it refused.

It writes `runs/carousel/<date>/gmail_payload.json`, a committed artifact beside the deck. Then
**prove it is postable before you draft it**, by exit code:

```bash
python3 scripts/carousel/email_check.py --run <date>
```

That gate fails if the payload is missing, is not HTML, omits the post copy or the first comment
verbatim, links a file that is not on disk, or does not state the score. It is the thing that
makes hand-writing the email impossible to ship: a run with no `gmail_payload.json` fails CI, and
a payload that is an essay fails it too. When it passes, call the Gmail connector's
`create_draft` with the payload's `to`, its `subject`, and **its `body` passed as `htmlBody`**.

**`htmlBody`, NEVER `body` alone, and never a summary you wrote instead.** The connector takes two
fields: `body` is PLAIN TEXT and `htmlBody` is the rendered email. On 2026-09-23 a run passed a
hand-written plain text summary as `body`, the nine slide thumbnails never rendered, and the owner
opened a draft with no deck in it: *"you literally didnt even include the deck in the email."* The
payload's body IS the email, with the thumbnails, the PDF link, the post copy and the first comment
already placed. Pass it whole as `htmlBody`. A plain text `body` is only ever a fallback beside it.

**Then read the draft back** with `get_draft` and confirm it carries the slide images before you
report it. A draft you have not looked at is a draft you are guessing about.

The mailbox is the `DRAFT_TO` module constant in the draft scripts, and it is documented in
`CLAUDE.md`. It is written down in exactly those two places on purpose, so a repoint is one edit.
Never pass the account-relative `me`: the connector rejects it outright, and every run that tries
burns a step rediscovering the address.

The prose you DO write is the account of the day, and it goes in the fields the builder takes,
not around them: the honest score, what the gates said, what degraded through `--degraded-file`,
and the machine upgrades from Phase 17 through `--upgrades-file`. What the record did (verified,
admitted, held, deferred) belongs in the notes file. Everything a reader acts on, the builder
places.

**DRAFT ONLY. NEVER SEND.**

---

## PHASE 19b — DELIVER THE DECK AND ITS REEL TO EVERY PLATFORM (never skipped)

Owner, December 16th, 2026: "I need for Texas to not skip its reel." And December 7th: "We don't
skip days... ever." This phase is DAILY SOCIAL DELIVERY, run now, in full, for the edition Phase
18 merged. It is not optional and it is not a lane that can be left out of a
long night. The December 15th run merged the Kodiak deck, wrote this draft and stopped, and the
deck reached no platform. No step failed. That is the failure this phase exists to end.

Delivery is commands, not a read. `scripts/deck_publish.py` writes every manifest and runs every
upload through `scripts/upload_post_rest.py`, whose caption gate, story rule, pacing and durable
claims enforce DAILY SOCIAL DELIVERY's rules in code, so this phase does not read the top of
`prompts/daily_routine.md` or older manifests to learn the shapes. Use `D=out/<edition>/reel` and
`R=runs/carousel/<edition>`.

1. **Build the deck Reel so its first cut passes** (owner, December 9th and 10th, 2026: review is a
   backup, hard-capped, and by the last round the best cut ships; December 8th: every story reaches
   every platform of its brand; nothing paid for is thrown away). On December 17th the Reel was built
   on still plates with no plan, refused by the check and the gate, and never posted. Each build in its
   own folder:
   - **Moving plates.** `python3 scripts/carousel/reel_plates.py --slides-dir $R/slides --out-dir $D/plates`,
     then `python3 scripts/carousel/motion_plates.py --slides-dir $R/slides --out-dir $D/plates --strict`.
     **Run it in the foreground or wait on it, alone.** Nothing else renders on the machine while it runs:
     no second plates run, no velocity build, no art render. On December 23rd two concurrent runs
     starved WebGL, both hit their time limits and only four of nine plates existed by morning. If
     one run would outlast the shell limit, render the slides one at a time (`motion_plates.py
     --out-dir $D/plates --strict $R/slides/slide-NN.html`, about twenty minutes each, measured December 26th) in one background
     loop.
     Each slide's artist rigged its story parts with `TXT.act` and `TXT.film`, so each plate acts; the
     strict run measures every plate with the sound and motion check and names a slide that is
     `unrigged` or `weak`. Send those slides, all at once, to ONE fresh `carousel-slide-artist` (brief:
     `rig only`, the slides dir, the slide numbers and the measure it printed; it rigs parts that turn,
     flex, flicker or change state and changes nothing it was not told to), then run the strict
     command again on those slides.
   - **The animatic.** `python3 scripts/deck_reel.py --out $D/build1/deck_reel.mp4 --pinterest-out $D/build1/deck_reel_pinterest.mp4 --copy $R/copy.json --plates-dir $D/plates --date <edition> <the released slide images in order> > $D/build1/reel.json`.
     Its `deck_reel.mp4.render.json` holds the script and the voice spans.
   - **The room, two rounds at most** (`"lane": "deck"`; `director_room.py` caps it at two). Folder
     `$D/room`: copy `$R/copy.json` in and write `vo_script.txt` from the render manifest's `script`.
     ONE fresh `film-director` writes `$D/room/scene_plan.json` (`"lane": "deck"`, one shot per slide,
     every line of `vo_script.txt` word for word, each shot's action the rigged part that moves on the
     line's accent word) against the animatic's frames (`python3 scripts/video_gate.py frames $D/build1/deck_reel.mp4 --out $D/room/dailies`).
     Then one `velocity-room-critic` (four seats, one pass, the folder `$D/room`, the deck's facts are
     in `copy.json`) and one `velocity-room-judge`, exactly as a velocity post's room. A later round's
     director is a fresh `film-director`. At round two the judge releases the best round at the cap
     and seals it with `python3 scripts/director_room.py approve $D/room/scene_plan.json --script $D/room/vo_script.txt`.
   - **The cut.** `python3 scripts/deck_reel.py ... --plan $D/room/scene_plan.json` into `$D/build2`
     (the same command, the voice and the beat restored by `paid_outputs.py restore`, so it pays for
     nothing twice), then `python3 scripts/video_fix.py check $D/build2/deck_reel.mp4 --facts $D/build2/reel.json --out $D/build2/fix.json`.
     A refusal is fixed and built again with `--fix`, free, three builds at most.
   - **The cut review, two rounds at most.** One `film-judge` watches the cut
     (`python3 scripts/video_gate.py frames <file>`) and writes `<file>.review.json` with
     `"round": 1`. A hard fail or a score under the bar goes to one fresh `film-director` to fix the plan
     or the rig, one free rebuild, and the same judge looks again (SendMessage) as round two. **Round two
     releases the best cut**: the judge writes the review of the best-scoring build with
     `"released": "cut_cap"`, `"round": 2` and `earlier_rounds` (each earlier build's `video_sha256` and
     score). `video_gate.py` ships that cut with no score bar and no ship verdict; only a wrong fact, a
     real likeness or brand mark, or a deformed or blurred face still holds it, and that is fixed on
     the spot (the slide's artist, one free rebuild), never shipped and never left held. Then
     `python3 scripts/video_gate.py check <that build>/deck_reel.mp4` passes.
2. **Write `$D/social.json`**, the only words no released file has: three X posts (the main post,
   then two extras, one of them naming a slide to carry), the Telegram alert, the Bluesky post, the
   TikTok headline and the pin's title, description, alt text, hook and dek, plus the YouTube title
   and description when the Reel posts. Its exact shape is at the top of `scripts/deck_publish.py`.
   Write them from `$R/copy.json` and `$R/caption.txt`, link free, each under its platform's own
   rules in `prompts/daily_routine.delivery-rules.md`.
3. **Publish it with one command:**
   `python3 scripts/deck_publish.py <edition> --dir $D --reel $D/buildN`, build N being the cut the
   gate passed. It sends the Reel to Instagram, Facebook (its own music cleared copy) and YouTube, the
   PDF to LinkedIn, the photos to TikTok, the slides as a thread to X, the cover to Bluesky, the pin to
   Pinterest and the slides to Telegram first, each dry run before any upload. Exit 1 names what is
   still owed and why: fix that (usually a line of `social.json` the caption gate refused) and run
   it again. A rerun never resends a claimed post. The Reel is never held for its quality: the last
   cut round ships the best cut. `--held "<motion_plates.py's traceback>"` is only for a motion engine
   that cannot render here at all (a traceback, not a refusal); then the photo carousel goes to
   Instagram and Facebook tonight and the Reel posts the moment the engine is fixed. Only if the
   publish command itself breaks deliver by hand under DAILY SOCIAL DELIVERY at the top of
   `prompts/daily_routine.md`.
4. **Catch up yesterday's deck.** `python3 scripts/deck_delivery.py owed` checks tonight's edition
   and the one released the day before. When it names yesterday's (a deck whose own run delivered
   nothing, as December 15th's), deliver it the same way, steps 1 to 3, with its own edition id and
   its own folder (`out/<that edition>/reel`). Never further back.
5. **Prove it.** Run `python3 scripts/deck_delivery.py owed` until it exits 0. Exit 5 names the
   edition and the platforms still owed: go back and post them. Exit 6 means it could not read the
   release or the delivery state: run it again and report it. The Stop hook refuses to end the run
   while it exits 5, and `paid_outputs.py verify` exits 5 too.

Report each platform's post, the Reel's mode (narrated, music source), its room and cut rounds, and
whether its cut was released at the cut cap. Then the velocity lane, then Phase 20.

---

## PHASE 20 · NIGHTLY CHECK AND FIX (OWNER UPDATE, DECEMBER 7TH, 2026)

The owner's separate "Texas daily check" watch could not open the repositories, so it found
problems and fixed none of them. Their rule is that a check fixes what it finds ("if they find
something broken, then I want it fixed"), and that no second automation spends tokens beside this
one. So the check now lives here, as the last thing this run does, after Phase 19b's delivery and the
velocity lane.

**Isolation, the same as the velocity lane.** Nothing in this phase delays, retries or fails the
edition. The edition merged in Phase 18, its draft exists from Phase 19 and Phase 19b delivered
it, so by the time this phase starts the night's work is already shipped. If `deck_delivery.py owed`
does not exit 0 here, Phase 19b is not done: go back and finish it first. If this phase errors, say so in the final report
and stop. Never touch the edition branch here.

**Scope.** Texas only, never Alaska AI. Look at the 24 hours before this run woke. Work cheaply:
the coded check below reads Upload-Post history and the scheduled list for profile `default`, the
repositories' recent workflow runs and the live page once, so where you still need a look it is one
look per item (`scripts/upload_post_rest.py read` or the Upload-Post tools), and you dig deeper only
where something looks wrong. Talonsturgill/TexasAIDispatch
makes the nightly film. Attach it with `add_repo` when an item needs its files or runs.

**Run the coded check first (2026-12-17).** On December 17th this phase took 78 tool calls, each
re-sending about 100K tokens of the night, to read posts, schedules, runs and pages one by one. Most
of the checklist is mechanical, so code decides it now. The first command of this phase is

    python3 scripts/nightly_check.py --since <ISO time 24 hours before this run woke> --reel <edition-scratch>/deck_reel.mp4 --json out/<date>/nightly_check.json

It reads each source once through the repository's own helpers and prints one line per checklist
item, numbered as below (C is every story on every platform, T is Threads, W is workflow runs, P is
paid outputs and owed posts): OK, FLAG with its evidence (post, platform, time, error), or NEEDS EYES
with the post or file to look at. An OK line is done: do not read its item again. Dig only into the
FLAG and NEEDS EYES lines, using that item's instructions below, and start from the evidence on the
line rather than a fresh read of everything (the full evidence is in the `--json` file). A line that
says "could not read" is a FLAG: check that item yourself, one look. Its caption audit runs read
only, so item 17's `--fix` audit runs when line 17 is not OK. Exit 0 means every line is OK, exit 3
means some line needs you, exit 2 means the check itself broke: then work the checklist by hand,
cheaply, and say so in the report.

Standing rules the check judges against (supersede anything older):
- **Music.** Lyria beats play on about one deck Reel in three, one film in three, the weekly
  roundup every other week and one velocity post a day, fresh for that video, with no credit, and
  never two Lyria turns back to back. Every other video plays its rotating Kevin MacLeod track with
  its credit. Facebook gets the same video and music as every other platform. Pinterest copies are
  silent. A beat that can't be made falls back to its MacLeod track, never to silence.
- **No two posts in a row use the same track** (owner, December 5th, 2026), across the deck Reel,
  roundup, velocity posts and film, which share one rotation and play log.
- **Threads is dropped for Texas** (owner, December 5th, 2026). Never flag it as missing or failed
  and never reconnect it. Report Threads only if a Texas post actually went there.
- **X's real cap is 10 posts in any 24 hours.** Never hold a post back for a smaller limit, and
  state a count only after pulling it live.
- **Caption rules are enforced in code.** Sources only in the LinkedIn first comment. LinkedIn
  opens with one full paragraph, never a one-line headline or an X copy. No links in post text, no
  follow lines, no em dashes, colons or semicolons, nothing about team size or how the brand is
  built.

The checklist:
1. **Film.** Last night's film shipped with its own art direction, posted on every Texas platform
   with no failures, and its captions carry the closing viewer question.
2. **Deck Reels** on Instagram, Facebook and YouTube posted at about 40 to 80 seconds, with the
   voice clear over ducked music, large readable headlines, and the credit card at the end on a
   MacLeod turn.
3. **Scheduling.** Each post published within about 30 minutes of its slot, nothing failed or stuck.
4. **X @TexasAIDocket.** Posts near their slots, none failed or duplicated, never over the cap
   by the live count.
5. **Bluesky, Pinterest, Telegram.** Each daily post landed on time. Telegram shows the bold headline and
   story link, and each pin links to its story.
6. **BILLS.** On Tuesday and Thursday the Instagram caption ends with the comment BILLS ask, and on
   no other day. The BILLS auto-DM rule is active, and any BILLS comment got its DM in the logs.
7. **Weekly roundup** (Friday, or its weekend catch up). Posted on Instagram, Facebook, YouTube,
   Bluesky, LinkedIn, TikTok, Telegram and X with no failures, with three to five sourced moves.
8. **Coverage record** on texasaidocket.com updated today, with no covered lead presented as new.
9. **Homepage "Open now" panel** shows only verified deadlines that are still open, the federal
   comment window that runs until January 19 among them while it is open.
10. **View tracker.** The daily view scorecard refreshed in the last 26 hours with real per-post
    views, and last night's film and deck runs read its directive.
11. **Pinterest silence.** Every Texas video pin used the silent copy, every other platform's copy
    has its music, and nothing was muted or flagged for copyright.
12. **Homepage freshness.** Fetch https://texasaidocket.com/index.html (the bare address can be a
    cached copy hours old). The newest folder under /articles/ is the homepage's "Our latest
    article" and the footer "Revised" date is today or that story's date. If the live page is
    behind but main's `docs/index.html` is current, the deploy did not run: re-run the failed jobs
    of the latest `guards` run on main's head, or dispatch `pages` with `guarded_sha` set to main's
    head once guards are green. If main's `docs/index.html` is behind, fix the build. Confirm on the
    live page afterwards.
13. **Fresh tracks.** List the last 24 hours of Texas video posts in posting order with each one's
    track (from the credit, or "Lyria"), and confirm no back to back repeats, every credit names the
    track actually used, and Lyria posts carry no credit. If the order broke, find why the rotation
    allowed it.
14. **Velocity lane.** The three `velocity-<date>-1` to `-3` posts each landed as a video on
    LinkedIn, Facebook, Instagram, TikTok and YouTube, one image on X, Bluesky and Telegram, and a
    silent pin on Pinterest, in morning, midday and evening slots, on stories that repeat neither
    the deck, the film nor an earlier post. If a run listed a local fallback track, add it to
    `scripts/music_rotation.py` OTHER_USES.
15. **Facebook music.** Each new Facebook video carries its music, Lyria played only on its turns
    with no credit, and a beat that failed fell back to its MacLeod track rather than posting silent. Search Upload-Post Facebook data
    and the owner's mail for any new copyright claim or Rights Manager notice. If one came in,
    report which video and track, and leave the music setup as it is for the owner to decide.
16. **Reel voice.** The newest run's record shows the Gemini voice was made (no fallback to music
    only), sits clearly over the music, says Texas names right, and is on the Instagram, Pinterest
    (no music) and Facebook (with music) copies. If it fell back, read why and fix it, whether
    `GEMINI_API_KEY` didn't reach the script, a name needs its pronunciation, or the call itself
    failed.
17. **Caption gate.** Every Texas post of the last 24 hours, on every platform, went through the
    gate and its read-back and follows the caption rules above. Run
    `python3 scripts/caption_gate.py audit --hours 30 --fix --log out/<date>/check_caption_audit.jsonl`
    and read live captions where the audit can't. If a post broke a rule, find why the gate or the
    read-back let it through and fix that.
18. **Seven day story rule** (owner, December 7th, 2026: no story, and no topic, twice inside
    seven days, unless something is massive; December 8th: "It should be per platform on the
    deduplication checks"). Run `python3 scripts/story_guard.py recent` and read it for any story or
    beat that ran on two different days this week ON THE SAME PLATFORM, across the deck, the film,
    velocity posts and one-offs. The same story on X one day and LinkedIn the next is allowed, not a
    finding. Posts the owner asked for (`operator-` editions, logged in
    `ledger/story_guard/overrides.jsonl` as `operator`) are never findings either: his rules never
    block what he asks for. Every Texas
    publish receipt of the last 24 hours carries a `story_check`, every `story rule:` skip is
    listed in the report with what it matched, and every `story_major` pass is in
    `ledger/story_guard/overrides.jsonl` with its reason. If a repeat got out, find why the check
    missed it and fix the check, not the post.

**Queue it; the morning fixes it (owner, December 11th, 2026).** The owner's rule still holds,
"if they find something broken, then I want it fixed", and the fixing now happens in a separate,
small session, because a fix made at the end of this long run re-sends the whole run's context on
every step. So this phase fixes nothing itself. Each broken thing goes into
`knowledge/carousel/MACHINE_QUEUE.md` in its one-line format, with its evidence and the proposed fix
at its cause, and its signature starts `check-` (for example `check-deck-reel-facebook-no-music`),
which is how the **Texas Machine Fix** routine (`prompts/machine_fix_routine.md`, 9 AM Central)
knows to fix it the next morning rather than wait for the weekly pass. A defect already open is
never added twice: raise its `repeat` count in place. Commit the queue under `upgrade` on a fresh
branch from the latest `main` named `claude/daily-check-<date>`, push with `scripts/shared/push.sh`,
open a ready pull request, and merge it once CI is green on its head commit, exactly as CLAUDE.md's
merge policy says. Two things are still done here, tonight: re-running a failed workflow, and a fix
tonight's own edition or posts need in order to ship (the FAILURE PROTOCOL's). A fix this prompt's
own file would need is written as a proposal in the report, because the routine is the owner's. Never publish, delete or re-post social posts by hand,
never send DMs, never change accounts, credentials, connections or posting schedules, never spend
money, never bypass branch protection or skip checks.

**Paid outputs, the last command of the run (owner, December 8th, 2026).** Run
`python3 scripts/paid_outputs.py verify`. Every upload `scripts/upload_post_rest.py` gets accepted
marks this run's paid outputs published. Exit 3 means this run paid Gemini and published nothing:
that is never clean. Exit 4 means tonight's velocity posts are owed (see the Velocity lane): make
them, or record the real cause with `velocity.py short`, then run `verify` again. Exit 5 means a
released deck is undelivered (PHASE 19b): deliver it, then run `verify` again. Exit 6 means the deck
check could not read the release or the delivery state: run `deck_delivery.py owed` and report it. Put its `PAID AND PUBLISHED NOTHING` line, the count and the `paid-assets`
folder in the final report and in the run record. The outputs stay kept, and the next run's wake
brings them back.

**Report.** The run's final message carries one short line starting "Nightly check:". If all was
clean, "Nightly check: clean." Otherwise say what broke and that it is queued for the 9 AM fix, with
the queue's pull request number, or what was fixed tonight because tonight's posts needed it.

---

