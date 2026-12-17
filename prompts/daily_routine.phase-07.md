## PHASE 7 — INSTRUMENT ONCE OVER (daily eyes on the live pages)

```bash
python3 scripts/gridwatch/gridwatch_pagecheck.py
python3 scripts/gridwatch/waterwatch_pagecheck.py
python3 scripts/site/waterwatch_page.py --self-test
python3 scripts/site/site_build.py --out out/<date>/tmp/site --today <date>

# THE DISCOVERABILITY SURFACES. Run by exit code, never by reading the last line.
python3 scripts/site/media_check.py           # every image the site points at exists
python3 scripts/site/schema_check.py          # the structured data, as published copy
python3 scripts/site/og.py --self-test        # the social cards and the text on them
python3 scripts/site/favicon.py --self-test   # the tab icon
python3 scripts/site/truetype.py --self-test  # the glyph reader the cards depend on
python3 scripts/site/indexnow.py --self-test  # the key file that verifies ownership
python3 scripts/site/seo_check.py             # the record is findable, on the built site
```

Exit 0 is clean. Exit 2 is a page READING WRONG. Exit 3 is an instrument that has STOPPED. Exit 1
means the checker itself broke.

**None of them blocks the run**, and that has not changed. A run cannot fix a collector, so
stopping the run over one costs the deck as well and fixes nothing. What changed on 2026-08-21 is
that the checkers can now tell the two apart, and CI fails on a 3. CI runs on every push to
`main`, which includes the collector's own twice daily push, so the alarm does not depend on a
routine reading this paragraph.

On a **2** you may fix presentation, and only in `scripts/site/gridwatch_page.py` and
`scripts/site/waterwatch_page.py`.

On a **3** you may fix nothing. The collector, the ledgers and the model config belong to cron
and no run owns them. Put the finding at the TOP of the run record and name it in the email, in
its own words rather than folded into a list of gate results. A stopped instrument is the one
thing on this page a human has to see.

**Both instruments have a page check now.** The water one was missing until 2026-08-16 and its
absence was written up as a proposal, because the two are the same shape of thing. A cron writes
a file and a builder renders it, and neither of them would notice the page going wrong. They are
separate files rather than one parameterised checker because the promises differ.

**THE WATER PAGE EXPLAINS ITSELF LESS EVERY TIME THE OWNER LOOKS AT IT**, and that is the
instruction rather than a drift. Four blocks have come off across two days, each on an explicit
call, each taking its gate with it.

- 2026-08-20, the coverage and exclusion notes. A metro with no line is a gap in the source's
  tagging rather than a dry city, and out of state reservoirs are excluded rather than counted
  as empty.
- 2026-08-21, the lede's statewide arithmetic and the paragraph on why water sits beside the
  grid. The readout strip prints the totals and the drawings are the spread.
- 2026-08-21, the provenance note. Percent full is computed from storage over capacity and never
  read from the feed's own field. A date stands there now.
- 2026-08-21, the metro table's sixty two word caption. The column headings do that work.

**Do not restore any of it.** The standing direction for this page is that a drawing beats a
sentence about the drawing, and a run that finds a chart unexplained is looking at the intent.
Every fact is still computed and still in `waterwatch.json`.

That direction is CHECKED rather than trusted, because "do not put this back" is exactly the kind
of sentence a run can read and still get wrong. `routine_claims.py` fails the suite if any of it
comes back, and fails it the other way if the promise above stops being kept.
<!-- offpage water/ "San Antonio has no line" -->
<!-- offpage water/ "Elephant Butte" -->
<!-- offpage water/ "storage over capacity" -->
<!-- offpage water/ "One color at every value" -->
<!-- offpage water/ "A data center needs electricity" -->

**THE SCANNER'S DAILY CEILING.** The scan form fires its routine on submit, so the only thing
between a public form and a bill is `DAILY_CAP` in the live `texas-scan` Cloudflare Worker. A
requester who hits it is told the day is full. **NOBODY TELLS YOU**, which is why this step
exists: a ceiling nobody is notified about is a ceiling you find out about from the people who
gave up.

The scanner left Supabase on 2026-08-20. **Never query the removed Supabase project or its old
`scanner.config` table.** The records now live in the private `texas-scan` D1 database and the
cap is a Worker environment variable, not a database row. If this run already has Cloudflare
D1 access, compute midnight today in `America/Chicago` as a Unix epoch, substitute that integer
for `<texas_day_start_epoch>`, and run against the REMOTE database:

