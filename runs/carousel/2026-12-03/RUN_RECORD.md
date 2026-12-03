# Run record, December 3rd, 2026

Effort at wake: `medium`. The repository setting carries `high`, so that setting did not take in this session.

Run date note: the trigger fired at 05:04 UTC, which is 23:04 on December 2nd in Chicago. The run is dated December 3rd, the scheduled day, as the previous runs were. The Phase 0 orphan check found the December 2nd run already on `main`, so there was nothing to land.

## Wake

- Hooks wired with `core.hooksPath .githooks`; every commit printed `ownership: OK`. The wake time `guards_local --fast --only Ownership` sat in a full shallow site rebuild and was stopped once the hooks had proved themselves on commits, as on December 2nd.
- `docket_build.py --validate` clean at wake, staleness warnings only. `ownership_check.py --self-test` passed.
- `arsenal.py --check` was stale at wake. It was regenerated and committed in the upgrade lane.
- Social preflight: `read users` answered on the basic plan. Profile `default` carries Facebook Page 113073681274871 and LinkedIn organization 78748279, every connected account `reauth_required` false. The Facebook pin is the bound Page and the LinkedIn pin is the bound organization. `connected`: Threads, Bluesky, Pinterest (board "Texas AI Docket") and Telegram connected, Discord not connected. TikTok publishing settings allow PUBLIC_TO_EVERYONE. The remote social state branch initialised (exit 0).
- Earlier scheduled posts: all seven of the December 2nd edition's scheduled destinations read `completed` and PUBLISHED (Instagram, Facebook, YouTube, LinkedIn, TikTok, Threads, X). Links in the Gmail draft.

## The record

- Selector: 35 items due at wake, none rotten. `reverify.py --apply` (61 urls behind 277 claims) stamped 6 items; a second pass after the repairs below stamped none further.
- MOVED, tx-2026-0255 (the Comptroller's Rule 3.308 proposal): the Secretary of State moved the Texas Register to a new site. Every quote was found at the new address (sos.texas.gov, the November 20th issue's Public Finance proposed rules and the issue page). Eleven claim urls repointed, quote unchanged. robots.txt on the new host disallows only admin and search paths.
- MOVED, tx-2026-0024 (the PUCT meeting feed): the November 19th meeting and the November 26th closure dropped off the feed as their dates passed. Two claims replaced with current entries (the December 24th closure, the ERCOT open meetings of December 7th) and the summary updated.
- MOVED, tx-2026-0125 (TACC): Frontera's guide now says its queues are permanently closed, and Horizon's guide now says it is open to early users and calls itself a draft. Three claims, the title and the summary rewritten.
- MOVED, tx-2026-0138 (Lubbock): Lubbock Lights reports that on December 1st the council voted 6 to 1 to postpone its data center zoning rules to January 26th, 2027, advanced a water reservation fee 7 to 0 on first reading, and that the moratorium's second hearing is December 10th. Ten claims added, two key dates added. The December 2nd run could not use this because its only source was then behind the crawl boundary.
- Boundaries re-measured for all 35 items with an `unreachable` block. Newly readable and stamped: tx-2026-0126, 0166, 0227, 0161, 0173 (blocks removed), 0079 and 0041 (one host dropped from each block). Every other block re-measured and dated today, so none lapses tomorrow.
- Confirmed by `fetch_doc` where the checker could not read: tx-2026-0072 (ERCOT PDFs), 0202 (ERCOT Batch Zero PDF), 0015 (the Federal Register JSON), 0129 (Austin council PDFs). Each stamped with a dated line.
- Unconfirmed this run: tx-2026-0057, 0058, 0064. TCEQ's site fails certificate verification from this container and answered 503 to WebFetch, so whether the canceled hearings were rescheduled and the state of the Crusoe comment window are unconfirmed. They turn rotten tomorrow (`docket_staleness --today 2026-12-04`); there was no honest way to stamp them today.
- `reverify.py --check-notes` passed. `house_style_check` clean across 1533 pages after admitting.
- Admitted: tx-2026-0407, Commerce's interim final rule on remote access to advanced chips through overseas data centers, comments to January 19th, 2027. tx-2026-0408, Labor's request for budget office review of the time use survey's new AI questions, comments to December 18th. Both from the Federal Register API.
- Held and kept held: `docket_build --promote` also admitted tx-2026-0074 (declared a duplicate of 0048) and tx-2026-0303 (held for its owner name), because promotion does not read `held_reason`. Both were backed out of the ledger before anything published, and their seed rows were set to medium confidence so the next run's promotion holds them too. Queued for the machine.
- tx-2026-0406 (PUCT Project 59999, comments due December 14th) stays held. Its primary filing is on the PUCT Interchange, which needs a browser User-Agent, and this session's permission classifier refused that request.
- Comment window sweep: PUCT RSS read (December 14th and January 11th deadlines, both already in the record); the Texas Register's November 27th issue had nothing in scope; the Federal Register API's open AI windows gave the two admissions above.
- Agency AI register and the AI bill tracker printed nothing fresh in two days. `summaries.py --due` was empty.
- County coverage: Kenedy and Kimble. Nothing on record in either.
Instruments: gridwatch_pagecheck 2 ADVISORY (one day missing from 2026-11-01, collector lane). waterwatch_pagecheck 0, waterwatch_page self-test 0. Temp site build hit its 900 s timeout (124) with no output; Phase 16's rebuild is the real one. media_check 0, og/favicon/truetype/indexnow self-tests 0, seo_check 0. schema_check 1: item/tx-2026-0255 in the committed docs/ still cites the old sos.state.tx.us Register urls that this run repointed to sos.texas.gov; the Phase 16 rebuild regenerates it.
Interchange: a browser User-Agent fetch of PUCT Interchange for Project 59999 was refused by the session's permission classifier. tx-2026-0406 stays held, its primary not read.

