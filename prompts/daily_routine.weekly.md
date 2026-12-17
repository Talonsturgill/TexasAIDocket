### Weekly roundup, "What moved in Texas AI this week" — OWNER UPDATE, DECEMBER 2ND, 2026

The owner asked for a weekly "what moved in AI this week" post for the brand, built into this
nightly run (no new routine, no review step), and tuned to what works on each platform. It is one
more edition of its own, `weekly-<Friday YYYY-MM-DD>`, posted through the same helper, durable
claims, history reconciliation and receipts as the daily edition. Texas profile `default` only.

**When.** Run `python3 scripts/weekly/roundup.py due --date <run date>`. Exit 0 means this run is a
roundup day and prints the `edition_id`, the week (Saturday to Friday, by run date) and its label.
The run dated a Friday, which fires Thursday night, builds it, so it posts on Friday. A Saturday or
Sunday run is a catch up: it builds the roundup only when `state --edition-id <weekly edition>`
shows no entry for it at all. When entries exist, any run on those days only reconciles them
exactly as the daily edition's are reconciled (poll, record, never post again). Exit 1 means it is
not a roundup day: do nothing here. Decide this before the daily edition's X extras go out, because a roundup day
changes them (below).

**Isolation.** The roundup comes after every delivery of the daily edition has been submitted, X
extras included. A roundup problem of any kind (no qualifying moves, a red check, a render failure,
a refused or skipped platform) never delays, retries or touches the daily edition and never fails
the run. When the daily edition did not ship, still build and post the roundup at the end of the
run if the social preflight passed, because it rests on the record and not on the day's deck.
Report it in the Gmail draft and the final report under its own heading, "Weekly roundup", one line
per destination with the same states as the daily edition.

**Gather.** `python3 scripts/weekly/roundup.py inputs --date <run date> --out out/<date>/weekly/inputs.json`
writes the week's candidates, all read from the repo's own ledgers after this run's merge, so pull
main first: the week's decks, docket items that moved (history lines dated in the week, leaving out
the re-verification sweeps) or were admitted, AI bills the Legislature's own history shows filed or
moved, state agency AI purchases first seen this week, the next three weeks of key dates, counts,
and the days left before the Legislature convenes on January 12th, 2027. Items admitted on a day
that admitted more than 20 are flagged `bulk_sweep`: a coverage sweep of the record, not news by
itself, so never lead with one, though a single admitted item with real weight may stand on its
own. Read the candidates' own record before you pick.

**Pick three to five moves.** The biggest things that changed for Texas AI in the week, the ones a
Texan who follows this would forward. Weigh in this order: a decision that took effect or a vote
that passed, money (a tax deal, a purchase, a grant), a new bill or a bill that moved, a deadline
or vote now set, a new filing in a live rulemaking. Prefer variety across places and kinds. A move
the week's decks covered may appear, written fresh. Concrete over abstract, Texas first, the number
in the headline when the move has one. While the Legislature is out of session and a bill moved,
tie it to the January 12th convening. Never pad: three strong moves beat five with filler. With
fewer than three moves that pass the check, post nothing this week and report the roundup as
NOT_APPLICABLE, "fewer than three sourced moves".

**Write the spec** at `out/<date>/weekly/roundup.json`:
`{"edition_id": "weekly-<friday>", "moves": [{"kicker", "headline", "line", "source": {"kind":
"docket"|"bill"|"agencyai", "id"}, "source_url"}, ...]}`. The kicker names the place or body
(40 characters at most), the headline is the move in one plain sentence (90 at most), the line is
the one detail a reader would repeat (190 at most). Every fact comes from that record, and the
`source_url` is one the record already cites, the primary one where there is a choice (the
Comptroller's packet before a news story, the Legislature's bill page for a bill). Say who reports
a fact when only a news story carries it ("Community Impact reports"). Then
`python3 scripts/weekly/roundup.py check --date <run date> --spec <spec>` must print ok. It refuses a
record that did not move this week, a source the record does not cite, any figure of two or more
digits not in the record, a repeated record, a link or domain, and the owner's banned characters
and constructions. Fix the words, never the check.

