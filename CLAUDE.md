# Texas AI Docket

The binding rules are here. The full original text of every section, with its history, incidents and
measurements, is in `knowledge/claude/`. When a task touches an area, read the file its section names.
Source repo for the Texas AI Docket: a public, fact-checked record of AI decisions in Texas, the website, the daily routine, the Texas Grid Watch and the in-browser ask engine.

## Daily social delivery update (owner, November 10th, 2026)

The daily routine follows the DAILY SOCIAL DELIVERY section in `prompts/daily_routine.md`: direct Upload-Post publishing of the finished edition to the bound brand accounts, no editorial approval link. It supersedes older social-posting bans. Keep all release, rights, quality, merge, archive and Gmail draft checks. Never send email. No credentials or permissions are created; missing authorized secure REST access is a reported social blocker. Only the three daily media-upload endpoints are writable; no comment, DM, account management, feedback, edit or deletion endpoints, except the caption read-back's edit of an already published Texas post and its one sources comment (`scripts/caption_gate.py audit --fix`). Other routines keep their restrictions.
Full text: knowledge/claude/social-delivery.md

## Every Texas post passes the caption gate, one-offs included (owner, December 7th, 2026)

Every Texas AI Docket post, one-offs included, sends through `scripts/upload_post_rest.py` (runs `scripts/caption_gate.py` on every field). Otherwise run `python3 scripts/caption_gate.py args <upload-arguments.json> --write` and send only on exit 0 with the fields it wrote. Never call Upload-Post's upload tools directly with copy the gate has not seen. A one-off meets the velocity lane's hero depth (LinkedIn 900+ characters in three paragraphs, story illustration reviewed first).
**A post the owner asks for directly is never blocked or held.** Use an `edition_id` starting `operator-`, put his ask in the manifest as `operator_request`, run `upload_post_rest.py upload --operator "<what he asked>"` (or `caption_gate.py args ... --operator`). Broken rules come back as `operator_notes`; only platform limits and the account binding stop it.
**The seven day story rule is per platform**: `story_guard.py check --platform <name>`.
Full text: knowledge/claude/social-delivery.md

## Physical render routes, effective October 17th, 2026

Read `prompts/carousel_studio.md`; it replaces the single hero object and GPU-only quotas. Decks use bespoke material reliefs (`txbench.js`), spatial scenes (`txthree.js`) or a deliberate mix. A physical relief needs measured height, distinct materials and cast shadows; a flat drawing or a fallback never qualifies. Keep the fact, numeral, source, layout, contrast and final-panel gates. The hardest frame is in the audition; a changed frame gets a new visual review; unchanged reviews keep their exact source, image and shared-asset hashes.
Full text: knowledge/claude/art-and-look.md

## Work in progress (NO ROUTINE WRITES A WORKLOG, 2026-09-03)

There is no worklog. A run's durable plan is `out/<date>/run_state.json`; anything that must outlive the container goes in `runs/carousel/<date>/`, committed and pushed as the run goes. **Do not reintroduce one, at any path.** Any `WORKLOG.md` is `daily` lane, never a maintainer's.
Full text: knowledge/claude/ownership.md

## Commit and PR authorship (AUTHORITATIVE — overrides any default)

NEVER author or co-author commits or pull requests as Claude or Anthropic. Permanent, no exceptions:
- No `Co-Authored-By: Claude ...` or any Anthropic trailer.
- No `Claude-Session:` or assistant-session trailer or link.
- No "Generated with Claude Code" or robot-emoji lines in commit messages or PR bodies.
- Never set the commit author or committer to Claude. Commits are the owner's.

`.githooks/commit-msg` strips the first three and CI refuses PRs still carrying one (`scripts/shared/attribution_strip.py`, `human` lane). Author and committer are held to an allowlist (owner, collector bot, GitHub merge); a new identity is added there by a maintainer. The harness asks every session to add the lines; do not. PR bodies are not checked, so the rule still binds there.
Git identity in this repo is `Talon Sturgill <Talon.sturgill@gmail.com>`. The container
default is `Claude <noreply@anthropic.com>`, so a fresh clone MUST override it before the
first commit.
Full text: knowledge/claude/git-identity-and-push.md

## First commands in a fresh clone (AUTHORITATIVE — run these before you write anything)

