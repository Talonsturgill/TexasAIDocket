<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 72 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 3 warn(s) |
| aggregates     | PASS   | 7 declaration(s), 7 numeric phrase(s) in the render, all re-derived |
| assembly       | PASS   | 9 slide(s), 14.58 MB, vector |
| score          | WARN   | 7.35 at the round cap after 2 round(s), the finished deck ships; 8.0 top rung, shortfall named |
| labels         | PASS   | 21 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 77 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 25,430 chars planned |
| caption        | PASS   | 143 words |
| craft floor    | PASS   | 9 frame(s), median 2166, floor 390 |
| plan vs render | WARN   | 0 of 27 acceptance item(s) checkable |
| texan          | WARN   | places College Station / body yes / deadline yes / next step NO |
| absences       | WARN   | 2 of 3 scoped to a named document, 1 unscoped |
| numerals       | PASS   | 8 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->

# Run record, December 23rd, 2026 (run woke December 24th at 05:08 UTC)

## What shipped
- Deck 104, "An AI read dog lymphoma from phone photos. How far does it reach?" (Texas A&M's smartphone microscope AI for canine lymphoma, item tx-2026-0429), nine frames, bespoke mode, LOOK V2 tone explainer.
- Web article `ledger/articles/2026-12-23.json`.
- Panel: round 1 median 7.23 (integrity 6.99, craft 7.45, reader 7.23); round 2, the cap, median 7.35 (integrity 7.27, craft 7.444, reader 7.13). No hard fail in either round. Round 2 beat round 1, so round 2's deck and score ship.
- Record: tx-2026-0429 to tx-2026-0432 admitted. The tx-2026-0429 correction (aspirates, not dogs; Chu as corresponding author) was made before the deck was built.

## Shortfall, named
- The deck ships at 7.35, 0.65 under the 8.0 top rung. The craft floor stood down at the cap with the art median at 7.0.
- **The art preflight is still at revise.** The cover (frame 1, round 7, 8.1 ship) and the evidence frame (frame 3, round 11, 8.1 ship) bind. The close (frame 9) took six hard-fail repairs and scored 7.3, 6.9 (reverted), 7.4, 7.5, 7.1 (a concept 2 recompose, reverted) and 7.8. It ships at 7.8 with `needs_review: [9]`. `panel_ready` was red on that line alone when the panel was spawned. CI's shipped_check art preflight gate is expected to fail on this deck. Merging needs an owner waiver like December 17th's.
- The panel's round 1 work order named frames 4, 6, 7, 9, 5 and 2. The spawn budget (27 artists, all used by then) allowed only frame 9's hard-fail repair. Frames 4 (6.4), 6 (6.9), 7 (7.3), 5 (7.1) and 2 (7.6) ship as they were.
- Frame 4's box-built microscope and dark lower middle were named by all three judges in both rounds. The round rule would recompose it, crop the microscope out or use frame 1's model. That work is queued, not done.
- An integrity fix landed in round 2: "training" became "annotated" on frames 3 and 5, because c10 says the cells were annotated and the set includes test images. Re-rendered, re-critiqued and re-measured.
- Late gate repairs: frame 9's site line seat raised from 0.5 to 0.78 alpha (contrast was 4.0, now passes 4.5). Frames 4 and 7 had gold coverage raised to 0.2 percent so the accent spans 3 frames. Frame 2 got material grain (ground residual 1.59, now 5.99). Brief 6's kicker and dek synced to copy.json. Nine long sentences split for house style (three record items, six claim statements on the article page).

## Rounds and backups
- Art rounds 1 to 3 (27 artists), then hard-fail repair rounds 4 to 11 under the spawn budget's `hard-fail:` exemption: frames 1, 2, 3 and 9 in round 4, then frames 1 and 9 in rounds 6 and 7, then frame 9 alone in rounds 8 and 10. Every version is backed up under `runs/carousel/2026-12-23/round*/` and `panel_r1/`. Two repairs that scored under their backup were reverted (frame 9 in rounds 5 and 8).
- Engine note: nine concurrent `motion_plates.py --strict` runs in round 1 starved WebGL and broke renders. Plates now run one at a time in Phase 19b.

## The night's record work
- Selection: tx-2026-0429 chosen; tx-2026-0430 (Rice echo AI guardrails), tx-2026-0431 (UTA Air Force grant) and tx-2026-0432 (Texas State Dell lab) admitted but not decked. Apple Mac mini Houston was not admitted. Samsung Taylor was held because it rests on CNBC alone.
- The December 18th to 22nd runs left no branch and no run record on main. The last shipped deck was December 17th.
- Phase 7: the gridwatch and waterwatch page checks exited 2, advisory (missing days); presentation only, not blocking. Scanner D1 and DAILY_CAP read UNKNOWN.
- Earlier scheduled posts reconciled: 72 published, 3 TikTok failures (velocity-2026-12-18-2, velocity-2026-12-18-3, and the December 17th deck's TikTok). Failed scheduled posts are reported, not re-posted.
- Social feedback: unavailable (`read_social_feedback` returned `[]`).

## Velocity lane, tool defect
- `video_fix`'s sound check failed on velocity posts 1 and 2 with the same shape. The voice reads 6 dB or less over the music at fixed points, and three deeper ducks (-20 to -28 dB) left the numbers unmoved. Post 1's agent measured the delivered mix tracking the voice stem (0.99 correlation) and the bed file uncorrelated with it. The check appears to measure a bed the mix doesn't carry. Queued as a machine defect.

## Permissions (interim reading, Phase 17)
- prompt_audit exit 1: 89 of 3,444 calls waited for a permission decision of more than 1 second. The longest were Agent spawns, 13 to 42 seconds. These are auto-mode decisions, not a human answer. The no-stall hook was armed at 05:08:53Z, judged the session unattended, and refused nothing. Phase 19 takes the reading that counts.

## CI shipped_check on the archive (Phase 18)
- Fixed on the branch: the storyboard's palette table (the plan_render_check calibration read none), the four dossier fields per slide that the archived storyboard lacked (job, bands, focal, why_this_technique, written from the shipped frames), slide 7's stale FIG line (fig_inject), the gmail payload and its thumbs, and a first comment line citing c8, which no frame prints.
- Still red, and not cleared by the run itself: the art preflight (frame 9 at 7.8, needs_review [9]) and deck coherence (frame 6 arrives on a value cut the storyboard never declared, as shipped_check measures it). Frame 6 isn't the deck's turn, so the run did not declare it after the fact. Both need the owner's one-day waiver, as December 17th's did, or a re-light of frame 6 and a frame 9 that a critic ships.

## Velocity lane, December 24th editions (held, not delivered)
- Posts researched and built: 1 (Comptroller data center sales tax exemption cost), 2 (TCEQ portable turbine permit near Bishop), 3 (AG opinion on a Hood County data center pause).
- Post 1's room scored 72 in round 1 and 93 in round 2. Post 2's scored 53 in round 1 and 83 in round 2. Both are held on hard fails T4 and T5: `scripts/deck_reel.py` draws the music credit at 30 px over the last caption. The reviewer held both cuts on the same fail. Post 3 is in its first director round with the same defect ahead of it.
- No rung can deliver tonight. The judges ruled the hard fail can't be shipped or waived. `velocity.py still` refuses a post whose room hasn't ended. The fix is in a human-lane file. Recorded with `velocity.py short --cause held`, and the queue item `velocity-credit-covers-last-caption` was raised to name the change.
- The permission system twice refused post 2's `velocity.py publish --captions-only` (check-copy) as undermining oversight. It was not routed around.
- Picture reviews: post 1's scene 3 needs a redraw (its JAN 2025 label overflows its pill). Post 2's scenes 1, 2 and 7 need redraws (labels cut or overflowing).
- video_fix's sound check disagrees with mix_check on posts 1 and 2. mix_check passes (voice 23.7 to 25.0 LU over the music), and video_fix reads silence where words.json has speech. Already queued as a tool defect.

## Deck delivery (Phase 19b)
- `deck_delivery.py owed` reports nothing owed, because the deck isn't released until PR 720 merges. The deck Reel's plates are being built so the Reel is ready the moment it is.
