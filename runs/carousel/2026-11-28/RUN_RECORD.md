# Run record, November 28th, 2026 (carousel no. 91, built as no. 90)

The run woke at 05:03 UTC on November 29th, 2026, under the routine dated November 28th. Most of its time went to the art: two critic rounds, a binding read of the final frames, and one craft cycle after the round 2 panel.

**The deck ships at the round cap, 7.542 on the panel, 0.458 under the 8.0 top rung and 0.158 under round 2's 7.7.** No judge found a hard fail in any round. Round 2 cleared its 7.7 rung at 7.736, and the craft floor (art median 7.4, against 8.5) then ordered one craft cycle. **That cycle lowered the art median from 7.4 to 7.3, and the total from 7.736 to 7.542.** The repaired frames ship anyway, because the cap score was measured on them. That is the rule, stated here because it cost the deck its rung.

**SHIPPED LATE ON NOVEMBER 30TH, 2026, AS NO. 91.** The owner said yes on November 30th to rebuild this edition and ship it. By then the November 29th edition had merged and posted as no. 90, so this deck was renumbered no. 91. The branch was merged onto main with the November 29th edition in place. The docket and re-verify ledgers were merged item by item, keeping the later check where both runs re-verified the same item, and the site was rebuilt from them. Nothing in the deck, its caption or its claims changed. The variety ledgers carry this entry as no. 91 in date order, and the November 29th caption's repeat of the Ledger structure is recorded under a named waiver in `ledger_check.py`, because that caption room could not see this one. The daily routine does not revive a backlog edition, so the social posts were made by hand from this branch's final artifacts and recorded on the social state branch. The Gmail payload below is kept as it was drafted, under no. 90.

**NOT MERGED. The pull request could not be opened.** The branch `claude/daily-2026-11-28` is pushed, with every artifact, at 2fae7863 or later. The host's permission classifier refused `create_pull_request` twice: once as a ready pull request ("Unsanctioned Communication") and once as a draft ("Destructive or Unwanted Actions"). The routine says to stop at that point, so no workaround was tried and nothing merged. Social delivery is held for the same reason, because it publishes only a merged edition. **One action clears it:** open a ready pull request from `claude/daily-2026-11-28` to `main` and merge it when CI is green on its head. The next run's social reconciliation can then publish this edition.

## The record, first

- **Wake.** Git identity and `core.hooksPath .githooks` were set before the first write. Every commit printed the pre-commit ownership check.
- **Effort.** `$CLAUDE_EFFORT` read `medium` at wake, recorded in `run_state.json`. `.claude/settings.json` carries `effortLevel: high`, so that setting is still not taking.
- **Craft refresh (Phase 1) was skipped**, recorded as skipped in `run_state.json`.
- **Re-verification.** 133 items re-stamped: 121 by diff, 12 by hand (`out/2026-11-28/tmp/reverify.txt`).
- **Admitted.**
  - tx-2026-0266, Riot Platforms' 15 year powered land lease of its whole Corsicana campus (Navarro County) to an unnamed frontier AI lab.
  - tx-2026-0267, the PUCT's request for comments in Project 59999 on a standard large load interconnection agreement, comments due December 14th.
- **Discovery.** The Federal Register poll found nothing Texas specific. The CourtListener and Tribune polls were not run.
- **Instrument check.** The Grid Watch page still shows its advisory for November 1st, which is missing from the series. Presentation only, nothing changed. Water watch clean.
- **Phase 7 site build.** It ran past 30 minutes on a contended CPU and was stopped. The discoverability checks (media, schema, og, favicon, truetype, indexnow, seo) passed separately. The full rebuild ran in Phase 16. The Phase 7 Grid Watch page check stopped at exit 2, so the advisory above is read off the page by eye.
- **Held.** Horizon (tx-2026-0256) passed the binding rule but repeats no. 73.

## Selection, and what shipped

**Story.** tx-2026-0266. Riot leased all 910 MW of critical IT capacity on its contiguous 332 acre Corsicana parcel for 15 years, as powered land. Riot delivers the ground, the power infrastructure and the pads, and the tenant buys and runs the computing. Rent is payable on the full 910 MW irrespective of utilization. The close points readers to the PUCT's Project 59999 comment window (tx-2026-0267). `dedupe_check` passed.

**Claims.** 32 claims from Riot's release and Corsicana page, the TDLR record and the PUCT filing. `claims_check` clean.

**Treatment.** THE GROUND IS THE PRODUCT, LOOK V2 wonder tone, BESPOKE. The empty powered bay changes state across the deck. Yellow #ffcc00 means leased capacity the rent is owed on.

**Caption.** Opening move "correction", structure "Ladder", closing move "ask the one question". It opens "Riot's largest lease comes with no computers." and closes "When the first 400 MW arrives, how much of it will run?"

## Slide artists, critics and the art director

There were nine slide artists, slide critics over two rounds, a flow critic and the art director's three-frame audition (frames 1, 6 and 9). Then came a binding read of all nine final frames and a craft cycle on frames 2, 4, 5, 8 and 9.