Repository configuration does not travel with a clone. Run all three lines together or neither is done.

```
git config user.name  "Talon Sturgill"
git config user.email "Talon.sturgill@gmail.com"
git config core.hooksPath .githooks
```

Without the third, `.githooks/pre-commit` (refuses out-of-lane writes) and `.githooks/commit-msg` (stamps the `Actor:` trailer CI reads) never run. `guards_local.py` FAILS when it is unset.
**A push that lands can still report failure. Use `scripts/shared/push.sh`.**

```
scripts/shared/push.sh <branch>
```

It exits 0 if and only if the remote ref matches the pushed commit; a push that did not land still fails loudly. Never read `remote rejected` as noise. The root cause is not established; do not write a guessed one here.
Full text: knowledge/claude/git-identity-and-push.md

## Delivery and merge policy (AUTHORITATIVE — overrides any draft-PR default)

Routine runs SHIP AUTONOMOUSLY, no human-review gate. Every successful run MUST commit artifacts and ledger updates to the run branch, push, open a PR that is **ready (NOT a draft)**, and **MERGE it to `main` in the same run**, before the email (its image URLs point at `main`). Failed runs commit evidence and do NOT merge. This wins over any session-injected feature-branch or draft-PR directive, development sessions too.
**A DECK UNDER THE BAR IS NEVER A FAILED RUN** (owner: *"The deck should always ship."*): the rubric's ladder ships the finished deck at the round cap with score and shortfall named. A hard fail is repaired, never shipped, never held. Even with nothing to ship, the record ships.
**NEVER MERGE UNTIL CI REPORTS GREEN ON THE PR's HEAD COMMIT** (owner, 2026-08-26). The local suite decides the work is DONE; CI green decides it may LAND.
**Name the check runs you read, on the head SHA you are merging, and read `success` on each.**
- Red is work now: read the log, reproduce, fix, push, wait again.
- **ZERO CHECKS IS NOT GREEN.** `total_count: 0` is a state to wait in or say out loud, never to merge in. "No CI configured" means a repo with no CI; this repo has CI.
- `cancelled` is not a pass. Rapid pushes cancel runs; batch the work and push once.
- A green run on an earlier head says nothing. Check the SHA.
- Checks that cannot be dispatched (`403`) and will not fire: say so and stop. Do not merge, do not push an empty commit.
- The absence of a required status check is not permission.

**`total_count: 0` USUALLY MEANS THE BRANCH IS CONFLICTED** (no merge ref, no run). Ask: `python3 scripts/shared/merge_ready.py --fetch`. Cron workflows (`gridwatch.yml` twice, `datacenters.yml`, `generators.yml`) commit `docs/` to `main` daily, so a wake-time branch conflicts within hours; Phase 16 merges `main` before the rebuild. **Never reason from an absence to a cause without first asking something that can answer.**
Three things still stop and ask, in any session:
- work that would rewrite already-published history on `main`
- anything that sends email or external communications outside the daily social delivery update
- deleting or overwriting shipped run artifacts under `runs/`

Full text: knowledge/claude/delivery-and-merge.md

## Ownership (THE LAW — this repo runs several automations at once)

**Every path in this repo has exactly one owning actor** (`ownership.yaml`). Know which actor you are (`daily`, `upgrade`, `gridwatch`, `ask`, `human`) and write only what it owns. The record and the deck are one process, actor `daily`; the retro phase stamps `upgrade`, which owns the machine's own files only. **A self-editing phase must never be able to edit the public record.**
- `python3 scripts/shared/ownership_check.py --actor <a> --diff <range>` before you commit.
- The `pre-commit` hook runs it off the lane resolved from the branch; CI runs it on every PR from the branch prefix.

An upgrade needing another actor's files is not this run's to make: write it as a proposal in the run record and stop.
**`docs/` is generated, never hand-edited.** It is a deterministic function of the ledgers (`site_fresh_check.py` proves byte equality). Any actor may trigger a rebuild; none may edit the output.
Full text: knowledge/claude/ownership.md

## The record is not published as a file (AUTHORITATIVE, 2026-08-23)

