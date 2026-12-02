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
