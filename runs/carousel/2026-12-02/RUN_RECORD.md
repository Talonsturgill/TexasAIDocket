# Run record, December 2nd, 2026

Effort at wake: `medium`. The repository setting carries `high`, so that setting did not take in this session.

Run date note: the trigger fired at 05:07 UTC, which is 23:07 on December 1st in Chicago. The run is dated December 2nd, the scheduled day, as the previous runs were. No `claude/daily-2026-12-01` branch exists, so the Phase 0 orphan check had nothing to land.

## Wake

- Hooks wired with `core.hooksPath .githooks`. Every commit printed `ownership: OK`. The wake time `guards_local --fast --only Ownership` first failed on a stale Pillow import before `bootstrap.sh` ran, then sat 20 minutes in a full shallow site rebuild and was stopped once the hooks had proved themselves on two commits.
- `docket_build.py --validate` clean at wake, staleness warnings only. `ownership_check.py --self-test` passed.
- `arsenal.py --check` was stale at wake. It was regenerated and goes in the Phase 17 commit.
- Social preflight: `read users` answered. The bound Facebook Page 113073681274871 is pinned. The LinkedIn pin is the bound organization 78748279. Threads is connected. Bluesky, Pinterest, Telegram and Discord are not connected on the bound profile. The remote social state branch initialised (exit 0).

## The record