**Render.** `python3 scripts/weekly/roundup.py render --date <run date> --spec <spec> --out-dir out/<date>/weekly/cards --reel`
checks the spec again and draws the brand cards (1080 by 1350, the flag-blue strip and star, the
night field, Fraunces and Manrope): a cover listing the week's headlines, one card per move with its
source named, and an end card with the Legislature countdown. It writes JPEGs, a PDF for LinkedIn
and the roundup Reel through `deck_reel.py` (whole-card mode, narrated with Gemini TTS exactly as
the deck Reel is, its rotation track and credit end card, or every other week a fresh Lyria beat with
no credit, 88 seconds at most; record its `music` like the deck's and
its `voice` block like the deck's), and `render.json` with every path and hash. Whole still cards
are a slideshow to the sound and motion check, so before the render draw each card's art as a rigged
scene with no words (`card-NN.html`, cover through end card, with `window.txMotion`: the week's
moves arriving, the countdown ticking, the map and the people in them moving), render them with
`python3 scripts/carousel/motion_plates.py out/<date>/weekly/scenes/card-*.html --out-dir out/<date>/weekly/plates`,
and add `--plates-dir out/<date>/weekly/plates` to the render, so the Reel sets each card's words from
`copy.json` over its moving art. Then run `scripts/video_fix.py check out/<date>/weekly/cards/roundup_reel.mp4 --facts out/<date>/weekly/cards/roundup_reel.json --out out/<date>/weekly/cards/fix.json`
and loop with `--fix` as that section says until it passes. Look at every card and one frame
of each card in the Reel before upload, as for the deck. A Reel failure drops only the platforms
that need it (below); report them BLOCKED.

**Per platform.** One logical delivery each (`edition_id` `weekly-<friday>`, `placement` `feed`,
`segment_index` 0), with the same bindings and options the daily deck's manifests carry (the
verified `facebook_page_id`, `target_linkedin_page_id`, TikTok's `description` and so on). The
helper schedules each into that platform's next free hot slot after the daily edition's posts. Copy
is fresh for each platform, from the spec's facts only, under every copy rule of the routine: no
link, URL or domain in the text, no em or en dash, semicolon or colon, never "pattern", never
"it's not X, it's Y", zero or one real hashtag, and no follow line.
- **Instagram and Facebook**, the Reel (Facebook gets `roundup_reel_facebook.mp4`, the Reel itself
  with its music and sidecar, as for the deck; credit the music only when `music.credit` is non-empty). Reels are where these accounts reach people. The caption's
  first line names the week's single biggest move in plain words, then one short line per other
  move.
- **YouTube**, the Reel as a Short. Title of about 60 characters a Texan would search, such as
  "What moved in Texas AI this week, Dec 4", no colon. The caption as `youtube_description`.
- **LinkedIn**, the PDF as a document post. LinkedIn readers reward the one insight, so open with
  what the week means for Texas businesses, agencies or the Legislature in one or two sentences,
  then one short line per move. No hashtag stack.
- **TikTok**, the cards as a photo carousel, with a short caption that hooks on the biggest move.
- **X**, ONE post with ONE image, the cover card (`media_type` `photos`). The first line is the
  week's biggest move with its number, then one line naming the rest, under 280 weighted
  characters. It counts against the same rolling X budget as an X extra and takes an X extra slot,
  so on a roundup day submit only X extra 1 for the daily edition and skip extra 2 (reported X
  extra 2 NOT_APPLICABLE, "roundup day"). When the budget is full the helper skips the roundup's X
  post with exit 4: report it SKIPPED and carry on.
- **Threads**, SKIPPED (dropped by the owner December 5th, 2026).
- **Bluesky**, the Reel, two sentences, the biggest move and the count of the rest,
  `bluesky_alt_text` describing the cards. #TxLege only when a move is a bill.
- **Telegram**, the cards as one album, the title line "What moved in Texas AI this week" then one
  short line per move, `telegram_link` the home page.
- **Pinterest**, NOT_APPLICABLE. A pin earns its reach over weeks as an evergreen explainer, and a
  dated weekly news list goes stale before it would be found.
- **Discord**, SKIPPED (dropped by the owner).

Order: Instagram, Facebook, YouTube, LinkedIn, TikTok, Bluesky, Telegram, X last, the same
order and isolation as the daily edition. Dry run each manifest first. Record every destination in
the durable state, the Gmail draft and the final report, with its scheduled Central time, and the
roundup's own permalinks once published. The roundup's moves and their sources go in the draft too,
so the owner sees what was claimed and on what source.

### Weekly growth pass — OWNER UPDATE, DECEMBER 5TH, 2026

This replaces the separate weekly growth routine (owner, December 1st, 2026: "keep finding ways to
grow the Texas AI Docket publication", and December 2nd: be on the first page of Google, and "just
focus on making such a good publication that people want to do our stories"). It runs inside this
run on the weekly day only, so it costs one short pass a week and nothing on the other six nights.
Texas only. Alaska AI is a separate publication and is never read, touched or combined here.

**When.** In Phase 17, after the weekly machine pass decision and before the commit that precedes
the merge, so its changes ride this run's one pull request and its one CI run. It is due when
`roundup.py due --date <run date>` exits 0 and no `runs/carousel/*/growth.json` already names this
week's `weekly-<friday>`. So the Friday run does it, and a Saturday or Sunday run catches it up only
when Friday's left no record. Any other night, skip this section entirely.

**Budget.** One pass, no panel, no subagents, about twenty tool calls, read only tools for the
numbers. It is the cheapest part of the weekly day and it stays that way. A growth problem of any
kind is reported and dropped, never retried, and never touches the edition, the roundup or the merge.

**1. Measure** with what this run can already read, never a new account or tool: Upload-Post read
tools for profile `default` (per platform followers, views and the week's best and worst posts,
naming the LinkedIn page `78748279` explicitly or the numbers come back for the wrong page), the view
loop scorecard, the newsletter subscriber count where a helper exposes it, and the live site.
Compare with last week's `growth.json`. Say plainly which numbers could not be read.

**2. Pick one to three improvements** with a confidence level each (high, moderate or low), the
ones most likely to grow readers, search reach and the quality that makes others want to cite our
stories: titles, descriptions, structured data, internal links, page speed, a page a search shows
demand for, a caption or format change the week's numbers point to. Never a press pitch, link
outreach, a follow line, a new platform account, a new routine, workflow, cron or scheduled job,
money, or a change to accounts, credentials, connections or posting times.

**3. Ship them on this run's branch.** Commit with the narrowest lane that owns each file:
`TXDOCKET_ACTOR=daily` for `scripts/site/**` and other daily files, `TXDOCKET_ACTOR=upgrade` for the
machine's files, and the `human` escape hatch only for a site template or page the site build needs,
named in the run record. Never `CLAUDE.md`, `ownership.yaml`, `.github/**`, `.githooks/**`,
`.claude/**`, the routine's rules or any copy rule. Run the local gates the run already runs and revert
any growth change that fails one. Every rule of the routine holds for any copy it writes.

**4. Record** `runs/carousel/<date>/growth.json`: `week`, each number with its source and last
week's value, each change with its files, reason and confidence, anything reverted and why, and the
next lever. The Gmail draft and the final report carry it under its own heading, "Weekly growth",
in under 80 words.

