Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

## The record is not published as a file (AUTHORITATIVE, 2026-08-23)

**`docket.json` is never written into `docs/`, and nothing links to it.** The docket is the
most expensive thing this project makes. Publishing it as one CC BY download handed the whole
of it to anyone who wanted to reproduce the site from a single fetch.

What that does and does not mean:

- The record is still READ, item by item, at `/record/` and `/item/<id>/`, with every claim
  and every source. Nothing about what a reader can see changed.
- The `/data/` page is gone and so is its footer entry. The `Dataset` JSON-LD node advertises
  no `DataDownload`, because a structured-data promise that 404s is worse than no promise.
- **The instrument series stay open.** `gridwatch.json`, `waterwatch.json` and `weather.json`
  are still published. They derive from ERCOT, USGS and NOAA, anyone can rebuild them from the
  same public sources, and they are what backs the promise below that a figure here can be
  recomputed rather than taken on trust. The Grid Watch rule that calls it open data is intact.
- `schema_contract.py` still runs, against `ledger/docket.json` rather than the built file. Its
  subject was never the strangers parsing a download. It is the ten modules here that read the
  record and would each break differently on a silent reshape.

**Three surfaces still carry the whole record and are deliberate.** `llms-full.txt` and the
per-item `index.md` twins exist so a model can read the record without parsing HTML, which is
the AI-discoverability work this site was built for. `ask-pack.json` is the record as prose and
the ask worker fetches it from a public URL, so the box cannot answer without it. Removing the
download closed the bulk-import front door. It did not make the record unreadable, and saying
otherwise would be the kind of claim this project does not get to make.

## Numbers are computed, never generated (THE LAW, and we publish it)

**Every numeral this project publishes is produced by code, from data, and can be recomputed
from the same inputs. No number is ever typed by a person or produced by a language model.**

This is not an internal preference. It is a **public commitment stated on the site**, because it
is the reason a reader should believe a number here over a number somewhere else. A model that
writes "about 8.9 gigawatts" is guessing at a formatting problem it does not know it has. A
model that has been told the answer is 8,927 and writes 8,297 has made an error nothing
downstream will catch.

What follows from it:

- The model's job is to **decide what to measure, write the code that measures it, and write
  the prose around it.** It is never the calculator.
- Arithmetic, unit conversion, percentages, ratios, deltas, rankings, date math and rounding all
  happen in Python. Not in a prompt, not in a caption, not in a slide string.
- **`numeral_lint` is a hard build gate.** Every numeral appearing in published copy must be
  present in the set of values the build actually computed. A numeral that cannot be traced to
  a computation fails the build. Prose that needs a number asks the computation for it.
- The same rule governs the carousel and the video: a figure on a slide or in a script traces to
  a claim, and a claim traces to a fetched source and a computed value.
- Where a number is genuinely an estimate, the code computes the estimate and labels it
  `modeled`. Where it is measured, it is labeled `measured`. Where it is neither, it is not
  published.
- Rounding is a computation with a stated rule, not a stylistic choice made at writing time.

The corollary a reader deserves: when we cannot compute something, we say so and publish the
size of the gap instead of an estimate dressed as a measurement.

## Texas Grid Watch (hard rules)

A daily numeric record of the ERCOT grid's position, published as open data beside the
docket. The docket tracks discrete decisions on a scale of months; the Grid Watch tracks the
physical system on a scale of days. They are siblings, not parent and child. These do not bend:

- It NEVER publishes a reliability verdict. Not a shortfall prediction, not an all clear, not
  a blackout call. A unit trip or a transmission constraint can produce an emergency on a day
  the numbers looked comfortable, and per-site large-load metering is confidential, so a
  published verdict would be a credibility loss the data cannot carry. It publishes measured
  load, modeled load, the derived residual, and the size of what is not public.
- The gauge is a **bar and never a dial**, and the fill carries no severity ramp. A dial
  implies a red zone and a red zone is a verdict this page does not get to publish. One hue at
  one intensity at every value. The length is the whole message.
- Grid watch records NEVER go into `ledger/docket.json`. That schema is decision-centric and a
  time series does not fit it.
- It NEVER reuses the docket's alert ledger or its Buttondown tag. That list carries its own
  narrow written promise.
- A failed fetch writes an explicit unverified record and carries NO number forward from
  yesterday.
- Model coefficients live in `config/gridwatch/` as DATA, so a refit is a data change with its
  own commit and never a code change.
- No numeral on the published page may be typed by a human or a model. Every one traces to
  computed data, enforced by `numeral_lint`.
- Accuracy claims are CHECKED, not asserted, against EIA-930 `ERCO`. Nothing on that page
  trains or learns on its own, and saying otherwise is a hard fail.
- The collector runs on its own cron workflow, NOT as a routine phase. This is deliberate: the
  delivery policy says a failed run does not merge, which is right for editorial output and
  wrong for a time series. A carousel run failing its gates on a Tuesday must not cost
  Tuesday's reading. A missed day is the one irreversible failure this project has.
- The daily routine LOOKS at the page every run and may fix PRESENTATION only, in
  `scripts/site/gridwatch_page.py` and `scripts/site/waterwatch_page.py`, which are named one by
  one in `ownership.yaml` rather than covered by a glob. The collectors, the model config and the
  ledgers are off limits to it. That check never blocks a run and a bad run never stops the check.

## The public URL (AUTHORITATIVE)

**The site is `texasaidocket.com`. That is the only URL this project publishes, on any surface.**

Never `talonsturgill.github.io/TexasAIDocket`. That is the GitHub Pages host that served the site
before the domain was pointed at it, and it carries the owner's personal name. It is not a brand
URL and it must never appear on a slide, in an email, in a caption, in a User-Agent or on a page.

`docs/CNAME` has said `texasaidocket.com` since the move on 2026-08-15 and `site_build.SITE_URL`
was changed with it, so the SITE has been right the whole time. What was wrong was every surface
that kept its own copy of the string instead of reading the one in `config/brand.yaml`:

- `config/brand.yaml` `visual.constellation.site`, which is the source of truth for the footer
- `frame.py`, which hardcoded it and printed it on the bottom of all eight slides of three
  published decks
- `gmail_draft.SITE`, so every run's email linked it
- four `scripts/gridwatch/*_collect.py` User-Agent strings, which announced it to every server
  this project fetches from

This is the same defect as the missing hashtags and the missing progress counter, for the third
time: a rule stated in config, a surface that keeps its own copy, and nothing in between checking
they agree. `coherence_check.py` now asserts the rendered site line equals the brand.yaml value on
every frame, so a fourth one fails the build instead of shipping.