**`docket.json` is never written into `docs/`, and nothing links to it.** No `/data/` page, no `DataDownload` in the `Dataset` JSON-LD. The record is still read item by item at `/record/` and `/item/<id>/`. `gridwatch.json`, `waterwatch.json` and `weather.json` stay published. `schema_contract.py` runs against `ledger/docket.json`. `llms-full.txt`, per-item `index.md` twins and `ask-pack.json` deliberately carry the whole record; never claim the record is unreadable.
Full text: knowledge/claude/record-and-numbers.md

## BESPOKE: ONE ARTIST PER SLIDE (AUTHORITATIVE from `config/carousel/bespoke.json` `bespoke_from`, owner, 2026-11-14)

For runs dated on or after `bespoke_from` (null until the owner sets it), `knowledge/carousel/BESPOKE.md` is the art doctrine and wins over THE ARTWORK IS RENDERED, THE STAGE, THE WORLD and any one-world, one-light, one-rig, archetype-rotation or fixed-headline rule. The deck shares a SPINE (LOOK V2 tone, palette, grade, type faces, counter, site line, accent meaning). Each slide gets its own `carousel-slide-artist` (nine in parallel) and `carousel-slide-critic`; `scripts/carousel/distinct_check.py` proves frames differ. Phase changes: the daily routine's BESPOKE MODE section. Example: `examples/bespoke-proof/2026-11-14/`.
Full text: knowledge/claude/art-and-look.md

## LOOK V2: VIVID, LIT, ROUND (AUTHORITATIVE, owner, 2026-11-14)

For runs on or after `config/carousel/look.json` `v2_from`, this wins over THE STAGE and any instruction to stage a deck dark:
- **One tone per deck**: `TXDECK.declare({ ..., look: "v2", tone })`, tone one of `wonder`, `explainer`, `win`, `watch`, `people`, `grade: TXLOOK.grade(tone)`, world `TXT.V2_WORLD[tone]`. Rotate; at most two `watch` decks in any seven.
- **Colour, never black**: shadows lean violet or navy; no `TXT.stage`, dark room or black type band; type on `TXLOOK.typeWash`, footer on `TXLOOK.footWash`.
- **The studio**: object frames in `TXT.studio(R, { tone })` (counts as the room for `print_ban`); relief frames from `TXLOOK.sky2d` with `TXLOOK.reliefLight()` and saturated tone albedos.
- **Round and lit**: `TXT.roundedBox`, soft contact shadows, subject at least half the frame, accent pills (`TXLOOK.css`) for labels, never a mono caption on black.
- **Measured** by `value_register.py`: grey mid tones (L* 30 to 70, chroma under 18) at most 0.30 per probe frame and 0.20 deck mean; vivid (chroma 30+) at least 0.20 per probe frame and 0.30 deck mean; near black at most 0.25 any frame and 0.12 deck mean. Light deck cap unchanged.
- Example: `examples/look-v2-proof/2026-11-14/` (chassis `assets/js/deck/2026-11-14-waferbench-v2.js`). Copy its approach, never its subject.

Everything else in THE ARTWORK IS RENDERED stands.
Full text: knowledge/claude/art-and-look.md

## THE ARTWORK IS RENDERED. THE PRINT SCREEN IS DELETED. (AUTHORITATIVE, owner, 2026-09-23)

Owner: *"delete that fallback bullshit look, make it impossible for me to have to tell u this again."*
- `assets/js/txink.js` and `examples/editorial-deck/` are deleted; `scripts/carousel/print_ban.py` fails CI if a screen returns and fails a run whose frames print or are not rendered.
- **Every frame is rendered** via `assets/js/txthree.js` (spatial) or `assets/js/txbench.js` (relief). **At least six of nine frames use a physical bench.** Finish with the `txpost.js` grade, never a screen. Text stays DOM.
- Every rendered frame stands in a world (`TXT.sky`, `TXT.ground`, `TXT.interior` or a measured relief; five of nine counted by `print_ban.py`). THE SHOWSTOPPER TEST in `ILLUSTRATION_SYSTEM.md` is the target.
- Pre-`v2_from` runs only: staged worlds (`TXT.stage`), dark field, light type. `scripts/carousel/value_register.py` measures the probe and all nine; `shipped_check` enforces it.
- **The cure for a faded frame is the light, never the grade** (no darkening, vignette or lower exposure).
- Three compositions (cover, a middle evidence frame, close) are reviewed via `art_preflight.py` before the other six are built; `panel_ready` and `shipped_check` check the bound hashes.
- Scoring is on the sibling's scale (`config/carousel/scoring_rubric.yaml`): the bar steps down by round, the deck ships at the round cap with the shortfall named, no hold, no floor; judges, hard fails and "do not round up" stay.