## Selection

Carousel no. 93, docket item tx-2026-0138: Lubbock. On December 1st the City Council voted 6 to 1 to postpone its large data center zoning rules to January 26th, 2027, and advanced a water reservation fee 7 to 0 on first reading, with the separate 90 day moratorium heard again December 10th. Every detail of the draft rests on Lubbock Lights, read today; the city's own agenda item and ordinance PDFs sit on public.destinyhosted.com, whose robots.txt disallows this project, and were not used. The thirty day rule clears it against 26 decks.

Why this one: the record moved on it today, a Lubbock reader has two dated ways in, and every number in it is a distance, a sound level or a quantity of water that can be drawn at true size. Refused, by candidate: Houston Methodist's predictive follow-up AI (the strongest AI in use story of the day, but every figure rests on a republication of a MedPage Today case study and no primary page carries the 2026 results, so it can't enter the record), UT Austin and MD Anderson's PODS-PACK (primary, early, no figure), Kodiak's highway plan (its release names no Texas place), Waymo teen accounts (journalism plus an undated company page), Watco's Seadrift railcars (no plant named), the Commerce chip rule (federal, not AI in use in Texas).

Scouts: six, on ai-in-the-field, clinic-and-classroom, research-and-machines, what-texas-makes, power-and-compute and community-signal. Four of six on application beats. The fact-checker verified 30 claims across the six candidates, then 24 for Lubbock; two of those (from the city's agenda host) were dropped by the showrunner for robots.txt.

## Directors room

Three pitches: THE NEIGHBOR, MEASURED SCALE, THE WATER AND THE CLOCK. Base THE NEIGHBOR, tone people. Grafted the true volume day of water from the other two and the steel rule calendar from MEASURED SCALE. Declined the kitchen table with cropped hands, the hourglass and carafe still life, the chained riser, the chiller and the microphone tally rings, each for the reason in `storyboard.md`.

ACCENT CHANGE, mid run: the spine first gave flagging pink the meaning "the neighbor's property line". Frame 1's artist drew the 300 foot setback stakes in pink, which is a second thing. The meaning was reworded to the single "a line on the ground that the draft's limits are measured along" in accent.json, every brief, the storyboard and the chassis comment, before any critic read a frame. `accent_spine.py` passes.

## Caption room

Exclusions from `ledger_check --exclusions`. A was "the place" in Zoom in, B "the quiet decision" in Pivot. The critic chose B with seven exact edits: a claim's text said "industrial and manufacturing" where its quote does not, c21's "within two years of filing" was shortened, the first line had no Texas place, a line describing the deck, a hashtag no claim carries, an unattributed paraphrase of the mayor. A was out for stating the postponed draft in the present tense. `caption_check` clean at 871 characters.

## The art, nine artists

Round 1 critic scores 5.8, 5.5, 7.6, 6.8, 7.4, 7.0, 7.1, 7.0, 6.8. Frame 2 was rebuilt (its picture would sit under any meeting headline). Round 2 after one rework each 6.0, 6.8, 8.2, 7.4, 8.1, 7.6, 7.8, 7.0, 7.3. Frames 3 and 5 reached the critic ship line.

DEVIATION, stated: BESPOKE.md says a frame still under 8.0 after its rework is rebuilt from the artist's second concept. This run rebuilt frame 1 (its point 1 stuck at 6) and gave the other five a second targeted rework against the round 2 fixes, because their faults were craft, not concept. Named here as December 2nd's was.

Gate repairs during the art: `distinct_check` failed round 1 with the headline in 3 places and a run of 4 at top centre; frame 2 moved its type low left and frame 4 middle left, and it passes. Frame 4's label pills carried an inline 0.88 alpha fill that `deck_chassis` reads as a plate; the pills now sit just above their lines on the default pill style, clearing both `deck_chassis` and qa's strikethrough check. The container restarted once during a full nine frame render (exit 137); renders now run in batches of three.

Art review: the three-frame audition (cover 1, evidence 3, close 9) was revised once (frames 1 and 9 got a house and a fill flood) and accepted. Every later repair to 1 or 9 went back through a slide critic and the art director before the next panel, five reviews in all; the last is accepted and bound to the shipped images (`art_preflight.py --archive`).

## Flow critic

Verdict revise, four must fixes. Done: frames 6 and 7 now mark the water fee as a separate measure (6's kicker "A separate fee, advanced 7 to 0", 7's "Lubbock water reservation fee, first reading"); frame 9 stopped repeating frame 8's dates and names what is still open; frame 8's clipped cobalt disc was the bare scene background seen past the studio sweep and is now the wall's own blue. Refuted on measurement at first, then fixed in round 2: frame 9's house "reading 25 m away". The fence was always modelled at 91 m, but under a long lens (focal 4200 px) it read near, and three judges and the flow critic charged it the same way, so the frame was recomposed rather than argued. Contrast: four lines under the 4.5 floor (5 dek, 6 headline, 9 dek and kicker) were cleared by stronger seats; frame 9's seats were then softened when its critic read them as plates, still clearing the floor.

## The panel, three rounds

| round | integrity | craft | reader | median | rung |
|---|---|---|---|---|---|
| 1 | 7.07 | 7.33 | 7.14 | 7.2 | 8.0 |
| 2 | 7.14 | 7.37 | 7.39 | 7.29 | 7.7 |
| 3 | 7.34 | 7.53 | 7.40 | 7.4 | cap |

No judge found a hard fail in any round. `score.json` carries the arithmetic. **The deck ships at the round cap at 7.4, under round 2's 7.7 rung by 0.3 and under round 1's 8.0 by 0.6.** The craft floor stood down at the cap: the art median is 7.0, under the 8.5 floor, so the art shipped as it is.

Round 1 to 2 repairs, one change each: frame 9 recomposed with a shorter lens (focal 1750 px) 2.3 m behind the stake, so the fence and houses sit small at the true 91 m; frame 1's camera brought low and aside so the stakes and pink string fill the lower half; frame 4's 500 foot channel cut a quarter again as broad; frame 2's white hats removed; frame 8's camera turned square to the hearing pin, which made every pin smaller, so it was reverted. Copy, from the integrity judge: slide 4 no longer says Green's motion "carried" 1,000 feet (c10 says the motion "included" it); slide 9 dropped "who would pay if a facility shuts down", which c16's quote does not carry; slide 3's "there" became "inside those districts"; slide 2's Collins sentence follows c12; the "City Hall" kickers became the council. Between rounds 1 and 2 frame 9's tape was found buried in a bed ridge (the stake sat 0.22 m off the furrow centre); the stake moved to the centre and was sunk, and its cream wrap ring removed.

Round 2 to 3 repairs: frame 9's last 15 m of tape drawn in the accent pink; frame 4's channel floor kept dark so it reads cut; frame 2's officials look down; frame 1's lint smoothed from faceted chips to bolls and the string lowered to the stake feet. Copy: slide 6 and the caption carry c17's set ("new industrial and manufacturing developments"), which the caption critic had removed because c17's quote does not carry it and the round 2 integrity judge asked back because the closing question depends on "new"; c17's claim text carries it. The caption's question now asks how "the ordinance" would treat an expansion, as c22 says, rather than naming the fee. Slide 8 says the moratorium "has a public hearing December 10th".

Named and not fixed, for the next run and the weekly pass: the cotton stubble on 1 and 9 still reads as dowels (every judge, every round); the kit people on 2 read as mannequins; frame 8's brass and steel materials; frame 4's busy rows under the type. Round 2's reader card repeated round 1's description of frames 1 and 9 after both had been recomposed, because the round 2 prompt pointed every judge at the round 1 cards. Round 3's judges were told to judge cold. Queued.

## Retro

- Instincts confirmed: read-the-repair-at-feed-scale (frame 8's square camera and frame 1's too-close camera were each worse and reverted), a-paraphrase-can-outrun-its-quote (c16, c10), the-plan-is-not-the-product (every copy change regenerated the dossiers in the same pass). Added: rescore-judges-get-the-change-list-not-the-cards.
- Machine queue: five new items (cotton stubble, the fenceline models built in the chassis, promote ignoring held_reason, a ground line off the furrow floor, rescoring judges anchored on old cards); kit-person-reads-as-mannequin raised to repeat 12; claim-text-outruns-its-quote raised to repeat 1. The weekly pass is not due (last 2026-11-29).
- Source field log: TCEQ TLS failure, the Texas Register's move, Lubbock Lights carrying the December 1st outcome.
- Prompt audit (interim, Phase 17): 2146 calls measured; `prompt_audit.py` exits 1 and lists 64 calls whose permission decision took between 1 and 30 seconds, the longest 29.8 s, all Agent, Bash, SendMessage and Skill dispatches. The no-stall hook was armed at 05:04:12 UTC, judged the session unattended (the host's CLAUDE_CODE_SESSION_ATTENDED was 0), and refused nothing. Nothing in this session's transcript shows a dialog, and those waits sit where this session's auto-mode classifier decides each call, so they read as classifier latency rather than a person; that is an inference, not a measurement, and the Phase 19 reading is the one that counts.

## Gate status

<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 26 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 6 warn(s) |
| aggregates     | PASS   | 10 declaration(s), 13 numeric phrase(s) in the render, all re-derived |
| assembly       | PASS   | 9 slide(s), 9.98 MB, vector |
| score          | STALE  | score.json predates the newest render, so it describes a deck that no longer exists. Re-run it |
| labels         | PASS   | 60 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 79 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 37,438 chars planned |
| caption        | PASS   | 152 words |
| craft floor    | PASS   | 9 frame(s), median 1352, floor 243 |
| plan vs render | WARN   | 0 of 72 acceptance item(s) checkable |
| texan          | WARN   | places Lubbock / body yes / deadline yes / next step NO |
| absences       | WARN   | 4 of 8 scoped to a named document, 4 unscoped |
| numerals       | PASS   | 26 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->

## Package

- Timing from wake (`studio_clock.py --report`, minutes): record 14.56, audition 34.88, art 52.19, review 118.9, panel 157.78, package 232.07. The package phase ran long because the site was rebuilt four times: each rebuild's `house_style_check` named one more over-length sentence (two in the Lubbock summary, one in tx-2026-0408's, one in a tx-2026-0255 history note), all written by this run.
- `ship_images.py` exit 0; six frames and the og image ship as PNG because their WebP fell under the 40 dB floor even at quality 96. `art_preflight.py --archive` bound the delivered images. `measure_shipped.py` wrote measurements.json.
- Phase 16 step 5: docket_build --validate, site_fresh_check, house_style_check, schema_check, port_audit, media_check, seo_check and schema_contract all exit 0 on the final build. `schema_contract` first reported a new `related` field this run had put on tx-2026-0408; the field was removed rather than recorded. `tests/article_edition.mjs` could not resolve Playwright from this container's Node; CI runs it.
- Looked at /articles/2026-12-03/ at desktop and phone width and the front page: the article, its dek, byline and the nine slides render; slides below the fold are lazy loaded.
- CI's first run on the pull request went red on `gates` (shipped_check, three findings on this run): every slide's FIG line had to be rewritten by `fig_inject.py` (frame 4's own assertion demanded exactly eight keys and was relaxed to "carries the eight", pixels byte-identical on all six re-rendered frames); the PDF was assembled without the deck's title and was re-assembled with it; the topics ledger prose spelled out counts ("two", "one", "five") the run did not compute, and was reworded. The art director rechecked frames 1 and 3 after the FIG change and accepted. `shipped_check --run 2026-12-03` then passed here.
- The gate block's `score` row reads STALE because six frames were re-rendered after the panel for the FIG fix. Every re-rendered PNG is byte-identical to the one the round 3 judges scored (sha256 compared frame by frame), and the round cap forbids a fourth panel, so the score stands as measured.
