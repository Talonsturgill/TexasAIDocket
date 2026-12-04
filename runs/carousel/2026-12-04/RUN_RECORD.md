# Run record, December 4th, 2026

Effort at wake: `medium`. The repository setting carries `high`, so that setting did not take in this session.

Run date note: the trigger fired at 05:04 UTC, which is 23:04 on December 3rd in Chicago. The run is dated December 4th, the scheduled day, as the previous runs were. The December 3rd run is on `main`, so the orphan check had nothing to land. December 4th is a Friday, so this run builds the weekly roundup (`weekly-2026-12-04`).

## Wake

- Hooks wired with `core.hooksPath .githooks`; every commit printed `ownership: OK`. The wake time `guards_local --fast --only Ownership` sat in a full site rebuild for over twenty minutes and was stopped once the hooks had proved themselves on commits, as on December 2nd and 3rd.
- `docket_build.py --validate` clean at wake. `ownership_check.py --self-test` passed. `arsenal.py --check` current.
- Social preflight: `read users` answered on the basic plan. Profile `default` carries Facebook Page 113073681274871 and LinkedIn organization 78748279, and every connected account reads `reauth_required` false. The Facebook pin is the bound Page and the LinkedIn pin is the bound organization. `connected`: Threads, Bluesky, Pinterest (board "Texas AI Docket") and Telegram connected, Discord not connected. TikTok settings read. The remote social state branch initialised (exit 0).
- view_loop: none, explore true, applied none.
- Weekly feedback: `talonsturgill/social-content-feedback` attached read only, `read_social_feedback.py` returned `[]`, so no experiment this week.
- Craft refresh: trimmed to the instincts list. No web searches were spent on it today, because the record's worklist and a Friday roundup carried the budget. Stated so it is a choice.

## The record

- Selector: 42 items due at wake, three rotten (tx-2026-0057, 0058, 0064, all TCEQ). `reverify.py --apply` (87 urls behind 328 claims) stamped 14 items.
- Confirmed by `fetch_doc` and stamped by hand with a dated line: tx-2026-0280 (the Comptroller's Brother recommendation PDF), 0299 (Coryell County agenda and minutes), 0202 (ERCOT Batch Zero update PDF), 0129 (Austin's council resolution, the quote breaks across a page boundary in the PDF), 0072 (the PUCT filing ZIP, read slide by slide and the cover letter, table cells joined), 0261 (Manufacturing Dive's line on the December 10th board meeting, read through WebFetch).
- Unconfirmed this run, each with a dated line and no stamp: tx-2026-0057, 0058, 0064 and 0063. TCEQ's certificate does not match its host name from this container and WebFetch got a 503, so whether the canceled hearings have new dates, the state of the Crusoe comment window, and the pending air permit list are unconfirmed. They stay rotten, and rot does not block a release. tx-2026-0293: Oncor's robots.txt did not answer, so the boundary reads as refusing and nothing was requested. tx-2026-0269: the Jacksboro Newspapers story now answers 404. tx-2026-0283: Business Wire answered 403. tx-2026-0016: the Federal Register document page is behind the crawl boundary.
- Boundaries: every `unreachable` block was re-measured December 3rd and has six days left, so none lapses before the next run.
- `reverify.py --check-notes` passed. `house_style_check` clean across 1538 pages after admitting.
- Admitted: tx-2026-0409, ERCOT's preliminary voltage ride-through results for about 260 Batch Zero large load projects, on ERCOT's own Large Load Working Group slides (primary, statewide on the ERCOT system).
- Held and kept held: tx-2026-0406 (PUCT Project 59999), no primary source read. 0185, 0237, 0303 at medium confidence.
- Comment window sweep: the PUCT calendar RSS shows the December 14th and January 11th deadlines, both already in the record. The Federal Register API's open windows on AI, data centers and large loads gave nothing new in scope that the API metadata alone could confirm (NIOSH's humanoid robot RFI is open to February 22nd, 2027, but the full text is behind the crawl boundary and the abstract does not mention AI). The Texas Register index did not answer.
- Agency AI register: nothing fresh in two days. AI bill tracker: HB 1363 (altered media in political ads) filed. Its text file reads "This version is not currently available", so no summary was written and it was not admitted. `summaries.py --due` lists only that bill.
- County coverage: Lipscomb and Mason. Not searched this run.