**Never reintroduce a screen, at any path, under any name** (halftone, line, hatch, stipple, "print register", "paper and ink"). **A fix that does not measure the defect does not hold.**
Full text: knowledge/claude/art-and-look.md

## Numbers are computed, never generated (THE LAW, and we publish it)

**Every published numeral is produced by code, from data, and can be recomputed. No number is ever typed by a person or produced by a language model.** This is a public commitment on the site.
- The model decides what to measure, writes the code, writes the prose. It is never the calculator; all arithmetic, conversion, rounding and date math happen in Python.
- **`numeral_lint` is a hard build gate**: every published numeral must be in the build's computed set.
- Slides and scripts: figure traces to a claim, claim to a fetched source and computed value.
- Estimates are computed and labeled `modeled`; measurements `measured`; neither is not published. Rounding has a stated rule.
- When we cannot compute something, say so and publish the size of the gap.

Full text: knowledge/claude/record-and-numbers.md

## Texas Grid Watch (hard rules)

- NEVER publishes a reliability verdict (no shortfall, all clear or blackout call); only measured load, modeled load, derived residual and the size of what is not public.
- The gauge is a **bar and never a dial**, one hue at one intensity, no severity ramp.
- Records NEVER go into `ledger/docket.json`; NEVER reuse the docket's alert ledger or Buttondown tag.
- A failed fetch writes an explicit unverified record and carries NO number forward.
- Model coefficients live in `config/gridwatch/` as DATA.
- No numeral typed by a human or model (`numeral_lint`). Accuracy is CHECKED against EIA-930 `ERCO`; claiming it learns on its own is a hard fail.
- The collector runs on its own cron workflow, NOT as a routine phase.
- The daily routine may fix PRESENTATION only, in `scripts/site/gridwatch_page.py` and `scripts/site/waterwatch_page.py`; collectors, model config and ledgers are off limits. That check never blocks a run.

Full text: knowledge/claude/record-and-numbers.md

## Sibling repos

| Repo | Owns |
|---|---|
| `TexasAIDispatch` | the video engine and its renders |
| `TexasAIScanner` | the Bottleneck Scanner: its method, four agents, renderer, and private backend. The public form posts to its Cloudflare Worker, which verifies Turnstile, enforces caps, fires the routine, and keeps private progress in D1. FormSubmit remains the network-failure fallback. The routine puts the report in a Gmail draft for a human to send; requester data never enters this repo or a public page |

`TexasAIDispatch` writes exactly one file here, `docs/videos/videos.json`; nothing else writes it and no build reformats it. The Alaska repos (`alaskaaicarousels`, `alaska-ai-weekly`, `alaska-ai-scanner`) are REFERENCE ONLY: never write to them, never copy their ledger memory here.
Full text: knowledge/claude/ownership.md

## One music rotation for every Texas post (AUTHORITATIVE, owner, December 5th, 2026)

No two posts use the same track back to back. Tracks come from `scripts/music_rotation.py` (TexasAIDispatch carries it byte for byte); deck and roundup Reels get theirs inside `deck_reel.py`. A one-off runs `python3 scripts/music_rotation.py --date <posting date> --films-from <Dispatch checkout>`, uses a track from `oneoff_may_use`, and adds date and track to `OTHER_USES` in both copies in the same change. Never pass `--music` to `deck_reel.py`. Pinterest gets no music.
Full text: knowledge/claude/social-delivery.md

## Every Texas video is voiced (AUTHORITATIVE, owner, December 6th, 2026)

The daily film is narrated by TexasAIDispatch's `lean.py voice`. Deck, roundup and one-off Reels are built with `deck_reel.py`, narrated through `scripts/reel_voice.py` (Gemini TTS, voice Charon, headlines and body first sentences word for word from `copy.json`, music ducked). Pinterest copy is voice only; the Facebook copy is the Reel itself. Narration obeys the outgoing-writing rules (no dashes, colons or semicolons, never "pattern", never "it's not X, it's Y", no follow lines). `GEMINI_API_KEY` is never printed or committed. Never time-stretch a voice; cut to headlines. A voice failure ships with music and names the reason in the run record.
Full text: knowledge/claude/social-delivery.md

