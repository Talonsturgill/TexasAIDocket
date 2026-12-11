Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

## Layout

- `prompts/` — `daily_routine.md` is the single source of truth for the one daily routine, which
  maintains the record and then ships the deck. `ROUTINE_PROMPT.txt` is the thin pointer pasted
  into the routines UI, which says only "read that file from main and execute it", deliberately,
  so the real instructions stay versioned and reviewable rather than living in a settings box
  nobody diffs.
- `knowledge/` — `shared/` (Texas research, design doctrine, vernacular, sources registry),
  `carousel/` (`TECHNIQUE_LIBRARY.md`, what the engine can execute and how each technique fails;
  `CAPTION_CRAFT.md`, the caption room's menus and the anti-template law; `SLIDE_DOSSIER_SPEC.md`,
  the planning format `dossier_check` enforces; `DESIGN_DOCTRINE.md`; `FIELD_NOTES.md`). Video
  craft doctrine lives in `TexasAIDispatch`.
  **`shared/GATE_LESSONS.md` is required reading before you add a gate, trust one, or conclude
  that a green suite means a correct product.** It is the record of faults that shipped with
  every check passing, and each entry names what to check instead. A green suite has been wrong
  about the colour of the page, the promise on the front page, the state of a badge, whether the
  site published at all, whether a rule in this repo's own ownership map was even in force,
  whether a gate was connected to anything, and prose that had not rendered yet.
- `config/` — `brand.yaml` (shared Texas voice and tokens), then per-surface subdirectories.
- `ledger/` — committed state. `docket.json` is the public record. `carousel/` holds the variety
  ledgers (`topics`, `artwork`, `captions`), the automation-change trail (`upgrades`) and
  `instincts.json`, the craft memory. **An instinct records the DATES it was confirmed and
  contradicted and carries no confidence number**, because confidence is derived by
  `scripts/carousel/instincts.py` and a machine allowed to grade its own lesson grades it high.
