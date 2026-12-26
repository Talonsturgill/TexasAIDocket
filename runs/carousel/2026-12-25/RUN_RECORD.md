# Run record, December 25th, 2026 (run woke December 26th at 05:02 UTC)

## What shipped
- Deck on HHSC's $37.5 million in rural health AI grants (item tx-2026-0437, applications close February 2nd, 2027), nine frames, bespoke mode.
- Web article `ledger/articles/2026-12-25.json`.
- Panel: round 1 weighted 7.64 (integrity 7.44, craft 7.30, reader 7.84). Round 2 median 7.586. Round 1 scored higher, so round 1's deck and score cards ship (Phase 15 rule 2). `score.json` records 2 rounds.
- Record: tx-2026-0437 (selected), tx-2026-0438 (SEG Solar Tomball) and tx-2026-0439 (Caldwell County Resolution 29-2026) admitted.

## Shortfall, named
- The deck ships at 7.64, under the 8.0 and 7.7 rungs, at the round cap. The craft floor stood down with the art median near 7.5.
- Final slide critic scores, frames 1 to 9: 8.0, 7.4, 6.9, 8.0, 7.2, 7.6, 7.4, 6.8, 8.1.
- Judges named these: frames 6 and 8 read as near identical distant aerials with type over flat ground; frame 8's planned ambulance and people are missing; frame 5's monitor is soft and the resident is missing; kit hands, people and the ambulance are weak.
- Integrity note, not a hard fail: frame 8's title "Hospitals, clinics and EMS are named" could read as an eligibility claim.

## Rounds and backups
- 27 slide artist spawns budgeted and used (26 round artists and 1 panel repair on frame 6, plus hard-fail repairs under the exemption).
- Panel repair on frame 6 scored 6.4 and was reverted. Frame 5 was restored to its round 1 version. Frame 3 was restored to round 2.
- Backups are under `runs/carousel/2026-12-25/round1/`.
- Artists ran `motion_plates` for hours and contended for the GPU, and artist rounds overlapped.

## The night's record work
- Re-verify: 30 URLs, 9 unanswered, 17 refused by the crawl boundary, 1 stamped (tx-2026-0092). tx-2026-0053 is rotten (403 from webapi.legistar.com).
- Discovery found nothing further. Claims check: 66 verified, 22 rejected.
- No December 24th run was found.
- Phase 7: gridwatch and waterwatch page checks exited 2, advisory (missing November 1st and December 8th days). Site build, media, schema and SEO checks passed. The SEO check notes no search console verification tags.
- Social feedback: none returned. View loop: medium, explore true, nothing applied.
- Earlier scheduled posts: 53 published, 17 scheduled for December 26th. velocity-2026-12-25-1 hit YouTube's daily limit (automatic retry). velocity-2026-12-24-3 failed on YouTube and was not reposted. The December 23rd Telegram claim is unknown.
- Caption audit: 0 findings.
- `paid_outputs` restored `paid-assets/sim-2026-12-11` into `out/paid/carried`.

## Discoverability signoff
- Front page: checked in Phase 16 on the built files.
- Article page: checked in Phase 16 on the built files.
- Sitemap and feeds: checked by seo_check.
- Structured data: checked by schema_check.
- Search console: NOT LOOKED AT.
- Scanner D1 cap: unknown.

## Gate status

<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 66 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | PASS   | 9 slide(s), zero fails, zero warns |
| aggregates     | PASS   | 2 declaration(s), 5 numeric phrase(s) in the render, all re-derived |
| assembly       | PASS   | 9 slide(s), 19.36 MB, vector |
| score          | WARN   | 7.64 at the round cap after 2 round(s), the finished deck ships; 8.0 top rung, shortfall named |
| labels         | PASS   | 23 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 93 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 22,495 chars planned |
| caption        | PASS   | 129 words |
| craft floor    | PASS   | 9 frame(s), median 2292, floor 413 |
| plan vs render | WARN   | 0 of 36 acceptance item(s) checkable |
| texan          | WARN   | places NONE / body NO / deadline yes / next step NO |
| absences       | PASS   | 0 of 0 scoped to a named document |
| numerals       | PASS   | 8 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->

## Found in Phase 16
- The article's `{{money:...}}` tokens dropped the source's "million" and "billion", so the built page read "$37.5 to rural health networks". Fixed in the article text before the merge. `article_check` passed the wrong page.
- The same defect was live on seven earlier articles (September 29th to December 5th), for example "$176.7 task order". Nine figures are corrected, and the site build now fails on a money token that drops the word. The script change and the article edits are on this branch.

## Weekly growth
- Followers and reach are in `growth.json`. The one change shipped is the article figure fix.