## Lyria beats in the rotation, and Facebook gets music (AUTHORITATIVE, owner, December 6th, 2026)

`scripts/music_rotation.py` `lyria_turn` gives Lyria about a third of deck Reels and films (never two in a row, never deck and film the same day), the roundup every other week, one velocity post a day. On that turn `scripts/facebook_music.py` generates a fresh, never reused, uncredited beat (`GEMINI_API_KEY`, never printed or committed). Lanes: pop dance (default), melodic hip hop, warm house, cinematic electronic (serious), disco pop (light), trapsoul (rare, never hard trap). Prompts never name an artist or a real song. LinkedIn videos: pop dance, warm house or cinematic electronic only. No beat: play the rotation track with its credit; other posts keep their CC BY credit.
Every Texas Facebook video is the finished video with music, plus a sidecar `.music.json` (SHA-256, plays `library`, `lyria` or `none`); the Upload-Post helpers refuse a missing or mismatched sidecar and a library credit on a video with no library track. Pinterest stays silent. TexasAIDispatch carries `music_rotation.py` and `facebook_music.py` byte for byte.
Full text: knowledge/claude/social-delivery.md

## The public URL (AUTHORITATIVE)

**The site is `texasaidocket.com`, the only URL this project publishes, on any surface.** Never `talonsturgill.github.io/TexasAIDocket` (slide, email, caption, User-Agent or page). Surfaces read the value from `config/brand.yaml` rather than keep their own copy; `coherence_check.py` asserts the rendered site line matches.
Full text: knowledge/claude/record-and-numbers.md

## A run never stops to ask about permissions (AUTHORITATIVE, owner's standing grant, 2026-08-30)

**The owner has granted explicit permission "forever" to change any setting that would otherwise stop an autonomous run. Change it, keep going, record it in the run record. Do not ask.**
- A cloud session or routine has no bypass mode and settings files cannot grant one. **The ownership map is NOT a permission**; never weaken `ownership.yaml` while hunting a prompt.
- **Remove the dependency**: a rule that makes an unattended run depend on a permission it cannot grant itself is not fixed by rewording, enumerating commands or switching tools.
- **A session CAN see that it prompted.** `scripts/shared/prompt_audit.py` reads `permissionDecisionMs` from `/tmp/claude-code.log`. **Run it before writing the run record and put its finding in the email.**
- Protected paths (`.git`, `.claude` except `.claude/worktrees`, `.vscode`, `.husky`, `.gitconfig`, shell rc files, `.mcp.json` and others) always prompt. **A run never names a file inside a `.claude` or `.git` directory, the repository's or the home directory's, as the thing to write, copy, move or edit, by any tool.** Git's own commands, reading those files and running scripts there are fine.
- The `upgrade` lane owns `.claude/agents/carousel-*.md` and `.claude/skills/carousel-engine/**` but cannot reach them unattended: propose the change in `knowledge/carousel/UPGRADE_BACKLOG.md` and stop. Never loosen the map to move them.
- Read PDFs with `scripts/shared/fetch_doc.py`, never by copying WebFetch's saved file.
- **THE NO-STALL HOOK**: `.claude/hooks/no_stall.py` denies every dialog in an unattended session (`CLAUDE_CODE_SESSION_ATTENDED=0`, a `claude/daily-*` branch, or the first line of `prompts/ROUTINE_PROMPT.txt`; `TXDOCKET_UNATTENDED=1`/`=0` forces it; the branch outranks `CLAUDE_CODE_SESSION_ATTENDED=1`). It never approves anything and fails open. Its log is `out/no_stall/<date>.jsonl`, read by `prompt_audit.py` in Phases 17 and 19; `NOT ARMED IN AN UNATTENDED RUN` and `RAN BUT NEVER JUDGED THIS RUN UNATTENDED` go in the email, refusals in the run record. `ROUTINE_PROMPT.txt` must keep its first line. The hook is `human` lane. A maintainer on a daily checkout sets `TXDOCKET_UNATTENDED=0`.