```sql
select (select count(*) from scans
        where created_at >= <texas_day_start_epoch>) as today,
       (select count(*) from scans
        where created_at >= unixepoch() - 86400 and status = 'failed') as failed_24h;

select created_at, domain, error from scans
where created_at >= unixepoch() - 86400 and status = 'failed'
order by created_at desc;
```

Read `DAILY_CAP` from the LIVE Worker's settings. The committed Scanner default is context, not
proof of the deployed value. Do not create credentials or change Worker settings to complete
this check. If private D1 access or the live cap is unavailable, record exactly which value is
unknown and carry on; do not report the ceiling healthy from a repository default.

Three outcomes and only the middle one costs you anything.

- `today` under `cap`, no failures. Say nothing. A quiet day is not news.
- `today` at or over `cap`, OR any `failed_24h`. **Draft** the maintainer a note naming the
  count, the cap and the failure reasons verbatim from the `error` column. A `trigger 401` means
  the key is rejected and every scan since then was lost, which is the one thing here worth
  waking somebody for.
- The query itself fails. Say so in the run record and carry on. This never blocks the run,
  same as everything else in this phase.

**DRAFT, NEVER SEND.** That rule has no exception here either, and the connector's reply tool is
right there.

**THE DISCOVERABILITY SURFACES ARE UPDATED BY THE BUILD, AND THAT IS THE POINT.**

`llms.txt`, `llms-full.txt`, the three feeds, the sitemap, every JSON-LD block, every social
card and the four hubs at `/questions/`, `/sources/`, `/topic/` and `/place/` are **pure
functions of the ledger**.
They are rebuilt from scratch every run by Phase 16 and `site_fresh_check` proves the committed
site is byte identical to a fresh build. So a decision admitted in Phase 5 is in the corpus, in
the feeds, in the structured data and on its own card by the time this run merges, with no step
here to remember.

**THE FRONT PAGE COUNTER ROW IS THE SAME KIND OF THING, and it has one figure worth naming.**

The row under the masthead is a PRIORITY LIST, not a fixed set. Six candidates are offered and
the first five with something in them are printed, so a count at zero is left out rather than
advertised as `00`, and it comes back on its own the day the thing it counts exists. Every one
of them is computed by `site_build.home` from the ledger this run just wrote, so the row is
current the moment Phase 16 finishes and there is no step here either.

`Sources cited` was added to that row on 2026-08-21 and it is the one to protect. It had been
sixth of six behind a cap of four, which meant it never rendered at all, and it survived being
invisible only because the sentence under `What this is` carried the same figure. That section
came off the same day. A row that counts decisions, articles and videos and never says how many
QUOTED SOURCES stand behind them has dropped the only number on the page that supports the
project's actual claim. Sixty four decisions is a size. Sixty four decisions behind two hundred
and eighty three quoted sources is an argument, and it is the argument this whole record is for.
<!-- onpage index.html "Sources cited" -->

**`WHAT THIS IS` IS GONE FROM THE FRONT PAGE**, on the owner's instruction, 2026-08-21. It was
two paragraphs under that heading explaining what the record is and how an entry is admitted. A
returning reader does not need to be told what the site is every visit, and the front page is
the most expensive space on it. Do not restore it. If a run reads this section and reaches for
that copy, it is reading a description that was true and is not.

Checked rather than trusted, for the same reason the water page's removed promises are. This
run may edit `site_build.py`, so the section it deleted is exactly the kind of thing a later run
puts back while every other gate stays green, since restored copy is true, computed and in
house style. The marker fails the suite if it comes back.
<!-- offpage index.html "What this is" -->

**What that guarantee does NOT cover, and what this phase is for.** A gate answers the question
it was given. None of the five above can tell you the product is any good. So look, and then
**sign off in the run record by name**, one line each, under a heading spelled exactly
`## Discoverability signoff` so a later run can grep the series. A surface nobody looked at gets
written down as NOT LOOKED AT, never as fine. Six lines, one per bullet below, each naming what
was opened and what it showed.

- **One decision's card, opened as an image.** Pick the run's newest item and open
  `docs/og/<id>.png`. Does the headline wrap somewhere a reader would break it, and does it end
  in a whole word rather than a stump? The wrapper cuts on width, so a title that is one long
  proper noun is where it will look wrong first.
- **`/questions/`, read as a reader.** Are these questions somebody would actually type? The
  answers are computed from a fixed set of shapes, so a new `public_access` room or a status
  the record has not carried before is where a shape stops making sense.
