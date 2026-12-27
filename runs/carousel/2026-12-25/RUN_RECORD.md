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

## After the merge (Phase 19b, the velocity lane, the weekly roundup, Phase 20)

- **Deck delivery.** All ten platforms are scheduled (Telegram, Instagram, Facebook, LinkedIn, TikTok, YouTube, X twice, Bluesky, Pinterest), and `deck_delivery.py owed` exits 0. The Reel is narrated with the Echoes of Time v2 library track and runs 72.7 s. It is cut 7 (`out/2026-12-25/reel/build7`), which passes `video_fix.py check` and `video_gate.py check`. Two lines of copy were rewritten for the caption gate: the Telegram body (147 characters, under the 150 floor) and the Pinterest description (it now names Texas and carries a third keyword).
- **Deck room.** It ran two rounds at the deck cap: round 1 scored 29, round 2 scored 54, and round 2 was released. The seal waited until every hard fail of the released round was fixed and recorded: P2, D1, D4, D2, the fact flags, T4 and T5. T2 (caption pace of 20 to 22 characters a second on five pages) was recorded as not fixed and released under the owner's December 24th caption pace rule. The film judge then found that a paging under 20 exists, so that is queued as a pager defect.
- **Cut review.** Round 1 scored 51 and was held, with T2 the only hard fail. Round 2 released build7 at the cut cap.
- **Deck plates.** Every plate is a reel-only copy in `out/2026-12-25/reel/scenes/`. Changes made in those copies:
  - The chassis GL canvas runs at 1.1x, so four single-core renders fit at once.
  - Slides 3, 4, 6, 8 and 9 are re-rigged: pile sheets, pen and the clinician's hands on 3; the resident walking and grass wind on 4; mesquite and grass wind on 6 and 8; a wider door swing and faster notice on 9. Slide 2's tape flexes run faster.
  - Slides 1 and 3 are looped or rendered to cover their holds.
  - Every scene label is hidden, because the Reel frame puts the plate's lower half under the caption box or outside the safe area. As a result c3, c5, c7 and c21 are no longer on screen in the Reel. They stay on the released slides.
  - "Drawn to illustrate" pills were added on slides 3 and 4, and a "Rural hospitals, clinics and EMS" pill on slide 8 (c22).
  - Slide 6 stays the weakest plate, at 27 percent acting.
  - About twenty-five plate renders were spent in all.
- **Velocity.** All three posts were made (`velocity.py owed` exit 0).
  - Post 1 is scheduled on nine platforms.
  - Post 2 is scheduled on eight. Instagram was skipped by the story rule.
  - Post 3 shipped as a still (`held_twice`), after two final builds missed `captions_on_the_voice` by about four frames. It is scheduled on six platforms: the story rule skipped LinkedIn, YouTube waits for a video, and Pinterest has no story page.
  - Post 3's director overwrote `fix.json` each round, so `fixes/round-01` to `07` were rebuilt from its `rounds` history and marked `reconstructed_from`.
- **Weekly roundup.** It is partial.
  - LinkedIn PDF, Telegram album and X cover are scheduled.
  - TikTok photos failed with HTTP 400 (title 172 characters, the maximum is 90). The ledger refuses a resubmit.
  - Instagram, Facebook, YouTube and Bluesky are blocked, because the upload gate refused the roundup Reel. It had no director room plan, its captions ran over pace and about six frames early, and its cut review scored 13 and held.
- **Housekeeping.** An orphaned `guards_local.py` run, still going after the merge, was stopped by its process id.
- **Prompt audit.** 4,546 tool calls were measured, and 145 waited on a human, the longest 14.7 s. The no-stall hook is NOT ARMED IN AN UNATTENDED RUN: nothing guarded this run against a dialog, and it refused nothing.
- **Nightly check.** The coded check returned 7 OK, 11 FLAG and 4 NEEDS EYES (`out/2026-12-25/nightly_check.json`). Ten open `check-` items in `knowledge/carousel/MACHINE_QUEUE.md` had their repeat raised. Four new items were queued: the pager misses a 20 cps paging, the roundup has no director room, the roundup TikTok title runs over 90, and the field colour rig was invisible. The velocity posts the check lists as owed for December 27th belong to the next nightly run.