Full text: knowledge/claude/permissions-and-no-stall.md

## The routines' model, and what it changed here (2026-09-23)

- **Every subagent is on `claude-opus-5-5` at `medium`, and so is a run whose task names no other model (owner, 2026-12-09).** *"Don't ever run anything on Fable unless I explicitly say so."* `.claude/settings.json` and every file in `.claude/agents/` carry the pair. Never Fable, Sonnet or Haiku, never a higher level, unless the owner names it. "The best possible model" means this pair. The routine records `$CLAUDE_EFFORT` in `run_state.json` at wake.
- **No Fable, ever, and no run may change a model setting (owner, 2026-12-17).** Four locks hold it: `availableModels` and the `env` model pins in `.claude/settings.json`, the PreToolUse hook `scripts/shared/model_guard.py` that denies any Agent call passing another `model` or `effort`, and `scripts/shared/model_pin.py`, which fails CI on any drift and runs first in every routine with `--fix`. Never edit any of them, or any `model:`/`effort:` line, unless the owner names the change.
- **The owner's Fable run (owner, 2026-12-24).** *"I want the automation to do an extra run on Fable ... You have my permission to do so."* `config/model_override.json` is his grant, in force through its `expires` day, and only he adds or extends it. It covers ONLY a session he started on Fable himself: that session runs `python3 scripts/shared/model_pin.py --owner-run` right after the model lock's first command and does what it prints (the model alias for its Agent calls, and the open date slot that extra edition takes so it never shares a date with a nightly run), with every other rule standing. A session on any other model, every nightly run included, never runs that command and changes nothing. `availableModels` also lists Fable 5.2 so such a session can start. No other lock moved.
- **The main session runs on the model the owner set on the scheduled task, Opus 5.5 or Opus 5.6 (owner, 2026-12-26).** `availableModels` lists both, because a list without the task's model makes Claude Code swap it at startup. Subagents, `model` and the `env` pins stay on Opus 5.5.
- Turn endings follow the heading after ROLE in `prompts/daily_routine.md`.
- Avoid the named defaults in `knowledge/carousel/ILLUSTRATION_SYSTEM.md` "What still fails"; the retro extends the list.
- Keep the thumb transcription.

Full text: knowledge/claude/models-and-upgrades.md

## Which model a subagent runs, measured rather than assumed (2026-09-27)

Every agent names `model: claude-opus-5-5` and `effort: medium` (owner, 2026-12-09; earlier `sonnet` pins are gone). **Never pin a tier on a cost argument**; a change of tier needs the same measurement on this repo's frames or beats, recorded here. The auto-compact window stays on `auto`.
Full text: knowledge/claude/models-and-upgrades.md

## The machine is upgraded weekly, from the week's output (owner, 2026-10-02)

A run fixes only what broke in it and queues other machine changes in `knowledge/carousel/MACHINE_QUEUE.md`. `scripts/carousel/machine_due.py` decides the weekly pass (seven days after the last, or next day when a queued defect bit two more runs), which reads `scripts/carousel/week_digest.py` and works in `prompts/machine_weekly.md`. Since December 11th, 2026 the nightly run only lists what is broken; the Texas Machine Fix routine (`prompts/machine_fix_routine.md`, 9 AM Central) fixes it and runs the weekly pass, in its own session and pull request.
Full text: knowledge/claude/models-and-upgrades.md

## The actor stamp is never written (AUTHORITATIVE, 2026-08-30)

**No routine writes a lane stamp. Nothing is written to declare an actor, by any tool, at any path.** `resolve_actor()` in `scripts/shared/ownership_check.py` reads, in order: `TXDOCKET_ACTOR` in the environment, an ACTOR file some other process left in the git dir, the branch prefix (`claude/daily-` is `daily`), else `human`. A phase needing a narrower lane declares it on the commit it is already making:

```
TXDOCKET_ACTOR=upgrade git commit -m "..."
```

`scripts/shared/actor_stamp_shape.py` fails the build if an instruction file tells a session to write the stamp by any means.
Full text: knowledge/claude/ownership.md

## Scratch never leaves the working tree (AUTHORITATIVE)

