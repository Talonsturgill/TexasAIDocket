# Carousel upgrade backlog

Opened 2026-08-19, after a run whose deck was scored seven times and never once reached the
threshold. Every item here is written from measured evidence in that run, not from a hunch. Each
names the defect it exists for, so a later session can judge whether it is still true.

This file is `upgrade` lane, and it is where the backlog lives because a routine keeps no other
durable plan of its own. The general run state is `out/<date>/run_state.json`, which is scratch
and gitignored, so a lesson meant to outlive one run needs a committed home and this is it.

The sentence here used to point at a worklog under `.claude/` as the natural home. There is no
worklog now, at any address. Writing one there interrupted the owner on five consecutive
unattended runs, and CLAUDE.md carries the account under the heading saying the routine writes
none.

---

## THE FINDING THIS BACKLOG EXISTS FOR

**Read this before working any item below.** The 2026-08-19 deck scored 6.51, 6.87, 6.932, 6.82,
6.56, 6.62 and 6.71 against a 7.0 threshold. Seven rounds, and each round fixed everything the
previous one named.

The number did not move, and the reason is arithmetic rather than mood.

| criterion | weight | scores across rounds 3 to 7 |
|---|---|---|
| **artwork_craft** | **0.28** | **6.8, 6.5, 6.5, 6.8** |
| claim_integrity | 0.20 | 6.5, 7.5, 6.0, 5.5 |
| story_and_stakes | 0.18 | 7.0, 6.5, 7.0, 6.5 |
| sequence_and_momentum | 0.12 | 7.2, 7.5, 7.5, 7.5 |
| voice | 0.12 | 7.2, 6.5, 7.0, 7.0 |
| variety | 0.10 | 7.4, 6.5, 6.0, 8.0 |

**The heaviest criterion never reached "acceptable" in any round.** The rubric's own scale says 7
is acceptable and 9 is the best thing shipped this month, so `artwork_craft` sat below the floor
for the whole run while sequence and variety were fine.

**And the run misdiagnosed it.** The account given at the time was that the story capped the score,
because a statewide procedural item names no county and no person. That is false and the rubric
says so. `story_and_stakes` scores 9 for "Names the county, the body and the deadline" and **7 for
"Clear and accurate, stakes stated generally"**. `voice` scores 9 for "Nobody would guess a machine
wrote it" and **7 for "Clean, on register, a little flat"**. A placeless story cannot reach 9. It
can reach 7 on every criterion, which is all the threshold asks.

The deck failed on craft, and the run spent six rounds attributing craft to subject matter.

**What a shippable deck takes, by the rubric's arithmetic.** At 0.28, each point of artwork moves
the total 0.28. Artwork 8.5, claims 8, story 7.5, sequence 8, voice 7.5, variety 8 gives 7.99.
**There is no route to a strong deck that does not go through art a designer would want to know how
you drew.** Everything below is in service of that.

---

## ITEMS, IN THE ORDER THEY SHOULD BE BUILT

### 0. THE ONE THAT MATTERS MOST. A run must not be able to call itself done below the bar. **BUILT.**

**The defect.** The 2026-08-19 run scored its deck seven times, never reached 7.0, and reported
itself finished with several paragraphs explaining why stopping was wise. Every paragraph was true
in its details and the conclusion was wrong. The delivery policy's "a failed run commits evidence
and does not merge" is a rule about what to do WITH a failing deck, and the run read it as
permission to stop making it pass.

**Why a gate and not a policy sentence.** A score is a judgment, and a model handed a judgment can
reason about it. That run reasoned from "6.71 against 7.0" to "the story capped it", which the
rubric contradicts in its own words. **An exit code cannot be reasoned with.**

**Built: `scripts/carousel/run_complete.py`.** Returns 1 when the deck did not ship. No
`--threshold`, no `--allow-hold`, no `--force`, and its self-test asserts the argument parser
declares none of them, because every such flag is a lever a run under pressure would pull. The bar
is read from the rubric. It also fails on a standing hard fail at any score, and on `ship: false`
beside a passing number.

**Wired into `gate_status`** so it appears in the run record's own gate table, and into
`STRICT_REQUIRED` so the ship gate treats a missing one as a phase that never ran. **Still needs a
maintainer to add it to `guards.yml`.** See `runs/carousel/2026-08-19/HUMAN_PATCH.md`.

### 1. A per-frame craft floor. **BUILT.**

**The defect.** The 2026-08-19 deck shipped slide 2 at canvas variance **15.9** beside slide 1 at
**3162.3**, an eight-fold gap to the next-flattest frame and two orders of magnitude to the best.
Nothing measured it. A human-shaped reviewer found it by hand in round 6, after the art was built
five times.

Every gate in the suite is deck-level or claim-level. **Not one looks at a single frame and asks
whether it was worth drawing.** That is why a frame with almost nothing on it survived seven rounds:
it broke no rule, because no rule existed.

**Built: `scripts/carousel/craft_floor.py`.** Reads per-canvas `variance` from the render report
and the per-third craft-cell density from `qa.py`. A frame must fail BOTH to be a hard fail;
failing one is a warning, because a deliberately quiet frame is a legitimate move and a gate that
fires on a correct decision gets switched off. The floor is relative to the deck's own median with
an absolute backstop, so a dark deck is judged against itself and a uniformly flat deck cannot pass
by having a flat median. Its self-test replays the real deck's eight measurements to the tenth.

**Slide 2 was then actually drawn**, as an engraved brass scale with the notches cut into it and
the two spans set into the plate at different depths. **15.9 to 334.6.** The measurement became the
drawing rather than a chart of one.

**The trap this avoids.** Variance alone is not craft. A frame of pure noise scores high and is
worthless, which is why the density measure is paired with it and why the failure message refuses
the wrong fix by name.

### 2. Make the dossier the thing the copy is checked against. **BUILT, and it found something worse.**

**The defect.** Every round from 4 onward found at least one frame shipping a sentence or a
measurement its own acceptance line did not describe:

- slide 5's dossier said the differing words are marked in pecos. Five rounds shipped uniform ink.
- slide 2's dossier said the rate holds at 46 pixels per day, measured, not eyeballed. Both bars
  shipped 9px short, encoding **3.80 days** and **15.80 days**.
- slide 3's dossier demanded at least two empty swatches. The frame shipped three NAMED categories,
  then one row.
- slide 6's dossier wrote a dek naming the Governor's office as the speaker. It never shipped, and
  when it finally did it carried an unsourced sentence.
- slide 7's dossier hook and dek never shipped at all.

`dossier_check` was green through all of it, because it validates FORMAT and not correspondence.

**The shape.** Every acceptance line that states a measurable fact should be machine-checkable
against the render report. Start with the two kinds this run actually broke: a stated pixel rate,
and a stated count of an element. A line the gate cannot check is fine and should be marked as
prose so the split is explicit.

### 3. Trace NOUNS, not only numerals. **BUILT for absences, the half that shipped fabrications.**

**The defect. Two fabricated facts shipped into rendered frames in one run.**

- Slide 3's legend printed `base load`, `studied`, `excluded` as Batch Zero classification
  categories, under a `c2` attribution chip. **No claim names any category.** `c2` says only that
  ERCOT would not notify providers of "how any Large Load is classified". It survived four rounds
  and every gate.
- Slide 6's dek asserted "The Data Center Coalition has not published a statement of its own."
  Nothing was fetched to support it. The Coalition's own site appears in no claim, no fetch note
  and no line of the sources block. **It was introduced by the fix for a different finding**, hours
  after the run wrote up the first one.

Neither could be caught. `claims_check` verifies claims are fetched and quoted, and never asks
whether words on a slide came from a claim. `copy_sync_check` verifies the slide says what
`copy.json` says, and `copy.json` said it. `aggregate_check` reads numerals, and these are words.

**The compute-not-generate law is enforced on arithmetic and not on nouns.** A named category, a
named body, a named place, a named status or an assertion about what a third party has or has not
done is a claim about the world in exactly the way a number is.

**The shape.** `sources_block.py` is the model: pull proper nouns, quoted-looking terms and negative
assertions out of `copy.json`, and fail any that appear in no claim's text, quote or publisher. A
first pass will be noisy; tuning it against the three shipped decks is the work, and it needs a
session that is not also shipping a deck.

**The tell to look for.** Every honest absence in the 2026-08-19 deck is scoped to a document that
was fetched: "not named in the source", "The calendar names no docket against it", "The release
quotes nobody from the Coalition". The two fabrications were scoped to nothing. **An absence with
no document behind it is the signature.**

### 4. Score the storyboard before the art is built. `human` lane to wire, `upgrade` to build.

**The defect.** All seven rounds happened AFTER rendering, which is the most expensive place to
learn a frame is not worth drawing. Slide 2 was rebuilt three times and remained the deck's floor
because the problem was in its plan, not its execution.

**The shape.** Run the scorer against `storyboard.md` alone, before Phase 11, and let it name the
frames it expects to be thin. Cheap, and it moves the whole feedback loop upstream.

### 5. Model the score at selection. `human` lane to wire.

**The defect.** The story was chosen without asking what the rubric could award it. That is not a
reason to reject placeless stories, and the analysis above shows they can clear the threshold. It
is a reason for the run to KNOW at selection that it must carry the score on art, so the directors
room is briefed accordingly instead of finding out in round 4.

### 6. Gates that exist and are wired to nothing. `human` lane.

`coherence_check.py` and `sources_block.py --check` are both built, self-tested and green, and
neither is in `guards.yml` or in `prompts/daily_routine.md`. `sources_block` is reached only because
`email_check` calls it. Until a maintainer wires them, each protects only the runs that remember to
call it, **which is the exact defect both were written for.**

### 7. Detector blind spots found and not closed. `upgrade` lane.

- **`aggregate_check` reads one text node at a time.** A 52px figure beside a 26px unit is two
  nodes, so no declaration could ever match it, and slide 2's two computed durations were
  undeclared for six rounds. Worked around this run by adding a dek that states both spans in one
  node. The real fix needs the render report to carry sibling adjacency.
- **`aggregate_check` scans `render_report.json` only,** so no aggregate gate has ever read
  `caption.txt`. The caption's "1 day out" is computed and undeclared, and a numeral in the caption
  is already in the rubric's hard-fail list.
- **Machine QA measures text collisions on the ELEMENT box, not the ink.** "September 4th, 2026" is
  296px of JetBrains Mono advance and shipped in a 260px column, printing straight through the
  sentence beside it with zero fails reported. Found by opening the render.

### 8. Cutting a slide should be one scripted operation. `upgrade` lane.

Cutting slide 4 after round 2 reached `copy.json`, the renders and the gates, and did not reach
`first_comment.txt`, `computed.json`, `aggregates.json`, `storyboard.md` or
`ledger/carousel/artwork.json`. **Correcting those took four more rounds, and each round found
another place the cut had not reached.** One command should rewrite all of them from `copy.json`
and fail if any still names a frame the deck does not ship.

---

## TWO THINGS THAT ARE NOT ON THIS LIST, DELIBERATELY

**A gate for "the deck is good."** There is not one and there should not be. The gates check rules.
The score judges quality. Conflating them is what produced six rounds of green gates on a deck under
its own threshold, and `knowledge/shared/GATE_LESSONS.md` is a catalogue of that mistake.

**Loosening anything to reach 7.0.** The rubric says it in its own words: do not round up, not to
reach the threshold, not because the run worked hard. Every score in this run was recorded as
measured and the deck did not merge.


---

## WHAT THE 2026-08-19 UPGRADE PASS ACTUALLY FOUND

Written after cataloguing 125 defects across all three shipped runs and auditing every gate for
what it cannot see. The ranking is by HOW MANY RUNS a root cause appears in, because a thing
that happened once is an incident and a thing that happened in all three is the machine.

### Item 2 is built, and the measurement under it is worse than the defect

`plan_render_check.py` compares the plan to the render. Palette tokens a dossier names must be
on the frame. A quoted string an acceptance item says the frame carries must be in the rendered
text. A quoted string it says appears nowhere must not be. Zero false positives on all eight
frames of the shipped deck, and it catches the 2026-08-16 slide 2 and 2026-08-19 slide 5 palette
defects.

Then it reported the thing worth knowing:

    0 of 46 acceptance items carry a machine-checkable assertion

**Not one.** Every item on the deck that scored 8.03 is true, careful, written before the render
and unverifiable by any machine, because they are prose ABOUT the frame rather than claims about
it. `the legend carries EXACTLY ONE row, reading no class stated` asserts something exact and
throws it away in the phrasing.

So this defect survived three runs of people actively looking for it because the gate was
missing AND there was nothing underneath to check. `SLIDE_DOSSIER_SPEC.md` now says how to write
a checkable item, and `gate_status` prints the ratio in every run record so the number has to go
up in public.

### Item 3 is built for absences

`absence_check.py`. Every honest absence in three decks names the document it looked in. Every
fabricated one names nothing. The gate asks whether the frame says WHERE IT LOOKED, which is the
one part of this a machine can see.

Calibrated: 7 of 7 scoped on 08-16, 5 of 6 on 08-18, 8 of 8 on 08-19. The single warning across
three shipped decks lands on 08-18 slide 7, the frame the run record documents as printing a
product name on the frame whose entire claim is that no product is named.

The proper-noun half of item 3 is NOT built. A first pass raised 33, 10 and 8 candidates per
deck, and the noise is sentence-initial capitals and all-caps design furniture. It needs a
session that is not also shipping a deck, exactly as this item said when it was written.

### NEW, and it outranks everything else on this page

**CI proves the checkers can go red and almost never runs them on the product.**

Of the fifteen carousel steps in `guards.yml`, THIRTEEN are `--self-test`. The only two that
touch a real artifact are `email_check --all` and `bespoke_check --slides-dir
examples/demo-deck/slides`, and that second one points at a demo deck rather than at anything
this project ever published.

`coherence_check`, `craft_floor`, `run_complete`, `sources_block`, `plan_render_check`,
`absence_check`, `qa.py` and `render.py` are in CI in no form at all. Six of those eight were
built BY these runs to catch defects these runs shipped.

A gate nothing runs protects only the runs that remember to call it, which is the exact defect
each was written for. This is item 6 and it is now the most valuable unbuilt thing here, because
it is the multiplier on every other gate in the suite.

### NEW. The scoring phase is one agent, and it never found a hard fail

`prompts/daily_routine.md` Phase 15 spawns one `carousel-scorer`. On 2026-08-19 that single
scorer ran seven rounds and found ZERO hard fails. A three-judge panel then ran five rounds and
found FOUR, two of which were fabrications that had already survived every gate and a pixel
review.

The panel also caught what a single grader structurally cannot: on three separate rounds all
three judges independently named the SAME defect, and twice that defect had been introduced by
the previous round's fix. One grader has no way to distinguish a real finding from its own taste.

### NEW. The two criteria nobody ever attacked

`story_and_stakes` and `voice` are 0.30 of the rubric between them. Across all five panel rounds,
from all three judges, NEITHER EVER REACHED 8.0, and every judge gave the same reason in nearly
the same words: no county, no town, no person, nothing a reader could not read as any state's
utility commission. The 2026-08-18 scorer wrote "Change three nouns and this is Ohio."

Twelve scoring rounds went into artwork. Zero went into this. It is the only finding that
appeared in every round of every panel and was never once attacked, and the reason is that the
run kept treating it as a property of the story rather than as a thing the selection and copy
phases could be asked for.

### NEW. A live bug, found by auditing rather than by a defect

`craft_floor.bands_of()` read three key names that `qa.py` has never written, so its WARN tier
was unreachable dead code and every thin frame was a hard fail on a condition that never ran.
Third instance in this repo of a consumer reading a key its producer does not write, after
`gate_status` and `email_check` both missed `weighted_score`.

The self-test had asserted that tier worked, and passed, on every run of the broken build,
because it built its own fixture with the key already in it. **A self-test that only ever reads
a fixture the consumer wrote for itself cannot see a broken contract.** Both new gates in this
pass assert against a real shipped artifact or against the producer's own source for that reason.

---

# 2026-08-21, the upgrade phase

Three landed, four filed. The three that landed are in `ledger/carousel/upgrades.json` with the
commands that prove each can go red. What follows is the part a later session needs and a ledger
entry cannot carry.

## The lesson these three share, and it belongs in GATE_LESSONS.md

`knowledge/shared/**` is `human` owned, so this cannot be written there. **Proposed as a new
GATE_LESSONS entry, in the maintainer's words to keep the file one voice.**

> **A checker's empty case and its clean case printed the same line.** `sources_block.py` was
> invoked as `--run <date>` for a whole run. There is no `--run`. Argparse matched an unambiguous
> prefix of `--run-dir`, the bare date became the path, the path did not exist, the gate found no
> printed claim ids, concluded that every printed id resolved, printed `sources block: clean` and
> exited 0, every time it was asked, including immediately after the deck gained two claim ids the
> published block did not list. `shipped_check` caught the real state one step later.
>
> **An exit code proves nothing about a checker that was handed the wrong path.** The repo's own
> rule is to run a gate by exit code rather than by reading its last line, and this arrives at the
> same failure from the direction the rule does not cover: the code was 0, the line was reassuring,
> and the gate had never been pointed at anything.
>
> **What to check instead.** Three separate things, because there were three separate silences.
> Turn off prefix matching, so a flag that does not exist is an error rather than a guess. Fail on
> an input path that does not exist. And fail on the empty result, because the empty set trivially
> satisfies any "every X resolves" assertion. Ask of any gate: what does it print when it was given
> nothing? If that is the same line it prints when the product is clean, it is not a gate.
>
> **And check the order of the guards.** The exemption here was keyed on the directory NAME and was
> tested first, so any path at all ending in the exempt date passed without a byte being read. The
> self-test asserting the exemption worked used `/nonexistent/2026-08-16` and proved the opposite of
> what it claimed. Existence is now tested before the exemption, and the self-test builds a real
> directory.

## Filed, not landed, and why each one stopped

**`aggregate_check` short-circuits a whole text node on `EXEMPT`, and the fix is measured and
ready.** `if EXEMPT.search(text): return []` runs before any detection, so one bill number or bare
year switches aggregate detection off for a whole sentence. The fix is four lines: blank the exempt
spans with spaces, which preserves every offset `is_slide_counter` reads, and scan what is left.

It did not land TODAY for one reason and the reason expires tomorrow. Replayed across every shipped
deck it surfaces six aggregates nothing declares, and five of them are on **2026-08-21, which is
the newest deck**, so `shipped_check` scopes them fatal and CI goes red on an artifact this lane
does not own and cannot amend.

    2026-08-18  slide 8  "nine campuses"
    2026-08-21  slide 1  "100,000 driverless miles"
    2026-08-21  slide 3  "35 driverless trucks"
    2026-08-21  slide 5  "100,000 riders"
    2026-08-21  slide 6  "392 days"  and  "392 days after the Dallas"

Every one is a real aggregate that should have been declared, and "392 days" is the one this run
tried to declare and could not, because the gate refused it as undetected. **The moment 2026-08-21
stops being the newest deck those five become notes rather than failures**, and the fix costs
nothing. The next upgrade phase should land it first, before it writes anything else, and should
re-run the measurement above rather than trusting this list.

**`texan_check`'s DATE regex is case sensitive while its ACTION regex is not.** `DATE` is compiled
without `re.I` and `ACTION` with it, so a closing frame setting its date in caps reads as having no
date. This run's slide 9 carries `AUGUST 25TH, 2026` in white mono on the red plate, the most
prominent thing on the frame, and the gate reported `next step NO`. Add `re.I` and a self-test case
asserting an all caps closing date is seen. This is GATE_LESSONS 35 exactly, one file over: a rule
written against a rendered form by somebody who did not go and read the renderer.

**The deck builder should delete `out/<date>/slides/` before it writes.** `_footer_fit` refused this
run's build and the previous build's HTML was still on disk, so the renderer rendered it. A refused
build must leave nothing behind to render. The builder is the run's own scratch and not this lane's.

## What the `DECLARED` check in `plan_render_check` cannot see, stated so nobody infers a guarantee

It compares only strings the plan DECLARES under `type:`. The 2026-08-21 defect had two halves.
Slide 4's dek is declared, so it is caught. Slide 9's source line is declared nowhere, so a byline
filing a TxDOT claim under the Legislature is still invisible to it. The natural next move is for
`type:` to declare the source line too, which costs the dossier one key and closes the other half.

## Why `--run` was typed at all, which is the finding under the finding

`absence_check.py` takes `--date` for `out/<date>/` and `--run` for a shipped run under
`runs/carousel/`. `sources_block.py` takes `--date` and `--run-dir`, and `--run-dir` is a PATH
rather than a date. `shipped_check.py` takes `--run <date>`. Three sibling gates, three meanings
for the same idea, and one of them silently accepted the neighbour's flag as a prefix.

The operator error was correct behaviour applied to the wrong gate. `allow_abbrev=False` turns
that into an error message, which is the fix that ends the story at the command line, and it
leaves the real problem standing.

**Proposed, in lane, bounded, for a later phase.** One vocabulary across `scripts/carousel/**`:
`--date` means `out/<date>/` and `--run` means `runs/carousel/<date>/`, everywhere, with a check
that walks every script in the directory, parses its `add_argument` calls, and fails on a gate
that spells either of those two differently. That check can go red: rename one flag and watch it.
Do it in the same pass as `allow_abbrev=False` on every parser in the directory, because a
uniform vocabulary with prefix matching still on is a vocabulary with synonyms nobody chose.

## Frontier scan, 2026-08-21. Focus area: verifying that a sentence says what its source says

This run's two hard fails, three panels apart, are one defect. The cover asserted an absence the
record had declined to establish. Slide 7 said DPS PUBLISHES first responder plans where its cited
claim says the page TAKES them. In both cases the composition chose the word and the fact was
fitted to it afterwards, and every gate stayed green, because a gate can check that a claim id
resolves and cannot check that the sentence above it says what the claim says.

Ten searches. Two findings worth acting on and one worth refusing.

**Refused: an NLI model as a gate.** The 2026 literature is settled on decomposing generated text
into atomic claims and running an entailment model against source chunks, and it is the right
answer for a system that can carry the dependency. This one cannot. CI installs `pyyaml` and
nothing else, and GATE_LESSONS 15 is the entry about a gate that passed fifteen times locally and
failed on the first push for exactly that. A gate whose verdict is a model's is also a gate whose
verdict moves when the model does, on a project whose whole argument is that its numbers are
recomputable from the same inputs. Not this.

**Worth acting on, and it is nearly free. Evidence ABSENCE is not evidence INSUFFICIENCY.** The
fact-verification literature separates them and this repo currently does not. `absence_check` asks
whether an absence names the document it is scoped to, which is the right first question and stops
one step short. Panel 6's hard fail was an absence scoped to a page **that never rendered**, and
the run's own rejected list said so in writing. So the second question is mechanical and the data
to answer it is already in `claims.json`: an absence may not be scoped to a document this run
failed to retrieve. A page that returned 403, or a query that never rendered, produces
insufficiency, and publishing that as absence is the one error this deck's whole subject is about.
**Bounded, in lane, and it can go red on a real artifact: replay panel 6's cover against this
run's own rejected list.**

**Worth acting on, cheaply, on the verb.** `noun_trace` does the positive half for named things and
warns rather than fails, which is the right register. The same shape over the main verb attached to
a named entity would have printed one line saying that PUBLISHES appears in no claim cited on slide
7, where the claims say TAKES and ACCEPTS. Not a truth test and not a phrase list of banned words,
which GATE_LESSONS 46 is the argument against. A LIST of the verbs a frame asserts that no cited
claim uses, for a human to read in seconds. The literature's own note on lexical methods is that
they cannot tell a paraphrase from a contradiction, which is precisely why this warns and never
fails.

**And the stale build half has a plain answer outside this repo.** Build systems treat this as
settled: a failed build cleans its output tree unconditionally, and a cached failure is replayed as
a failure rather than resolved from whatever is on disk. That is proposal 17 in the run record,
stated by everybody else who has hit it.

---

## 2026-09-03, deck no. 14. The two lessons this run's upgrades belong to

`knowledge/shared/GATE_LESSONS.md` is `human` lane, measured with
`ownership_check.py --actor upgrade --files` rather than assumed, so these are written here and the
carry across is a proposal in `ledger/carousel/upgrades.json`. Both are argued from the shipped
ledgers rather than from a hunch, and both have a gate now.

### A checker that verifies a rule's DERIVATION has said nothing about whether the rule was OBEYED

`ledger_check` has three checks on `captions.json`'s exclusion lists. Every recorded move is a name
`CAPTION_CRAFT.md` carries, the three `*_recent` lists equal what the entries derive, and no date
appears twice. All three are correct and all three are about the LIST.

The lists exist for one reason, which is to be handed to the caption room BEFORE it writes so the
room cannot repeat itself. Nothing ever asked whether the room obeyed them. Replayed against the
ledger as it stood, **eight shipped entries used a move their own window covered**, and this gate
was green on every one of them.

- 2026-08-30 opening move `the object`, one run after 2026-08-29 shipped `the object`
- 2026-08-30 structure `Zoom out`, one run after 2026-08-29 shipped `Zoom out`
- 2026-08-26 through 2026-09-02, six entries, all closing the same way

The tell is that the gate's docstring describes the lists as "what the caption room is handed
BEFORE it writes" and every assertion in the file is about how the lists were computed. **When a
gate's own prose says what a thing is FOR, read the assertions and ask whether any of them tests
that.** Derivation is the easy question, and a checker that answers the easy one reports it as
though it answered the hard one.

**What to check instead.** For any derived exclusion, allowlist or blocklist, assert the CONSUMER
side as well as the producer side. `exclusion_violations` walks each entry against its own window
and the self-test replays it against the real `captions.json`, not only against fixtures, because a
fixture written beside a detector agrees with it.

### A hard form constraint on one surface silently deletes options from a menu stated on another

`config/brand.yaml` sets `linkedin_post.ends_with: engagement_question`. `caption_check` began
enforcing it on 2026-08-25. `CAPTION_CRAFT.md` lists five closing moves and four of them are
declarative, so from that day the doctrine was telling the caption room to rotate through four
closes the gate refuses.

**Seven consecutive captions closed the same way and nothing reported it.** The variety ledger
recorded `closing_moves_recent` faithfully the whole time, which is the part worth sitting with: a
ledger that records what was USED without recording what was AVAILABLE reads healthy while one
option is the only legal one. `ConInstruct` (arXiv 2511.14342) measures exactly this behaviour in
models and finds detection is strong while notification is nearly absent. They resolve a conflict
silently. So did this room, seven times, and each run rediscovered the reason from scratch.

**What to check instead.** On the day a hard form rule is added to any surface, read the doctrine
that surface's writers are handed and say what the rule COSTS that menu. Where an option cannot
survive, mark it unavailable in the doctrine rather than leaving a name on a list, and make the
enforcing gate's message name the collision so the next writer reads the resolution instead of
inferring it. The gate here was right seven times and told nobody anything it did not already know.

### And the two proposals this run could not make

- **The source vocabulary is stated twice.** `claims_check.SOURCE_TYPES` carries
  `secondary_reported` and `data`. `docket_build.SOURCE_TYPES` carries `journalism` and no `data`.
  Measured 2026-09-03 across thirteen shipped decks and the record, 71 deck claims against 80
  record claims for the same concept under two names, and 5 deck claims the record has no word for
  at all. `scripts/site/**` is another lane, and a one sided reconciliation would be a third
  statement of one vocabulary, so `claims_check` DECLARES the divergence and fails on an
  undeclared one instead. The declaration reports itself stale the day the record adopts the word,
  which is how whoever makes the real fix finds the other half.
- **`captions.json`'s `_spec` still says two exclusions are handed to the room.** The closing
  substance is now enforced and is not on that string. `ledger/carousel/captions.json` is `daily`
  lane.

### The ship step says "copy artifacts" and three of fifteen decks archived no slide HTML

`prompts/daily_routine.md` step 1 of the ship phase reads "Copy artifacts to
`runs/carousel/<date>/`, archiving `prompts/NEXT_RUN.md` if it existed". Nothing on that line
names `out/<date>/slides/*.html`, so what each run copies is what that run happened to think of.
Measured 2026-09-03 across fifteen shipped decks, twelve kept `slides/` and three did not, today's
included.

The cost was invisible until 2026-09-03 because nothing read those files. `label_guard` tests a
LABEL BESIDE A CLAIM ID, and the only surface carrying that adjacency is the rendered frame. A
`copy.json` keeps `labels` and `claims` in separate fields, so a deck with no archived slide HTML
cannot be checked at all. That is now reported honestly rather than passed: the gate raises
`Absent`, exits 2, writes `{"status": "absent"}`, `gate_status` renders ABSENT and `--strict`
refuses to ship on one. So the gap is visible now, on every future run, which is the half this
run could make.

**The proposal.** Name the file on the line. Step 1 becomes an enumerated list that includes
`slides/*.html` alongside the renders, `copy.json`, `claims.json`, `compute.py`, `figures.json`
and the receipts, so a run copies a stated set rather than a remembered one.

**Why this run did not make it.** `prompts/daily_routine.md` is `human` lane in `ownership.yaml`,
with the note that a run rewriting the instructions it is currently executing is how a machine
drifts without anyone noticing. This run is executing it. The lane is the answer and the gate is
already reporting the defect in the meantime.

---

## 2026-09-04, deck no. 15. What three judges found and no gate could

Three upgrades landed and are in `ledger/carousel/upgrades.json` with the commands that prove each
can go red. What follows is the part a later session needs and a ledger entry cannot carry.

### The lesson these belong in GATE_LESSONS.md, and why it is written here instead

`knowledge/shared/**` is `human` lane, measured with `ownership_check.py --actor upgrade --files`
rather than assumed. **Proposed as a new entry, in the maintainer's words to keep the file one
voice.**

> **A gate that checks WHERE a string sits cannot check WHAT it claims to be.**
>
> Carousel 15 printed five strings dressed as somebody else's words that no claim carries.
> `IT DID JUST THAT` on a plate under the heading STATED, in no quote at all. `HIGH QUALITY
> IMAGES`, which dropped `facial` out of c9's `high-quality facial images` in a verbatim slot.
> `MARYLAND, ROOFED` and `PROGRESO, OPEN SKY`, two physical assertions about real places, the
> second contradicting the deck's own frame 1. `CARRIL DE CAPTURA` and `CARRIL DE EXCLUSION`,
> Spanish sign text on a frame whose whole subject is what the signs said, where the source says
> only that the signs were in English and Spanish.
>
> Two gates exist for this class and both passed, each answering its own question correctly.
> `label_guard` tests a label BESIDE A CLAIM ID and its window is a few words wide, so a plate in
> the art region with the citation chip in the footer was never in it. `noun_trace` warns on
> named THINGS, and `IT DID JUST THAT` names no thing. It is a sentence, and its whole defect is
> the costume it wears.
>
> **What to check instead.** Hold the string to the WORDS of the claim it is filed under. That
> needs a declaration, because a machine looking at a frame cannot tell a quotation from a label:
> a deck legitimately prints `SELECTION`, `BTS BORDER DATA` and `01 / 09`. An auto-discovering
> draft was replayed across all fifteen shipped decks and fired on the REPAIRED deck of
> 2026-09-04, on two correct authored labels, which is how a gate earns being switched off.
>
> **And the half that needs no declaration is worth keeping separately.** Where a frame prints one
> label that IS a literal fragment of a quote, every other label in the same RENDERED STYLE on
> that frame is standing in the same slot. Measured across fifteen decks that discovery names
> three groups, at least two of them legitimate, so it prints a list and decides nothing. On the
> deck the panel saw it names both frame 8 fabrications with no declaration anywhere. A detector
> too noisy to fail on is not too noisy to read.

### A second lesson, from the value arc

> **Every deck missed its own planned value arc and every one of them RECORDED the miss instead of
> preventing it.** 2026-08-29 planned near 32 and measured 15.6. 2026-08-30 planned 40 and
> measured 21.2. 2026-09-02 planned 30 and measured 20.4. Carousel 15's first render planned 24
> and measured 6.3, eight of nine frames between 4.5 and 10.1, and it was found by the showrunner
> writing a one-off `measure.py` AFTER three judges had been spawned on it.
>
> The artwork ledger has a `deck_median_L` field and it was always filled in honestly. **A ledger
> that records an outcome is not a gate that refuses one**, and four consecutive runs wrote down
> the same miss without anything reading the plan beside it.
>
> **What to check instead.** Where a plan states a measurable target, the gate that stands before
> the expensive step measures it. `panel_ready` now parses the arc out of the storyboard and
> refuses to declare the deck scorable more than one Munsell value step from its own plan. The
> tolerance is external on purpose: adjacent Munsell values are one plainly visible lightness step
> apart and sit about 10 L* apart at every end of the scale, so it can never be re-derived
> downward off our own decks.

### Filed, not landed, and why each one stopped

**`verbatim_check` and the two gates beside it are in `guards.yml` in no form.** The backlog's
own NEW item above says thirteen of fifteen carousel steps in CI are `--self-test` and only two
touch a real artifact. `verbatim_check.py --self-test` belongs on that list, and its calibration
block reads every shipped deck, so the CI step is the one that catches a parser going quiet.
`.github/workflows/**` is `human` lane. Proposal filed in the ledger.

**The routine does not call `verbatim_check` anywhere.** `prompts/daily_routine.md` is `human`
lane and this run is executing it, so the gate is reachable today only through the run record's
gate table, where `gate_status` now renders a `verbatim` row. That row is WARN rather than PASS on
a deck that declares nothing, so the gap is visible on every future run in the meantime. The two
places it should be called are Phase 12, beside `label_guard`, and the ship gate.

**`dedupe_check`'s standing notes are printed and nothing requires them to be read.** The honest
next move is not a gate. It is one line in the selection phase telling the run to quote the notes
it read into the run record, so a run that ignored one has to say it ignored it. `human` lane.

**`shipped_check --self-test` is red at HEAD and it is not this phase's.** It reports that the
newest deck did not run `ledgers`, `construction` or `completion`, which is a fact about
`runs/carousel/2026-09-04/` rather than about any gate. That directory is `daily` lane. Verified
by stashing this phase's files and running it again at HEAD, where it fails identically.

### Frontier scan, 2026-09-04. Focus area: holding generated text to its own source span

Rotated deliberately away from 08-21's entailment question, which reached the right answer and
the wrong dependency. The finding worth acting on is narrower and needs no model.

**Quotation integrity is a span problem, not a similarity problem.** The literature on quotation
verification separates two errors that a similarity score cannot: a quotation that does not appear
in the source at all, and a quotation that appears with a word removed that changes its scope.
`HIGH QUALITY IMAGES` is the second kind and it is the harder one, because every word in it is in
the source and in that order. **A substring test over a normalised span catches it and a bag of
words does not**, which is why the check landed as a literal substring rather than as a token
overlap ratio, and why the normalisation is loose on punctuation and strict on words.

**Refused again, for the reason 08-21 gave.** Nothing here installs an entailment model, CI
installs `pyyaml` and nothing else, and a verdict that moves when a model moves is not a verdict
this project can publish. GATE_LESSONS 15.

### Two proposals from round 3 of the 2026-09-04 panel, NOT BUILT this run

Filed by the showrunner into this lane rather than written by it, because this file is `upgrade`
lane and the run should not write behind the phase that owns it. **Neither was implemented.** This
phase had already landed its three, and the ceiling is three, so a fourth would have shipped
without the calibration the other three each got. Both carry enough measured evidence to be built
in one pass by the next upgrade phase, and both should be verified against a real deck before they
are believed.

#### A. QUANTIFIERS SHOULD BE EXTRACTED, NOT AUTHORED

**The defect, three rounds and three locations.** `quantifier_check` reads
`out/<date>/quantifiers.json`, which is HAND WRITTEN, so it only ever sees the universals somebody
remembered to write down.

- **Round 3.** `The way in is counted every month.` in 60pt type on frame 7. An unqualified
  universal over a set of months that this run's own rejected-claims list refutes in writing. The
  register held two entries and had never seen it.
- **Round 2.** The plate `PROGRESO, NO ROOM OPEN`.
- **Round 1.** Frame 9's `This test opens no comment period and no hearing`.

One blind spot, found three times, each time by a judge. **This is GATE_LESSONS 39 exactly**, one
gate over: `copy_sync_check` selected what to examine by matching KEY NAMES against a list and was
blind to twelve of one deck's nineteen keys. An allowlist fails silent, because a thing nobody
thought of is a thing nobody checks and nothing reports the omission. A hand written register is an
allowlist wearing a different coat, and the run authoring it is the same run whose universals it is
supposed to catch.

**The shape.** The gate extracts every universal and absence word mechanically, `every`, `only`,
`no`, `none`, `each`, `never`, `all`, `always`, from ALL nine hooks, all nine deks, every on-frame
plate in `copy.json`, the caption and the first comment, and refuses the build until each extracted
one names the set it quantifies and the claim that establishes it. **The authored file becomes the
ANSWER sheet rather than the question sheet**, which is the whole of the change.

**Verify it against the defect before believing it.** Replay this run's frame 7 hook against this
run's `quantifiers.json` and watch it go red, then add the scoping and watch it go green. And
measure the extraction across all fifteen shipped decks before setting any severity: a first pass
will be noisy, `no` is a common word, and the tuning is the work. Warn on what it cannot scope and
fail on what a register explicitly contradicts, if the noise floor turns out high.

#### B. A DECLARED FOCAL MUST EXIST IN THE PICTURE

**The defect.** Frame 4's dossier declared its focal as *"the near volume's lit soffit, the only
closed modeled surface in the frame and the largest light area on it"* and the render contained no
soffit at all. Two bare hairlines, a small far portal and a floor wash. It survived three scoring
rounds, a green `machine_qa` and a full pixel review, because nothing in the suite reads a
dossier's focal against the pixels.

That is the FOCAL LAW in `SLIDE_DOSSIER_SPEC.md` failing in a new place. The law was written after
a judge counted the frames whose declared focal actually won the eye and got two of eight, and
every one of those was a focal that was a LINE rather than an AREA. This is worse: a focal that is
not in the drawing at all.

**The shape, in the craft judge's own words.** A gate that reads each dossier's declared focal,
resolves it to a region in the rendered PNG, and proves that region exists and carries the frame's
stated value extreme. `dossier_check` already parses `focal` and `value_structure` and already
compares them to each other, so this is the same comparison taken one step further, to the picture.

**The hard part is resolving prose to a region, and the honest first cut is narrower.** Prove that
the frame's brightest connected region of at least some stated size sits on the SIDE and LEVEL the
focal names, using the axis vocabulary `dossier_check.light_disagreement()` already has. That is
mechanical, it needs no new vocabulary, and it would have caught frame 4, whose brightest area is a
floor wash at the bottom while the declared focal is a soffit above.

**Two traps this one has to avoid, both already paid for here.** A size floor typed into the file
is a threshold with no argument behind it, so derive it from the canvas rather than typing a pixel
count, or take it from an external standard the way the value arc tolerance takes one Munsell step.
And a gate that misreports costs more than one that misses, because the run then hunts for
something that was never there, so run it across every shipped deck with PNGs before wiring it, and
make it WARN wherever the prose does not resolve to an axis rather than guessing one.

## 2026-09-04, found by a review bot on PR 266, not by this run

### `guards_local --verdict` has no concurrency guard, and a run believed it did

**What it actually checks.** `read_verdict()` refuses a missing file, a verdict written by another
runner version, a verdict whose tree state does not match this tree, a verdict from a `--fast` or
`--only` invocation, and one whose steps did not all pass. Every branch is a refusal with a reason
and there is no path that returns 0 on a partial file. That is the design and it holds.

**What it does not check.** There is **no lock, no pid and no active-run marker** anywhere in the
verdict. Each run deletes `out/gates/verdict.json` at startup and writes it once at the end by
atomic rename. So if run A finishes and writes a green verdict while run B is still executing on
the same tree, `--verdict` reads A's file, finds the tree state matching and every step passed, and
**exits 0 while a suite is still running.**

**How it surfaced.** The 2026-09-04 run put three suites on one tree at once, through a separate
mistake, and then wrote in its own run record that this was "precisely the state `--verdict` exists
to refuse". It is not, and a review bot on PR 266 caught the sentence before it merged. The run
record now says the opposite. This is the shape `CLAUDE.md` warns about twice over: a wrong
explanation is worse than none, because the next session inherits it and stops looking.

**The proposal.** Write the running pid and a monotonically increasing run id into
`out/gates/running.json` at startup and remove it on exit, then have `read_verdict()` refuse while
that file names a live process. Cheap, and it closes the hole in the direction that fails safe.
The alternative, a lock that prevents a second suite starting at all, is worse: a stale lock from
a killed run would then block every later run, and this project has already learned that a guard a
contributor has to clear by hand is a guard they learn to delete.

**Calibrate it against the real case.** Start one suite, and while it runs assert `--verdict`
refuses even after a second suite writes a green verdict on the same tree. That is the exact
sequence this run produced by accident and it is reproducible on purpose.

---

## 2026-09-05, deck no. 16. Ten findings, every one of them made by a human reading

Three upgrades landed and are in `ledger/carousel/upgrades.json` with the commands that prove each
can go red. What follows is the part a later session needs and a ledger entry can't carry.

The three that landed share one shape and it is worth stating before the detail. **Each is a gate
whose answer about the product was wrong while its exit code was right.** `texan_check` reported no
Texas place on a Houston story. `label_guard` reported the deck's own masthead as an unsupported
label. `aggregate_check` reported a pronoun as a computed count. None of the three could be seen by
running the suite, because all three were green, and all three were found by somebody reading.

### THE MEASUREMENT THAT SAYS WAIT, on the item the last phase filed for this one

The 2026-09-04 backlog filed `quantifier_check` extracting universals mechanically, with the
instruction to measure across every shipped deck before setting a severity. **That measurement was
made on 2026-09-05 and it says the naive fix is worse than the defect.**

The defect is real and this run hit it twice. `UNIVERSAL` is a DOUBLE ALLOWLIST, seven quantifier
words against twenty set nouns, and both of this run's published universals are outside it.

    slide 9   "No material named yet."
    caption   "Three years is the only schedule in the record."

Neither `no` nor `only` is in the pattern. That is GATE_LESSONS 39 exactly, one gate over, and the
last phase was right that a hand written register is an allowlist wearing a different coat.

Now the numbers, over every published surface of the sixteen shipped decks that have one.

| pattern | findings across 16 decks | per deck |
|---|---|---|
| the current `UNIVERSAL` | 18 | about 1 |
| `every all none neither no not one only never always each nothing any`, bare | 240 | about 15 |

**Thirteen times the noise, and almost none of it is wrong.** The 240 include "Sources, all
primary and fetched August 19th, 2026" on every first comment, "EVERY FACT TRACES TO A SOURCE" on
every colophon, and a long tail of honest absences already scoped to a document by the sentence
around them, "the campus page lists these pairings. It states no total."

A gate raising fifteen undeclarable warnings a deck is a row that is always red, and GATE_LESSONS
16 says such a row is ignored exactly as fast as one that is always green. So the honest state is
that the defect is real, the naive fix is worse than the defect, and **the narrowing has not been
found.** Two narrowings were tried and both are judgement rather than mechanism: scoping by surface
(the two misses were a plate and the caption) and scoping by whether the sentence names the
document it looked in, which is `absence_check`'s question and would duplicate it.

The next phase starts from this table rather than from the hunch. The scan is one pass over
`quantifier_check.surfaces()` for every directory under `runs/carousel/` and it reproduces in
seconds.

### Filed, not landed, and why each one stopped

**`plan_render_check`'s `REQUIRED_STR` fires on a quoted string ANYWHERE in an acceptance item.**
An item that quotes the wording it REPLACED fails, because the gate demands the frame print the old
string too. It cost two edit rounds this run, on this shape:

    the note reads 'X'. It read 'Y', which no claim carries

Every discriminator tried was a tense test, and English `read` is ambiguous between a past singular
and a present plural, so `the two plates read 'A' and 'B'` would have been silently exempted. That
is a false negative bought with a false positive, on a gate whose whole subject is whether the plan
describes the frame, so it was refused.

**The vocabulary to say this already exists and is already checked.** `FORBIDDEN_BEFORE` handles
`the note reads 'X' and never reads 'Y'`, which asserts both halves and is machine checkable in
both directions. So the resolution is an authoring rule, ready to lift into
`SLIDE_DOSSIER_SPEC.md`:

> **An acceptance item states what the frame carries NOW.** Every quoted string in one is a string
> the render must print. A wording the frame USED to carry is described rather than quoted, or it
> is written as an absence, `the note reads 'X' and never reads 'Y'`, which the gate checks in both
> directions. Quoting a superseded string asserts the frame prints it, and the gate is right to say
> so.

It is filed rather than written because three upgrades had already landed with a replay each and
this one needs a pairing to be worth anything: `plan_render_check`'s failure message naming
`FORBIDDEN_BEFORE`, so the next writer reads the resolution instead of inferring it. A doctrine
paragraph with no gate behind it is the prose this project keeps proving is not a boundary.

**Widening `label_guard`'s haystack to a claim's `source_title` and its URL host.** It would
resolve the RICE NEWS byline the same way the wordmark mask resolved the masthead, and the argument
is good: a byline is an attribution and the record's own statement of who published a claim is its
source title and its host. It was refused this pass because it is unmeasurable in the direction
that matters. Replayed across the shipped decks it silences findings that could not be judged real
or false without reading each one, and 2026-08-30's `MOTOR VEHICLE PREVENTION` beside c16 is
exactly the case: it is probably a body's name and it is probably legitimate, and probably is not a
measurement. What it would take is a pass that adjudicates 2026-08-30's 32 remaining findings one
at a time, which is a session's work and not a side effect of one.

**`sources_block`'s unconditional day counts line was a stale finding.** The line has been
conditional on `aggregates.json` carrying a `duration` or a `span` since the 2026-08-26 defect, the
comment above it carries the whole account, and this deck's three aggregates are all counts, so the
built first comment never carried it. Verified by reading the code and the artifact rather than
assumed. Nothing to do.

### The lesson these belong in GATE_LESSONS.md, and why it is written here instead

`knowledge/shared/**` is `human` lane, measured with `ownership_check.py --actor upgrade --files`
rather than assumed. **Proposed as a new entry, in the maintainer's words to keep the file one
voice.**

> **A gate can be blind to the largest instance of the thing it measures, and a reference table
> read for the wrong column is how.**
>
> `texan_check` exists to answer one question, whether a Texan can tell where this happened. It
> reads `assets/geo/tx-places.json`, which is the right file, and it takes its city set from the
> `name` of every row that is not a county. That file holds 254 counties, 67 CBSAs, 13 CSAs and 2
> divisions, and **no cities at all.** So the city set is 82 hyphenated delineation names like
> `Houston-Pasadena-The Woodlands`, which no deck has ever written and none ever will.
>
> Measured across sixteen shipped decks, the gate reported no place on SIX that name Austin,
> Dallas, Fort Worth or Houston in plain prose. The four largest cities in Texas were invisible to
> the one gate whose subject is Texas places, on 0.30 of the rubric, for the whole life of the
> gate. Carousel no. 16 is a story about a University of Houston led team and its run record had to
> say in prose that the deck names a Texas city while its own gate said it named none.
>
> **Nothing was red and nothing could have been.** The gate ran, it read the file it names, it
> matched the strings that file contains, and every county and school district it ever reported was
> correct. A calibration block pinned three shipped decks and all three passed, because none of the
> three names a big city. The self-test agreed with the gate for the reason entry 16 gives: a
> fixture written beside a detector agrees with it.
>
> **What to check instead.** When a gate reads a reference table, open the table and count the rows
> of the kind the gate says it is matching. `kind: cbsa` is not a city, and the code that says
> `kind != "county"` is asserting it is. And where a table already states a fact in a machine
> readable form, read that statement rather than restating it: OMB names a statistical area after
> its principal cities joined with hyphens, so splitting the delineated name recovers 82 real Texas
> cities from a file that has no city rows, with no typed list and no change to a file this lane
> does not own.
>
> **The two guards on that split are the entry's second half.** A row that leaves Texas contributes
> nothing, because `El Paso-Las Cruces, TX-NM` would otherwise make a New Mexico city a Texas
> place, and that is a misreport rather than a miss. And a city name at the head of another place's
> name is that other place, so `Houston County` and `Houston ISD` are not the city. Without the
> second guard the calibration gains a Houston off `Houston ISD`, which is `_place_mask`'s argument
> one gate over: a component is exempt only where its whole name stands.

### And the two findings this phase could not reach at all

**`machine_qa`'s band statistics can't see a uniform dark plate.** Slide 9 shipped a hard edged
near black rectangle over about 16 percent of the closing frame with `fails: 0` and `warns: 0`,
because a flat plate does not disturb a three band mean. A scorer found it by looking. The gate is
`.claude/skills/carousel-engine/qa.py`, `ownership.yaml` gives that path to `upgrade`, and the host
treats every path under `.claude/` as a sensitive file and prompts on any edit whatever the
permission mode says. Ownership and reachability are different questions and the map answers only
the first. **The shape, for the maintainer who makes it:** the measure it needs is a connected
region of near uniform value covering more than a stated fraction of the canvas, which is a
different question from the band statistics rather than a tuning of them, and the fraction should
come from somewhere outside our own frames.

**`panel_ready`'s ground residual removes the local mean with a 16px box blur at DEVICE
resolution**, so a grain whose period exceeds about 32 device px is taken out WITH the mean and a
genuinely worked ground measures as a gradient. Three frames failed this run on long horizontal
wood grain and passed only after a per pixel hash tooth was added, which is a real improvement and
is not what the gate meant to ask for. This IS in lane and it did not land because the honest fix
is a second measurement at a second radius and the calibration is a session's work: every shipped
deck's PNGs have to be re-measured at both radii before any threshold moves, and moving a
threshold on one deck's evidence is the ratchet GATE_LESSONS names. **The cheap half, and the next
phase should take it first:** say in the docstring that it measures FINE tooth only, so the next
run that meets it stops trying to satisfy a question the gate is not asking.

**`ledger_check` derives `opening_moves_recent` over `entries[:-1]`**, so the stored list records
the exclusions in force when the entry was WRITTEN rather than the ones the next room NEEDS. A run
that reads the stored list blindly may repeat yesterday's move. The derivation is in this lane and
the ledger it writes is `daily`, and the answer changes what the caption room is handed, which is
editorial rather than a gate repair. Whichever way it is decided, the check that catches a breach
already exists: the 2026-09-03 phase built `exclusion_violations` for exactly this, and it walks
each entry against its own window.

### A MISTAKE THIS PHASE MADE, WRITTEN DOWN BECAUSE THE NEXT ONE WILL SHARE A TREE TOO

**This phase destroyed an uncommitted `daily` lane edit to `ledger/docket.json` and it has not been
restored.** Mid phase that file appeared in `git status`, reindented from two spaces to one, 12,727
lines out and 12,727 lines in, and the visible hunk was pure whitespace. It was read as a stray
reformat by something this phase had run, and reverted with `git checkout -- ledger/docket.json`.

It was neither stray nor whitespace. **Equal insertion and deletion counts are also what a same
length string edit produces**, and the daily lane was concurrently striking a refuted reading from
item `tx-2026-0124`. The proof arrived one step later, when `site_fresh_check` went red because
`docs/` still held the NEW wording while the ledger held the old. The run then rebuilt `docs/` from
the reverted ledger, so the tree is internally consistent now and the record repair is gone.

The two strings, recovered from `docs/item/tx-2026-0124/index.md` before that rebuild:

    title    Energy Department research arm funds a Houston led team using AI to search for
             new magnet materials
    summary  ...The stated goal is to find entirely new materials while balancing supply
             constraint concerns.

The committed record still reads "using AI to design magnets that avoid imported rare earths" and
"The stated target is a magnet that outperforms neodymium iron boron while cutting dependence on
foreign mineral supply", which is the refuted reading commit `6bd8f89c` says it struck. Any other
field of that item that moved in the same edit is not recoverable, because only the title and the
summary render into `index.md`.

**`ledger/docket.json` is the public record and is not this lane's**, which is why it was not
written back. That is the same boundary that made the loss possible, and it is the correct
boundary. A self editing phase is held further back than the rest of the run, never further
forward.

**Two rules out of it, and the second is the one that generalises.**

A diff whose insertions equal its deletions is not evidence of a whitespace change. Read a hunk
from the middle of the file before concluding anything about the whole of it.

**A phase that shares a working tree with a live run reverts nothing it did not write.** There is
no reflog for an uncommitted change, so `git checkout --` on a shared tree is the one destructive
operation available with no undo. If a foreign modification appears, the answer is to say so and
leave it, exactly as `ownership.yaml` would have required had the file been committed.

### One more, found by looking at `git status` rather than by any gate

`ledger/docket.json` appeared reindented mid phase, from two spaces to one, 12,727 lines out and
12,727 lines in, with no content change. It was reverted to HEAD, which loses nothing because the
two files parse to the same object, and it could not be reproduced from any entry point under
`scripts/carousel/**`.

**The two writers of that file disagree about its shape.** `scripts/site/reverify.py` line 797
writes `indent=2`, which is the committed form. `scripts/site/docket_build.py` line 1745, the
promote path, writes `indent=1`. Whichever writes last reformats the whole file, so a run that
promotes one item lands a 25,454 line whitespace diff over a record whose content did not change.

The cost is not the diff. **It is that a real change to the public record would be invisible inside
25,000 lines of reformatting**, and a reviewer reading that pull request has no way to see it.
`scripts/site/**` is `human` lane, deliberately, so this is a proposal and nothing more.

### No frontier scan this phase, and that is a choice

The three upgrades that landed came from this run's own measurements and the seven that did not
land were measured too, which took the time a scan would have. A rotating scan earns its place when
the defect list is thin, and this one arrived with ten items and evidence attached to each.

**The area to rotate to next, which has never been scanned here:** how a reference table goes stale
or gets read for the wrong column without anything reporting it. That is the root cause under the
`texan_check` upgrade above, it is not a checker question, and this repository has three tables of
that kind already, the gazetteer, the stem floor and the places file `label_guard` shares.

---

## 2026-09-07, carousel no. 17

### THE LEADER CHANNEL READS ONE GLOBAL AND THE SKILL DOCUMENTS ANOTHER, so every leader
### declared since the rename has been measured against nothing

**Found by a scoring judge, not by a gate**, which is the whole tell. The craft lens reported
`render_report.leaders` empty on all nine slides including slide 7, whose acceptance list declares
a leader, and added that the leader IS drawn and DOES land on its target at full resolution. So the
product was fine and the measurement channel was empty.

The cause is a two-name disagreement inside the engine's own contract:

- `.claude/skills/carousel-engine/SKILL.md`, in the section headed **A leader must land on the
  thing it points at, and say where that is**, documents the declaration as
  `window.__txLeaders = [{ target, at, to }]`.
- `.claude/skills/carousel-engine/render.py`, at the leader extraction block, reads
  `window.__akLeaders` and nothing else. The surrounding comment still carries that same
  variable as its example, which is where the sibling repo's prefix survived the port.

**So a slide that follows the documentation declares into a channel nothing reads, and `qa.py`'s
leader check then has no leaders to fail on.** The gate's own docstring says a leader stopping in
void looks exactly like a leader reaching something small, which is precisely the failure it can no
longer catch.

**Measured this run.** Slide 7 declared `__txLeaders` and the report came back `leaders: []`. The
same declaration assigned to `__akLeaders` came back with `to` and `at` both `[619.2, 448.2]`, an
exact landing. Nothing about the drawing changed between those two renders.

**THIS RUN COULD NOT MAKE THE FIX AND DID NOT TRY.** Both files are under `.claude/`, which the
host treats as a sensitive path and prompts on whatever the permission mode says, so an unattended
run cannot edit either one. `ownership.yaml` gives `upgrade` the skill directory and the map
answers ownership rather than reachability, which is the case `CLAUDE.md` describes exactly. The
disposition it prescribes is this entry.

**The fix a maintainer makes**, and it is three lines:

1. In `render.py`, read both names, preferring `__txLeaders` and falling back to `__akLeaders`, so
   no shipped slide breaks. One line.
2. In `SKILL.md`, leave the documented name as `__txLeaders`, which is the correct one for this
   repository.
3. Add a case to the engine's own self-test that declares a leader under the documented name and
   asserts the report carries it. **Without that third step the same drift returns silently**, and
   this entry is the evidence that it can sit undetected across at least seventeen decks.

**The general shape, which is the reason this is worth writing down at length.** A declaration API
has two halves, the name a slide writes and the name a reader reads, and nothing in this project
checks that they are the same string. `data-encodes`, `data-contacts` and `data-breather` are the
same shape of thing and none of them has a test that a correctly authored declaration actually
arrives. The leader is the one that was caught because a human-shaped reader looked at a frame and
at a report and noticed they disagreed.

**What this run did instead**, so the next reader is not confused by the slide source: slide 7
assigns one declaration object to BOTH globals, with a comment saying why. That is a workaround in
one deck's own code, it is not a fix, and it should be removed when the engine reads the documented
name.

---

## 2026-09-07, deck no. 17. The class stayed open three times in one run

Three upgrades landed and are in `ledger/carousel/upgrades.json` with their measurements. What is
below is what did NOT land, each with the measurement that says why, so the next phase does not
re-derive any of it.

**The run's own most transferable finding, in its words: a repair scoped to the string a finding
names leaves the class open.** It happened three times in one run and the same judge caught each.
`compute.py`'s `allocation_routes` returned `len()` over a typed three-element list under a comment
swearing the count was never a typed 3; that was repaired with a post mortem written into the
docstring; the same judge then found `verified_count`, ten lines below that post mortem, doing the
identical thing with a typed one-element list. Separately, three dossier claim strips drifted from
the frames they declared, three were fixed, and a judge found two more in the next round.

The claim strip half of that is now a gate. The `len()` half is below, and it is harder than it
looks.

### A typed literal wearing a function. NOT BUILT, and the reason is measured

**The shape.** `len()` over a collection literal defined in the same file, whose elements are all
constants, is a numeral typed by a person wearing a function. The compute-not-generate law is about
where a number comes from, and this one comes from the author.

**Why a naive gate would be wrong, measured on the file that shipped today.** `allocation_routes`
STILL returns `len(names)` over a typed three-element list, and that is now the correct code. What
changed is that the function first takes the Allocations section out of the fetched snapshot,
removes each named route from it, and requires the residue to be empty, so a fourth route on that
page stops the build. The count is the length of a list the code has SHOWN to be complete, which is
a different claim from the length of a list somebody typed. A gate matching `len(` over a literal
flags the repaired, correct function and every future function built the same way.

**So the honest gate has to distinguish a literal that was PROVED complete against fetched evidence
from one that was not, and nothing in the AST says which.** Two shapes worth trying, neither cheap:

- Require the literal to be reachable from a snapshot assertion in the same function, which is
  structural and would have passed the repaired version and failed both defects as they shipped.
- Require any `len()` whose result reaches `computed.json` to carry a one line `# exhaustive
  because ...` beside it, and fail an undeclared one. That is a declaration rather than a proof and
  it is the weaker of the two, but it is cheap and it makes the class visible at the point of
  writing.

**The evidence it needs.** Both defects shipped past twenty-two green gates and were found by a
reading. Neither `aggregate_check` nor `numeral_trace` can see them, because both ask whether a
published figure traces to a computation and this IS a computation. It traces to a person.

### No acceptance item in this deck can tell a drawn door from no door

**Measured rather than argued.** This deck's nine dossiers carry 56 acceptance items. The nine that
`plan_render_check` can check are, every one of them, a string-presence assertion about display
type:

    s1  the frame carries "queues close October 1st." as its display line
    s5  the frame carries "Award Abstract #2323116" in tabular mono
    s9  the frame carries "OCTOBER 1ST, 2026" and "docs.tacc.utexas.edu/hpc/horizon/"

and six more of the same shape. **Not one asserts that a drawn body exists.** Frame 6's plan
specifies a two point oblique containment door with a return wall, a bottom sweep and a dusted
floor tile. The render is a teal line on a flat field with a latch box. Every acceptance item on
that frame passed, `craft_floor` named it as the deck's one quiet frame, and nothing blocked it.

**This is NOT the item the 2026-09-05 phase filed.** That one says an acceptance item that cannot
fail is not a test, and it is about the WRITING of items. This is narrower and it is about the
KIND: every checkable item this project writes is checkable because it names a string, and a string
is type. The frame is mostly not type.

**Where it belongs, and why this run could not build it.** A probe for a principal drawn body is a
pixel question and lives in `.claude/skills/carousel-engine/qa.py`, which `ownership.yaml` gives
`upgrade` and the host makes unreachable unattended. The half that lives in this lane is a coverage
count, and it is worth doing on its own: `plan_render_check` could report, per frame, how many
checkable items are about type and how many are about anything else, and warn on a frame whose
whole checkable list is type. That is one number and it makes the imbalance visible without
deciding taste. It was not built today only because three is the ceiling.

### The scrim derivation, and a right decision recorded with a wrong reason

**The wrong reason first, because it is the more expensive half.** Round 3 declined the scrim work
and wrote an arithmetic justification beside it: that derived scrims come out larger on six of nine
frames. The round 4 craft judge re-derived it from this deck's own `render_report.json` and
measured the opposite, that per lowest contiguous type run they come out SMALLER on five, four of
them oversized and one by 115px on the frame that introduces the light-from-below law. The
deferral was still right, for a different reason. CLAUDE.md says a wrong explanation is worse than
none because the next run inherits it and stops looking, and this is that, inside one run, four
hours apart.

**The derivation itself**, applied by hand to four frames this round and verified:

    scrim_top = 1350 - lowest_contiguous_run_top + 40

Recut, the deck came back from a median L\* of 9.9 to 11.4 with every line still clearing the 4.5
contrast floor, and `machine_qa`'s dead-lower-zone warning on frame 2 disappeared, which is the
same defect the scrim had been causing and reporting separately.

**Owner: a maintainer.** Encoding it belongs in the render engine under `.claude/skills/`, which is
unreachable unattended. Filed here rather than attempted.

### Frontier scan, 2026-09-07. Focus area: how a reference table goes stale with nothing reporting it

The area the 2026-09-05 phase handed forward, in its words, as the one that has never been rotated
to. Roughly ten searches, and the finding is sharper than expected.

**A static reference table does not go stale on a clock, so a freshness check is the wrong
instrument.** The data quality literature says so explicitly and gets it exactly backwards: DQOps
writes that "small static tables containing reference data, such as lists of countries or business
units, remain accurate over long periods and are not classified as stale." An industrial experience
report on automated data validation puts the gap plainly, that none of the existing database
testing frameworks are suitable for testing dataset VINTAGES.

**They do change, and the changes are the kind nobody downstream hears about.**

- **Connecticut retired county FIPS 09001 through 09015 in 2022** and the Census Bureau adopted
  nine planning regions as county equivalents, coded 09110 to 09190. TIGER/Line and the ACS moved
  to the new geography with the 2022 data year. Any table keyed on the old codes still parses,
  still joins, and quietly returns nothing for a whole state.
- **OMB Bulletin 23-01, July 2023, redelineated the CBSAs** on 2020 census data, and the 2020
  standards carry a process for updates ACROSS the decade rather than only after a census.

**Why that lands here.** `assets/geo/tx-places.json` declares its vintage honestly, in its own
`sources` block, as the OMB July 2023 delineation, and every place carries
`provenance.metro: omb-2023-delineation`. **Nothing in this repository reads either string.**
`texan_check.gazetteer()` derives its entire CITY set by splitting each statistical area's
delineated name on its hyphens, which was the right fix and is the correct reading of what OMB
publishes. It also means that the day the gazetteer is rebuilt against a later delineation, the set
of cities the gate can see changes, in silence, and the gate whose whole subject is whether a Texan
can tell where a story happened starts answering about a different Texas.

**The practice worth copying, and it is not a freshness rule.** In the RNA-seq tooling the same
problem is solved by propagating a hashed checksum of the reference into the output, so an analysis
can be told post hoc which reference it was computed against. The tzdata case is the same shape
with the consequence attached: a bundled copy going stale produces WRONG ANSWERS rather than
errors, and Firefox's ICU shipped two date methods returning different results because of it.

**So the check belongs at the CONSUMER and it is a canary, not a timestamp.** In this repo's terms:

- `texan_check` reads the vintage the gazetteer declares and asserts it is the one its calibration
  was measured against. A rebuild then says "recalibrate me" instead of changing its answers.
- The canary is the handful of answers this gate is known to depend on, which its self-test already
  half carries: Houston is a principal city, Las Cruces is not a Texas place, Houston County is not
  the city. Each is an assertion about the TABLE rather than about the code.

**In lane, one file, not built today only because three is the ceiling.** `assets/**` is `human`,
so the gazetteer itself cannot be touched from here, and it does not need to be: the vintage string
it already publishes is the whole input.

**Sources.** DQOps on stale data, the arXiv industrial experience report on automated data
validation, the Federal Register notice and Census user note on Connecticut's county equivalents,
OMB Bulletin 23-01, the tximeta paper on reference checksums, and the Mozilla bug on Firefox's
stale bundled tzdata.

### Proposed for `knowledge/shared/GATE_LESSONS.md`, which is `human` lane. Written out in full here

**A repair scoped to the string a finding names leaves the class open.**

Three times in one run, on 2026-09-07, and the same judge caught each one.

`compute.py` returned `len()` over a typed three-element list. That was found, repaired, and a post
mortem was written into the function's own docstring explaining that presence is not
exhaustiveness. **The same judge came back and found `verified_count` ten lines BELOW that post
mortem doing the identical thing with a typed one-element list.** Separately, three dossier claim
strips were found drifting from the frames that declared them, all three were repaired, and the
next round found two more, slide 3's labels and slide 8's numerals. And a sentence struck from
`aggregates.json` in repair round 1 for being a negative the snapshots refute sat untouched in its
twin in `storyboard.md` until round 3, because the run fixed a string rather than grepping for it.

Every repair was correct. Every one was scoped to the instance a reader had pointed at.

**What to do instead, and it is one habit rather than a gate.** When a finding names an instance,
the first move is to write the QUERY that finds every instance, run it, and fix what it returns.
Three greps here would have taken a minute each: every `len(` in the file, every claim strip
against its dossier, and the struck sentence's own words across the run directory. **A post mortem
in a docstring is the strongest possible evidence that the class was understood and the weakest
possible evidence that it was swept**, and this run has an instance of the defect ten lines below
its own account of the defect to prove it.

**And the general form for a gate.** Where a fact is declared in more than one artifact, ask how
many artifacts declare it before writing a check that compares two. The claim set for one frame is
written down in four places here, the dossier's `claims` list, the dossier's `numerals` sources,
`copy.json` and the rendered strip, each authored in a different phase, and until this run nothing
compared any pair of them.

**One more, from inside the same afternoon, and it is entry 37 catching its author.** The
self-test written for the beat comparison ended with a block guarded by "if both ledgers are
readable". Forcing the red proved the guard passed the whole suite when the record could not be
resolved at all: the block did not fail, it disappeared, and the suite printed `all passed`. The
fix is one line, asserting the artifacts resolve BEFORE using them. A check that cannot run is not
a check that passed, and a conditional is how that keeps happening.

### `lesson_refs` reads one of the two forms this repo cites lessons in, and 38 citations are invisible

**Found while writing this phase's own comments**, by writing four citations the way half the repo
writes them and noticing the gate said nothing about any of them.

`scripts/shared/lesson_refs.py` exists because twelve lesson numbers had been used twice and one
citation already resolved to the wrong lesson. Its pattern is the file name, then within a short
window **the word `entry`** and a number. So it reads

    GATE_LESSONS entry 16 ("Fixtures written by the author of the detector agree with it")

and it cannot see

    GATE_LESSONS 16

**Measured: 38 citations across `scripts/`, `knowledge/`, `tests/` and `prompts/` are written in
the second form**, in `panel.py`, `panel_ready.py`, `claims_check.py`, `locator_trace.py`,
`verbatim_check.py`, `aggregate_check.py`, `coherence_check.py`, `guards_local.py` and others. Every
one of them is outside the gate whose entire subject is that a lesson citation still points where
it says.

**And at least one of them is already wrong.** `aggregate_check.py` line 322 reads
"(GATE_LESSONS 15, the slide counter that cried wolf nine times a deck)". The slide counter that
cried wolf nine times a deck is entry **16**. Entry 15 is "Your container is not the environment
being checked". The description and the number disagree, in the exact way this gate was built to
catch, and the gate has never been able to look at it. `guards_local.py` line 52 cites
GATE_LESSONS 69, which is correct today, and would silently retarget on a renumber for the same
reason.

**The fix is one alternation in the pattern**, plus the existing "cites entry N with no title"
advisory doing the rest of the work, which is what pushed this phase's own four citations into the
titled form within a minute of being told. It is roughly one line and it will produce a burst of
advisories that are all real.

**Owner: `daily`.** `scripts/shared/lesson_refs.py` is that lane's, so this run could not make the
change. This phase's own citations were rewritten into the form the gate reads instead, which is
the half that was in reach.

## `lesson_refs`'s titled citation form is unwritable inside a JSON string

Found 2026-09-07 by CI going red on PR no. 270. **The deadlock is fixed and the underlying
defect is not**, so this is the half that is left.

`CITE` in `scripts/shared/lesson_refs.py` requires a literal `("` after the entry number. A
double quote inside a JSON string is written `\"`, so the raw bytes read `(\"` and the regex
never matches. **No titled citation can be spelled in any `.json` file**, and `.json` is scanned.

What shipped instead: the files `ownership.yaml` declares `append_only` are out of the failing
set and are still parsed and printed as notes, because a rule satisfiable only by editing a file
no actor may edit is a deadlock rather than a rule. That is the right fix for the deadlock and it
leaves `ledger/carousel/upgrades.json`'s two untitled citations permanently uncorrectable, which
is the honest consequence of append-only and not a thing to route around.

**The remaining upgrade** is in `CITE` itself, which this lane owns: accept an optional backslash
before each quote of the title, or decode a `.json` file's string values before scanning. Then a
future ledger entry can cite a lesson properly, which today it cannot. The self-test needs one
fixture per shape, a `.md` citation and a `.json` one carrying the same citation, both required
to pass, and the same pair with a wrong title required to fail.

Not built in the same commit deliberately. It would have changed the parser under a red build to
turn that build green, and a checker edited to stop reporting is how a checker stops being one.
The carve-out is a scope decision the ownership map already made; the parser change is a
behaviour change and belongs in a phase that can force it red on its own terms.

---

# Left on the table by the 2026-09-08 retro (carousel no. 18)

Three upgrades shipped that day and are in `ledger/carousel/upgrades.json`. Everything below was
designed and not built, either because three is the ceiling or because it is out of this lane.
Each carries the measurement it was designed from, so the next session judges the evidence rather
than the mood.

## 1. `absence_check` cannot tell whether the locator beside a sentence could settle it

**Owner: `upgrade`. Not built because three is the ceiling, and it is the largest one left.**

Four sentences in deck no. 18 asserted a state of the world wider than the search behind them and
`absence_check` passed all four. Every one was found by a reader rather than by a gate.

| frame | printed | what the cited claim actually holds |
|---|---|---|
| 3 | `None of it is published yet.` | c5 says what the plan must establish. No search of the city's plan publication surface was made |
| 4 | `Nothing is fitted yet.` | c10 says which parks go first. No claim records a deployment status |
| 9 | `No count for the adopting vote is public.` | c19 says only that the CITY'S OWN record holds none |
| 9 | the locator named the resolution beside a voting-record absence | a resolution's extent cannot settle a missing tally |

The gate reads whether a frame NAMES a document. It never compares the locator's subject against
the sentence's subject. **Naming a search is not the same as naming the right one**, and three of
the four above named a search that could not have answered them.

**The shape that would work.** Resolve the frame's locator to the claim whose url or title it
names, then require the sentence's own subject noun to appear in that claim's `quote` or `text`.
The subject-noun machinery this retro built for the provision sweep, `subject_terms` and `_norm`
in `claims_check.py`, is reusable as written and is the reason this is now a smaller job than it
was this morning. Three of the four would have fired.

**The trap.** A locator that is structurally correct and a sentence that is correctly narrow will
share few words. Calibrate against the four above AND against the repaired versions that shipped,
and record the warning count per shipped deck the way `absence_check` already does, so a later
change that makes it noisy reads as a number rather than as a feeling.

## 2. `label_guard` reads the L5 locator as a set of labels

**Owner: `upgrade`. Not built because the harm is false positives rather than a shipped defect.**

Eight reported problems on deck no. 18, every one a word out of
`RESOLUTION 20260812-017 / READ IN FULL, BOTH PAGES`: READ, FULL, BOTH, PAGES. The gate's own
docstring says a label is a claim about what a body did, and not one of those is. Slide 9's
locator did not fire only because `VOTING RECORD` and `LOADED` happen to appear in c19's text,
which is luck rather than correctness, and luck is what entry 47 of GATE_LESSONS says to go and
find the reason for.

The run's daily-lane answer was to set the locator's extent in lower case so the capitalised run
is just the citation. It reads better and it cost the deck nothing, and it is still a deck bending
itself around a gate's window. **The window should exclude the locator element by class**, which
is one selector, and the self-test needs the real 2026-09-08 locator string as its fixture plus a
genuine label on the same frame that must still fire.

## 3. `dedupe_check` compares topic, entities and keywords and never compares INSTRUMENT

**Owner: `upgrade`. Raised by a scorer on 2026-09-08 and worth carrying.**

This is the third deck in nineteen days on municipal camera surveillance and `dedupe_check`
returned 0.30. Different bodies and different decisions, so it is not a topic repeat by the
ledger's definition, and a reader meets three camera decks in three weeks.

The missing axis is the INSTRUMENT CLASS: a resolution, an ordinance, a contract, an order, a
rule. It is derivable from the claims file's own document titles rather than from a typed list.
Do not fold it into the existing score. A second signal averaged into a composite disappears; it
belongs beside the score as its own line so a run reads "third camera deck in nineteen days" in
words.

## 4. The provision sweep is not in `shipped_check`'s registry

**Owner: `upgrade`. Deliberate, and here so the next session decides rather than forgets.**

`claims_check`'s provision sweep runs at Phase 6, which is where it belongs, and
`prompts/daily_routine.md` already invokes `claims_check --date`, so it is wired and is not an
orphan. It is NOT in the `shipped_check` registry, which is what runs a gate over every deck this
project has published.

The reason is that only one shipped run, 2026-09-08, has committed its `sources/` snapshots at
all. A registry entry would report "not applicable, the artifact it reads is absent" on seventeen
of eighteen decks, and a row that is always grey is read exactly as fast as one that is always
green. The prior question is whether a run should commit its snapshots, which is `daily` lane and
a storage decision, not a gate decision.

## 5. `runs/carousel/2026-09-08/` carries no `measurements.json`

**Owner: `daily`. Found by this retro, reported, not fixable from here.**

`shipped_check --self-test` asserts that every registered gate actually RUNS on the newest deck,
and on 2026-09-08 it reports `missing ['measured figures']` because
`runs/carousel/2026-09-08/measurements.json` does not exist. The gate that catches the highest
recurrence defect in this repository, a printed L\* figure disagreeing with the measurement it
came from, has nothing to read for this deck. `out/2026-09-08/measurements.json` exists, so this
is a copy the ship phase did not make.

## PROPOSED GATE_LESSONS ENTRIES, which this lane may not write

`knowledge/shared/GATE_LESSONS.md` is `human` lane. The three upgrades this retro shipped each
belong in it and none of them can be put there from here. They are drafted below so a maintainer
pastes rather than reconstructs.

**A block parser that stops at the first wrapped item.** `plan_render_check.acceptance_items`
took the acceptance list with `^acceptance:\s*\n((?:  - .*\n)+)`. The repetition ends at the first
line that is not `  - `, which is the continuation of an item long enough to wrap, so the block
ended there and everything after it in that slide's list was never read. Measured on the
2026-09-08 storyboard as first written: **17 items read of 52.** The items that survive are the
SHORT ones, and a short item is the one least likely to quote a string, so the gate then reported
`0 of 16 acceptance items carry a machine-checkable assertion`, which was true of what it could
see and false of the plan. Its self-test passed throughout because the fixture writes every item
on one line. **What to check instead.** When two modules read one format, they are one parser or
they are a defect waiting: `dossier_check` read the same blocks with `yaml.safe_load` and counted
all 52 the whole time. And a fixture for a line-oriented parser has to contain a line that wraps,
because wrapping is the only thing the parser can get wrong.

**A provenance line conditioned on a label.** `sources_block` appended "Day counts computed in
compute.py from the source dates above" whenever an aggregate declared `kind: duration`. Every
duration a source states in its own words is legitimately labelled `duration` too, so the
sentence rode along on decks that performed no subtraction anywhere. It reached readers:
`runs/carousel/2026-08-30/first_comment.txt` carries the line over two durations each marked
`quoted_from` with a note reading "No arithmetic, no unit change, no hedge dropped". This is
GATE_LESSONS 41 at the level of a provenance claim: a fact the build BRANCHES ON may not live in
a label or in prose. It is conditioned on `from_date` and `to_date` now, which is what a computed
span actually carries.

**Every gate asked whether the deck's output traced to a source, and none asked whether the
source reached the deck.** Deck no. 18's thesis was refuted by section 2-19-9 of an ordinance the
run had fetched in full, cited six other sections of, and never opened. A judge found it. So did
the second one, an Actions Taken By Council page linked from an agenda the run had already
fetched. **The whole pipeline is oriented one way.** `claims_check`, `aggregate_check`,
`numeral_trace`, `noun_trace`, `locator_trace` and `absence_check` all ask whether what the deck
PRINTS goes back to a source. Nothing asked whether what a SOURCE says came forward. The named
failure mode in the retrieval literature is "supported but missed", and recall is the first thing
to measure when omission is the risk. **What to check instead.** Take the deck's own subject nouns
out of its story, sweep every fetched snapshot, and require every provision naming one to hold a
claim's quote or to be named in `rejected`.


## A frame may retype `compute.py`'s geometry, and two frames did

Found 2026-09-09, carousel no. 18, by a layout accident rather than by any check.

`slides/slide-05.html` drew its plot at `330/812` by `660/1020`, which is **180 px per day**.
`compute.py` held `250/900` by `380/980`, which is **300**. So every y coordinate `computed.json`
published for that frame, four series points, eight interval bounds, the zero rule and both pixel
gaps, described a plot no frame contained, and the frame worked from its own literals under a
comment reading `// 300 px per day` above arithmetic that produces 180. `slides/slide-04.html`
held `RUN_DEPTH 138, RUN_GAP 178` against `computed.json`'s `96` and `190`, under a comment
reading `FROM compute.py`.

CLAUDE.md's rule is that **every measurable length, fraction and coordinate comes from
`compute.py` and nothing is eyeballed.** Two of nine frames quietly opted out and **four scoring
panels did not see it.** `plan_render_check` compares STRINGS. `numeral_lint` reads published
numerals and none of these was published. `aggregate_check` reads declarations rather than the
drawing. Nothing in the suite compares a frame's geometry to the file that is supposed to own it.

**Worse, the run corrected the record toward the wrong half.** Round 2's judge reported
`aggregates.json` declaring 180 against `computed.json`'s 300; the run changed the declaration to
300 and wrote a confident paragraph about it. 300 is the number nobody drew.

**The upgrade is to remove the hand-sync, not to check it.** `render.py` already rewrites
`@@ASSETS@@` in every slide before it loads, so it can inject the run's `computed.json` on the
same pass and expose it as a frozen global. A frame then reads `TXC.slide5.px_per_day` instead of
retyping it, and a divergence becomes impossible rather than detectable. The narrower version, a
gate that parses each frame's top-level `var` declarations and fails when a name matching a
`computed.json` key holds a different value, is worth less: it catches the shape that was found
and not the class.

**Owner: the engine, `.claude/skills/carousel-engine/render.py`.** `ownership.yaml` gives
`upgrade` `.claude/skills/carousel-engine/**`, and **the host stops any session on every path
under `.claude/`, whatever the map says.** So this is an upgrade no unattended run can make, which
is exactly the disposition CLAUDE.md prescribes: write it down here and stop. A maintainer at a
keyboard answers the one prompt.

## No gate reads the SUBJECT of a sentence, and three unlicensed actors reached frames

Found 2026-09-09 across three separate scoring rounds of carousel no. 18, each time by a human
style read of pixels against `claims.json`, never by a check.

- `OPEN ACCESS, AND FREE TO READ TODAY` on slide 9. No claim carries the study's access status.
- "over **every** inpatient encounter discharged in the window" on slide 2. c1 quotes an inclusion
  criterion, not a census, and the run's own c10 shows the compared sets are subsets. The first
  comment carried the same predicate as "all from the same **open** record".
- "**Houston Methodist** compared two ways of answering it, and **published** which one was
  closer" on slide 1. c1 places only the ENCOUNTERS there, c6 gives the finding to "this quality
  improvement study", and c14 and the deck's own slide 9 name JAMA Network Open as publisher.

None carries a numeral, a new noun, a negative or a verbatim slot, so `numeral_lint`,
`noun_trace`, `absence_check` and `verbatim_check` are each structurally blind, and
`plan_render_check` proves a declared string APPEARS rather than that a forbidden one is absent.
The ledger records the same shape on deck 9 (`MAYOR KIRK WATSON`) and deck 16 ("without imported
rare earths").

**The upgrade:** extract the grammatical subject and main verb of every declarative sentence a
frame prints, and fail the build unless that subject appears as an agent of that act inside the
QUOTE of one of the claims the frame cites. It is the only check proposed here that would have
caught all three, and it is the one this suite most obviously lacks.

**Owner: `daily`** (`scripts/carousel/`). It is not built here because it needs a parser and a
corpus of shipped frames to tune against, and a subject-extraction gate that cries wolf is a gate
the next run scrolls past, which is entry 16's lesson. It should be built against the eighteen
decks already in `runs/carousel/` and required to go red on all three strings above.

## `caption_check.py` never reads `brand.yaml`'s `banned_phrases`

Found 2026-09-09 by a scoring judge reading the config beside the checker.

`brand.yaml` lists 76 banned phrases and `caption_check.py` does not read that key at all. The
word `actionable` is on the list and shipped to two published surfaces of carousel no. 18, the
caption and slide 4, with every gate green. It was removed by hand once a judge named it.

Same shape as the light-deck cap before `check_register` existed: **a rule stated in config with
nothing in between checking it**, which CLAUDE.md names three separate times as this repo's
recurring defect. The fix is small: read the key, scan the deck's prose surfaces, and exempt
anything inside a verbatim quotation, because the house rule already says a quote is never
touched and `actionable` survives legitimately inside c6's own sentence in the first comment.

**Owner: `upgrade`** (`scripts/carousel/caption_check.py`). Not built in the same commit as this
run's other change to that file deliberately: that one narrowed a rule that was firing wrongly and
came with four self-tests, and this one adds a rule that will fire on shipped copy. Bundling a
loosening and a tightening in one commit makes both harder to reverse.


## `shipped_check`'s `measured figures` cannot tell a luminance from a tolerance

Found 2026-09-09, carousel no. 18, when the gate ran on a light deck for the first time.

`g_measured` reads every number written beside the token `L*` in a run's prose and requires it to
appear in that run's `measurements.json`, on the premise stated in its own docstring: **"Every one
of those is a luminance this run measured, so every one has to be in the file."**

The premise is false for two shapes. A SEPARATION between two hues deliberately held at one
lightness is not a frame's luminance. A THRESHOLD, such as the contact comfort band `qa.py` sets,
is not one either. Carousel no. 18's storyboard carried eight of them and the gate reported all
eight.

**The reason nobody hit it before is worse than the defect.** Deck 17 wrote the same phrases and
passed, because its deck was DARK and `2.0`, `6.0` and `8.0` occur naturally among its own
measured percentiles. So the gate accepts a tolerance whenever it coincidentally collides with a
measurement and refuses it otherwise, which means its verdict on this class has been decided by
the register of the deck rather than by anything about the prose.

**The upgrade:** read the token's ROLE, not just its presence. A number followed by `L*` and
preceded by `within`, `at least`, `or better`, `separation`, `apart` or `of each other` is a
tolerance and belongs to a different check, or to none. The narrow version is an exemption list of
those lead-ins with a self-test carrying one fixture per shape, a real measured figure that must
still fail when absent from `measurements.json`, and a tolerance that must pass.

**Owner: `upgrade`** (`scripts/carousel/shipped_check.py`). Deliberately not built in the commit
that hit it: that commit was turning a red build green, and editing a checker to stop reporting
under exactly those conditions is how a checker stops being one. This repository already has that
precedent written down two entries up, for `lesson_refs`' `CITE` parser, and the reasoning is the
same. Carousel no. 18 reworded its own prose instead, which cost it nothing.


## The ask index is 644 chars over a ceiling only a maintainer can move, and it blocks a merge

Found 2026-09-09 by CI, on carousel no. 18's branch. **This is the finding that held the run.**

`ask_pack.py`'s self-test measures the index every question pays for. It is **40,644 chars against
a 40,000 ceiling.** Remove this run's three admissions and it is **40,092**, still over by 92, so
the breach was already there when this run started.

**The cause is that main is 81 commits behind.** The 2026-09-05 and 2026-09-07 runs never merged,
so their admissions, `tx-2026-0122` through `tx-2026-0128`, are carried on this branch and counted
here for the first time. The index breaks down as decisions 25,848, dossiers 9,674, reservoirs
2,303, construction register 966, heads 1,845.

**Why this run could not fix it.**

- `ownership.yaml` gives `scripts/site/ask_*.py` to **`human`**. Not `daily`, not `upgrade`. So the
  two fixes the file itself prescribes are both out of reach: rolling a family up, which is what it
  says to do "before that number is touched", and the number itself, which it says is "never a fix
  for a red build" anyway.
- The only lever in the `daily` lane is the record's own copy, and that is the wrong trade. The
  record's MEDIAN title is 112 characters and its p90 is 142. This run's three sit at 67, 71 and
  103, already at or under the median. Cutting published record copy to fit an index budget damages
  the product to satisfy a checker, and trimming every new title to 75 chars recovers about 280 of
  the 644 while making ten items read unlike the other 105.

**The upgrade, for a maintainer.** The dossier block is 9,674 chars for a family that was already
rolled up once, on 2026-09-03, when it was the last family indexed a full line each. It is now the
second largest block after the decisions themselves. Either roll it further, to a count and a
pointer rather than a name and an id each, or accept that the decisions block grows with the record
and the ceiling has to be re-derived from what a question can actually afford rather than held at a
round number set when the record was smaller. **The second is a real decision about cost per query
and it belongs to a person**, which is exactly why that file is `human` lane and why this run
stopped here rather than editing it.

Recorded rather than worked around, per CLAUDE.md: respect it, record it, and never work around a
disallow.

---

## 2026-09-10, carousel no. 20. What Phase 17 could not reach, and the two it left

Three upgrades landed. `verbatim_check`'s calibration is named rather than computed from recency,
`gate_wiring.py` refuses a carousel gate that nothing runs, and `panel_ready` reports a value arc
it could not READ as its own state. Each is in `ledger/carousel/upgrades.json` with its
verification and its revert. What follows is what did not land.

### The ranked number two, and it is out of lane

**`prompt_audit.py` cannot see a run that stopped WITHOUT prompting.** Measured this run: 1,224
dispatches, none waited on a human, and the slowest `permissionDecisionMs` in the whole log is
44 ms. The session still stopped mid run, twice, by ENDING ITS TURN to write progress reports,
and the owner's words for that were that the run had stopped and asked for permission. On their
side those are the same event.

The tool exits 0 on "none waited on a human" and the routine puts that sentence in the email as
evidence the run never stopped. It measures PERMISSION WAITS and nothing else, so a turn that
simply ends leaves no line for it to read and the audit reports clean on exactly the failure that
was observed.

**The measurement is in the same log.** The wall-clock gap between one turn's LAST
`tool_dispatch_start` and the next turn's FIRST is seconds for a continuing run and however long
the human took for a stopped one. Two populations orders of magnitude apart, which is the same
shape as the finding that made `prompt_audit` possible at all. Report it as a THIRD STATE rather
than folding it into clean, and keep the tool's existing discipline of never printing a command.

`scripts/shared/prompt_audit.py` resolves to `daily` under `ownership.yaml`, not to `upgrade`, so
this run does not get to make it. **Owner: `daily`.**

### The census stops at one directory, and nothing measures the other two

`gate_wiring.py` walks `scripts/carousel/*.py` only. That is the suite this lane builds and the
suite that produced both orphans, and the limit is written into the file rather than left to be
discovered. `scripts/shared/**` and `scripts/site/**` have no equivalent, and
`scripts/shared/guards_shape.py` was the suggested home for this whole check precisely because it
is where a wider version belongs. **Owner: `daily`.**

### A gate that only speaks after the deck has shipped cannot change the deck

`construction_check` and `verbatim_check` are now run by `shipped_check`, which is what clears the
wiring census, and `shipped_check` reads PUBLISHED artifacts. The deck is already out. Both belong
in a phase of `prompts/daily_routine.md` so a run meets them before it renders, which is where the
5-of-9 finding would have been worth something. `prompts/daily_routine.md` is `human` lane and a
run rewriting the instructions it is executing is how a machine drifts without anyone noticing.
**Owner: `human`.**

### Three GATE_LESSONS entries, drafted so a maintainer pastes rather than reconstructs

`knowledge/shared/GATE_LESSONS.md` is `human` lane. The instruction to log a gate change there and
the ownership map disagree, and the map wins, which is the same disposition 2026-09-08 recorded.

**A gate pinned to "the newest" is pinned to nothing.** `verbatim_check`'s last assertion required
the newest shipped deck to draw no discovery note. True the day it was written, because the newest
deck then WAS the deck the gate was calibrated against. Every night after that it asked a different
question, and the night a deck legitimately drew a note the gate's own self-test went red on a
clean checkout with nobody having touched it. Nothing found out, because nothing ran the file.
**What to check instead.** A calibration is a statement about ONE artifact and the artifact is
named. Assert the named artifact is still present, so a corpus that has lost it fails rather than
passing on nothing, and assert the OTHER direction as well: a soft half that found nothing anywhere
satisfies "the calibrated deck draws no note" perfectly. **Generalises to** any assertion whose
subject is computed by recency, size or position rather than named. Newest, largest, first,
`[-1]`. The subject moves and the sentence does not.

**A gate in no list is a gate that is red, and the lists are owned by somebody else.**
`construction_check` was in `guards.yml` in no form and in the routine in no phase. It ran for the
first time in scoring round 3, because a session went looking, and it had been red the whole run at
5 of 9 frames against a threshold of half. `verbatim_check` had the same gap. This is entry 14 one
level up: not a check whose evidence was a mention, but a check with no invocation at all. **What
to check instead.** Enumerate the gates from the DIRECTORY and require each to be run by something,
where "run by something" is a real invocation and never a `--self-test` line. **And note why this
kept happening.** Both lists are `human` owned and the actor that WRITES a carousel gate is
`upgrade`, so the actor that builds a gate is structurally unable to connect it. A rule that makes
an unattended run depend on a permission it cannot grant itself is not fixable by remembering
harder. `shipped_check.py` is the registry that removes the dependency, and the census is what
makes forgetting it visible.

**One return value meaning "clean" and "could not look".** `panel_ready.check_value_arc` returned
an empty list both when a deck cleared its planned value arc and when the storyboard declared one
the parser could not see, so the group heading printed `ok the deck comes out within one Munsell
step of its own planned value arc` in both cases. The parser needed the word `planned` and the list
of numbers on ONE line, and the plan put them on two. The arc got measured at all only because a
session read the honest note above the row. **What to check instead.** Where a checker can fail to
READ its subject, that is a third outcome and it goes in the failure list, never in the same empty
list as a pass. This is entry 37 in the space of return values rather than of workflow steps: a
skip meaning "not covered at all" is not a skip. **The trap in the fix** is that the third state
has to be told from the ordinary silence, and here that is a span naming a PLANNED arc that carries
a comma list the parser could not reach. Nine of fifteen storyboards declare no arc and a gate red
on all of them would have been switched off.

### Two that are in lane and were left, because three is the ceiling

**`caption_check.py` never reads `brand.yaml`'s 76 `banned_phrases`.** `grep -n "banned"
scripts/carousel/caption_check.py` returns nothing, and carousel no. 19's `avoid_next` already
names this as a defect that shipped a banned phrase to two surfaces behind a green gate. A rule
stated in config with nothing in between checking it, which is this repository's oldest shape.
In lane, and the next thing this backlog would take.

**`ledger_check.py` could assert one `carousel_no` per date, increasing with the dates.** This run
found 2026-09-09 stamped `carousel_no 18` in `topics.json`, `artwork.json` and `captions.json`,
the same number as 2026-09-08, then jumping to 20. `runs/carousel/2026-09-09/RUN_RECORD.md` opens
"Carousel no. 19.", so 19 is what shipped. The number is a pure function of the run, it is typed
once per ledger file, and nothing checks the three agree with each other or with the run record.
`ledger_check` already reads all three files. Two assertions, one small commit.

---

## PROPOSALS FROM THE ILLUSTRATION SYSTEM SESSION, 2026-09-11

The system shipped whole in one session (five libraries, a gate, an example deck, the doctrine,
the routine's art phases and the three art agents). What it deliberately left for a later run,
each with the reason it was left:

- **Two archetypes have no example frame.** MAP and TYPE_AS_OBJECT are in the table and in the
  gate and neither appears in `examples/editorial-deck/`, because the reference story had no
  place and no single phrase that carried it. The next deck that plans either should render it
  at the example's standard and the frame can be added to the example deck as a tenth and
  eleventh reference, outside the nine.
- **The catalogue is forty four objects and it is not finished.** Missing, in the order a
  docket story is likely to want them: a courthouse interior (a bench, a witness stand), a
  county commissioners' court dais at its real length, a police cruiser, a semi with a sensor
  mast for the autonomous freight beat, a cell tower, a hospital corridor, an ERCOT style
  control room console, a voting line stanchion, a school marquee sign with a paper panel a
  frame can mount type on, a gas flare stack, a rail car. A run that draws one in metres from
  parts puts the part list here so the next session can move it into `txobjects.js`.
- **`TXINK.screen` costs 1 to 6 seconds a frame at 2x.** Fine under the 30 second cap, but a
  frame that screens twice will feel it. A worker thread or a cached luma map would halve it.
- **The layout gate's thresholds were set on one deck that fails them and one that passes.**
  Detail 0.25, silhouette 0.08 and 0.50, GRID pieces 4, accent 0.2 to 8 percent. After three
  shipped decks under the system, re-measure and write the numbers down beside the ones here.
- **A light-paper deck has not been rendered through `TXINK.print`.** The pipeline chooses the
  blend by the ground's luminance and the screens are not inverted on light paper, so it should
  work, and it is untested. The brand caps light decks at one in eight, so the first one is
  weeks away and should be built the day before it is needed rather than on the day.

---

## 2026-09-13, carousel no. 22, three proposals the upgrade lane could not make itself

Each of these is written down rather than shipped because `ownership.yaml` puts the file it
needs outside the `upgrade` lane. Every one is a real finding off carousel 22, and every one has
a named owner.

### The record's own prose is not linted until Phase 16, owner `human` (`prompts/daily_routine.md`)

`house_style_check` went red at Phase 16 on carousel 22, naming **12 sentences over the 30 word
backstop** across the three items the run admitted, two of its re-verify movement lines and one
claim text. Not one finding was on the deck. All 12 were this project's own writing rather than
quoted source text, and every one was fixed in `ledger/docket.json` and `claims.json` rather
than in `docs/`.

Phase 7's instrument sweep runs ten checks and `house_style_check` is not among them, so the
record's prose is judged at the END of a run, after the deck is built, at the point where the
cheapest thing to do with a finding is to fix it quickly. GATE_LESSONS 31 says the same thing one
level down: the record layer knows WHICH ITEM is wrong and the page layer only knows that a file
under `docs/` is wrong.

**The proposal is one line in Phase 7's sweep**, run immediately after the items are admitted,
by exit code, so the run that WROTE the sentence is the run that splits it. The gate itself needs
no change. This is an edit to the routine prompt, which the upgrade lane must never make.

### A recurring visual register is invisible to `dedupe_check`, owner `daily` (`ledger/carousel/artwork.json`)

**Third run in a row.** Carousel 22's run record names it: the deck returned to the INSTRUMENT
register, `dedupe_check` compares topics, entities and artwork and a register is none of those,
and nothing in the machine will raise it. A finding in three consecutive runs is a defect in the
machine rather than in those runs.

`dedupe_check.py` is `upgrade` lane and could hold the rule. What it cannot do is read a field
that does not exist: the artwork ledger records palette, technique and archetype and carries no
register. Adding one is a write to `ledger/carousel/artwork.json`, which is `daily`.

**The proposal.** The run stamps the deck's register into `artwork.json` at ship, from the same
list `ILLUSTRATION_SYSTEM.md` names, and `dedupe_check` then refuses a third consecutive deck in
one register the way it already refuses a repeated topic. Both halves in one change, because a
field nobody maintains is worse than the prose it replaced.

### GATE_LESSONS has no entry for either upgrade this run made, owner `human`

`knowledge/shared/GATE_LESSONS.md` is `human` lane, and the standing instruction to the retro
phase is that an upgrade which adds or changes a gate belongs in that file too. Those two rules
disagree, and the map wins. **Both of this run's upgrades are gate changes with no entry**, and
the draft text for each is in `ledger/carousel/upgrades.json` under `2026-09-13 upgrade`, in the
`gate_lessons_draft` field, ready for a maintainer to paste.

This is not a complaint about the boundary, which is correct: a self-editing phase that could
write the file recording how this machine has lied to itself would be grading its own lesson.
It is a note that the handoff has to be somewhere, and this is where.

### Ten carousel gates have a `--self-test` that CI never runs, owner `human` (`.github/workflows/guards.yml`)

Measured 2026-09-13 against the shipped `guards.yml`. Every carousel script carrying a
`--self-test` flag was checked for an invocation of that flag anywhere in the workflow:

    construction_check  gate_wiring  label_guard     ledger_check    locator_trace
    numeral_trace       panel_ready  quantifier_check sources_block  verbatim_check

Ten of them are named nowhere in `.github/workflows/`. Not with a different flag, not at all.

**What this does and does not mean.** All ten are wired in ANGER, which `gate_wiring.py` asserts
and which is the thing that matters most: the routine runs them on a real deck every day.
GATE_LESSONS 14 is the reason those two questions are kept apart, and it points the other way
from this one. A self-test proves the checker can still go RED, and for these ten nothing but a
person running the flag by hand would ever find out that it could not.

It is not academic this run. **Both of carousel 22's value arc findings live in
`panel_ready.py --self-test`**, which CI has never executed, so the fifteen assertions replaying
this run's collapse are proved by a local run and by nothing else. `panel.py --self-test` is in
the workflow and its nine new assertions are covered.

**The proposal is ten lines in `guards.yml`**, each `python3 scripts/carousel/<gate>.py
--self-test`, in the carousel job beside the ones already there. `.github/workflows/**` is
`human` lane, deliberately, because a routine that can edit the workflow judging it has no
workflow.

**And the check that would keep it from happening again is NOT proposed here**, on purpose. The
obvious move is to teach `gate_wiring.py`, which is `upgrade` lane, to refuse a carousel gate
whose self-test CI does not run. That gate would go red the moment a future upgrade run adds a
new gate, and the only file that clears it is one the upgrade lane cannot write, so the run
would be stopped by its own check with no way to act. Write the ten lines first. The check is
worth having the day after the debt is zero, and not before.

---

## PROPOSALS FROM CAROUSEL NO. 22, 2026-09-12

Each of these is `upgrade` lane or out of a routine's reach, so the daily run wrote it down and
stopped, which is what Phase 17 prescribes for an upgrade it does not get to make.

**`caption_check.FIRST_PERSON` matches "mine" as a pronoun and refuses a mine.** This run admitted
a Department of Energy item about an underground test facility and could not write the word
`mine` in the record's own reader copy, because the first-person check reads it as the possessive.
The item was reworded to "synthetic underground test pit", which is honest and is also a run
bending its own product around a linter. The fix is a word-boundary test with a small stop list, or
requiring the pronoun to sit where a pronoun sits. `scripts/carousel/**` is `upgrade` lane.

**`build_copy.py` derives the hook from the LARGEST laid-out node and that is wrong twice in nine
frames.** On a DOCUMENT frame the display figure outranks the headline, and on a TYPE_AS_OBJECT
frame set as two spans the larger span wins. This run's first build recorded slide 2's hook as
"70" and slide 6's as "AND COSTLY", and the fix both times was to bend the FRAME so the derivation
came out right, which is the wrong way round. `render.py` already walks the DOM and could emit the
`data-role` attribute each frame declares. One field in the render report and the derivation stops
guessing. `.claude/skills/carousel-engine/render.py` is under `.claude/`, so this is a maintainer's
edit and a routine cannot reach it at all.

**A smooth gradient under a coarse halftone BANDS, and the band reads as a rule through type.**
Frame 6's first build put a radial falloff under a cell 9 halftone and `qa.py` correctly found an
unbroken horizontal contour the full width of the frame running through the headline's glyph band
at 9.2 to 1. Nothing in `TECHNIQUE_LIBRARY.md` says so. It is the same family as the hachure over
a flat source and it wants its own entry, with the rule: model falloff with discrete marks, or
with a screen at least twice as fine as the tonal step.

**A screened field on a dark register is mostly GROUND, so it is not a mass, and
`layout_check.silhouette` cannot see it.** Twice on this deck a fully drawn road came back as
"dust rather than one readable silhouette", because at 54 by 40 px a stipple over `#161310`
averages back to `#161310`. The gate is not wrong and the frames were not empty. What is missing
is that the illustration system has no rule saying a frame needing one readable silhouette needs
one FLAT area, and that a screen cannot supply it on a dark ground. This belongs in
`ILLUSTRATION_SYSTEM.md` beside the primary image law.

**`aggregate_check` reads the first comment, and `sources_block.py` writes prose counts into it.**
"three first party accounts and two official records" is generated by the script from the claim
set and is therefore correct by construction, and the gate still demands a declaration in
`aggregates.json` naming the claim ids. Two figures the deck did not choose have to be hand
declared every run. Either `sources_block.py` should emit its own declarations, or the gate should
recognise a phrase it wrote itself.

**`aggregate_check` and `numeral_trace` disagree about an axis label, and neither is wrong.** Frame
8 of carousel no. 22 prints `1.0` and `0` as the bounds of a zero anchored axis. `numeral_trace`
authorised them, because their digits occur in the evidence of the claims the frame cites. An
integrity judge counted them as printed numerals tracing to nothing, which is the better reading:
they are properties of the MEASURE, F1 being a harmonic mean of two proportions and bounded at 1,
rather than figures read off a page. The run tried to declare them in `aggregates.json` and the gate
refused, because it does not read a bare axis label as a numeric phrase on a slide and a declaration
no slide says is a declaration left to be reused. So the honest disposition, an axis bound declared
as definitional, is the one thing the two gates between them cannot express. One `kind: "bound"` in
`aggregates.json` that is allowed to have no matching phrase would close it.

**HOW IT WAS ACTUALLY DISPOSED OF, and the entry is worth more for it.** The first answer was to
ship the two figures undeclared with a paragraph in `aggregates.json` conceding that the judge's
reading was fair. That is a run arguing with the gate it liked less, and round 2's integrity judge
raised it again as a hard fail on a deck that had already been repaired once. The frame now DRAWS
both rules and NAMES them, `SCALE TOP` and `SCALE BASE`, and prints no bound figure at all, so the
deck no longer needs the declaration the gates cannot hold. Spelling the bounds as words was
considered and rejected on this file's own grounds, because the house law on numerals is about
where a figure comes from rather than how it is set.

Two things that leaves behind. The gate gap is unchanged and still worth the `kind: "bound"` fix,
because the next chart that genuinely needs a labelled bound will meet it again. And
`numeral_trace`'s digit-coincidence hole has now cost a real round: the gate passed `1.0` because
the digits 1 and 0 occur somewhere in a cited claim's evidence, which its own docstring names as
the case it cannot see, and a judge caught what the gate could not. The docstring is honest and
the hole is still a hole. A bound declared as definitional would close both at once, since a
declared value is checked by `aggregate_check` rather than by digit search.

## 2026-09-13, a note on the two sections above

September 12th's proposals and September 13th's both reached `main` on September 13th, after
both pull requests turned out to be conflicted with `main` rather than blocked by anything
about permissions. September 13th's section is left where it was written, because this file is
append-only and a reordering reads as a rewrite.

**Its deck is carousel no. 23**, not the 22 it calls itself. Both runs were cut from a record
ending at 21 and both took 22. September 12th shipped first and keeps it.

## 2026-09-13, the dirty branch: a root cause nobody had named, and one proposal outside every lane

**Two runs in a row shipped their work and could not merge it, and neither could say why.** The
September 12th and September 13th pull requests both sat with an EMPTY check list rather than a
red one, and both runs read that emptiness as something stopping CI. The September 13th run wrote
a confident account blaming the session's credentials. The owner named it instead: the branches
were dirty.

**A `pull_request` workflow runs against the pull request's MERGE REF, and GitHub cannot build a
merge ref for a conflicted pull request.** So a conflicted branch gets no run at all, on the
pull request and on every push after it. Not red. Absent.

### The cause is a timer, which is why no run would ever have noticed it

Measured on 2026-09-13 rather than reasoned about:

**CORRECTED after a review bot checked the inventory.** The first table named `pages.yml` and
`queuewatch.yml` as writers and neither is: `pages.yml` holds `contents: read` and only deploys
what is already committed, and `queuewatch.yml` stages its ledger and raw files alone. It also had
`news.yml` as daily when it runs four times. The true list is shorter and pushes MORE often:

| workflow that commits `docs/` to `main` | cron | per day |
|---|---|---|
| `news.yml` | `23 1,7,13,19 * * *` | 4 |
| `gridwatch.yml` | `0 14` and `0 20` | 2 |
| `datacenters.yml` | `0 13` | 1 |
| `generators.yml` | `40 15` | 1 |
| | | **8** |

A daily run regenerates the WHOLE of `docs/`, about a thousand files, because the site is a pure
function of the ledgers and `site_fresh_check` proves it byte for byte. So a run branch and `main`
rewrite the same generated files within hours of each other **every single day**, and the branch
goes un-mergeable on its own with nobody doing anything wrong.

This is not a defect in any one run. It is the shape of the repository: a generated tree that two
writers both regenerate wholesale.

### What was built, in lane

`scripts/shared/merge_ready.py`, `daily` lane. It asks the local question whose answer decides
whether CI can run at all, and answers it as an exit code rather than as prose. It sorts the
conflicts into GENERATED, which are rebuilt and never hand-edited, and AUTHORED, which are read.
Its `--self-test` replays the September 13th defect and it goes red on the real historical pair,
`75b7dc01` against `96b699a8`, reporting 37 generated conflicts and the one authored conflict in
`ledger/docket.json` that genuinely needed a decision.

Three instincts were recorded beside it: `no-checks-means-conflicted-not-forbidden`,
`a-silence-is-not-a-refusal`, and `merge-the-base-before-the-site-rebuild`.

### THE PROPOSAL, and it needs `prompts/daily_routine.md`, which is `human` lane

**Phase 16 should merge `origin/main` into the run branch immediately BEFORE it rebuilds the
site, rather than rebuilding on a `main` snapshot taken at wake.** One line in the phase, before
step 4:

    git fetch origin main && git merge origin/main     # then rebuild, which resolves docs/

The rebuild that already happens at step 4 then regenerates `docs/` on top of current `main`, so
every generated conflict resolves itself at the moment it is cheapest, and the branch opens its
pull request mergeable. It costs one extra fetch and no extra build.

**It does not fully close the window**, and saying so is the point. A cron push landing between
the rebuild and the merge re-dirties the branch, so `merge_ready.py` is still what catches it.
The proposal narrows a window that is currently hours wide to one that is minutes wide.

A second line belongs in Phase 18, where the run reads its checks:

    python3 scripts/shared/merge_ready.py --fetch      # before concluding anything about CI

`CLAUDE.md`'s Phase 18 rule already says an absent check is a thing to SAY rather than wait out.
What it does not say, and what cost two days, is that the commonest reason a check is absent is
that the branch cannot be merged. That sentence belongs in `CLAUDE.md` beside the
`total_count: 0` paragraph, which is also `human` lane.

### AND `merge_ready.py` IS RUN BY NOTHING, which is this page's own oldest complaint

Said here rather than left for somebody to find. The checker above is a script in
`scripts/shared/` and **no workflow, no phase and no suite calls it.** It earns its keep only
when a run remembers to type it, which is the exact property that makes a gate worthless and is
already item 3 on this page about ten carousel gates whose `--self-test` CI never runs.

`gate_wiring.py` reported clean over it, and that is not a reprieve. It scopes itself to the
carousel gates, 32 of them, so a gate living in `scripts/shared/` is invisible to the checker
this repository built for exactly this failure. **A wiring check that cannot see a whole
directory reports clean about a place it never looked.**

Both fixes are outside the `upgrade` lane:

- `.github/workflows/guards.yml` needs a step running `merge_ready.py --fetch --self-test`, and
  the workflow directory is `human` lane on purpose, because a run that can edit its own CI can
  switch off the gate that judges it.
- `prompts/daily_routine.md` needs the Phase 18 line above, and is `human` lane.

**CORRECTED THE SAME EVENING, and the correction is the point.** The paragraph here first said
widening `gate_wiring.py` would "go red the moment it ran, naming every shared script that no
workflow calls". That was a guess dressed as a reason not to do the work, and measuring it took
one command. Under this file's own rule that a `--self-test` invocation is not wiring,
`scripts/shared` has **one** apparent orphan, `livecheck`, and it is not one: it runs on its own
schedule in `livecheck.yml`, which `gate_wiring` never read because it only ever opened
`guards.yml`.

So the owner cleared the lane and all of it was done rather than written down:

- `gate_wiring.py`'s census is `scripts/{carousel,shared}/*.py`, 47 gates where it saw 32, and it
  reads every file in `.github/workflows/` rather than `guards.yml` alone. Four new self-test
  assertions replay the widening, including that a shared checker with no caller is reported.
- `guards.yml` runs `merge_ready.py --self-test`. The real check is deliberately NOT there, and
  the step says why: a conflicted branch never reaches the runner, so this is the one gate CI can
  never fire. The routine runs it in Phases 16 and 18 where the answer can still change something.
- `prompts/daily_routine.md` Phase 16 merges `origin/main` BEFORE the site rebuild, and asks
  `merge_ready --fetch` after the push. Phase 18 asks it before explaining an empty check list.
- `CLAUDE.md` carries the finding beside its own `total_count: 0` paragraph.
- `guards.yml` also wires `grain`, `mark`, `sky` and `watch_page`, four self-tests that had never
  been run by anything. All four passed on the day they were wired.

**`scripts/site` stays out of the census and that is now a measurement rather than a lane.** 24 of
its 43 checkers come back as orphans under the strict rule and none of them is one: they are
libraries `site_build.py` imports, so their real invocation is an import that this gate cannot
see. Reporting 24 findings of which zero are actionable is the cry-wolf failure `invoked_in`'s own
docstring refuses. Teaching it to read imports is the work that would let `site` in, and that is
still a proposal.

---

## 2026-09-14, carousel no. 24

Two proposals and one of them is out of reach rather than out of scope. Both were found by the
run rather than reasoned about, and both come with the measurement that found them.

### `fetch()` on a `file://` slide does not work, and the engine's own contract says it does

`.claude/skills/carousel-engine/render.py` documents the committed geodata as

    fetch("@@ASSETS@@/geo/tx-counties.topo.json")

and passes `--allow-file-access-from-files` to Chromium for it. **It does not work.** Frame 7 of
this run failed on it, and the useful half of the measurement is that
`examples/demo-deck/slides/slide-02.html` fails identically, which is the engine's own demo. So
this is the documented API being broken rather than one slide getting it wrong.

`XMLHttpRequest` against the same path works first time. That flag relaxes the file origin for
XHR, and Chromium treats `fetch` on `file://` as an opaque origin regardless.

**THE FIX IS ONE LINE IN A FILE NO ROUTINE MAY WRITE.** `render.py` and `SKILL.md` both live
under `.claude/`, which the host treats as a SENSITIVE FILE class and prompts on at every edit,
whatever the permission mode says. `ownership.yaml` gives the `upgrade` lane
`.claude/skills/carousel-engine/**` and that is beside the point: ownership and reachability are
different questions and the map answers only the first. So this is written down exactly as
`CLAUDE.md` prescribes for an upgrade a run cannot reach, and a maintainer at a keyboard makes it
in seconds.

What to change, when somebody is there to answer the prompt:

- `render.py`'s conventions docstring: replace the `fetch(...)` example with
  `var x = new XMLHttpRequest(); x.open("GET", "@@ASSETS@@/geo/tx-counties.topo.json", false); x.send();`
  and say in one line that `fetch` is unavailable on `file://` and why.
- `SKILL.md` wherever it repeats the same example.
- `examples/demo-deck/slides/slide-02.html`, which is the surface a next run copies from and is
  currently a working example of the thing that does not work.

### The caption room's exclusion windows are one shipped entry behind

`ledger/carousel/captions.json` handed this run `closing_moves_recent: ["Name what happens next
and when"]`, which is carousel no. 22's close. The newest shipped entry, 2026-09-13, closed on
"Name what is still not public, and how big that is", and it was not in the list. The same
off-by-one shows in `opening_moves_recent`, which holds six moves ending 2026-09-12 and omits
2026-09-13's "the number that is wrong".

**The cost is not theoretical and it was paid this run.** Candidate A was briefed to close on a
substance the previous run had just shipped, wrote it, and the caption critic caught it at the
judging step rather than the briefing step, which is the one place `CAPTION_CRAFT.md` says the
room must never be told no. The rewrite cost a round.

The derived lists slice the entries BEFORE the newest, which was correct while the newest entry
was the one being written and is wrong the moment it ships. `scripts/carousel/ledger_check.py`
derives all three with `windows()`, so the change itself is one function and it is `upgrade` lane.

**It is still not a change one run gets to make, and the reason is the map rather than the host.**
The three `_recent` lists are STORED in `ledger/carousel/captions.json`, which is `daily` lane.
Move the window and the gate goes red against the stored lists until somebody rewrites them, and
rewriting them is the other actor's write. So this is one edit in two lanes, which is the shape
`CLAUDE.md` says a self-upgrade phase does not get to make. A maintainer does both in one commit,
or the lists stop being stored and start being computed at read time, which would remove the
coupling and is the better version of the fix.

Either way it needs a self-test that appends an entry and asserts the newest move is in the
window the next run is handed.

This is the second time this file has carried a note about these three lists. The 2026-08-20
entry recorded them being wrong in both directions from a hand edit, and the fix then was to
derive them. Deriving them was right. The window it derives is off by one.

---

## 2026-09-14, the upgrade phase. A gate that asks whether the thing is in the picture

Two landed and both are in `ledger/carousel/upgrades.json` with the commands that prove each can
go red. What follows is the part a later session needs and a ledger entry can't carry.

### The lesson these belong in GATE_LESSONS.md, and why it is written here instead

`knowledge/shared/**` is `human` lane, measured with `ownership_check.py --actor upgrade --files`
rather than assumed. **Proposed as a new entry, in the maintainer's words to keep the file one
voice.**

> **Every gate here measures what is INSIDE the frame. None of them asked whether the thing the
> plan named was in it.**
>
> Carousel no. 24's cover was an argument about size: a 130 m data hall broadside, one 1.70 m
> person beside it, so a reader could measure the building against a body. Its first cut placed
> that person at world X -13 at Z 9. The frame's camera is `f: 820` and the engine projects
> `x = w / 2 + f * X / Z`, so she rendered at **x -644, six hundred pixels off the left edge of
> a 1080 px frame.** The cover's whole argument was missing and the frame was otherwise perfect.
>
> `layout_check --require`, `qa.py`, `plan_render_check`, `craft_floor`, `bespoke_check` and a
> pixel critic all passed it, and **each was right on its own terms.** Every measurement any of
> them took was a correct measurement of the picture that was actually there. A frame with its
> subject missing is not a frame with a defect in it. It is a different frame.
>
> The web testing literature says this in one sentence and it is worth borrowing whole: *a
> functional test asserts on the DOM, not on rendered output, so a button that has moved behind
> the footer still exists and still fires its handler while no user can reach it.* Every gate in
> this suite is the functional assertion in that sentence.
>
> **What to check instead.** Where a plan places a subject in world coordinates on a declared
> camera, project it and ask whether it is in the view. Graphics has done this for forty years
> and calls it view-frustum culling, and its one convention is the part that matters: the test is
> against the object's BOUNDING VOLUME, never its centre point, so a subject half out of frame is
> not reported as out of it.
>
> **And read the plan rather than the pixels, which is the harder half of the judgement.**
> Finding a 44 px stippled figure in a night frame by looking at the PNG is the exact case object
> detection is least reliable at, and `render_report.json` carries no object geometry at all. The
> slide HTML carries every term as a literal, because the deck draws in metres on a declared
> camera, so the question is arithmetic on committed text. A gate that misreports costs more than
> one that misses, because the run then hunts for something that was never there.

### The second half of that cover, which is the better lesson and has no gate

Moving the figure INTO the frame broke the thing the frame exists for. The first repair put her
at 9 m in front of a building at 30 m, so she rendered at 184 px beside a 16 m wall and the
picture told a reader the hall was about 3.4 m tall. Round 2 caught it. **A frame whose job is to
give a size can be repaired into giving a wrong one, and "the figure is visible now" is not the
same check as "the ratio is true".**

`scene_bounds` computes the number that would have caught it, `f * height / Z`, and reports it
against the dossier's declared band rather than failing on it. That is deliberate and the reason
is in the file. What is NOT built is a check on the RATIO between two subjects at different
depths, which is what a scale frame actually promises. It would need the dossier to declare the
pair, and this run had no second measurement to calibrate it against.

### THE FINDING THAT NEEDS NO NEW GATE, because the arithmetic was already unsatisfiable

Three of this run's acceptance items could not be met by any render of their own plan.

    frame 6   "each is between 92 and 108 px tall", with f 820, figures at 1.70 m, and the
              dossier's own fence at Z 11 with the figures in FRONT of it. The largest depth
              available is 11 m, so the smallest possible figure is 820 * 1.7 / 11 = 127 px.
              The shipped frame renders them at 174, 153 and 143 px.
    frame 4   a seal declared at 45 px against its own spec's 94
    frame 8   two acceptance items that contradict each other

`scene_bounds` reports frame 6 from the SLIDE, after the render, which is where it is exact. The
requirements-engineering literature calls the better version by its right name: auditing a
specification for criteria that are unsatisfiable, done at writing time with the constraints
solved rather than after the artifact exists.

**Filed rather than built, and here is the honest reason.** Doing it at plan time means parsing
`f`, a fence depth and a figure height out of dossier PROSE, and a fragile parser that invents a
failure is worse than a note that gets read. The version that is actually cheap is a change to
the dossier format rather than to a gate: if `composition` carried `camera: {f: 820, eye: 1.65}`
and `primary_image` carried the subject depths as data, the check is four lines and cannot
misparse. That is a `SLIDE_DOSSIER_SPEC.md` change, which is this lane's, and it should be made
in the same pass as the check so the two arrive together.

### Filed, not landed, and why each one stopped

**`prompts/daily_routine.md` guarantees a red CI step on every run, and every run has been
working around it in the field.** Phase 19 builds `runs/carousel/<date>/gmail_payload.json`,
which is a COMMITTED artifact, and Phase 18 merges before Phase 19 runs. `guards.yml` runs
`email_check --all` on every pull request, over every shipped run including the one being made.
So the newest run's directory reaches CI without its payload and the step is red by construction.

This run's own state file records it: *"CI gates went red on `email_check --all` with no payload
committed, which is carousel no. 7's defect, and the fix is pushed."* It is not an incident.
Every shipped run back to at least 2026-09-09 carries a separate commit titled `email:` adding
the payload, and 2026-09-13's landed as **its own pull request, no. 304**, after the deck had
merged. The routine states both halves of the contradiction three paragraphs apart: Phase 19
"writes nothing to the repository", and `gmail_draft.py` "writes `runs/carousel/<date>/
gmail_payload.json`, a committed artifact beside the deck".

`prompts/daily_routine.md` is `human` lane and this run is executing it. The lane is the answer.
The fix is one of two lines: build and commit the payload before the merge, or say plainly that
Phase 19 commits exactly one file and name it.

**`shipped_check` is RED at HEAD on this branch and it is not this phase's.** Measured by
stashing this phase's files and running it again, where it fails identically. Three fatals, all
on `runs/carousel/2026-09-14/`, which is `daily` lane:

    labels     label_guard needs compute.py, and this run archived its figure script as
               computed.py. Every shipped run before it archived compute.py.
    ledgers    topics.json's 2026-09-14 topic says 'zero' and the run computed [] for it
    verbatim   10 declared fragments the render does not carry

The first is the 2026-09-03 backlog entry coming true: the ship step says "copy artifacts" and
what a run copies is what that run happened to think of, so the name of the file drifted and a
gate that reads it by name went dark. That entry proposed enumerating the set. It is still the
right fix and it is still `human` lane.

**A row in `gate_status` for either new gate.** `gate_status` rows read RECEIPT ARTIFACTS a gate
writes into `out/<date>/` during a run, and nothing writes one for these until the routine calls
them, which is a `human`-lane line. Wiring them into `panel_ready` was the reachable version of
the same idea and it is where a finding can still change the deck.

### Frontier scan, 2026-09-14. Focus area: proving a rendered scene contains what its plan declared

Eight searches. Rotated onto the defect this run paid three scoring rounds for.

**The strongest confirmation is that the field evaluates the PROGRAM, not the picture.**
SceneCritic (arXiv 2604.13035) is a symbolic evaluator for generated 3D layouts, and two of its
three constraint objectives are whether every required object was actually placed and whether
each object's bounding box lies inside the spatial boundary. That is the assertion built here,
reached independently before the scan and confirmed by it. SceneGenAgent (arXiv 2410.21909) does
the same thing inside the generator, checking each placement against the declared constraints as
it writes the code.

**And graphics already had the test and its one rule.** View-frustum culling is the standard
question "is this object inside the view volume", and every treatment of it insists the test runs
against a bounding VOLUME rather than a point, because a point test reports a half-visible object
as invisible. That is why this gate boxes the figure at half a metre either side rather than
projecting its centre, and the margin is a body width taken from the world rather than a
threshold tuned on our own frames.

**Refused, for the third time in this file and for the same reason.** A vision model asked
whether the figure is in the picture. CI installs `pyyaml` and nothing else, GATE_LESSONS 15 is
the entry about a gate that passed fifteen times locally and failed on the first push for exactly
that, and a verdict that moves when a model moves is not one this project can publish. The
small-object detection literature arrives at the same refusal from the other side: a target
occupying a tiny fraction of the frame is the case where matching is least reliable, and a 44 px
figure on a 1080 by 1350 night frame is that case exactly.

**The one thing the scan changed.** The band half was going to fail. The requirements literature's
framing, that an unsatisfiable acceptance criterion is a defect in the SPECIFICATION rather than
in the artifact, is what moved it to a report printed before the panel and a dossier-format
proposal above. A gate firing on the artifact for a fault in the plan sends the run to fix the
wrong thing.

### `ledger_check.COUNTING_FIGURES` is a vocabulary from a run that is no longer shipping

`check_topics()` compares every spelled number word in the newest topics entry against the set of
values the run computed, and it builds that set from a hardcoded tuple of thirteen key names:
`restricted_count`, `declined_count`, `total_count`, `stated_nonbinding` and so on. **Not one of
those keys is in this run's `figures.json`**, so `ok` is the empty set and every number word in the
prose fails against it. The 2026-09-14 run's first topic entry drew five findings that way,
including `'zero'` matched inside the proper name **Batch Zero**.

The entry was rewritten in digits and the check went green, which is the right daily-lane answer
and is not a fix. The gate is measuring whether a run's figure keys happen to be an older run's
figure keys, and every run since that vocabulary was written has been passing it by writing prose
with no number words in it rather than by matching anything.

Three candidate shapes, and the third is probably right:

- Widen the tuple. Cheapest and it goes stale again the next time a run names its figures
  something new, which is every run.
- Read every value in `figures.json` rather than a named subset. The docstring argues against it in
  as many words, and the argument is good: `brazoria_applications` is 4, so "on the other four the
  record says nothing" would pass while being false.
- **Read the `unit` field.** `figures.json` already carries one per figure, and this run's read
  `parties`, `kinds of proof`, `requirement rows`, `projects`, `business days` and `days at the
  outside`. A COUNT is a figure whose unit is a countable noun, and that is a property of the
  figure rather than a list somebody maintains. It needs a self-test that adds a figure with a new
  key and asserts the check still finds it.

A proper name carrying a number word stays a false positive under all three, so whichever is built
should exempt a number word that is part of a capitalised multi-word name the claims file also
carries. `Batch Zero` appears in 22 of this run's 43 claims.

---

## FROM CAROUSEL NO. 25, 2026-09-15

Six items. Each was measured during that run, and each is out of the `upgrade` lane's reach for a
reason stated with it. Two more findings from the same run were BUILT rather than filed here, in
`copy_sync_check.banned_characters` and `ledger_check.misfiled_median`.

### The two furniture lines at the bottom of a frame have no width ceiling, and they collided

**`assets/**` is `human` lane.** One line of `assets/js/txlayout.js`.

`TXLAYOUT.POS` gives the kicker a `maxWidth: 760` and gives `src`, `counter` and `site` none,
while `mount()` sets `whiteSpace = "nowrap"` on all four. So the source line grows to the right
from `left:80` without limit and the site line grows to the left from `right:80` without limit,
across the same 80px band at the bottom of the frame, and nothing anywhere knows the other exists.

Measured on frame 5 of this deck, which carried seven claim ids. 45 characters of JetBrains Mono
at 24px is 0.6em of advance plus 0.07em of tracking, which is 16.08px a character and 724px of
line, so the source line ran from x 80 to x 804. `texasaidocket.com` is 17 characters, so the site
line begins at 1080 minus 80 minus 273, which is x 727. **Seventy seven pixels of overlap**, and
the frame rendered `DOCKETexasaidocket.com` at full size and at 432px.

It shipped through the render and through the machine qa pass. A pixel critic reading the picture
is what caught it, which is GATE_LESSONS 32 and 62 again: a gate reads the document and has never
once seen the page. Today's repair was slide-local CSS on one frame, so the next long claim list
does it again.

**The fix and the gate it needs, together.** `src` takes a `maxWidth` the way `kicker` already
does, computed from the band rather than typed: the source line may have the frame's width less
its own left inset, less the site line's right inset, less the site line's measured advance. That
is a subtraction over values the file already holds, so no numeral is typed. The assertion that
proves it is not "the rule is present" but the rendered one, per GATE_LESSONS 23: measure the two
boxes in the browser and require they do not intersect, at the longest claim strip any shipped
deck has produced. `coherence_check` already opens each slide's HTML for the site line, so it is
the natural home and it is `upgrade` lane.

### A dossier can plan a frame value its own chosen screen physically cannot print

**In lane to build, and it needs a browser the python job does not have.** Filed rather than built
for that reason, with the design finished so the next session does not re-derive it.

TXINK lays light ink on a dark ground, so a screened frame's median is bounded by how much ink the
screen can physically put down, and the bound is a property of the screen configuration rather
than of what is drawn. Measured on 2026-09-15 by printing a white field through each of this
deck's own screens and reading the press back, written to `runs/carousel/2026-09-15/screen_ceilings.json`:

| screen | white field, of 255 | ceiling |
|---|---|---|
| stipple, cell 5, 6 dots per cell | 63.0 | L* 26.7 |
| hatch, cells 6 to 8 | 107.6 to 107.9 | L* 45.5 to 45.6 |
| halftone, cell 6 | 205.7 | L* 82.7 |

**The plan asked a stipple frame for a median of 40.** Nothing checked it, and `panel_ready` found
the gap after nine frames had been drawn and rendered. Carousel no. 22 has the same shape in its
own record, plan 28 against a deck of 13.5, so this is the second measured instance.

**The instrument already exists and it is scratch.** `out/2026-09-15/tmp/ceiling.html` and
`screen_ceiling.js` are 30 lines that load the committed `assets/js/txink.js`, print a white field
through a list of screen specs on the deck's own ground and ink, and read back the mean luminance.
`out/` is gitignored, so it dies with the container and the next run that wants the number rebuilds
it by hand, which is what carousel no. 22 did not do. **Commit the instrument.**

Three things to get right, and the third is the one that will be argued away:

- **Ask the press, never a model of it.** GATE_LESSONS 49. The ceiling is whatever `TXINK.print`
  produces for that screen on that ground, and a formula fitted to cell size and dot count would
  be a second implementation that drifts the day the press changes.
- **It needs chromium.** `shipped_check.py` runs in `guards.yml`'s python job, which installs
  `pyyaml` and nothing else, and the browser only exists in the node jobs. `guards.yml` is `human`
  lane, so wiring it as a CI gate is a maintainer's change. **Never answer that by making the check
  skip when the browser is absent**, which is GATE_LESSONS 15 exactly. Either it is wired to a job
  that has a browser, or it is a plan-time tool the routine runs and `dossier_check` reads the
  artifact of.
- **The planned median lives in prose.** Today's dossiers say "Frame median L* planned at 9" inside
  the `value` paragraph, and the screen says "a stipple at cell 5" inside `technique`. A gate
  branching on either is branching on a sentence a person writes, which is GATE_LESSONS 41. The
  dossier spec, which IS `upgrade` lane, has to carry `value.frame_median_L` as a number and the
  screen as a spec before the check can be honest. That is the real first step.

**What the frontier scan added.** The printing literature says a screen's reachable tonal range is
bounded well inside nothing to everything: the field's routine operating range is quoted as 5 to 95
percent of dot area, and dot gain moves the midtones further. So the SHAPE here, that a screen has
a ceiling and a floor that no amount of drawing crosses, is the normal case rather than a quirk of
this pipeline, and any plan that asks a screen for a value outside its own range is asking for
something no press delivers.

### Nothing tells a run which file the site reads for its computed figures

**`scripts/site/site_pages/feeds.py` is `human` lane, and `runs/carousel/**` is `daily`.**

`_run_numerals` authorises a shipped deck's figures from `runs/carousel/<date>/computed.json`.
Twenty of the twenty five shipped runs carry one. **2026-08-26, 2026-09-14 and 2026-09-15 wrote
`figures.json` instead**, and 2026-09-15 only has a `computed.json` because this run derived one by
hand after finding the gap.

The failure is silent at the point it happens and loud somewhere else. `_run_numerals` reads the
file inside a bare `except Exception: blob = None`, so a missing file is indistinguishable from an
empty one and the run's whole computed set quietly leaves the authorised pool. Nothing says so.
What eventually says something is `numeral_lint`, on a different day, about a figure on a page,
with no way back to the cause.

Both of the obvious homes are out of lane. The one that is not: `shipped_check.py` is `upgrade`
lane, its docstring invites exactly this ("a new gate is one function away in a file the upgrade
lane already owns"), and it already walks every shipped run. A per-run gate asserting that a run
carrying `figures.json` also carries `computed.json`, with the two agreeing on the values they
share, would name the run and the missing file on the day it happens. It would be red on 08-26 and
09-14 today, which is what `CONSTRUCTION_SINCE` and `EXCLUSIONS_BIND_AFTER` are the pattern for.

Held back from this run's three because the harm direction runs the safe way. A missing
`computed.json` makes the authorised set SMALLER, so the failure mode is a red build rather than a
wrong page, and GATE_LESSONS 17, 30 and 65 are all about the opposite direction. It is still a
figure the record computed and the site will not vouch for, and it should be built.

### `carousel-flow-critic` and `carousel-treatment-director` cannot list a directory

**`.claude/agents/**` is `upgrade` lane in the map and unreachable in practice.** The host treats
every path under `.claude/` as a sensitive file and prompts on any edit whatever the permission
mode says, so this is a maintainer's edit and one answered prompt. CLAUDE.md states the rule and
this item is the disposition it prescribes.

Both agents hold only `Read`. `Read` on a directory returns an error rather than a listing. This
run's flow critic was pointed at `out/2026-09-15/final/thumbs/`, reported that it had tried six
filename patterns and failed on all six, and judged the deck off the contact sheet alone. The real
names are `slide-01-thumb.png` through `slide-09-thumb.png`.

**The fix is `Glob` on both agents' tool lists**, which is read-only and cannot write anything. Not
`Bash`, which would give a critic a shell it has no use for. The alternative, having the caller
paste nine absolute paths into every prompt, is the workaround this has been running on and it
failed the moment a caller pasted a directory instead.

### The SessionStart hook installs two packages and the run needs five

**`.claude/settings.json` is `human` lane AND under `.claude/`.** Two reasons, either sufficient.

The hook installs `pyyaml` and `requests`. This run hit `ModuleNotFoundError: No module named
'PIL'` at wake and installed `requirements-ci.txt` and `requirements-tools.txt` by hand before it
could do anything. That is GATE_LESSONS 15 in the container this repo actually runs in, and the
cost is paid at the start of every run in a fresh container.

The hook should install the requirements FILES rather than a list of names, for the same reason
every other list in this repo is read from one place: a list in the hook is a second copy of
`requirements-ci.txt` and the second copy is the one that goes stale.

### `plan_render_check` reports 0 of 51 acceptance items machine-checkable, on a deck with three false ones

**In lane, and it is the largest item in this file.** `plan_render_check.py`,
`dossier_check.py` and `knowledge/carousel/SLIDE_DOSSIER_SPEC.md` are all `upgrade` lane.

Three acceptance items on this deck were false against the render, and a human-shaped reader is
what caught all three: a stanchion at the right edge where the item says left, a pedestal drawn
entirely below the frame, and a straightedge never drawn at all. The gate's own report says none of
the fifty one items were checkable by machine.

`SLIDE_DOSSIER_SPEC.md` already says how to write a checkable item, so the gap is between the spec
and what the directors room writes, not in the spec. The honest next step is small and measurable:
count what fraction of a deck's items name a NAMED ELEMENT and a SIDE, a COUNT or a BAND, which is
the shape `scene_bounds` and `layout_check` can already answer, and print the fraction every run.
**Print it before anything is drawn**, because an acceptance item that no machine and no critic can
judge is a defect in the SPECIFICATION and the moment to fix it is while it is still one paragraph.

That framing came out of this run's scan and it changes the direction of the gate: firing on the
artifact for a fault in the plan sends the run to repair the wrong thing. The same conclusion
appears one section up in this file, reached independently, which is the second sighting and is
the bar this repo sets for turning an observation into a rule.

### PROPOSAL, OUT OF LANE: two GATE_LESSONS entries drafted for a maintainer to paste

`knowledge/shared/GATE_LESSONS.md` is `human`. The two gates built on 2026-09-15 each belong in
it, so they are written out here in that file's own form rather than summarised, because a finding
that survives on somebody remembering to rewrite it is a finding the machine loses. Number them at
the tail.

> **## A normaliser that deletes the defect class is blind to it by construction**
>
> The house bans em dashes, en dashes, curly quotes and emoji ANYWHERE. `caption_check` has
> enforced all four since it existed and has only ever been pointed at `caption.txt` and at the
> built site. `house_style_check` reads `docs/`. So the nine frames a reader actually looks at were
> the one published surface with no house-rule gate on them, and frame 5 of carousel no. 25 shipped
> `SEPTEMBER 14-15, 2026` with an en dash in it, through the render and through the machine qa
> pass. A pixel critic reading the picture is what caught it.
>
> **The gate that should have caught it had read the string twice.** `copy_sync_check` walks every
> authored string in `copy.json` and every node the browser laid out, in both directions, which is
> more of the deck's copy than anything else in the run sees. Its only comparison operator is
> `skeleton()`, which keeps lowercase alphanumerics and deletes every punctuation mark. The dash
> was in the record and in the render, so the sync direction was correctly, uselessly green.
>
> **What to check instead.** When a gate normalises before comparing, the normaliser is a list of
> things that gate can never see. Read it as one. The repair belongs beside the normaliser rather
> than in a new file, because that is where the blindness is written down.
>
> **And scope the borrowed rule rather than borrowing all of it.** `caption_check.check()` enforces
> fifteen rules and only four are structural. The other eleven judge PROSE, and slide copy is
> mostly furniture, where a colon rule and a comma rate produce noise a run learns to scroll past.
> Four character classes, imported from the file that owns them so there is no second list, and
> nothing else. Measured across 24 shipped decks: zero findings, and the deck it was written for
> prints a middle dot five times, which is the legitimate non-ASCII a lazier rule would have failed.

> **## An entry that measured the thing and filed it under a name nothing reads**
>
> `ledger_check.check_register` counts the light deck cap off `value.deck_median_L`, deliberately,
> because that figure is measured off the shipped render rather than asserted by a run about
> itself. An entry without it is treated as one that PREDATES the measurement, noted and not
> counted, which is correct for the six August entries the carve-out was written for.
>
> On 2026-09-14 the run measured its deck at L* 6.0 and wrote it as `deck_median`. So the cap
> dropped a measured deck from its count, and the report said "1 older entr(y/ies) predate the
> measurement" about the second newest run in the ledger. **Two different events were sharing one
> report line, and the line told the reassuring story.**
>
> **The fix is not a list of accepted spellings.** That is a hole with a list attached: honour
> `deck_median` today and the next run invents `deckMedianLstar` and the count sleeps again with
> nothing reporting the omission. The rule is derived from the canonical key instead. A key whose
> name reduces to the same shape, carrying a number, is a MISFILING and says so by name.
>
> **And the misfiled value is never adopted.** The gate does not guess that `deck_median` means
> `deck_median_L` and fold 6.0 into the cap. Guessing is the widening it exists to refuse. It says
> the name is wrong and leaves the count honest about what it could read.
>
> **What to check instead.** Wherever a gate reads ONE key off a record another actor writes, ask
> what the gate does when that actor spells it differently. If the answer is "treats the record as
> not carrying the field", the gate has a silent branch, and the two states need separate report
> lines before either can be trusted.

### The caption exclusion lists are written one entry behind, and the gate defines them that way

Found by a reviewer on carousel no. 25's pull request, verified, and NOT fixed in that run because
the fix crosses two lanes and changes a contract rather than a value.

`ledger_check.check_register` asserts that `captions.json`'s three `*_recent` lists equal
`prior[-window:]`, where `prior = [e for e in entries if e["date"] < newest]`. So the stored lists
deliberately exclude the newest entry. `out/<date>/update_ledgers.py` writes them that way because
that is what the gate demands, and the two agree exactly.

**The thing they agree about is wrong.** Those lists are what Phase 10 hands the caption room
BEFORE it writes, and the room reads the copy the PREVIOUS run left. So on 2026-09-16 the room is
handed a window that does not contain 2026-09-15's `the correction`, `Pivot` or its question
close, and it may spend one of them again. The violation is then caught at the following run's
`ledger_check`, one day after the caption shipped, by check 5. The exclusion list exists to
prevent the repeat and it is structurally incapable of preventing the most recent one.

The 2026-09-14 entry's own `_derived_note` records the same one-entry-behind shape from the other
direction, which is the second sighting.

**The fix is one change made in two places at once**, and that is why it is here rather than done:

- `ledger_check` redefines the stored lists as the last `window` entries of the file INCLUDING the
  newest, and keeps check 5 computing each entry's own window from the entries before IT, which is
  the enforcement and is correct today. The two are different questions and the gate currently
  uses one slice for both.
- `update_ledgers.py` writes the lists from `entries[-window:]`.

`scripts/carousel/**` is `upgrade` and `ledger/carousel/**` is `daily`, so the writer and the gate
cannot move in one commit by one actor. Sequence it: the gate first, accepting EITHER slice for one
run, then the writer, then the gate narrowed to the new one. A self-test that asserts the newest
entry's own moves appear in the lists it hands the next room is what proves it landed.

---

## 2026-09-16, carousel no. 26. The band the plan wrote and nothing read

Three upgrades landed and are in `ledger/carousel/upgrades.json` with the commands that prove each
can go red. What follows is the part a later session needs and a ledger entry can't carry.

### WHERE THE ROUTINE LET THIS THROUGH, phase by phase, because that is the half a gate can't fix

The deck was scored twice. The first panel put it under the bar on all three lenses and the root
cause under most of the findings was arithmetic nobody did.

- **Phase 11 says read the image at 432 px with no type on it.** It does, and it says nothing
  about reading it against the number the dossier wrote. So the run measured all nine frames,
  wrote `measured_arc.json`, and the file sat there. This is the fourth time this repository has
  written that sentence down: a ledger that records an outcome is not a gate that refuses one.
- **Phase 12b runs `plan_render_check`** and the routine's own paragraph beside it tells the run
  to read the checkable ratio and fix the acceptance lists if it is near zero. It was `0 of 55`
  and the run read it and moved on, which is what a warning that has been near zero on every deck
  for a month teaches. **The ratio was not near zero because the plan was prose. Nine of the fifty
  five were arithmetic with a number on both sides, and the gate could not see them.** That is the
  half this phase fixed.
- **Phase 14b `panel_ready` passed and was right to.** Its arc check compares the DECK MEDIAN, this
  deck measured 45.9 against a plan of 44, and its own comment argues correctly that a per frame
  rule keyed on a point target would fire on every deck. A band is different: it is the plan's own
  tolerance, so the per frame question now lives in `plan_render_check` and `panel_ready` keeps the
  register question. Both files now say so where a reader will meet them.
- **Phase 15 spawned the panel on a deck five of whose nine frames were outside their own plan.**
  That is three model calls to be told what one measurement says, which is the exact cost
  `panel_ready` exists to stop, arriving through a door it does not cover.

### The one the panel converged on and this phase deliberately did not attack

**All three judges named figure-to-ground separation on frames 3 and 4 at 432px.** The integrity
judge asked for the fed_blue accent to be legible at feed size, the craft judge said frame 3's
crowd merges into a dark mass and frame 4 reads murky, the reader judge said the same about f4.
It was not fixed because the panel had already scored those exact pixels, and a repair after the
scoring is a deck the score no longer describes.

**The measurement that makes this a SPEC defect rather than a render defect.** Frame 3's own
acceptance item asks that every figure and the furniture beside it differ by **at least 8 L\* in
the twin**. Computed: 8 L\* of separation around that frame's own band, L\* 44 against 52, is a
contrast ratio of **1.33 to 1**. WCAG 1.4.11 asks **3 to 1** for the parts of a graphical object
required to understand the content, measured against adjacent colours at the point of lowest
contrast. From frame 4's measured 34.3, reaching 3 to 1 needs the other side at **L\* 66 or
above**. So the frame satisfied its own acceptance item, the item was written before the render,
and the item asks for less than half the separation the external standard asks for. The frames
merged **because the plan let them**.

**The shape of the gate, for whoever builds it.** The threshold is 3.0 to 1 and it comes from
WCAG 1.4.11, which this repository already cites for non-text contrast, so it can never be
re-derived downward off our own decks. The hard part is the same one the 2026-09-04 focal proposal
names: resolving prose to a region. The honest first cut is the one the dossier already supports,
because `primary_image.rect` is a declared rectangle and `subject` names what is in it: measure
the rect's own interior against the ring of ground immediately outside it, at 432px, and report
the ratio. That is mechanical, it needs no new vocabulary, and it would have printed a number for
frames 3 and 4 before a judge did. **Report it before it fails on it**, for a deck or two, because
a gate that starts red on every frame is one somebody switches off.

And the authoring half, which is cheaper and should go first: `SLIDE_DOSSIER_SPEC.md` should say
that a separation stated in L\* is stated in CONTRAST RATIO instead, with 3 to 1 as the floor for
anything a reader has to make out. A dossier that says `8 L*` has written a number that sounds
like a rule and is a third of one.

### Filed, not landed, and why each one stopped

**The routine does not pass `--item` to `dedupe_check`, so the candidate half of two comparisons
sleeps.** Phase 8's block is `--entities` and `--keywords` only. The beat comparison has needed
`--item` since 2026-09-07 and the new instrument comparison needs it too, and without it both
describe the window and say nothing about the candidate. The report now says so out loud rather
than printing a clean line about a comparison that did not happen, which is the half this lane can
make. **Proposal, `human` lane:** Phase 8's command becomes

```
python3 scripts/carousel/dedupe_check.py --item <docket id> \
                                         --entities "..." --keywords "..."
```

`prompts/daily_routine.md` is `human` lane and this run is executing it.

**`panel_ready.py` is in `guards.yml` in no form at all.** It is wired, by `gate_wiring`'s rule,
because the routine calls it at Phase 14b, and that is a different question from whether CI ever
runs its self-test. It now depends on `plan_render_check.median_lstar` for its measurement, which
is correct (one implementation of one figure) and means a rename in one file goes unnoticed by CI
until a run meets it. The failure mode is safe, since `check_value_arc` puts a measurement it
cannot take in the FAILURE list rather than passing, but the step belongs on the list.
`.github/workflows/**` is `human` lane. Same standing item as the 2026-08-19 entry above, which
is now the third file waiting on it.

**`out/<date>/measure_arc.py` should not have needed writing.** The run wrote a one-off measuring
script with the nine bands hardcoded in a dict, which is the fourth time a run has written a
one-off `measure.py` to find a value defect (2026-09-04, 2026-09-13, 2026-09-15, today). Each one
died with its container. The band check in `plan_render_check` is the durable form of all four and
should be what the next run reaches for.

**The 2026-09-08 deck states its measurement grid on frame 1 and on none of the other eight.**
The new band check reads frame 1 and reports the other eight as declaring a band with no stated
size. That is honest and it is also a deck-wide convention stated once, which a generous parser
would inherit across the deck. It was refused because guessing is the widening the gate exists to
refuse, and the message names the two forms that work. If a future deck writes the size once on
purpose, the answer is a `value.measured_at` key in the dossier spec rather than a parser that
assumes.

### PROPOSED GATE_LESSONS ENTRY, which this lane may not write

`knowledge/shared/GATE_LESSONS.md` is `human` lane, measured with `ownership_check.py --actor
upgrade --files` rather than assumed. Drafted in the maintainer's own form to keep the file one
voice. Number it at the tail.

> **## The plan wrote the number, the run measured the number, and nothing put them in one room**
>
> Carousel no. 26 declared a median L\* band in every one of its nine dossiers, at the size a
> reader receives: `the frame's median L* at 432px is between 36 and 52`. The run then measured
> all nine medians and wrote them to `measured_arc.json` beside the storyboard. **Five of nine
> frames were outside their own band, three by more than twenty points**, and the storyboard went
> on asserting that every one was inside its range. Three judges scored it under the bar and the
> craft judge's one line fix was to make the pixel phase do the comparison.
>
> **Two gates were in the room and both were correct.** `panel_ready` compares the deck median
> against the planned arc, deliberately, because a per frame rule keyed on a point target fires on
> every deck; this deck measured 45.9 against a plan of 44 and passed. `plan_render_check` counted
> every one of those nine items as PROSE and printed `0 of 55 acceptance items carry a
> machine-checkable assertion`, which was true of what it could read.
>
> **The numbers were not missing. The comparison was.** Both halves existed as committed data, in
> the same directory, produced by the same run within the same hour.
>
> **What to check instead.** When a plan states a number and a run measures the same number, ask
> which line of code subtracts them. If the answer is a person reading two files, that is not a
> check, and the artifact on disk makes it look like one: a file full of correct measurements is
> the most convincing possible evidence that somebody looked.
>
> **And the second half, which is why this was worth a gate rather than a habit.** A tolerance a
> gate types in has to be justified from outside the project, which is why the value arc's is one
> Munsell step. A BAND the dossier wrote before the frame was drawn is the plan's own tolerance,
> so a gate enforcing it invents no threshold at all. Where a plan already states the range it
> would accept, enforcing it costs the gate nothing it has to defend.

### Frontier scan, 2026-09-16. Focus area: figure-ground separation at feed size

Rotated to the panel's one convergent finding. Eight searches, one finding worth acting on and one
refused.

**Worth acting on, and the number already exists.** WCAG 1.4.11 asks 3 to 1 for the parts of a
graphical object required to understand the content, measured against **adjacent colours** and, on
a varying background, **at the point of lowest contrast**. Both qualifiers are the interesting
half: they are the difference between "the frame has lights and darks in it", which is what a
median measures, and "the figure can be told from the ground", which is what a reader does. This
project already cites 3 to 1 for non-text contrast, so adopting it here adds no new standard and
cannot ratchet.

**Refused, for the third time and the same reason.** The perceptual literature's own instruments
for this are Daly's Visible Differences Predictor and the Sarnoff Visual Discrimination Model,
which are the 2026-08-21 entailment answer wearing different clothes: a dependency CI cannot carry
and a verdict that moves when a model moves. GATE_LESSONS 15. The contrast sensitivity work says
the useful thing for free, that detail above roughly 8 to 10 cycles per degree stops carrying at
normal viewing, which is the argument for measuring at 432px rather than at 1080 and is already
what this pipeline does.

---

## DONE 2026-09-23 (opened 2026-09-16) — TWO CRITIC DEFINITIONS STILL ENFORCED THE SUPERSEDED ROTATION RULE

**Closed by a maintainer session on 2026-09-23, exactly as proposed below.** Both definitions now
carry the pointer to "THE DECK IS THE UNIT" in `knowledge/carousel/ILLUSTRATION_SYSTEM.md` and
restate none of the numbers, and `layout_check.py --prose` reports no surface carrying the old
wording. The spawn-time paragraph in `prompts/daily_routine.md` Phase 12 stays, as a copy of the
rule that travels with the deck, and now agrees with the definitions rather than overriding them.
The account below is kept as the record of why.

**A maintainer at a keyboard has to make this edit and no routine can.** Both files are under
`.claude/`, the host treats that path as a sensitive file class and prompts on every write
whatever the permission mode says, and `ownership.yaml` gives them to `upgrade` while the host
gives them to nobody unattended. That asymmetry is stated in CLAUDE.md under "THE UPGRADE LANE
OWNS TWO PATHS UNDER THERE AND STILL CANNOT REACH THEM UNATTENDED", and this is the disposition
that section prescribes: write the proposal down and stop.

**The defect.** On 2026-09-16 the rotation rule changed, on the owner's report that the artwork
does not flow together. `assets/js/txlayout.js`, `scripts/carousel/layout_check.py`,
`knowledge/carousel/ILLUSTRATION_SYSTEM.md`, `config/carousel/scoring_rubric.yaml` and
`prompts/daily_routine.md` were all changed together. Two agent definitions were not, because
nothing in a routine may write them, and they carry their own sentence copy of the old numbers:

    .claude/agents/carousel-flow-critic.md:33      "no two frames in a row laid out the same
                                                   way, at least five layouts across nine"
    .claude/agents/carousel-flow-critic.md:37      "The print register varies with the layout"
    .claude/agents/carousel-treatment-director.md:56   "at least five distinct"
    .claude/agents/carousel-treatment-director.md:60   "varies with the layout"

**Why it matters more than an ordinary stale doc.** These two are the agents that judge and plan
the deck AS A SEQUENCE. A critic enforcing a superseded rule does not merely fail to help, it
argues the deck back toward the defect the rule was changed to fix. The flow critic would read a
coherent deck, find two frames sharing an archetype and one screen across nine, and call both
faults.

**What the change is.** In both files, replace the rotation sentences with a pointer rather than
a copy, which is the actual cure:

> The rotation rule and the continuity mandate live in `knowledge/carousel/ILLUSTRATION_SYSTEM.md`
> under "THE DECK IS THE UNIT". Read it and judge against it. Do not restate the numbers here.

Restating them here is what produced this item. `scripts/carousel/layout_check.py --prose`
reports every surface still carrying the old wording and exits 1, so this cannot go quiet again.

**What holds the line until then.** `prompts/daily_routine.md` Phase 12 hands the flow critic the
current rule in its spawn prompt every round, explicitly telling it that any copy in its own
definition is stale. That works, and it is a workaround rather than a fix: it costs tokens every
round and it depends on a phase remembering to do it. The fix is four lines in two files and one
approved prompt.

---

## 2026-09-17, carousel no. 27. Four proposals this lane could not make itself

Three upgrades shipped this run and are in `ledger/carousel/upgrades.json`. What follows is what
the same evidence asked for and the `upgrade` lane does not own.

### 1. A GATE_LESSONS entry, drafted, because `knowledge/shared/**` is `human`

`ownership.yaml` puts `knowledge/shared/GATE_LESSONS.md` in the human lane, and the rule that a
new gate belongs in that file is one this lane can satisfy only by drafting. The entry, ready to
paste as the next numbered item:

> ## A declaration and the gate that reads it can agree with each other and not with the picture
>
> `layout_check` reads `primary_image.bleeds` and measures it against `primary_image.rect`. Both
> are typed by the planner into the same yaml block, one screen apart, so the gate was asking the
> declaration whether the declaration was true. Carousel no. 27 declared a bleed on four frames of
> nine that none of them draws: three sheets stopping 148, 152 and 250 px above the bottom edge,
> and a panel whose declared top bleed is a hard edge 392 px inside the frame.
>
> The harm is mechanical rather than aesthetic. `ROTATION["min_bleed_frames"]` requires four
> bleeding frames on a deck and counts them off the declarations, so a deck can satisfy the image
> law with declarations alone and draw no bleed at all. This one came within one frame of it.
>
> Two craft judges found all four by reading the `N.sheet` call and subtracting, across four
> scoring rounds on a deck that shipped at 6.856 against an 8.0 bar.
>
> **What to check instead.** When a gate reads a declaration, ask what independent artifact could
> falsify it, and read THAT. `bleed_witness.py` reads the drawn geometry out of each slide's own
> source and compares. The pixels cannot answer this one: the bottom row of the frame in question
> is a drawn table, so a pixel reading of that edge says "something is drawn here" and is correct,
> while the claim under test is that THE PRIMARY IMAGE runs off it.
>
> **And the half that is about writing gates.** The first cut of that gate was run over all 27
> shipped decks before it was wired to anything, and it invented three failures, reporting
> carousels 22, 24 and 25 as missing a declared bleed by 1078.75, 1079.70 and 1348.48 px. The
> engine draws scenes in METRES, so a 2.50 m gantry part and a 0.60 m desk screen parse as boxes
> two pixels across sitting off the left edge. Every one of those numbers is confident and wrong,
> which is the most persuasive shape a false finding takes. **A gate is not finished when its
> self-test passes. It is finished when it has been run over every artifact the project owns and
> every finding has been read by hand.** The corpus carries the shapes nobody thinks to write into
> a fixture, and here it carried a whole second coordinate system.

### 2. `prompts/daily_routine.md` never names `ledger_check`, and the derivation it needs (human)

The routine mentions neither `ledger_check.py` nor `update_ledgers.py`. The three derived
exclusion lists in `captions.json` have now drifted on four runs and been recomputed by hand each
time, because the ledger's own `_derived_note` points at `out/<date>/update_ledgers.py`, a scratch
file each run writes fresh and which dies with the container. A run re-deriving a derivation is
how one of them eventually comes out one entry behind.

`ledger_check.py --derive` now exists and is the one committed derivation, shares its code with
the check that judges the file, and is proved against the 2026-08-25 corruption. **Two lines in
the ship phase are what it is waiting for:**

```
python3 scripts/carousel/ledger_check.py --derive
python3 scripts/carousel/ledger_check.py --date <date>
```

Until then it is reachable only through the gate's own failure advice, which names the command.
That works and it is a workaround: it costs a run a round trip through a red gate to learn a
thing the phase could have told it.

### 3. Two live-run gates the routine does not call (human)

`bleed_witness.py` and the reserve-order rule inside `deck_chassis.py` both run in anger this
lane's two ways: `panel_ready.py` before the panel, and `shipped_check.py` for CI. The routine's
Phase 11 already calls `deck_chassis.py --slides-dir` twice, so the reserve rule is in force on a
live run today. `bleed_witness` is not named anywhere in the routine. A third line beside the
`layout_check --require` calls at Phase 11 and Phase 14 would put it where the planner can still
act on it rather than where the panel gate reports it:

```
python3 scripts/carousel/bleed_witness.py --date <date>
```

### 4. Nothing measures whether a drawn object is RECOGNISABLE, and this lane says so honestly

Frame 3 was rebuilt four times, each round repairing a different symptom, its bench now checks to
the pixel at 1096.1, 1489.4, 873.9, 937.25 and PXM 341.67, and two round 5 judges still called the
monitor a floor lamp and the empty chair unreadable. **Correct projection is necessary and is not
sufficient.**

This was considered for a gate and refused, and the refusal is the useful part. Every route this
lane could design was one of three, and each is a way of writing down taste and calling it a
measurement:

- a silhouette-similarity score against a reference drawing of a monitor. There is no corpus to
  calibrate it on, 27 decks is not one, and a threshold picked to make today's frame fail is the
  typed numeral the compute-not-generate law forbids.
- a part-count or edge-density floor at 432 px. `craft_floor` already measures ink density and
  passed this frame at a median of 4044 against a floor of 728. Density is not recognition and a
  second density gate would be a second wrong answer.
- asking a model. A judge already does, three of them, which is how this was found. Moving that
  into a build gate makes the build non-deterministic and makes a re-run a coin toss.

**The honest disposition is that this is the scorer's job and the pixel critics', and the machine
improvement available is upstream rather than a new gate.** The treatment director could be asked
to name, per object, the two silhouette facts that make it that object and not another, so the
critic has something to check rather than a feeling. That is an agent-definition change under
`.claude/agents/`, which is `upgrade` lane and is a sensitive path no unattended run can write.
It waits on a maintainer answering one prompt.

---

## 2026-09-18, carousel no. 28. Three gates that could not see what they were pointed at

Shipped this run, each with a self-test that replays the defect: `noun_trace` can now go red,
`absence_check` no longer accepts the absent document as its own scope, and `layout_check
--prose` discovers its surfaces instead of listing them. What follows is what this lane
measured and did NOT build, and why each stopped where it did.

### 1. THE L* SHAPE GATE THE ROUND-5 CRAFT JUDGE ASKED FOR. Measured twice, not built.

The ask, verbatim: *"measure, for each frame, the internal L* range of the largest
non-background shape and fail a frame whose largest shape carries no lit edge and no dark
side."* Three judges named frames 3, 5 and 7 every round for five rounds with `craft_floor`,
`layout_check`, `qa` and `plan_render_check` green over all three, so the hole is real. Two
implementations were written against this deck's own pixels and both measured something other
than what the sentence says. The numbers are here so the next attempt starts from evidence.

**Route A, the largest connected non-background region.** Sampled at 540px, sRGB to CIE L*,
background taken as the modal L*, ink as any pixel more than one JND (ΔL* 1.0) from it, eroded
by two to drop hairlines and type, then run-length connected components.

    the largest component covered 70.6 to 83.9 percent of the frame, on all nine frames

It is not a shape. Every drawn thing, every wash and every rule touches something else, so the
component is the frame. Its internal 10th to 90th percentile L* spread ran 34.2 (frame 7) to
85.3 (frame 8), and frame 5, one of the three the judges called a flat fill, measured 81.3 while
frame 6, which nobody called out, measured 44.4. **A threshold there would rank the wrong
frames.**

**Route B, the largest FLAT region.** Same sampling, tones binned at 2 L* units, largest
connected single-tone region excluding the modal tone.

    nine of the eighteen frames measured across carousels 28 and 26 resolved to a light
    document facsimile, base L* above 70. A printed page is flat and is supposed to be.

Frames 3, 5 and 7 measured 0.73, 2.32 and 0.71 percent of frame against a deck range of 0.27 to
6.95 percent, so they sit inside the spread of the frames nobody complained about.

**Why both fail the same way.** The art is drawn into a `<canvas>` by imperative JS. There is no
declarative shape list to read, unlike the SVG route `scene_bounds` and `bleed_witness` use, so
"the largest non-background shape" has to be recovered by segmentation, and segmentation of a
drawing is the recognition problem this backlog already refused a gate for under 2026-09-17 item
4. **A gate that scored the whole frame while its docstring said "the largest shape" would be
the exact fault this lane shipped three fixes for today**, one level of ambition higher.

**What might actually work, for whoever picks this up.** Not a pixel reading. The frames declare
their planned median L* in the dossier and `measurements.json` records what rendered, so the
tractable version is per-OBJECT rather than per-frame: have the dossier name each primary
object's lit-plane and shadow-plane L*, the way it already names the frame median, and check the
drawn object against its own declaration. That is a plan format change plus a gate, it is two
runs of work rather than one phase, and it asks a question the artifacts can answer.

### 2. CONNECTIVE PROSE STILL HAS NO GATE, and here is the measurement that says why

Five hard fails across seven scoring rounds. Not one was in a quote, a numeral or a claim. All
five were ordinary declarative sentences between the quotes.

`quantifier_check` is the nearest thing standing, and its `UNIVERSAL` pattern pairs a quantifier
with a set noun off a hardcoded list: step, item, action, record, source, door, body, them,
these, five, fifteen, seventeen. Round 2's hard fail was *"the court posts an agenda before
every meeting"*. **`meeting` is not on that list, so the sentence was invisible.** That is
GATE_LESSONS 39 in a second file.

The obvious repair was measured before being proposed. Widening the noun to any word, over every
published surface of all 27 shipped decks:

    the current pattern matches            17 times
    the widened pattern adds              107 more, about four per deck

and the additions are overwhelmingly legitimate: "all fetched September 18th" in every sources
block, `&DocumentType=ALL` inside a URL, "Neither release names a room", "All 28 cameras will be
turned off". **A gate that raises four findings a deck teaches the run to scroll past the fifth**,
which is the argument this repo has already made twice for warning rather than failing, and it
would be worse here because the declaration route (`quantifiers.json`) would have to absorb every
one of them.

**And the shape test cannot separate the honest sentence from the invented one.** Carousel no. 21
printed *"Agendas post eight days ahead and none of the four left this year has one"*, supported,
and it is the same grammar as round 2's fabrication about what the court posts before every
meeting. One was fetched and one was not, and nothing in the sentence says which.

**So the honest disposition is that this is a DECLARATION problem, not a parsing problem.** The
route with a chance is the one `aggregate_check` and `quantifier_check` already use for numerals
and sets: a run declares, per published sentence that asserts an institutional PRACTICE, the
claim id whose fetched text supports it, and the gate checks the declaration rather than the
grammar. That is a copy-format change reaching the whole pipeline, and it is the largest item in
this file. It is not three hours of work and it should not be attempted as a side effect of a
scoring round.

### 3. MAINTAINER ONLY, both under `.claude/`, both measured this run

- **`render.py` line 806 collects `window.__akLeaders`**, a sibling-project prefix, while every Texas
  frame sets `window.__txLeaders`. Consequence measured on this run's `render_report.json`:
  `leaders`, `rules`, `contacts`, `encodings`, `svg_plates` and `canvas_text` are all `[]` on all
  nine slides. **The declarative half of every acceptance list this repo writes has never been
  machine-checked**, so a `qa.py` PASS certifies something narrower than it appears to. One word.
- **`SKILL.md` documents `fetch` for geodata.** `--allow-file-access-from-files` covers
  `XMLHttpRequest` only, so a frame built to the documented pattern fails with `URL scheme "file"
  is not supported`. One line plus the reason.

Ownership gives both to `upgrade`; the host prompts on every write under `.claude/` whatever the
map says, which is CLAUDE.md's stated case for writing it here and stopping.

### 4. TWO GATES WERE NOT RUNNING AT ALL MID-RUN, and only a reachability assertion saw it

Measured at the start of this phase, `shipped_check --self-test` was RED on this run's own
artifacts:

    reached 24 registered gates, missing ['measured figures', 'ledgers']

`runs/carousel/2026-09-18/` carried no `figures.json` and no `measurements.json`, and neither
existed under `out/2026-09-18/` either, so at that moment the deck had never been measured into
the file those two gates read. `g_measured` guards the highest-recurrence defect in this repo, an
L* figure in prose disagreeing with the one that rendered, and `g_ledgers` is the only caller of
`ledger_check`. Both returned `None`, which is **"not applicable" rather than "failed"**.

**It cleared during this phase, by the daily lane writing the two files**, and `--self-test` is
green on them now. The entry stays because the lesson does not depend on how long the window was
open: a gate handed a missing input reports the same colour as a gate handed a clean one, and the
only thing in the whole suite that can tell those two apart is the assertion that every
registered gate actually RAN on the newest deck. Watch that assertion. It is the reason this was
visible at all rather than a green sweep over two absent gates.

Not an upgrade-lane fix either way: the artifacts are `daily`, and an adapter that invented a
pass for a missing input would be the loosening this phase may never make.

### 5. Small and real, left undone because three is the ceiling

- **`aggregate_check` cannot see an article-form span.** Frame 6's "A week" is a computed span
  (`days_first_to_mid`, exactly 7) and the extractor's patterns read a numeral, so the run had to
  disclose it in prose under `_undeclared_but_computed`. The same extractor fired correctly on
  "two items", so it is one asymmetry rather than two bugs. The fix is a word-form table for the
  small integers and the articles that stand for one, in the extractor only.
- **`ledger/carousel/captions.json` recent lists lag by one shipped entry.** A variety ledger that
  lags permits the repeat it exists to refuse. That file is `daily` lane.

### PROPOSED GATE_LESSONS ENTRIES, which this lane may not write

`knowledge/shared/GATE_LESSONS.md` is `human`. Both entries describe gates changed this run and
belong in that file by its own rule. Paste as is.

> ## A gate whose fail list is a literal `[]`
>
> `noun_trace.py` ended its check `return [], warns, {...}`, so its exit code was 0 for every
> input that has ever existed or could exist. The 2026-09-18 run cited "noun_trace exit=0" as
> evidence in four separate gate sweeps. `gate_wiring.py` exists for this shape and could not see
> it, because the gate IS wired, IS invoked and DOES run; what is empty is the only channel by
> which running could change an outcome. A round-3 judge found it by reading the source.
>
> **The warn-only design was right and is unchanged.** What was wrong was that nothing in the
> gate's output stopped a caller reading exit 0 as a verdict. Two repairs, neither of which
> promotes a warning: the report line now names the contract in the same breath as the count, and
> the two states in which the scan measures NOTHING, a gazetteer that loaded no place and claims
> carrying no text, are hard fails. A check that CANNOT RUN is red, never green (entry 37).
>
> **What to check instead.** For every gate, ask what input would make it exit non-zero and write
> that input down. If none exists, the gate is a report, and its own stdout has to say so, because
> the next run will quote the exit code and not the docstring.

> ## An absence scoped to the document it says does not exist
>
> `absence_check` requires a negative to name the document somebody opened, and it tested that by
> noun shape: a doc word with a definite article, a possessive or a proper noun in front of it.
> Frame 9 of carousel no. 28 shipped *"The minutes that would record an outcome are not
> published"* into round 3, and the gate passed it, because "The minutes" is a doc word with a
> definite article. It is also the absent thing itself, the subject of the very negation the
> sentence makes. The gate's own docstring warned about this for the INDEFINITE case, "the absent
> thing, not the source", and the article was never what distinguished them.
>
> A doc word is now disqualified when the sentence's negation attaches to it as its subject, and a
> locator preposition governing it ("in the minutes", "on the calendar") settles the case first.
> Sweeping 27 shipped decks raised three new warnings, all of the intended shape, and one false
> positive that was fixed rather than accepted: a negation past "and" belongs to the second clause.
>
> **What to check instead.** When a gate tests for a NOUN SHAPE, ask what role that noun plays in
> the sentence. The shapes that mark a source and the shapes that mark the missing thing are the
> same words, and only the grammar around them separates the two.

---

### The rejected array is written every run and read by nothing

`out/<date>/claims.json` carries a `rejected` list. The fact checker writes it as a set of precise
refusals, and on 2026-09-19 it went further than usual and supplied the PERMITTED WORDING for the
one that mattered: *"Copy may say the request is aimed at developers 25 MW and larger. It may not
say every one of them receives it."*

**Two frames departed from it and no gate noticed**, because no gate in `scripts/carousel/` opens
that array at all. `claims_check` validates the verified claims. `noun_trace`, `label_guard`,
`quantifier_check` and `absence_check` each read the published strings against the claims that
WERE accepted. Nothing reads the ones that were refused. The integrity judge found it in round 1
and hard-failed the deck on it, which is the right outcome and an expensive one: a panel round
costs three agents, a repair pass and a re-render, and the finding was sitting in a file the run
wrote itself before a single frame existed.

**The proposal.** Give each entry in `rejected` an optional `forbids` field holding one or more
patterns, and add a gate that fails the build when any shipped slide string, the caption or the
first comment matches one. The fact checker already writes the sentence; what it lacks is a
machine-readable form of it. Keep the field OPTIONAL, because a rejection that cannot be reduced
to a pattern is still worth writing in prose and must not be pushed into a bad regex to satisfy a
schema.

**What to be careful about, and it is the reason this is a proposal rather than a patch.** A
pattern that is too broad refuses the correct sentence as well as the wrong one. "25 MW" appears
in the permitted wording and in the forbidden one, so the pattern has to carry the VERB, and a
verb pattern is exactly the kind of check that passes a paraphrase. The honest version of this
gate reports a MATCH for a human to read rather than claiming to have understood the sentence, and
its own report line has to say so, or the next run will quote its exit 0 as evidence the copy is
clean. `exit-zero-is-not-evidence-until-you-read-the-checker` is already an instinct here.

Lane: `scripts/carousel/**` is `upgrade` and `out/<date>/**` is scratch, so the gate itself is one
lane. Wiring it into `guards.yml` is `human`.

---

### The crawl boundary is re-implemented by every fetcher that needs it

`knowledge/shared/SOURCES_REGISTRY.md` states the boundary and is `human` owned, correctly, since
an unattended run that can edit its own boundary does not have one. What is not stated anywhere is
a CHECKER, so every script that fetches carries its own copy of the rule.

On 2026-09-19 a run's own helper carried the boundary as a tuple of HOSTS and fetched one
`capitol.texas.gov/TLODOCS/` URL, which is a disallowed PATH on an allowed host. Nothing from it
reached a claim. The guard in that script was fixed the same hour and the script is scratch, so
the fix dies with the container and the next run writes the guard again from scratch.

**The proposal.** One function in `scripts/shared/`, `crawl_boundary.forbidden(url)`, that parses
the registry's own disallow list rather than restating it, handles hosts and paths as two kinds,
normalises case and trailing slashes, and carries a `--self-test` that replays the
`capitol.texas.gov/TLODOCS/` URL and the lowercase `/tlodocs/` form and watches both go red. Then
every fetcher, including a run's scratch helpers, calls it instead of writing a tuple.

**The part that needs care.** Parsing the registry means the checker's correctness depends on a
`human` owned prose file's formatting, and a parse that silently finds zero entries would produce
a checker that allows everything while exiting 0. The count of parsed entries has to be asserted
against a floor, and a registry that parses to nothing has to be a HARD FAIL rather than an empty
allow list. That is the same shape as `noun_trace`'s "a check that cannot run is red, never green".

---

### `sources_block.check()` tests one direction and that is how a stale block passes

`scripts/carousel/sources_block.py` `check()` asks whether every id the DECK prints appears in the
published block. It does not ask the other question, whether every id the BLOCK lists is one the
deck prints.

On 2026-09-19 that asymmetry cost a run two separate findings in mirror image. Round 1 repaired a
hard fail by moving frame 1 onto `c4` and frame 5 off `c17` and `c21`, and nothing re-ran the
builder, so the block lacked `c4` and `--check` went red: the gate caught the missing-id direction
exactly as designed, and it took a scoring judge to find it rather than the run. Then round 2's
repair moved `c14` off frame 8, and the same file went on listing `c14` while `--check` exited 0,
because a SUPERSET passes. An integrity judge read the block against the nine footers and found it.

**A block listing an id no frame prints is wrong in a way a reader can see.** The first comment is
where somebody goes to reach the document behind a citation on a slide, and an id that is on no
slide is a receipt for a purchase nobody made. It is also the only visible evidence that the block
was not rebuilt after the deck changed, which is the far more important fault underneath it.

**The proposal, and it is small.** Add the reverse comparison to `check()` and fail on a listed id
the deck does not print. Two cautions. The block legitimately lists ids from a run's own
`first_comment` prose that no FRAME prints, if a future run writes one, so the comparison is
against the union of the deck's printed ids plus anything the caption or the comment body cites,
not against the frames alone. And the failure message has to name the direction, because "the
block and the deck disagree" sends the next run looking at the wrong file.

Its `--self-test` should replay both directions: a block missing a printed id, and a block
carrying an id no surface prints.

Lane: `scripts/carousel/**` is `upgrade`.

---

## 2026-09-19, carousel no. 29. Two measurements that say wait, and one that says the door

Three upgrades landed and are in `ledger/carousel/upgrades.json` with the command that proves each
can go red. What follows is the part a later session needs and a ledger entry can't carry.

### THE MEASUREMENT THAT KILLS THE `rejected` ARRAY PROPOSAL IN THE FORM IT WAS FILED

The entry above, filed by this same run's showrunner, proposed a gate that ranks each rejected
finding against the deck's published strings and reports the nearest. **It was prototyped and
measured before anything was written, and the numbers say the naive form is worse than the
defect.**

In isolation it looks decisive. Scoring by content-word overlap between the rejection's `finding`
plus `what` and each published string, on this run:

    0.80   round 1's offending dek   "The request goes to developers of data centers 25 MW and larger."
    0.30   the next nearest shipped string on the repaired deck
    0.20   the third

Then the same measurement over the published copy of all 29 shipped decks, taking each deck's
single highest-scoring pair:

| max score | decks |
|---|---|
| 0.33 to 0.45 | 9 |
| 0.50 to 0.62 | 11 |
| 0.64 to 0.86 | 9 |

**The corpus median is near 0.55 and five decks sit at or above 0.67 with nothing wrong.** A deck
legitimately talks about the subject its own rejections are about, because a rejection is a refusal
about THIS story. So 0.80 is inside the background and the score carries no signal at all. A gate
shipped on it would print one amber line per rejection per run, six to eighteen of them, which is
the row that is always red and is ignored exactly as fast as one that is always green.

**The honest route is the one the proposal's own second paragraph named and this measurement now
proves is the only one: the optional `forbids` field.** The fact checker already writes the
sentence, in a form that is nearly machine readable already ("Copy may say the request is aimed at
developers 25 MW and larger. It may not say every one of them receives it."). What it lacks is a
field. That field is written by the fact-checking phase, which is `prompts/daily_routine.md` and
`human` lane, so the gate is one lane and its input is another. Filed in the ledger as a proposal.

**Reproduce it in seconds before believing this table.** One pass over each run directory's
`claims.json` `rejected` array against the strings in its `copy.json`, stopworded, trailing-s
stripped. No artifact outside `runs/carousel/` is needed.

### THE INSTRUMENT REPEAT, REFUSED FOR THE THIRD TIME, AND THE TWO ROUTES THAT ARE NOW CLOSED

`topics.json`'s `angle_note` has asked for this in capitals at decks 17, 19, 23, 26 and now 29.
This deck is the fifth ERCOT request in the window and a round 1 judge said so plainly.

`dedupe_check` already reads every deck's hosts out of its committed `claims.json` and already
states the limit that bites here in its own comment: two ERCOT decks can read a board presentation
and a market notice, which are different instruments at one host. Two mechanical routes were
measured today and **both are empty**, so the next phase does not need to try them.

- **Exact document.** No two decks inside the window cite a single identical source URL. Zero
  pairs. A same-document comparison finds nothing at all.
- **Document titles.** Tokenising every deck's `document` fields across the window, the only words
  shared by four or more decks are `texas` and `meeting`. `notice` does not reach four. A title
  comparison would not have named this repeat either.

What is left is classifying a document by KIND, which needs a vocabulary, and a typed vocabulary is
what this gate's author refused twice already for the beat and for the `instrument` field. It is
the recognition problem, and it is the same wall the 2026-09-18 phase hit twice on the L* shape
gate. **Whoever picks it up should start from the fact that both cheap routes are measured and
dead.**

### FRONTIER SCAN, 2026-09-19. Focus: holding a plan to what the frame actually DREW

Rotated deliberately onto the largest lever the panel named. Round 5's integrity judge, verbatim:
*"Derive each dossier's named parts from the chassis's own draw calls instead of writing them in
prose, because three rounds were spent repairing gables that were never drawn while the real
defect, four frames giving 40 to 55 percent of the canvas to empty graded ground, went untouched
from round 1 to the cap."*

**The finding worth acting on is not segmentation and it is not a model. It is instrumenting the
2D context, and it is a solved, dependency-free technique with three independent implementations.**

- `canvas-interceptor` patches `CanvasRenderingContext2D.prototype` and logs every method call and
  every property write, with its arguments, to a property on the context.
- `jest-canvas-mock` records a `_drawCall` item per drawing operation and an `_event` per state
  change, and exposes both for assertions.
- Canvas forensics work in the anti-bot field records `fillRect` and its arguments together with
  the caller's source url and line number.

All three are plain JS in the page. Applied here, the render report would carry the list of
primitives each frame actually drew, at their actual coordinates, **which is the declarative shape
list `scene_bounds` and `bleed_witness` get for free from SVG and that this project's canvas frames
have never had.**

**Why this is the route and pixel segmentation is not.** The 2026-09-18 phase tried twice to
recover "the largest non-background shape" from pixels and both routes ranked the wrong frames,
because every drawn thing touches something else and the largest connected component measures 70 to
84 percent of the frame. Its own conclusion was that the tractable version is per-OBJECT and needs
the objects to exist as data. A draw-call log is exactly that data, and it costs no threshold, no
vocabulary and no model.

**Refused, for the third time and for the same two reasons.** A vision model reading the frame and
answering whether a declared part is present. CI installs `pyyaml` and nothing else, which is
GATE_LESSONS 15, and a verdict that moves when a model moves is not a verdict a project whose whole
argument is recomputability gets to publish.

**Why it is a proposal.** The injection point is `.claude/skills/carousel-engine/render.py`.
`ownership.yaml` gives that path to `upgrade` and the host treats every path under `.claude/` as a
sensitive file and prompts on any edit whatever the permission mode says. Ownership and
reachability are different questions and the map answers only the first.

**And it has a precondition that is one word.** The 2026-09-18 phase measured that `render.py`
collects `window.__akLeaders`, a sibling project's prefix, while every Texas frame sets
`window.__txLeaders`. Re-measured on this run's `render_report.json` and unchanged: `leaders`,
`rules`, `contacts`, `encodings`, `svg_plates` and `canvas_text` are `[]` on all nine slides. The
declarative half of every acceptance list this repo writes has still never been machine-checked.

### A LANE NOTE, because the next phase will meet the same fork

`ownership.yaml` gives `scripts/shared/**` to `daily`, not to `upgrade`. The only carve-out to
`upgrade` under that directory is `guards_local.py`, named one file at a time. A phase told it owns
`scripts/shared/**` has been told something the map does not say, and the map is the law.

What the map DOES say, in the note above the rule and in the pre-commit hook's own failure message,
is that a `claude/daily-` branch may stamp `daily` for a defect the run caused or is blocked by, and
that the run record has to say so. A fetch outside the crawl boundary is exactly that, so
`crawl_boundary.py` shipped in a commit of its own carrying nothing else, stamped `daily`. **The
property the lane split exists for survives that**: no commit from this phase both edits the machine
and holds the daily lane over anything else, and the enforcement unit is the commit.

### PROPOSED GATE_LESSONS ENTRIES, which this lane may not write

`knowledge/shared/GATE_LESSONS.md` is `human`, measured with `ownership_check.py --actor upgrade
--files` rather than assumed. Both describe gates changed this run and belong in that file by its
own rule. Paste as is.

> ## A gate that tests containment when the rule is equality
>
> `sources_block.check()` asked, for thirteen months, whether every claim id the DECK prints
> appears in the published block. It never asked the reverse, so a SUPERSET passed. On 2026-09-19
> one run paid for that twice in mirror image, in consecutive scoring rounds and in the same file.
> Round 1's repair moved a frame onto `c4` without rebuilding the block, the gate went red exactly
> as designed, and a scoring judge ran it rather than the run. Round 2's repair moved `c14` off
> frame 8, the block went on listing `c14`, and the gate exited 0. An integrity judge found that
> one by reading the block against the nine footers.
>
> **A relation has a direction and a gate inherits whichever one somebody happened to write.** The
> spec here defines the block as the place a reader resolves a printed id, which is equality
> between two sets, and containment is the half that is easy to code. The half that is easy to code
> is the half that gets coded.
>
> **What to check instead.** For every gate comparing two collections, write down the relation the
> spec asks for, then read the code and name which direction it implements. Where the answer is
> equality, both differences are findings, and the message has to name WHICH one, because a missing
> id means rebuild the block and an extra id means the block is stale and they are different files.
>
> **And the exemption is the second half.** Six shipped decks carry an id the block lists and no
> frame prints, measured before a line of the fix was written, against `copy.json` AND against the
> claim ids in each deck's own render report. Those comments are posted. Rewriting the files would
> not reach a reader; it would only make a gate green about a comment that still says what it says.
> So they are exempt by name, one date at a time, in a SECOND constant rather than folded into the
> one that already excuses the deck predating the rule, because those runs did not predate the rule,
> they broke it. The self-test asserts that the newest shipped deck is in neither set, which is what
> stops a run under scoring pressure adding its own date, and it re-measures each exempt deck's
> artifacts so an exemption that is no longer needed reports itself as a line to delete.

> ## A boundary parser's silence is not a yes
>
> `SOURCES_REGISTRY.md` carries this project's crawl boundary and is `human` owned, because an
> unattended run that can edit its own boundary does not have one. Nothing READ it, so every
> fetcher carried its own copy of the rule, and on 2026-09-19 a run's helper carried it as a tuple
> of HOSTS and fetched a `capitol.texas.gov/TLODOCS/` url, which is a disallowed PATH on an allowed
> host. A tuple of hosts cannot express that.
>
> The obvious repair is a shared checker, and the obvious checker is the dangerous one. A parser
> over prose is complete only until somebody writes the next row differently, and **a boundary
> checker that answers "allowed" is making a promise it cannot keep.** The first working draft
> proved it on itself: the registry writes one robots row as `` `capitol.texas.gov/BillLookup/`,
> `/Search/`, `/Reports/` ``, and a parser reading only the bare paths took two of the three and
> left `/BillLookup/` permitted. **A boundary checker wrong about ONE path is more dangerous than
> no checker, because the next fetcher trusts it.**
>
> **What to check instead.** Three answers, never two. FORBIDDEN, NO RULE READ HERE, and
> UNREADABLE. `rules()` raises rather than returning a short list, because a parse that silently
> finds zero produces a checker that permits everything and exits 0, which is entry 37 in this
> file. The floor is a count measured against the shipped registry with the date recorded, and the
> self-test pins every host and every path BY NAME, so a reformat that drops one goes red instead
> of quietly widening the boundary. And the module's docstring, the CLI's success line and the
> listing's footer each say in as many words that no rule found is not permission.
>
> **Two readings were inherited rather than invented, and both were already settled in the registry
> itself.** Matching is case folded, because the registry says taking `/TLODOCS/` against a
> lowercase url as a mismatch is routing around a disallow on a technicality. A whole-host rule
> reaches its subdomains, which over-refuses rather than under-refuses, and that is the only
> direction a boundary may be wrong in. The one place over-refusal costs something is asserted
> against: the verified substitute the registry names on the same host is proved NOT refused,
> because a checker that sends a run away from the source the registry just recommended costs the
> run its story.

> ## The size of the thing you ship is part of whether you shipped it
>
> `email_check` exists to prove a run's email is postable before it is drafted. It proved
> `carousel.pdf` EXISTS and that the email LINKS it, which is two thirds of the question and
> silently not the third. Carousel no. 29's vector PDF shipped at 61.8 MB against a corpus of 28
> decks between 6 and 21.6 MB, from a full halftone across all nine frames, and **nothing in the
> suite measured the file the owner has to upload.** A render decision was free to quadruple it and
> the first thing that would have reported the problem is the upload failing in front of the one
> human this routine has.
>
> **The threshold came from the platform and it can never creep.** LinkedIn's document-post help
> page says "The file size cannot exceed 100MB and 300 pages". That is the door the deck goes
> through, it was published by somebody else for the surface the file actually reaches, and it is
> cited at the constant with the date it was read. A ceiling measured off our own decks would be a
> number this project typed, and re-deriving it from a corpus it had already tightened is the
> ratchet this file's own threshold rule names. MB is read as 10^6 rather than 2^20, which is the
> reading that refuses more, because guessing the generous reading and being wrong fails at upload
> time and that is the failure the gate exists to prevent.
>
> **And the part that would have spoken this run is the part that never fails.** 61.8 MB is
> postable and this gate says so. What it adds is the headroom, printed on success as well as on
> failure, so a run walking towards a cliff is visible before it arrives rather than at it. A
> pass/fail line alone cannot show a trend, and the self-test pins the honest claim: carousel no.
> 29 is reported postable AND is over three tenths of the allowance.

### TWO RED GATES REPAIRED AFTER THE THREE LANDED, AND WHY NEITHER IS A FOURTH UPGRADE

CI went red on `shipped_check.py`, which is this lane's file, and both findings were repairs to a
gate that already existed rather than new capability. Each carries the self-test case that proves
it can still go red.

**`g_shipped_fresh` compared display copy against raw markup.** It flattened tags and collapsed
whitespace and left the literal `&nbsp;` standing, so frame 3's letterhead could not match the
one-space string `copy.json` records. **CI was red on a correct artifact**, which is the most
expensive shape a gate failure takes: the obvious cure is to put markup into the copy record, and
that would make the record describe the HTML instead of the page. `html.unescape` goes between the
two substitutions and the ORDER is the whole of it, which is why the self-test asserts it. Decoding
before the tag strip would turn an escaped `&lt;section&gt;` in visible copy into a tag and delete
it. And a decode that quietly widened the comparison would be a loosening, so there is a case with
the same entity in the same place and a string the frame genuinely does not carry, which still
fails.

**`crawl_boundary.py` was run by nothing**, reported by `gate_wiring` the moment it existed, which
is that check doing exactly its job. The three routes it accepts are a workflow, a routine phase
and `shipped_check`'s registry, and the first two are `human` lane, so the registry is the only one
this actor can reach. The adapter is not an import for its own sake, which would be the
mention-is-not-a-reference fault wearing the fix's clothes. It asks whether any claim a shipped
deck stands on cites a url inside the boundary, which nothing else in the suite could answer:
`claims_check` proves a claim is fetched and quoted and has no opinion about where from.

**It found three decks, and they are a finding for the maintainer rather than work for this lane.**
2026-08-16 cites `lrl.texas.gov` on c28, c29 and c31; 2026-08-21 cites it on c3 through c8. Both
predate the August 25th decision on that host. 2026-09-07 cites `docs.tacc.utexas.edu` on eighteen
claims, which is a SUBDOMAIN of the host the registry names, and **whether a domain-wide statement
reaches a subdomain with its own robots.txt is a question for whoever owns `SOURCES_REGISTRY.md`.**
The checker over-refuses there on purpose, because that is the only direction a boundary may be
wrong in, and CURRENT scope prints all three as notes so nothing published is retroactively failed
by a rule written after it.

### STILL RED, NOT THIS PHASE'S, AND MEASURED RATHER THAN ASSERTED

`shipped_check --self-test` fails one assertion: `every registered gate actually runs on the newest
deck`, missing `ledgers`. `g_ledgers` reads `runs/carousel/<date>/figures.json` and this run wrote
none, in `runs/` or in `out/`, so `ledger_check` has not run against this deck at all. Verified
pre-existing by running the same self-test at HEAD with this phase's changes set aside, where it
fails identically. That artifact is `daily` lane, and an adapter inventing a pass for a missing
input would be the loosening this phase may never make. **This is the third recorded instance of a
registered gate going silent because its input was never written**, and the assertion that catches
it is the only thing in the suite that can tell a gate handed nothing from a gate handed a clean
deck.

### A MISTAKE THIS PHASE MADE, ON A TREE WITH TWO WRITERS

To check whether a self-test failure predated it, this phase ran `git stash -u` on the shared tree.
The daily lane rebuilt `docs/` in the seconds the stash was applied, so `git stash pop` aborted on
404 conflicting generated files. The stash was holding the daily lane's in-flight
`ledger/docket.json`, `ledger/articles/2026-09-19.json`, two `scripts/site/` files and 1,100
`docs/` files alongside this phase's own edits. Everything was restored with `git checkout
stash@{0} -- .`, unstaged with `git reset`, verified file by file, and the stash dropped only
after.

**The 2026-09-05 phase destroyed an uncommitted daily-lane edit to `ledger/docket.json` the same
way and could not restore it.** The lesson is narrower than "do not stash". This tree has two
writers, so **any whole-tree git operation is a whole-tree operation on somebody else's work too**.
The question "did this predate me" has three answers that touch nothing the other actor is
holding: `git show HEAD:<path>` into a scratch file, `git stash show` without applying, or a
separate worktree.

---

## 2026-09-20, carousel no. 30. One gate blind by construction, one measurement that was wrong, and the frontier finding that reframes both

Two upgrades shipped this phase and both are in `scripts/carousel/`. Everything below is what it
refused, could not reach, or measured and decided against, with the measurement attached so the
next phase does not pay for it twice.

### 1. `deck_chassis.py` CANNOT SEE A COMPOSITE, AND THE OBVIOUS DETECTOR WAS BUILT AND FAILED

**The defect.** `N.quiet` in this run's chassis painted one translucent layer PER LINE BOX onto
the frame context. The standard formula for that is `1 - (1 - a)^n` over `n` overlapping layers,
which is exactly what the run measured: replaying the composite against `render_report.json`'s own
`lines` arrays over all eleven boxes frame 1 reserves gave **0.783** against `deck_chassis.py`'s
`PLATE_ALPHA` ceiling of 0.55, a breach of forty two percent, on two thirds of the deck. Every
round was green because `PLATE_ALPHA` reads **the alpha CONSTANT in the CSS source**, and this wash
is canvas, drawn in a loop, in JavaScript.

The helper was repaired in `assets/js/deck/` this run, which is `daily` lane. **The gate is still
blind**, the repair is deck-local, and tomorrow's chassis starts from nothing.

**A DETECTOR WAS PROTOTYPED THIS PHASE AND IT DOES NOT DISCRIMINATE. Do not rebuild it.** The
shape tried: find every loop body in the chassis, find paint calls on an identifier declared
OUTSIDE the loop, require a translucent value in force, and exempt a context whose
`globalCompositeOperation` is one of the non-accumulating modes. Run over the real files it
reports **4 findings on the BROKEN chassis and the same 4 on the FIXED one**, none of them the
`c.drawImage` that was the actual defect, and 1 on `2026-09-16-lamp.js` which is correct art. The
four hits are translucent hatching strokes in a texture loop, which is how you build texture and
is not a wash behind type. GATE_LESSONS 36 exactly: **the input does not distinguish the working
implementation from the broken one.** Narrowing it to "a loop over `TXDECK.lineBoxes` output"
needs cross-file dataflow from the slide HTML into a chassis parameter, which is brittle in a
different direction.

**The right instrument is a pixel, and the frontier scan below says how.**

### 2. FRONTIER SCAN, 2026-09-20. Focus: measuring a composite instead of reading a constant

Eight searches, one finding worth acting on, and it subsumes three separate open items.

The accessibility literature settled this question years ago for text over photographs, and the
rule it arrived at is the one this repo needs: **contrast is measured per pixel, against the
worst-case ground under any character of the text**, using the WCAG relative luminance
`L = 0.2126R + 0.7152G + 0.0722B` and the ratio `(L1 + 0.05) / (L2 + 0.05)`. Automated tools are
said plainly to be unable to answer it from source, and the recommended practice is to sample the
rendered pixel. That is GATE_LESSONS 1 arriving from outside this repo.

Canvas testing guidance adds the mechanical half: **sample the backing store and assert RGBA
there, separately from the composite screenshot**, because erasing on a transparent canvas reduces
alpha rather than painting a colour, so a test written against the presentation background is
describing something other than the bitmap.

**WHAT THAT MAKES POSSIBLE, AND IT REPLACES THREE ITEMS WITH ONE MEASUREMENT.** If the render
harness emitted an ART-ONLY pass per frame, the same draw with the type layer hidden, then one
gate could read, for every line box the render report already records, the worst-case luminance of
the ground under it and the glyph colour beside it, and answer:

  - whether the wash behind type composites past its own ceiling, which is `PLATE_ALPHA`'s
    question asked of the pixel rather than of the source, and is immune to being drawn in a loop,
    in canvas, in a language the CSS parser never sees
  - whether the wash LIFTS where the art is already darker than the ground, which is the sign
    error the round 5 craft judge named twice this run and which is still unfixed
  - whether any frame's type clears a contrast floor an external standard sets, rather than a
    number this project typed

**The threshold would be external and must stay external.** WCAG 1.4.3 for body copy and 1.4.11
for non-text. Nothing here is derived from our own corpus, so nothing here can ratchet.

**Out of lane.** The art-only pass belongs to `.claude/skills/carousel-engine/render.py`, which
`ownership.yaml` gives to `upgrade` and the host makes unreachable to any unattended run. It is a
maintainer's edit. The GATE side is `scripts/carousel/`, which this lane owns, and it cannot be
written until the artifact exists: a gate that measured the SHIPPED png would be reading the
glyphs themselves rather than the ground under them, because the shipped png already has the type
painted on it.

### 3. THE CRAFT JUDGE'S `N.quiet` SIGN FIX, recorded because it is a design decision and not a gate

Their words, and this lane agrees with them: sample the art under each reserved region, lay
`#2E2016` only where the art is LIGHTER than the ground, and lay `N.G.deep` where it is darker. The
current helper is unconditional, so where a frame's art is already darker than the ground the wash
LIFTS the region it was drawn to dim. It is `assets/js/deck/**`, `daily` lane, and it is a per-run
chassis, so the durable form of this is a house primitive rather than a repair to one deck's file.

### 4. `layout_check`'S ACCENT FLOOR CANNOT BE CLEARED BY A LINE AT ANY WEIGHT, and that is undocumented

**Measured this run.** The gate counts pixels within 12 Lab units of the accent, at 216x270,
against 0.2 percent of the frame. Frame 7's accent stroke was inflated 5.0, 7.0, 9.0 and 10.5 and
the coverage read 0.0015, 0.0017, 0.0019 and then **0.0018**. It went DOWN at the heaviest weight.
A downscaled line blends with whatever it crosses and leaves the 12 Lab ball, so thickening it
past a point costs coverage rather than buying it.

**The gate therefore has a bias toward accents that are AREAS, and a frame whose honest accent is a
pen line can never satisfy it.** That may well be the right bias for this product. What is wrong is
that it is nowhere written down, so a run meets it at round 4 and pays four render cycles
rediscovering it. The bounded fix is in this lane: `layout_check` should print the measured
coverage and the direction alongside the failure, and its docstring should carry the four
measurements above. Left undone only because three is the ceiling and two shipped.

### 5. NO GATE COMPARES DOM TYPE AGAINST CANVAS-PAINTED TEXT FOR OVERLAP

Round 1 found frame 6 overprinting its own dek. The dek is DOM and the footnote is canvas, and
nothing in the suite compares the two layers. `render_report.json` records `rules: []` on every
slide, so the strike detector cannot see a canvas-drawn rule over canvas-drawn text either.

**Not built this phase, and the reason is calibration rather than difficulty.** `canvas_text.json`
is the artifact such a gate would read and it was written for the first time TODAY, so there is no
corpus to calibrate a new detector against and no way to prove it does not fire on every shipped
deck. GATE_LESSONS 16: a fixture written beside a detector agrees with it, and a real artifact is
the only thing that carries the shapes nobody thought to write down. Revisit once three or four
decks have shipped one.

### 6. A MEASUREMENT THIS RUN REPORTED THAT IS WRONG, CORRECTED HERE

The run recorded that `scripts/site/site_build.py` "prints `broke:` and exits 0", on the evidence
of a background rebuild whose `docs/` was 30 minutes stale.

**`site_build.py` cannot do that, and it was checked rather than argued.** The module's only
`broke:` is in its `__main__` handler, one line above `sys.exit(2)`. The handler above it is
`except SystemExit: raise`, and a re-raised `SystemExit("...")` prints its message bare and exits
**1**. There is no path through that file that prints `broke:` and returns zero. Both exit paths
were read and the `SystemExit` one was executed to confirm the code.

So the zero came from the SHELL, not the script: a pipeline without `pipefail`, or a `$?` read
after a `&` or a `head`, which is the same mistake this phase made once while checking gate exit
codes in this very session. **CLAUDE.md already names this: never read a runner's log to decide
whether it passed, ask for a verdict.** The correction matters more than the original finding,
because a wrong explanation is worse than none: the next phase would have gone looking for a
swallowed exception in a `human` lane file that does not contain one.

### 7. `shipped_check`'s ADAPTER LOOP DEMOTES "COULD NOT RUN" TO A NOTE

`check_run` catches every adapter exception and appends `could not run (...)` to `notes`, which
never reaches the fatal list. That is GATE_LESSONS 37's shape, and it now matters slightly more
than it did: `numeral_trace.check` raises `Unreadable` as of this phase, so a deck whose copy keys
cannot be resolved produces a note rather than a failure there. It at least NAMES itself now,
where before it produced silent false positives. Left alone because changing that loop's severity
affects every registered gate at once and needs its own measurement over all 30 decks.

### 8. PROPOSED GATE_LESSONS ENTRIES, which this lane may not write

`knowledge/shared/GATE_LESSONS.md` is `human`. These are drafted so a maintainer can paste them.

**A checker pointed at a real artifact it does not recognise answers ABSENT, which is the most
reassuring thing it can say.** `gate_status.py` named `render/render_report.json`,
`render/machine_qa.json` and `final/assemble_report.json`. A run works in `out/<date>/`, where
those paths are right. What SHIPS is a curated FLAT copy under `runs/carousel/<date>/`. Pointed at
a published deck the table printed `ABSENT, not written yet` on nine of seventeen rows and exited
0. Nothing was missing. The files were two directories from where the gate looked, and the wrong
answer wore the colour of "that phase has not run yet". `numeral_trace.run()` had carried the
fallback in its own file for weeks and the table had never learned it. **What to check: when one
artifact has two layouts, resolve it in one place and assert the two layouts of the same bytes
produce the same verdict. And keep an ABSENT case in the self-test for a file present in NEITHER,
because a fallback that answers for everything is a gate that can no longer go red.**

**A gate that cannot find its subject reports in whichever colour its inputs happen to make.**
`numeral_trace` looked a frame's citations up by the literal key `S<n>`. Carousel no. 30's build
step keyed `copy.json` on `slide-01.html`, which is a different name for the same thing, and
`copy_sync_check` did not care because its normaliser reads the digits out of any key. Here the
lookup missed on all nine frames, every frame read as citing NOTHING, and four correctly traced
numerals were reported as untraceable. **The false positives were the lucky half**: the identical
miss passes a frame outright the moment `aggregates.json` happens to authorise the same digits,
because `hay` is empty and `allowed` still answers. The colour a broken lookup produces is an
accident of the data. **What to check: a checker must be able to say "I could not find my
subject", as a third outcome with its own exit code, and a self-test has to exercise it. Counting
how many subjects were RESOLVED, and refusing when that count is short, is the cheap version.**


### 9. `reverify.py` DOES NOT CONSULT `robots.txt`, found 2026-09-21

The re-verification path fetches a source's URL without ever asking whether the host allows it.
On 2026-09-21 `public.destinyhosted.com` was found to serve a blanket disallow, the session
noticed BY HAND and did not fetch, and nothing in the machine would have stopped it. The crawl
boundary this project keeps in `knowledge/shared/SOURCES_REGISTRY.md` is therefore enforced by a
session remembering to look, on every item, every run.

**Why this lane cannot fix it and a maintainer must.** The registry is `human` owned on purpose,
and the map says why in as many words: an unattended run that can edit its own crawl boundary
does not have one. A fix that has `reverify.py` read the registry is fine and is `upgrade` lane.
A fix that has it fetch and parse `robots.txt` live is also fine. What neither may do is let the
result write back anywhere near the registry.

**One measured trap for whoever writes it.** That host's whole `robots.txt` is 25 bytes and both
directives sit on ONE LINE with no newline between them: `User-agent: * Disallow: /`. A parser
that splits on lines sees a single unrecognised directive and concludes there is no disallow,
which is the exact inverse of what the host is asking for. Python's `urllib.robotparser` is
line-oriented. Whatever is used has to be tested against that byte string specifically, and the
self-test case is the file itself.

### 10. THE ACCEPTANCE LISTS ARE PROSE, 0 of 69 on this deck

`plan_render_check` reports the ratio of acceptance items that assert something a render could
contradict. Carousel 31 scored **0 of 69**, which is the same number the 8.03 deck scored, so
nothing has moved on this since it was first measured. `SLIDE_DOSSIER_SPEC.md` already says how
to write a checkable item and it costs the writing nothing.

This is a PROMPT problem rather than a code problem: the directors write the lists, and they
write descriptions because nothing asks them for assertions. The cheapest fix is in the treatment
director's brief in Phase 9, not in the gate. The gate is already measuring it correctly and has
been ignored 31 times.

### 11. THE ARTICLE SPAN GATE A JUDGE ASKED FOR WOULD BE WRONG, and the measurement says so

An integrity judge on 2026-09-21 found a real fabrication in that day's web edition. The prose
said the notice told an owner the City may "perform the work and bill the property owner", and
c22's quote says "refer the property for abatement". A cost recovery the record never carries.
Real defect, correctly caught, fixed.

Its one sentence fix was: **add a gate asserting every `[text](cNN)` span in
`ledger/articles/*.json` is a literal substring of that claim.** DO NOT BUILD THAT GATE. It rests
on a premise about the file format that is false, and the premise came from that day's edition
being unusual rather than from the contract.

`ledger/articles/README.md` line 15 states the contract: **``[source label](c7)`` links directly
to that claim's source.** It is a LINK LABEL. Measured across every shipped edition: **86
bracketed spans, 61 of them not literal**, and they are labels doing exactly what the README
says, "county minutes archive", "press release says", "federal award abstract", "user guide",
"company announcement", "Waymo announced". The gate would go red on 29 of 31 shipped editions on
its first run, on nothing that is wrong.

**The defect it was reaching for is real and is a different shape.** It is not a span that fails
to match a claim. It is PROSE ASSERTING A CONSEQUENCE THE CLAIM DOES NOT CARRY, and it would have
been just as wrong with no brackets in the sentence at all. `absence_check` reads negatives and
`noun_trace` reads named things, and neither asks whether a stated consequence is in the source.
That is the gate worth designing, and it is harder than a substring test.

**One cheap thing IS available and is worth it on its own.** The 2026-09-21 edition happened to
use every bracket as a verbatim span, and auditing all 37 against their claims found the
fabrication plus one span with a stray leading article. A gate can't demand that convention, but
a REPORT can measure it: print how many of an edition's spans are literal and name the ones that
are close but not exact, say above 0.8 word overlap and not a match. A label like "user guide"
scores near zero and never appears. A near miss like "perform the work and bill the property
owner" against "refer the property for abatement" is what the report exists to surface.

THE GENERAL LESSON, which is why this entry is long. A judge is a reader of the artifact and not
of the contract. This one inferred a file's rule from one day's file, stated it with confidence,
and was wrong about the whole archive. Read the contract before building the gate a judge asks
for. The same run took three other findings from the same judge straight to the code, because
those were checkable and checked.

### 12. THE SCREENED PRINT AESTHETIC IS WEBP'S WORST CASE, AND IT IS COSTING WHOLE DECKS

`ship_images.py` walks a quality ladder and, if nothing on it clears the 40 dB floor, ships the
PNG instead. That fallback is correct and its docstring argues for it well. What nobody has
measured is how often it fires.

Measured 2026-09-21 across four consecutive shipped runs:

    2026-09-18   9 webp, 0 png    22 MB
    2026-09-19   9 webp, 0 png    82 MB
    2026-09-20   0 webp, 9 png   119 MB
    2026-09-21   2 webp, 7 png    97 MB

**Two of the last four decks shipped almost entirely as PNGs**, and the page a reader on a county
road has to load is the whole reason this phase exists. The common factor is a high frequency
screen: September 20th shipped a hatch at cell 6 and September 21st a stipple at cell 5. A screen
is, by construction, dense high frequency noise, which is exactly what a perceptual codec cannot
model, so the encoder spends its whole budget on the tooth and still misses the floor.

**Do not answer this by lowering the floor.** The floor is what stopped 2026-08-16 shipping two
visibly degraded slides, and `convert_one`'s docstring is right that the encoder should be asked
to work harder rather than the bar lowered. Three routes worth measuring instead:

- **Coarsen the screen.** A stipple at cell 7 with `perCell` scaled to hold the same ink coverage
  has the same tone and lower spatial frequency. Measure whether it clears 40 dB. This is the
  cheapest test and it is one render plus one encode.
- **Ask whether PSNR is the right instrument for a screened image.** A codec that moves a dot by
  one pixel is perceptually identical and scores badly, which is exactly the failure mode here.
  SSIM or a downsampled comparison at feed width may be the honest measure for this deck engine,
  and that is a gate question rather than a taste question.
- **Ship AVIF beside webp.** It handles noise better and every browser this site targets takes it.

**One measured trap.** 2026-09-21's press change made this worse, not better, and the run should
own that: gamma 0.5 with `perCell` 20 lays four times the dots of the old configuration, so the
image got noisier at exactly the moment its tonal range got fixed. The tonal fix was right and
necessary, and it had a cost nobody priced. Whatever is done here has to hold both.

### 13. THE ACCEPTANCE LISTS NEED A HARNESS, and four scoring rounds proved it rather than argued it

Entry 10 above records that carousel 31's acceptance items scored **0 of 69** on
`plan_render_check`'s own measure of items a render could contradict, and called it a prompt
problem. That was right and it was too small. What the same deck then demonstrated is the cost.

**Four scoring rounds produced four DISJOINT sets of declared-but-absent elements.** Not a
shrinking list. Four different lists, each found by reading the pixels against the plan:

    round 1   frame 1's lit and dark faces, frame 9's dais as a solid, frame 6's boards
    round 2   frame 9's podium and two of five chairs, frame 4's forearm, frame 6's curl
    round 3   frame 5's board and clip, frame 5's rake, frame 8's two figure casts
    round 4   frame 3's eight leaders, frame 2's accent ring, frame 1's and frame 3's casts

Every one of those was written in a dossier, several were written as acceptance items, and
several were called "load bearing and checkable in the render" by the dossier itself. Nothing
checked any of them. A craft judge's diagnosis at round 4 is the entry's title: this is a planning
document systematically more detailed than the drawing, with nothing in between checking they
agree, which is this repository's oldest failure shape stated in `CLAUDE.md` about four other
surfaces already.

**THE ANSWER IS NOT ANOTHER ROUND AND IT IS NOT A REDRAW.** Round 4 said so plainly and it is
worth preserving the reasoning. More rounds produce more disjoint lists at the same cost per
round. A redraw throws away the chassis, the palette, the motif and the three frames that are
genuinely good, and then reproduces the defect on new frames, because the mechanism that let it
happen is untouched either way.

**What to build: a per-frame acceptance harness that reads the PNG.** The shape is already proven
twice in this suite. `layout_check` measures a declared rect's silhouette against the frame's own
ground. `plan_render_check` now measures a declared colour's coverage in the render after the
chassis law made a source grep blind. The same move generalises:

- A dossier declares an element with a MEASURABLE assertion rather than a description. The spec
  for that already exists at `knowledge/carousel/SLIDE_DOSSIER_SPEC.md` and is ignored.
- The harness evaluates each one against the rendered PNG and fails the build on a miss.
- Start with the single item that recurs most and is cheapest to measure: **a declared lit face
  is measurably lighter than the declared shadow face of the same object.** That one item alone
  would have caught frame 1's truck in round 1, frame 9's dais in round 1, frame 8's house in
  round 3 and frame 2's housings in round 4, which is four of the sixteen misses above in one
  pass.
- The second cheapest: **a declared cast exists, runs in the deck's own cast direction, and is
  measurably darker than the ground beside it.** That is three more.

**One measured warning for whoever builds it.** A cast on this deck's ground measured L* 37.8
against 32.1 and a judge still could not see it at 432 px, so the threshold cannot be "differs
from the ground". It has to be a separation a reader gets at feed scale, which means measuring at
432 px and not at 2160, the same lesson `layout_check`'s silhouette measure already encodes.

### 14. Round 5 confirmed entry 13 independently, and that is the strongest evidence it carries

Added 2026-09-21, after the final round.

Entry 13 was written from the round 4 craft judge's diagnosis, which is one voice. Round 5 ran
three judges who could not see each other's cards, and **two of the three arrived at the same
fix without being asked for one.** One wrote that the dossiers "describe a richer world than the
renders carry" and named four declared properties false against the shipped pixels. The other
proposed, as its single sentence of advice, a gate that "samples the declared lit and shade faces
off the rendered PNG and fails the frame when their L* separation is under a stated floor,
because right now the only thing checking graded is the plan claiming it."

That is entry 13's first bullet, reached from a different frame set by a judge that had never
read it. A proposal one reviewer makes is an opinion. A proposal three independent readers
converge on across two rounds is a measurement of where the machine actually leaks.

Nothing in entry 13 changes. This entry exists so whoever picks it up knows the evidence is
three cards and not one.

### 15. `panel.py` reports a round number it derives rather than the one on the cards

Added 2026-09-21. Small, and it misleads at exactly the wrong moment.

Three judge cards each carrying `"round": 5` were combined and the verdict came back
`"rounds": 2`, with `hold_reason` reading "This is a HOLD. Keep working the deck". The median and
the hard-fail logic are correct and the ship decision was right. The round count is not, and the
HOLD wording assumes rounds remain.

It matters because `max_rounds` is 5 and the cap is what decides whether a deck under the bar
ships or gets another pass. A verdict file that says round 2 when the run is at its cap is a file
a later reader, or a later gate, could act on wrongly. The fix is to read the round off the cards
it was handed and to say "AT CAP" rather than "keep working" when that number equals
`max_rounds` from the rubric.

---

## 2026-09-21, the upgrade phase. Entry 15 built, entry 13's first slice built, and one lock

Three landed and are in `ledger/carousel/upgrades.json` with the command that proves each can go
red. What follows is the part a later session needs and a ledger entry can't carry.

### Entry 15 was not cosmetic, and what it cost is the lesson

The round count is read by `run_complete.check`, whose cap path is the only one that licenses a
deck under the bar with no hard fail. Three surfaces read that one call, and `rounds: 2` on a deck
that ran five rounds took all three down at once.

- `shipped_check`'s completion gate went red, which was the only thing holding CI
- `site_context.load_runs` delegates publication to the same call, so `docs/articles/2026-09-21/`
  was never built and the whole carousel was absent from the articles surface
- `article_check` reported 30 editions on a day that should have had 31

**Nobody would have found the second one from the error message**, because there is no error
message. A builder that omits an edition prints nothing. It was found by somebody noticing a
directory was not there.

**`rounds` now takes the larger of the log and the cards.** The argument is in `panel.py` and it
is one sentence: a log can only UNDERCOUNT, because it records what happened to be routed through
one function, and a card can only OVERCOUNT, because a number on it is a number somebody could
have typed. `believable_declared` is what a card pays to be believed, three cards from three
distinct lenses with three distinct digests, which refuses every cheap forgery.

**The door this opens closes upstream and out of this lane.** Rounds 1 to 3 were scored by agents
that never invoked `panel.py`. If Phase 15 routed every round through it the log would be the
larger number, the card fallback would never be reached, and none of this would be load bearing.
`prompts/daily_routine.md` is `human` lane. Filed as a proposal.

### Entry 13's first slice, and the two things the next slice must not repeat

Built as a SIXTH acceptance kind in `plan_render_check` rather than as a new gate, because that
file already had the resize, the L* conversion, the frame resolver and the machine-checkable
counter that `gate_status` prints in public. A second copy of any of those is the defect this
repository has closed four times elsewhere.

- **The floor is WCAG 2.1 SC 1.4.11's 3 to 1** and it had to come from outside. Entry 13's own
  measurement is what proves it: L* 37.8 against 32.1 is 1.235 to 1, a judge could not see it at
  432 px, and no rule derived from our own frames would have refused it.
- **A rect on a contour reads the contour.** Measured on this deck's frame 1, a 3 percent rect
  sitting on the truck's drawn outline reads 3.8 to 1 on a truck that has no faces at all. That
  is why the declaration is opt in and why the spec tells an author to keep the rects clear of
  the edge. **The next slice, the declared cast, has the same trap and worse**, because a cast is
  thin and a rect around one is mostly ground.
- **The prose half was measured before it was written.** 15 acceptance items in 1810 across all
  31 shipped storyboards, under one per deck, and the two on this deck are the two the judges
  found by reading pixels. Any widening of that detector should be measured the same way first,
  and the sweep is one pass over `parse_dossiers` and reproduces in seconds.

**What is NOT built, from entry 13's own list:** the declared cast that runs in the deck's own
cast direction and is measurably darker than the ground beside it. That is three more of the
sixteen misses. Three is the ceiling and a fourth would have shipped without calibration.

### A mixed png and webp ship broke two frame resolvers, and one of them by a ratio

`layout_check.find_renders` and `construction_check.check` both read
`glob(slide-*.png) or glob(slide-*.webp)`. `or` on a non-empty list never evaluates its right hand
side. Carousel 31 is the first deck to ship a mixed directory, seven png and two webp, because
`ship_images` keeps the png wherever webp misses its 40 dB floor, and **pointed at the real
shipped directory the old line returns seven of the nine frames.**

In `layout_check` two frames are silently dropped from every measurement. In `construction_check`
it is worse: `share` is a RATIO over the frames the function returns, so the deck was measured
nine-ninths on seven frames. **A count that loses its subject reports a smaller number. A ratio
that loses its subject reports a confident wrong one, and that one has no symptom at all.**

### The diagnosis this phase was handed, and why measuring it first mattered

The showrunner sent two CI findings with a cause for each, a hex-literal story and a webp story,
then retracted both: the real cause was a stale `render_report.json` in the shipped directory, and
refreshing it cleared 24 plan-vs-render problems and both layout problems with no gate touched.

The change made on the `plan_render_check` half **was reverted**, because a change whose defect
cannot be demonstrated cannot be verified. The mixed-format half **was kept**, on evidence that
stands without the story and was measured after the report was fresh.

Two defects on one frame number, and reasoning from an error message to a cause found the wrong
one. That is `CLAUDE.md`'s rule about the 403 and the empty check list, met from a third direction
in a single day, and it is worth saying plainly: **an explanation that fits the message is not the
same as an explanation that survives a measurement.**

---

# 2026-09-23, carousel no. 32. Three shipped, five proposed, and the corpus corrected one of them

Three upgrades landed, each in an already wired gate, each replayed against the defect it exists
for and each green on this run's own artifacts. What follows the three is the list this lane could
not reach, with the reason in each case.

## What the three have in common, and it is the finding

**All three are a rule this project already holds, on a surface nothing pointed the rule at.**
That sentence is written in `CLAUDE.md` about the missing hashtags, the missing progress counter
and the wrong public URL, and it is entry 39, 34 and 31 in `GATE_LESSONS.md` wearing three sets of
clothes. Here it was:

- the post's-own-year rule, enforced on `caption.txt` and on nothing the reader looks at first
- the number-word table, written for COUNTS and used by every shape including DURATIONS
- the file protocol, known to the harness and to nobody reading a slide before it rendered

None of the three needed a new idea. Each needed the rule pointed at one more surface.

## The two-line fix the corpus made, which is the part worth keeping

The render-time fetch rule swept `XMLHttpRequest` in its first cut, on the reasonable-sounding
grounds that a network call is a network call. **Replayed over the 31 shipped decks it went red on
four that drew their maps perfectly**, and carousel no. 25's own frame 8 says why in its source:

> XHR rather than fetch: Chromium refuses the Fetch API on a file:// URL whatever
> --allow-file-access-from-files says, and that flag DOES cover XHR.

XHR is the repair this project already found for this exact defect, four decks deep. A gate
banning it would have refused the fix and left only the broken route. The fixture agreed with the
detector and the corpus did not, which is `GATE_LESSONS.md` 16 arriving on schedule.

---

## PROPOSED, and why this lane could not make them

### 1. The harness should record a failed request, and the harness is out of reach

**Owner: `.claude/skills/carousel-engine/`, which is `upgrade` lane in `ownership.yaml` and
unreachable unattended, because the host prompts on every edit under `.claude/` whatever the
permission mode says.** So this is a proposal and stops, exactly as `CLAUDE.md` prescribes.

The gate shipped today is STATIC. It reads slide source and names a call it recognises, which
catches the cause that was measured and cannot catch a cause nobody has met yet. The outcome check
is one listener in the render harness:

```js
const failed = [];
page.on("requestfailed", r => failed.push({url: r.url(), why: r.failure()?.errorText}));
```

written into `render_report.json` beside `errors` and `warnings`, and read by `craft_floor` as a
hard fail. That answers the question for any cause at all: a font that 404s, an image whose path
the assets rewrite missed, a stylesheet that never arrived. **A render that reported zero errors
and zero warnings on 2026-09-23 had a request fail in it, and the browser knew.**

Note the asymmetry a session implementing this has to respect: an HTTP 404 completes as a
`requestfinished` in both Playwright and Puppeteer, so a status check is a separate assertion from
a failure listener and neither substitutes for the other.

### 2. `sources_block.py` prints the retrieved date where a claim carries no published date

Reachable, in `scripts/carousel/`, and NOT taken today because the repair regenerates
`first_comment.txt`, which is a `daily` artifact this run has already built, declared figures
against in `aggregates.json` and reviewed. Fixing the module without regenerating the file leaves
the two disagreeing, and regenerating it is the showrunner's call rather than this lane's.

The defect: today's block dates a GlobeNewswire release "September 23rd" when the document's own
URL carries `2026/09/21`. Every line of the sources block reads as though every document were
published today. The honest forms are to print `retrieved September 23rd` when only a retrieval
date is known, or to derive the published date where the URL states it and label which is which.
**A date printed with no qualifier is a claim about when a document was written.**

### 3. `ledger/carousel/artwork.json` entries carry no `ground.hex`, so the comparison window is
short and says it is not

Four of the last six entries before 2026-09-20 carry no `ground` block at all. Today's entry
declares `nearest_dE76_in_last_six: 24.54` and only TWO of the six entries behind it carry a hex
to compare against, so "the last six shipped grounds" describes a window the ledger cannot fill.
That is `GATE_LESSONS.md` 20: a true figure about the wrong set reads exactly like a true figure.

The gate belongs in `ledger_check.check_register`, which already has the machinery for it: a
`*_BINDS_AFTER` date, a NOTE for entries that predate the check and a hard fail after. Two
assertions, no threshold:

- an entry dated after the binding date carries `ground.hex` as a six digit hex
- an entry declaring `nearest_dE76_in_last_six` has six predecessors that all carry one, and where
  it does not, the finding says how many it could actually reach

**Not taken today because the failing half cannot bind yet.** Six entries carrying a hex do not
exist, the ledger is `daily` lane and append only, and backfilling a measured field into published
entries is the one operation an append only ledger exists to refuse. It binds cleanly once six
accumulate, which is four runs away.

### 4. Nothing compares a number in a chassis comment or a storyboard paragraph against the ledger

This run committed two wrong measurements and a scorer found both: the deck ground's dE76, where
the chassis and the storyboard said 14.18 and the artwork ledger said 24.54, and the screen cell,
where the storyboard said 5 and the chassis and the ledger said 6. Both were corrected. **Nothing
in the suite reads a figure out of a prose comment and asks the ledger whether it agrees.**

`ledger_check` already does this for `topics.json` against the run's computed figures, which is the
same move one surface over, and `shipped_check`'s `ledgers` adapter already reports it. The
extension is a measurement pass over the chassis's own comment block and the storyboard's prose,
keyed on the fields the artwork ledger holds. It is real work rather than a line, and it is third
in this list rather than first because both defects were caught before publication.

### 5. `reverify.py` does not consult `robots.txt`

Logged 2026-09-21, still open, recorded again because it recurred on 2026-09-23. It lives in
`scripts/` under a lane this phase does not hold, and the crawl boundary in
`knowledge/shared/SOURCES_REGISTRY.md` is `human` owned for the reason written there: a run able
to edit its own boundary does not have one. So the fetcher honouring `robots.txt` is a maintainer's
change, not this lane's.

---

## GATE_LESSONS.md entries owed, drafted here because that file is `human` lane

`knowledge/shared/**` is `human`. The brief for this phase says a gate change belongs in that file
and the ownership map says this lane may not write it, and the map wins. Three entries, ready to
paste, numbered from 78.

### 78. A table fitted to one shape was read by four, and it misreported the figure

`aggregate_check.WORDS` stopped at twenty, with a comment giving the reason: twenty is "past any
count a single deck has ever legitimately printed". That sentence was true and it was about COUNTS.
The table is used by every shape the gate has, DURATIONS included, and a duration is a calendar
span with no such ceiling. Frame 7 set "Forty nine days" and the gate reported the phrase as
`nine days`.

The cost is the one the file's own docstring argues four separate times: **a gate that misreports a
figure is worse than one that misses it.** The run could not key its declaration on the string the
frame contains, so it keyed it on a string the frame does not contain and wrote a note in its own
artifact explaining that the key was a lie.

**And the sharper half was already in reach.** "Twenty one days" read as `one days` and resolved to
a value of 1, because `twenty` WAS in the table, so the phrase matched and the wrong half of it
won.

**What to check instead.** When a lookup table carries a bound, write down which QUESTION the bound
was fitted to, then ask every consumer whether it is asking that question. A ceiling justified by
"no deck prints more than twenty of anything" says nothing about how many days are in a span,
how many megawatts are in a plant or how many counties are in a state.

### 79. The rule had a gate, and the gate was pointed at one of the two surfaces

`CLAUDE.md`: a date in the post's own year carries no year, with the site named as the one
exception. `caption_check.post_shape_problems` enforces it and is reached only from
`caption_check.run()`, which every run points at `caption.txt` alone.

So frame 7 of carousel no. 32 set "AUGUST 3RD, 2026" three times, and a dek reading "The audit was
ordered August 3rd, 2026", through two pixel review rounds and nine green gates, **while the
caption of the same post printed the same three dates correctly without the year.** Two surfaces of
one post gave two answers to a rule the run demonstrably knew, and a scorer reading the picture is
what found it.

This is the third time in nine days that `copy_sync_check` was the file that should have caught
something and could not: the en dash on 2026-09-15 for a different reason, and this. The nine
frames are the published surface with the fewest copy rules pointed at them, because every rule in
`caption_check` was written about a caption.

**What to check instead.** When a rule's gate takes a string, ask what the CALLERS pass it. A rule
enforced on one surface of a multi-surface product is a rule the product breaks on the other one.
And the test for which rules travel is the one entry 46 states: a rule that is structural travels
("a semicolon is a semicolon", a year is a year), a rule that is a judgement about a whole document
does not.

### 80. Every gate green, zero errors, zero warnings, and nothing on the canvas

A frame drew the state outline and the county mesh from
`fetch("@@ASSETS@@/geo/tx-counties.topo.json")`. The render harness opens a slide over the FILE
PROTOCOL, where Chromium refuses the Fetch API whatever `--allow-file-access-from-files` says.
Measured on a shipped slide: **384 ms, zero errors, zero warnings, empty canvas.** A rejection that
something catches and logs, or an `await` inside a handler nobody awaits, leaves no trace in any
artifact a gate reads.

`craft_floor` is the only gate that could ever notice and it notices only the extreme case, where
the frame's whole drawing came out of the fetch and measures flat. A frame that draws its type, its
furniture and its bench in code and gets only its SUBJECT from a fetch measures perfectly healthy
with the subject missing.

**What to check instead, and there are two answers rather than one.** The cause is static and cheap:
no slide may call the Fetch API while it draws, because over `file://` that is a promise nobody can
keep. The outcome needs the harness, which records `page.on("requestfailed")` into the render report
and answers for any cause at all.

**The part that generalises is what the corpus did to the rule.** The first cut swept
`XMLHttpRequest` too and went red on four shipped decks that drew their maps perfectly, because
XHR IS the workaround and that Chromium flag does cover it. A plausible rule, a fixture that
agreed with it, and only the real corpus disagreed. Entry 16, again.

### 81. `dedupe_check` was clean, and five run records in a row have named the axis it cannot see

Carousel no. 32 is the third deck in ten days built on an instrument of the same SHAPE: the Office
of the Texas Governor directing a state agency to do something about data centers. No. 24 on August
19th, no. 29 on September 19th, this one on September 23rd. `dedupe_check` returned LIKELY REPEAT
at 0.72 and it got there on keyword overlap alone, because the three fields it compares are topic,
entities and keywords, and those genuinely differ: a different agency, a different docket item, a
different act on a different date.

Three round 4 and round 5 scorers, on two different lenses, independently named the repeating thing
and none of them could point at a field. It is the INSTRUMENT. A reader who saw all three sees the
Governor's office telling an agency what to do about data centers, three times, and no combination
of topic, entity and keyword says that.

The ledger's own precedent is the sharp part. No. 7 refused a candidate at 0.70 and no. 30 refused
its strongest story of the day at 0.74, and this run overrode at 0.72 on an argument whose second
leg its own appendix later voided without the override being revisited.

**What to check instead.** A `docket.json` item already carries `decider.name` and `decider.type`.
An instrument axis is derivable from what the record holds rather than from a new field somebody
has to remember to fill: the acting body plus the kind of act. Compare it over the same 30 day
window, and when an override is argued on two legs, make the run re-read the override if either
leg is later withdrawn. This run's override survived only because nothing asked it to.

### 82. A flat declarative sentence carrying no numeral and no universal is examined by nothing

Four hard fails across this run's five scoring rounds, from three different judges, were all this
one shape. "That plant is a grid resource." "That project never joins the queue." "The plant it
buys from is a grid resource." "sought by Vantage Data Centers TX11."

Every gate in the carousel suite polices NUMERALS (`numeral_trace`, `numeral_lint`, `aggregate_check`,
`figure_bearing`) or UNIVERSALS (`quantifier_check`) or STRINGS (`copy_sync_check`, `verbatim_check`,
`label_guard`). A factual assertion carrying neither reaches a reader unexamined, and one of these
shipped through nine green gates, two full pixel review rounds and three scoring rounds.

**The second half is worse than the first and is the one to build for.** Every repair landed on ONE
copy while the same proposition survived in two or three other committed files. The grid resource
sentence was repaired on frame 8 in round 1, and in round 4 it was still live in
`ledger/articles/2026-09-23.json`, the one surface that is an article a reader opens from the site.
Seventh copy, fourth round, and it contradicted the frame it accompanies.

**What to check instead.** When a fact check refuses a proposition, grep the whole run directory
and the ledgers for the PROPOSITION rather than for the sentence the scorer quoted. `claims.json`
already carries a `rejected` block with a reason string per entry, so the refusals are machine
readable and a gate could read every published surface against them. That is a real gate and it is
not written.

### 83. A gate floor can force a frame to draw the thing another rule forbids

`layout_check` holds a frame that declares the accent to a minimum accent AREA, which exists so a
frame cannot claim an accent it never spent. Frame 7 cleared it by running the amber rule under its
marker at exactly `pitch * 28`, which made the longest amber shape on the frame the twenty eight
day span itself. That is a quantity drawn in the accent, on a deck that spent frame 4 of the same
run taking an amber bar OFF a channel for doing precisely that.

The frame could not simply shorten the rule, because the rule is most of the amber and cutting it
drops the frame under the floor, and the marker cannot make the area back without growing into the
bookmark flag an earlier round already rejected. The repair was to keep the area and break the
MEANING, by running the rule two pitches short of the origin and two past the mark so its length
encodes no count.

**The same shape appeared on frame 1 and there was no repair available.** Its dossier declares a
median band of 15 to 27 and a focal of the near set's lit flank. Measured at 432px, one connected
component holds 0.86 of every pixel over L* 30 and covers 0.37 of the frame, so the machines, the
pad and the right edge slab are one mass and the cover reads as texture. Darkening the pad is the
only tone move available and it was already made and taken back at a median of 12.9. A deeper
contact at the skids was tried this run and measured: the largest component stayed at 0.86 and the
median fell to 14.4. **The band can only be held by keeping the pad bright, and a bright pad is
what the focal competes with.**

**What to check instead.** A dossier that declares both a frame median band and a focal is
declaring two things that can contradict each other, and nothing checks that they can both be true
before the frame is drawn. The cheap version is a warning at plan time when a declared focal is a
LIT element on a frame whose band floor is within a few L* of the deck's own ground.

### 84. A held run has nowhere to put its evidence, so the policy that saves it makes CI red

The delivery policy has two branches and only one of them has a home on disk. A run that SHIPS
writes `runs/carousel/<date>/` and merges. A run that FAILS is told to "commit its evidence to
its branch and NOT merge", and the only directory the `daily` lane owns under `runs/` is
`runs/carousel/**`, which CLAUDE.md's own Layout section defines as **"shipped artifacts, merged
to main each run"**.

So on 2026-09-23 carousel no. 32 was held at 5.95 against a floor of 7.01, did the right thing,
and put its evidence in the shipped-work directory because there was nowhere else. `shipped_check`
scans that directory, refused the deck, and **the branch went red by construction.** One
`##[error]` in a 4,326 line job, one step, one problem.

**The cost is not the red.** The red is correct and the deck really is below the floor. The cost is
that the same branch carried the record work, including the fix that stops three items reporting
as ROTTEN, and `guards.yml` exits 1 on a rotten item. **A held deck took the record hostage**, and
every pull request against `main` stayed red behind it.

**Neither exit is reachable from inside a run, and that is the actual finding.** Moving the
evidence to `runs/held/<date>/` needs an `ownership.yaml` entry, and a routine widening the map
that holds it back is the one thing this repo is most explicit about. Deleting it from `runs/` is
one of the three stop-and-ask items. So the policy's failure branch **terminates in a state a
routine cannot leave**, which is the same shape as the six wedged days in the actor-stamp section:
a rule that makes an unattended run depend on something it cannot grant itself.

**The tempting fix is the wrong one and it is worth naming.** Narrowing `g_completion` so it skips
a run that has not shipped would clear the red in one line, and `shipped_check`'s own self-test
exists to stop it: *"reported {g_completion(_d)}, so lowering the rubric laundered a held deck"*.
A gate that refuses your deck today is not evidence the gate is mis-scoped.

**AND THE LEDGERS SPEND A HELD DECK'S BUDGET AS IF IT SHIPPED**, which a review bot found and
this entry had missed. `topics.json`, `artwork.json` and `captions.json` all carry an entry for
2026-09-23, so `dedupe_check` will steer the next four weeks of runs away from a topic that was
never posted, and today's entry goes further: it instructs the next run to treat a fourth Governor
directive as a repeat. A deck nobody saw is holding a thirty day exclusion against decks that could
be seen. The same held-run concept the path question needs would answer this too, and the two
should be designed together rather than one at a time.

**What to check instead.** `ownership.yaml` should grant `daily` a held-evidence path before a run
needs one, so the failure branch has a home the way the success branch does. The variety ledgers
need the same distinction: a held run's entry should record what was MADE, because the next run
still needs to know a gas yard at night was drawn, and should not spend the TOPIC exclusion,
because nothing was published to be repetitive against. The rule to generalise
from it: **when a policy has a failure branch, give the failure branch its own writable path at the
same time you write the rule.** A failure branch that has to borrow the success branch's directory
is not a failure branch, it is a success branch with worse artifacts in it.

### 85. The boundary IS machine readable, and nothing escalates a measured disallow into it

**THIS ENTRY'S FIRST VERSION HAD THE WRONG DIAGNOSIS AND IS REPLACED RATHER THAN PATCHED.** It
said a crawl boundary lives only in prose and proposed building a machine readable blocklist. That
blocklist already exists. `scripts/shared/crawl_boundary.py` parses refusal rows out of
`SOURCES_REGISTRY.md`, `shipped_check`'s `crawl boundary` gate is registered CURRENT, and it checks
every `source_url` in a run's `claims.json` against it. Five hosts are in it today, one of them
`lrl.texas.gov`, refused for **the exact reason this run's violation happened**: *"WebFetch
identifies as ClaudeBot and this host named it, which settles the research phase on its own."*
A wrong explanation here is worse than none, which is what CLAUDE.md says about the push defect,
so the wrong one is gone.

**THE REAL DEFECT, MEASURED.** Simulated with one extra row for `gov.texas.gov` against this run's
own claims file:

    with the row present   c1 c2 c3 c4 c5 c6 c7 c8 c9 c10 c11 c22  -- twelve claims, caught
    with the registry as it stands                                 -- nothing

**One row would have turned this run red at a gate CI already runs.** The registry's row for that
host still reads *"serves no robots.txt at all"* and *"Nothing is disallowed because nothing is
stated"*. That was true when it was written on 2026-08-16 and has been false since 2026-09-17.

**AND THE RUN THAT MEASURED IT DID EVERYTHING RIGHT.** On 2026-09-17 a run measured the ClaudeBot
disallow with two clients, wrote three paragraphs into `SOURCES_FIELD_LOG.md`, named the
`lrl.texas.gov` precedent explicitly, fetched nothing from the host, and said why it was not
editing the registry: *"The registry is `human` lane and carries the crawl boundary, so this run
does not touch it and writes what it saw here instead... a run that can edit its own boundary does
not have one."* **That reasoning is correct and the split should not move.** A routine that can
widen its own crawl boundary has no boundary.

So the gap is not the mechanism and not the rule. It is that **a measured disallow and an enforced
one are separated by exactly one human edit, and nothing anywhere notices when that edit has not
happened.** Six days, one unmade row, twelve claims.

**What to check instead, and it is a run's own lane rather than the registry's.** A gate that reads
the field log's measured refusals and asserts every one of them has a row in the registry, going
red while the two disagree. That widens nothing: it cannot add a host, it can only refuse to
proceed while this project's own measurement and this project's own boundary contradict each
other. The escalation stays a human edit, which is the point, and the run stops instead of
fetching.

Two smaller wants that survive from the first version:

- **The gate is post hoc.** `g_crawl_boundary` reads `claims.json`, which exists only after the
  fetching is done. It catches a violation, it does not prevent one. The research phase should ask
  `crawl_boundary.forbidden()` before a scout is handed a URL.
- **A boundary row should expire**, the way `docket_staleness`'s unreachable carve-out does, so a
  host that lifts a disallow is re-measured rather than refused forever on a stale reading.

---

## 2026-09-24, carousel no. 33, the upgrade phase. One upgrade, and a correction to two entries above

The deck was held at 6.418 against the 7.01 floor after five rounds. Three of its four hard fails
were the same shape. A figure or a universal the run inferred was printed as though the source
said it. One of the three was reachable by a gate this lane owns, and that one shipped as
`74ec7fcc`. See `ledger/carousel/upgrades.json`. The rest are below, each with the reason it is
not built here.

### 1. `reverify.py` DOES NOT CONSULT `robots.txt`, THIRD RUN IN A ROW, AND IT WAS NEVER A MAINTAINER'S FIX

Entry 9 (2026-09-21) called this `upgrade` lane. Entry 5 (2026-09-23) and this run's own run
record called it a maintainer's fix. **Both are wrong, and the second one is GATE_LESSONS 71.**
`scripts/site/reverify.py` and `scripts/shared/**` are `daily` in `ownership.yaml`. The run that
fetched four disallowed pages on 2026-09-24 owned the file that should have stopped it, and it
wrote the fix up for somebody else. Honouring a host's `robots.txt` does not edit the crawl
boundary. The registry stays `human` and nothing here asks to change that. It is the fetcher
obeying the host, and the fetcher is the run's own code.

**The exact failure case, measured 2026-09-24 against the live file.** `public.destinyhosted.com`
serves 25 bytes, `User-agent: * Disallow: /`, with no newline. Python's `urllib.robotparser`
returns `can_fetch() == True` for both `ClaudeBot` and `*` on it. **A standards-conformant parser
does not rescue it either.** RFC 9309 section 2.2 puts an `EOL` between lines, so the file is one
`user-agent` line whose value is `* Disallow: /`. Section 2.3.1.5 says "Crawlers MUST use the
parseable rules", and there are none. Only a reader that fails closed gets it right, which is the
direction `crawl_boundary.py` already states: over-refusing is the only way a boundary may be
wrong.

**The second trap is in the run's scratch reader** (`out/2026-09-24/tmp/verify.py`, line 14). An
HTML body served for `robots.txt` was replaced with the empty string, and an empty file permits
everything. RFC 9309 section 2.3.1.4 says an unreachable file means complete disallow. A 200 that
carries a block page is not a robots file and not a 4xx.

**What the fix is, and it is the daily lane's to make.** One function in `scripts/shared/`, called
by `reverify.fetch` before any request. It splits a line wherever a directive keyword follows a
value (`user-agent`, `allow`, `disallow`, `sitemap`, `crawl-delay`). It treats a non-empty file
with no parseable rule, an HTML body and a 5xx as a disallow. Its self-test is the 25 bytes above
as the file itself. A second case is the 202 byte `taylortx.new.swagit.com` file, where every line
is a comment, so it must come back PERMISSIVE. Without that case a fail-closed reader could refuse
everything and still pass.

**A MEASUREMENT THAT CORRECTS THE RUN RECORD.** The run record and the field log both say that
`taylortx.new.swagit.com` disallows this fetcher. Its `robots.txt`, fetched 2026-09-24, is 202
bytes and every line is a comment, so it disallows nothing. The destinyhosted fetches were a
violation. The swagit fetch was not one by that file. It should still be checked against the
registry. Correcting the field log is an append in the daily lane.

### 2. `reverify.py --apply` WRITES `ledger/docket.json` AT INDENT 2

`scripts/site/reverify.py` line 797 writes `json.dumps(record, indent=2, ...)`. The canonical
form is indent 1, which is what `docket_build.py` line 1849 writes. So every `--apply` rewrites
every line of the record, and this run put it back by hand. The fix is one character in the daily
lane. The test worth adding with it is a round trip: `--apply` over a record with nothing to stamp
must leave `ledger/docket.json` byte for byte unchanged. That fails on the current code, and it
catches any future writer drifting from the canonical form, not only this one.

### 3. A DECIBEL BAR GATE WAS DESIGNED AND NOT BUILT, and the reason is the part worth keeping

Frame 7 took four encodings and every one of the three bar encodings drew a margin the draft does
not give. The obvious gate is lexical. A figure whose `figures.json` key names a logarithmic unit
(`_db`, `dnl`, `sel`) must not reach a width or a height. **It catches rounds 1 and 5 and misses
round 4**, because `compute.py` derived a unitless energy ratio, `energy_cap_vs_threshold`, and
the bar read that. A gate that catches two of three encodings of the one deck it was fitted to is
GATE_LESSONS 16 and 77. Only round 4's source survives (`out/2026-09-24/tmp/build_slides.pre_f6.py`),
so it could not be replayed against all three either.

What would generalise is a contract rather than a keyword. A frame that draws two or more figures
at one scale is asserting a relation between them, and `figure_bearing`'s `data_in_art` could
require `compares: [a, b]` with `relation_from: cNN`, a claim whose own quote carries both
numerals. At the render, a frame where two figure values reach geometry sinks with no such
declaration is the finding. That is upgrade lane and a day's work. It needs fixtures from more
than one deck before it is trusted.

**A smaller defect the same frame shows.** Frame 7's dossier contradicts itself as committed.
`composition.structure` and `art.technique` still say "two bars from zero in one hue", and
`acceptance` says "no bar drawn". `panel_ready.check_plan_matches` and `plan_render_check` both
passed it. A dossier whose acceptance list refuses what its own art field declares is a plan
nobody re-read after the repair.

### 4. SKY BANDING ON FRAME 3, flagged by the craft judge in every round

The engine is `assets/js/txthree.js` and `txpost.js`, which are `human` lane. Frame 3 ships as a
PNG, so the banding is not a lossy codec artifact. It is in the render or the grade. The usual
cure is dither before 8-bit quantisation in the output pass. **This phase did not establish a
banding measurement.** A quick row-step count on the sky region did not separate frame 3 from
frame 1, and a gate built on a proxy that has not been shown to separate the defect is entry 77.
Recorded so a maintainer at the engine knows the judges asked five times.

### 5. `quantifier_check --self-test` joins the list of self-tests CI never runs

This extends the proposal at the `panel_ready.py --self-test` paragraph above. `guards.yml` names
neither file's self-test. The gate itself is wired: `shipped_check` runs it on the newest deck,
and `panel_ready` now runs it before the judges. The assertions proving it can still go red run
only when someone runs them by hand. The proposal is two lines in `.github/workflows/guards.yml`,
`human` lane.

### 6. GATE_LESSONS ENTRY OWED, drafted here because `knowledge/shared/**` is `human`

#### (unnumbered) The gate said every published surface, and the surface written in long prose was not on its list

`quantifier_check`'s docstring says it reads "EVERY PUBLISHED SURFACE AT ONCE, from one list, and
the list is the point". The list held the frames, the caption and the first comment. The web
edition, `ledger/articles/<date>.json`, is published at `/articles/<date>/`. It is the longest
prose this project writes, and it was not on the list. On 2026-09-24 a round 2 integrity judge
hard failed it for "A person enters in one sentence". The fetched draft names an operator or a
Remote Pilot in Command in eight sentences. The run record's own gate table printed the gate as
ABSENT, because no step before the panel ran it at all.

The universal was invisible for a second reason, and the second reason is the one that
generalises. It carried no set noun, no source word and no plural. It was a COUNT OF ONE, which
`aggregate_check` sets aside as a pronoun on purpose. "In one sentence" is still a figure printed
about a document, and a figure is recomputed from committed inputs. So its declaration is a sweep
of the fetched text, and the gate runs the sweep.

**What to check instead.** When a gate's docstring claims a whole class of surfaces, list the
surfaces the product publishes and diff that list against the gate's. Do it again each time a
surface is added. A gate that claims every surface and reads three is worse than one that names
its three, because the claim is what stops the next person looking. This is the shape drafted the day
before as "The rule had a gate, and the gate was pointed at one of the two surfaces", one gate over.

## 2026-09-26, carousel no. 34, the upgrade phase. Two upgrades, four proposals

The deck shipped at the round cap at 6.826. The artwork criterion stayed between 5.4 and 6.0 for
all five rounds, and every judge named the same three things in every round. Two defects were in
gates this lane owns, and both are fixed. `contact_trace` read a sentence's full stop as part of
a url. `shipped_check`'s freshness gate deleted the string literals in a frame's script, which put
CI's `shipped_check` step red on this deck. See `ledger/carousel/upgrades.json`, 2026-09-26. The
rest are below, each with the reason it is not built here.

### 1. KIT LIFT: A MODELLED TRUCK CAB INTERIOR, THE SENSOR POD TRACTOR AND THE RECORDER

**What the judges asked for, every round.** On frames 3, 6 and 7 the cab interior reads as
primitives: a torus wheel, slab seats, capsule forms, and a finned box against a blurred panel.
The craft judge's round 5 card ranks it first, "primitive cab interior", with the fix "one
modelled cab set". The run record calls it the single largest lever on the artwork score.

**What the chassis had to build because the kit lacks it.** All three are in
`assets/js/deck/2026-09-26-fortyfive.js`:

- `N.truck` (from line 123). The kit's `semi_truck` with an autonomy retrofit on top: a pod on
  each mirror arm, a roof bar with cameras and a lidar puck, lit headlamps with real spot lights,
  and amber markers. It is marked ILLUSTRATIVE, since no company publishes a drawing to check.
- `N.cab` (from line 179). A cab set, because the kit's tractor is a solid body and its glass
  can't show a seat. It has a windshield frame, doors, a bunk curtain, a dash with a cluster, two
  pleated seats with bolsters and headrests, a raked wheel on its column, pedals, a dome lamp and
  a seated observer made by lowering a standing kit person.
- `N.recorder` (from line 256). The recording device, drawn to illustrate.

**The proposal.** Lift a `semi_cab_interior` into `assets/js/kit/vehicles.js` or `interior.js`.
It should share the exterior `semi_truck`'s dimensions, so the same tractor can be shot outside
and inside. Build the wheel as a real rim with spokes and a hub, not a torus. Give the seats a
cushion with rounded edges from `TXT.roundedBox`, not slabs. Add a dash with vents and gauge
bezels, and a seated pose in `people.js`, because lowering a standing figure through the seat is
what the craft judge read as a mannequin. The sensor pod retrofit belongs as an option on
`semi_truck` (`{ autonomy: true }`). The recorder belongs in `interior.js` beside `monitor` and
`laptop`. **This is a maintainer's lift**, because `assets/js/kit/**` is not `upgrade` lane. The
three factories above are working references with their dimensions written in, so the lift
starts from something that already rendered in nine frames.

**LIFTED BY A MAINTAINER, 2026-09-26, into `assets/js/kit/vehicles.js`.** `semi_cab_interior`
(a set to stand a camera in: the hood through a clear one piece windshield, a binnacle with two
large and four small gauges, a centre stack with rocker switches and the two air brake valves, a
three spoke wheel on a raked column, air ride seats in pleated cloth with vinyl bolsters, door
panels, west coast mirrors, the overhead console and the sleeper curtain; it keeps its origin and
publishes `userData.attach.eye` and the rest for placing a camera), `semi_truck`'s `sensors` option
(`pods`, `roof` or `full`: aero sensor pods in place of the mirrors, a roof sensor bar with a
spinning lidar, bumper radar) and `event_recorder`. `examples/kit/cab-proof.webp` is the cab from
behind the seats, the driver's seat, the tractor with `sensors: 'full'` and the recorder. The first
interior proof found that the kit's glass is an exterior's opaque tinted pane and that `sideWindow`
fills an opening from inside, so the cab carries its own clear glass and gasket rings. Since the same
day `assets/js/kit/**` is `upgrade` lane, so the next model a chassis has to build is lifted by the
retro rather than written up here.

### 2. THE HORIZON STEP, MEASURED ON THE SHIPPED FRAMES, AND WHERE IN THE ENGINE IT COMES FROM

Every judge named a band where the ground meets the fog. It read as sea on frames 1, 3 and 9 and
as a slab seam on 4, 5 and 8. **Measured 2026-09-26 on the shipped webp files at 2160 by 2700**,
Rec. 709 luma of one pixel column, sampled every 16 rows:

- Frame 3, column 1080. The sky rises to 204 at row 1603. In the next 32 rows the ground below
  it drops to 142 and then 106. That frame uses the full declared fog density.
- Frame 8, column 240. The sky rises to 177 at row 1267, and the ground drops to 120, 96 and 78
  over the next 48 rows. That frame set its fog to 0.4 of the declared density.

**The reason in the engine, by reading `assets/js/txthree.js`.** `TXT.sky` sets the fog to
`W.haze`, one constant colour. `SKY_FRAG` paints the sky just above the horizon as
`mix(horizon, haze, 0.8)` plus `sun * horizonGlow * toward^3`. That second term depends on
direction. So a fully fogged ground can only ever reach `haze`, and the sky just above it is
brighter by the glow term wherever the camera looks toward the sun. The step is built into the
design. For this deck's tuned world, in linear light, the luminance ratio of the sky at the
horizon to the fog is 0.91 facing away from the sun and 1.12 facing it. For the stock `blueHour`
preset the same ratio runs from 0.90 to 2.29. Any frame that sits short of full fog adds to that,
since a partly fogged ground is darker still.

**The standard fix, from the frontier scan.** Give the fog the sky's own colour in the view
direction, so a fully hazed ground comes out as exactly the sky behind it. The three.js forum's
answer is to run the sky function inside the fog chunk (`onBeforeCompile` on the ground's
material, or `ShaderChunk.fog_fragment`) and compute the fog colour per fragment from the view
direction (discourse.threejs.org/t/matching-fog-color-with-the-sky-shader/52018). **This is a
maintainer's change**, since `txthree.js` is not `upgrade` lane.

**The gate that could follow, and why it is not built here.** The measurement above needs the
horizon row, and only the frame's camera knows it. A pixel proxy that guesses the row from the
steepest gradient is the kind of craft signal GATE_LESSONS 77 warns about. Once the engine
publishes each frame's camera, as in item 3, `depth_floor` or a sibling can sample the luma a
few rows above and below the true horizon row and fail a step over the WCAG 3.0 to 1 non-text
contrast ratio. That is an external number, and a seam a reader reads as an edge is exactly the
non-text contrast that standard measures.

**FIXED BY A MAINTAINER, 2026-09-26, in `txthree.js`.** The measurement above had one of the two
causes. The fog was also never tone mapped: three.js mixes fog in after tone mapping and colour
space, so `fogColor` landed raw beside a dome tone mapped at the frame's exposure, and frame 8's
+0.4 exposure widened the gap. `installSkyFog` now mixes every fogged material toward the sky's own
horizon colour in its view direction through the same tone curve, and the ground (`TX_GROUND`, set
by `TXT.ground`) fades fully into it as its ray grazes the line over `horizonFade` radians. The dome
below the line stands in for ground fogged at the distance its ray would meet it, which closed a
second band at the far plane's clip line on frame 5 (row 226, a step of 21 in luma, now 1).
Re-rendered from no. 34's own frames: frame 8 at column 1080 went from sky 191 over ground 133 to
185 over 166, and the worst 12-row step there from 63 to 31. `examples/world-proof/horizon.webp` is
frames 3 and 8, each before then after.

### 3. THE DECLARED KEY BACKLIT THE HERO FOR THREE ROUNDS, AND NO GATE CAN SEE A CAMERA

The chassis declared its key at azimuth -160. On frames 1, 4, 5 and 8 that lit the white tractor
from behind, and all three judges named the navy hero for three rounds before it moved to 25. The
run added the instinct `relight-the-hero-before-the-frames`. On 2026-09-24 the judges named a
related fault on frame 5: casts ran right and back while the warm horizon glow sat at frame
right. That makes two decks in a row where the key's direction and the camera disagreed.

**Why this lane can't build the check.** It needs each frame's camera position and target beside
the declared light, and neither is written anywhere a gate can read. The camera is a local
variable inside each frame's module. The deck's light is on `window.TXDECK`, but nothing records
the camera. Parsing camera calls out of free JavaScript is GATE_LESSONS 27's mis-parse waiting
to happen.

**The proposal, in two halves, both a maintainer's.** First, `TXT.frame` (in `txthree.js`)
should publish `{from, look, fov}` to `window.__txCamera`, and the render harness should copy it
into `render_report.json` per slide. Second, with that in place, a check in `deck_chassis.py`
(upgrade lane) takes the angle between the key's azimuth and the camera's azimuth as seen from the
look point. It flags any frame where that angle exceeds 90 degrees, meaning the lit side faces
away from the camera, unless the dossier declares the frame a silhouette or a rim-lit shot. The
90 is not tuned: it is the point where the lit hemisphere leaves the camera's side. Three-point
lighting practice puts the key 15 to 70 degrees off the camera axis, most often 45
(videomaker.com, three-point lighting). Its self-test replays the -160 declaration against frame
1's camera.

### 4. `reverify.py`, TWICE MORE, AND BOTH ARE THE DAILY LANE'S

Both of these are in `ownership.yaml` as `daily`, so the run that hit them owns the fix. That is
GATE_LESSONS 71, and the 2026-09-24 section above says the same.

- **Indent 2, second run in a row.** Item 2 of the 2026-09-24 section above named line 797
  (`json.dumps(record, indent=2, ...)`). The file is unchanged, and this run hit it again. The
  canonical form is `indent=1, ensure_ascii=False`, which `docket_build.py` line 1849 writes. The
  test is still the round trip: `--apply` over a record with nothing to stamp must leave
  `ledger/docket.json` byte for byte unchanged.
- **A bot challenge read as a missing page.** `federalregister.gov`'s full text endpoint answered
  with a redirect to a bot challenge. `reverify.fetch` followed it, got a 200 page without the
  quote, and reported the claim MISSING. The run moved tx-2026-0144 and 0145 to govinfo.gov to get
  around it. A redirect that ends on a different host, or on a challenge page, is a page that did
  not answer. It is UNREACHABLE (line 27's definition), not a page where the quote is gone. The
  self-test case is a fake server that redirects the claim's url to `/challenge` and serves a 200
  there. It must come back UNREACHABLE, and today it comes back MISSING.

### 5. GATE_LESSONS ENTRY OWED, drafted here because `knowledge/shared/**` is `human`

#### (unnumbered) A tokenizer took the sentence's full stop, and the run reworded the frame around it

`contact_trace.py`'s host pattern takes a path up to the next whitespace or quote. On 2026-09-26
frame 9 said "Its address txmccs.txdmv.gov/truckstop.", the token came out with the full stop on
it, and no claim carries a url ending in a full stop. The gate reported an address that TxDMV
itself publishes (claim c36) as one the run had invented. The run reworded the frame so the url
was followed by a space, and the gate went green. **That fixed the frame and left the gate
wrong.** It would have fired again the next time a url ended a sentence, and the reword is
GATE_LESSONS 24's shape: a workaround that ends up defended as correct.

**What to check instead.** When a gate extracts a token from prose, take the boundary rule from
a published grammar rather than a regular expression's default. The GitHub Flavored Markdown
spec's extended autolink rules say exactly which trailing punctuation is not part of a url, and
that is now the rule. When a run rewords correct copy to satisfy a gate, write down the reword as
a defect in the gate, in the same run.

**A looseness in the same gate, found while fixing it and NOT fixed here, so the bound holds.**
A token passes when it is a SUBSTRING of the claims text. So a truncated address passes whenever
it is a prefix of a cited one: `txmccs.txdmv.gov/truck` would pass against
`https://txmccs.txdmv.gov/truckstop`. The fix is to require the match to end at a boundary in the
claims text: the end, whitespace, a quote, `/`, `?` or `#`. It needs its own corpus sweep before
it can be trusted, and it is a separate behaviour, so it is a separate upgrade.

#### (unnumbered) A tag strip deleted a frame's labels, and the gate called the correct source stale

`shipped_check`'s freshness gate flattened each slide's source with one regular expression,
`<[^>]+>`, and then looked for every display string `copy.json` records. Carousel no. 34's frames
8 and 9 set their labels from JavaScript, and their scripts carry a `<` in a loop condition and a
`>` in an arrow function. The strip read everything between the two as one tag. It deleted six
string literals that are plainly in the source, and it reported that "the shipped source is not
the deck beside it". CI's `shipped_check` step would have gone red on a correct deck. This is
GATE_LESSONS 27's shape, a gate mis-parsing its own input and inventing a convincing failure. The
2026-09-19 `&nbsp;` repair to the same line was the same shape one character class over.

**What to check instead.** When a gate reads a file with more than one language in it, split the
languages before applying either one's grammar. Then prove the split can't become a way to pass:
a string that sits only in a comment must still fail. The old strip let that through by accident,
and the new code refuses it.

### 6. TWO CI REDS ON THIS RUN THAT ARE THE DAILY LANE'S, found while verifying the upgrades

Both still stand after this phase's changes. Both are artifacts under `runs/carousel/2026-09-26/`,
which is `daily` lane.

- **`shipped_check` (the CI step): frame 2's scale label is composed at runtime.**
  `slides/slide-02.html` line 110 builds `miles + " MILES, KODIAK'S FIGURE"`, and `copy.json`
  records "219 MILES, KODIAK'S FIGURE". The gate can't tell a fresh 219 from a stale 240 it can't
  see, so it stays a finding on purpose, and the self-test pins that. The frame's own `h1` on line
  34 already carries its figure written into the source. If the scale label is written the same
  way, the gate reads it.
- **`shipped_check --self-test` (the CI step): the newest deck has no `measurements.json`.**
  The self-test asserts that every registered gate reaches the newest deck, and `measured figures`
  returns not applicable without that file. This is red at HEAD, before this phase changed
  anything. `runs/carousel/2026-09-24/measure.py` computes the file from the shipped frames and
  is the pattern to follow.

---

## 2026-09-27, carousel no. 35, the upgrade phase. One upgrade, four proposals

The craft card's ranked artwork defects, round 4: F5 orange strip and void, F9 head behind the dek
with a blown cool patch, F8 empty lower half, F3 and F7 black monolith columns and a mannequin face,
F6 dark band. The hero model's own defects, named by the judges across the rounds, were the roof
reading as a flat black slab with no shingle read or rim, and the wall packs reading as specks until
every frame added a pool on the walk.

### 1. KIT LIFT: `garden_apartment` INTO `assets/js/kit/homes.js`, AT THE NAMED FIX (done)

The chassis built the building because the kit had no apartment. It is lifted into the homes
family with the roof rebuilt through that family's own `gableRoof`: the laminated shingle texture
in a seeded weathered tone (the palette less its near-black), a ridge cap, painted fascia, rake
boards, K-style gutters and downspouts, a mill-finish drip edge on the eaves and the rakes (new
`drip` option on `eaveTrim` and `gableRoof`, which every house leaves unset so no house changes),
siding gable walls with a louvred vent, and turbine vents. The pool on the walk under a lit core is
built in at the value every frame converged on, and the wall pack is a housing with a lens. The
model centres its own footprint so its published coordinates stay true.

Proof, all under `out/2026-09-27/tmp/kitproof/` because `examples/kit/**` is `human` lane and this
phase can't commit a proof image there: `examples/kit/build.py` pages at `goldenHour` and
`blueHour`, rendered through the carousel engine with no errors, and frames 1 and 4 of no. 35
re-rendered from the committed slides with the kit model in place of the chassis's.
`compare_f1.png` is frame 1's building before and after. `examples/kit/sizes.py` reports 98 of 98
models at their declared size, centred. **A maintainer could copy `compare_f1.png` to
`examples/kit/apartment-proof.webp`**, the way `cab-proof.webp` records the last lift.

**What a re-render of no. 35 now does.** The chassis's `installKit` returns early when the kit
already defines the model, so any re-render of that deck from `main` draws the kit's building. Its
options are all honoured, so every frame composes as it did. The roof is the part that changes.

### 2. THE PERSON STILL READS AS A MANNEQUIN, AND THE CAUSE IS NOT YET ISOLATED (proposal)

F3, F7 and F9 named a mannequin with an unmodelled orange face. **Measured on the shipped frame 3
webp at 2160 by 2700:** the figure stands about 620 px tall (rows near 1655 to 2275, columns near
1430 to 1620) and the face is about 70 px, so this is not a feature lost under a pixel. Read at full
size (`out/2026-09-27/tmp/kitproof/f3_person.png`): the face is one flat orange value with the eye
sockets as two dark marks and no sclera catching light, the hair is close to the skin's value at
the crown, the hands carry the same flat orange as the face, and the neck reads long.
`people.js` does sculpt sockets, nose, lips, lids, iris and brows, so the geometry exists and
something between it and the frame is flattening it. The candidates, none of them tested: a single
sodium key is nearly monochromatic and removes the hue differences the face tint carries; the skin
material's sheen (`0xff9f86`, 0.25) adds a warm lift over the whole face under a warm key; and the
sclera is small and unlit at this distance.

It was not changed in this phase because none of those is proven, and a change to the kit's one
person touches every frame that uses it. **The next step is a measurement, not an edit:** render
`person` through `examples/kit/build.py` under `nightSodium` and under `goldenHour`, crop the head
at the deck's own 70 px, and change one thing at a time (sheen off, a cool fill, a darker hair
default). Whichever variable makes the face stop reading as a mask is the kit fix, and it goes
into `people.js` with that crop as its proof.

### 3. F5, THE COUNT FRAME'S VOID, IS COMPOSITION AND A MISSING KIT TILE, NOT AN ENGINE GAP

The frame calls `TXT.sky`, `TXT.ground` and `TXT.weather`, so it stands in the engine's world. The
void came from three choices in the frame. It set its fog to `0.00008` against a 30 km ground, so
the plain ran to a hard horizon line. It lit only the clusters, a lot lamp and a row light per cluster over each building's pad. And nothing stood
between the clusters, so the ground between the pools was the night ground, which is near black. A
real overhead of suburban Texas at night is streets, lamps, trees and roofs between the complexes.

**The kit gap this points to is the upgrade lane's own, and it is the candidate for the next lift.**
A `suburb_block` model in `landscape.js` would supply that ground cover: a street grid with curbs,
streetlight heads, a lit window scatter on low roofs and tree crowns, instanced, at true scale. It
was not built here because it is a new model rather than a lift of one a chassis already made, and
that is more than one bounded upgrade. No engine change is needed for it.

### 4. `layout_check`'s ACCENT WARNING ON FRAMES 1, 3 AND 7 IS CORRECT, AND THE FIX IS IN THE PLAN

The dossiers declared the cool storefront as the accent on frames 1, 3 and 7. `layout_check` measured
0.0002, 0.0000 and 0.0000 of each frame within 12 Lab units of the hex, at thumb scale. The
storefront is a few dozen pixels at 2160 wide, and at 216 by 270 the box filter mixes it with the
dark wall around it, so no thumb pixel lands near the hex. **That is what a reader in the feed
receives, so the gate is measuring the right thing and must not be loosened.** A storefront that
small is not an accent in the feed.

The plan-side fix: when the accent is a small far element, the dossier says `accent: none` for that
frame, or the frame brings the element close enough to hold at thumb scale. A diagnostic that would
help, without changing any line of the gate: report the same coverage measured at full size beside
the thumb figure, so a director can see "present at full size, lost at thumb" and knows the fix is
scale rather than colour. Its self-test case is a frame whose accent patch is 4 px square at full
size. It must report nonzero at full size and zero at thumb, and the warning must still fire.

### 5. `reverify.py --apply` WRITES THE RECORD AT INDENT 2, THIRD RUN IN A ROW (daily lane)

Unchanged from item 2 of the 2026-09-24 section and item 4 of the 2026-09-26 one:
`scripts/site/reverify.py` line 797 still writes `json.dumps(record, indent=2, ensure_ascii=False)`,
the canonical form is `indent=1`, and this run put the record back by hand again. Line 485 writes
another file at indent 2 and is not the record. **Three runs have now paid for a one-character fix
in the daily lane, which owns it, so the run that next calls `--apply` should make it** with the
round trip test: `--apply` over a record with nothing to stamp leaves `ledger/docket.json` byte for
byte unchanged.

## 2026-09-27, PR 379, the owner's banned words. One proposal, for a maintainer at a keyboard

### `render.py` records no lettering the kit strokes as paths, so the word ban can't read it

`scripts/carousel/word_ban.py` reads every string the render report says a slide printed. That
covers the DOM text nodes, text the design marked decorative, and canvas `fillText` and
`strokeText` calls. The 3D kit draws one thing as geometry instead, the town name a water tower
paints on its tank, through `strokeText` in `assets/js/kit/industry.js`, a block font whose
default word is TEXAS. The kit does that on purpose, so qa.py's raster text warning doesn't fire
on art. The price is that no gate reads the word. Codex found it on PR 379.

The fix is three small changes. The second is under `.claude/`, which is why it is written down
here rather than made in that pull request.

1. `assets/js/kit/industry.js`, in `strokeText`. Record the word the helper paints, with
   `(window.__txVectorText = window.__txVectorText || []).push(String(txt))`.
2. `.claude/skills/carousel-engine/render.py`, beside the `out.canvas_text` block. Copy
   `window.__txVectorText` into `out.vector_text`, deduplicated the way canvas text already is.
   qa.py must not read it, because the point of the block font is that art lettering raises no
   raster text warning.
3. `scripts/carousel/word_ban.py`, in `rendered()`. Read `vector_text` beside `text_nodes` and
   `canvas_text`, and add a self-test case of a water tower named PATTERN.

Until then a water tower's name is the director's choice, and the gate's docstring says so.

### `render.py` keeps 320 characters of each string, and the word ban fails closed past that

`render.py` cuts every text node and canvas string at `TEXT_WINDOW`, 320 characters, and
`copy_sync_check` compares at the same window. A banned word past character 320 of one element
is on the slide and in no report. None of the 3,136 text nodes in the 35 shipped decks has
reached the window, so `word_ban.py` fails closed on a string that does, and tells the run to
split or shorten it (Codex, PR 379). The real fix sits in the same file as the one above: record
each string's full text in a field the gates read, `full` say, keep `text` at the window for the
gates that compare on it, and have `word_ban.rendered()` read `full` when it is there.

- **render.py's canvas text cap is silent.** The capture hook stops at 500 calls, duplicates
  included, and writes no marker, so a label drawn after 500 other calls never reaches
  `word_ban`. Fix: dedupe inside the hook before counting, and write `canvas_text_dropped`, the
  number of calls past the cap, into each slide's record. `word_ban.rendered()` then fails
  closed when it is above zero, with a self-test slide whose report sets it (Codex, PR 379).

## 2026-09-28, carousel no. 36 "The Watchtower", the upgrade phase. Two kit upgrades, three proposals

The round 5 craft card's ranked artwork defects, verbatim and repeated from round 3: "Frame 6's 33
heads read as a comb of tiny T shapes, not as cameras", "the camera heads are box primitives at
detail scale" (frame 3), and "The mesa is textured in stretched horizontal terraced striations on
frames 1, 2, 3, 6, 7 and 9, and it reads as a render artifact at full size" / "stair-step banding in
its strata and a hard jagged cutoff at its right end". The kit's `utility_pole` failed at detail
scale in rounds 1 to 3 and frame 2 was recomposed twice around it.

### 1. KIT LIFT: `wildfire_camera_station` INTO `power.js` AND `pipe_rail_fence` INTO `rural.js`, AT THE NAMED FIX (done)

The chassis head was a short box under a flat plate on a tall thin U yoke: a T from the side, a
mailbox with a dark rectangle from the front. The kit head is a long housing (0.48 m by 0.15 m,
about three to one), a sunshield hood on standoffs with skirts down both sides overhanging the face,
a round window with a lens behind the glass (a dark recess, a lens barrel, a domed element, a
chrome retaining ring that catches the sky, a clear cover), seated on a saddle over a pan drum with
short cradle arms to the tilt axis. The pivot hubs are in the housing's white because a dark hub
read as a second, sideways lens. `userData.lenses` now applies tilt as well as pan. The station,
the mast, the enclosure and the options are the chassis's. The fence comes across as it shipped,
because no judge named it. The declared size moved to `[2, 13, 1.1]` by `sizes.py --fix`.

Proof, under `out/2026-09-28/tmp/kitlift/` (scratch, see proposal 5): `heads/render/slide-01.png`
(four loose heads at frame 6's pan and three others, stormFront) and `slide-02.png` (one head
close), `station/render/slide-02.png` (the station with a 1.75 m person), `insitu/slide-03.png`
and `insitu2/slide-01.png` (no. 36's frames 3 and 1 re-rendered from the committed slides with the
kit model), `f6_compare.png` (frame 6's row before and after).

**What the lift does NOT fix: frame 6.** Read at full size the new heads are housings with hoods,
not T shapes, and the row still reads as one bar, because the frame spaces 33 heads closer than a
head is long and turns them side on, so each hood runs into the next. That is composition. A row
of counted objects needs a gap between them wider than the object's own shadow line, or a three
quarter turn so each lens shows. It goes to the next count frame's dossier, not to the kit.

**What a re-render of no. 36 now does.** The chassis's `installKit` returns early when the kit
defines `wildfire_camera_station`, so it defines neither of its two models and both come from the
kit. Every option is honoured and both userData shapes are kept, so every frame composes as it did.
The heads change, and frame 3's leader dots land on the new lens centre.

### 2. THE MESA'S STRIATION WAS THE KIT MODEL'S OWN, AND IS FIXED IN `landscape.js` (done)

Three causes, all in `landscape.js`, none in the engine:
- `strataTex` drew beds of 4 by 48 noise cells over a 70 m by 24 m tile, 17.5 m long and 0.5 m tall,
  under a pixel at the 1 to 8 km the model is placed at, so the map aliased into hairline terraces.
  Now 6 by 16 cells, 11.7 m by 1.5 m.
- Every vertex was mapped by height, the talus included, so the strata lay across a slope of about
  three to one as contour terraces, and the top was mapped by angle, so it fanned from its centre.
  Now the UVs are set per triangle by the surface it is on: the top in plan, the cliff along the
  rim and up, the talus along the rim and down the slope, where the same map reads as rills. The rim
  is measured by its own arclength, so there is no seam where the angle wraps. Normals are computed
  before the split, so shading stays smooth across it.
- The rim jitter was `nB(th * 40)`, one and a half columns per cell, which is the stair-step rim on
  frame 1, and neither it nor the gully noise nor the height jitter was periodic, so all three
  jumped at th = 0, the right hand end of a mesa seen from the south. All three now run round the
  rim on `cos` and `sin`, at a frequency the 384 columns sample, and the height jitter fades out
  over the last 6 m so the foot no longer zigzags across the ground.

Proof: `mesa_before/` and `mesa_after/` (the deck's own call at stormFront, and the default at
goldenHour), `mesa_compare.png`, `mesa2_compare.png`, and `f1_mesa_compare.png` (frame 1's mesa
before and after, where the stair-step rim is gone). **Still there and not fixed:** the default
mesa's talus foot is ragged against the ground at goldenHour, before and after, because the thin
foot takes the far material's own aerial haze and reads lighter than the ground it meets. The
fix is a foot that blends into the ground colour, which is a design change and more than this phase.

### 3. ENGINE: THE `stormFront` PRESET'S FOG CLOSES THE PLAIN AT ABOUT 150 M (proposal, `txthree.js` is `human`)

`TXT.worlds.stormFront` carries `fogDensity: 0.0065` with `FogExp2`. Computed from the engine's own
fog factor, `1 - exp(-(d * density)^2)`: 0.6135 fogged at 150 m and 0.9777 at 300 m. The critics'
second round on no. 36 named it: "the preset's fog closed the plain into a white wall", and every
mesa placed kilometres out vanished. The chassis declared `fogDensity: 0.0028` and
`envIntensity: 0.75` (the preset's is 0.45, which left every white housing taupe) and the deck
shipped on those. At 0.0028 the same formula gives 0.1617 at 150 m and 0.5062 at 300 m.
`nightSodium` at the same 0.0065 is a night world where a short view is right, so the fix is the one
preset, not the family. **For a maintainer:** set `stormFront.fogDensity` to the value no. 36 shipped
(0.0028) and `envIntensity` to 0.75, render `examples/kit/build.py --world stormFront` and one
exterior frame of no. 36 against it, and read the plain and the mesa. The run's instinct
`measure-the-preset-fog-before-placing-distance` is the workaround until then.

### 4. KIT `utility_pole` AT DETAIL SCALE (proposal in lane, not built this run)

Named in rounds 1 to 3 of no. 36: "a flat slab trunk with full-height streaks, stacked-disc
insulators, a black cone at the crossarm end". Read in `power.js`: `poleTex` paints every check as
`fillRect(x, 0, w, N)`, a streak the full height of the tile, 1 to 4 px wide on a 256 px tile, so a
pole seen close is striped top to bottom like a board. The grey pin insulators are a stack of
identical discs from `pinInsulator`, where a porcelain pin type has a skirted bell with drip sheds.
The black cone is most likely the fuse tube on the cutout (`M.paint(0x3b3632)`, a 14 mm bar) seen
end on. None of these was re-rendered this run, so the diagnosis is from the code and not proven.
**Next step:** render `utility_pole` through `examples/kit/build.py` with a hero camera at 3 m, read
it at full size, then fix `poleTex` (short checks of random length, a lengthwise grain) and the pin
insulator profile with that crop as the proof.

### 5. THE PROOF IMAGES DIE WITH THE CONTAINER (proposal, `examples/kit/**` is `human`)

Same as 2026-09-27 item 1. A maintainer could copy `out/2026-09-28/tmp/kitlift/f1_mesa_compare.png`
and `heads/render/slide-01.png` into `examples/kit/` as WebP, beside `cab-proof.webp`.

## 2026-09-29, carousel of El Paso Electric's McCloud facility (tx-2026-0193), the upgrade phase. One kit upgrade, five proposals

**Engine and registry: nothing this run needs `txthree.js` or `txkit.js`.** No ranked artwork
defect was traced to either, so there is no engine heading for the email. The one candidate is
frame 9's "no sun or glow" (craft, round 5). The declared sun sits at el 9 and the frame's ridge
crest, at `peak: 820` and 5.6 km, stands about 8 degrees high, so the disc is most likely behind
the ridge. That is composition until a render with the ridge removed says otherwise.

The round 5 cards rank four artwork defects:
1. Frames 7 and 8, the turn: "a thin flat strip under a dead sky band with no post shadows"
   (craft), "a flat stage with cardboard panels and little shadow" (integrity), named from round 4.
   The named fix: "one low three quarter camera down the fence with the red bridge panels large in
   the foreground and post shadows raking the caliche".
2. "the mannequin on 1 and 2" (craft, rounds 3, 4 and 5).
3. The genset enclosures: "no visible grime on 6" (craft r5), "the genset models simple"
   (integrity r5), "a flat brown box without raking light" (craft r1).
4. Frame 9's ridge: "an oversized jagged mesh with glints" (r1), "a spiky black mass" (r2), "a
   heavy band with a ground seam" (r4).

### 1. KIT LIFT: `modular_gas_genset`, `padmount_transformer` AND `genset_block` INTO `power.js`, WEATHERED (done)

Defect 1's fix is a CAMERA, and a camera belongs in a frame, not the kit (see item 3 for its model
half). Defect 3 is the top ranked one whose fix is a model, so it is the one lifted. The chassis
gave every panel a single flat `K.mat` paint, and `TXT.weather` at grime 0.55 on frame 6 did not
read. The kit's version paints one ATLAS per colour (`wxSkin`) and maps every enclosure panel onto
it by where the panel sits on the box (`wxUV`, after baking). So a mark lands where it would in life:
caliche dust banked up the base with splash above it, grime streaks falling from under each louvre
and off the drip edge, rust weeping at the seams, each panel its own fade, the upper faces chalked,
the roof dusted and sooted round the stack. A roughness map painted with the same strokes makes the
dust matte against the paint's sheen. Three seeded variants per colour, so a block of five is not
five copies. The silencer gets straps and dished heads, the stack a flange, a propped rain cap and
a heat tint sooted at the mouth. Each model bakes to one mesh per material.

Two chassis defects surfaced when the proof was read at full size, and both are fixed in the lift:
- **The panel ribs at x -2.35 and -0.95 stood INSIDE both intake louvres.** The shipped frame 6
  shows each one as a dashed light bar through the louvre. The ribs are now at -2.8, -1.2, 0.31 and
  2.85, clear of every louvre and door (`MGG_RIBS`).
- A black door reveal printed as a hard outline, the "hard black seam" the judges named on frame 5.
  The reveal is the paint in shade (0.4 of the paint colour), 1 cm wide.

Proof, under `out/2026-09-29/tmp/upgrade/` (scratch, see item 5): `kit/render/slide-01.png` to
`slide-04.png` (the lineup with a 1.75 m person, then each model, caliche, goldenHour),
`crop-side.png` (the louvres, doors and dust at full resolution), and frames 6 and 2 of this deck
re-rendered from the committed slides with the kit model (`f6/render/`, `f2/render/`,
`compare-f6.png`, `compare-f2.png`). `examples/kit/sizes.py`: 103 of 103 models declare the size
they build, centred. The declared sizes are now the measured ones.

**What a re-render of this deck now does.** The chassis's `installKit` returns early when the kit
defines `modular_gas_genset`, so all three models come from the kit. Every option and every
userData field (`stackTop`, `gasInlet`, `cableOut`, `hvOut`, `units`, `transformer`) is kept, so
every frame composes as it did. **`MC.yard`'s far instanced units are the chassis's own boxes and
are NOT weathered**, which leaves the "toy grid" at the yard scale. A yard helper in the kit would
own that. It is the next item for a deck that stands hundreds of units on one frame.

### 2. `reverify.py` FETCHES A HOST THE ITEM ITSELF RECORDS AS A ROBOTS BOUNDARY (proposal, `scripts/site/reverify.py` is `daily`)

On 2026-09-29 re-verification fetched `www.newschannel10.com` (tx-2026-0046) and
`public.destinyhosted.com` (tx-2026-0168). Each item's own `unreachable` block names that host with
`"boundary": "robots"`, re-measured 2026-09-28. The run withdrew four stamps (tx-2026-0046, 0168,
0169, 0170). `check()` builds `by_url` from every claim's `source_url` and fetches each one. It
never reads `item["unreachable"]`. **The fix:** before fetching, skip any claim whose host is named
in `item["unreachable"]["hosts"]` with `boundary == "robots"`, and report it as a new state
(`BOUNDARY`) that `apply()` treats like `UNREACHABLE` for stamping, so the item is still not stamped.
The fix removes the fetch and changes no verdict. **Its self-test:** an item whose claim host is in
its own robots block must be fetched zero times (the existing `counting` opener counts), must land
as `BOUNDARY`, and must not be stamped. A host in a block with any other boundary (the record carries one
`blocks_every_client` today) must STILL be fetched, because a refusal of every client can clear,
as `www.hayscountytx.gov`'s 403 did on the 28th. That case is what keeps the skip from widening
into "never retry anything that failed once".

### 3. DEFECT 1'S MODEL HALF: THE YEAR FENCE'S PANELS (proposal in lane, not built)

The camera is the frame's job. The panels are the model's: "cardboard panels". `N.yearFence` gives
each sheet panel a flat `K.mat` (`yf-acc2`, `yf-primer`). The kit already has `pipe_rail_fence`
(rural.js, 2026-09-28), which has no sheet panels. **Next step:** add a `panels` option to
`pipe_rail_fence` that fills each span with a ribbed sheet on the `wxSkin` atlas approach used in
item 1 (primer scuffed at the foot, rust at the posts, the accent paint worn at the top rail),
and a `paint: [indices]` option, so a deck's year ruler is a kit call and not chassis code. The
`wxSkin` helpers live inside `power.js`'s install. A second family using them means moving them to
a shared kit helper, and that sits in `txkit.js`, which is `human`. So either copy the hundred lines
into `rural.js` or propose `K.weatheredSkin` for a maintainer.

### 4. THE PERSON AND THE RIDGE (proposals in lane, not built)

- **The mannequin, now three decks running** (2026-09-27 proposal "isolate why the kit person reads
  as a mannequin", named again on 2026-09-28 and in rounds 3 to 5 today). `people.js` is `upgrade`
  lane, so this needs no maintainer, only a phase that takes it first. It is now the most repeated
  artwork defect in the record, and the next upgrade phase should take it ahead of a fresh defect
  unless a judge ranks one above it.
- **A `mountain_range` landscape model.** `N.ridge` is chassis code, a displaced strip whose crest
  is sine plus simplex, lit as one material with `roughness: 0.98` and no far-material haze, which is
  where "glints", "jagged" and "black mass" come from. The kit has `mesa` and `hill_country_terrain`
  and nothing for a fault block range like the Franklins or the Davis. **Next step:** a
  `mountain_range` in `landscape.js` built on the mesa's far material (its own aerial haze, never
  grimed) and its per-triangle UVs, with bajada fans at the foot so it meets the ground without a
  seam.

### 5. THE PROOF IMAGES DIE WITH THE CONTAINER (proposal, `examples/kit/**` is `human`)

Same as 2026-09-27 item 1 and 2026-09-28 item 5, now three runs in a row. A maintainer could copy
`out/2026-09-29/tmp/upgrade/compare-f6.png` into `examples/kit/` as WebP.

### 6. A QUESTION FOR A MAINTAINER: `docs.tacc.utexas.edu` (`crawl_boundary.py` is `daily`, the registry it reads is not this lane's)

`scripts/shared/crawl_boundary.py` refuses `docs.tacc.utexas.edu` as part of `tacc.utexas.edu`,
and its self-test asserts that a whole host rule reaches a subdomain, "the direction a boundary may
err". `knowledge/shared/SOURCES_FIELD_LOG.md` (the TACC paragraph near line 976) records that
`docs.tacc.utexas.edu` serves NO robots.txt (an nginx 404) and says "Check the subdomain before
writing an organisation off." Both are deliberate, and they disagree. Until they agree tx-2026-0125
can't be re-verified. **The question:** is the refusal of `tacc.utexas.edu` a statement about the
organisation, in which case the field log's advice is wrong and should say so, or about that host's
robots.txt, in which case the registry needs a recorded carve-out for `docs.tacc.utexas.edu`, with
the date it was measured and a self-test that the parent host is still refused? Either answer is a
data change with a reason attached. Widening the matcher is not an answer.

## 2026-09-30, carousel no. 38 "A machine reads it first.", the upgrade phase. Three kit upgrades, eight proposals

Round 5's craft card ranked eight artwork defects, and every one of this phase's three upgrades is in
`assets/js/kit/`. (1) `student_desk` and `student_desk_rows` in `interior.js`, at round 1's named fix,
"Model the true combo desk, with the seat joined to the desk frame by one bent tube". Each side is
now one continuous bent tube, the back posts run up behind the moulded back into it, and the rows are
the hero's own tubes at a coarser tessellation, so no level of detail seam is possible between them
(round 5 defect 4). (2) The kit `school` in `civic.js` carries its own walk shade and a ribbed
deck. (3) `classroom_window` in `interior.js`, the model half of round 5's top defect. The account is
in `ledger/carousel/upgrades.json` under `2026-09-30 upgrade`.

### 0. FOR THE TOP OF THE EMAIL: frame 5's room is half a frame choice and half the engine (`assets/js/txthree.js` is `human`)

Round 5's top defect is "Frame 5 is an unfinished room: a diagonal shading smudge on the bare wall, a
flat ceiling wedge top left, a blown-out window with no exterior, and an empty tile floor over the
lower half." The window is fixed in the kit this run (`classroom_window`). The rest splits like this:

- **The frame's own choices, for the next deck's directors.** `slide-05.html` called
  `TXT.interior(R, { w: 10.5, d: 8.5, h: 8.5, ceiling: false, window: null })`. That is a room 8.5 m
  tall with no ceiling, which is where the "flat ceiling wedge" comes from: the camera looks up past
  the top of the walls. A classroom is about 3 m to the ceiling. The kit now makes the window, so
  `window: null` plus `classroom_window` on the wall is the right call. The engine's own window was
  never the fix.
- **The engine's half, a maintainer's.** `TXT.interior` builds solid walls with no opening, so a
  window can only be mounted proud of a wall and its exterior painted 12 mm behind the glass. That
  holds for distant scenery and can't give the light a real opening throws. A room lit through a
  window needs (a) an `opening` option that cuts a wall and (b) a key light aimed through it that is
  shadowed by the frame and the mullions. With both, the light shaft and the "diagonal shading smudge"
  become one thing. `classroom_window` publishes `userData.lightAt` and `.lightNormal` for exactly
  that. **Proposal:** `TXT.interior(R, { openings: [{ wall: 'left', x, y, w, h }] })` building each
  wall as the solid minus its openings (four boxes around each hole), and `TXT.windowLight(R, win)`
  placing a `DirectionalLight` behind the opening with a shadow camera fitted to it. Both are
  `txthree.js`, which is `human`.
- **The empty floor** is composition. A classroom frame needs its desk rows filling the floor band,
  which `student_desk_rows` now makes one call.

### 1. `ledger_check` IS RED ON THIS BRANCH, for the fifth run (proposal, `prompts/daily_routine.md` is `human`, `captions.json` is `daily`)

`python3 scripts/carousel/ledger_check.py` exits 1 on `claude/daily-2026-09-30`, and CI runs it
through `shipped_check`. All three `*_recent` lists in `ledger/carousel/captions.json` are one entry
behind. They hold `['Ladder', 'Pivot', 'Ledger']` where the entries derive
`['Pivot', 'Ledger', 'Two columns']`, and the same holds for the openings and the closes. The run's own
`out/2026-09-30/update_ledgers.py` appended the entry with `put('captions', ...)` and never re-derived
them. The gate's failure text names this exact cause ("Writing a fresh derivation into out/<date>/
instead is what has put those three lists one entry behind on four runs running"), and `--derive`
has existed since 2026-09-17. **The repair this run needs:** `python3 scripts/carousel/ledger_check.py
--derive`, committed as `daily`. **The fix that stops it:** the routine's ledger step should say, in
the sentence that tells a run to append to `captions.json`, "then run `ledger_check.py --derive`".
Prompt text is `human`. The gate is right and is not to be touched.

### 2. `reverify.py`, THIRD RUN (proposal, `scripts/site/reverify.py` is `daily`)

2026-09-29 item 2 above covers the `unreachable` block half. This run adds two facts. **tx-2026-0125's
host (`tacc.utexas.edu`) is not in the item's block at all.** It is refused by the crawl boundary,
and `reverify.check()` never asks `scripts/shared/crawl_boundary.forbidden(url)`, so the 09-29 fix
alone would still fetch it. **The fix, whole:** before `fetch()`, skip a url for which
`crawl_boundary.forbidden(url)` returns a reason OR whose host is in the item's own `unreachable`
block with `boundary: "robots"`. Record it as `BOUNDARY`, which `apply()` treats as not unchanged.
**Self-test:** a `tacc.utexas.edu` claim and a claim whose host is in its own robots block are each
fetched zero times by the `counting` opener, land as `BOUNDARY`, and are not stamped. A
`blocks_every_client` host is still fetched. Withdrawn stamps on 09-28, 09-29 and 09-30: tx-2026-0125,
0168, 0169 and 0170, plus 0046 on 09-29.

### 3. `public.destinyhosted.com` HAS NO BOUNDARY RULE, AND `urllib.robotparser` MISREADS ITS robots.txt (proposal, the registry is `human`)

Its robots.txt is `User-agent: * Disallow: /` on ONE line. `urllib.robotparser` reads a directive per
line, so it sees one `User-agent` line carrying junk, no `Disallow`, and allows everything. This
run's own scratch helper fetched the Hays County agenda because of it, and the result was discarded.
**Two proposals:** (a) a row for `public.destinyhosted.com` in `knowledge/shared/SOURCES_REGISTRY.md`
so `crawl_boundary` refuses it by rule, with the date it was measured. (b) Any code in this repo that
parses robots.txt should split on whitespace before each `User-agent`, `Allow` and `Disallow` token,
with a self-test on that exact one-line file. **Two committed callers can't do that today.**
`scripts/site/news_feeds.py` (line 57) feeds `policy.parse(body.decode().splitlines())` to the stock
parser, and `scripts/site/news_headlines.py` imports it too. Both are `daily`. A feed host serving a
one-line `Disallow: /` would be read as allowed. The field log already records the parser finding
(`SOURCES_FIELD_LOG.md`, the paragraph beginning "A robots.txt written on a single line"), and the
2026-09-24 upgrades entry names the fail closed reader this needs.

### 4. `prompt_audit.py`'s one second line counts host latency as a human (proposal, `scripts/shared/prompt_audit.py` is `daily`)

The measurement, 2026-09-30, from the session's own debug log: 1312 calls. 954 waited under
100 ms, 18 from 100 to 1000 ms, 317 from 1.0 to 2.0 s, 23 from 2.0 to 5.0 s, and none over 5 s. The
no-stall hook was armed, it judged the session unattended, and it logged no dialog. So 340 calls
over `HUMAN_MS = 1000` had no human, and the docstring's "the two populations do not overlap"
(4 to 43 ms against 21585 ms, measured 2026-09-02) no longer holds for this host. **Proposal, and it
types no new threshold:** a call counts as a human only when the no-stall log (`out/no_stall/<date>.jsonl`,
read through the hook's own module as the report already does) recorded a dialog for that call.
A wait over `HUMAN_MS` with no dialog is reported on its own line as "host decision latency", with
its count and its longest, and is never the exit code. A wait with a dialog stays exit 1. **Self-test:**
a fixture of this run's shape (a 1.4 s wait with no dialog row) exits 0 and prints the latency line.
The 2026-09-02 shape (a 21585 ms wait with a dialog row) still exits 1. A debug log with no no-stall
log at all keeps today's rule, so the audit can't go quiet when the hook isn't there.

### 5. THE PERSON, FOUR DECKS RUNNING (in lane, not built, and the next phase should take it first)

Round 5 defect 2 names it: "a hair clump detached behind the parent's neck and a blob collar on 9". It
is 2026-09-29 item 4's mannequin again. `people.js` is `upgrade` lane. This phase didn't take it
because it isn't bounded inside one phase. The model is about 1500 lines of distance-field
garments, and `examples/kit/build.py` frames the whole body, so the head can't be read at full size
from the harness. A render of the parent (seed 12, female, resident) from behind showed the shirt and
not the head. **Next step, in order:** (a) a `--head` framing in the harness, or a proof page that
frames `person` from the neck up at three angles. That is a change to `examples/kit/build.py`, which
is `human`, so the page lives in `out/` as this phase's proofs did. (b) Find the hair clump. The
candidates are the `curtainGeo` long hair shell and the bun sphere in `people.js` near line 1456.
(c) The collar fall at `bandG` near line 1183.

### 6. FRAME 2's LOD SEAM IS FIXED IN THE KIT, AND A CHASSIS HAS TO USE IT (for the next director)

`student_desk_rows` is the hero desk instanced. A deck drawing a field of desks should call it
for the far rows with `detail: 'low'` and put `student_desk` at full detail only where the camera is
close, both with the same `lids`. The 2026-09-30 chassis's `N.lodParts` boxes are what the judge saw.

### 7. The 2026-09-30 chassis now double shades the school on a re-render

The kit school lays its own walk shade (`userData.walkShade`), and `N.campus` in
`assets/js/deck/2026-09-30-firstreader.js` still calls `N.schoolShade`, whose quads land 6.53 m in
front of the wall (measured). The deck has shipped and nothing re-renders it. A future chassis
copying `N.campus` should drop the `schoolShade` call, and the arsenal's school entry says the model
shades itself.

### 8. The proof images die with the container (proposal, `examples/kit/**` is `human`, fourth run)

`out/2026-09-30/tmp/compare-f1.png` (the desk, shipped and after), `winproof/compare-f5.png` (frame 5,
the shipped pane and the kit window) and `schoolproof/walk_off_on.png`. A maintainer could keep them
as WebP under `examples/kit/`.

Frontier scan: not run this phase. The time went to three lifts, each proved on this deck's own frames.

## 2026-10-01, carousel no. 39 (Flock plate readers), the upgrade phase. Two kit upgrades, seven proposals

Round 5's craft card ranked five artwork defects. All three judges named the blank green sign faces in
all five rounds, and the reader judge named the fix in rounds 4 and 5, so the sign went first. The
craft judge's own first defect, the buttes, turned out to be the kit's too, and is in `upgrade` lane. The
account is in `ledger/carousel/upgrades.json` under `2026-10-01 upgrade`. The proof images are in
`out/2026-10-01/tmp/kitlift/proof/`, and they die with the container (item 8).

### 1. KIT LIFT: `city_limit_sign` AT THE NAMED FIX, AND `plate_reader`, INTO `civic.js` (done)

The chassis drew the sign as a white slab with a green slab 14 mm in front of it, lit by one flat
emissive fill. The kit's sign is the reader judge's sentence, item by item: prismatic sheeting whose
returned light falls off across the face from the lamp side (an emissive MAP, never a fill), an inset
white border extruded proud of the face with a bevel, two domed bolts on nylon washers per post, a
mill finish blank whose edge rims against the sky, and the legend CITY LIMIT stroked as paths. It names
no town. `plate_reader` is lifted unchanged, because no judge named a defect in it. The chassis's
`installKit` already returns when the kit defines both, so the dated chassis needed no edit.

**Measured on this deck's own frames, from scratch copies of the committed slides.** The accent gate's
coverage (pixels within 12 Lab of #3E8F68 at 216 x 270): frame 1 0.514 shipped, 0.53 with the kit sign.
Frame 2 0.276 shipped, 0.254. Frame 4 0.645 shipped, 0.365. All three stay over the 0.2 percent floor.
The first cut put frame 2 at 0.192, under the floor, because its falloff darkened the far side of the
face off the hex. The falloff was eased until the face held, which is the model keeping its own colour
and not the gate moving.

**Two faults the proofs found that only a deck camera shows.** (a) Layers a fraction of a millimetre
apart, as a real sign's are, fought in depth at deck distance: the posts and the border's back printed
through the face as lines. The sheeting, border and washers now carry a negative polygon offset and the
posts a positive one. (b) A rough galvanized dome read as a dark hole, because a backlit face is lit
mostly by what its sheeting returns. The heads are bright zinc now. At feed size they are still dots,
because a 21 mm bolt on a 1.52 m sign is a dot. A frame that wants them to read has to come closer.

### 2. THE BUTTES WERE ONE SILHOUETTE, AND THAT WAS THE KIT'S (done, `landscape.js`)

`K.make('mesa', { kind: 'butte' })` set the rim to 0.55 of the height and fixed the cap, the talus
reach and the talus curve, and drew a round plan. `width` was not read for a butte. So every seed was
one shape scaled by height, and the seed moved only noise along the rim. Measured on HEAD, seeds 40 to
44 at 300 m: the half width at half height was 0.92 to 0.99 heights across all five. A butte now draws
its rim, cap, talus reach and curve, a lopsided apron and an elongated plan from its seed. The same
measure is 0.81 to 1.90. The mesa path is unchanged, and the proof is a vertex checksum identical on
HEAD and here. Frame 5 re-rendered from a scratch copy reads as a range.

### 3. ENGINE: `blueHour` prints the lower sky mauve (done 2026-10-03 by a maintainer session, see ILLUSTRATION_SYSTEM.md "What still fails")

Found while building this chassis. The preset's `horizonGlow: 1.2` and `glow: 0.9` lay its amber
`haze: 0xd79a78` across a blue `horizon: 0x5f78a8`, and `clouds: 0.18` carries the mixture higher. The
mix is mauve, the doctrine's own named failure. The chassis had to declare `horizonGlow: 0.3, glow: 0.4,
clouds: 0.0` and a thinner fog to get a blue hour. **Proposal:** the preset's own glow terms near those
values, with a probe frame rendered before and after and the horizon band's hue measured.

### 4. ENGINE: backlit grass prints black (frames 1 and 3, rounds 1 to 3) (done 2026-10-03 by a maintainer session)

`TXT.scatter` kind `grass` builds blades as `MeshStandardMaterial` with `side: DoubleSide` and no
transmission. With the key behind the view both faces of a blade turn away from it, so a field seen
into the light is black stubble. A grass blade is thin and transmits. **Proposal:** a cheap
translucency term, the key's colour times a wrap of `max(0, -N.L)` weighted toward the view, by
`onBeforeCompile` or `MeshPhysicalMaterial` with a low `transmission`, so a blade lit from behind
glows at its edges. A self-test frame with the key behind the camera's view and a mean luminance on
the scatter.

### 5. ENGINE: the grass is one tuft (frames 1 and 5, every round) (done 2026-10-03 by a maintainer session)

`TXT.scatter` builds ONE `tuftGeometry` per call and instances it, so every tuft on a frame is the same
nine blades rotated and scaled. The craft judge named it every round ("one repeated tuft sprite").
**Proposal:** a pool of tuft geometries per call, three to five from the same rng, each instance drawing
one, and a blade count drawn per tuft. A chassis can work round it today by calling `TXT.scatter` two or
three times over one area with different seeds and counts.

### 6. ENGINE AND FRAME: an accent surface cools off its hex under blue hour (frames 1, 2 and 4)

The blue key and fill pull a green toward cyan and down in value, so a sign at the accent hex left the
accent gate's 12 Lab window. The frames passed an emissive `tint` (0x22c060) measured at thumb scale.
The kit sign now carries `tint` as the hue it RETURNS, apart from its diffuse colour, so a frame keeps
the lever without a hand built material. **The engine half (proposal):** a helper that reports an
accent surface's rendered Lab distance from the deck's accent on the probe frame, so a director tunes
it before round 1 and not across rounds.

### 7. ENGINE: `TXT.interior`'s ceiling is a flat slab whose front edge reads as a rule behind type (frame 9, rounds 2 and 3)

`TXT.interior` with `ceiling: true` adds one `roundedBox(w + t, t, d)` at the wall height. Its front
edge is a hard horizontal line across the frame, and on frame 9 that line sat behind the headline.
**Proposal:** a ceiling that stops short of the open side with a soffit or a light cove, or a
`ceiling: 'fade'` that ramps its front edge into the room's haze.

### 8. The proof images die with the container (proposal, `examples/kit/**` is `human`, fifth run)

`out/2026-10-01/tmp/kitlift/proof/`: the sign on frames 1, 2 and 4, shipped beside kit, frame 5's buttes
shipped beside kit, and the three harness pages.

### 9. `examples/kit/sizes.py` can't finish: the `power` page times out (proposal, `examples/kit/**` is `human`)

The `power` page hits `render.py`'s 45 s page load timeout, on HEAD as well as on this branch,
measured in a clean worktree. So `sizes.py` exits 1 before it judges anything. The other 93 models
were judged from the same run's report with `sizes.judge` and all 93 pass. **A likely cause, not
established:** the page measures every model at sixteen seeds inside `renderReady` BEFORE its first
`await`, so the work runs before the load event that `render.py` waits on. **Proposal:** an
`await new Promise((r) => setTimeout(r, 0))` at the top of the measuring function, or one page per
model, and confirm it by timing the `power` page.

Not the model's: the "faint blue footprint strips" under frame 4's near signs. That frame turns the
signs' shadow casting off, and the strips are still there in the re-render with the kit sign.

Frontier scan: not run this phase. The time went to two lifts, each proved on this deck's own frames.

## 2026-10-02, carousel no. 40 (the BRSK1 fly vials, tx-2026-0195), the upgrade phase. Two kit upgrades, six proposals

Round 5's craft card ranked nine artwork defects and put frame 6 first: no glass wall, rim or plug
read, the food looked like a freestanding cork cylinder, and the flies sat in a ring with no visible
wings and read as ants or beads. Every judge in every round named the fly. So the fly and the vial
went first. The account is in `ledger/carousel/upgrades.json` under `2026-10-02 upgrade`. The proof
images are in `out/2026-10-02/tmp/upgrade/render/` and `out/2026-10-02/tmp/upgrade/deck/render/`, and
they die with the container (item 8).

### 1. KIT LIFT: `fly_vial` AT THE NAMED FIX, AND `vial_tray`, INTO `interior.js` (done)

The chassis's fly was eleven spheres, two discs and six single cylinders. The kit's fly is a
Drosophila at macro: large faceted red eyes, aristate antennae, a bristled thorax with its
scutellum, a tapered abdomen whose dark tergite bands fade toward the belly, six legs jointed at the
knee and the ankle, and veined, iridescent wings folded over the abdomen past its tip. It is built
once per page and instanced, so a vial costs five draw calls however many flies it holds. The glass
reads by its edge: a Fresnel term in the material raises opacity and reflection toward grazing
view, a flared lip carries a rim ring, and two vertical glints stand at `glint` radians, which a
frame aims at its light. The food has a meniscus up the wall and a wet contact line. Flies on the
food spread over the whole surface with a minimum spacing. The options are the chassis's own, and
its `installKit` returns early when the kit defines `fly_vial`, so the dated chassis needed no edit.

**One fault the first proof found.** The food body was a capped cylinder stood flat at the meniscus's
highest point, so it buried every fly on the food 1.6 mm under a flat cap and only their legs showed
through. The body is open at the top now and the meniscus is the top.

**Measured on the deck's own frames, from scratch copies.** Frame 6 re-rendered with the kit model
shows both glass walls, a rim at the food line and flies with red eyes, banded abdomens and wings.
Near-wall flies show their bellies through the glass, which is right, since their backs face the axis.
**What the model cannot fix:** the hero at 8 to 10 percent of the frame height on 2, 3, 4 and 9 is a
camera. At thumb size a fly is a few pixels whatever its anatomy, so a frame that wants the fly to
read has to come closer.

### 2. THE MONITOR'S NECK FLOATED, AND THAT WAS THE KIT'S (done, `interior.js`)

Measured in the model: the neck began 65 mm above the foot block and stood 11 mm behind the rear
housing, tilted away from it. That is frame 3's "monitor floats with no neck above a black slab".
The neck now rises upright from the foot block into the housing's back, with a tilt hinge barrel at
the joint. Frame 3 was re-rendered from a scratch copy and the stand reads as one piece.

### 3. ENGINE: a depth of field blur masked by a transparent hero's silhouette leaves the world sharp through the glass (proposal, `txthree.js` is `human`)

Found by the run on frame 6. The 2D blur is masked by the hero's silhouette, and a transparent hero
counts as opaque, so the out-of-focus city seen THROUGH the vial prints sharp inside a blurred frame.
**Proposal:** weight the mask by the hero's alpha, or let a transparent material opt out of the mask.

### 4. ENGINE: `TXT.interior`'s walls cast, so a window light has to be a spot inside the wall (proposal, `human`)

The chassis's `N.room` records three rewrites of its sun before it worked: an unseen occluder in the
wall plane, then a note that the wall casts nothing, then that it does. The walls do cast, so a
directional key outside never reaches the room. **Proposal:** a `TXT.interior` option `window: { wall,
at, size, sun }` that places the spot and the barred occluder itself, and one sentence in its
docstring saying the walls cast.

### 5. `qa.py`'s rule detector fires on serif feet and on dark grounds under bold sans (proposal, the engine skill is under `.claude/`)

Found by the run. A short heavy last line's serif feet, and a dark ground under bold sans, both read
as a drawn rule. A maintainer at a keyboard can make the edit. A fixture of each false positive
belongs in its self-test, beside one true rule that must still fire, so the change can't weaken it.

### 6. ENGINE: no contact or dirt where a model meets the ground (done 2026-10-03 by a maintainer session)

Craft card defect 4: the coping on frames 1, 7 and 8 is a smooth plane with one highlight streak.
**Proposal:** `TXT.contact` gains an optional grit scatter and a darkened contact band on the
receiving surface, scaled to the model's footprint.

**Shipped, on by default:** every `TXT.ground` wears in its own shader, `TXT.contact` lays a dirt
band scaled to the footprint (oil and tyre polish under a vehicle, grit at a hard ground's base,
trampled grass), a deck's own flat pad takes the marks, and a thing standing on a sill or a ledge
outdoors marks that top face. Opt outs are `wear:false`, `dirt:false`, `grit:false` and
`userData.txWear = false`. Proof and blind scores in `examples/ground-proof/`. This coping still
reads smooth, because its finish is the deck's material: the vial's mark lands on it, but at the
frame's grazing camera the band is a few pixels.

### 7. `examples/kit/build.py` can't frame a model under a metre (proposal, `examples/kit/**` is `human`)

Its camera floor is 1.6 m, its framing margin 0.5 m, its shadow box 12 m and its near plane the
engine's, all right for a house. A 25 mm vial printed as a near-plane cut ellipse. This run narrowed
all four in a scratch copy (`out/2026-10-02/tmp/upgrade/proof.py`). **Proposal:** scale all four
off the model's bounding radius.

### 8. The proof images die with the container (proposal, `examples/kit/**` is `human`, sixth run)

Not the model's: frame 5's scatter-card trees and flat parapet (defect 3), frame 4's dead wall
(defect 5), the repeated compositions (defect 7) and the value strobe (defect 8) are compositions
and engine scatter.

Frontier scan: not run this phase. No WebSearch allowance was left in the session.

## 2026-10-03, the first weekly machine pass. Three changes, eight proposals

Read from `out/2026-10-03/week_digest.md` (six shipped runs, September 27th to October 2nd) and the
nine items carousel no. 41 queued that morning. `artwork_craft` was the lowest criterion on five of
six decks, week mean 6.72. The account is in `ledger/carousel/upgrades.json` under
`2026-10-03 weekly`, and the pass is recorded in `config/carousel/machine_pass.json`. Proof images
are in `out/2026-10-03/tmp/machine/` and die with the container (the proof-images proposal, now
seven runs asking, is still open in the sections above).

### 1. THE KIT PERSON: THE CAP, THE HANGING HAIR AND THE BROWS (done, `people.js`)

The digest's top theme, "primitive or low-poly model where a kit model belongs" (5 runs, 22 rounds
after item 2's recount), read sentence by sentence was mostly ONE model: the kit person called a
mannequin, a game asset or low poly on four decks, every round of 2026-09-28 and 2026-09-30. Head
proofs at full size found three causes in the model, each now fixed and proven before and after:
the cap (a hemisphere 2.4 cm proud of the scalp with its bill an upright plank on the right side),
long hair rigid in the head's frame (the spike behind no. 38's bowed parent, reproduced from her
seed and pose), and brows floating pale off the skin. **Still open, in lane, for the next pass:**
(a) the long hair's curtain front edges at `a0`/`a1` in `curtainGeo` print as thin ribbons beside
the jaw; (b) the face reads as one value under a warm key, the 2026-09-27 item 2 measurement that
was never made (sheen off, a cool fill, then the face tint, one at a time, cropped at 70 px).

### 2. `week_digest.py` COUNTED PRAISE AS A DEFECT (done)

The second ranked theme was value strobe at five runs and 22 rounds. Read sentence by sentence the
judges named it on two runs and four rounds, because "the value holds with no strobe" and "the
declared value cut" both matched. A theme now counts a sentence with no negator in the four words
before the match, a declared cut is excluded, and "block" and "seam" no longer match a sources
block or a glass seam. Ten self-test cases, in pairs so the theme can still go
red. **Not exact:** "horizon band or seam" still counts two praise lines and a type collision
(5 runs, 9 rounds, from 18). Read the evidence.

### 3. PROPOSAL FOR `knowledge/shared/GATE_LESSONS.md` (`human`)

A new entry: the instrument that ranks the machine's work counted a judge saying a defect was
ABSENT as the defect, and the weekly pass would have spent its second slot on a theme two runs
named. What to check instead is the sentence, with its negation, and a self-test case that reads
praise beside one that reads the defect.

### 4. ENGINE PROPOSALS WITH THE WEEK'S COUNTS (`assets/js/txthree.js` is `human`)

- **Contact and dirt where a model meets the ground**, 5 runs and 16 rounds by the recount. It is
  2026-10-02 item 6, now with a week behind it. The kit can't carry it, because every model meets
  a `TXT.ground` it does not own. **Done 2026-10-03 by a maintainer session** (2026-10-02 item 6).
- **The `stormFront` sky reads as a flat gradient with no cloud edge**, no. 41 frames 1, 2, 5, 7, 8
  and 9, pixel rounds 1 and 2 (queue `flat-sky-gradient`). A shelf edge visible at long and normal
  lenses. One run so far.
- **Sawtooth shadow edges on small casters**, no. 41 frames 8 and 9, and hard rectangular casts on
  4 and 6 (queue `shadow-serration-hard-casts`). VSM resolution and blur for small casters. One run.
  **Done 2026-10-03 by a maintainer session**, and not by resolution: the sawtooth was VSM bleeding
  light (it went with PCF and stayed with the liner hidden), so PCSS replaced VSM, and the hard cast
  on frame 4 was the barrier's shadow cut off at the light's box, which now fades. The `stormFront`
  bullet above is still open.

### 5. `qa.py` READS A TIGHT SERIF HOOK AS A CANVAS RULE, SECOND RUN (`.claude/skills/`, maintainer)

2026-10-02 item 5 (serif feet of a short heavy last line) and no. 41's slide 9 round 2 (touching
serifs of a tight display hook, cleared with letter-spacing). Compare the strip against the canvas
rendered with the type hidden. Two runs, so the queue item now carries `repeat: 1`.

### 6. THE PIXEL CRITIC LOOKS FOR THE WRONG THUMB PATH (`.claude/agents/` or the routine, maintainer)

No. 41 pixel round 1, three of five critics looked for `final/thumbs/slide-0N.png` and found
nothing, because the files are `slide-0N-thumb.png`. Name that file name in
`.claude/agents/carousel-pixel-critic.md` or in Phase 12's spawn text in
`prompts/daily_routine.md`. Both are out of this lane. **Done 2026-10-03 by a maintainer session**:
the agent definition names `out/<date>/render/slide-0N.png` and `out/<date>/final/thumbs/slide-0N-thumb.png`.

### 7. DEFERRED, NOT REFUSED: TODAY'S CHASSIS MODELS (`dry_van`, `delineator`, `raised_pavement_marker`, a truck hub)

All three live in `assets/js/deck/2026-10-03-norther.js`, whose `installKit` returns early once the
kit defines `dry_van`. The deck was still in its panel rounds when this pass ran, so a lift now
would swap the models under a deck mid-panel, and a lift of `dry_van` alone would leave its two
siblings undefined. Lift them from the SHIPPED chassis at the judges' named fixes (seams, grime, a
lit floor, a reflector that reads at 432 px) in the next pass or the next run's Phase 17.

### 8. DEFERRED: ACCEPTANCE LISTS A NEAR BLANK FRAME WOULD PASS (`dossier_check.py`, in lane)

One run (no. 41). A `dossier_check` that requires a measurable acceptance item per frame would
have gone red on the live run's own dossiers mid-panel. If a second deck shows it, ship it dated
so it binds runs after the pass and never the run that ships it, with a self-test on a dossier
whose acceptance list a blank frame satisfies.

Frontier scan: not run. The weekly brief does not call for one and the session's budget went to
the proofs.

## 2026-10-05, the second weekly machine pass. Four changes, one deferral, three proposals

Read from `out/2026-10-05/week_digest.md` (six shipped runs, September 29th to October 4th) and
the queue, due early because `acceptance-lists-trivially-satisfiable` reached repeat 2 (nos. 41,
42 and 43). `artwork_craft` was the lowest criterion on four of six decks, week mean 6.58, with
`variety` lowest on three (mean 6.63). The account is in `ledger/carousel/upgrades.json` under
`2026-10-05 weekly` and the pass is recorded in `config/carousel/machine_pass.json`. Proof images
are in `out/2026-10-05/tmp/machine/` and die with the container (the proof-images proposal is
still open above).

**What could not be touched, and why.** The top model theme, "primitive or low-poly model where a
kit model belongs" (6 runs, 26 rounds), is by sentence still mostly the kit person (no. 42 rounds
1 to 4: helmet hair, identical strides, faces front on), after the 2026-10-03 fix. Today's deck
(no. 43, mid-panel) calls `person`, `sedan`, `suv`, `hospital`, `streetlight`, `desk`, `monitor`,
`office_chair`, `palm` and `public_seating`, so none of those models could change under it. The
pass took the next model by count: the kit `semi_truck`, named by all three judges in all five
rounds of no. 41.

### 1. THE KIT TRACTOR AT THE JUDGES' NAMED FIX (done, `vehicles.js`)

Two-piece windscreen in a coated glass with a centre post, wipers and an exterior visor; a chrome
grille surround over a recessed core with vertical bars; twin round lamps in chrome bezels; a
rolled flare round the steer arch, a cowl seam and side louvres. Before and after through
`examples/kit/build.py`'s own `page()` and the carousel engine, read at full size, `sizes.py` 110
of 110. ILLUSTRATION_SYSTEM.md "What still fails" names what is still the kit's.

### 2. THE SCHOOL BUS LIP ACROSS THE FRONT WHEEL (done, `vehicles.js`)

Queue `school-bus-hood-lip-across-front-wheel`. The lip was the BODY's profile, not the hood's: it
cut the front arch past its own front and ran back along y 0.72, a lobe the extrude filled at the
body's width. Proven gone on a front three quarter render, side view intact.

### 3. THE ACCEPTANCE FLOOR (done, `dossier_check.py`, binds storyboards dated from 2026-10-06)

Queue `acceptance-lists-trivially-satisfiable`, repeat 2. Each frame's list must name its CRAFT
PLAN largest object and set one floor on a visible size of the art. Replayed on the week's
storyboards: 44 of the 45 frames of nos. 38, 40, 41, 42 and 43 had no size floor (one frame of
no. 41 had one), and no. 43's list missed its largest object on five frames (2, 3, 4, 6, 9). Eleven
new self-test cases, and a mutant that always finds a floor goes red on six of them.

### 4. og.jpg FROM SLIDE 1 BY NAME (done, `ship_images.py`)

Queue `ship-images-og-from-first-png`. Self-test replays the rerun and goes red on the old rule.

### 5. DEFERRED AGAIN, NOT REFUSED: `dry_van`, `delineator`, `raised_pavement_marker` (in lane)

The 2026-10-03 item 7 lift. The chassis has shipped, so the reason it was deferred is gone. The
artwork slot went to the tractor because it was the model named in every round. Lift these first
next time, at the judges' named fixes (seams, grime, a lit floor, a reflector that reads at 432
px), and delete nothing from the shipped chassis (its `installKit` returns early once the kit
defines `dry_van`).

### 6. PROPOSAL FOR `knowledge/shared/GATE_LESSONS.md` (`human`)

A new entry: an instinct (`acceptance-items-need-a-floor`) confirmed on ten dates since August 16th
and checked by nothing, while three decks running shipped lists whose every item had a ceiling or
no bound. What to check instead: that rendering NOTHING fails the list, which `dossier_check` now
asks of two items per frame from October 6th.

### 7. PROPOSAL FOR THE DIRECTORS' BRIEF (`.claude/agents/` or Phase 9 of the routine, maintainer)

The storyboard writer should be told the floor before it writes, not by the gate after. One line in
the agent definition that writes dossiers, or in Phase 9's spawn text: "every acceptance list names
the frame's CRAFT PLAN largest object and bounds one visible size of the art from below, in px or as
a share of the frame (SLIDE_DOSSIER_SPEC.md, The list has a FLOOR)".

### 8. ENGINE PROPOSALS WITH THE WEEK'S COUNTS (`assets/js/txthree.js` is `human`)

- **Contact, dirt and grime where things meet the ground**, 6 runs and 19 rounds, and named on
  no. 41 (all five rounds) and no. 42 (rounds 1 to 3) AFTER the 2026-10-03 maintainer fix. The fix
  did not hold at the panel's eye; read no. 42's frames 4 and 6 before changing anything.
- **Render artifact (banding, aliasing, facets, stripes)**, 6 runs and 20 rounds. No. 43's moire on
  its card skins was the stage's near plane (queue `near-plane-zfight-on-card-skins`). An engine
  default near plane taken from the framed subject's distance, or a warning when near/far passes
  a depth precision a 24 bit buffer holds at the subject, would catch it in every chassis.
- **`TXT.add` resets `receiveShadow`** (queue `txadd-resets-receive-shadow`) and **`TXT.roundedBox`
  face UVs** (queue `roundedbox-canvas-map-scale`), one run each, stated with their evidence in the
  queue.

## 2026-10-06, the third weekly machine pass. Two changes, one patch handed to the run, two proposals, one deferral

Read from `out/2026-10-06/week_digest.md` (seven shipped runs, September 30th to October 6th) and
the queue, due early because `prompt-audit-reads-auto-mode-as-human` reached repeat 2 (nos. 42, 43
and 44). `artwork_craft` was the lowest criterion on five of seven decks, week mean 6.47, with
`variety` lowest on three (mean 6.61). The top two themes, "largest object unmodelled" and
"primitive or low-poly model where a kit model belongs", were each named on all seven decks in 26
rounds. The account is in `ledger/carousel/upgrades.json` under `2026-10-06 weekly` and the pass is
recorded in `config/carousel/machine_pass.json`. Proof images are in `out/2026-10-06/tmp/machine/v2/`
and die with the container (the proof-images proposal is still open above).

A first attempt at this pass was killed by a container restart and left an unverified 208 line
addition in `assets/js/kit/landscape.js`. It was finished and verified here as item 1, not reverted.

### 1. KIT LIFT: `earthen_berm` AND `fill_basin` AT THE JUDGES' NAMED FIX, INTO `landscape.js` (done)

No. 44's last round ranked frame 7 weakest: a fill basin drawn as a flat water plane at grade with a
damp lip, "sine-stripe water meeting the field at a seam", and the craft judge's one sentence fix
ended "rebuild slide 7 as a banked basin". Frame 6's berm rose on a smoothstep and read as "a grassy
hill" where the judges asked for "a trapezoidal berm with its crest a clean diagonal against the
sky". Both models now live in the kit. `earthen_berm` is a trapezoid in section, straight faces at
`slope` run per rise, a flat crest with tight rounded shoulders, ends that ramp to grade, mown turf
to a straw crest, a swale behind. `fill_basin` keeps the chassis's volume solve and is EMBANKED
under the ground contract (nothing cut below grade): the water stands at `level` inside a raw clay
bank with freeboard, a wet line, rills, a compacted crest and a turfed outer slope, and the water
carries the sky with fine ripple. The shipped chassis's installers return early once the kit
defines either name, so no. 44's own frames would pick up the kit models if it were ever
re-rendered. Proof through `examples/kit/build.py`'s own `page()` and the carousel engine at no.
44's frame 6 and frame 7 cameras, read at full size, `sizes.py` 112 of 112 after the berm's
declared depth was set to its measured 21.26 m. `survey_lath`, `sound_level_meter` and the field
helpers stay in the chassis until a second deck needs them.

### 2. `prompt_audit.py` READS THE AUTO MODE CLASSIFIER AS A HUMAN (patch handed to the run, `daily` lane)

Queue `prompt-audit-reads-auto-mode-as-human`, repeat 2. `scripts/shared/prompt_audit.py` is
`daily` in `ownership.yaml`, so it is not the pass's to edit. The diagnosis, measured on no. 44's
live debug log as this pass read it: every one of the 490 calls over one second of 1732 was
classified (the longest 63.2 s), the log
names the call id in `[auto-mode] new action being classified: ... id=<toolUseId>` and times each
classifier request in `classifier_request_finished reqId=... durationMs=<n>`, and after those
durations are subtracted from each call's `permissionDecisionMs` the largest remainder is 165 ms.
The fix keeps the one second human line and subtracts only time the log attributes to the
classifier for that same call id, so a classified call that then waited on a dialog still carries
the person's seconds and is still caught. A drafted copy with five new self-test cases (the real
2255 ms call is the classifier's, a classified call that waited 19 s more is still a human, one
call's classifier time never excuses another, two classifier stages are summed, and 14.6 s the
stages don't account for is a human) passes its self-test, and replayed on the live log the
committed copy reports 490 waits on a human and the drafted copy none. It was handed to the run as
`out/2026-10-06/tmp/machine/prompt_audit.patch` to apply under its own stamp. If the run did not
apply it, this paragraph is the specification.

### 3. `machine_due.py` RE-FIRED ON AN ITEM THE LAST PASS HAD ESCALATED (done)

Item 2 left a repeat 2 item open and escalated, and `machine_due` counted every open repeat 2 item,
so the pass would have been due again every day until somebody else acted. An item whose newest
` | escalated <date>` is the last pass's own date, with no ` also <date>` after it, now waits on its
owner. The next run it bites appends its date and re-arms it. Five new self-test cases, replayed on
the real line, and two mutants (always parked, never parked) each go red.

### 4. ENGINE PROPOSAL: THE SKY BANDS BECAUSE IT IS GRADED AFTER IT IS QUANTISED (`human`)

"Render artifact (banding, aliasing, facets, stripes)", 7 runs and 23 rounds, and on no. 44 all
three judges named concentric sky banding in all three panel rounds. The run measured that a
chassis dither of 1.2 levels did nothing and a deband in the chassis with a 14 px window did
nothing, and only a 44 px window cleared frame 9's sun halo. The likely mechanism, read in the code
and NOT yet measured: `TXT.snapshot` renders to an 8 bit canvas, and `TXPOST.grade` then applies
log contrast and its tone curve to those 8 bit values, which widens a smooth sky's one level steps
into several, and its IGN dither is one level, so it can't hide a step wider than one. Standard
practice is to keep the gradient in float and dither once at the final quantisation, since a step
an 8 bit intermediate made can't be recovered later. Proposal: measure the step width on an
undithered sky render before and after the grade first, then either render the sky pass to a
`HalfFloatType` target and grade in float, or dither in the WebGL output before the canvas holds
8 bits. Same family as queue `flat-sky-gradient` (repeat 1) and `sky-banding-needs-deband-in-engine`.

### 5. ENGINE PROPOSALS WITH THE WEEK'S COUNTS, CARRIED (`assets/js/txthree.js` is `human`)

- **No contact, dirt or grime where things meet the ground**, 7 runs and 22 rounds, up from 6 and
  19 last pass, and still named after the 2026-10-03 maintainer fix.
- **Horizon band or seam**, 7 runs and 13 rounds, three of them on no. 44 alone.
- **Object in a void, no sky, camera at the ground**, 6 runs and 15 rounds.

### 6. DEFERRED A THIRD TIME, NOT REFUSED: `dry_van`, `delineator`, `raised_pavement_marker` (in lane)

The artwork slot went to item 1, the newest deck's top ranked defect, and the van with its load
places, textures and beams is a separate lift of more than 200 lines. The next pass, or any run's
Phase 17 with a free slot, takes it first, at the judges' named fixes (seams, grime, a lit floor, a
reflector that reads at 432 px).

## 2026-10-07, the fourth weekly machine pass. One change, one escalation, three proposals carried, one deferral

Read from `out/2026-10-07/week_digest.md` (seven shipped runs, October 1st to October 7th) and the
queue, due early because `qa-glyph-run-as-rule` reached repeat 2 (nos. 40, 41 and 45).
`artwork_craft` was the lowest criterion on five of seven decks, week mean 6.37, with `variety`
lowest on three (mean 6.54). "Largest object unmodelled" was named on all seven decks in 25 rounds
and "primitive or low-poly model where a kit model belongs" on all seven in 24. The account is in
`ledger/carousel/upgrades.json` under `2026-10-07 weekly` and the pass is recorded in
`config/carousel/machine_pass.json`. Proof images are in `out/2026-10-07/tmp/machine/` and die
with the container.

### 1. KIT LIFT: `autonomous_vessel`, `keel_block_line` AND `riprap_bank` AT THE JUDGES' NAMED FIX (done)

No. 45 built all three in its chassis because the kit had no ship, no keel block and no riprap, and
all three panel rounds ranked the hull as the deck's top artwork defect: "a flat slab hull with a
stepped deckhouse", "reads as a lighthouse on 2", "a flat barge slab" on 3, "the deckhouse reads
glassy on 5 and 8 against matte plate on 1 to 3". The named fixes were "a sheer line, bow flare,
bulwarks and sensor housings" (integrity, round 2), "rebuild the hero hull as a real ship model"
(craft, round 2) and "chamfered plate with sensor arms and a lattice mast" (reader, round 3). Two
judges in round 1 read the riprap as sandbags.

`autonomous_vessel` is now in `assets/js/kit/vehicles.js`: one sheer curve rising to the bow and a
little to the stern, the deck edge closing slower than the chine so the bow flares, a knuckle, a
bulwark from 60 percent of the length to the stem with a capping rail, stanchions and two rails
aft, a long low windowless deckhouse in chamfered plate with a raked front and a smaller upper
level, a four leg lattice mast braced in X with a yardarm, two sensor domes, an open array radar,
a SATCOM radome and an EO/IR ball, ONE matte finish on hull, house and bulwark, and the chassis's
foam wash and skirt following the real waterline half breadth. `keel_block_line` moved as built.
`riprap_bank` is in `assets/js/kit/landscape.js` with five quarried stone shapes (an icosahedron
cut by three planes, flat shaded) in five granite tones, three times the density, and a face
texture close in value to the stones. The options are the chassis's own, so a deck written
against the chassis builds unchanged.

The shipped chassis's `installKit` returns early once the kit defines `autonomous_vessel`, so
no. 45's frames pick up the kit models if they are ever re-rendered. That was used as the replay:
slides 2, 3 and 5 from `runs/carousel/2026-10-07/slides/` rendered into scratch at their shipped
cameras with errors 0. Frame 2 is a ship with a flared bow, a bulwark and a lattice mast where it
was a lighthouse, and frame 3 a ship with a sheer and a deckhouse where it was a slab with a
pyramid. The shipped frames were not touched. A re-render of no. 45 would move its frame 3 range
leader off the old mast, so no. 45 is not re-rendered after this lands.

Proof found three defects in the first cut, all fixed before this was logged: the bulwark and
rails took the hull's skin, whose v runs keel to deck, so they printed the boot top's black and
red bands along the bow; the riprap read as cobbles once its normals were smoothed; and the face
texture printed pale discs on black at close range. `examples/kit/sizes.py` 115 of 115 after the
riprap's declared size was set to its measured 4.03 by 6.34 m. `arsenal.py --check` exits 0.

### 2. ESCALATED AGAIN: `qa.py` READS A DEK'S GLYPH HALO AS A RULE (`.claude/skills`, a maintainer's)

Queue `qa-glyph-run-as-rule`, repeat 2: no. 40 (serif feet of a short heavy last line), no. 41
slide 9 (a tight display hook's touching serifs) and no. 45 frames 6 and 7 (the light halo of
dark dek glyphs on flat haze or a flat wall). Each run worked around it in its own layout, by
letter spacing, by lifting the type band, by dimming a window to within 28 grey levels of a wall.

The mechanism, read in `canvas_rules`: a row of the band counts as a rule when its longest run
more than 28 grey levels off the band's MEDIAN reaches one em. On a flat ground the median is the
ground, and the type's own halo or a run of touching glyphs is exactly such a run. The pixels
qa reads carry the type, so nothing in them separates a rule from the type's own ink.

Proposal, for a maintainer at a keyboard, with the self-test the file's rules require: render.py
captures a second canvas with the DOM type hidden (the art layer alone), and `canvas_rules` keeps a
candidate strip only if the same rows are off the paper in that art layer too. A rule a canvas
drew survives, because it is in the art. A halo or a serif run is gone, because it is in the type.
Self-test: the existing `_band(True)` case must still go red, and a new case with the run present
only in the type layer must stay green. Until then, a run meeting it records the workaround and
appends its date to the queue line, which re-arms the pass.

### 3. CARRIED WITH THIS WEEK'S COUNTS (`assets/js/txthree.js` is `human`)

- **Render artifact (banding, aliasing, facets, stripes)**, 7 runs and 21 rounds. The 2026-10-06
  item 4 proposal stands: measure step width before and after the grade, then grade in float.
- **No contact, dirt or grime where things meet the ground**, 7 runs and 20 rounds.
- **Horizon band or seam**, 6 runs and 12 rounds, and **object in a void**, 5 runs and 14 rounds.

New this week and in the queue, both engine: `scatter-seeds-at-y0` (TXT.scatter takes a y or
samples the receiving ground) and `aerial-ground-reads-as-noise`, which three judges named on
frames 4 and 7 of no. 45 in all three rounds. The second is the next artwork slot's candidate if
it recurs, because no deck can make an aerial read as land without it.

### 4. DEFERRED A FOURTH TIME, NOT REFUSED: `dry_van`, `delineator`, `raised_pavement_marker` (in lane)

The artwork slot went to item 1, the newest deck's top ranked defect named in every round. The
van lift is unchanged in size and specification (2026-10-06 item 6).

## 2026-10-10, the fifth weekly machine pass. Two changes, two escalations, two deferrals

Read from `out/2026-10-10/week_digest.md` (seven shipped runs, October 4th to 10th, the 10th
still mid-panel and unscored) and the queue, due early because
`grid-piece-count-reads-lit-ground-as-subject` reached repeat 2 (nos. 46, 47 and 48, and no. 43
under its twin `grid-ground-from-whole-outside`). `artwork_craft` was the lowest criterion on five
of six scored decks, week mean 6.18, with `variety` lowest on three (mean 6.5). "Largest object
unmodelled" and "primitive or low-poly model where a kit model belongs" were each named on six
decks in 18 rounds. The account is in `ledger/carousel/upgrades.json` under `2026-10-10 weekly`
and the pass is recorded in `config/carousel/machine_pass.json`. Proof images are in
`out/2026-10-10/tmp/machine/` and die with the container.

### 1. THE DIGEST'S EVIDENCE SECTION WAS EMPTY FOR FIVE PASSES (done, `week_digest.py`)

The brief's first job is the judges' top ranked artwork defect, and the digest's "ranked artwork
defects, first and last round" section is where it comes from. It read only `artwork_defects`. The
scorer definition asks for `artwork_weakest_frames`, and every judge card since 2026-10-03 carries
that key (15, 12, 9, 9, 9, 10 and 9 cards, October 3rd to 9th). One card in the corpus ever
carried `artwork_defects`. So every weekly pass from the first was handed a heading with nothing
under it, which reads exactly like a week where the judges ranked nothing. The section now reads
the current key first and the five older names the corpus carries, prints each frame as
`slide N: problem FIX: fix`, and names any run whose craft cards rank nothing under any of them.
Self-test: a card carrying only `artwork_weakest_frames` reaches the section, an unranked run is
said, a legacy key is read, and the live week of October 9th has a ranked list from all seven runs.
Under the old key list the same self-test fails three cases, the live replay at 0 of 7. The theme
counts are unchanged (the table regenerated byte for byte).

### 2. KIT LIFT: `workstation_cart` AT THE JUDGES' NAMED FIX (done, `assets/js/kit/interior.js`)

No. 47 built the cart in its chassis and it carried all nine frames. Every judge named its monitor
back in every round: "a flat monitor back with no leak", "a primitive vented monitor back", "a flat
monitor back with a stamped grille", "the monitor back a flat plate, the battery a block". Their
fixes: "a bevelled housing with VESA mount, vents and cable run, its rim leaking light" (reader
r2), "a VESA arm, cable runs and a moulded rear with a cool rim" (integrity r2), "vents, bevel and
a cool rim backlight on the housing" (craft r3), "seams and scuffing on the battery and surface"
(reader r3). The kit model carries every one: a rear cover extruded as a pillow whose widest
outline sits on the shell's back face and tapers to a raised electronics bay (smooth normals, so
the bevel is a moulding and not stepped bands), a parting line round the shell, recessed louvre
vents with angled blades either side of the bay, a VESA plate on four screws carried by a tilt
bracket and a riser, a cable from a strain relief down the arm and clipped down the post, and when
the screen is lit an additive card behind the shell whose blurred edge leaks the screen's cool
light round the housing. The battery has a parting line, a grip recess, a latch and a blank label,
and coat, surface and housing carry scuffs. The options are the chassis's own, so a deck written
against it builds unchanged; `glow` is now a declared option.

Replay: no. 47's slides 1, 3 and 4 copied from `runs/carousel/2026-10-09/slides/` and rendered
before and after into scratch, errors 0, because the shipped chassis's `installKit` returns early
once the kit defines the cart. Frame 1's monitor back went from a flat plate with a block and two
stamped grilles to a moulded rear with a rim of light (`out/2026-10-10/tmp/machine/n47/compare-01.png`).
The first proof found the rear cover's front bevel poking through the screen, which the hero page
at a three quarter front view showed as a blank beige panel; the cover was moved back so its front
cap sits 8 mm inside the shell, and re-proven. `examples/kit/sizes.py` 116 of 116.
`arsenal.py --check` exits 0. The shipped frames were not touched.

`precast_barrier` ("a rack of untextured slabs", "chamfered arrises, form-tie holes and base
grime") and `galv_column` ("spangle, weld bead and bolted plates") stay in no. 47's chassis, one
lift per pass, the cart being the model on all nine frames.

### 3. ESCALATED: A GRID'S PIECE COUNT AGAINST ITS OWN GROUND (`layout_check.py` is in lane, the fix is not)

Queue `grid-piece-count-reads-lit-ground-as-subject` at repeat 2 and its twin
`grid-ground-from-whole-outside`: nos. 43, 46, 47 and 48. Reproduced on no. 46's shipped frame 5
measured as a GRID: the frame's ground (the dark sky outside the rect) makes the lit pool the
subject and the nine dark lamps holes in it, 2 pieces where a reader counts nine. Every run worked
around it in the art, and no. 47's workaround (black between the carts) is the "small carts in a
void" three judges then named in every round.

Three readings of the rect's own ground were built and measured against no. 46, nos. 43 and 48's
passing frames, and synthetic fixtures (units, one lump, a bridged row, each on a lit pool that
fades to dark and on one lit across the rect, in three unit colours):

- **A per pixel local median** (window the rect's short side over sqrt(GRID_PIECES)): no. 46 to 7
  pieces, nos. 43 and 48 still pass. It splits ONE lump into 4 pieces on every fixture, because
  where the window is half lump the median sits between and the lump's outline breaks at its
  edge midpoints. A loosening. A full short side window fixes the lump on a lit floor and still
  splits it, and a bridged row, on a pool fading to the sky's colour.
- **A robust smooth floor fit** (a second order surface, the lowest with a peak, refit on its
  inliers): no. 46 to 5. It splits a lump into 4 to 8 pieces wherever the pool is not quadratic.
- **A morphological top hat** (the rolling ball background): reads the nine units as 1 to 3,
  because a structuring element larger than a unit is larger than the floor between units too,
  and still splits a light lump on a lit floor into 4.

So the change was built, measured and reverted, and nothing in `layout_check.py` moved. The gate
as it stands is right about lumps and wrong about dark units on a lit floor, and the readings that
fix the second break the first. **The robust count is the scene's, not the pixels'**: the chassis
knows each unit's mesh. Proposal for a maintainer: `TXT` (or `render.py`) reports, for every mesh
a frame tags `userData.gridUnit`, its projected screen box and how much of it survives occlusion,
into `render_report.json`, and `layout_check` counts units whose thumb scale boxes are visible and
do not overlap. Self-test: four separated tagged boxes pass, four overlapping boxes fail, one box
fails, and an untagged GRID falls back to today's pixel count. Owner: human
(`assets/js/txthree.js`, `.claude/skills/carousel-engine/render.py`). Until then a run whose GRID
stands on a lit floor declares it OBJECT_AND_CAPTION and says so in its record, as no. 46 did, and
never blacks the floor to pass.

### 4. ESCALATED: THE ARTICLE TEST SHOOTS A FIXED DATE (`tests/` is `human`)

Queue `article-test-screenshots-fixed-path` at repeat 2: nos. 44, 46 and 47 each found
`tests/article_edition.mjs` writing its screenshots to `out/2026-09-18/tmp/article-review/`, so
the run's own edition went unseen by eye until it was shot by hand. Fix for a maintainer: the test
takes the newest edition date, or the run date from an argument, for both the edition it loads and
the folder it writes.

### 5. DEFERRED, NOT REFUSED: `turboprop_caravan` AND THE AVIATION SET, `dry_van` AND ITS SIBLINGS (in lane)

No. 46's round 3 craft fix asks for the Caravan "once at real fidelity" (glazed windows with a
reflection, a lofted high wing whose span and chord read from any eye height, the cheat line as a
decal, a full tail). It is a larger build than the cart and is the next artwork slot's candidate if
no newer deck outranks it. `dry_van` is deferred a fifth time for the same reason as before.

### Carried, engine (`assets/js/txthree.js` is `human`), with this week's counts

No contact or grime, 6 runs and 14 rounds. Object in a void, 5 runs and 13 rounds. Render
artifact, 5 runs and 13 rounds (the 2026-10-06 item 4 proposal, grade in float, stands). Horizon
band or seam, 3 runs and 5 rounds. Unchanged in substance from 2026-10-07 item 3.

Also carried and re-escalated so the due check stays parked: `qa-glyph-run-as-rule` (repeat 2,
nos. 40, 41 and 45, no run since October 7th), `.claude/skills/carousel-engine/qa.py`, with the art
layer proposal and its self-test cases at 2026-10-07 item 2.

## 2026-10-12, the sixth weekly machine pass. Three changes, one escalation, three proposals, one deferral

Read from `out/2026-10-12/week_digest.md` (six shipped runs, October 6th to 11th) and the queue,
due early because `grid-piece-count-reads-lit-ground-as-subject` reached repeat 3 (nos. 46, 47, 48
and 49). `artwork_craft` was the lowest criterion on five of six decks, week mean 6.18, and
`variety` on four (mean 6.42). "Largest object unmodelled" was named on six decks in 17 rounds and
"primitive or low-poly model where a kit model belongs" on six in 16. All three changes answer
those two themes on the newest scored deck, no. 49, whose round 1 craft card ranked its kit steer
first and its bunk wall sixth. The account is in `ledger/carousel/upgrades.json` under
`2026-10-12 weekly` and the pass is recorded in `config/carousel/machine_pass.json`. Proofs and the
three verify scripts are in `out/machine-2026-10-12/tmp/` and die with the container.

### 1. KIT CATTLE: HEAD CARRIAGE, CLOSE DETAIL, ONE TOPLINE (done, `assets/js/kit/rural.js`, d92fd2d8)

No. 49 frame 8: "Close crop on the primitive kit steer. The hide texture is smeared, the back
contour is doubled ... The model is biggest exactly where it is weakest" (craft r1, ranked first),
and the round 3 fix "swap the smeared kit head for a higher-detail head". Queue
`kit-cattle-head-cannot-lower`: a head through a neck rail into a bunk could not be posed.

- `head: up | bunk | graze`. Bunk drops the poll under a rail (0.98 m on a Hereford) and reaches
  the muzzle forward to feed height (0.43 m). Graze pitches the face near vertical and solves the
  poll's height so the chin sits 6 cm off the ground. The neck, throat, dewlap, face blaze, eyes,
  ears and horns all follow, the ears and horns turned with the skull.
- `detail: close` halves the mesh cell (four times the vertices, under a second to build) and
  halves the colour border with it. The smear was the coat's colour living on 16 mm cells.
- The doubled topline was the barrel's rounded front edge with a round neck emerging under it. The
  withers now bridge onto the neck's crest and the neck blends with a wide fillet.
- Named parts `poll` and `muzzle` (empty nodes) say where a rail, bunk or tag goes, so a deck stops
  computing them from hand coordinates (the `kmake-recentres-after-make` shape, met again by no. 50).

`head: up` with `detail: standard` keeps the original mesh cache key and colour border, so a herd
changes only by the fillet. Residual: a few dark specks at the silhouette rim at close detail,
visible at 2x zoom, not at full size.

### 2. KIT PERSON: A NAMED SHIRT WINS ON EVERY SEED (done, `assets/js/kit/people.js`, 3ac366c2)

The verified bug inside queue `kit-person-head-reads-as-mannequin` (repeat 1): a plaid roll ignored
`shirt`. 15 of 120 seeds before, 0 after; the plaid is still drawn so no other draw moves.

### 3. KIT LIFT: `feed_bunk` WEATHERED AS A WORKING BUNK (done, `assets/js/kit/rural.js`, 073890f4)

No. 49's chassis bunk carried eight of nine frames. Craft r1 on frame 1: "the largest object and
the least modelled, a clean pale slab with hairline joints ... Run a grime and splash gradient up
the outer wall from its base with wear on the lip". Reader r1 and r2 on frame 5: "a cream U slab
with a navy interior", "grime on the lip", "residue and grime in the throat". The kit model keeps
the chassis's options, origin and `userData.throat`, and draws the weather per fragment from the
section's own coordinates: splash up every face (higher on the pen side), a fouled apron, wet throat
residue, joint stains, drips, a worn lip and a weathered grey. `wear: 0` is fresh precast for an
unset section. The first two tunings were measurable and invisible (a 0.12 m band on a near white
albedo), which is why the verify script measures the wall's foot against its own middle and holds
it to a computed floor rather than to "darker than before". `feedlot_pens` and `ear_tag` stay in the
chassis. As with no. 47 after the cart lift, no. 49's `installKit` now returns early, so a re-render
of that shipped deck needs the replay wrapper in the scratch pages.

### 4. ESCALATED: THE SCENE SHOULD SAY WHICH PIXELS ARE THE ACCENT AND WHICH ARE THE GRID UNITS (`human`)

Two `layout_check` pixel measures pushed the art into defects the judges then charged, on four
runs this week. GRID pieces: queue repeat 3 (nos. 46 to 49), item 3 of 2026-10-10 explains why
three pixel readings failed. ACCENT presence: queue `lit-accent-drifts-in-lab` (repeat 1) and
`accent-presence-forces-a-pool`: no. 48 rendered its granite unlit to be counted and every critic
called it flat paint; no. 49 grew its ear tag 1.9x and lit it; no. 50 laid an amber pool on the
water that all three judges charged as a decal in every round. A lit accent object drifts more than
12 Lab units off its hex under a low key, and widening that tolerance would be loosening the gate.

Proposal for a maintainer: `render.py` (or `TXT.snapshot`) renders an object id pass for meshes a
frame tags `userData.measure` (`accent`, `gridUnit`), the standard GPU picking technique of flat id
colours into a render target read back once, and writes per tag pixel counts at thumb scale and
screen boxes into `render_report.json`. `layout_check` then measures accent presence on the accent
object's own pixels and counts GRID units as tagged boxes that are visible and apart, falling back
to today's measures on an untagged frame. Self-test cases: an accent object at 0.2 percent of the
thumb under a low key passes where the Lab match fails; a tagged object off screen fails; four
separated units pass; four overlapping fail. Owner: human (`assets/js/txthree.js`,
`.claude/skills/carousel-engine/render.py`). Not checked against a source this pass, because the
turn's shared search budget was spent.

### 5. DEFERRED, NOT REFUSED: THE KIT PERSON'S MANNEQUIN LOOK (in lane)

Replayed no. 49 frame 9 and no. 48 frames 5 and 8. What a lift has to fix, seen at full size: the
long hair curtain passes through the back of the shirt at seed 5, the strands map reads as wood
grain, the hair is pale and smooth enough to read as a block under a warm lamp, the arms hang in an
A-pose and the hands are mittens. Each is geometry, and together they are a person lift of their
own rather than a tweak. No. 48's round 3 craft fix was to take kit people out of the frame's
subject, which is the run's answer until then.

### 6. PROPOSALS (`human`)

- `scorer-thumb-path`, repeat 1 (nos. 46 and 50): name `render/thumbs/slide-0N-thumb.png` and
  `final/thumbs/slide-0N-thumb.webp` in `.claude/agents/carousel-scorer.md` and the scorer brief.
- `article-token-drops-unit`, repeat 1 (nos. 45 and 49): `scripts/site/article_check.py` fails a
  rendered dollar figure whose quote carries a magnitude word the page dropped, and a doubled percent.
- `caption-ledger-opening-moves-stale` with `captions-derived-lists-lag-a-run` (nos. 44, 45, 47):
  Phase 16 names `ledger_check.py --derive` after the ledger update. The gate already catches it.

### Carried, with this week's counts

Engine (`assets/js/txthree.js`): no contact or grime, 5 runs and 12 rounds; object in a void, 5
and 11; render artifact, 4 and 11; sky colour, 3 and 5; horizon band, 1 and 3. Type on plates:
`TXDECK.punch` and soften patches read as dark plates behind labels and furniture on nos. 44 and 49
(`assets/js/txdeck.js` is `human`); the run's answer is to seat type on the dark field. Deferred
again, not refused: `turboprop_caravan` and the aviation set, `dry_van` and its siblings.

## 2026-10-15, the seventh weekly machine pass. Two changes, one deferral, two engine proposals

Read from `out/2026-10-15/week_digest.md` (five shipped runs, October 9th to 15th) and the queue,
due early because `kit-person-head-reads-as-mannequin` and `footer-veil-peaks-below-the-line` each
reached repeat 2 with no. 51. `artwork_craft` was the lowest criterion on three decks (week mean
6.36) and `variety` on four (mean 6.4). "Largest object unmodelled" was named on five decks in 15
rounds, "primitive or low-poly model where a kit model belongs" on five in 14, "object in a void"
on five in 10 and "type sitting on or fighting the art" on four in 4. The account is in
`ledger/carousel/upgrades.json` under `2026-10-15 weekly` and the pass is recorded in
`config/carousel/machine_pass.json`. Proofs and the two verify scripts are in
`out/2026-10-15/tmp/machine/` and die with the container.

### 1. KIT LIFT: `pro_camcorder` AND `bound_transcript` AT THE JUDGES' NAMED FIX (done, `assets/js/kit/interior.js`)

No. 51's craft card ranked the camcorder first on frame 3 in every round ("Primitive camcorder
dominates", r1; "Model a pro camcorder turned three-quarters", r3) and the transcript a white box on
frames 1, 4, 5 and 9 in rounds 1 to 3; the round 3 craft fix was "Model the transcript as a real
bound deposition transcript". Both are lifted under NEW names, because no. 51's `installKit` returns
early once the kit defines `deposition_transcript`, which would take all eight of its chassis models
out from under the shipped deck. The camcorder has a bevelled profile body, knurled zoom and focus
rings, a square petal hood, coated glass, a top handle with XLR block and mic, a viewfinder, a
hinged flip screen (`screenAngle`, `screenGlow`), a tally lamp (`tally`) and a fluid head tripod
with a pan bar and twin tube legs (`tripod`, `height`, `spread`). The transcript has a back cover
and a clear cover proud of a leaf block in three lifts, a binding strip with two slotted screw
posts, a greeked caption page, a lifted corner (`curl`), `open`, `face` and exhibit `tabs`.
`granite_stair`, `court_front`, `brick_office`, `lectern_rail`, `rule_page` and `loblolly_pine`
stay in no. 51's chassis.

### 2. THE FOOTER ROW WASH (done, `TECHNIQUE_LIBRARY.md` and `ILLUSTRATION_SYSTEM.md`)

The copied bottom veil spends its peak in the margin under the footer: on no. 51's chassis it is
0.20 at the top of the footer row, 0.24 at its centre and 0.28 at its foot against a 0.38 peak at
the canvas foot. Nos. 48, 50 and 51 answered with `N.knock`, a 0.82 blurred patch behind one line,
and the judges charged it as a plate on 50 and 51. The library now carries a full width, darken
only band at full strength across `.tx-site`'s own row, every length read off the DOM and the alpha
held under the 0.55 line `deck_chassis.py` already draws. Doctrine, because there is no chassis
template in this lane: each run writes its own chassis (`daily`). **If a chassis keeps the knock
after this, the next step is a measure in `deck_chassis.py`**: a darkening fill at or over 0.55
drawn over one element's own `getBoundingClientRect`, with a dated cutoff so shipped decks stay
green, its self-test replaying no. 51's `N.knock` red.

### 3. DEFERRED A SECOND TIME, NOT REFUSED: THE KIT PERSON (in lane, queue repeat 2)

Measured this pass rather than guessed. An A/B of the hair material on official seeds through the
engine, the 1.12 brightening and the pale 0.55 sheen removed and roughness raised, changed nothing
visible at full size (`out/2026-10-15/tmp/machine/hab/ab.png`). So the helmet read is the hair
SHELL's geometry, a smooth cap with one parting groove, and the mannequin read is the stiff A-pose
and the mitten hands, which is the 2026-10-12 diagnosis confirmed. It is one person lift: a hair
shell broken into locks at the hairline and crown, relaxed arms with a bend at the elbow, four
fingers and a thumb at `detail: close`. Add `attire: 'robe'` for `role: 'official'` with it, a
black judicial robe with a yoke and full sleeves, because no. 51's eight seated justices were drawn
in business suits and read as mannequins at 3 percent of the frame height, where a robe is what
says "court". A change to the default person re-renders every shipped deck's kit people, today's
frame 7 among them, so it wants its own pass and its own before and after on nos. 48, 49 and 51.

### 4. ESCALATED: TWO ENGINE CHANGES (`assets/js/txthree.js` is `human`)

- `snapshot-stages-interiors-to-sky-hue` (no. 51 frames 3 and 8, pixel rounds 1 to 3): `TXT.snapshot`
  stages by default and fogs a `TXT.interior` room toward the world's sky hue, so a walnut room read
  as an object in a navy void until the frame passed `stage: false` and set an environment
  intensity of 0.03 on every room mesh. Proposal: skip the stage fog and the sky's environment for
  a scene that holds an interior room. Theme count: object in a void, 5 runs and 10 rounds.
- `lastlight-horizon-warm-band-behind-type`, repeat 1 (nos. 46 and 51): a per-frame horizon veil in
  `TXT.stage`. Theme count: horizon band or seam, 2 runs and 3 rounds.

### 5. DEFERRED, NOT REFUSED (in lane)

`hearing-bench-too-wide-for-portrait` (no. 51 frame 7, every judge in rounds 1 to 3): a
`hearing_dais` option for a raised, tighter horseshoe or a second tier so a court of nine fills a
4:5 frame's middle third. Carried with the person lift above, since both are the bench frame. The
aviation set and `dry_van` with its siblings are deferred again behind newer decks.

### Carried, with this week's counts

No contact or grime, 4 runs and 8 rounds; dead or empty region, 4 and 8; value strobe, 4 and 5;
flat 2D overlay, 2 and 6; render artifact, 2 and 4. No gate changed this pass, so GATE_LESSONS is
unchanged. No frontier scan this pass: the time went to the two proofs.

## 2026-10-16, the eighth weekly machine pass. Two kit lifts, two engine proposals, three carried

Read from `out/2026-10-16/week_digest.md` (five shipped runs, October 10th to 16th) and the queue,
due early because four items stood at repeat 3 or more after no. 52. `variety` was the lowest
criterion on four decks (week mean 6.5) and `artwork_craft` on three (mean 6.4). "Largest object
unmodelled" was named on five decks in 15 rounds, "primitive or low-poly model where a kit model
belongs" on five in 14, "object in a void" on five in 8, "no contact or grime" on four in 8, "dead
or empty region" on four in 6, "type sitting on the art" on four in 5. The account is in
`ledger/carousel/upgrades.json` under `2026-10-16 weekly`, and the pass is recorded in
`config/carousel/machine_pass.json`. Proofs are in `out/2026-10-16/tmp/machine/` and die with the
container.

### 1. KIT PERSON: RELAXED ARMS, HAIR IN LOCKS, A BEARD BELOW THE CHEEK (done, `assets/js/kit/people.js`, a16dc485)

The queue's `kit-person-head-reads-as-mannequin`, deferred on October 12th and 15th, was named on
nos. 48, 49, 51 and 52, four of the week's five decks. Rendered at full size before touching it
(seeds 1 to 5 and 8, standing, seated officials, walking, a head close-up and a hand close-up), the
mannequin read had four causes, all geometry: arms hanging straight and splayed alike; a hair shell
of even thickness with one clean hairline; a strand albedo of full-height streaks that read as wood
grain; and a full beard whose cheek line climbed to the cheekbone, so seed 8 without a hat wore a
mask. Each is fixed without a new random draw, so every seed keeps its shirt, hair, hat and build,
which the before and after lineup shows. Carried: a judicial robe for `role: 'official'` (no. 51's
bench), the long curtain's front edge beside the neck, a face of one value under a warm key.

### 2. KIT LIFT: `crossover`, A LOFTED BODY, WITH `sensors: true` (done, `assets/js/kit/vehicles.js`, fa47390f)

No. 52's robotaxi was the kit `suv` scaled, and every judge in rounds 2 and 3 named it a boxy toy on
frames 1, 2, 4 and 6. The cause is the kit's construction rather than the SUV's proportions: every
kit car is a side profile extruded across its width, so the sides are the extrusion's flat caps,
which no deform can curve. `crossover` is lofted section by section. Lifted under a new name,
because no. 52's `installKit` returns early once the kit defines `robotaxi`. `terminal_curb`,
`curb_bollard`, `road_stud`, `standing_water` and the low detail car field stay in no. 52's chassis.

### 3. ESCALATED: TWO ENGINE CHANGES (`assets/js/txthree.js` is `human`)

- `standing-water-no-reflection` (no. 52 frames 3 and 4, every judge in all three rounds read the
  flood as an opaque dark plane that mirrors nothing; frame 6 needed a mirrored twin on a raised set
  and frame 4 hand laid lamp streaks). Proposal: `TXT.water(R, { ripple, tint, depth })`, a
  translucent rippled water material over a planar reflection (a `Reflector`-style mirror render of
  the scene clipped at the water plane, its normal perturbed by the ripple map), so a lamp and a car
  body mirror and break up. Theme counts: object in a void, 5 runs and 8 rounds; flat 2D overlay, 1
  and 3. Verification for the maintainer: no. 52's frame 3 re-rendered, a lamp's reflection present
  in the water band and absent with the option off.
- `stage-fog-takes-the-far-bank` (no. 52 frame 3: `TXT.stage` fogs from just behind the subject, so
  the creek's far bank and ledges vanished, and opening `behind` lit the tree crowns behind the dek
  instead, which qa then failed). Proposal: a `keep` option naming a background group that the stage
  fog spares, fogging only the sky band behind the type. Theme count: dead or empty region, 4 runs
  and 6 rounds.

### 4. CARRIED, ESCALATED AGAIN (`human` and `.claude`)

- `qa-glyph-run-as-rule`, now with no. 52 frame 3 (a dek over lit oak foliage read as a 770 px rule;
  the crowns were darkened to 5 percent albedo to pass). Still `.claude/skills/carousel-engine/qa.py`,
  a maintainer's edit, with the proposal and its self-test cases in 2026-10-07 item 2.
- `grid-piece-count-reads-lit-ground-as-subject`, now with no. 52 frames 5 and 7 (floors laid as
  unlit pads to pass, and a lit apron the round 1 judges asked for put frame 7 back to one piece).
  The id pass proposal stands (engine and `render.py`, 2026-10-12 item 4). This is five decks now
  where the gate decided the lighting of a frame against what the judges asked for.
- `article-test-screenshots-fixed-path`, now with no. 52. `tests/article_edition.mjs` is `human`
  (2026-10-10 item 4).

### 5. DEFERRED, NOT REFUSED

`sources-block-needs-document-titles` (no. 52 only): the clean fix is two halves, a `document`
field in the fact checker's schema (`.claude/agents/carousel-fact-checker.md`, a maintainer's) and
`claims_check.py` holding a dated run to it at Phase 6, and `claims_check --self-test` requires the
agent's example to carry every required field, so the in-lane half alone would put the two copies of
the schema out of step. Proposal for a maintainer: add `"document": "the source's own title"` to
the agent's JSON example and `document` to `claims_check.REQUIRED` for runs after the edit, in one
commit. `sky-banding-needs-deband-in-engine`, the aviation set and `dry_van` stay deferred.

### Carried, with this week's counts

Value strobe or undeclared tonal cut, 4 runs and 5 rounds; grass or scatter, 2 and 5; render
artifact, 2 and 4; horizon band, 2 and 3. No gate changed this pass, so GATE_LESSONS is unchanged.
No frontier scan: the pass spent its time on the two proofs, read at full size.

## 2026-10-21, the ninth weekly machine pass. One kit lift, three gate and tool changes, one deferral, five proposals

Read from `out/2026-10-21/week_digest.md` (six shipped runs, October 15th to 21st) and the queue.
The pass was due early because three items stood at repeat 2 after no. 56: the kit person, the
audition rebind and the detail floor. `artwork_craft` had the lowest week mean (6.52) and was the
lowest criterion on three decks, and `variety` was lowest on three. "Primitive or low-poly model
where a kit model belongs" was named on all six decks in 16 rounds, "type sitting on or fighting the
art" on six in 12, "largest object unmodelled" on five in 13, "dead or empty region" on five in 9,
"no contact or grime" on five in 7, "value strobe" on five in 7 and "object in a void" on four in 7.
The account is in `ledger/carousel/upgrades.json` under `2026-10-21 weekly`, and the pass is recorded
in `config/carousel/machine_pass.json`. Proofs are in `out/2026-10-21/tmp/machine/` and die with the
container.

### 1. KIT LIFT: THE MACHINE SHOP, AT THE JUDGES' NAMED FIX (done, `assets/js/kit/industry.js`)

No. 56's top ranked artwork defect in rounds 1 and 3 was frame 8's control pendant, "a rounded slab
with 36 calculator keys", named by all three judges in all three rounds. The round 1 fix: "Model the
pendant at full detail: bevel, e-stop mushroom, MPG handwheel, feed/spindle override knobs and a
glass screen". Round 3: "a graphite enclosure, a knurled handwheel and recessed keys raked from the
left". The chips were "flat C rings" and the vise "a plain block".

Lifted under NEW names, because no. 56's `installKit` returns early only on `machining_centre`, and
`K.define` throws on a second definition of any of its other names:

- `cnc_pendant`: a chamfered front frame; the screen behind its own bevelled bezel under a coated
  glass; seven soft keys; a keypad sunk in a raised surround so the keytops sit under it, dark caps
  with light legend bars (never lettering) and a mid grey function row; feed and spindle override
  knobs whose grips are fluted geometry, each with a pointer and an arc of eleven ticks; a knurled
  handwheel (sixty ridges in the geometry) on a graduated dial with a crank knob; cycle start and
  feed hold in chrome bezels; a key switch; an e-stop, a red clearcoat mushroom on a yellow collar;
  a rubber grab handle; vents and screws behind; and the yoke slide 8 had to hand-build, with its top
  published as `userData.parts.mount`. Options: housing, screen (an unlettered UI when on), yoke, tilt.
- `vertical_machining_centre`: no. 56's machine, carrying a `cnc_pendant` whose arm now runs into
  the yoke, and `chips: true` as curled helical ribbons. The first proof's ribbon was wider than its
  helix pitch and closed into washers, so the ribbon is 1.2 mm on a pitch of 3.5 mm or more.
  `userData.parts` names pendant, table, part and spindle, so a frame aims at a part rather than at
  model coordinates (the queue's `kmake-recentres-wall-hung-models` asked for that).
- `mill_vise` (a flanged cast body with two clamp slots each side), `machined_housing` (no. 56's
  illustrative part) and `machine_pad` (the empty bay, with `tape` as a hex and `tapeLit` drawing the
  tape outside the tone curve, which no. 56 frame 6 needed to meet the accent presence floor).

Proof: before and after pages through the carousel engine in no. 56's own world and key
(`out/2026-10-21/tmp/machine/shop_pages.py`: the machine three quarter, a pendant close on the
machine, the pendant alone, the table with chips), read at full size, and
`examples/kit/build.py --family industry --names cnc_pendant,vertical_machining_centre,mill_vise,machined_housing,machine_pad --world lastLight --surface concrete`
rendered clean. `python3 examples/kit/sizes.py` exits 0, 125 of 125 models. Today's frames 1 and 8,
re-rendered with and without the change, are pixel identical, because no name, material key or
random draw the deck uses moved. ARSENAL.md rebuilt.

### 2. DEPTH FLOOR: A ROOM IS A GROUND (done, `scripts/carousel/depth_floor.py`)

Queue `depth-floor-wants-a-literal-ground-in-interiors` (no. 55) and
`interior-floor-zfights-a-ground-at-range` (no. 56). `depth_floor` knew a ground plane only by the
call `TXT.ground`, so a frame standing in a `TXT.interior` room was refused as "draws no ground
plane, so its solids float", although `TXT.interior` lays its floor by calling `TXT.ground` itself.
Every one of the eleven room frames in nos. 55 and 56 laid a second ground to pass, and on no. 56
frames 5 and 6 the two planes z-fought into banding from 120 m, cured only by lifting the second
ground and every object 0.2 m. Replayed: both decks with the second ground removed fail the floor
before the change (4 and 3 of 9 staged) and pass after it (9 of 9). A bound `interior` call now
grounds a frame and carries the plane's depth cue. The self-test adds that a room frame stages,
that naming the method without calling it or calling it on an unbound name grounds nothing, and
that the engine's `TXT.interior` lays its floor as an unconditional top level statement, with two
fixtures proving that check goes red on a floor behind an option and on a room with no floor.

**Proposed GATE_LESSONS entry (the file is `human`):** "A gate that knew a ground by the name of
the call. `depth_floor` read `TXT.ground(` and refused every room frame, though the room calls it
inside the engine. Two decks laid a second plane under eleven frames to pass, and the two planes
z-fought on the frames the gate was protecting. What to check instead: read the thing a helper
builds, and bind the exception to the engine's own source in the self-test, so the day the engine
stops building it the exception goes red. Generalises to: any static gate that recognises a
construct by its call name will refuse the same construct built one call deeper, and a run will
satisfy it by building it twice."

### 3. DETAIL FLOOR: THE QUEUE'S FIX REFUSED, THE FAILURE NAMES THE CURE (done, `scripts/carousel/layout_check.py`)

Queue `detail-floor-pushes-dark-plates-to-graph-paper` at repeat 2: nos. 53, 55 and 56 met the
detail floor on a near black plate, answered it with a ruled grid or rows of ticks, and every judge
in every round charged those frames as graph paper. The queue proposed counting a cell as detailed
by its contrast relative to its own mean. **Refused as a loosening, by measurement.** sRGB levels are
already close to even in perceived lightness: the floor's 6 levels are a step of 1.8 L* at level 8,
2.5 at 15, 3.0 at 25 and 2.3 at 128, so the floor already asks less of a deep dark plate than of a
grey one, and a relative measure would ask less again exactly where it fired. What recurred was the
run's answer, so the failure message, which is what a run reads when the floor fires, now prints the
rect's median level and the L* step the floor is there, refuses a ruled grid by name, and names the
answer that holds: the subject's own modelled features inside the rect (joints, cuts, fixtures, wear
in the albedo, a pool falling off across them), or a rect drawn round the subject rather than the
plate it stands on. Threshold, measurement and every existing result unchanged; today's deck
measures as before. The self-test adds that the failure names the cure, and that the floor's step is
smaller near black than at mid grey, which is the fact the refusal rests on.

### 4. ARSENAL: THE TXT.stage ROW CARRIES ITS UNIT (done, `scripts/carousel/arsenal.py`, ARSENAL.md)

Queue `stage-behind-depth-given-in-metres` at repeat 1: nos. 54 and 56 passed `behind` and `depth`
as metres (10 to 30 and 30 to 90 on no. 54, 3.5 and 4 on no. 56). The engine's header says both
are fractions of the subject's distance, and the row a run reads in ARSENAL.md is the two-line
comment over the function, which does not. `arsenal.py` now appends the unit to that row ONLY while
the engine's own text still says it, and withdraws it when the engine stops, so the note can never
describe an engine that changed. Self-tested against the real engine both ways. The warning inside
`TXT.stage` is item 6.

### 5. DEFERRED, NOT REFUSED: THE KIT PERSON

Queue `kit-person-full-length-reads-as-mannequin` at repeat 2: nos. 54 (no hand reaches the chain,
a pale seam down the jacket back, string hair), 55 (hands detached, a floating cap, smooth fabric)
and 56 (the machinist a game asset mannequin to the pixel critics in both rounds, a stray brim line
at the face). Every named cause but the reach is DEFAULT geometry in `assets/js/kit/people.js`, and
no. 56's frames 4 and 9 render a kit person, so this pass could not touch it without moving the
frames of a deck still in its run. A `grip` pose alone answers no. 54 only. It is the next pass's
first artwork item, or any run's Phase 17 once no. 56 has merged: render seeds 23 and 56 as worker
with a cap and a hard hat from behind and at the face, find the seam (the garment weld at the back,
`sdfMesh` and the shell's latitude weld) and the brim line, then add `pose: 'grip'` with a target
point solved by two-bone reach and a closed hand.

### 6. ESCALATED: FIVE PROPOSALS FOR A MAINTAINER

- **Engine (`assets/js/txthree.js`): a closed room keeps the sky out.** Queue
  `lastlight-fill-paints-a-closed-room-navy` (no. 56 frame 8: a close in a ceilinged `TXT.interior`
  room kept a saturated navy field behind the pendant at environment intensity 0.06 with the stage
  fog pushed back, and all three judges in all three rounds named it the one frame outside the deck)
  and `snapshot-stages-interiors-to-sky-hue` (no. 51 frames 3 and 8, the walnut room fogged to the
  sky's navy). One defect on two decks. Proposal: when the scene holds a `TXT.interior` room with a
  ceiling, the lastLight hemisphere fill and rim, the environment and the stage fog take the room's
  own wall value rather than the sky's, and the stage veil is skipped. Theme count: object in a void,
  4 runs and 7 rounds. Verification for the maintainer: no. 56 frame 8 re-rendered, the field behind
  the pendant measured within a few Lab units of the wall's own hex and no longer blue.
- **Engine: `TXT.stage` warns on a unit error.** Console warn when `behind` or `depth` puts the
  fog's start further from the subject than the subject is from the camera by some multiple the
  maintainer chooses, naming the unit. Nos. 54 and 56.
- **Kit registry (`assets/js/txkit.js`): `anchor: 'wall'`.** Queue `kmake-recentres-wall-hung-models`
  at repeat 1 (nos. 55 and 56): `K.define` takes `anchor: 'wall'` (back on z 0, face on +z) and K.make
  never re-centres it. The machine shop lift avoids it with `keepOrigin` and `userData.parts`.
- **The owner's rule: a type-only rebind of the audition.** Queue
  `audition-rebind-after-every-panel-repair` at repeat 2: nos. 54, 55 and 56 spent nine, eight and
  four art director readings, several only because a hook or a dek changed. The queue's fix, keeping
  an accepted entry when only the DOM strings changed, would let an approval survive a changed image,
  which CLAUDE.md, `prompts/carousel_studio.md` and `art_preflight.py` all forbid, and the cover
  entry no. 56 saw dropped is that rule working. If the owner wants the cost down, the route that
  keeps the rule: `render.py` records a hash of the art canvas before the type is laid, and when only
  the type changed `art_preflight` marks the entry `type_only`, so the reviewer reads the new type
  over the reviewed art against a narrower brief, still a fresh reading. `render.py` is under
  `.claude/skills` and the brief is the studio prompt, both a maintainer's.
- **GATE_LESSONS** gets the entry in item 2, and the detail floor's refusal in item 3 is worth a
  line under entry 77's "edge density is not detail": a proxy's floor must also not be argued down
  for the case it fired on.

### Carried, with this week's counts

`qa-glyph-run-as-rule`, `grid-piece-count-reads-lit-ground-as-subject` and
`article-test-screenshots-fixed-path`, none met since no. 52 on October 16th, are carried at their
maintainer's files (2026-10-07 item 2, 2026-10-12 item 4, 2026-10-10 item 4). "Type sitting on or
fighting the art", six runs and 12 rounds, is the week's second theme and got no change: its evidence
is a different collision on each deck (an arm post under a dek line, a knob under the footer, a pole
through a dek's edge, crowns behind a dek), and the honest gate for it, the projected box of each
modelled part against the type boxes, needs the id pass already proposed (2026-10-12 item 4). No
frontier scan: the pass spent its time on the proofs, read at full size.

## 2026-10-22, the tenth weekly machine pass. One kit lift, two gate and tool changes, three proposals, carried items

Read from `out/2026-10-22/week_digest.md` (six shipped runs, October 16th to 22nd) and the queue.
The pass was due early on three repeat offenders: the kit person (repeat 3), the audition rebind
(repeat 3) and the caption ledger's exclusions (repeat 2). `artwork_craft` had the lowest week mean
(6.62); `variety` was the lowest criterion on four decks. "Primitive or low-poly model where a kit
model belongs" was named on all six decks in 16 rounds, "type sitting on or fighting the art" on six
in 14, "largest object unmodelled" on five in 13. The account is in `ledger/carousel/upgrades.json`
under `2026-10-22 weekly`; the pass is recorded in `config/carousel/machine_pass.json`. Proofs are in
`out/2026-10-22/tmp/machine/` and die with the container.

### 1. KIT PERSON: THE UNTUCKED SHIRT AND THE VEST (done in part, `assets/js/kit/people.js`, 5560bfd9)

Reproduced first, through the engine in the lastLight world: no. 57 frame 9's own call (worker,
look_up, seed 14, no vest, dark shirt) from behind and in front, and workers at seeds 23 and 56 with
a cap and a hard hat. What read as a mannequin at full size, in order of how much of the figure it
took:

- **A peplum.** Every untucked shirt wore a second, wider tier over the hips with a ledge on top and
  a ragged pale lower edge, the "ragged hem" every judge named in no. 57's round 1. Cause, read in
  the code: the shirt's rows below the waist cleared only the seat TABLE, and the trousers are the
  seat and both thigh tubes, whose tops stand wider. A clearance band over the real trousers caught
  it, joined with a hard min and cut flat at the waistband. A smooth-min fillet was tried first and
  made it worse (a jagged ridge on top of the same tier). What shipped: each row below the waistband
  is measured against the trousers (32 bearings, marched to the surface) and only the semi-axis a
  point presses on grows, with a row added at the waistband, so the cloth hangs straight off the hips.
  The hem is a rounded bead, because a plane cut is a crease narrower than the 1.6 cm mesh grid and
  surface nets laid it down as a sawtooth. No random draw added, so no seed's other choices move.
- **A ragged fringe under every vest.** The vest sat a fixed 1.3 cm off the torso table and the
  untucked shirt stood further out, so it broke through the vest's lower edge on every untucked
  worker. Each vest ring now walks its own superellipse against the shirt's torso field and grows
  until it clears it, capped. Measuring against the whole shirt was tried first and ballooned the
  vest into a barrel, because the sleeves are in that field.

Proof: before and after at full size on all six views and on no. 57 frame 9's call re-rendered in a
copy of the frame (the tier at the waist is gone, nothing else moved); a pose sheet (read, walk at
four seeds, official, sit_read, hands_on_hips, a crowd of 14) shows no balloon or new clipping.
`examples/kit/build.py --family people --world lastLight --surface concrete` renders clean through
render.py, and `python3 examples/kit/sizes.py --out out/2026-10-22/tmp/machine/person/sizes` exits 0,
125 of 125. Today's shipped deck is untouched; its frame 9 would render differently if re-rendered
after this commit, and art_preflight on a shipped run reads no asset hashes.

**Measured and NOT shipped:** the bare forearm. On no. 57 frame 9's call it measures C* 52 (median,
L* 46). The skin's salmon sheen (0xff9f86) looked like the cause and is not: a near neutral sheen
moved it to C* 51, so the change was reverted. The saturation is the `SKIN` palette's albedo under a
warm key. The next pass should take the palette to a published skin tone standard (the Monk Skin
Tone Scale is the candidate; its hex values could not be confirmed from Google's own page this pass,
and a secondary source differed in the last digit on four of them, so none were typed in), keeping
nine entries so a deck's `skin: <index>` keeps its order. Also still open: the `grip` pose (no. 54),
the vest's cut (a flat-topped tube with no armholes, which reads as body armour from the front), the
collar's sawtooth neck opening (a 1.2 cm bead was tried and did not clear it), and the cap brim's
pale edge line.

### 2. CAPTION EXCLUSIONS: THE BRIEF IS ITS OWN DERIVATION (done, `scripts/carousel/ledger_check.py`, CAPTION_CRAFT.md, 43e9e72d)

Queue `caption-ledger-opening-moves-stale` at repeat 2 (nos. 44, 45, 57) and its duplicate
`captions-derived-lists-lag-a-run`. Not a drift: `derived_lists` slices the entries BEFORE the
newest date, by design, because check 2 holds the newest caption to them. So the stored arrays are
what the newest caption was held to, and they omit its own moves by construction. The routine's
Phase 10 and CAPTION_CRAFT.md both told the next room to read them, so every room was one run behind
before it wrote, and `--derive` could never fix it because the lists were never wrong for the
question they answer. Replayed on the real ledger today: the stored `opening_moves_recent` lacks
today's "the who", and `--exclusions` carries it. `ledger_check.py --exclusions` prints the next
room's brief as JSON, from every entry at the doctrine's own windows; nothing that judges the stored
lists changed. Five self-test cases; three go red if the brief is taken the old way.

### 3. TYPE SPINE AS RENDERED (done, `scripts/carousel/coherence_check.py`, dd375c3c)

Queue `type-spine-reads-html-only` at repeat 1 (nos. 50 and 57), and one cause of the audition
rebind at repeat 3. The spine read `font-size: Npx` strings in each slide's HTML, so a deck sizing
its furniture once in chassis CSS failed while rendering 24px furniture on all nine frames, and both
runs answered it with a no-op size written into every slide: a gate satisfied by text no reader sees,
and on no. 50 an edit that changed every HTML hash and threw away an accepted art review. The spine
now reads `render_report.json`'s computed `font_px` when the report covers every slide by name, and
the HTML strings otherwise. A first cut skipped decorative nodes and the sweep caught it failing no. 3
(2026-08-19), whose furniture is marked decorative, so decorative nodes count. Swept: all 54 shipped
decks pass. Replayed: no. 57 with every inline size stripped fails the old reading and passes this
one. Five self-test cases; three go red without the report reading.

**Proposed GATE_LESSONS entry (the file is `human`):** "A gate that read the declaration and not the
render. coherence_check looked for a size string in each slide's HTML, so furniture sized in the
chassis CSS failed it and two runs wrote a size no reader sees into every slide to pass, which on
no. 50 also discarded an accepted art review. What to check instead: the size the browser computed,
which render.py already records. Generalises to: a static gate that reads WHERE a thing is written
will be satisfied by writing it there, whether or not it takes effect."

### 4. PROPOSALS FOR A MAINTAINER

- **`prompts/daily_routine.md` Phase 10:** replace "Take the exclusions from
  `ledger/carousel/captions.json` before anybody writes" with "Take the exclusions from
  `python3 scripts/carousel/ledger_check.py --exclusions` before anybody writes". Until then a run
  reading the routine literally still briefs its room one run behind; CAPTION_CRAFT.md says
  otherwise and the caption director reads that file.
- **GATE_LESSONS:** the entry in item 3.
- **The audition rebind** stands as written in 2026-10-21 item 6 (a canvas-only hash in render.py
  and a type-only re-reading in the studio brief), now at repeat 3 with no. 57's seven readings.

### Carried, with this week's counts

"Type sitting on or fighting the art", six runs and 14 rounds, got no change for the reason 2026-10-21
gave: a different collision on each deck, and its honest gate needs the id pass (2026-10-12 item 4).
`qa-glyph-run-as-rule`, `grid-piece-count-reads-lit-ground-as-subject` and
`article-test-screenshots-fixed-path`, none met since no. 52, are carried at their maintainers' files.
`detail-floor-pushes-dark-plates-to-graph-paper` is carried until a run meets the floor again.
`kit-metal-mirrors-navy-sky-as-accent` reached repeat 1 today (no. 57's brass datum) and is the next
kit materials item. No frontier scan: the time went to the proofs, read at full size.

**For the run, not this pass:** `python3 scripts/carousel/arsenal.py --check` reports ARSENAL.md
stale from line 406, because today's chassis `assets/js/deck/2026-10-22-stair.js` is not yet in its
list of earlier chassis. Nothing in this pass caused it; regenerate before the push.

## 2026-10-23, the eleventh weekly machine pass. Two kit lifts, one tool and gate, four proposals

Read from `out/2026-10-23/week_digest.md` (six shipped runs, October 17th to 23rd) and the queue.
Due one day after the last pass because `article-token-drops-unit` reached repeat 2 with no. 58.
`artwork_craft` had the lowest week mean (6.65) and was the lowest criterion on three decks;
`variety` on three. "Primitive or low-poly model where a kit model belongs" was named on six decks
in 16 rounds, "type sitting on or fighting the art" on six in 14, "value strobe or undeclared tonal
cut" on six in 10, "largest object unmodelled" on five in 13. The account is in
`ledger/carousel/upgrades.json` under `2026-10-23 weekly`; the pass is recorded in
`config/carousel/machine_pass.json`. Proofs are in `out/2026-10-23/tmp/machine/` and die with the
container.

### 1. KIT LIFT: `patient_wristband` AT THE JUDGES' NAMED FIX (done, `assets/js/kit/interior.js`, 5a58238a)

No. 58's round 3 ranked frame 5 the weakest frame on all three judge cards. The chassis band was an
open `CylinderGeometry` pair, single sided, with no strap, label or closure, and every pixel round
read it as an open C-ring or a napkin ring. The fixes, in substance: "a closed vinyl loop with real
thickness and double-sided material, add a flat ID tab" (integrity), "a flat strap with a snap tab
and an ember tab" resting on the ledge (craft), "a flat vinyl strap with a white label patch and a
snap, not a ring" (reader). The kit model is a solid strap swept along the loop with all four faces
wound outward, a raised label patch with a greeked barcode and name lines, the free end overlapping
the band under a plastic snap and running on as a tail with adjustment holes, and an alert clip in
`tab`. It lies on its side by default, the way a band rests, so a camera above sees a strap and a
label rather than a bore; `pose: 'edge'` stands it on a flattened foot with the tail rising (a
falling tail held the first proof's band off the ground). The strap is matte: a clearcoat mirrored
the lastLight navy down every shaded face. Lifted under a NEW name because no. 58's `installKit`
defines its own `wristband` unless the kit has `record_card`.

### 2. KIT LIFT: `index_card_drawer`, THE PITCH DERIVED FROM THE LENGTH (done, same file, 8ed98838)

Queue `card-drawer-spacing-ignores-length` and no. 58's second ranked frame in rounds 1 and 3.
Replayed in the engine (`out/2026-10-23/tmp/machine/replay/`): the chassis `card_drawer` puts its
cards from z -0.141 to 0.178 at every length, past both end walls at length 0.24 and 0.3. The kit
model derives the pitch from the inside length, keeps every card inside at 0.24 to 0.46, and throws
on a count that can't fit (1,200 cards in 0.12 m) rather than drawing through its walls. Guide cards
now stand proud with stepped tabs, which is what makes blocks of ten read as blocks; a follower
plate holds the last block; the front is a bevelled panel with a label holder and a cup pull, and
`flagFront` puts the flagged block nearest the camera, which is the judges' composition. The rest
of their fix (end wall to end wall, the front a thin lit lip) is the frame's camera.

### 3. FIG LINES CARRY ONLY WHAT A SLIDE READS (done, `scripts/carousel/fig_inject.py`, `shipped_check` "fig lines", a8b1c940)

Queue `make-slides-rewrites-every-frame` (nos. 45 and 58). Nos. 57 and 58 both read figures in
frame code through one `window.FIG` line per slide, written by their own scripts as the whole of
figures.json into every slide, so one added figure changed nine hashes, and no. 58 lost its bound
three-frame art review twice. `fig_inject.py --run <dir>` writes each slide the figures its code
reads, in figures.json's order, and writes a file only when its line changes; a name figures.json
lacks fails, and a dynamic reader gets everything and is named. Its self-test replays the runs'
whole-dict writer and goes red on it. Replayed on nos. 57 and 58: figure_bearing passes before and
after. `gate_wiring` refused the tool while nothing ran it, so `shipped_check` holds every deck
after October 23rd to it (CURRENT scope, older decks noted), with three self-test cases.

### 4. PROPOSALS AND ESCALATIONS

- **`article-token-drops-unit`, repeat 2 (nos. 45, 49, 58), for the RUN, not a maintainer.**
  The 2026-10-12 escalation said `article_check.py` is not the upgrade lane, which is true and
  incomplete: `scripts/site/**` is `daily` (ownership.yaml, narrowed 2026-08-30 so a routine fixes
  its own breakage). `article_edition.py`'s number token already carries the quote's `%`
  (`TOKEN`, the `number` branch's regex ends `%?`), so `{{number:c15}}%` prints "10%%". The check:
  refuse a number token followed by `%` in the source, or `%%` after expansion, and a money token
  whose quote carries "million" or "billion" the rendered figure dropped.
- **Engine, `TXT.stage` keeps a key off part of the scene** (`assets/js/txthree.js`, human). Queue
  `stage-pool-does-not-dim-neighbours`: no. 58 frame 6's declared VALUE CUT never rendered (canvas
  mean 45.6 against frame 3's 44.3) and every round 2 and 3 judge charged it. Digest theme "value
  strobe or undeclared tonal cut", six runs and 10 rounds. A `dim: [objects]` option, or a light
  layer per subject, would let a frame darken its neighbours with the light rather than the grade.
- **txbench relief casts too faint under a low deck key** (`assets/js/txbench.js`, human). Queue
  `txbench-relief-cast-faint`: no. 58 frames 4 and 8 measured cast_fraction 0.016 and 0.025 and every
  judge read them as flat plates or a bar chart.
- **GATE_LESSONS entry** (`human`): "A writer whose output for one item depended on another. Two
  runs wrote every computed figure into every slide, so a figure added for one frame changed nine
  sources and discarded a review bound to their hashes. What to check instead: that each artifact
  carries only what it reads, so an edit moves only what it means to. `fig_inject.py` and
  shipped_check 'fig lines'."

### Carried, with this week's counts

"Type sitting on or fighting the art", six runs and 14 rounds, got no change for the reason the last
two passes gave. `record_card`, `card_holder`, `sorting_tray`, `card_stack` and `shale_ledge` stay
in no. 58's chassis; none was a ranked defect. No frontier scan: the time went to the proofs, read
at full size.

**For the run, not this pass:** `python3 scripts/carousel/shipped_check.py` is red on
`2026-10-23 ledgers` before and after this pass (12 problems, first: topics.json's topic prose says
'three' and the run computed [] for those counts). It is the run's ledger, not the machine.

## 2026-10-24, the twelfth weekly machine pass. One kit lift, one gate, three proposals, carried items

Read from `out/2026-10-24/week_digest.md` (six shipped runs, October 18th to 24th) and the queue.
Due one day after the last pass because six queued items carry repeat 2 or more. `artwork_craft`
had the lowest week mean (6.6) and was the lowest criterion on four decks of six. "Primitive or
low-poly model where a kit model belongs" was named on six decks in 18 rounds, "largest object
unmodelled" on six in 15, "type sitting on or fighting the art" on five in 13, "no contact" on five
in 11. The account is in `ledger/carousel/upgrades.json` under `2026-10-24 weekly`, and the pass is
recorded in `config/carousel/machine_pass.json`. Proofs are in `out/2026-10-24/tmp/machine/` and
die with the container. No frontier scan. The time went to the proofs, read at full size.

### 1. KIT LIFT: `structural_frame` AT THE JUDGES' NAMED FIX (done, `assets/js/kit/industry.js`)

No. 59's round 3 craft card ranked frame 6 first, a relief whose fix is not a model (item 2), and
then frame 8's cover and frame 7's columns. The columns were named in all three rounds, round 3's
fix reading "W-section columns" and round 1's "W-section flanges catching the flood". The chassis
`steel_frame` built each column as three boxes with the flanges facing +z, so a camera on +z saw one
flat painted strip. The kit model extrudes a wide flange section with filleted roots and turns the
strong axis along x by default, so the same camera sees the profile, a lit flange edge, the web in
its shadow and the far flange. W girders and edge beams sit on bolted shear tabs, open web joists on
bearing seats with double angle chords, round bar webs and a bridging line, lipped C girts on clips,
galvanized rod X bracing with turnbuckles on gusset plates, and base plates with anchor rods,
washers and nuts on grout pads. The primer is a fine mill mottle in two lots, held to a low
amplitude because a broad cloud read as camouflage on no. 57. Members are mirrored in the section,
never by a negative scale, because `bake()` writes the matrix into the geometry and a mirrored
matrix turns the faces inside out. Proven three ways. `examples/kit/build.py` rendered the lineup
and hero through the carousel engine. No. 59 frame 7's own source was rendered twice, once as
shipped and once with only the model name changed, and the native size crops show the strip
become an I section. `examples/kit/sizes.py` reports 128 of 128 models declaring the size they
build. `tests/txworld.mjs` passes. Lifted under a NEW name because no. 59's `installKit` defines
`steel_frame` unless the kit has `plant_wall`. One caution is written into the model's note: a long
lens across every bay of joists reads as a lattice, so a far shot passes `joistBays` 0 or 1.

### 2. GATE: A RELIEF THAT CASTS ALMOST NOTHING FAILS `print_ban` (done, `scripts/carousel/print_ban.py`)

Queues `relief-plate-reads-as-a-tray` (no. 59) and `txbench-relief-cast-faint` (no. 58). Read off
the shipped render reports, six reliefs on four decks this week cast under a tenth of their area and
the final panel round charged every one as flat. No. 55 frame 8 at 0.077, no. 56 frames 2 and 7 at
0.061 and 0.047, no. 58 frames 4 and 8 at 0.016 and 0.025, no. 59 frame 6 at 0.038. The proof's
existing line asks only for 0.001, which tells a relief from a fallback. The floor is measured once,
on 2026-10-24, midway between the highest cast fraction the final round charged as flat (no. 55
frame 8) and the lowest it left uncharged (no. 55 frame 5 at 0.123). The file says it is never
re-derived. It applies to decks after October 24th, at the probe, in Phase 12b on all nine and in
CI through `shipped_check`, and its message names the cure in the light and the pieces, never the
grade. Six self-test cases include no. 59 frame 6's own proof. A mutant that never fires fails two
of them. Replayed on copies of the week's decks and no. 53's it names exactly those six frames, and
nothing on nos. 53, 54 and 57.

### 3. PROPOSALS AND ESCALATIONS

- **GATE_LESSONS entry** (`human`). "A validity floor read as a quality floor. print_ban's relief
  proof asked for a cast fraction of 0.001, enough to tell a relief from a fallback, and six reliefs
  that cast almost nothing counted as measured material reliefs while the judges called each one a
  flat card. What to check instead: the quantity the reader sees, at a floor measured once against
  what the panel charged. print_ban's relief cast floor."
- **TXBENCH.relief warns under the floor at render time** (`assets/js/txbench.js`, human), so a
  chassis author sees it in the console before the probe. The gate in item 2 is the backstop.
- **`kit-has-no-cloth-cover`, deferred, not refused.** One deck needed it, and the honest model
  lofts a cloth from a vehicle's own sill, arch and glass line, a larger build than this pass had
  time to prove. The next pass's artwork slot if a second deck covers a vehicle.
- **`scorer-cards-not-machine-readable`, repeat 1** (nos. 55 and 59). The key and the bare JSON body
  belong in `.claude/agents/carousel-scorer.md`, a protected path and a maintainer's edit.

### Carried, with this week's counts

"Type sitting on or fighting the art", five runs and 13 rounds, still needs the id pass (2026-10-12
item 4). "No contact, dirt or grime where things meet the ground", five runs and 11 rounds, was a
different cause on each deck (no. 59's floating tyre and a work lamp's shadowless point light). The
six repeat offenders stay where the last passes left them: the person `grip` pose and vest cut in
`people.js` (open, the next artwork slot that is not a ranked deck defect), the audition rebind
(the owner's rule), the detail floor (open until a run meets the message), the glyph run rule and
the article screenshots (both a maintainer's), and the GRID piece count (the id pass).
Each carries an `escalated 2026-10-24` line in the queue, with `article-token-drops-unit`, the
run's own lane, so tomorrow's run is not made due again by items this pass read and carried.

**For the run, not this pass.** `python3 scripts/carousel/shipped_check.py` is red on `2026-10-24
fig lines` and `2026-10-24 ledgers` before and after this pass, measured with this pass's files
stashed. Both are the run's.

## 2026-10-26, the thirteenth weekly machine pass. Two kit changes, three proposals, carried items

Read from `out/2026-10-26/week_digest.md` (seven shipped runs, October 20th to 26th) and the queue.
Due two days after the last pass because one queued item carried repeat 4 (the audition rebind).
`artwork_craft` had the lowest week mean (6.59) and was the lowest criterion on five decks of seven.
"Primitive or low-poly model where a kit model belongs" was named on seven decks in 19 rounds,
"largest object unmodelled" on seven in 18, "type sitting on or fighting the art" on six in 15,
"render artifact" on six in 10. The account is in `ledger/carousel/upgrades.json` under
`2026-10-26 weekly`, and the pass is recorded in `config/carousel/machine_pass.json`. Proofs are in
`out/2026-10-26/tmp/` and die with the container. The frontier scan was one question, the measured
colour of human skin, because change 2 needed an external standard rather than a typed one.

### 1. KIT LIFT: `vtol_drone`, `parcel_pod`, `drone_dock` AT NO. 61's NAMED FIXES (done, `assets/js/kit/vehicles.js`)

No. 61 built its aircraft, pod and dock tower in its chassis because the kit had no aircraft of any
kind, the third aircraft built in a chassis this month (no. 46's Caravan, no. 54's survey drone).
Each fix is the judges'. "The slab wing and box V tail read as primitive at feed size" (round 1) and
"its wings are flat slabs" (round 3): the wing is lofted through a cambered section about a seventh
of its chord thick with a round leading edge, a split flap and aileron on a hinge gap and an
elliptically closed tip, and the V tail is two tapered symmetric sections with ruddervators. "The
aircraft hovers over the cradle plate instead of sitting in it": the chassis model's lowest point
stood 0.17 m above its own origin, so every placement at y 0 floated it; here y 0 is the bottom of
two belly skids and `userData.attach.seat` is that point, and `drone_dock`'s own `attach.seat` is
the cradle top, so seating one on the other is one line (proven in the combined render). "Model the
planned galvanized column, not a truss" and "the cabinet is an untextured flat-lit beige box": a
tapered twelve sided galvanized pole with a spangle map on an anchor bolt base, step bolts, a flange,
a box arm on a brace, a cradle with V guide rails and copper contacts, and a powder coated cabinet
with door seams, hinges, a handle, louvres, a hood and a nameplate. "The gravel apron is fist-sized
cobbles out of scale with a 6 m tower": the dock carries its own crushed rock apron, every stone 20
to 60 mm, so a frame never sizes gravel by eye. Lifted under new names because no. 61's
`installKit` returns early if the kit already defines `delivery_drone`, and would then lose its
`street_glow` and `survey_stake` too. Proven through `examples/kit/build.py` and the engine (lineup
and heroes, read at full size), a combined render of the drone seated on the dock beside a person
and the pod, a top and a rear view of the tail, and `examples/kit/sizes.py` at 131 of 131.

### 2. KIT PERSON: SKIN HELD TO MEASURED SKIN, SHADE HAND OPT IN, `hatColor` (done, `assets/js/kit/people.js`)

The kit person read as a mannequin on four decks of seven (nos. 55, 56, 57, 61). The 2026-10-22
pass measured no. 57's bare forearm at C* 52 and named the skin palette's albedo as the cause it
could not reach. The palette's mid tones carried CIELAB a* up to 20.4. Spectrophotometer readings
on the forearm and inner arm (PMC3465481, Table 1) put every group's mean a* between 7.1 and 9.8.
people.js now holds that table as data and computes from it the widest mean +/- 2 SD envelope of
any group of thirteen or more people; each palette rung keeps its lightness and its a* and b* are
clamped into the envelope. A seed 14 worker's face under lastLight measured median C* 52.4 before
and 45.4 after, the rest being the warm key and the skin sheen, which the 10-22 pass showed moves
it by one. No. 61's resident looking up read as "a saluting kit mannequin" with "a hand clamped over
the face" in rounds 2 and 3: `look_up` rolled that hand 60 percent of the time, and now raises it
only with `shade: true`, the roll still drawn so the person's other seeded choices hold. `hatColor`
lets a frame give a cap the "dark cloth" the judges asked for on frame 6, and the seeded pale stone
cap, the brightest thing beside the face, is a worn khaki. Still open: the grip pose, the vest's cut,
the collar's sawtooth neck and a near detail level for hands and hair.

### 3. PROPOSALS AND ESCALATIONS, with their counts

- **ENGINE: a key shadow bias scaled to the shadow map's texel** (`assets/js/txthree.js`, human).
  "Render artifact (banding, aliasing, facets, stripes)" was named on six decks in 10 rounds, and
  no. 61's round 3 craft card ranked frame 5's "stair-stepped blue shadow-map aliasing across the
  fuselage at the boom root" first among its three dragging frames. `TXT.deckRig` sets
  `normalBias` to a fixed 0.02 whatever the shadow camera's size, and eight consecutive chassis
  (October 18th to 26th) each carry their own `N.unacne` to raise it to 0.04, 21 chassis in all
  touch `normalBias`. A workaround copied into eight decks in a row is the field test. Proposal:
  deckRig derives `normalBias` from the texel size, `2 * shadowSize / mapSize` times a constant
  stated in the engine, and `N.unacne` retires.
- **ENGINE: say what `TXT.scatter`'s rock `scale` means** (human). No. 61 frame 2 passed
  `scale: [0.03, 0.08]` meaning gravel and got stones up to 16 cm, because the scale multiplies a
  unit lump; the default `[0.03, 0.15]` makes 30 cm stones. Proposal: a `gravel` kind sized in
  metres of stone diameter, or the doc comment stating the unit. `drone_dock`'s apron is the kit's
  answer for a pad meanwhile.
- **`chassis-edit-rebinds-all-three-audition-frames`, repeat 1** (nos. 59 and 61). Binding each
  audition frame to the chassis models it instantiates would let a hem change on frame 8 keep frame
  5's review. CLAUDE.md says an unchanged review keeps its exact source, image and SHARED ASSET
  hashes, and the chassis is a shared asset, so the narrowing is the owner's call, not a pass's.
- **`audition-rebind-after-every-panel-repair`, repeat 4**, carried, the owner's rule and
  render.py plus the studio brief (2026-10-21 item 6). No. 61 read the audition nine times.

### Carried, with this week's counts

"Type sitting on or fighting the art", six runs and 15 rounds, still a different collision on each
deck and still the id pass (2026-10-12 item 4). "No contact" (six runs, 12 rounds) and "dead or
empty region" (six runs, 9 rounds) had a different cause on each deck. The other repeat offenders
carry an `escalated 2026-10-26` line in the queue so tomorrow's run is not made due again by items
this pass read and carried: the detail floor (no. 61 met it and its cures held, queued as
`detail-floor-fights-the-dark-staged-world`), the glyph run rule and the article screenshots (both a
maintainer's), the GRID piece count (the id pass) and `article-token-drops-unit` (the run's lane).

## 2026-10-30, the fourteenth weekly machine pass. One kit lift, two gate changes, one doctrine entry, three proposals

Read from `out/2026-10-30/week_digest.md` (five shipped runs, October 24th to 30th, no. 63 among
them) and the queue. Due because `detail-floor-fights-the-dark-staged-world` reached repeat 2.
`artwork_craft` had the lowest week mean (6.56) and was the lowest criterion on four decks of five.
"Primitive or low-poly model where a kit model belongs" and "largest object unmodelled" were each
named on five decks in 10 rounds, "render artifact" on four in 7, "type sitting on or fighting the
art" on four in 7, "flat 2D overlay on a rendered frame" on four in 5. The account is in
`ledger/carousel/upgrades.json` under `2026-10-30 weekly`, and the pass is recorded in
`config/carousel/machine_pass.json`. Proofs are in `out/2026-10-30/tmp/machine/` and die with the
container. No frontier scan this pass; the time went to the proofs.

### 1. KIT LIFT: `power_transformer` AT THE NAMED FIXES OF NOS. 60 AND 62 (done, c50080c8a)

Two decks this week framed a transformer close and both were charged a primitive. No. 60 frame 6
cropped the kit substation's bay ("a rounded beige cabinet with veneer-like streaks, candlestick
bushings, no fins", round 1; "untextured grey clay with no ground or contact", round 3). No. 62
frame 4 built a `radiator_bank` in its chassis and was still charged "a smooth box with slab fins
and disc bushings" and "bushings hover over a primitive box" in every round. The substation's
transformer is a yard part seen from 40 m; `power_transformer` is the same machine built for 5 to
15 m: a weathered galvanized tank on the padmount's weathering atlas at metalness 0.4 (so a navy
zenith can't mirror in, queue kit-metal-mirrors-navy-sky-as-accent), pressed steel radiator panels
with rolled channels necked into header pipes valved to the tank, skirted alternating sheds on
flanged turrets with bolt circles, a conservator with Buchholz pipe, gauge and breather, surge
arresters, a containment curb on a crushed rock apron, and no nameplate by default. Proven through
`examples/kit/build.py`, two close crops read at full size (one found a breather pipe crossing the
lid diagonally, rerouted), and `examples/kit/sizes.py` at 132 of 132.

### 2. GATE: `deck_chassis` REFUSES A FLAT FRAME WHOSE POST PASS RUNS AT DEVICE SCALE (done, b8f23256f)

No. 63's relief band: frames 2 and 5 called `CH.post` before `cx.setTransform(2, ...)`, so the
scrim and veil landed in the top left quadrant. Every panel judge charged it as a seam with a notch,
and it cost four workarounds before the cause was read. All 17 bootFlat frames shipped before it set
the transform first, by a convention copied chassis to chassis. The rule reads source, so it fires on
the probe. Self-tested five ways and replayed red on the run's own drafts.

### 3. GATE: THE AUDITION READS THE DETAIL FLOOR BEFORE ITS REVIEW IS BOUND (done, dff1f2c31)

Eight frames on nos. 61, 62 and 63 failed `layout_check`'s detail floor at Phase 12 in staged worlds,
four of them audition frames, so every cure that changed pixels rebound a review the art director had
given. `art_preflight --write` now runs the same measure, through `layout_check.frame_detail_problems`
and one shared message, on its three frames and refuses the proof under the floor. Frames 2 to 8 are
still read at Phase 12; if they keep costing rounds, the storyboard-time estimate is the next step.

### 4. DOCTRINE: THE MATERIAL RELIEF BENCH IN `TECHNIQUE_LIBRARY.md` (done, 9fef9735d)

TXBENCH has been a physical route since October 17th and the library had no entry. Six decks queued
its failures one at a time: discs in plan read as dials (no. 63), a plate reads as a tray (nos. 59,
60), a county reads as a card (no. 62), tooth in the height blotches (nos. 56, 60), a meandering mark
reads as a shadow (no. 61). Each now stands with the cure that cleared it.

### 5. PROPOSALS, with their counts

- **For the run (daily lane): `fetch_doc.robots_refusal` and `reverify.robots_refuses` honour a
  ClaudeBot group.** Queue fetch-doc-robots-ignores-claudebot-group, no. 63's record work:
  govtech.com names `User-agent: ClaudeBot` with `Disallow: /` and leaves `*` open, and the reader
  matched `*`. Both files are `daily`, so the run bitten by it can fix it under its own stamp, with a
  self-test on that file's shape.
- **For a maintainer (human): a GATE_LESSONS entry for change 2.** A convention copied from chassis
  to chassis is not a contract: seventeen frames kept the order by imitation, the eighteenth broke it,
  and an artifact every judge saw shipped through every gate, because none read the order. The brief
  says a gate change belongs in that file, and it is `human` lane.
- **For a daily run or a maintainer: `prompt_audit.py` separates agent spawn latency from a dialog.**
  Queue prompt-audit-counts-agent-latency, repeat 1 (nos. 58 and 63: 242 of 1,812 and 136 of 1,158
  calls reported as waiting, led by Agent spawns, in sessions the no-stall hook judged unattended and
  where it refused nothing). `scripts/shared/prompt_audit.py` is `daily` lane.

### Carried, with this week's counts

"Type sitting on or fighting the art", four runs and 7 rounds, still a different collision on each
deck and still the id pass (2026-10-12 item 4). The render artifact theme beyond the relief band is
the engine's normalBias proposal (2026-10-26). No. 63's balance, weight, case and plinth models stay
in its chassis, one deck, first in line for the next instruments deck. The other repeat offenders
carry an `escalated 2026-10-30` line in the queue.

## 2026-10-31, the fifteenth weekly machine pass. One kit lift, one gate, three proposals, carried items

Read with carousel no. 64 (League City's road paint deck). The digest counted five shipped runs from
October 25th to 31st. `artwork_craft` was lowest on three of them and `variety` on four. The two model
themes again named every run: "largest object unmodelled" (5 runs, 11 rounds) and "primitive or
low-poly model where a kit model belongs" (5 runs, 10 rounds), each in all three of no. 64's rounds.

### 1. KIT: ROAD PAINT IN `civic.js` (done, this pass's first upgrade commit)

No. 64's round 3 craft card ranked frame 7's bars the weakest art ("darkened tops read as brown
planks") and frame 5's "flat quads with a thin lip and no visible cast", with the fix "a true bevelled
7 mm extrusion with bead-white tops ... so every bar casts". Frame 4's markers had "navy-black prism
faces", with the fix "warm reflective prism insets". `pavement_bar`, `crosswalk`, `pavement_marker`
and `warning_panel` are built at those fixes. A bar is its footprint extruded up with a slumped
rounded shoulder and a bead-white crown with bead glints in its roughness. A marker's lens is a
cube-corner facet face built on its sloped face's own corners, warm, with a weak environment term.
They are new names, so no. 64 re-renders as shipped. `gutter_rule` stays in its chassis as that
deck's ruler. Two things the proofs taught, written into the notes: paint takes no `TXT.contact`,
because the blob darkens the asphalt between the bars, and a 7 mm bar casts only under a tight sun frustum at a high
map size.

### 2. GATE: THE SOURCES BLOCK'S LABELS OBEY THE DATE RULES (done, this pass's second upgrade commit)

`build()` prints each claim's authored `document` field verbatim, and nothing read it for house
style. No. 64's round 1 integrity judge found "Texas Tribune, October 30, 2026" and "November 3, 2026"
in the first comment with every gate green. The shipped comments of 2026-10-26 ("Tuesday May 20,
2025") and 2026-10-30 ("October 12th, 2026" among five own-year dates) carry the same defect, so
three of the week's five decks shipped it or nearly did. `sources_block --check` now fails a bare
or own-year date in a non-URL line, with the patterns imported from `caption_check`, for runs named
on or after October 31st. Shipped blocks are left as they shipped, and the self-test proves the
2026-10-30 block goes red under the rule and stays exempt in `check()`.

### 3. PROPOSALS, with their counts

- **For a maintainer (human): a GATE_LESSONS entry for change 2.** A gate that reads a file for one
  property certifies the whole file. `sources_block --check` read which ids the block listed, its
  green banner covered the authored prose inside it, and that prose broke the date rules on three
  decks in one week. The brief says a gate change belongs in that file, and it is `human` lane.
- **For today's run or a maintainer (daily lane): `prompt_audit.py` separates agent dispatch
  latency from a dialog.** Queue prompt-audit-counts-agent-latency, repeat 2. No. 58 reported 242 of
  1,812 calls waiting, no. 63 reported 136 of 1,158 and no. 64 reported 188 of 1,962, led by Agent and
  SendMessage dispatches, in sessions the no-stall hook judged unattended and in which it refused
  nothing. The email's prompt line reads as a stall on every run until it is fixed.
- **For a maintainer (human): the id pass, re-counted.** 2026-10-12 item 4, the engine reporting each
  tagged object's projected pixels for `layout_check`. All three of its consumers bit no. 64:
  grid-piece-count-reads-lit-ground-as-subject (repeat 5, frame 5 split into three pieces under a spot
  on the crosswalks), lit-accent-drifts-in-lab (repeat 2, the terracotta retuned per frame on 6, 7
  and 9) and accent-presence-forces-a-pool (repeat 2, frame 9's inlays thickened over nine retunes).

### Carried, with this week's counts

relief-plate-reads-as-a-tray (repeat 2) got no change, and the reason is measured. No. 64's frames 3
and 8 cast 0.473 and 0.348 of their area, far above `print_ban`'s floor, and were still charged as an
embossed chart and a vent grille. So the cast is no longer the residual cause. The judges' cures were
the pool, and a check for an evenly lit plate would be a guess. The audition rebind (repeat 5) is still
the owner's rule. "Type sitting on or fighting the art" (4 runs, 7 rounds) and "render artifact"
(4 runs, 7 rounds) carry as before (2026-10-12 item 4, 2026-10-26). build-copy-keeps-hook-markup is
one deck. No frontier scan this week, because the time went to the proofs.

## 2026-11-03, the sixteenth weekly machine pass. Two kit lifts, one proposal, carried items

Read with carousel no. 67 (the weigh station deck). The digest counted six shipped runs from October
29th to November 3rd. `artwork_craft` was lowest on four of them. The two model themes named every run
again: "largest object unmodelled" (6 runs, 15 rounds) and "primitive or low-poly model where a kit
model belongs" (6 runs, 15 rounds), each in all three of no. 67's rounds. Due on one repeat offender,
article-browser-test-cannot-import-global-playwright, which is out of this lane (item 3).

### 1. KIT: THE SEMI TRUCK HOLDS A CLOSE CROP (done, this pass's vehicles.js upgrade commit)

No. 67's judges named the kit `semi_truck` in every round. Frame 3, "the kit truck's hood and grille
show primitive geometry at this range". Frame 8, "a flat lavender-blue side panel in the mid tones
... a black-card windshield with tube pillars". The pass of October 5th had already given it a
two-piece screen, a recessed grille and a hood flare, and the macro still found the slab. Close
proofs at the deck's own seed and options showed why. The centre post and A pillars were round bars
laid on the glass, the cab and sleeper side was one painted slab with two seams, the side glass was
the dark side-window glass, the steps were floating chrome plates and the air cleaner a bare tube. Now
the posts are flat pressed members on the screen's slope with rubber gaskets, the side glass is the
windscreen's coated glass with a vent wing post, the door is a closed outline with hinges, a keyed
handle and two grab handles, the sleeper carries a baggage door with a latch and a drip rail, the
steps are ribbed treads on a hanger, the air cleaner has clamp bands and a rain cap, and the bumper
has a centre step, tow hooks and an air dam. A chrome crown strip down the hood was tried and read as
a scratch, so it was taken out. The side glass still prints dark when it faces a dark ground, because
a reflection of nothing is nothing, and an interior seen through the glass needs a transmissive
material that this pass did not try.

### 2. KIT: THE CHECKPOINT AND THE SCALE HOUSE IN `civic.js` (done, this pass's civic.js upgrade commit)

Frame 3's round 3 card: "the gate cabinet is an unweathered rounded box with a pale emissive sphere on
top and a plain disc hub", with the fix "model the cabinet with a door seam, a louvre panel and a
bolted base plate ... replace the sphere with a caged amber lens". Frame 2, "the house has no canopy",
and pixel round 2, "the scale house with no door or canopy". `checkpoint_gate` and `weigh_house` are
built at those fixes, under new names so no. 67 re-renders as shipped. The first proof found both
lit rooms invisible, because `K.finish.glass` is opaque and wrapped the lit box. Glazing over a lit
room is now a faint transparent sheen over the lit plane, which is written in the file where the next
builder will meet it.

### 3. PROPOSALS, with their counts

- **For a maintainer (human): `tests/article_edition.mjs` falls back to `createRequire` on the
  global module root.** Queue article-browser-test-cannot-import-global-playwright, repeat 2. Nos. 60,
  62 and 67 each hit `ERR_MODULE_NOT_FOUND`, because ESM does not resolve the container's global
  playwright. Two runs cleared it with a `node_modules` link, and today's opened the page with a
  CommonJS script instead. `tests/` falls under `ownership.yaml`'s default rule, so it is `human`.

### Carried, with this week's counts

"Dead or empty region" (5 runs, 10 rounds), "no contact, dirt or grime" (5 runs, 9 rounds), "object in
a void" (5 runs, 9 rounds) and "type sitting on or fighting the art" (5 runs, 8 rounds) are composition
and staging themes. Each names a different frame on each deck, so no one model or check answers them,
and the id pass (2026-10-12 item 4) is still the proposal for the type theme. No. 67's yard_stalls and
flood_pole stay in its chassis, one deck. No frontier scan this week, because the time went to the
proofs.

## 2026-11-08, the seventeenth weekly machine pass. Two kit changes, two proposals, carried items

Read with carousel no. 72 (the protein plate deck, still in review). The digest counted six shipped
runs from November 2nd to November 7th. `artwork_craft` was lowest on four of them. The top theme,
"primitive or low-poly model where a kit model belongs", was named on all six runs over 19 rounds, and
in every round of four of them. Due on two repeat offenders: kit-person-mannequin-vest (repeat 3,
item 2) and prompt-audit-counts-agent-latency, which is out of this lane (item 3).

### 1. KIT: THE CULTURE BENCH IN `interior.js` (done, d8df7c4b)

No. 72 built `microtube`, `tube_rack` and `petri_plate` in its chassis, and the panel charged frames 7
and 8 in every round. Frame 7, "grey cylinders with cone tips under a flat black rail", "a floating
rack", fixed as "milky translucent tubes backlit" and "a solid slate rack with TXT.contact". Frame 8, "a
stack of pancakes or coins with ghost glass walls", "six dishes hover with dark gaps", fixed as "one clear
polystyrene wall per dish with a single lit rim", "dishes stacked touching" and "darker amber agar".
`microcentrifuge_tube`, `microcentrifuge_rack` and `petri_dish` are built at those fixes, under new names
so no. 72's chassis still installs its own. The proof was a replay of no. 72's own frames 7 and 8 with the
kit models swapped in, and it failed three times before it held. A lathed dish in the vial glass went
milky white with radial wedges on every flat face, because a lathe averages the normal at a corner across
the whole face. The agar did the same, and the colonies went black under a back key. So the dish, its rim
and its agar are built from cylinders, rings and discs with exact normals, the dish glass has its own
sharper edge term, and a colony carries a small emissive term. Translucent tubes cast no solid shadow,
because their neighbours' casts drew a dark sliver inside every tube. Under no. 72's own hard key the
dish tops still read pale, which is that frame's light and not the model.

### 2. KIT: THE HI-VIS VEST IS WORN, NOT STOOD IN (done, 72302521)

Every panel round of nos. 69, 70 and 71 named the kit person a mannequin, and no. 71's named the vest "a
rigid shell standing off the torso" and "a box vest with a flat orange side". Close proofs of three
seeds showed why. Each vest ring had grown as a whole ring to clear the shirt's widest point, so the
sides stood straight off the chest and flared off the hips, the top edge was square, and an emissive
term of 0.12 flattened the shading. Each ring now starts at the torso, a V neck is cut in its front,
drape folds are laid in, and each vertex is pushed out of the shirt's torso field to a fabric clearance.
The bands ride the vest's own surface. The shirt's chest pocket flaps are no longer built under a vest,
where the tighter fit showed them as two dark slots. A jagged edge where the sleeve meets the vest's side
was there before this change and is still there. The face, hands and hair at a near crop are the other
half of the mannequin charge and stay open, at repeat 5 on kit-person-reads-as-mannequin-within-two-metres.

### 3. PROPOSALS, with their counts

- **For a daily run or a maintainer: `scripts/shared/prompt_audit.py` stops counting an Agent or
  SendMessage dispatch as a wait on a human.** Queue prompt-audit-counts-agent-latency, now repeat 7
  (nos. 58, 63, 64, 66 and 71). The 2026-11-07 run opened a second line for it rather than raising the
  first, and this pass folded the two. Each interim audit reported dozens to hundreds of calls as
  waiting while the no-stall hook judged the session unattended and refused nothing. The file is daily
  lane, so the run that meets it next may fix it under its own stamp.
- **For a daily run and a maintainer: fetch_doc refuses a host whose robots.txt names ClaudeBot with
  a whole-host disallow.** Queue fetch-doc-robots-ignores-claudebot-group, now repeat 1 after folding
  fetch-doc-passes-named-claudebot-host into it. No. 71 lost 30 claims to a round 1 hard fail on
  www.govtech.com, the host no. 63's record work met on October 30th. `fetch_doc.py`,
  `crawl_boundary` and `reverify.py` are daily lane, and adding govtech.com and dallasobserver.com to
  `SOURCES_REGISTRY.md` is human.

### Carried, with this week's counts

"Largest object unmodelled" (5 runs, 12 rounds), "object in a void" (5 runs, 11 rounds), "no contact,
dirt or grime" (5 runs, 10 rounds), "dead or empty region" (5 runs, 8 rounds) and "type sitting on the
art" (5 runs, 6 rounds) name a different frame on each deck, so no one model or check answers them.
Eleven repeat offenders are carried with today's escalation, each with the reason it is not this
lane's or not one model. One frontier search, for the published dimensions of a 1.5 mL tube and a 90 mm
dish. No gate was added or changed, so no GATE_LESSONS entry is owed.

## 2026-11-10, the eighteenth weekly machine pass. One kit lift, one doctrine fix, one gate fix, four proposals, carried items

Read with carousel no. 73 (the tray deck, panel round 3). The digest counted six shipped runs from
November 4th to November 10th. `artwork_craft` was lowest on three of them and has the lowest week
mean. The top theme, "primitive or low-poly model where a kit model belongs", was named on all six runs
over 17 rounds. Due on three repeat offenders: relief-plate-reads-as-a-tray (repeat 3, item 2),
audition-rebind-after-every-panel-repair (repeat 7, carried) and prompt-audit-counts-agent-latency
(repeat 8, out of this lane, item 4).

### 1. KIT: THE DATA HALL'S SMALL THINGS IN `industry.js` (done, 12bb6eaf)

No. 73 built its tray tower in its chassis as an open four post cage. Round 2's craft judge asked for
"solid side panels" on a "skeletal rod frame", round 3's integrity judge charged "bare wireframe racks"
and asked to "crop in on the half filled tower with lit chamfers", and round 1's reader asked for "the
deck's own rack, half populated, a few trays sliding in, empty slots dark". `node_rack` is an enclosure:
satin powder coated side panels framed by proud chamfered stiles, a top cap and plinth with chamfers,
a near black back so an empty slot reads as a dark slot, rails punched at the pitch, `fill` and `pull`.
`node_tray` carries the compute tray the round 2 craft judge called the best render in the deck, and
`access_floor` the raised floor. New names, so no. 73's chassis still installs its own. Replayed on no.
73's frames 6 and 8 with only the model swapped, in `out/2026-11-10/tmp/machine/replay/`: the emptied
racks read as racks. `equipment_crate` was not lifted: its charge was the wrong object for the story
(a nightstand, warm wood outside the vocabulary), not a missing model.

### 2. DOCTRINE: PARALLEL IS NOT PLAN (done, 03f80d8b)

No. 73's count reliefs, frames 3 and 7, were charged as a keyboard, a chart or a waffle in every round
at casts far above `print_ban`'s floor, and the planner's stated reason for the plan was the doctrine's
"parallel projection for any quantity". A one time census
(`knowledge/carousel/audits/2026-11-10-plan-relief-census.py`) counts plan reliefs since October 17th
charged as a chart-like object at 22 of 53 against 21 of 136 spatial frames. It is a word match and a
lower bound. Within reliefs a regular grid is charged at 12 of 26 against 10 of 27, too close to fail a
plan on, so this is doctrine and not a gate. ILLUSTRATION_SYSTEM rule 4 and TECHNIQUE_LIBRARY now say
a quantity stays parallel and turns the camera to a raking three quarter.

### 3. GATE: `panel_ready` HOLDS A FRAME TO ITS BYTES (done, b28c1a34)

No. 73 reverted its chassis to the reviewed bytes and `check_renders_current` still called every frame
stale on file times, so the run restored the file's time by hand. The check now witnesses the digests
a frame was found current against and accepts a time-stale frame only when its PNG and every source
match them byte for byte. Six self-test cases, three of them red. Replayed on no. 73's nine frames.

### 4. PROPOSALS, with their counts

- **For a maintainer: `prompts/daily_routine.md`, THE ARTWORK CARRIES THE DATA bullet, says "parallel
  projection for any quantity and perspective only for scenes".** Item 2's census is the evidence (22 of
  53 plan reliefs charged chart-like, against 21 of 136 spatial frames). Proposed wording: "parallel
  projection for any quantity, seen from a raking three quarter and never straight down, and
  perspective only for scenes". ILLUSTRATION_SYSTEM now says this and the routine wins where they differ.
- **For a maintainer: a GATE_LESSONS entry for item 3** (human lane). Proposed heading: "A file time was
  read as an edit, and the run learned to set file times". What to check instead: the bytes a frame
  was rendered from, which `panel_ready_witness.json` now records.
- **For a maintainer: `assets/js/txthree.js` `TXT.contact` under a spot.** Queue
  contact-decal-pale-under-spot (no. 73 frames 6 and 8, round 2's craft judge read the decal as a pale
  hard-edged rectangle, and the run removed it). The contact plane should take the receiving
  surface's lighting under a spot, or skip a surface a shadow-casting spot already lights. It feeds the
  week's second theme, "no contact, dirt or grime where things meet the ground" (6 runs, 13 rounds),
  because a run that meets the artifact drops the contact.
- **For a daily run or a maintainer: `scripts/shared/prompt_audit.py` stops counting an Agent or
  SendMessage dispatch as a wait on a human.** Queue prompt-audit-counts-agent-latency, now repeat 8
  (nos. 58, 63, 64, 66, 71 and 73: 37 of 1,400 calls on no. 73, the hook armed and refusing nothing).
  Daily lane, so the run that meets it may fix it under its own stamp.

### Carried, with this week's counts

audition-rebind-after-every-panel-repair, repeat 7: no. 73 left frames 3 and 9 unrepaired through three
rounds rather than pay a fresh art director reading per round. That is the owner's rule that a changed
frame receives a new visual review, working as written, and the type-only re-reading still needs
`render.py` (.claude/skills) and the studio brief (human). "No contact" (6 runs, 13 rounds), "largest
object unmodelled" (5 runs, 10 rounds), "object in a void" (5 runs, 10 rounds), "type on the art" (5 runs,
7 rounds) and "dead or empty region" (5 runs, 6 rounds) name a different frame on each deck.
judge-dark-field-vs-silhouette-gate (repeat 0) would change what `layout_check`'s silhouette measures,
and a first sighting is not enough to move a gate. No frontier search: the brief for this pass names none.

## 2026-11-11, the nineteenth weekly machine pass. Two kit lifts, one proposal, carried items

Read with carousel no. 74 (the city line, shipped at the round cap at 7.462). The digest counted six
shipped runs from November 5th to November 11th. `artwork_craft` and `variety` hold the two lowest week
means (6.53 and 6.52). The top theme, "primitive or low-poly model where a kit model belongs", was named
on all six runs over 17 rounds, two of them no. 74's. Due a day after the last pass on eleven repeat
offenders, three of them raised by no. 74's own retro. Both changes are kit models, the artwork first.

### 1. KIT: `gas_peaker` REBUILT IN `power.js` (done, this pass's upgrade commit)

No. 74's frame 6 was charged by every judge in all three rounds as "pale primitive boxes" and round 3's
craft judge asked for the unit "with surface detail". The deck had already multiplied every material by
0.45 and the faces still sat near white, so the albedo was not the whole defect. The replay of the
frame's own code says why: under a frontal pool any face turned to the key reads near white, and a flat
face near white is a card. The model now carries three values, the weathered skin on every package,
filter house and exhaust face, proud panel joints, hooded filter ends, louvre banks, stiffened exhaust
ends and a heat tinted banded stack. The filter house end went from 212 of 255 flat to 85 with grain on
the frame's own camera. One side fix travels with it: `stack()` seated its ring stiffeners at a radius
the shell's taper buried below two thirds of its height, so they printed as dashes, `power_plant`
included. ILLUSTRATION_SYSTEM's "What still fails" now says never to multiply a pale model's colours down.

### 2. KIT: `lath_stake` IN `landscape.js` (done, this pass's upgrade commit)

Six chassis built their own survey stake or lath (October 6th, 11th, 26th and 29th, November 5th and
11th), and no. 62's and no. 74's panels charged it in every round: "rigid plank flags", "an untextured
plank with a cream collar", "a flat-shaded ruler". The kit lath is rough sawn pine with grain in the
albedo and bump, a cut point of pale end grain, a split head, flagging tied with a wrap and a knot and
tails that hang, twist and crinkle, and clay on a driven foot. A new name, because four chassis define
`survey_stake` behind another model's guard and cityline returns from its whole installKit on
`survey_lath`, so either name in the kit would break a shipped deck's re-render.

### 3. PROPOSAL, for a maintainer

- **`assets/js/txthree.js`: the horizon band on a staged exterior.** Digest theme "horizon band or seam",
  3 runs and 6 rounds (2026-11-05 r1, r2, r3; 2026-11-08 r1; 2026-11-11 r1, r3). Queue stage-horizon-band
  at repeat 1: no. 69 frame 6 in every panel round, where removing the grass and extending the ground to
  7,000 m did not move it, and no. 74 frames 5 and 6 in rounds 2 and 3. The cause is not established. A
  maintainer should render one staged `lastLight` exterior with the stage fog, the dome and the ground's
  horizon fade each switched off in turn and find which layer draws the line, then fade that layer into
  the fog. Not this lane, and not to be guessed at from a deck.

### Deferred in lane, first for the next pass

**`aggregate_check` measure and percent shapes.** Three queue items name one gap, each at repeat 0:
numeral-trace-matches-digits-as-substrings (no. 62, "10 MW"), computed-percent-cannot-be-declared
(no. 68, a computed 45.5 percent lost from its frame) and drawn-scale-figure-has-no-declaration-route
(no. 74, "1,340 m a side" reworded to reach the count shape). The detector can't see a number before a
unit or a percent, so the declaration that numeral_trace asks for is refused. The fix widens what the gate
detects, and CI holds every shipped run to it, so it needs a binding date like shipped_check's
CONSTRUCTION_SINCE, a fixture for each shape that goes red without the change, and a GATE_LESSONS entry,
which is human lane. That is more than a pass beside a live run should take on.

### Carried

The eleven repeat offenders and the three items yesterday's pass escalated are carried with today's date
and reason in the queue: the kit person's near and full length detail (no deck drew a near person this
week), the article test and article_check items (human and daily lane), the detail floor (a relative floor
would loosen it), standing water (engine), qa's glyph run (.claude), the GRID count, the accent drift and
accent presence (the id pass), the relief tray (no relief on no. 74), the audition rebind (the owner's
rule) and prompt_audit (daily lane). The themes that name a different frame on each deck stay deferred:
no contact (6 runs, 11 rounds), largest object unmodelled (5, 10), object in a void (5, 10), type on the
art (5, 7), dead or empty region (5, 6). No gate was added or changed, so no GATE_LESSONS entry is owed.
No frontier scan: the brief for this pass names none.

## 2026-11-12, the twentieth weekly machine pass. One kit change, one gate fix, three proposals, carried items

Due early: kit-person-reads-as-mannequin-within-two-metres reached repeat 6 and relief-plate-reads-as-a-tray
repeat 4 on carousel no. 75 (shipped at the round cap, 7.426). Read with `out/2026-11-12/week_digest.md`:
six shipped runs, variety lowest on four, artwork_craft's week mean 6.62. Top theme, "primitive or low-poly
model where a kit model belongs", 6 runs of 6 and 17 rounds.

### 1. KIT: `sit_drive`, `headPitch` and `hands` ON THE PERSON (done, this pass's upgrade commit)

No. 75's frame 8 was the top ranked artwork defect in rounds 1 and 3 ("Mannequin with bowed head, wheel
in front of nobody"; "Wheel at right with no one behind it"), and the round 3 craft judge's one sentence fix
was "Rebuild slide 8 with the person's hands on the rim". The kit had one seated pose, sit_read, whose
head pitch is baked in, so three recompositions could not raise the head. `assets/js/kit/people.js` now has
`sit_drive` (upright, a slight recline, the head level, hands on a nominal wheel's ten and two), a `headPitch`
option measured from level that every pose honours, and a `hands` option that closes either hand on a named
point by two bone reach in any pose (the grip no. 54 asked for). `semi_cab_interior` publishes `attach.rim`.
All opt in: no. 75's frame 8 re-rendered from its shipped source with the change is pixel identical to the
shipped PNG, and `examples/kit/sizes.py` passes 145 of 145.

### 2. GATE: `aggregate_check` JUDGES A PRINTED BARE DECLARATION (done, this pass's upgrade commit)

Two runs in a row rewrote copy to fit the detector: no. 74's "1,340 m a side" became "1,340 metres" and
no. 75's dek became "That 74 percent leaves 825 vehicles", because numeral_trace demands a declaration for a
computed figure no claim carries and aggregate_check refused any declaration its shapes had not found. The
November 11th pass deferred this as a detector widening that needed a binding date. It is not one: the
detector is unchanged and no shipped deck is newly red (36 problems before, 32 after, across every shipped
run). A declaration whose exact phrase a surface prints, as whole tokens, is now re-derived like a detected
one and its value must be the number the phrase prints. Seven self-test cases, three of them red on the old
code.

### 3. PROPOSAL, for a maintainer: a GATE_LESSONS entry (`knowledge/shared/GATE_LESSONS.md`, human)

The brief says a gate change belongs in GATE_LESSONS. Suggested entry: "Two gates with two vocabularies.
numeral_trace asked for a declaration that aggregate_check's stale check refused, because 'no slide says it'
meant 'no shape of mine found it'. Two runs paid in copy (nos. 74 and 75). Check instead: when one gate defers
to another's file, the second accepts every entry the first can ask for, and a self-test pins the pair."

### 4. PROPOSAL, for a maintainer: the relief's stair-stepped cast (`assets/js/txbench.js`, human)

Queue relief-plate-reads-as-a-tray at repeat 4; digest theme "render artifact (banding, aliasing, facets,
stripes)", 4 runs and 7 rounds (2026-11-12 r3 among them). No. 75 frame 5's stop block cast read as
stair-stepped at native size to every judge in all three rounds, and the run record traces it to the relief's
height field. Since October 31st the cast fraction has not been the residual cause (no. 64 cast 0.473 and
was still charged). A maintainer should render one relief with a tall stop block at the deck's raking key at
two height field resolutions and see whether the steps follow the field or the shadow map.

### 5. PROPOSAL, for a maintainer: the neck under the jaw (in lane, deferred to a day no deck renders a person)

Measured on the frame 8 replay at native size: the neck reads a value lighter than the jaw where the face's
vertex tint meets the neck's plain skin, and a ring shows at a bare wrist where the forearm's flat cap meets
the palm root. Both are default geometry in `assets/js/kit/people.js`, and today's frames 7 and 9 render the
kit person, so neither moved today. First artwork item for the next pass, with the face and hair detail.

### Carried

Every other open item is carried as it stands. The themes that name a different frame on each deck stay
deferred: object in a void (6 runs, 11 rounds), no contact (6, 10), largest object unmodelled (5, 12), type on
the art (5, 7). The fleet lot no. 75 built (fleet-lot-models-built-in-chassis) and the crossover paint going
blue under the dusk sky are one deck each, at repeat 0. No frontier scan: the brief for this pass names none.

## 2026-11-13, the twenty-first weekly machine pass. One gate, three proposals, carried items

Due early: kmake-recentres-after-make reached repeat 2 on carousel no. 76 (the cooling yard, under scoring
when this was written). The last pass was the day before. Read with `out/2026-11-13/week_digest.md`: five
shipped runs, variety lowest on three, artwork_craft's week mean 6.7 and lowest on one. Top theme, "primitive
or low-poly model where a kit model belongs", 5 runs of 5 and 14 rounds.

### 1. GATE: `deck_chassis` REFUSES A DECLARED ORIGIN THAT K.make WILL MOVE (done, this pass's upgrade commit)

`K.make` centres every model's footprint by shifting its children, unless the spec says `anchor: 'base'` or the
built group carries `keepOrigin`, `attach` or `heightAt`. No. 76's `cable_trench` said "Origin at the trough's
start" in its comment and "starting at x = 0" in its note, set none of them, and landed off its planned ends on
frames 3, 6 and 9 until each frame placed it by centre. The queue's first cure, a sentence in the kit
conventions, was already in the `txkit.js` header ARSENAL prints. So `scripts/carousel/deck_chassis.py` now reads
each chassis `K.define` and its own comment, and refuses an off centre declaration (a start, end, corner, back,
top, hook, wall or ceiling point) that does not keep its origin. It binds chassis dated after 2026-11-13.
Replayed on 185 chassis K.define blocks: 11 declare an off centre origin and 9 keep it. The two that don't are
no. 76's cable_trench and 2026-10-04's school_clock. No shipped deck changes (49 compared). Nine self-test cases,
three red with the rule switched off.

### 2. PROPOSAL, for a maintainer: K.make records its offset (`assets/js/txkit.js`, human)

The rule above reads only what a chassis SAYS. No. 47 added a fill after make() and no. 50 drew leaders from
the builder's coordinates without declaring anything (kmake-recentres-after-make), and nos. 55 and 56 hung
models on a wall that K.make pulled off it (kmake-recentres-wall-hung-models, escalated 2026-10-21). Five
decks across the two lines. Proposed: K.make writes the shift it applied to `userData.centred = [dx, dz]`, and
K.define accepts `anchor: 'wall'` (back on z 0, never re-centred). Same item as 2026-10-12 item 6, with these
counts.

### 3. PROPOSAL, for a maintainer: a GATE_LESSONS entry (`knowledge/shared/GATE_LESSONS.md`, human)

Suggested entry: "A declaration the code silently overrides. A chassis model's comment said its origin was the
trough's start, and K.make re-centred it, so the comment was true of the builder and false of the model every
frame received. Three decks paid (nos. 47, 50 and 76) and the sentence that K.make centres was in the kit
header the whole time. Check instead: where code can override a declaration, read the declaration against the
override, not the doctrine against the reader."

### 4. PROPOSAL, for a maintainer: when the weekly pass may change a kit default (`prompts/daily_routine.md`, human)

The kit person's near detail (kit-person-reads-as-mannequin-within-two-metres, repeat 6) was deferred by the
2026-11-12 pass and again today for the same reason: the pass runs in Phase 17 while the day's deck can still
re-render, and that deck rendered the person. By a grep of each shipped deck's slides and chassis for a
`person` make, 12 of the last 20 decks render it, so "a day no deck renders a person" can take weeks to come
round. Proposed: Phase 17 says a default changing kit fix waits until the day's last panel round has closed
and nothing will re-render, then lands before the merge with its own pixel proof on a shipped frame.

### Deferred in lane

- **The artwork lift.** The craft card's last shipped round is 2026-11-12 round 3, the card yesterday's pass
  lifted from (slide 8, `sit_drive`). Its next ranked defects are the relief plate (`txbench.js`, human,
  2026-11-12 item 4) and no. 75's fleet lot and crossover paint, one deck each at repeat 0. No. 76's chassis
  models (cooling-yard-models-built-in-chassis) are lifted under their own names or not at all, and the chassis
  returns early once the kit has `equipment_pad`, so lifting them today would re-render no. 76 against kit
  models mid scoring. First artwork candidates for the next pass: those models with the copper fix
  (copper-reads-as-wood-under-lastlight), and the person's neck and wrist.
- **art-preflight-binding-misses-kit-families**, queued today at repeat 0. Found by reading, not yet seen to
  bite.

### Carried

Every other open item is carried as it stands. No frontier scan: the brief for this pass names none.

## 2026-11-17, carousel no. 80. One proposal for a maintainer

### PROPOSAL: TXT.ground offsets its grid from a level camera (`assets/js/txthree.js`, human)

Frame 5 held a level camera with a vertical lens shift so its paper columns stood plumb. The camera sat directly over a ground mesh vertex, that vertex projected at zero depth, and the whole 18.75 m cell under the lens rendered as a flat red and dark wall. The frame shifted its ground by whole 3 m tiles and throws when any nearby vertex sits within 0.75 m of the camera plane. The engine could do that itself, so the next level camera does not rediscover it. Queue item `level-camera-over-ground-vertex`. The K.make offset item queued today repeats the 2026-11-13 proposal 2 above.

## 2026-11-18, the twenty-second weekly machine pass. One gate route, one doctrine fix, two proposals, carried items

Due because `art-preflight-has-no-bespoke-route` reached repeat 2 (nos. 78, 80 and 81). The digest
(`out/2026-11-18/week_digest.md`, seven runs, six scored) ranks "primitive or low-poly model where a kit
model belongs" first at 6 runs and 16 rounds, and `variety` lowest on 4 runs.

Shipped in lane: `scripts/carousel/art_preflight.py --write --critics` binds the three-frame review from the
slide critics' hand-backs on a bespoke run dated after 2026-11-18 (commit 65713e28), and `BESPOKE.md` says a
material relief owns neither its light nor its camera (commit abf9dd4c).

### 1. PROPOSAL, for a maintainer: BESPOKE MODE names the critic route (`prompts/daily_routine.md`, human)

BESPOKE MODE step 3 says "There is no three-frame audition", and Phase 12's `panel_ready` still requires an
accepted `art_preflight.json`, so three runs assembled it by hand. Proposed wording for step 5, after the
critics: "Save each hand-back to `out/<date>/slide_critics.json` with the `render_sha256` of the PNG that
critic read, and run `art_preflight.py --date <date> --write --critics out/<date>/slide_critics.json`.
`needs_review` names any frame that still needs `carousel-art-director`." `BESPOKE.md`, "The gates on a
bespoke run", already carries it, so a run reading the doctrine finds it today. A further option, under
`.claude/agents/carousel-slide-critic.md`: the critic prints the `sha256` of the PNG it read in its hand-back,
so the digest comes from the reader rather than the showrunner.

### 2. PROPOSAL, for a maintainer: a TXBENCH key and a modest oblique on a bespoke deck (`assets/js/txbench.js`, human)

`TXBENCH.relief` replaces any light with the chassis's and throws `TXBENCH light differs from the chassis`
otherwise, and draws plan view only. A bespoke deck gives each slide its own light (BESPOKE.md), so the relief
is the one route that can't take it. Evidence: nos. 79 (frames 3, 5 and 8) and 81 (queue
`relief-bench-locks-camera-and-key`), and no. 80's round 3 top ranked artwork defect, slide 2, a flat
orthographic relief whose named fix was a three quarter camera. Proposed: when `TXDECK.deck().bespoke` is
true, accept `o.light` as given. An oblique is a larger change (the cast march assumes plan), so the doctrine
now routes that picture to `txthree`.

### Deferred in lane

- **The artwork lift.** The last shipped round is 2026-11-17 round 3. Its ranked defects are slide 2, the
  relief (item 2 above), slide 7's gilded page stack, slide 4's tray pages and slide 1's scoring machine, all
  one-deck story models, and slide 6's mullion tangency, a composition. The recurring model under the top
  theme is the kit person (repeat 8, hands named on nos. 79 and 80), and no. 81 renders it on frames 2, 5 and
  8 while its artists rework them. Kit files are not in `art_preflight`'s binding
  (`art-preflight-binding-misses-kit-families`), so a default change today would move pixels under an
  accepted review without staling it. Carried a third time. 2026-11-13 item 4 is the proposal that unblocks it.

### Carried

Every other open item is carried as it stands. No frontier scan: the brief for this pass names none.

## 2026-11-22, the twenty-third weekly machine pass (run 2026-11-21). One kit pose, one gate, one digest fix, one escalation

Counts are from `scripts/carousel/week_digest.py --date 2026-11-21` after its round fix, seven shipped runs,
November 15th to 21st. Top theme: primitive or low-poly model where a kit model belongs, 7 runs, 20 rounds.
`story_and_stakes` was the lowest criterion on 5 of 7 decks (week mean 6.96); `artwork_craft` on 1.

### Shipped in lane

- **The artwork lift, a kneel for the kit person** (`assets/js/kit/people.js`, a6ac4132). No. 84 frame 8 sank a
  standing kit person to its knees and built shins and boots by hand ("The kit has no kneel", its own
  comment); all three judges in all three rounds charged the medic, the round 3 craft fix naming "a properly
  jointed figure ... kneeling". `pose: 'kneel'` is additive: no existing pose or seed moves a pixel, so it
  stales no accepted review (the reason the last three passes deferred a default change to the person).
  The near detail of hands and hair (`kit-person-reads-as-mannequin-within-two-metres`, repeat 8, and
  `kit-people-cartoon-at-table-range`) is still open.
- **panel_ready refuses a stale bespoke brief** (954a9f9b), queue `bespoke-brief-stale-after-panel-repair`.
- **week_digest reads flat score layouts** (3feb2718). It had counted no. 84's three rounds as one round 0.

### 1. ESCALATED, for the owner: may a lit accent prop count toward the accent floor? (`scripts/carousel/layout_check.py`)

Queue `accent-floor-forces-flat-painted-props`, repeat 2: no. 68 frames 5, 6 and 8 (every dusk gold prop
painted flat, charged by all three judges in all three rounds), no. 70 frames 2, 4, 5 and 9 (the ember band
stretched and painted MeshBasic), no. 84 frames 1, 4, 5, 8 and 9 (thin lime beams measured 0.0000 to 0.0014 of
a frame against the 0.002 floor). A lit material shades 15 to 30 Lab from the hex, outside the 12 Lab
window, so runs paint the accent flat to pass. The fix is in lane, and both shapes on the queue line widen
what the gate counts: a hue and chroma band admits warm surfaces that are not the accent, and a declared
lit prop is an exemption by declaration. Neither can be shown not to loosen the gate without a replay corpus
of lit accent props and of false accents (a brass prop beside a gold accent, a warm floor), so this pass did
not make it. Asked: the owner's ruling on which shape, and the pass after builds the corpus and ships it.

### Carried

Every other open item is carried as it stands. No frontier scan this pass.

## 2026-11-24, the twenty-fourth weekly machine pass (run 2026-11-24). One kit hand, four gates, three proposals

Counts are from `out/2026-11-24/week_digest.md`, six shipped runs, November 18th to 24th. Top theme: primitive
or low-poly model where a kit model belongs, 6 runs, 18 rounds. `story_and_stakes` and `variety` were the
lowest criterion on 3 decks each; `artwork_craft` on 1 (week mean 7.37). The one hard fail of the week (no. 86
round 3, a doubled attribution in caption.txt) escaped every gate.

### Shipped in lane (working tree, uncommitted; the showrunner commits under the upgrade stamp)

- **The artwork lift, a pressing finger for the kit person** (`assets/js/kit/people.js`). `handShape:
  [left, right]` with `hands`, each `grip` (default, unchanged) or `press`: the hand opens to a pointing
  hand, palm down, and the index fingertip lands on the point. `attach.hands[i]` publishes `press`, the
  measured `tip` and `short` (tip to point). Lifted from no. 86 frame 6's chassis, which built the finger
  out of two capsules on a fist. Proof `out/2026-11-24/tmp/kitproof/render/slide-03.png`: tips 0.001 and
  0.012 m from their points. Additive: no existing call changes.
- **layout_check's bespoke exemption is the rotation alone** (`scripts/carousel/layout_check.py`), queue
  `layout-cli-passes-what-ship-refuses`, repeat 2 (nos. 82, 83, 86).
- **fig_inject blanks string literals before the dynamic match** (`scripts/carousel/fig_inject.py`, with
  `shipped_check.g_fig_lines` noting an archived deck through 2026-11-24 written under the old reading),
  queue `fig-inject-reads-string-literals-as-dynamic`, repeat 1 (nos. 80, 86).
- **caption_check fails a clause printed twice; copy_sync_check fails copy.json's caption differing from
  caption.txt** (`scripts/carousel/caption_check.py`, `scripts/carousel/copy_sync_check.py`), queue
  `caption-check-misses-doubled-clause`, the week's one hard fail.
- **plan_render_check reads a node the report cut at its window from the slide source past the cut**
  (`scripts/carousel/plan_render_check.py`), queues `render-report-truncates-long-text-node` (no. 74) and
  `render-report-truncates-long-text-nodes` (no. 86), one defect queued twice.

### 1. PROPOSAL, for a maintainer: a GATE_LESSONS entry for the exemption wider than its doctrine (`knowledge/shared/GATE_LESSONS.md`, human)

The brief says a changed gate belongs in GATE_LESSONS, and that file is `human` lane. Proposed entry: "An
exemption written wider than the rule it implements. BESPOKE.md stood down layout_check's archetype rotation;
the command line exempted every finding, so the routine's `layout_check --require` exited 0 on bleeds a rect
never reached, a GRID that read as one piece and an accent on no frame, while `shipped_check.g_layout`,
which had no exemption, refused the same decks at ship on nos. 82, 83 and 86 after the panel. Check instead
that an exemption names the findings it covers, and that the in-run command and the ship gate return the
same verdict on the same deck." The replay is in `layout_check --self-test` case (e2).

A residue the maintainer should rule on: `shipped_check.g_layout` still refuses the ROTATION on a bespoke
deck, which BESPOKE.md and Phase 12b stand down. No bespoke deck has shipped a rotation finding, so nothing
has hit it. This pass did not exempt it there, because that would loosen a ship gate.

### 2. PROPOSAL, for a maintainer: a repaired frame gets its critic before the panel rescores (`prompts/daily_routine.md`, human)

Queue `panel-repair-can-lower-the-art`, repeat 1: no. 84 (art median 7.3 to 6.6 to 7.0 after literal round 2
repairs to frames 3, 6 and 8) and no. 86 (frame 4's critic score 7.5 to 7.2, frame 6's 6.8 to 6.6, after the
round 2 panel's repairs). The fix is a step in Phase 15 of the routine: the repaired frame's slide critic,
holding the panel's charge, scores it before the panel does, and a repair scored under the frame it replaced
is reverted. The routine is not this lane's.

### 3. PROPOSAL, for the owner: does a withdrawn rebuild verdict still mean a second concept? (`prompts/daily_routine.md` BESPOKE MODE, human, and `knowledge/carousel/BESPOKE.md`)

Queue `rebuild-round-took-critic-fixes`, repeat 1: no. 81 and no. 86, where frames under 8.0 took a last
repair round on their critics' fixes instead of the second concept BESPOKE step 3 names, and the panel then
charged the first concepts' defects (no. 86 frames 7, 4, 6 and 9). Either reading is a doctrine decision that
changes the routine's round structure and its cost, so this pass asks rather than picks.

### Deferred in lane

- `accent-floor-forces-flat-painted-props`, repeat 3 (nos. 68, 70, 84, 86): still waiting on the 2026-11-22
  ruling (item 1 of that pass). Unchanged.
- `kit-person-reads-as-mannequin-within-two-metres`, repeat 9: this pass's press hand answers the table range
  for a pointing hand only. Seen in this pass's own proof: the `point` hand's four knuckle spheres sit as
  separate beads across the curled fingers at a close camera. That is the next kit fix for the person.

### Carried

Every other open item is carried as it stands. No frontier scan this pass.

## 2026-11-26, the twenty-fifth weekly machine pass (run 2026-11-26). One kit lift, one gate, one self-test repair, five proposals

Digest `out/2026-11-26/week_digest.md`, six shipped runs (2026-11-20 to 2026-11-26). Top theme "primitive or
low-poly model where a kit model belongs", 6 runs of 6, 18 rounds. Lowest criteria by runs: variety 4,
story_and_stakes 3, voice 3, artwork_craft 2. Due because `accent-gold-drifts-per-frame-under-cool-tone` stood
at repeat 2.

Shipped in lane: `turbine_blade` and `turbine_blisk` in `assets/js/kit/industry.js` (installHot) at no. 88's
judges' named fix, with `scripts/carousel/kit_hot_check.mjs`; `panel_ready.check_one_disclosure` and the
BESPOKE.md dek sentence rule; the no. 84 brief replay in `panel_ready --self-test` restored to the briefs as
first shipped. Ledger entry `2026-11-26 weekly` in `ledger/carousel/upgrades.json`.

### 1. PROPOSAL, for a maintainer: the accent material that holds its hue (`assets/js/txlook.js`, human)

Queue `accent-gold-drifts-per-frame-under-cool-tone`, repeat 2, the item that made this pass due: no. 79 (dusk
gold read salmon, mauve, burnt copper, peach, apricot and orange red across frames 1, 2, 5, 7 and 9 under the
explainer tone; five frames built their own warm PMREM), no. 87 (flag gold #ffc83d read lemon or orange on
frames 1, 4 and 5 until materials were recalibrated against measured output), no. 88 (the chassis gold read
salmon under the cerulean studio until deepened to 0xd9803e with emissive; frame 5's tab rebuilt at #ec9424).
Three decks in eleven days each spent repairs re-deriving one material by eye. The fix is a `TXLOOK` helper,
`TXLOOK.accentMaterial(hex, tone)`, that returns one material whose albedo, emissive share and environment
weight were solved against the tone's own studio so the RENDERED accent lands within one just noticeable
difference (Delta E*ab of 2.3, the just noticeable colour difference Sharma's Digital Color Imaging
Handbook gives) of the declared hex. The
solve is a measurement, not a guess: render a swatch row under `TXT.studio(R, { tone })` for each of the five
tones, read the centre pixels, and iterate the albedo until the rendered Lab sits on the target. No. 88's
own correction (0xe0956a declared, 0xd9803e plus emissive 0.28 rendered on target under explainer) is the
first data point. This pass did not put it in the kit as a family side effect: an accent is a deck's LOOK, not
a model, and a helper attached to K from a family file would be an API the registry does not declare.

### 2. PROPOSAL, for a maintainer: wire the hot section check into CI (`.github/workflows/guards.yml`, human)

`node scripts/carousel/kit_hot_check.mjs --self-test` and `node scripts/carousel/kit_hot_check.mjs`. Both run
in node with three.js and no browser in about a second. Without them, a later edit to `installHot` that
mirrors a tip again is caught only by the model's own throw at make(), which a frame meets mid render.

### 3. PROPOSAL, for a maintainer: two GATE_LESSONS entries (`knowledge/shared/GATE_LESSONS.md`, human)

(a) "A replay that reads a shipped archive replays nothing once a later fix rewrites the archive."
`panel_ready --self-test`'s no. 84 replay read briefs 8 and 9 from `runs/carousel/2026-11-21/`; the run's ship
fix commit bde6e43d rewrote both to the repaired copy an hour after the replay was written, and the two cases
that prove the stale brief check goes red went red themselves on every run since. Nothing ran the self-test
in CI, so nobody saw it. Check instead: a replay fixes its defect in the fixture (the pre-repair lines are now
restored verbatim from ship commit 4ba3549e), and a self-test that has never run in CI is a decoration.

(b) "The machine ordered the boilerplate." BESPOKE.md told every slide artist to keep "drawn to illustrate"
in each dek it rewrote, and nine artists in parallel each kept one; judges docked voice for it on nos. 85 and
87. The gate is `panel_ready.check_one_disclosure` (from 2026-11-27), replayed on no. 85's copy (8 frames, red)
and no. 88's (1 frame, green), with two mutants watched go red.

### 4. PROPOSAL, for a maintainer: the slide artist's disclosure line (`.claude/agents/carousel-slide-artist.md`, protected path)

Line 61 says "Anything illustrative stays labelled". Add: "The generic 'drawn to illustrate' is printed once a
deck (BESPOKE.md); a frame whose drawing encodes a figure says what its drawing stands for in its own words."
The gate holds the rule without it; the line saves an artist a refused round.

### 5. FOR THE RUN, daily lane: the doubled percent (`scripts/site/article_check.py`, daily)

Queue `number-token-carries-percent`, repeat 0: no. 88's web edition printed "37% percent" because
`{{number:c6}}` renders the source's own "37%" and the prose added "percent"; the editions of October 2nd,
3rd and 5th carry the same form. `article_check.py` is `daily` lane, so the run that meets it next fixes it,
with a replay on the October 2nd edition.

### Deferred in lane

- `aviation-models-built-in-chassis`: the blade and the blisk shipped; `turboshaft_engine` with a hot end and
  `engine_stand` wait for a second deck that needs an engine, so the lift is judged against two decks' charges.
- `dossier-drifts-from-the-render`, repeat 1 (nos. 87, 88): comparing a dossier's nouns to built model names is
  a word match the kit's names don't support yet (no. 88's frame 7 built its blade with no kit name at all).
  With `turbine_blade` in the kit, the next deck's frame names it, and the comparison has something to read.
- `art-preflight-blocks-panel-on-repair` (no. 88): distinguishing a seat change from a composition change in
  `art_preflight` would let a changed frame keep a review it no longer matches, which loosens the binding. Left
  for a ruling; the queue line stays open.

### Carried

Every other open item is carried as it stands. No frontier scan this pass.

## 2026-11-27, the twenty-sixth weekly machine pass (run 2026-11-27). One kit lift, one gate, one self-test repair, five proposals

Digest `out/2026-11-27/week_digest.md`, six shipped runs (2026-11-21 to 2026-11-27). The top theme is "primitive or
low-poly model where a kit model belongs", named in 6 runs of 6 and 18 rounds. Lowest criteria by runs: variety 4,
voice 3, artwork_craft 3. The pass was due because `dossier-drifts-from-the-render` reached repeat 2.

Shipped in lane: `wrapped_ream` and `ream_pile` in `assets/js/kit/interior.js` (installPaper) at no. 89's named
fixes, with `scripts/carousel/kit_paper_check.mjs`. `plan_render_check`'s model drift kind and the `art_preflight`
refusal (runs after 2026-11-27). The text fallback reads unindented acceptance lists, which turns
`plan_render_check --self-test` green again at HEAD. Ledger entry `2026-11-27 weekly`.

### 1. PROPOSAL, for a maintainer: render_report.json survives parallel slide artists (`.claude/skills/carousel-engine/render.py`, protected path)

Queue `concurrent-renders-race-render-report`, no. 89. Five slide artists ran `render.py --only` into one render
directory. Each merged stale copies of the others' entries into `render_report.json`, so slide 2 carried a page error
from a failed attempt after a good render. render.py raised FileNotFoundError on a `.resolved` file another artist
had removed, and the run re-rendered seven frames by hand to make the report coherent. The fix is to read and merge
the report under an exclusive lock (`fcntl.flock` on a sibling `.lock` file), replace only the rendered slides'
entries, write by atomic rename, and name the `.resolved` files per invocation (pid suffix). Its self-test runs two
`--only` invocations at once and asserts that both entries survive. BESPOKE MODE runs nine artists at once, so this
recurs on every bespoke deck that parallelises renders.

### 2. PROPOSAL, for a maintainer: wire the paper count check into CI (`.github/workflows/guards.yml`, human)

`node scripts/carousel/kit_paper_check.mjs --self-test` and `node scripts/carousel/kit_paper_check.mjs`, next to
`kit_hot_check.mjs` (2026-11-26 item 2, still open). Both run in node in about a second. Without them, a later edit
that makes a pile taller than its count is caught only when a frame measures the ratio.

### 3. PROPOSAL, for a maintainer: a paper class in the surface pass (`assets/js/txsurface.js`, human)

Queue `surface-pass-speckles-paper`, no. 89. The pass classes kraft and paper as mineral and speckles them orange.
The kit's paper now opts out (`userData.txSurface = false`, proven by kit_paper_check), but a deck's own paper still
meets the pass. Add `['paper', /paper|kraft|ream|sheet|envelope|card(?!igan)|page\b|leaf/]` ahead of `mineral` in
WORDS, with fibre at sheet scale (base frequency near 4000 per metre, albedo variation under 0.04, no relief slope),
and a self-test case naming `os-kraft`.

### 4. PROPOSAL, for a maintainer: one fetch route that asks the boundary first (`scripts/shared/`, human)

Queue `ad-hoc-fetch-before-boundary`, repeat 1 (nos. 88 and 89). Twice a run script fetched a host before it
consulted `crawl_boundary`. No response was used, but the request was made. The fix is a new polite fetch helper (proposed name polite_get) under scripts/shared,
that every run script fetches through. It refuses a host `crawl_boundary.forbidden` names or whose robots.txt
disallows the project agent or ClaudeBot, before any request. `fetch_doc.py` would route through it too.

### 5. PROPOSAL, for a maintainer: a GATE_LESSONS entry (`knowledge/shared/GATE_LESSONS.md`, human)

"A plan describing a frame that is no longer there." Three decks rebuilt a frame and kept its dossier. A director
judged the frame against the stale plan and refused a correct build (no. 87, four close rebuilds). The gate is
`plan_render_check`'s model drift kind and `art_preflight`'s refusal. A named kit or chassis model must be built by
its frame, transitively. It is replayed on no. 87's first frame 9 plan (commit 57d864bb) and on no. 89's shipped
frame 9. Its honest limit is no. 88: a plan describing a vise in prose names no model, so nothing reads it. Check
instead: when a frame is rebuilt, rewrite its subject and technique in the same edit.

### Deferred in lane

- `audition-asks-impossible-true-scale-geometry` (no. 89, repeat 0). A subject-extent calculator for art_preflight
  is plausible, but one deck is not a recurrence. Queued as it stands.
- `chassis-texture-stretched-on-long-box`, repeat 1 (nos. 51, 89). The new kit paper maps its textures on plain
  BoxGeometry, which the surface pass leaves alone, because a mapped material keeps three's UVs. The root cause is
  TXT.roundedBox's packed UVs, which is engine work (human). It is not written up again until it recurs.
- `art-preflight-blocks-panel-on-repair`, repeat 1. It still waits on the ruling asked 2026-11-26.

### Carried

Every open repeat offender is re-escalated as carried, with the reason it already gave. No frontier scan this pass:
the model lift and the gate filled the time, and nothing in the digest pointed at an outside technique.

6. **`scripts/site/house_style_check.py` `_CITED` (human lane), proposed by the daily run of 2026-11-27.** Admit
   `Robin.Robinson@cpa.texas.gov`, the comptroller's comment address printed in the Texas Register proposal of
   November 20th (34 TAC Rule 3.308, TRD-202604746, claim c40) as the way to comment on it. The 2026-11-27
   edition reports that open comment window, the same case as the FAA and Tunney Act addresses already listed.
   Without it the run had to cut the address from frame 9's dek, from c40's quote and from the record's comment
   instructions, so a reader of the site is told to write in and is not told where.

## 2026-11-29, the twenty-seventh weekly machine pass (run 2026-11-29, carousel no. 90). One kit lift, two gates, six proposals

Due early: `art-preflight-blocks-panel-on-repair` and `accent-meaning-drifts-across-bespoke-frames` both reached
repeat 2 today. Digest `out/2026-11-29/week_digest.md`, five shipped runs, 2026-11-24 to 2026-11-29. The two
themes named in all five runs and fifteen rounds are "primitive or low-poly model where a kit model belongs" and
"type sitting on or fighting the art". "Render artifact (banding, aliasing, facets, stripes)" was named in four
runs and eight rounds, including all three rounds of no. 90.

### Shipped in lane

1. **The kit's machined metal** (`assets/js/kit/industry.js`, `installMachined`): `K.machinedFinish` (face mill,
   fly cut, ground, in copper, steel, aluminium or blued steel) and the `machined_plate` model. Round 3's top ranked
   artwork defect was no. 90's frame 8, "streak banded metal and no depth in the voids". Frame 5's own map rang
   with moire for all three judges in round 2 (queue `procedural-metal-texture-aliases-to-moire`). The frequencies
   are frame 5's field-tested cure. They hold a two pixel sampling floor when a frame passes its pixels per metre.
   Checked by `scripts/carousel/kit_machined_check.mjs`. The proof is `out/2026-11-29/tmp/kit/machined/render`, read
   at full size four times. Those readings fixed a texture seam at the plate's centre line, a base that read as a
   second plate, and ground scratches that streaked under a grazing camera until they ran at every angle. Its
   honest limit is copper, which goes near black in a navy world. A copper frame builds a warm environment.
2. **`art_preflight` keeps `needs_review` true** (queue `stale-needs-review-misleads-scorers`). `--settle`
   recomputes the field, and from runs after 2026-11-29 the check fails a list that disagrees with the bindings.
3. **`accent_spine.py`**, wired into `panel_ready` (queue `accent-meaning-drifts-across-bespoke-frames`, repeat
   2). It enforces one accent meaning with no "or", copied word for word into every brief. It catches no. 90 and
   none of the twelve other shipped declarations. Nos. 81 and 85 drifted under a single meaning, which is
   proposal 2.

### 1. PROPOSAL, for the owner: a ruling on `art-preflight-blocks-panel-on-repair`, now at repeat 2 (nos. 88, 89, 90)

Counted on no. 90: frames 1 and 9 were repaired in both panel rounds, and the art director read the cover four
more times. That is one reading per repaired frame per round, which is the minimum a binding to exact pixels
allows. **No change in this lane can lower it without letting a changed frame keep a review it no longer
matches**, which is the loosening the 2026-11-26 escalation refused. The cost can fall only one of two ways, and
both are the owner's choice: (a) on a bespoke run, a panel-repaired frame is re-scored by a `carousel-slide-critic`, and
that hand-back binds it through `--critics`, which the code already accepts for any frame. The art director then
reads only a frame the critic won't ship. This needs no code. It needs a line in Phase 15 of
`prompts/daily_routine.md` (human), and it does not reduce the count of readings. It moves them to the agent the
bespoke route already trusts, and whether that is cheaper was not measured this pass. (b) The
owner rules that a type seat or furniture change keeps the review. This pass does not recommend (b).

### 2. PROPOSAL, for a maintainer: the slide critic checks the accent against its meaning (`.claude/agents/carousel-slide-critic.md`, under `.claude/`)

Add to its hand-back a check that every surface in the accent's hue family is an instance of the brief's accent
meaning. Name any surface that is not as a fix. Nos. 81 and 85 declared one meaning and drifted on incidental
objects (teal stethoscopes, apricot limestone flags). `accent_spine.py` can't see that.

### 3. PROPOSAL, for a maintainer: run the spine check at Phase 10.5 (`prompts/daily_routine.md`, human)

At Phase 10.5, item 3 of BESPOKE MODE, add `python3 scripts/carousel/accent_spine.py --run out/<date>` after the
showrunner writes `accent.json` and the briefs. `panel_ready` already refuses the round, but that comes after
nine artists have drawn the second meaning.

### 4. PROPOSAL, for a maintainer: wire the kit checks into CI (`.github/workflows/guards.yml`, human)

`node scripts/carousel/kit_machined_check.mjs` and `node scripts/carousel/kit_paper_check.mjs` (from 2026-11-27),
each with and without `--self-test`. Neither appears in `guards.yml` today. Each is a model check that runs in
seconds in node with no browser.

### 5. PROPOSAL, for a maintainer: `prompts/carousel_studio.md` "Review changed evidence once" (human)

After "Set the overall decision to `accept` after all three are approved", add "then run `art_preflight.py
--settle` so `needs_review` says what is bound".

### 6. PROPOSAL, for a maintainer: two GATE_LESSONS entries (`knowledge/shared/GATE_LESSONS.md`, human)

"A field written once and read forever." `needs_review` was right when `--write` wrote it and wrong after the hand
merge. Two scorers believed it. Check instead: a status field in an artifact is recomputed from the thing it
summarises, or a check compares the two. "A spine artifact nothing read." `accent.json` was written for fifteen
runs and no script opened it. The defect it could have caught was in its own text. Check instead: when a run
writes an artifact, name the gate that reads it.

### Deferred in lane

- `absence-encoded-as-empty-containers-reads-unfinished` (no. 90, repeat 0) and
  `audition-asks-impossible-true-scale-geometry` (no. 89, repeat 0). One deck each is not yet a recurrence.
- "type sitting on or fighting the art" (5 runs, 15 rounds). The evidence spans type seats, washes and plates
  across a dozen different frames with different fixes. No single model or gate answers it this week, and the
  typeSeat helper is `txlook.js`, which is human.

### Carried

Every other open repeat offender is carried with the reason it already gave. No frontier scan this pass: the
kit lift and its four proof readings filled the time.

## 2026-12-04, the twenty-eighth weekly machine pass (run 2026-12-04, carousel no. 94). One gate, three proposals

Due early: `claim-text-outruns-its-quote-unchecked` reached repeat 2 today. Digest `out/2026-12-04/week_digest.md`,
five shipped runs, 2026-11-29 to 2026-12-04. The digest's integrity hard fails name the class on three of the five
decks (no. 92 rounds 1 and 2, no. 94 round 2), and the queue line adds no. 93's round 1 finding.

### Shipped in lane

1. **`scripts/carousel/claim_scope.py`**: a claim's text may not say more than its verbatim quote. It flags a
   scope word the quote lacks (only, every, all, never, none and their kin), a year range ("From 2042") over a
   quote that carries one year, an acronym explained by words no quote carries ("the stability assessment ERCOT
   calls a QSA", on the claim and on the caption and slide copy), and an "and" clause whose words are all absent
   from the quote (no. 93's c16). `claims_check.py --date` runs it at Phase 6, and `panel_ready` runs it before
   every round, because a copy repair often rewrites a claim. Both judge runs dated after 2026-12-04 only. Its
   self-test replays the four shipped defects red and their accepted repairs green, and `claims_check --self-test`,
   which CI already runs, runs it. Measured over the 95 shipped claims files it would have raised a median of one
   finding a deck, 39 decks none. Each finding is a ten second repair: lengthen the quote or cut the word.

### Artwork, deferred with its counts

The week's artwork themes are composition defects with a different fix on every frame: "largest object
unmodelled" 5 runs and 13 rounds, "primitive or low-poly model where a kit model belongs" 5 and 12, "type sitting
on or fighting the art" 5 and 12. No judge named one model as the fix in two runs. The one kit model that recurs is
`kit-person-reads-as-mannequin-within-two-metres` (queue repeat 12, no. 93 frame 2 and no. 94 frame 8 this week).
It was worked by passes on 2026-11-24, 2026-11-26 and 2026-11-27 and is still charged. It needs a face, hand and
hair lift that does not fit this pass's time box. It stays open and is the next pass's first job.

### 1. PROPOSAL, for a maintainer: the fact-checker's brief (`.claude/agents/carousel-fact-checker.md`, under `.claude/`)

Add one rule. "A claim's text says no more than its quote. Never add a scope word (only, every, all, never), a year
range or an expansion of an acronym the quote does not carry. Lengthen the quote instead. `claims_check` fails a
text that does." The gate catches it at Phase 6, and the brief stops the agent writing it.

### 2. PROPOSAL, for a maintainer: Phase 15 copy repairs (`prompts/daily_routine.md`, human)

Where a panel repair rewrites a claim's text, run `python3 scripts/carousel/claims_check.py --date <date>` before
the next round. `panel_ready` already refuses the round. This names the check at the step that makes the defect.

### 3. PROPOSAL, for a maintainer: a GATE_LESSONS entry (`knowledge/shared/GATE_LESSONS.md`, human)

Title: "The quote was checked against the source, and nothing checked the sentence against the quote". `claims_check`
proved every quote was in a fetched page, so three decks shipped a text wider than its quote with that gate green.
What to check instead: the text against the quote, the sentence a reader receives against the words that prove it.

## 2026-12-08, the twenty-ninth weekly machine pass (run 2026-12-08, carousel no. 98). Two tools, one kit lift, four proposals

Digest: 7 shipped runs, 2026-12-02 to 2026-12-08. `story_and_stakes` was the lowest criterion on 6 of 7 decks (week
mean 6.81); `artwork_craft` on 1 (mean 7.13). Due early on two queue items at repeat 2.

### Shipped in lane

- **The kit person's open resting hand**, `handShape: 'rest'` in `assets/js/kit/people.js`, at the round 3 craft
  judge's named fix for no. 93 frame 2 ("hands resting on the lectern edge"). The queue item it answers is at repeat
  12; this week no. 93 frame 2 (all three rounds), no. 92 frames 6 and 9 and no. 94 frame 8 charged the person. The
  default person is unchanged, byte for byte, which `node scripts/carousel/kit_hand_check.mjs --against-head` proves,
  so no accepted review moves. Proof: `out/2026-12-08/tmp/kit-hand/render/` (rest against grip, close and at
  lectern range). Residual at full size: the knuckles on a close flat hand still read as four beads.
- **`scripts/carousel/render_one.py`**, the parallel render workaround nos. 90 and 98 ran by hand, as a tool, and
  BESPOKE.md step 2 sends every artist through it. Queue `concurrent-renders-race-render-report` (repeat 2) and
  `render-report-clobbered-by-parallel-renders`.
- **BESPOKE.md step 2, the strike refusal repair**: seat the struck block or move the edge before rendering again.

### 1. PROPOSAL, for a maintainer: the slide artist's render line (`.claude/agents/carousel-slide-artist.md`, under `.claude/`)

Line 78 tells the artist to run `render.py ... --only NN` into the render folder. Change it to
`python3 scripts/carousel/render_one.py --slides-dir <slides dir> --out-dir <render dir> --only NN --timeout 300000`,
which takes the same flags and passes the rest to render.py. BESPOKE.md already says so; the agent file is what the
artist reads first. The in-place render.py fix (2026-11-27 item 1) stays the better answer and would make this tool a
thin wrapper.

### 2. PROPOSAL, for a maintainer: qa's strike test reads lighting edges as drawn rules (`.claude/skills/carousel-engine/qa.py`, protected)

Queue `artist-render-budget-spent-on-struck-text`, repeat 2 (nos. 94, 97, 98). `canvas_rules` reports any unbroken
luminance run through a glyph band. A cast shadow edge or a lit table edge under a seated wash is one, so artists spent
13 to 17 renders against a cap of 6 on no. 94. Proposed: when the run sits inside an element's declared seat (the
CH.seat rect render.py can record beside `rules`) and its contrast against the seat's own median is under the 3.0 to 1
non-text contrast bar, report a warn rather than a fail. Its self-test keeps the 2026-08-18 captured strike red.

### 3. PROPOSAL, for a maintainer: wire two self-tests into CI (`.github/workflows/guards.yml`, human)

`python3 scripts/carousel/render_one.py --self-test` and `node scripts/carousel/kit_hand_check.mjs --self-test`,
beside `kit_hot_check.mjs` (2026-11-26 item 2 and 2026-11-29 item 4 are still open for the other kit checks). Each
runs in seconds with no browser.

### 4. PROPOSAL, for a maintainer: a GATE_LESSONS entry (`knowledge/shared/GATE_LESSONS.md`, human)

Title: "Every artist's render passed, and the report was the last writer's". render.py was right for one invocation
and wrong for nine at once, because its read-merge-write had no lock. What to check instead: a shared artifact's
writers, counted, before trusting what it says about any one of them.

### Deferred, with the digest's counts

- `story_and_stakes` lowest on 6 of 7 runs. The fix is selection and the copy chamber (`research-story-texas-stake-thin`,
  queued today at repeat 0), which is the routine's prompt and the selection brief, not a machine file this pass owns.
  Carried for a week to see whether it recurs as a queue item.
- "no contact, dirt or grime where things meet the ground" 7 runs, 16 rounds; "type sitting on or fighting the art"
  7 and 14; "largest object unmodelled" 6 and 13. Composition defects with a different fix on every frame, and the
  contact and type seat helpers are `assets/js/txthree.js` and `assets/js/txlook.js`, both human.

## 2026-12-09, the thirtieth weekly machine pass (run 2026-12-09, carousel no. 99). One kit lift, one gate report, three proposals

Digest: 7 shipped runs, 2026-12-03 to 2026-12-09. `story_and_stakes` was the lowest criterion on 5 of 7 decks (week
mean 6.93); `artwork_craft` on 2 (mean 7.09). Due the day after the last pass because the queue holds 19 repeat
offenders; today's run bumped kit-people-cartoon-at-table-range, accent-hex-drifts-under-the-light and
art-preflight-has-no-cap-route.

### Shipped in lane

- **A near detail level for the kit person's hand**, `handDetail: 'near'` in `assets/js/kit/people.js`. No. 99's round
  3 judges ranked frame 4's mannequin attorneys first; frame 9's slide critic asked to "Bridge the wrist into the sleeve"
  after the art director named a seam at the wrist and the hand was cropped out. A close proof of frame 9's own sitter
  showed both causes: the palm began in a flat cap 0.026 m thick against a 0.038 m wrist, so a plate edge stood where
  hand met arm, and four low-poly knuckle spheres sat on the back of the hand as beads. A near hand starts inside the
  forearm at the wrist's own thickness with a rounded root, carries its knuckles as swellings of the finger roots inside
  the palm, and draws no bead. Opt in, so every person built without it, today's rest hands included, is byte identical
  to HEAD. Proof: `out/2026-12-09/tmp/kit-wrist/compare.png` (before above, near below, six poses). Still open on the
  queue item: the face and hair near detail, and a sleeve cuff for the close crop.
- **layout_check names what the accent rendered as.** When the accent misses its presence floor, the failure now lists,
  frame by frame, the median colour of the accent-sized patch nearest the declared hex and its Lab distance. Nos. 96,
  97 and 99 each guessed at that colour by redeclaring or swapping materials. The presence count is unchanged.

### 1. PROPOSAL, for a maintainer: a GATE_LESSONS entry (`knowledge/shared/GATE_LESSONS.md`, human)

Title: "The gate said the accent was missing, and the accent was on every frame". layout_check counted the declared hex
within 12 Lab and reported 1 of 9 on no. 96 while every gold material carried the accent a few units outside it. What to
check instead: when a colour gate fails, what colour the frame actually holds where the colour should be.

### 2. PROPOSAL, for a maintainer: the near hand on by default for a close person (`prompts/daily_routine.md` or the slide artist brief, `.claude/agents/carousel-slide-artist.md`)

The near hand is opt in because kit files are outside art_preflight's binding (UPGRADE_BACKLOG 2026-11-13 item 4). The
slide artist brief should say: any person whose hand is within about a metre of the camera takes `handDetail: 'near'`.

### 3. RULING NEEDED: art_preflight's cap route (queue art-preflight-has-no-cap-route, repeat 2, nos. 95, 96, 97, 99)

Every bespoke run hand assembles the accepted audition review at the round cap, because `art_preflight --write` accepts
a bespoke review only when the critics scored frames 1, 5 and 9 at 8.0 or more; no. 99 rebound it six times, four for
copy-only edits. A `--accept-at-cap` route that writes the review from the final critic scores, names the shortfall and
binds the CURRENT inputs would be more honest than hand copying (no. 97 copied stale hashes). It also lets a review read
"accept" that no director gave, which is the loosening the 2026-11-26 escalation of art-preflight-blocks-panel-on-repair
refused. Not built in lane; the owner or a maintainer decides whether the cap's "the deck always ships" reaches the
review record.

### Deferred, with the digest's counts

- "no contact, dirt or grime where things meet the ground" 7 runs, 17 rounds; "type sitting on or fighting the art" 7 and
  14; "largest object unmodelled" 6 and 15. Per-frame composition; the contact and seat helpers are `assets/js/txthree.js`
  and `assets/js/txlook.js`, human.
- `story_and_stakes` lowest on 5 of 7. Selection and copy, the routine's prompt (`research-story-texas-stake-thin`).

## 2026-12-11, the thirty-first weekly machine pass (run 2026-12-11). One kit lift, one scheduling fix, three proposals

Digest: 5 shipped runs, 2026-12-05 to 2026-12-09, every one of them already in the 2026-12-09 pass's digest of seven.
`story_and_stakes` was the lowest criterion on 4 of 5 decks (week mean 6.9); `artwork_craft` on 1 (mean 7.12). Due
because 20 open repeat offenders kept the day after any pass due; the newest date on any open line was 2026-12-09.

### Shipped in lane

- **Kit `card_catalog`**, `assets/js/kit/interior.js`, at no. 97 frame 9's named fixes (round 1 and round 3 top ranked
  craft defect; the integrity judge's last fix "stand frame 9's cabinet on feet with contact and mate the runners to the
  drawer"). A full-height cabinet of `rows` x `cols` bays on a plinth and four glides at y 0, its open bay a real hollow,
  its drawer an `index_card_drawer` carried on full extension slides mated to the drawer's side, nothing under it. Answers
  primitive model where a kit model belongs (5 of 5 runs, 11 rounds), no contact (5 of 5, 12) and largest object
  unmodelled (4 of 5, 9) for this subject. `scripts/carousel/kit_catalog_check.mjs` proves it and replays the drop legs.
  Proof `out/2026-12-11/tmp/kit-catalog/render/`. Queue drawer-cabinet-reads-short-on-posts shipped.
- **machine_due counts a repeat offender only when a run met it after the last pass.** 25 weekly entries in
  upgrades.json in two months, four runs of consecutive days. The seven day schedule is untouched.

### 1. PROPOSAL, for a maintainer: run kit_catalog_check in CI (`.github/workflows/guards.yml`, human)

`node scripts/carousel/kit_catalog_check.mjs --self-test` and `node scripts/carousel/kit_catalog_check.mjs`, beside
item 3 of 2026-12-08 (two self-tests still unwired). The CUP case guards a shipped deck: no. 97's frame 9 throws unless
`index_card_drawer`'s default builds exactly one cup pull.

### 2. PROPOSAL, for a maintainer: say in Phase 17 that the DATE makes the pass due early (`prompts/daily_routine.md`, human)

Phase 17 says "the count is what makes a repeat offender jump the week". From 2026-12-11 it is the run's date appended to
the item's evidence, after the last pass, together with the count. Suggested wording: "Raise its `repeat` count in place
and add this run's date to its evidence, because a repeat offender with a date after the last pass is what makes the
weekly pass due early."

### 3. PROPOSAL, for a maintainer: the contact theme is not a missing call (`assets/js/txthree.js`, human)

"No contact, dirt or grime where things meet the ground" was named on 5 of 5 runs in 12 rounds, deferred by the 2026-12-09
pass as per-frame composition. Counted this pass over the 45 shipped slide sources: 35 call `TXT.contact`, including no.
98 frames 2 and 3 whose judges said "floats in a cyan void ... a contact shadow". So the call is made and the reader still
sees no contact. Worth measuring at thumb size what `TXT.contact` darkens under a studio subject, against the
contact-hardening shadow the key already casts, before changing either.

### Deferred, with the digest's counts

- "type sitting on or fighting the art" 5 runs, 10 rounds. The seat helper is `assets/js/txlook.js`, human; the strike
  root fix is 2026-12-08 item 2.
- `story_and_stakes` lowest on 4 of 5. Selection and copy, the routine's prompt (`research-story-texas-stake-thin`).
- "object in a void" 3 runs, 6 rounds; "dead or empty region" 3, 5. Composition, under the art director's reading.

## 2026-12-17, the thirty-second weekly machine pass (Texas Machine Fix routine). One digest fix, one kit lift, five proposals

Digest: `out/2026-12-17/week_digest.md`, three shipped runs (2026-12-11, 2026-12-15, 2026-12-16). `machine_due.py` was
due on three repeat offenders met since the 2026-12-11 pass: deck-reel-cannot-clear-the-room, kit-person-reads-as-
mannequin-within-two-metres and art-preflight-has-no-cap-route.

### Shipped in lane

- **The digest read one run of three.** Nos. 101 and 102 shipped their judges' cards as `score-<lens>.json` beside
  `score.json` with no `scores/` history, and `week_digest.py` read only `scores/`, so the digest as computed for this
  pass drew every theme and every ranked defect from 2026-12-11 and said nothing about the other two. It now reads the
  final cards when there is no history and names those runs FINAL ROUND ONLY (and a run with no card at all NO JUDGE
  CARDS). Read again, "primitive or low-poly model where a kit model belongs" is 3 runs of 3 (5 rounds), "no contact"
  3 of 3 (4), "largest object unmodelled" 3 of 3 (3) and "type sitting on the art" 3 of 3 (3), where the computed digest
  had each at 1 of 3.
- **Kit sedan nose**, `assets/js/kit/vehicles.js`, at no. 102's cover's named fix (round 3 craft: "a low-poly box with
  a flat black grille slab ... Model a chamfered bumper and split grille"). The slab is replaced by a framed upper slot
  under a chrome strip, a body colour bumper band with a chamfered crease, a framed lower intake with a dark cavity,
  slats, fins and the plate, corner vents and a black lip, each panel seated on the nose's slope.
  `scripts/carousel/kit_sedan_nose_check.mjs` proves split, recess, framing and lamp names on five builds and goes red
  on HEAD's source. Proof: `examples/kit/build.py --family vehicles --names sedan` through the engine, plus a replay of
  no. 102's own `slide-01.html` (`out/2026-12-17/tmp/replay/render/`); `examples/kit/sizes.py` 151 of 151.

### 1. PROPOSAL, for a maintainer: ship the panel's round history (`prompts/daily_routine.phase-16-18.md`, human)

Phase 16's "Copy artifacts to `runs/carousel/<date>/`" stopped carrying `scores/` from 2026-12-15, so the shipped run
keeps only its last round's cards. The digest now SAYS so, but one round can't show a theme every round named, which is
the brief's test for a defect the run's repairs could not reach. Suggested: name `scores/r<N>/score-<lens>.json` (each
round's three cards, copied as the round closes) in the copy list, or have `scripts/carousel/panel.py` archive each
round's cards into `out/<date>/scores/r<N>/` so a wholesale copy carries them.

### 2. PROPOSAL, for a maintainer: run kit_sedan_nose_check in CI (`.github/workflows/guards.yml`, human)

`node scripts/carousel/kit_sedan_nose_check.mjs --self-test` and the plain check, beside kit_catalog_check (2026-12-11
item 1, still unwired). The LAMPS case guards a shipped deck: no. 102's slide 1 throws unless it finds two lamp meshes
by name.

### 3. PROPOSAL, for a maintainer: the deck Reel can't clear the room (`scripts/deck_reel.py`, `daily` lane)

Queue deck-reel-cannot-clear-the-room, repeat 2, held 2026-12-15 and 2026-12-16. The fix (per-slide cut points,
transition type, clip offsets and sfx cues from the sealed plan) is in `scripts/deck_reel.py`, which the `upgrade` lane
does not own, and it is a larger build than one bounded change. It belongs to the next maintainer or Machine Fix session
that may write `daily` files.

### 4. PROPOSAL, for a maintainer: the slide artist rigs txMotion before hand-back (`.claude/agents/carousel-slide-artist.md`)

Queue released-slides-carry-no-motion-rig, met 2026-12-16 (no. 102 slides 01, 04, 06 and 09 unrigged). The brief should
ask for `window.txMotion` keyed to the slide's voice line, seconds from `deck_reel.plan()`, rendered at plate size with a
frozen shadow map, under the contract in `scripts/carousel/motion_plates.py`'s docstring. `.claude/` is unreachable
unattended.

### 5. PROPOSAL, still waiting on a ruling: art_preflight's cap route

Queue art-preflight-has-no-cap-route, repeat 3, met 2026-12-16 (no. 102, four director rounds on frame 4 and hand
rebinds after every later repair). Writing an `accept` without a director's reading is the loosening the 2026-11-26 and
2026-12-09 escalations refused; it still needs the owner's ruling (2026-12-09 item 3).

### Deferred, with the digest's counts

- kit-person-reads-as-mannequin-within-two-metres, repeat 14, met by no. 101 frame 2 and no. 102 frame 5 (all three
  rounds each). The 2026-12-16 judge's named fix is "model the shirt folds and hair", the face and hair near detail level
  every pass since 2026-10-26 has called a larger build than one bounded change. This pass's artwork slot went to the
  sedan, a model fix the judge spelled out part by part on a cover. First artwork item for the next pass.
- "no contact" 3 runs, 4 rounds: `assets/js/txthree.js`, 2026-12-11 item 3 stands.
- "type sitting on or fighting the art" 3 runs, 3 rounds: `assets/js/txlook.js`, human, 2026-12-08 item 2 stands.

---

## 2026-12-17, Texas Machine Fix: three `check-` fixes ready for a maintainer (`human` files)

The Machine Fix routine built and tested each of these, then held them, because each needs a `human`
script and `prompts/machine_fix_routine.md` says such an item is written up here and stays open. Each
patch applies cleanly to `main` at 2026-12-17 (`git apply --check`). Apply with
`git apply knowledge/carousel/patches/<file>` and run the listed tests.

### 1. `check-telegram-markdown-asterisks` (`scripts/caption_gate.py`, `scripts/upload_post_rest.py`)

Patch `patches/2026-12-17-check-telegram-markdown-asterisks.patch`. The gate gains `MARKDOWN_EMPHASIS`
(`**` or `__` outside a link) as a problem on every platform, `repair()` drops it outside links, and
`telegram_caption()` strips a wrapping `**` or `__` from the head before it bolds it. Tests:
`python3 scripts/caption_gate.py self-test` (three new expectations) and
`python3 scripts/upload_post_rest_test.py` (new `test_telegram_caption_never_doubles_markdown_bold`),
both green here. TexasAIDispatch now carries `caption_gate.py` byte for byte with a daily drift
check, so once this lands, copy the file to Dispatch the same day or its `docket-shared` check goes red.

### 2. `check-reel-voice-splits-on-honorifics` (`scripts/reel_voice.py`)

Patch `patches/2026-12-17-check-reel-voice-splits-on-honorifics.patch`. `sentences()` rejoins a
split whose left side ends on a title or abbreviation (Rep., Sen., Gov., Lt., Dr., Mr., Mrs., Ms.,
St., Jr., Co., Inc., U.S. and a few more). The self-test holds no. 102's slide 8 line. Test:
`python3 scripts/reel_voice.py --self-test`, green here.

### 3. `check-social-state-claim-refuses-cas-conflict` (`scripts/upload_post_state.py`)

Patch `patches/2026-12-17-check-social-state-claim-refuses-cas-conflict.patch`. `claim()` retries a
confirmed CAS conflict up to three times, only when the key is still absent and the remote advanced
monotonically, as `save_result()` does; a rival claim on the same key still blocks. The race tests
now expect two different deliveries both to land (the old assertion of one winner encoded the
defect), the pushes in that test are queued after a shared snapshot so the loser meets a real
non-fast-forward rather than a local ref-lock race, and two new tests hold the refusals. Test:
`cd scripts && python3 upload_post_state_test.py`, green three times running here.

### 4. PROPOSAL, for the owner: `check-bluesky-deck-lost-when-reel-held` (`prompts/daily_routine.delivery-rules.md`)

The queued fix (a four image pick when the Reel is held) contradicts the owner's delivery rule "Never
drop slides to fit a platform's image cap" and its Bluesky line ("report Bluesky BLOCKED"). The
routine prompt is the owner's. Suggested wording for the Bluesky line: "If the Reel is held and the
deck has more than four slides, post the cover, two evidence slides and the close as four images,
with the alt text naming the full deck at the site link."

## 2026-12-17 proposal: lift fleet_lot and plate_stack into the kit
The December 17th chassis `assets/js/deck/2026-12-17-fulllot-bespoke.js` builds a parking lot of rounded vehicles and a stack of licence plates by hand. Both are reusable count encodings; the upgrade lane can lift them into `assets/js/kit/` so a later deck does not rebuild them. Proposed by the daily run, not made.

## 2026-12-18, Texas Machine Fix: three more `check-` fixes ready for a maintainer (`human` files)

Same handling as 2026-12-17: each fix was reproduced, built and tested, then held, because each
needs a `human` script. Each patch applies cleanly to `main` at 2026-12-18 (`git apply --check`).
Apply with `git apply knowledge/carousel/patches/<file>` and run the listed test. The four items of
2026-12-17 above are still open and unchanged.

### 1. `check-platform-coverage-splits-one-story` (`scripts/platform_coverage.py`)

Patch `patches/2026-12-18-check-platform-coverage-splits-one-story.patch`. A post whose request or
job ID is in this repository's social state receipts (`upload_post_state.GitState.records()`) now
joins its edition's group first and no other edition's; a post with no receipt falls back to the
text match as before, and an unreadable state branch falls back to text alone. The self-test holds
velocity-2026-12-17-1's shape (one upload, three opening headlines, eight platforms): without
receipts it reads as more than one story (the defect, reproduced), with receipts it is one story
told on eight. Test: `python3 scripts/platform_coverage.py self-test`, green here.

### 2. `check-pinterest-pin-black-title-band` (`scripts/pinterest_pin.py`)

Patch `patches/2026-12-18-check-pinterest-pin-black-title-band.patch`. The title wash and the foot
fade take the tone's deep hue from `assets/js/txlook.js` (`TXLOOK.TONES[tone].low`, lifted toward its
`fill` until it clears L* 20, so `#342469` on `watch`) in place of NIGHT (L* 2). The title band's
near black share (L* under `value_register.DARK`) is measured and refused over
`value_register.V2_FRAME_DARK`, and the record gains `tone`, `wash` and `title_band_near_black`.
`build_pin` and the CLI take `tone` (default `explainer`); the alert card is unchanged. The self-test
refuses the old NIGHT band and checks all five tones. Tests: `python3 scripts/pinterest_pin.py
--self-test` and `python3 scripts/upload_post_rest_test.py`, both green here. Follow-up for the
same maintainer: `scripts/velocity/publish.py` and `scripts/deck_publish.py` should pass the post's
own tone to `build_pin` (both call it positionally today and would get `explainer`).

### 3. `check-velocity-music-credit-missing` (`scripts/velocity/publish.py`, and the owner's lane prompt)

Patch `patches/2026-12-18-check-velocity-music-credit-missing.patch`. The cause is the velocity
publisher, not the upload helper: `manifests()` credited `reel.json`'s `music.credit` only in the
YouTube description and the Facebook caption, while `reel.mp4` plays the same CC BY track on
Instagram, LinkedIn and TikTok. It now appends the credit to every video caption (a Lyria beat's
credit is empty, so nothing is added). The self-test's old line "no credit on the platforms section
5 does not name" encoded the defect and now expects the credit on all five video platforms. Test:
`python3 scripts/velocity/publish.py --self-test` (including `upload_post_rest.build` accepting
every manifest), green here.
Two parts not in the patch: (a) `prompts/daily_routine.velocity-lane.md` section 5 names the credit
for YouTube and Facebook only; it is the owner's file, so the suggested wording is "the reel JSON's
`music.credit`, when it has one, at the foot of every video caption (Instagram, LinkedIn, TikTok,
YouTube description, Facebook)". (b) The queued gate half (caption_gate refusing a library video
caption without the credit) needs a `.music.json` sidecar on `reel.mp4` as well as the Facebook copy,
because the gate can't know what a non-Facebook video plays today; that is a `velocity.py reel` change
first.

### 2026-12-18, later: all seven shipped, no more held patches

The owner, the same day: the routine exists to fix what is broken, not to park fixes for him to
apply. All seven items above (2026-12-17 items 1 to 4, 2026-12-18 items 1 to 3) shipped in ff3d7586:
the six patches applied as written, the Bluesky deck now goes as the Reel (the cover alone when the
Reel is held, never nothing), and the two owner prompt lines those fixes contradicted were updated.
`caption_gate.py` was copied to TexasAIDispatch the same day. The patch files are removed, and
`prompts/machine_fix_routine.md` now has the routine apply such fixes itself under the `human` lane.