- **The `Open right now` section of `llms.txt`.** It lists what still has a dated way in. Cross
  it against the open windows Phase 3 re-verified. If a window closed today and it is still
  listed, the build ran before the record moved and the merge order is wrong.
- **`/sources/`, which is now a page family and the record's own report card.** Three things,
  and the first is the one that matters.
  **Read the share at the top.** It says how many of the record's claims rest on a primary
  document rather than on a report about one. That is the only published figure that tests the
  promise the whole record makes, and a run that admitted items on journalism alone moves it
  down. **A falling share is not a defect to fix on this page, it is a finding about the
  record**, and the honest response is a line in the run record naming the share and what moved
  it, never a change to the page. It is computed from `source_type` on every claim, so the only
  way to move it is to go and find the filing.
  **Open the top publisher's own page**, at `/sources/<host>/`. The hub ranks by how much of the
  record rests on each one, so the first entry is what this record leans on hardest. Does its
  document list read as documents, and does its list of decisions match the entries you would
  expect? A publisher at the top of that list that nobody would call a primary source is worth a
  sentence in the run record.
  **Then the old check, which still holds.** Quoted material is exempt from the punctuation and
  numeral rules by design. Confirm the exemption is still doing that and not hiding one of our
  own sentences.
  **The pages are generated and this phase may not edit them.** A publisher page is a pure
  function of the claims in `ledger/docket.json`, and the way to change what it says is to
  change what the record cites. An item admitted in Phase 5 with a new host gets its own page,
  its sitemap entry and its line in `llms.txt` on this run's build, with nothing to remember.
- **`/topic/`, counting one card against its own page.** Open the hub, pick the beat this run
  touched, and check the count on the card equals the number of decisions listed on the beat's
  page. Then read the `still open to comment` figure. It is a claim about TODAY rather than
  about the record, and `GATE_LESSONS.md` entry 44 ("A field's name is not a claim about today") is what happens when those two are confused.
  The per beat figures must sum to the number the front page's own counter prints.
- **`/place/`, for the place this run landed something in.** Is that county or metro on the hub,
  and does its count match the page behind it? A place that took an item today and is not on the
  hub means the build ran before the record moved, which is the merge order fault the `llms.txt`
  bullet above catches from the other direction.

**`/topic/` AND `/place/` NEED NOTHING FROM THIS RUN EITHER, WITH ONE EXCEPTION.** They index
the two page families that had no page above them until 2026-08-18, and both are rebuilt from
the ledger like everything else here. An item admitted today appears on its beat hub, on its
county and metro pages, and in the `ItemList` each of those hubs publishes, with no step to
remember. The exception is Phase 5's: a beat the record has never carried needs its line in
`TOPIC_BLURBS` or the build refuses, and that is deliberate.

**IF A SURFACE DID NOT UPDATE**, say which and why in the run record. The three real causes, in
the order they actually happen: the build did not run, the ledger did not change so there was
nothing to regenerate, or a gate went red and Phase 18 did not merge. Only the third is a
failure of this run.

**INDEXNOW SUBMITS ITSELF.** `pages.yml` pushes the day's changed urls after a successful
deploy, filtered on the sitemap's own `lastmod`. Nothing to do here. If the key file ever stops
being served the self-test above goes red, and every submission after that would have failed
verification silently.

**THEN LOOK AT THE PAGES.** A checker sees what it reads and the product is what a reader
receives, which is the whole of `knowledge/shared/GATE_LESSONS.md`. Three things a green suite
has been wrong about here and cannot answer for you:

- **The water map's pins against the day's reservoir count.** The map draws one circle per
  reservoir it holds a gauge position for and SKIPS a lake it has none for, silently, because a
  missing pin must never cost the page its figures. The collector rebuilds those positions from
  its own archive every run, so the usual case is that they agree. Count the pins against the
  reservoir count in the readout. A drawing that is one lake short still looks like a map.
- **A place page for a metro where the record just landed something.** Does the count in the
  headline match the items listed under it, and are the untouched counties still named?
- **The `backlog:` lines the build prints.** They are the same lines Phase 3 works from. If one
  has grown rather than shrunk, that is a failure of this run and not a note for the next one.

That water page check now EXISTS and Phase 7 runs it. This paragraph used to say it did not,
which was true when it was written and stopped being true on 2026-08-16. A routine that reads
its own instructions as current is only as good as the day somebody last corrected them.