**Every temporary file a run writes goes in `out/<run>/tmp/`. Never `/tmp`, never a system scratchpad, never anywhere outside this directory**, not even "just this once" for a big file. A sandboxed write outside the tree stops and asks, and an unattended run has nobody to answer.
Full text: knowledge/claude/permissions-and-no-stall.md

## Layout

- `prompts/daily_routine.md` is the single source of truth for the daily routine; `ROUTINE_PROMPT.txt` is only a pointer to it.
- `knowledge/` holds doctrine (`shared/`, `carousel/`). **`shared/GATE_LESSONS.md` is required reading before you add a gate, trust one, or conclude that a green suite means a correct product.**
- `config/` (`brand.yaml` then per surface), `ledger/` (committed state; `docket.json` is the public record; instincts record dates, never a confidence number), `assets/`.
- `scripts/` is namespaced by actor. Run gates by EXIT CODE, never by reading the last line.
- **THE LOCAL SUITE IS A PRE-MERGE TOOL. NEVER RUN IT AFTER THE MERGE HAS LANDED.** Run, THEN push, THEN merge on CI green, THEN stop; kill a local run still in flight at merge; after a merge do not re-run gates or re-check, read CI once.
- Before the push run the gates you touched and checks reading what you changed; `python3 scripts/shared/guards_local.py` (`--only <step>`, `--fast`) for `guards.yml`. Running every `--self-test` instead is wrong. **CI green on the head SHA is still what says the work may LAND.**
- **NEVER READ THAT RUNNER'S LOG TO DECIDE WHETHER IT PASSED. Ask `guards_local.py --verdict`** (exits 0 only for a complete, current, full, all-passed run).
- When a Claude worker cannot finish the full runner, use `python3 scripts/shared/guards_remote.py --repo <unchanged-candidate>` (`.github/workflows/full-local-verdict.yml`, exact `candidate_sha`); exit 3 is pending, not a pass; `--retry-run <exact-failed-id>` after fixing the cause. Keep the six exact-head CI jobs, verify the run and artifact hashes, name GitHub Actions as the host, never claim the interrupted process finished.
- Weather chip (`scripts/site/frontchip.py`): never publish the comparison that chooses; city scoped and names the city; `ledger/gridwatch/weather.jsonl` is the one non-append-only series.
- `docs/` — the published site (GitHub Pages). GENERATED. Never hand-edit.
- `out/` — per-run scratch (gitignored). `runs/` — shipped artifacts, merged to main each run.

Full text: knowledge/claude/layout-and-house-rules.md

## Gmail

The connector authenticates as `docket@alaskaaihq.com`. Scripts set it as a module constant
`DRAFT_TO`, never the account-relative `me` — the connector rejects `me` outright with
"Invalid email address", so every run that tries it burns a step rediscovering the address.
If the mailbox moves, change `DRAFT_TO` and this paragraph, and nothing else.
These routines DRAFT ONLY and never send. **Pass the payload's body as `htmlBody`, never as `body`.** Read the draft back with `get_draft` before reporting it.
Full text: knowledge/claude/social-delivery.md

## House rules that never bend

- Dates take the ordinal, month first ("August 11th"); ISO only for citation stamps and ledger fields. **A DATE IN THE POST'S OWN YEAR CARRIES NO YEAR** in post copy; the site keeps years (check in `caption_check.post_shape_problems`, never `check()`).
- No em dashes or en dashes anywhere. Ranges read "X to Y". No emojis. Straight quotes only.
- **No colons and no semicolons in published copy** (clock times, ratios and verbatim quotes excepted).
- **Commas**: no comma after a coordinating conjunction or relative pronoun, no hedge fenced by a pair of commas; density under the measured ceiling (site 3.97 per 100 words of running prose). Split the sentence, never leave a run-on.
- Never "cannot", always "can't".
- **Never "gap", "matters" or "pattern"**, with "gaps" and "patterns" (`brand.banned_words`, enforced by `scripts/carousel/word_ban.py`; quotes, URLs and source titles exempt).
- Never open a sentence with "And" or "But". No first person in published copy.
- Every fact carries a claim-id and traces to a fetched source.
- No topic repeats within 30 days. No two decks visually alike (ledger-enforced).
- Honest scores, honest emails. If it is not in the claims file, it does not exist.

Full text: knowledge/claude/layout-and-house-rules.md