- `scripts/` — namespaced by owning actor: `site/`, `carousel/`, `gridwatch/`, `shared/`. The
  carousel gates each carry the defect they exist for in their own docstring, and each has a
  `--self-test` that replays it. Run them by EXIT CODE, never by reading the last line: a report
  that prints advice on failure and one clean line on success looks reassuring either way under
  `tail -1`, and that has shipped a red gate here before.
  **THE LOCAL SUITE IS A PRE-MERGE TOOL. NEVER RUN IT AFTER THE MERGE HAS LANDED.** Owner's
  instruction, 2026-09-03, on being shown a run that merged a pull request and then went on
  waiting for a local suite it had started earlier: *"its okay if it runs stuff locally, but it
  shouldnt be doing it AFTER a merge thats stupid and makes zero sense."*

  It is right and it is worth saying why, because the mistake did not feel like one from inside.
  **A check is worth its time only while its answer can still change what lands.** Before the
  merge, a red step here means do not merge, which is a decision. After the merge the code is on
  `main`, the question is settled, and the same forty minutes buy an answer nothing can act on.
  If `main` is red, CI on `main` already says so, in four minutes, with the failing job's log in
  hand.

  So the shape is: run what you are going to run, THEN push, THEN merge on CI green, THEN stop.
  A local run still in flight when the merge lands is finished work, and the correct thing to do
  with it is kill it. **Waiting on it is not diligence, it is a run that has not noticed the
  question is closed.**

  Same rule, said once for the surface it is easiest to miss: after a merge, do not re-run a
  gate, re-derive a figure, or re-read a page to confirm what the merge already carried. Read
  CI once, and only if it is red is there anything to do.

  **Which local run to make, before the push.** The gates you touched and the checks that read
  what you changed, always, because each is seconds. `python3 scripts/shared/guards_local.py`
  when you want the whole of `guards.yml`, most usefully to reproduce a step CI has already gone
  red on, where `--only <step>` narrows it to the one thing that failed. `--fast` defers the node
  suites while you iterate. Running every `--self-test` instead is the wrong half and has already
  put a red build on the board, because a self-test proves the checker can go red and only the
  checker proves the product is clean.

  None of this moves the merge rule. **CI green on the head SHA is still what says the work may
  LAND**, and the carousel no. 7 paragraphs above stand unchanged.

  **NEVER READ THAT RUNNER'S LOG TO DECIDE WHETHER IT PASSED. Ask `guards_local.py --verdict`.**
  On 2026-08-27 a run piped the suite to a file, read the file, saw a wall of `ok` with no
  `FAIL`, and recorded a pass. It had read line 84 of an eventual 269. The first `FAIL` was at
  line 100 and ten of 120 steps had failed. Two CI jobs went red on a branch the run believed
  was clean, and everything after it, two extra pull requests and a wrong diagnosis of the CI
  trigger, descends from that one read.

  **Reading more carefully would not have helped, and that is the whole point.** At line 84 the
  output of a run that will fail at step 100 is byte for byte identical to the output of a run
  that will pass. The signal is never in the content. It is in whether the writer has stopped
  writing, which a reader looking at content cannot see. Grepping for `FAIL` rather than reading
  `tail -1` is the discipline this file already demanded, and it is about WHICH LINES you read,
  so it protected nothing here.

  So the verdict does not live in the log. `--verdict` reads `out/gates/verdict.json`, which is
  deleted when a run starts, written once at the end by an atomic rename, and stamped with the
  commit, the working tree digest and the invocation. It exits 0 only for a complete, current,
  full-coverage, all-passed run. A suite in flight, a suite that died, a verdict from another
  branch, a verdict from before your last edit and a `--fast` verdict all exit non-zero and say
  which one they are. There is no state a half-finished run can leave that reads as green.
  Its `--self-test` walks all of them and CI runs it. GATE_LESSONS 69.

  **A durable host for the same full runner.** When an ephemeral Claude worker or its native
  command deadline prevents completion, use `.github/workflows/full-local-verdict.yml` with
  the exact committed `candidate_sha`. It executes the unchanged full runner and its real
  `--verdict` in one finite GitHub Actions job. Keep the six ordinary exact-head CI jobs too.
  This route does not derive a verdict from those jobs or waive any runner step. Reuse an
  existing matching execution instead of dispatching a duplicate. Before accepting its artifact,
  verify the successful GitHub run, approved workflow revision, candidate and checkout SHA,
  both recorded exit codes, and all artifact hashes. The original atomic verdict must bind
  that unchanged candidate and full invocation. Retain incomplete and failed evidence as such.
  Import the byte-identical verdict only into the same clean candidate's ignored `out/gates/`
  and run `guards_local.py --verdict` there too. Name GitHub Actions as the execution host;
  never claim the interrupted Claude process finished. This remains a pre-merge check.
  `python3 scripts/shared/guards_remote.py --repo <unchanged-candidate>` implements this
  handoff. Exit 3 names the pending execution and grants no pass. Wait on that same GitHub
  run, then call the helper again. A failed execution stays failed; after repairing its actual
  cause, `--retry-run <exact-failed-id>` admits one new dispatch without replaying an intent.
- `assets/` — committed fonts, art libraries, Texas geodata, places gazetteer.
- The front page's one live line is the **weather chip**, in `scripts/site/frontchip.py` with
  its collector in `scripts/gridwatch/weather_collect.py`.
  `knowledge/shared/TEXAS_TELEMETRY.md` section 0 is the decision record.
  **It ROTATES.** Four candidates run (hundred degree days, freezing nights, nights over 80,
  inches of rain) and it leads with whichever is furthest from its own normal for that date,
  measured in units of that metric's own year to year spread so unlike things can be ranked.
  **The comparison that chooses is never published** — the page prints only what was measured
  and what is normal, because a standard score is good enough to rank four candidates and not
  a number this project would put its name on. A candidate is in season when its own normal
  sits between 10 and 98 percent of a full cycle, so no calendar table decides anything and a
  new candidate needs no window written for it. Its self-test walks all 366 days and asserts
  the chip is never left with nothing to say.
  Two rules inherited from the research: there is no canonical statewide station, so it is
  **city scoped and names the city**, and the station is picked on a stated rule rather than
  for producing the most striking number.
  Its ledger, `ledger/gridwatch/weather.jsonl`, is the one series here that is **not**
  append-only, because NCEI is a permanent archive and every line is re-derivable. That
  carve-out is stated in `ownership.yaml` and nowhere else.
