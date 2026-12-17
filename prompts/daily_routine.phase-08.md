## PHASE 8 — SELECTION + DEDUPE GATE

At this phase entry, stamp `python3 scripts/carousel/studio_clock.py --date <date> --checkpoint record_done`.


Pick the story. **It must be a decision the record now holds**, which after Phase 5 is a question
you can answer rather than assume. A deck about something the docket does not carry is a deck
undermining the site it links to.

Run the pre-flight before you decide:

```
python3 scripts/carousel/dedupe_check.py --item tx-2026-0125 \
                                         --entities "PUCT, Oncor" --places "Hood County" \
                                         --keywords "transmission, 765 kV"
```

**`--item` is required**, the candidate's own docket item. Without it the thirty day rule can't
run and the gate exits 2.

**THE SEVEN DAY STORY RULE IS BINDING TOO (owner, December 7th, 2026: "We should not be covering
the same story two days in a row ever... we shouldn't even talk about the same thing in a week...
unless something is massive").** Before you decide, also run

```
python3 scripts/story_guard.py check --edition-id <date> --text "<candidate headline and its lead sentence>"
```

It reads every Texas post of the last seven days on every platform, published or queued (the film,
the velocity posts, one-offs and X copies included, not only decks), and judges each platform on its
own (owner, December 8th, 2026: "It should be per platform on the deduplication checks"). It prints
the platforms where the story is clear and the ones it would SKIP; the deck ledger counts only when
the week of posts holds nothing. Exit 3 means the story or its beat (robotaxis, autonomous trucks,
ERCOT large loads and the like) already ran on every platform: pick another story and say in writing which candidate it refused. Only a major new development may
pass, with `--major "<what is new and why it is major, 20 characters or more>"`; the reason is logged
to `ledger/story_guard/overrides.jsonl`, and the same reason goes in every manifest of the edition
as `story_major` or the publish helper refuses each post again. Exit 2 means the week of posts could
not be read: run it again, never pick on an unchecked story. The publish helper runs the same check
before every post and skips (exit 4) any post that repeats a story on its own platform or would land
on a later Central day than the edition's first post on that platform.

**EXIT 3 IS THE THIRTY DAY RULE, AND IT IS BINDING (owner, 2026-10-03). Pick another story.** It
fires when a deck in the window was built on the same docket item, when the candidate item's
claims mostly cite documents a deck in the window already cited, or when the same company appears
at the same place. Carousel no. 41 was Kodiak AI's Dallas to Houston lane seven days after carousel
no. 34 was the same company on the same lane. This gate warned, the run read the warning and chose
the story, two of three round 1 judges hard failed the window, and the deck shipped after five
rounds with variety at 5.5. A REPEAT is not yours to overrule, and no reading of the entry changes
it. Run the gate again on the next candidate, and say in writing which candidate it refused.

**Below that tier, the tool is a signal, not a verdict.** Read the full entry it names, not the
title. In the sibling product a lead survived this gate because the showrunner read a ledger
entry's truncated TITLE instead of its topic, angle, entities and keywords. It was a near-exact
repeat of a deck eleven days old, caught by luck one step from publishing the same story twice
inside the window. Two genuinely different decisions can share every entity in Texas, so exit 1,
a LIKELY REPEAT on words, means stop and read, never auto-reject.

**The same rule is checked again before every panel round.** `panel_ready.py` fails a deck whose
close, or two or more of its frames, cite claims from the docket item a deck in the window was
built on. One frame of context is allowed. Material brought in after selection is how no. 41's
frames 8 and 9 came to retell no. 34's close, and the repair is to replace that material.

Between candidates that pass every rule above, read `out/views/directive.json` and apply it
exactly as `prompts/view_loop.md` says. It breaks a tie and never overrules a gate or the record.

Say in writing why this story and not the others.

