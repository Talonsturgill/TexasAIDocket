## PHASE 1 — CRAFT REFRESH (timeboxed, about 10 searches)

One rotating focus area. Not a survey. What is new in the technique you are most likely to reach
for today, and what would make this deck better than yesterday's.

Pick the focus from `ledger/carousel/artwork.json`: the technique or surface the last three decks
leaned on is the one to refresh, so the reading lands where the deck is weakest. Write what you
found in the run record under `## Craft refresh`, one line per finding with its URL, and hand it
to the directors in Phase 9. A finding that changes how a deck is made is proposed as an instinct
in Phase 17 with `instincts.py --add`, never typed into a doctrine file mid-run.

## PHASE 2 — SCOUTS AWAY, THEN THE RECORD'S WORKLIST

**Spawn the scouts first, then work the record while they run.** This is the whole reason the two
routines are better merged than adjacent: the scouts are subagents doing wall-clock work in
parallel, and the record's worklist is main-context work that does not need them. Doing the
record while they are out is free.

**READ `knowledge/shared/APPLICATIONS.md` FIRST.** The deck is about **AI IN USE** in Texas, and a
decision is context. The docket on this same site already publishes every decision every day, which
is exactly why the deck must not simply narrate it back.

The first version of this list had eight beats and six were policy or infrastructure. The sibling
in Alaska runs SIX and the shape is the correction: power and compute is ONE, policy and money is
ONE, and everything else is the field, the lab, the robots and what people are actually saying.

Spawn up to 6 `carousel-scout` agents, one per beat, **in a single message so they run
concurrently**:

| beat | what it covers |
|---|---|
| **`ai-in-the-field`** | the oilfield, farm and ranch, water, freight and the driverless lanes, rail and port, aviation and space, construction. Where the work is |
| **`clinic-and-classroom`** | the Texas Medical Center, MD Anderson, hospital deployment, and what is actually happening in schools |
| **`research-and-machines`** | TACC's Vista and Horizon, UT, A&M, Rice, UTSA, the public compute nobody fences off |
| **`what-texas-makes`** | fabs, chips, plant floor, space hardware. The state is on both ends of the same supply chain |
| `power-and-compute` | data centers, the grid, ERCOT, interconnection, water for cooling. **ONE beat** |
| `policy-and-money` | the Legislature, the AG, PUCT, procurement, surveillance and policing, defence. **ONE beat**, and the docket already carries it |
| **`community-signal`** | what Texans are actually discussing about this. Salience and angle only, never sole sourcing |

Pick the beats today plausibly has a story in. Six scouts on four live beats is waste. **But at
least half the scouts you do send must be on an application beat**, because left alone this drifts
toward whatever is easiest to source, and what is easiest to source is a filing.

Then, without waiting on them:

```
python3 scripts/site/docket_staleness.py --today <date>
```

**Do not pick items yourself.** The selector ranks by urgency and it exists because prose
selection leaked badly in the sibling product: nine of seventeen items fell through a vague clause
and aged in silence for weeks.

Read all three of its lists.

- **WORK** is what you re-verify this run.
- **DEFERRED should always be empty, and you may not make it non-empty.** There is no budget
  any more. **Do not pass `--budget`.** The owner's call on 2026-08-18 was that re-verification
  IS the product, so every item is due every two days and the worklist is however long that is.
  About 30 items on an ordinary day. If it is 44 today then 44 is the job.
- **ROTTEN** is past twice its limit while still live. **Re-verify these before anything new.**
  The tool exits 2 when any exist.

Note the leash rule it encodes: **every item, whatever its status, gets two days.** An item
awaiting a decision with no published date used to get a shorter leash than the rest and now
simply shares the shortest one. Ranking still decides the ORDER you work in, never who gets
dropped, because nothing is dropped.

**A `decided` item is on the same two days as everything else**, and that is deliberate. A
decision that was appealed, rescinded, superseded or corrected is exactly the claim that goes
stale without announcing itself, because it is the one nobody looks at again.

**`docket_build.py --validate` now ENFORCES this.** It warns past two days and HARD FAILS past
six. A red staleness gate at wake is not a broken build, it is the record telling you what it
needs, and Phase 0 step 7 names it as the one expected red: the fix is this worklist, worked
first, ROTTEN before anything new.

## PHASE 3 — RE-VERIFY

**RUN THE DIFF FIRST. IT DOES MOST OF THIS PHASE AND IT COSTS NOTHING.**

```
python3 scripts/site/reverify.py --today <date> --apply
```