- **The full-deck render broke every critic hash.** The Phase 12 render into `out/2026-11-28/render` was byte-different from all nine artist renders. That left `art_preflight` with no critic read it could bind, and it took one more read by nine cold critics, each given its earlier critique. The final reads are in `slide_critics.json` (round "final"): 7.6, 6.6, 6.2, 7.6, 7.0, 8.0, 8.0, 7.2, 7.3. Queued as `full-deck-rerender-breaks-critic-hashes`.
- **Frame 2 carried an honesty defect, and it was fixed before scoring.** An unlabelled lens disc showed the 332 acre chip magnified seven times, and the slide critic read the big square as the parcel. The lens came out, and only the true-scale chip and pin remain. In the craft cycle a thin accent ring now marks the chip, still at true scale.
- **Frame 5** got a worked enamel wall for `panel_ready`'s ground floor (3.02 against 4.0). That first read as a speckled countertop, was toned down, and the craft cycle then replaced it with a calm painted steel that still measures 14.85. The 910 MW tag now hangs from the open blade.
- **Frame 9** was rebuilt three times for the camera. The craft cycle artist proved a low camera can't show the 62 by 70 m block as more than a strip. So the camera went high and corner-on, with warm white concrete. Three things were fixed by hand:
  - **The horizon strike.** Lowering the pitch to 16.4 moved the horizon down onto the dek, because the pitch sign runs opposite to the artist's note. Pitch 21 clears it.
  - **Contrast.** The hook and counter seats were deepened.
  - **The stray tower.** A tower that stood behind the dek was moved.

  The art director accepted frame 9 on the third reading, and said plainly that two hand fixes did not land: two tower stubs are still visible at full size behind "September", and the left shadow keeps a comb edge. Both are named as polish in `art_preflight.json`.
- **Frame 3's headline** became "A direct 345 kV tie to the grid". Two round 2 judges read "A direct 345 kV line feeds the campus" as stronger than c13's "transmission interconnection".
- **Frame 5's critic read predates its last texture passes.** The panel read the frame fresh.

**Departures from BESPOKE, stated.**
- The concept rebuild round was replaced by repair rounds on the critics' named fixes.
- Several frames were finished by hand rather than by an artist: frame 2's foot wash for site line contrast, frame 5's wall and sill grit, and frame 9's pitch, seats and tower.
- The flow critic ran on the round 1 deck and was not re-run after the repairs.

## Panel

| round | integrity | craft | reader | median | rung | outcome |
|---|---|---|---|---|---|---|
| 1 | 7.14 | 7.58 | 7.25 | 7.34 | 8.0 | keep editing |
| 2 | 7.67 | 7.80 | 7.56 | 7.736 | 7.7 | cleared, craft floor open, one craft cycle |
| 3 | 7.45 | 7.61 | 7.61 | 7.542 | cap | ships |

**Shipped under the bar, by 0.458.** What the round 3 judges still named, recorded as work for the next run because the cap allows only hard-fail repairs:
- **Frame 9 and the caption set the PUCT draft straight after Riot's 400 MW, and no claim says the standard agreement reaches a site that already holds a 345 kV interconnection.** All three judges said the close restates frame 6's date while the action sits in body type.
- Frame 6's "One bay, 10 MW" pill states a drawing rule in the grammar of a fact. The drawing disclosure is printed only on frame 1.
- The caption hook "Riot's largest lease" rests on c9, the chief executive's own characterisation, without attribution. The first comment no longer lists c9, because `sources_block.py` reads only printed ids and the caption prints none. Queued as `sources-block-omits-caption-only-claims`.
- Every lease term rests on Riot's release. No 10-Q or 8-K was read.
- Art:
  - Frame 2 still reads as a tile.
  - Frame 5 reads as a toy mechanism on a flat wall.
  - Frame 9's grid looks to float, with guide lines and banded clay.
  - Frame 1's pads sit low under a big sky.
- Variety: taped pads and survey stakes repeat no. 69 and no. 74, and this is the fourth company quarterly release in thirty days.

## Gates

Every gate below exited 0 on the final frames:
- `qa.py` (0 fails), `print_ban` (and `--assets`), `value_register` (v2), `distinct_check`, `deck_chassis`, `bespoke_check`, `depth_floor`
- `layout_check --require`, `dossier_check`, `figure_bearing`, `plan_render_check`, `craft_floor`, `coherence_check`, `texan_check`, `noun_trace`, `absence_check`
- `claims_check`, `copy_sync_check`, `aggregate_check`, `caption_check`, `word_ban`
- `panel_ready`, `art_preflight` and `--archive`, `ship_images`, `measure_shipped`
- `tests/test_article_edition.py`, `article_check`

**Gates that fired and were answered, never waived.**
- `dossier_check` refused frame 2's bottom band, written in plurals the word list doesn't match ("shadows"). It was reworded to name the lit, shadowed slabs.
- `layout_check` refused frames 2 and 5 twice, because their rects outgrew the subjects after the rebuilds. Each rect was redrawn around its subject by measurement.
- `panel_ready` refused:
  - frame 5's quiet ground at 3.02
  - frame 5's top-loaded composition after the first enamel pass
  - stale art reviews of frame 9, twice

  Each was answered by the frame, never by the gate.