Instruments: gridwatch_pagecheck 2 ADVISORY (one day missing from 2026-11-01, collector lane, same as December 3rd). waterwatch_pagecheck 0, waterwatch_page self-test 0, media_check 0, schema_check 0, og, favicon, truetype and indexnow self-tests 0, seo_check 0.
Scanner ceiling: no Cloudflare D1 access in this session, so today's scan count and the live DAILY_CAP are unknown.

## Selection

tx-2026-0409, ERCOT's Batch Zero voltage ride-through tests. It is the freshest primary document of the day, every figure is ERCOT's own, and it tells a Texan something new: on ERCOT's preliminary count only 31% of the tested large computational loads rode through, and a failing model blocks energization. `dedupe_check` exited 1 (LIKELY REPEAT, 0.64 against the November 13th ERCOT community impact RFI deck on shared words). Read in full: that deck was a survey of 465 loads about cooling and water, a different decision on a different document. The thirty day rule cleared it against 26 decks. It makes two `data-centers` decks in a row, which the gate notes and does not count against. `texan_check`: no county, a body and a deadline, so the art and the close carry the score.

Refused: Houston Methodist's 3 to 1 return rule for AI agents (journalism, no decision), HB 605 and the plate reader bills (filings, and their BillLookup pages sit behind the crawl boundary), the Alpha School voucher story (journalism), Aurora's driverless trucks (October, a company letter), the SMU digital twin lab (November 9th, funding), Mavria (a company claim with no output), Samsung's second Taylor fab (DigiTimes says reportedly, paywalled).

## Directors room

Three directors pitched THE INSTRUMENT (a strip chart and a busbar), THE PLACE (a line ending at a campus of a hundred windows) and THE GATE (booms, padlocks and breakers). Base: THE PLACE, tone `watch`, because a lit window reads as still on in a second and shows ride-through without defining it. Grafted: the strip chart recorder for the test (2) from THE INSTRUMENT, the lowered checkpoint boom (6) and the separate channels for the two failure shares (4) from THE GATE. Declined: 100 load tokens (a count, not a subject), the switchgear padlock chain and the busbar cover (primitive risks), the architect's scale model, a 365 notch rule as its own frame. Spine: `assets/js/deck/2026-12-04-hundredwindows-bespoke.js`, accent dusk gold #E0956A meaning a load whose model stayed on through the dip. Pitches in `pitches.md`, the synthesis in `storyboard.md`.

## Caption room

Exclusions from `ledger_check --exclusions`: openings the number that is wrong, the plain question, the before and after, the who, the two things, the quiet decision; structures Ladder, Two columns, Pivot; the close "ask the one question". Director A took the object and Ledger, director B the deadline and Clock. Both ran over the 900 character band (1588 and 1273). The critic chose B, struck A for an untraced clause ("nothing on the grid went dark") and a universal c9 contradicts, and wrote the one permitted rewrite (849 characters), restoring c13's "tentative" above the fold and c16's "won't be granted" wording. The copywriter flagged that no claim says "data center", so the gloss came off slide 1, the storyboard and the record title.

## The art, nine artists

Nine `carousel-slide-artist` agents in one message, then nine slide critics on the full render, one rework round and one rebuild round, as BESPOKE allows. Critic scores, round 1 then round 2: frame 1 5.8 then 5.9 (point 1 failed twice, the cover reads as any grid story), 2 7.2 then 7.6, 3 8.0 ship (bound), 4 5.8 then 6.0, 5 5.8 then 6.8, 6 6.9 then 7.2, 7 6.4 then 6.1, 8 6.0 then 6.7, 9 6.6 then 7.3. The third round's frames ship at their scores and the panel decides. Every slide critic hand-back is in `slide_critics.json` with the render digest it read.

Showrunner edits after the artists, each recorded: slide 5's headline moved 36 px and slide 8's shades widened (the artist's own proposed line) to clear qa "text struck by a drawn rule" refusals; slide 5's test leads re-routed off the trailer's far side (the artist's proposed line); slide 2's headline column narrowed to 560 px so the headline stops sitting in the same cell three frames running (distinct_check); slide 6's and slide 9's deks cut to one sentence after the flow critic found 8 and 9 repeating the dates; slide 9's dark bay glass lightened to violet after the art director found it near black; slide 1's anchor bolts shortened.

Three frames added a computed figure to the art in the final round so the deck meets `figure_bearing`'s six: the cover's crowd of load sites is built from `projects_tested_approx` (ERCOT's own approximate count, so the crowd is as approximate as the headline's "about 260"), slide 7's notched strip from `cooling_grace_days`, and slide 8's one open bay from `update_windows` (new claim c17, the slide heading "One update window").

