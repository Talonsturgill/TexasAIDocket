<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 114 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 8 warn(s) |
| aggregates     | PASS   | 18 declaration(s), 20 numeric phrase(s) in the render, all re-derived |
| assembly       | PASS   | 9 slide(s), 9.61 MB, vector |
| score          | WARN   | 7.37 against 8.0 target; owner ended the search; not a ship failure |
| labels         | PASS   | 49 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 83 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 32,627 chars planned |
| caption        | PASS   | 151 words |
| craft floor    | PASS   | 9 frame(s), median 1992, floor 358 |
| plan vs render | WARN   | 0 of 46 acceptance item(s) checkable |
| texan          | WARN   | places Dallas / body yes / deadline yes / next step NO |
| absences       | WARN   | 0 of 3 scoped to a named document, 3 unscoped |
| numerals       | PASS   | 32 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->

# Run record, December 17th, 2026 (run woke December 18th at 05:02 UTC)

## What shipped
- Deck 103, "Texas lists 4,678 automated vehicles. Whose are they?" (TxDMV automated vehicle reports, item tx-2026-0188), nine frames, bespoke mode, LOOK V2 tone wonder.
- Web article `ledger/articles/2026-12-17.json`, section Driverless vehicles.
- Score 7.37 weighted against the 8.0 rung (integrity 7.07 after a round 2 re-check, craft 7.48, reader 7.37), no hard fails. Shipped under the bar on the owner's instruction ("Dude, ship the goddamn deck.", December 18th about 8 AM Central), recorded as `owner_override` in score.json.

## Shortfall, named
- The art director's audition review was revise (frame 1 pass, frames 4 and 9 fail). It was not re-run; the deck ships with that review unaccepted.
- Round 2 slide critic scores 6.6 to 7.6; round 3 rebuilds all scored lower and every frame reverted to its best version (round 2 for eight frames, round 1 for frame 4).
- The integrity judge's hard fails were all in the web article copy written in this session (three sentences not in any claim, one misquoted c142). Fixed and re-checked clean.
- Late gate repairs: three frames' type seats raised for contrast, slide 6 floor turned violet to clear the accent cap, slide 5 kicker reworded to a dated span, three computed figures declared in aggregates.json, first comment source labels stripped of numerals, six claim paraphrases rewritten to drop "US" and a trailing roman numeral that read as first person on the article page.

## Cost and time
- The run woke at 05:02 UTC and the deck was not packaged until after 15:00 UTC. The art loop (26 artist spawns, three rounds, motion plates at 40 to 90 minutes each) consumed most of it. The owner objected to the time, cost, agent count and the bright gradient palette. Queued as `bespoke-art-loop-cost-owner-complaint` in MACHINE_QUEUE.md with concrete cuts.

## Permissions
- prompt_audit: no-stall hook armed at 05:05:53Z, judged the session unattended, refused nothing. Dispatch timing unmeasured (no dispatch lines parsed).

## Social
- Threads SKIPPED (dropped platform).
- Deck delivery and the three velocity posts follow in Phase 19b and the velocity lane; outcomes are in the email.

## Machine
- Weekly pass not due (last pass December 17th). Three items queued: art loop cost, `render.py --only` leaves thumbs stale, storyboard writer emits block claims and unquoted type.
- Proposal for UPGRADE_BACKLOG: lift the fleet_lot and plate_stack builders from this deck's chassis into `assets/js/kit/` (upgrade lane).
