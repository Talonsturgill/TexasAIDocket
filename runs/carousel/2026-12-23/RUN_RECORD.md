<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 72 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 4 warn(s) |
| aggregates     | STALE  | aggregate_report.json predates the newest render, so it describes a deck that no longer exists. Re-run it |
| assembly       | STALE  | final/assemble_report.json predates the newest render, so it describes a deck that no longer exists. Re-run it |
| score          | FAIL   | 7.23 under this round's 8.0 rung; KEEP EDITING, a work order |
| labels         | ABSENT | label_report.json not written yet. Run scripts/carousel/label_guard.py <run-dir> |
| quantifiers    | ABSENT | quantifier_report.json not written yet. Run scripts/carousel/quantifier_check.py <run-dir> |
| verbatim       | ABSENT | verbatim_report.json not written yet. Run scripts/carousel/verbatim_check.py --date <date> |
| dossiers       | PASS   | 19,659 chars planned |
| caption        | PASS   | 143 words |
| craft floor    | PASS   | 9 frame(s), median 2078, floor 374 |
| plan vs render | WARN   | 0 of 27 acceptance item(s) checkable |
| texan          | WARN   | places College Station / body yes / deadline yes / next step NO |
| absences       | WARN   | 2 of 3 scoped to a named document, 1 unscoped |
| numerals       | PASS   | 8 numeral(s) over 9 frame(s), every one reachable |
| completion     | FAIL   | THE DECK DID NOT SHIP, so this run is not done |
<!-- gate-status:end -->
