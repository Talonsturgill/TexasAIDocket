OWNER'S RUN, ARMED: the owner granted this run claude-fable-5-2 through 2026-12-26 (config/model_override.json). Pass model "fable" on EVERY Agent call this run, with no effort parameter, so every agent runs on it at medium. Change no setting and no agent file. Everything else in the routine stands. Put this line at the top of the run record.

# Run record, slot December 22nd, 2026 (the owner's extra edition; the run woke December 25th at 05:02 UTC, December 24th in Texas)

## Which run this is
- The nightly trigger fired on the owner's granted model, so `model_pin.py --owner-run` armed and gave this edition the open slot 2026-12-22. The run is keyed to that slot everywhere (branch, `out/`, `runs/`, ledgers). The story was chosen and judged for freshness on the real date.
- **No separate nightly edition dated December 24th was made by this session.** That is this run's reading of the owner run instruction and it is named in the notification.
- The site was rebuilt with the real date. The article template prints the slot date, December 22nd, as its publication date. The university's story carries the same date.

## What shipped
- Deck 105, "A Texas A&M research tool looks for patients like the patient. How far along is it?" (the DreAMS clinical role model tool, item tx-2026-0436), nine frames, bespoke mode, LOOK V2 tone people, accent bluebonnet for a clinical role model.
- Web article `ledger/articles/2026-12-22.json`.
- Panel: round 1 median 7.482 (integrity 7.304, craft 7.486, reader 7.492). Round 2, the cap, median 7.494 (integrity 7.416, craft 7.404, reader 7.544). No hard fail in either round. Round 2 beat round 1, so round 2's deck and score ship.
- Record: tx-2026-0433 (Texas A&M University-Corpus Christi cold stunning forecast) and tx-2026-0436 (DreAMS) admitted. tx-2026-0032 re-verified.

## Shortfall, named
- The deck ships at 7.494, 0.506 under the 8.0 top rung. The craft floor stood down at the cap with the art median at 7.4.
- The art preflight is accepted. The cover (frame 1, critic round 4, 8.0 ship), the hardest frame (frame 5, round 2, 8.2 ship) and the close (frame 9, round 6, 8.1 ship) bind to the shipped renders.
- Frames still under a critic ship: 2 (7.8), 3 (7.8) and 7 (7.8). The panel's round 2 judges still charge the cover (patient seen from behind, a featureless role model head at the right edge) and the close (labels stepping down the floor). The spawn budget was spent, so they ship as they are.
- Story and stakes scored 7.0 in both rounds. The deck names no county, no deciding body and no dated next step, because the source carries none.
- Deck chassis notes on the archive (not fatal for this slot): frame 4 and frame 7 seat label pills on opaque plates.
- Captions ledger: the caption room's opening move "the plain question" was last used December 8th. It was outside the six run window when the room was briefed from the newest entry and fell inside it at the slot's place in date order, which CI's shipped_check made fatal. The opening was rewritten after the panel to "the quiet decision" (the paper dated July 9th), with the question kept as its second line. The panel scored the earlier opening.

## Rounds and backups
- Art round 1 (nine artists), critic 6.8 to 7.8. Round 2 (nine reworks), round 3 (seven rebuilds). The round 3 rebuilds of frames 3 and 9 scored under round 2 and were reverted. The first artists for frames 1 and 6 never handed back and were stopped, and their frames were taken as built.
- Hard-fail repairs under the spawn budget's `hard-fail:` exemption, for the art preflight alone: frame 1 once (7.4 to 8.0), frame 9 twice (7.1 to 7.8 to 8.0).
- Panel repair round: frames 4 and 9 by two artists (the last two budgeted spawns), critic 7.7 to 8.0 and 8.0 to 8.1. Wording fixes on frames 6, 7 and 9 and in the caption after the integrity judge's round 1 card: two unscoped absences were scoped to the source, frame 6 now says the tool accounts for risk model uncertainty (c138), and frame 7's labels no longer give the illustrated patient a sex.
- Spawns: 27 budgeted slide artists and 3 hard-fail artists, 4 budgeted slide critics and 3 hard-fail critics, 1 flow critic, 6 panel judges.
- The flow critic's suggestion to swap frames 7 and 8 was not taken. Round 2's reader judge made the same suggestion.
- Backups: `runs/carousel/2026-12-22/round1/` holds the frames and cards before the panel repair.
- Late gate repairs before the archive: FIG lines refreshed on frames 5, 6 and 8 with `fig_inject` (pixels unchanged, hashes compared), the sources block rebuilt to the ids the deck prints, the computed remainder on frame 6 declared in `aggregates.json`, the archived claims file cut to the story's 42 claims so the article page lists only its own, and four long sentences split for house style.
- Motion plates were not verified in the art phase. They run alone in Phase 19b.

## The night's record work
- Re-verification: 17 items due, 1 confirmed (tx-2026-0032). 16 sit behind measured crawl boundaries. tx-2026-0053 is rotten behind webapi.legistar.com.
- Discovery admitted nothing beyond tx-2026-0433 and tx-2026-0436. The Texas Register feed URL returned a redirect page.
- Selection: tx-2026-0436. Brazos County is set by precedent on the record item. The deck names no place.
- Phase 7: the gridwatch and waterwatch page checks exited 2, advisory.
- Earlier scheduled posts reconciled: 21 jobs, 20 published, 1 failed (velocity-2026-12-24-3 on YouTube, the upload service's daily limit).
- Social feedback: unavailable (`read_social_feedback` returned `[]`).
- Threads is skipped (reauthorisation required). Discord is not connected.

## CI on the first push (Phase 18)
- `gates` failed on the missing `gmail_payload.json` and `decks` failed on the captions ledger line above. Both were fixed on the branch and pushed once.

## Permissions (interim reading, Phase 17)
- prompt_audit exit 1: 90 of 2,183 calls waited more than 1 second for a permission decision. The longest were Agent spawns, 20 to 40 seconds. These are auto-mode decisions, not a human answer. The no-stall hook was armed at 05:03:35Z, judged the session unattended, and refused nothing. Phase 19 takes the reading that counts.

## Gate status

<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 138 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 6 warn(s) |
| aggregates     | PASS   | 6 declaration(s), 5 numeric phrase(s) in the render, all re-derived |
| assembly       | PASS   | 9 slide(s), 9.13 MB, vector |
| score          | WARN   | 7.494 at the round cap after 2 round(s), the finished deck ships; 8.0 top rung, shortfall named |
| labels         | PASS   | 35 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 98 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 40,739 chars planned |
| caption        | PASS   | 137 words |
| craft floor    | PASS   | 9 frame(s), median 1851, floor 333 |
| plan vs render | WARN   | 0 of 42 acceptance item(s) checkable |
| texan          | WARN   | places NONE / body NO / deadline yes / next step NO |
| absences       | PASS   | 2 of 2 scoped to a named document |
| numerals       | PASS   | 7 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->