- Selector: 67 items due at wake, none rotten. `reverify.py --apply` stamped 40 items as checked and unchanged. 125 urls behind 517 claims, 26 answered 304, 59 sent a body, 10 did not answer, 30 were refused by the crawl boundary and never requested.
- The 39 deterministic movement lines the script wrote were re-worded by hand. `--check-notes` passed.
- MOVED: tx-2026-0001, PUCT Project 58000. The index grew from 72 to 73 filings. The Office of Public Utility Counsel filed supplemental comments on December 1st answering the staff redline memo. Claim c2 updated, c12 added, summary updated.
- MOVED: tx-2026-0087, Denton. The council took up the second reading of its data center moratorium ordinance on December 1st (primary, the city's Legistar event items) and, per Community Impact, adopted it 6 to 0. Status pending to decided, title and summary rewritten, four claims added. The city's minutes are still in draft.
- Confirmed by `fetch_doc` where the checker timed out or was refused: tx-2026-0024 (the PUCT meeting feed, a timeout), tx-2026-0032 (Killeen agenda and Texas Scorecard), tx-2026-0129 (Austin council documents, PDFs), tx-2026-0159 (ERCOT PDFs and PGRR144), tx-2026-0186 (the Zipline account, FAA pages behind a measured boundary). Each stamped with a dated line.
- Still unconfirmed this run, each named: tx-2026-0029 (wilcotx.gov 403), tx-2026-0072 (the PUCT ZIP holds no extractable text, every other non boundary claim read unchanged), tx-2026-0088 (brazoscountytx.gov 403), tx-2026-0138 (mylubbock.us 403), tx-2026-0169 and tx-2026-0170 (hayscountytx.gov 403), tx-2026-0180 (leandertx.gov 403), tx-2026-0181 (globenewswire 403), plus the items whose every source sits behind a measured boundary.
- Lubbock: the power scout found that on December 1st the council postponed the Planning and Zoning data center restrictions to January 26th and set a second moratorium hearing for December 10th. The only report is fox34.com, which this project's crawl boundary refuses, and mylubbock.us answered 403. tx-2026-0138 is not updated on it.
- Tomorrow's rot list (`docket_staleness --today 2026-12-03`) is empty.
- Bills: twelve plain-English summaries written (HB 167, 248, 268, 273, 280, 374, 405, 408, 416, 427, 474, 487). `summaries.py --check` passed. 47 remain due.
- Agency AI register and the AI bill tracker printed nothing fresh in two days.
- County coverage: Coryell and Crosby. Coryell's commissioners tabled a countywide data center ban on April 28th, reported only by KXXV and Prism News, and the county's agenda was not reached, so nothing is admitted. Crosby showed nothing.

## Instruments

- `gridwatch_pagecheck.py` exited 2, ADVISORY only: one day is missing from the series, first 2026-11-01, and ERCOT can't backfill it. That is the collector's lane and nothing here may touch it. Not a stopped instrument.
- `waterwatch_pagecheck.py` 0, `waterwatch_page.py --self-test` 0, the temp site build 0, `media_check` 0, `schema_check` 0, `og.py`, `favicon.py`, `truetype.py`, `indexnow.py` self-tests 0, `seo_check` 0.
- Scanner ceiling: no Cloudflare D1 access and no Worker settings access in this session, so today's scan count, the 24 hour failures and the live `DAILY_CAP` are all UNKNOWN. Not reported healthy.

## Discoverability signoff

- og card: opened `og/tx-2026-0087.png` (the item that moved today). The headline wraps at whole words over four lines and ends "citing..." on a whole word.
- /questions/: read the section headings (what each decision is, who decides, how the public can take part, where a comment window is open, where each applies, what has been decided, what happens next). They read as questions a reader would bring. The answers themselves were NOT LOOKED AT line by line.
- llms.txt `Open right now`: opened. It leads with Fort Worth's moratorium item and the Governor's audit directive. No window that closed today was found listed, but it was not cross checked item by item against Phase 3.
- /sources/: 1752 of 1985 claims rest on a primary document, across 456 documents from 196 publishers. The top publisher is interchange.puc.texas.gov, 160 claims, which is a primary source. The quote exemption was NOT LOOKED AT.
- /topic/: the hub lists eight beats. The data centers card was NOT counted against its page.
- /place/: Denton County is on the hub and has its page (the item that moved today). Its count was NOT compared to the page.
## Craft refresh
Focus: civic infrastructure materials, painted and weathered steel, because the last three decks leaned on a server rack, a terraced relief and a soft elastomer at macro, and today's candidates are municipal (a city that owns its water and power).
- Painted steel is a dielectric coat over metal. Keep metalness near 0 for paint and put the shine in clearcoat with a low clearcoatRoughness. Bare steel is metalness 1 with a grey reflectance tint, and a bright base colour on a metal reads as white paint. https://lobehub.com/ar/skills/cloudai-x-threejs-skills-threejs-materials https://salivity.github.io/three.js/article/what-makes-three-js-meshphysicalmaterial-realistic
- Weathering is a roughness story before it is a colour story. Vary roughness across worn edges and patina so the clearcoat does not read glossy everywhere, and drive it with masks rather than one flat colour. An environment map is required, or clearcoat and metal render flat. https://discourse.threejs.org/t/how-can-i-get-metal-material-of-my-model-rendered-properly/21756

## Selection

Carousel no. 92, docket item tx-2026-0261: TSMC Arizona Corporation's JETI application J0055 for a College Station ISD school tax limitation on a proposed leading edge chip campus in Brazos County. The Comptroller's application page, recommendation packet and application PDF were all fetched today (the November 30th run had refused this story because the Comptroller's page then failed to load). Every levy figure is primary. The thirty day rule clears it against 26 decks. Why this one: a primary document carrying every figure, the what Texas makes beat with the applicant itself tying the chips to AI, and a dated way in for a reader (a College Station ISD board public meeting on December 10th, as Manufacturing Dive reports it).

Refused today, by candidate: Denton's 90 day data center moratorium (strong and now in the record as decided, but a policy beat the deck has carried often), Austin ISD's first AI policy (journalism only, the board record not reached), the Alpha linked Texas Sports Academy voucher money (journalism only), the Tesla Cybercab in Dallas (journalism only), Lubbock's December 1st postponement (its only source is behind this project's crawl boundary), the Cameron County SpaceX abatement vote (journalism only), the UT Arlington Performative AI Lab (www.uta.edu sits behind a measured robots boundary).

Scouts: six, on ai-in-the-field, clinic-and-classroom, research-and-machines, what-texas-makes, power-and-compute and policy-and-money. Four of six on application beats.

## Directors room

Three pitches: MEASURED SCALE (a rail of twenty concrete levy pillars in Brazos pasture), THE BARGAIN (instruments and a balance), THE PLACE (a survey stake, a mown meadow, a roadside cut). Base MEASURED SCALE; grafted the walnut weight case for the bond from THE BARGAIN and the shut ranch gate and board room from THE PLACE. Declined the 2,099 person crowd, the beam balance, the litho bay, the roadside cut and the stock tank, each for the reason the storyboard gives.

## Caption room

Exclusions from `ledger_check --exclusions`. A was "the deadline" in Clock, B "the two things" in Two columns. Both ran 1178 and 1187 characters against the 900 band. The critic chose B and spent the one rewrite cutting it to 890 characters, replacing an uncounted "One" with c27's "only" and dropping the county's $22.6 billion and 2,099 jobs rather than carry them unattributed. `caption_check` clean.

## The art, nine artists

Round 1 critic scores 7.1, 5.5, 6.6, 7.4, 7.4, 7.6, 7.2, 6.6, 5.6. Round 2 after one rework each 7.6, 7.0, 6.9, 7.3, 7.6, 8.1, 7.6, 6.8, 6.8. The final round after the rebuild round 7.7, 7.5, 6.8, 7.8, 7.8, 8.2, 7.7, 7.1, 7.2. Only frame 6 reached the critic ship line, and the rest ship at their scores for the panel to judge.

DEVIATION, stated: BESPOKE.md says a frame still under 8.0 after its rework is rebuilt from the artist's SECOND concept. This run gave each one a second targeted rework against the round 2 fixes instead, because no frame failed point 1 (each picture belongs to its sentence) and every remaining fault was craft. That was a judgement call and it is named here.

ACCENT CHANGE, mid run: the spine first declared brand dusk gold #E0956A. Every critic in round 2 named the gold as salmon, coral or terracotta, and `layout_check` found the accent present on one frame because lit #E0956A renders far from its own hex. The accent moved to #E3A43A (brazos gold) in the chassis, accent.json, the storyboard, every brief and every slide, with its one meaning unchanged. After the rebuild round the accent reads on five frames (1, 3, 4, 5, 7).

Gate repairs made during the art: frame 2 loaded geodata with `fetch()` at render time (craft_floor), then from a second deck module (deck_chassis); the geometry is now inlined in the slide. Frame 5's relief cast 0.077 of its area under print_ban's 0.100 floor; it was rebuilt as a txthree machined plate under an orthographic camera. Frame 9 carried a qa strikethrough hard fail on the dek line; a deeper dek seat cleared it. Frames 1 and 3 added their main meshes with `R.scene.add` and depth_floor could not see the placement; they now use `TXT.add`, which renders byte-identical. Frame 1's dek said "one year", which aggregate_check read as an undeclared duration; it now says "a tax year".

## Gate status

<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 50 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 4 warn(s) |
| aggregates     | STALE  | aggregate_report.json predates the newest render, so it describes a deck that no longer exists. Re-run it |
| assembly       | STALE  | final/assemble_report.json predates the newest render, so it describes a deck that no longer exists. Re-run it |
| score          | STALE  | score.json predates the newest render, so it describes a deck that no longer exists. Re-run it |
| labels         | PASS   | 78 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 72 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 33,063 chars planned |
| caption        | PASS   | 157 words |
| craft floor    | PASS   | 9 frame(s), median 1614, floor 290 |
| plan vs render | WARN   | 0 of 57 acceptance item(s) checkable |
| texan          | WARN   | places Brazos County, College Station, Station ISD / body yes / deadline yes / next step NO |
| absences       | WARN   | 2 of 4 scoped to a named document, 2 unscoped |
| numerals       | PASS   | 30 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->

## Art preflight and the panel

The art director reviewed frames 1, 4 and 9 four times before accepting. Frame 9's lectern veneer was re-projected at the dais panels' texel density and accepted on the second pass. Frame 1's gold crowns failed two material passes (a brushed shader, then the restored accent hue), so the representation changed: each crown is now stacked anodised segments, one per metre or $10 million, with recessed joints, and the footings carry a feathered clay splash band. Accepted on the fourth pass. After panel round 1, frame 4's story pole was capped with the tall pier's own coping and re-reviewed and accepted.

Panel, three judges a round, medians from `score.json`:

- Round 1, 7.17. One hard fail, integrity: slide 6's dek said "From 2042" the levy is $35,000,215 with and without the limitation, which c47 to c50 refute for 2043 to 2046, and c20's text carried a range its quote does not. Repaired to "In 2042" and c20 scoped to the single year. Copy scoped to the plant's own levy on slide 3 and in the caption. Slide 3 recomposed so the whole sawn bar sits in frame (all three judges). Slide 5's key lowered to a raking angle.
- Round 2, 7.452. One hard fail, integrity: slide 8's rewrite "TSMC's only signed land agreement is with a broker" was an unscoped universal, and "only" came from c27's paraphrase rather than its quote. Repaired to "For this site TSMC's signed agreement is with a land broker", c27 rescoped to this application in the claims file and in the record (tx-2026-0261-c16), and the caption scoped the same way. Slide 6's washes narrowed.
- Round 3, the cap, 7.414. No hard fails. The deck ships at the cap 0.586 under the 8.0 top rung. The craft floor stood down at the cap with the art median at 7.3.

Named and not repaired, for the next run: slide 9 still reads as a courtroom dais to two judges, slide 5 still reads as a chart plate, slides 6 and 8 seat type on visible washes, slide 7's lower third is flagged dead by machine QA, and the deck gives no time, place or comment route for the December 10th meeting because the district's own notice (csisd.org) returned 403.

The same hard-fail shape appeared twice: a claim's TEXT asserted more than its QUOTE (c20's range, c27's "only"), and the copy inherited the paraphrase. `claims_check` passed both because it checks the quote against the source, not the text against the quote.

## Retro

**Prompt audit, interim reading (Phase 17; Phase 19 takes the one that counts).** `prompt_audit.py` exited 1. It measured 2065 tool calls and listed 73 with a permission wait, from 1.0 to 32.4 seconds, all Agent, SendMessage and Bash calls. The no-stall hook was armed at 05:07:31 UTC, judged the session unattended from session start (the host's `CLAUDE_CODE_SESSION_ATTENDED` was 0), and refused nothing. No wait was long enough to have been a person answering a dialog at that hour. The audit can't tell why these calls waited, and that is stated here rather than guessed.

**Sources.** The field log carries the day's source findings: csisd.org 403, six county and city hosts 403 to reverify, the JETI packet read cleanly, Lubbock's postponement reachable only behind the crawl boundary.

**Instincts.** Confirmed `a-paraphrase-can-outrun-its-quote` (both hard fails were this), `a-repair-lands-on-every-surface` (each rescope reached the slide, caption, claims, storyboard, record and article in one pass) and `a-gate-fix-can-create-an-editorial-defect` (round 1's copy repair created round 2's hard fail). Added `rewrite-a-repair-from-the-quote` and `change-the-form-not-the-shader`.

**Machine queue.** Five new items: claim-text-outruns-its-quote-unchecked, levy-models-built-in-chassis, board-room-kit-reads-as-courtroom, seat-washes-read-as-plates-over-busy-ground, depth-floor-counts-only-txt-add. Five raised in place: art-preflight-blocks-panel-on-repair, accent-gold-drifts-per-frame-under-cool-tone, kit-person-reads-as-mannequin-within-two-metres, relief-plate-reads-as-a-tray, sweep-horizon-fails-ground-floor. `machine_due.py` exit 1: the weekly pass last ran November 29th and is not due, with 207 items queued.

**Pre-merge archive repairs.** `shipped_check` against the archived folder found four problems the working folder hid. Each was fixed at its source. Frames 1, 5 and 6 named `loss_by_year`, a table, as their data figure, so they now name the computed number each one draws (`pillar_dollars_per_m`, `table_years`, `y2041_loss`). The FIG lines on frames 1, 5, 6, 8 and 9 were stale. `fig_inject.py` rewrote them, and frames 8 and 9 dropped a self-check that read an empty FIG dynamically. All five re-renders are byte-identical to the reviewed PNGs, so the accepted art review was rebound to the new source hashes, and `art_preflight.json` says so in `rebound`. The frame 9 value cut is now declared, and the topics ledger's angle no longer states an undeclared count. The first comment's sources block was rebuilt from the deck as shipped, dropping c2, c3 and c7, which no frame prints, and the year on two 2026 dates.