- `docs/` — the published site (GitHub Pages). GENERATED. Never hand-edit.
- `out/` — per-run scratch (gitignored). `runs/` — shipped artifacts, merged to main each run.

## House rules that never bend

Dates take the ordinal, month first. "August 11th", never "11 August" and never a bare
"August 11". ISO stays correct for a citation stamp or a ledger field.
**A DATE IN THE POST'S OWN YEAR CARRIES NO YEAR**, owner's instruction 2026-09-11, and this one is
about the LinkedIn copy rather than the site. Write "the item is dated September 4th" in a post
that goes out in 2026, never "September 4th, 2026". The year is not wrong, it is REDUNDANT: a
reader works it out from the fact that they are reading it this week, and the first two lines of a
post are the only real estate that surface has. The year STAYS on every other date, which is what
makes this a rule about redundancy rather than a rule against years. **The site is the exception
and it is deliberate.** A record page is a permanent archive somebody reaches years later out of a
search result, where a bare "September 5th" is ambiguous exactly when it matters most, so the
check lives in `caption_check.post_shape_problems` and never in `check()`, which also judges the
website. `sources_block.py` takes the year from the run directory's own name rather than from the
clock, so rebuilding an old run's first comment renders what that run published.
No em dashes or en dashes anywhere. Ranges read "X to Y".
No emojis. Straight quotes only.
**No colons and no semicolons in published copy.** Write two sentences. A semicolon is a full
stop that lost its nerve, and a colon in prose is a label bolted onto a sentence that could have
opened with the thing itself. A clock time and a ratio are numbers, not punctuation, and a
verbatim quote is never touched.
**Commas, two rules.** CONSTRUCTION, at any length: no comma after a coordinating conjunction or
a relative pronoun, and no hedge fenced off by a pair of commas. Write "A data center needs
electricity. Most cooling designs need water too", never "A data center needs electricity and,
in most cooling designs, water". DENSITY, over running prose: under the ceiling MEASURED ON THAT
SURFACE. The site's is 3.97 per 100 words, ten percent below its own measured 4.41. Three things
that number has to get right, and each was wrong once: it is measured on RUNNING PROSE, which is
what the gate reads, not whole-page text; it counts only the commas a WRITER CHOSE, since a date
comma and a thousands separator can't be split at; and it is measured on the corpus BEFORE any
comma rule touched it, because ten percent below an already-cut corpus is a ratchet that reaches
zero. Captions have no ceiling because no caption has shipped, and borrowing the site's would be
exactly the typed-in number the compute-not-generate law forbids. The cure is splitting the
sentence at the comma, never deleting the comma and leaving a run-on.
Never "cannot", always "can't".
**Never "gap", "matters" or "pattern"**, with "gaps" and "patterns" (owner, 2026-09-27: *"on both
automations ban the words"*). The list is `brand.banned_words` in `config/brand.yaml`, human lane,
and `scripts/carousel/word_ban.py` reads it. From the first run after September 27th it fails
every surface a run publishes, the words a slide's render printed and each claim's own sentence
included, and the record's prose. That file lists the surfaces. A quotation, a URL and a
source's own title keep their words, and nothing published before the rule is failed or
rewritten.
Never open a sentence with "And" or "But".
No first person in published copy.
Every fact carries a claim-id and traces to a fetched source.
No topic repeats within 30 days. No two decks visually alike (ledger-enforced).
Honest scores, honest emails. If it is not in the claims file, it does not exist.