**Read the exit code.** 0 means every due claim is confirmed unchanged and there is nothing here
for you to read. 1 means the report lists the claims that need you, and only those. 2 means the
check could not run, so nothing is known and nothing was stamped.

Until 2026-08-25 this phase opened by telling you to fetch every due item's source yourself, and
that ran in your context. Around 34 pages a day were pulled in whole to establish that nothing
had happened, and the cost grew with the record forever, because the leash is fixed and the
record only gets longer. **The work was never a judgment.** A claim carries a `verbatim_quote`
and the `source_url` it came from, so on almost every day the question is whether that string is
still on that page, and that is a string test rather than a reading.

What the script does, so you know what is already done when you read its report:

- One request per distinct URL rather than one per claim. 314 claims cite 124 urls here, so
  three fifths of a naive pass is the same page fetched again.
- A conditional request carrying the ETag and Last-Modified from the previous run, so a source
  that has not moved answers 304 and sends no body at all.
- `--apply` stamps `last_verified` and writes the dated movement line, **for an item whose every
  claim came back unchanged and for no other**. One unreachable source withholds the stamp for
  the whole item, because `last_verified` is a statement about the item rather than the claim.
  **The one exception is a measured boundary** (since 2026-12-01): a claim behind the crawl
  registry, a robots.txt that names this project, or the item's own live `unreachable` block
  does not withhold the stamp, provided at least one other claim on the item read unchanged.
  The line it writes then says the account is closed to rereading, the sentence you used to
  write by hand. A source that did not answer, a PDF or a moved quote still withholds it.

**It never edits a claim, a quote, a status or a date, and it never decides what a change means.**
That is this phase's remaining job and it is the part worth your attention.

**THEN RE-WORD THE NOTES IT WROTE, WHICH IS THE ONE PIECE OF THIS A MACHINE SHOULD NOT KEEP.**

The script writes each stamped item a movement line from the item's own fields, so a reader who
opens ten items in a row meets the same three sentences ten times. That line is the FLOOR rather
than the finish. It is deterministic on purpose, so a run that dies half way through still leaves
a true record instead of a blank one.

Go back over the entries it marked `"checked": true` for today and write them properly. Same
facts, your own sentence, and one that reads like somebody looked rather than like a template
fired. Say what is still true about THAT decision, in the words that decision deserves.

**You may re-word freely. You may not add a figure.**

```
python3 scripts/site/reverify.py --check-notes
```

Every numeral in a re-worded note has to be one the deterministic line already used or one the
item's own claims quote. That gate exists because `gate_numerals` reads reader copy with
`include_history=False`, deliberately, so a movement note is the one published surface no numeral
check reads. Writing into it by hand is the single place in this project where a model could put
an unchecked number in front of a reader, and this project's whole promise is that no number is
ever produced by a language model. Re-wording is yours. Arithmetic is not.

A note the research path writes when something genuinely MOVED carries no `checked` marker and
keeps the old exemption, because stating what the record used to hold is exactly what history is
for.

**THEN READ WHAT IT HANDED BACK.** For each finding, fetch that source and update the item.

- `missing` means the page answered and the quote is no longer on it. Something moved. Find what
  it says now, correct the claim, and write what changed.
- `unreachable` means the source did not answer. Name what is therefore unconfirmed, never what
  the fetcher did.
  PubMed and League City's own site refuse this run now, and each has a second route in
  knowledge/shared/TEXAS_ENDPOINTS.md (Europe PMC for PubMed, Legistar minutes for League City).
  Use it before letting an item age, because a refusal nobody records fails the staleness gate
  after 6 days and skips the Pages deploy.

For any item still on the worklist after that, fetch **one primary source** and update it.

**THEN ASK WHAT GOES ROTTEN TOMORROW, AND FINISH IT BEFORE PHASE 4.**

```
python3 scripts/site/docket_staleness.py --today <tomorrow>
```

Any item it lists under ROTTEN is a live record whose page will show an old verified date
tomorrow if this run does not land. Read its primary source now and stamp it, or measure its
boundary, before any discovery or deck work. On 2026-12-01 five such items were left for later
in the run, the run died on a usage limit, and the stamps that were made sat on an unmerged
branch. If the run is at any risk of not reaching Phase 18 (a usage limit, a scout failure, an
outage), ship the record alone first under the usage-limit protocol rather than letting it ride
with the deck.