- `qa.py` refused:
  - frame 9's horizon striking the dek, twice
  - frame 2's site line at 3.0 contrast
  - frame 9's hook at 3.7 contrast
- `aggregate_check` refused the rebuilt first comment's "two first party accounts" and "two official records" until they were declared with their claims.
- `article_check` refused two sentences over 30 words, which were split.

## Prompt audit

`prompt_audit.py` measured 1,928 tool calls and flags 66 as having waited on a permission decision. The longest was 30.9 seconds, and almost all were Agent and SendMessage calls. The no-stall hook was armed at 05:03:59 UTC, judged the session unattended at start from the host's own `CLAUDE_CODE_SESSION_ATTENDED=0`, and refused nothing. Nothing stalled the run. **This reading is interim.** Phase 19 takes the one that counts.

## Time

`studio_clock.py --report`, in minutes from wake: record 18.03, audition 30.2, art 51.01, review 91.82, panel 185.15, package 226.88. Most of the time between review and panel went to the binding critic read, the frame 2 honesty fix, the round 2 panel, the craft cycle and frame 9's three art director readings.

## At ship, what the site and shipped_check caught

- **`shipped_check` refused the FIG lines** on eight slides. `fig_inject` then broke frames 2, 4 and 7, whose guards read the whole FIG object, which is the queued `slide-guards-read-whole-fig-object` defect again. The guards were narrowed to the figures each frame reads. The re-render was byte-identical on every frame, and the art director re-read frames 1 and 9, whose sources moved, and accepted both.
- **`shipped_check` refused the topics angle's "three"**, a count word over no computed count. It now says "the delivery phases counted as bays".
- **`house_style_check` refused four sentences over 30 words** on the article page. Two were the claims' own paraphrase lines (c1, c3) in the verification list, and two were the article's joins (c10 with c14, c28 with c29). All four were split and the site rebuilt.
- `SITE=docs node tests/article_edition.mjs` passed 1,425 reader checks. It had to be run from a scratch copy beside a link to the global Playwright, because the repository has no `node_modules`.

## Retro

**The weekly machine pass was not due.** The last pass was November 27th and 196 items are queued.

**Queued today.**
- `full-deck-rerender-breaks-critic-hashes`
- `sources-block-omits-caption-only-claims`
- `close-repeats-the-schedule-frame`

**Repeats raised.**
- `lit-accent-drifts-in-lab`, now repeat 4. Frame 6's tape was hex converted to linear twice, and it held only with an unlit MeshBasicMaterial.
- `county-relief-reads-as-a-card`, now repeat 1. Frame 2 was named in all three rounds.

**Instincts.**
- Added `rerender-before-a-binding-read` at 0.50.
- Confirmed `a-paraphrase-can-outrun-its-quote` (frame 3's "feeds the campus" against c13) and `true-scale-must-fit-the-frame` (frame 2's chip).
- Contradicted `read-the-repair-at-feed-scale`. The craft cycle's repairs were each read at feed size and the art median still fell.

**Sources.** Logged in SOURCES_FIELD_LOG.md: a Soluna release url redirected, and a Lockheed Martin page returned 403. Neither was used or routed around.

**Grid Watch.** The page shows its November 1st advisory. Presentation only.

**The score row reads STALE and is left that way.** At ship the deck was re-rendered after `fig_inject`, and every frame came out pixel-identical to the renders the round 3 panel scored (mean and max absolute difference 0, and frame 9's hash equal to the art director's bound hash). The check compares file times, and no timestamp was moved to clear it. `run_complete.py` exits 0.

## Gate status

<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 32 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 3 warn(s) |
| aggregates     | PASS   | 9 declaration(s), 9 numeric phrase(s) in the render, all re-derived |
| assembly       | PASS   | 9 slide(s), 8.52 MB, vector |
| score          | STALE  | score.json predates the newest render, so it describes a deck that no longer exists. Re-run it |
| labels         | PASS   | 42 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 82 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 28,127 chars planned |
| caption        | PASS   | 148 words |
| craft floor    | PASS   | 9 frame(s), median 1940, floor 349 |
| plan vs render | WARN   | 0 of 39 acceptance item(s) checkable |
| texan          | PASS   | places Corsicana, Navarro County / body yes / deadline yes / next step yes |
| absences       | WARN   | 3 of 7 scoped to a named document, 4 unscoped |
| numerals       | PASS   | 35 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->

## Email

The Gmail draft was built by `gmail_draft.py` with `--ref claude/daily-2026-11-28`, passed `email_check`, and was created with `htmlBody`. **Read back, the connector had stripped every remote `<img>`**, so the first draft carried no slide thumbnails. A second draft carries the nine thumbnails as inline attachments referenced by `cid:`, and its read-back shows all nine. The imageless first draft was deleted. Nothing was sent. Social delivery was not attempted, because the edition did not merge.