Render budgets: several frames ran 13 to 22 renders against the cap of 6, most of the excess spent clearing qa strikethrough refusals where a light and shadow edge crossed the type. Queued.

## Flow critic

Verdict revise, predicted artwork 6.8. Must fix: the cover carried no lit window though the storyboard promised one (the storyboard was corrected: the cover deliberately carries no accent, the result arrives on 2 and 3), slide 7 shows a door and a lock rather than a chiller (kept, the panel judges it), 8 and 9 repeated the dates (fixed in the deks), EDGE_TEASE declared and not built on 5 and 6 (withdrawn from the storyboard), slide 6's empty road (kept). Its craft block is in `flow_critic.json`.

## Panel round 2

Judges 7.11 (integrity), 7.32 (craft), 7.33 (reader). Panel median 7.372, spread 0.22, rung 7.7, one hard fail.

- Hard fail (integrity judge): the caption and c12 glossed QSA as "the stability assessment ERCOT calls a QSA", and neither fetched source defines QSA. ERCOT's own page 6 lists Stability Study and QSA as separate phases. Repaired by cutting the gloss to "what ERCOT calls a QSA" in the caption, copy.json, c12, the web article, and the record item's claim text and summary (ledger and seed). caption_check, claims_check, copy_sync_check and docket_build --validate clean after.
- Work order under the rung: frames 7 and 6 named weakest by all three judges, frame 2 by two. Three slide artists repair them for round 3, which is the cap and ships.

## Round 2 repairs and panel round 3 (the cap)

- Slide artists repaired frames 2, 6 and 7. Cold slide critics then scored them 7.6, 7.6 and 6.8. Frames 2 and 7 went back once more: slide 2 fixed its unmet acceptance item (the gold trace now returns exactly to its level) and scored 8.2, ship. Slide 7 was re-materialled and its 365-day rule joined to the chiller and scored 7.0, rework, so after its rework and rebuild it ships at its score. Slide 6 ships at 7.6. The slide 7 critic asked for an open padlock where all three round 2 judges had said an open shackle reads as granted. The judges' reading held, because NOGRR 289 is pending, not granted.
- All deck gates re-ran clean after the repairs (qa 0 fails, print_ban, value_register, distinct_check, accent_spine, layout_check, plan_render_check, depth_floor, figure_bearing, copy_sync, aggregate), art preflight settled with needs_review empty, panel_ready ready.
- Round 3 judges 6.87 (integrity), 7.07 (craft), 7.04 (reader), no hard fails. Panel median 6.92, spread 0.2. **The deck ships at the round cap at 6.92 against the 8.0 bar, shortfall 1.08.** The craft floor stood down at the cap with an art median of 7.0 under 8.5.
- What the judges named, all three: QSA is never spelled out, the deck never states why a load dropping off in a voltage dip matters to anyone outside the queue (the only definition found was rejected for lack of a source sentence), and the cover leads with the process rather than the 31% result. Weakest frames: 7, 5, 4, 9 and 8. Two judges noted slide 6 and the caption drop c12's NOG Section 2.15 scope, and slide 8 prints February 1st without the source's own "by January 2027".

## Ship notes

- ship_images exited 0 after the reviewed PNGs were placed in the run folder (quality 38.7 to 40.3 dB measured against a 40.0 floor; the frames under the floor were kept lossless by its own rule). art_preflight --archive bound the delivered images. measure_shipped wrote measurements.json, deck median L* 36.1.
- article_check failed once on a 35 word sentence in the web edition and once on a 31 word sentence, and house_style failed twice on the record summary of tx-2026-0409 after the QSA repair lengthened two sentences. Each was split and the site rebuilt.
- **Reading the built article page found "31%%".** The number token prints the quoted figure with its own percent sign and the edition wrote a literal % after it. Neither article_check nor house_style caught it. Removed here. The 2026-12-03 edition shipped the same slip ("20%%"); that edition is not rewritten by this run and the defect is queued for the machine.

## Retro (interim reading, Phase 17)