**Rot never blocks a release (owner's call, 2026-12-01).** The release gate names rotten records
as a warning and publishes anyway, because every item page prints its last verified date. A
decided or withdrawn item is due once a month and never rots. An item whose source refuses this
project's reader is never rot either, even when its boundary measurement is past its seven days;
it is listed as RE-MEASURE OVERDUE, and re-measuring it is still the run's job, because only a
fresh measurement lets re-verify stamp the item.

- Set `last_verified` **even when nothing changed.** "Checked and unchanged" is a fact about the
  item, and an unset stamp is indistinguishable from never having looked.
- Correct dates that moved. Update `status` when the world moved.

**CLEAR THE BACKLOG WHILE YOU ARE IN THERE.** Every build prints the outstanding exemptions,
green or not:

```
python3 scripts/site/site_build.py --out out/<date>/tmp/site --today <date>   # read the `backlog:` lines
```

Those lines are the only work in the record that a maintainer session structurally cannot do,
because `ledger/docket.json` belongs to this routine. Two kinds, and both are yours:

- **`no county and not statewide`.** The item is on no county page, lights nothing on the map and
  belongs to no metro. Read the item's own primary source and name the counties it actually
  touches, or set `statewide: true` if that is what the source says. `on_ercot` is a property
  rather than a place and does not count. Never guess a county from a decider's address.
- **`points at <id>, which is not in the record`.** Reader copy promises an item that does not
  exist, usually because fact checking culled it. Either point at an item that does exist, or say
  the thing instead of pointing at it. Do not invent the missing item to satisfy the pointer.

Fix at most what the sources support in one run. Both lists are ratchets and can only shrink, so
a run that clears one entry has moved the record forward permanently. A run that clears none is
fine and a run that lets one grow is a failure, because the third entry is what turns a debt into
a standard.

**Geography is never typed at a grain the record does not hold.** Name counties. The metro is
derived from them by `places.py` and the build fails if a hand-typed `metro` disagrees with what
the counties compute to.
- **WRITE A DATED MOVEMENT LINE EVERY TIME YOU CHECK AN ITEM, INCLUDING WHEN NOTHING CHANGED.**
  This is the item's own record of being watched, it renders on the page as **How this decision
  moved**, and it is the difference between a tracked decision and a stack of quotes. Until
  2026-08-18 this rule said the opposite, to write a note only on a change, and the result was
  that 57 of 61 items carried no movement log at all while their `last_verified` stamps advanced
  every week. The stamp kept the fact and the reader never saw it.

  It is the same argument the stamp rule three bullets up already makes. "Checked and unchanged"
  is a fact about the item. A reader who sees six dated lines saying the window is still open
  knows somebody looked six times. A reader who sees one date does not.

  Three dry sentences at most, oldest first, about the DECISION:
  - changed: what the right answer is now, and what moved.
  - unchanged: say so plainly, and name the thing you confirmed is still true.
  - unreachable: name what is therefore **unconfirmed**, never what the fetcher did. A source
    that would not answer is a fact about the record's certainty, and "returned a 403 this run"
    is machine narration that `gate_narration` refuses and should.

**A correction is not an incident report.** The sibling product once appended 160 words to a
public item explaining which four surfaces had been wrong and what gate now guarded it. Every word
was true and every word was written for a maintainer, on a tracker prospective clients read.
**Correcting the record was right. The engineering account was not.** If a run wants that written
down it belongs in the run record, never in reader copy.

## PHASE 4 — DISCOVER

Poll, in this order, and stop when you have enough for a solid run rather than exhausting every
feed:

**EXCEPT THE COMMENT WINDOWS, WHICH ARE SWEPT IN FULL EVERY RUN (owner, December 2nd, 2026).**
The front page's "Deadlines you can still meet" panel is built only from items whose room is
`open_comment`, and on December 2nd it showed one window for all of Texas because discovery
stopped before it reached them. Sources 1, 3 and 4 below are never skipped for having enough
material. From each, admit every comment window that is still open and fits the docket's scope
(AI, data centers, large loads and the grid, state AI policy, and federal AI notices), with its
close date quoted from the source. Also re-read any held seed row whose `held_reason` names a
missing primary source for a comment window, and promote it once the primary is quoted. On
December 2nd that was Project No. 59999, the PUCT staff's standard large load interconnection
agreement, comments due December 14th, 2026.

1. **PUCT calendar RSS** — `puc.texas.gov/agency/calendar/GetCalendarRss.aspx`. The highest value
   poll: project numbers **and** comment deadlines, before they pass.
2. **PUCT Interchange** by control number for anything the calendar names, plus the numbers
   already tracked. **Send a browser User-Agent**; it 402s otherwise, and it has no robots.txt.
3. **Texas Register** — `texreg.sos.state.tx.us`. The authoritative publication for proposed
   rules and their official comment instructions.
4. **Federal Register API** with `conditions[comment_date][gte]=<today>`. Keyless. **The only
   genuinely time-limited actionable class**, so it earns its poll every run.
5. **CourtListener v4**, Texas federal districts and CA5. Keyless, and its robots.txt
   **explicitly allows our agent**.
6. **Texas Tribune WP REST API** as a **lead finder only, never as the citation.** Full article
   bodies, keyword-filtered. Whatever it surfaces, go get the official record.
7. **The agency AI register** — `python3 scripts/site/agency_ai.py --fresh 2 --today <today>`.
   No fetch. It prints the state agency AI purchases and DIR AI contracts that the `agencyai`
   collector first read in the last two days from DIR's vendor sales reports on data.texas.gov,
   each with its summary, its source row link and its page on this site. **Texas state agencies
   only.** A row is a candidate, never an admitted item, and an empty list is the usual answer
   because DIR publishes monthly. The dataset row is the primary source. Cite it, link the
   row's `/agency-ai/` page, and state no figure the register does not hold. A purchase is worth
   a deck when its size, its agency or its brand is news on its own, and the reported total is
   always "what vendors reported to DIR", never "what the agency paid".
8. **The AI bill tracker** — `python3 scripts/bills/moved.py --fresh 2 --today <today>`. No fetch.
   It prints every AI bill the `bills` collector found filed or moved in the last two days, read
   from the Legislature's own bill history files, each with its caption, status, authors,
   committee, next hearing, what moved in words, its official page on capitol.texas.gov and its
   page on this site. **Texas Legislature only.** A bill is a candidate, never an admitted item,
   and an empty list is the usual answer between sessions. The official bill history is the
   primary source. Cite it, link the bill's `/bills/<slug>/` page, and quote the caption as the
   Legislature wrote it. A bill is worth a deck when what moved is news on its own: a hearing set,
   a committee vote, passage in a chamber, a signature or a veto, or a filing whose subject nobody
   has covered. Filing is not passage and a referral is not a hearing, so say exactly what
   happened. Never state or imply whether a bill will pass. Admit one as a `pending` item whose
   decider is the Texas Legislature, through `seed/docket_seed.json` like anything else.
9. **County coverage (owner, December 1st, 2026)**. Run
   `python3 scripts/site/county_coverage.py --worklist 2 --today <today>`. No fetch. It prints two
   counties no admitted item names yet, metro counties first, rotated by date so a county with
   nothing on the record is not searched every day. The owner's goal is a record that covers every
   populated Texas county, because a county with no item has no page and a reader there finds
   nothing. **Spend at most three searches per county.** Look at the commissioners court and city
   council agendas and minutes, the appraisal district or comptroller abatement records, and local
   news as a lead. Look for a dated decision on a data center, a large load or power deal, an AI
   camera or plate reader contract, a school board AI policy, or a hospital or college AI program.
   A county on this list is a place to LOOK, never a reason to admit. The item meets the same bar
   as any other, with a primary source and a verbatim quote, and nothing is admitted to fill the
   map. An empty search is the expected answer for some rural counties. Admit what you find
   through `seed/docket_seed.json` like anything else. When an item lights a new county, the site
   builds its page and the map count rises on the next rebuild with no other step.

   **Then write the plain-English summaries.** `python3 scripts/bills/summaries.py --due` lists
   every AI bill whose stored text has no summary, or whose text changed since its summary was
   written. Write up to 15 a day, oldest bill number first, into `ledger/bills/summaries.json`
   under `bills.<slug>`. Read the bill's own text in the `text_file` it names. `[[-...-]]` is
   language the bill strikes from current law and `{{+...+}}` is language it adds, so describe
   the change, never the struck words as if they were law. Each summary is 25 to 140 words and
   says what the bill would do, who it would apply to and what it would require or forbid, in
   plain words a reader with no legal training follows. It never says whether the bill will pass,
   who backs it, or whether it is good. No em dashes, semicolons or colons. Copy `version` and
   `sha256` from the due entry, set `from_text_dated` to the text record's `listed_on` and
   `written_at` to today. Run `python3 scripts/bills/summaries.py --check` and fix every problem
   it names before you commit. An empty due list is the usual answer once the back catalogue is
   written.

New items are written into `seed/docket_seed.json`, **not** straight into the ledger.

**Read what the scouts have returned by now and fold it in.** Each hand-back lists its findings'
headlines, and the findings themselves are in `out/<date>/scouts/<beat>.json` (11b). Open the findings
you will use, not every file whole. A scout finding that names a real
decision is a docket candidate, and this is the phase that turns it into one. Send it through the
same primary-source bar as anything else. Journalism found it; the filing is what the record
cites.

## PHASE 5 — ADMIT

A research batch does not arrive in the record's shape, and the four differences are always the
same four. `source_type` comes back as `secondary_reported` where the record says `journalism`,
claims arrive without ids, `last_verified` is nobody's job until it is missing, and `metro` gets
typed as "Austin" where the record stores what the gazetteer computes. Doing that by hand across
forty items gets it right thirty nine times.

```
python3 scripts/site/docket_ingest.py --batch out/research/*.json --today <today>
python3 scripts/site/docket_build.py --promote seed/docket_seed.json --today <today>
```

**THE SECOND COMMAND IS THE ADMISSION AND THE WRITE.** It reads `ledger/docket.json`, treats any
seed row whose id is already there as a historical copy, gates every seed-only candidate, and
appends only the new rows that clear the bar. It then gates the ENTIRE combined record and exposes
the replacement in one atomic filesystem operation. The seed is never changed by promotion.

Do not manually copy or append JSON after it. A seed copy can never overwrite a published item,
even when the two differ. A candidate that fails stays in the seed and never enters the ledger. A
rerun with nothing new leaves the ledger byte-identical. A combined-record or filesystem failure
leaves both the ledger and the seed at their previous bytes. **The record is append-only in
substance and never deletes an item.**

`docket_ingest` normalises and **reports every repair it made**, including the one with teeth: an
`open_comment` room carrying no close date is a window the batch could not confirm, and it is
demoted rather than published, because a door a reader cannot date is not a door. It never
fact checks and it never writes prose. A claim that arrives without a verbatim quote is dropped
and named, never repaired.

The admission bar is stricter than the gates: every gate passes, confidence is high, and **at
least one claim cites a primary source.** Held items stay in the seed with their reason and are
promoted automatically by a later run that finds the primary source. **Nothing is lost by being
held, and nothing is helped by lowering the bar.**

**AN ITEM IS ADMITTED SOMEWHERE OR IT IS NOT ADMITTED.** A new item must name its counties or
be statewide, and the gate refuses it otherwise. There is no backlog to join: the three items on
that list predate the rule and are exempt by name, and nothing is ever added to it. An item with
no place appears on no county page, no metro page and no point on the map, and a reader looking
for what is happening near them will not find it however good the item is.

If the source genuinely does not say where, the item is **held in the seed** with that as its
reason, exactly like a missing primary source. A statewide flag used to mean "I could not tell"
is worse than holding it, because it publishes a claim about scope that nobody checked.

**A NEW BEAT IS A TWO FILE CHANGE AND HALF OF IT KILLS THE BUILD.** The topic vocabulary lives
in `docket_build.TOPICS`, which decides what the record may admit, and in
`site_build.TOPIC_BLURBS`, which is the one line `/topic/` and the front page publish about that
beat. It is also the beat page's meta description, so it is the sentence a search result shows.

Add a slug to the first and not the second and `site_build` **refuses to build**, by design,
because a hub card with a heading and nothing under it reads as a beat nobody has filed against
rather than as a fault. Discovering that at Phase 16 costs you a finished deck. So if this run
admits a beat the record has never carried, add both in the same commit, and run
`python3 scripts/site/site_build.py --self-test` before you go on. It names the missing side.

Nothing else about the beat needs doing. `/topic/`, the beat's own page, the chip rows, the
front page card and the structured data are all rebuilt from the ledger by Phase 16.

## PHASE 6 — CLAIMS

Spawn 1 `carousel-fact-checker` over everything the scouts returned. Give it the paths of the scouts'
files, never their text. It re-fetches, verifies every quote character for character, checks every
number against the source, and drops what it cannot prove.

The fact-checker writes `out/<date>/claims.json` itself (11b). **Everything downstream draws from this
file only.**

Then run the gate, and do not proceed until it is clean:

```
python3 scripts/carousel/claims_check.py --date <date>
```

**This is not a formality.** The fact-checker is an agent handed a schema, and nothing about that
arrangement guarantees it returns the same shape twice. In the sibling product it drifted across
eighteen runs: the container was renamed four times, the same field appeared as `claim`, `text`
and `statement`, the source appeared under three different keys and once inside a nested
`evidence` object. Nothing downstream complained, the site published anyway, and **the
verification record rendered empty on 14 of 18 decks.** The promise that every fact traces to a
fetched source was silently unmet on the page that exists to demonstrate it.

The gate names the field it expected and the field it found, so a fix is one rename. If it fails,
fix the claims file, not the gate.

If nothing survives, that is one of the legitimate causes of a deckless run, and it is rare. Check
that you actually looked before you conclude it. **The record still ships**: you are on rung (d),
not rung (f).