- prompt_audit (interim): 1,922 tool calls measured, 57 over its threshold, the longest 22.0 s. Every one is an Agent, SendMessage or Bash dispatch, which is the auto mode classifier's own decision time rather than a person answering a dialog. The no-stall hook was armed at 05:03:43 UTC, judged the session unattended from session start (host CLAUDE_CODE_SESSION_ATTENDED=0) and refused nothing. Nothing waited on a person. Phase 19 takes the reading that counts.
- Machine queue: raised `claim-text-outruns-its-quote-unchecked` to repeat 2 (the QSA gloss today), and added `kit-make-recentres-checkpoint-gate`, `artist-render-budget-spent-on-struck-text`, `hundredwindows-models-built-in-chassis`, `studio-object-frames-read-as-generic-cabinet` and `article-number-token-percent-doubled`.
- machine_due: the weekly pass is due (one repeat offender, last pass 2026-11-29), so it runs today before the merge.
- Instincts confirmed: `a-paraphrase-can-outrun-its-quote` and `text-is-not-evidence`.
- Source field log: TCEQ TLS mismatch and 503 for the second day, jacksboronewspapers 404, businesswire 403, Texas Register index timeout.

## Weekly machine pass (due early, run before the merge)

- Shipped one change for `claim-text-outruns-its-quote-unchecked` (repeat 2): a new gate `scripts/carousel/claim_scope.py`, run by `claims_check --date` at Phase 6 and by `panel_ready` before every round, for runs dated after 2026-12-04. It refuses a claim text that adds a scope word, a year range, an unsourced acronym gloss (also read on the caption and slide copy) or an added clause its quote doesn't carry. Over 95 shipped decks it raises a median of one finding a deck. Every verify command the engineer returned was rerun here and behaved as stated (self-tests 0, today's claims_check 0, gate_wiring 0, the shipped 2026-12-03 probe exits 1 as it must).
- Deferred: the week's artwork themes (largest object unmodelled, 5 runs and 13 rounds; primitive model, 5 and 12; type on art, 5 and 12) have no single model fix. The mannequin person (queue repeat 12) is the next pass's first job.
- 20 open items at repeat 2 or more were re-escalated with their 2026-11-29 reasons standing, so the pass is next due December 11th.
- Proposals for a maintainer in UPGRADE_BACKLOG under 2026-12-04: a fact-checker brief rule (.claude/agents), a Phase 15 line in daily_routine.md, and a GATE_LESSONS entry.

## Gate status

<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 19 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 2 warn(s) |
| aggregates     | PASS   | 9 declaration(s), 6 numeric phrase(s) in the render, all re-derived |
| assembly       | PASS   | 9 slide(s), 8.82 MB, vector |
| score          | WARN   | 6.92 at the round cap after 3 round(s), the finished deck ships; 8.0 top rung, shortfall named |
| labels         | PASS   | 46 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 76 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 34,666 chars planned |
| caption        | PASS   | 130 words |
| craft floor    | PASS   | 9 frame(s), median 1617, floor 291 |
| plan vs render | WARN   | 0 of 79 acceptance item(s) checkable |
| texan          | WARN   | places NONE / body yes / deadline yes / next step NO |
| absences       | WARN   | 0 of 5 scoped to a named document, 5 unscoped |
| numerals       | PASS   | 17 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->

## CI repair before the merge

CI `gates` went red on `shipped_check` for this deck with three findings, all reproduced here first:
- **layout**: the storyboard declared FULL_BLEED on all nine dossiers. layout_check prints but doesn't block on a bespoke run, and shipped_check calls it directly (queue `shipped-check-skips-bespoke-exemption`). The dossiers now name the archetype each frame actually is: FULL_BLEED, CLOSE_CROP, FULL_BLEED, DIAGRAM, FULL_BLEED, CLOSE_CROP, OBJECT_AND_CAPTION, FULL_BLEED, CLOSE_CROP. layout_check passes on the shipped frames.
- **ledgers**: the topics.json prose spelled numbers ("Zero" in Batch Zero, "one" window, "two" trays) that no computed count backs. Reworded, and the angle now says the padlock that shipped is closed.
- **fig lines**: the slide artists' guard code read FIG in ways fig_inject counts as dynamic (`FIG[k]`, `JSON.stringify(FIG)`), and frame 3's FIG line was in a different key order. The guards now read FIG statically and fig_inject rewrote frame 3's line. Frames 3, 4, 6 and 7 re-rendered byte-identical to the shipped renders. Frame 3's source hash changed, so the art director re-reviewed it and accepted (31 lit counted again), and the review was settled and re-archived.
shipped_check now exits 0 on this run.
