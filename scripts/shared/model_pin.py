#!/usr/bin/env python3
"""model_pin.py — every session, agent and pipeline here runs on claude-opus-5-5 at medium.

THE OWNER'S RULE, 2026-12-09. "Everything should run on Opus 5.5 medium by default." and "Don't
ever run anything on Fable unless I explicitly say so." CLAUDE.md states it and every agent's
frontmatter carries the pair, but nothing failed the build when a file drifted, and the sibling
product found helper agents set to Fable on 2026-12-16 at real cost. A rule with nothing checking
it is a rule that ships broken, so this gate fails CI the moment any of these names another model
or another effort level:

  .claude/settings.json        `model` and `effortLevel`, and any model variable under `env`
  .claude/agents/*.md          `model:` and `effort:` in the frontmatter, both required
  .claude/skills/**/SKILL.md   `model:` or `effort:` in the frontmatter, when present
  instruction and code files   a model id, a `model: sonnet` style pin, or a `--model` flag

WHAT IT DOES NOT READ. History and reference prose under knowledge/, test fixtures, and comment
lines in Python, because those describe a model rather than select one. A fixture that names an
old id to prove a cache key changes is a test of the code, not a pin.

THE OWNER'S FABLE RUN, 2026-12-24. config/model_override.json is the owner's own grant for a run
he starts on another model (model_guard.py has the account). With that file present the allowlist
may also carry the granted model, and nothing else here loosens: `model`, the `env` pins, every
agent file and the guard stay as they were, so a nightly run is on Opus 5.5 exactly as before.
`--owner-run` arms the grant for this checkout and prints what the run does differently.

    python3 scripts/shared/model_pin.py
    python3 scripts/shared/model_pin.py --self-test
    python3 scripts/shared/model_pin.py --owner-run   (only in a session the owner started on the granted model)
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model_guard  # noqa: E402  the owner's grant is read in one place

ROOT = Path(__file__).resolve().parents[2]
MODEL = "claude-opus-5-5"
EFFORT = "medium"
# A model the owner may set on the scheduled task itself (2026-12-26). A list without it makes Claude
# Code replace the task's model at startup. It opens the main session only: every pin stays on MODEL.
SESSION_MODEL = "claude-opus-5-6"
GUARD = "scripts/shared/model_guard.py"
REQUIRE_LOCKS = True   # the self-test's small fixtures switch this off where they test other things

# Any Claude model id that is not exactly claude-opus-5-5.
OTHER_ID = re.compile(
    r"\bclaude-(?:fable|sonnet|haiku|mythos|opus)(?:-[0-9a-z.]+)*\b", re.IGNORECASE)
# `model: sonnet`, `"model": "haiku"`, `model="fable"`, an Agent call's `model: "opus"` alias.
ALIAS_PIN = re.compile(
    r"""\bmodel["']?\s*[:=]\s*["']?(fable|sonnet|haiku|mythos|opus|best|opusplan)\b""",
    re.IGNORECASE)
FLAG_PIN = re.compile(r"--model[= ]+[\"']?([A-Za-z0-9.\[\]-]+)")
ENV_MODEL_KEYS = ("ANTHROPIC_MODEL", "CLAUDE_CODE_SUBAGENT_MODEL", "ANTHROPIC_DEFAULT_OPUS_MODEL",
                  "ANTHROPIC_DEFAULT_SONNET_MODEL", "ANTHROPIC_DEFAULT_HAIKU_MODEL",
                  "ANTHROPIC_SMALL_FAST_MODEL")

SCAN_GLOBS = ("prompts/**/*", "CLAUDE.md", "AGENTS.md", "HANDOFF.md", ".claude/**/*.md",
              ".claude/**/*.py", ".claude/**/*.sh", "scripts/**/*.py", "scripts/**/*.mjs",
              "scripts/**/*.sh", "workers/**/*.js", "workers/**/*.toml", ".github/workflows/*.yml",
              "config/**/*.yaml", "config/**/*.yml", "config/**/*.json")
SKIP_PARTS = {"node_modules", "knowledge", "docs", "out", "runs", "ledger"}
TEXT_SUFFIXES = {".md", ".txt", ".py", ".mjs", ".js", ".sh", ".toml", ".yml", ".yaml", ".json"}


def _is_fixture(rel: str) -> bool:
    name = rel.rsplit("/", 1)[-1]
    return (name in {"test.js", "bundled.js"} or name.startswith("test_")
            or name.endswith((".test.js", ".test.mjs", "_test.py")) or "/tests/" in f"/{rel}"
            or rel in ("scripts/shared/model_pin.py", GUARD, model_guard.OVERRIDE))


def _frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    out = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_]+)\s*:\s*(.*?)\s*$", line)
        if m:
            out[m.group(1)] = m.group(2).strip("\"'")
    return out


def check_settings(root: Path) -> list[str]:
    p = root / ".claude" / "settings.json"
    if not p.exists():
        return [".claude/settings.json is missing, so nothing pins the session's model"]
    try:
        d = json.loads(p.read_text())
    except json.JSONDecodeError as e:
        return [f".claude/settings.json does not parse: {e}"]
    bad = []
    if d.get("model") != MODEL:
        bad.append(f".claude/settings.json model is {d.get('model')!r}, must be {MODEL!r}")
    if d.get("effortLevel") != EFFORT:
        bad.append(f".claude/settings.json effortLevel is {d.get('effortLevel')!r}, must be {EFFORT!r}")
    env = d.get("env") or {}
    for k in ENV_MODEL_KEYS:
        if k in env and env[k] != MODEL:
            bad.append(f".claude/settings.json env {k} is {env[k]!r}, must be {MODEL!r}")
    if "CLAUDE_CODE_EFFORT_LEVEL" in env and env["CLAUDE_CODE_EFFORT_LEVEL"] != EFFORT:
        bad.append(f".claude/settings.json env CLAUDE_CODE_EFFORT_LEVEL must be {EFFORT!r}")
    if REQUIRE_LOCKS:
        own = model_guard.grant(root)
        lists = [[MODEL, SESSION_MODEL]] + ([[MODEL, SESSION_MODEL, own["model"]]] if own else [])
        if d.get("availableModels") not in lists:
            bad.append(f".claude/settings.json availableModels must be exactly [{MODEL!r}, {SESSION_MODEL!r}]"
                       + (f", or with the owner's granted {own['model']!r} after it" if own else ""))
        for k in ("ANTHROPIC_DEFAULT_OPUS_MODEL", "CLAUDE_CODE_SUBAGENT_MODEL"):
            if env.get(k) != MODEL:
                bad.append(f".claude/settings.json env {k} must be {MODEL!r}")
        guards = [h.get("command", "") for e in (d.get("hooks") or {}).get("PreToolUse", [])
                  if "Agent" in str(e.get("matcher", "")).split("|")
                  for h in e.get("hooks", [])]
        if not any(GUARD in c for c in guards):
            bad.append(f".claude/settings.json no longer runs {GUARD} on every Agent call")
    return bad


def check_agents(root: Path) -> list[str]:
    bad = []
    agents = sorted((root / ".claude" / "agents").glob("*.md"))
    for p in agents:
        fm = _frontmatter(p.read_text())
        rel = p.relative_to(root).as_posix()
        if fm.get("model") != MODEL:
            bad.append(f"{rel} model is {fm.get('model')!r}, must be {MODEL!r}")
        if fm.get("effort") != EFFORT:
            bad.append(f"{rel} effort is {fm.get('effort')!r}, must be {EFFORT!r}")
    for p in sorted((root / ".claude" / "skills").glob("**/SKILL.md")):
        fm = _frontmatter(p.read_text())
        rel = p.relative_to(root).as_posix()
        if "model" in fm and fm["model"] != MODEL:
            bad.append(f"{rel} model is {fm['model']!r}, must be {MODEL!r}")
        if "effort" in fm and fm["effort"] != EFFORT:
            bad.append(f"{rel} effort is {fm['effort']!r}, must be {EFFORT!r}")
    return bad


def check_text(root: Path) -> list[str]:
    bad, seen = [], set()
    for g in SCAN_GLOBS:
        for p in root.glob(g):
            if not p.is_file() or p in seen or p.suffix not in TEXT_SUFFIXES:
                continue
            seen.add(p)
            rel = p.relative_to(root).as_posix()
            if SKIP_PARTS & set(rel.split("/")[:-1]) or _is_fixture(rel):
                continue
            try:
                lines = p.read_text(errors="replace").splitlines()
            except OSError:
                continue
            for n, line in enumerate(lines, 1):
                if p.suffix == ".py" and line.lstrip().startswith("#"):
                    continue
                for m in OTHER_ID.finditer(line):
                    if m.group(0).lower() != MODEL:
                        bad.append(f"{rel}:{n} names {m.group(0)}, must be {MODEL}")
                for m in ALIAS_PIN.finditer(line):
                    bad.append(f"{rel}:{n} pins model {m.group(1)!r}, must be {MODEL}")
                for m in FLAG_PIN.finditer(line):
                    v = m.group(1).lower()
                    if v != MODEL and re.match(r"(claude|opus|sonnet|haiku|fable|mythos|best)", v):
                        bad.append(f"{rel}:{n} passes --model {m.group(1)}, must be {MODEL}")
    return bad


def check(root: Path = ROOT) -> list[str]:
    return check_settings(root) + check_agents(root) + check_text(root)


def self_test() -> int:
    fails = 0

    def ok(label, cond):
        nonlocal fails
        print(("PASS " if cond else "FAIL ") + label)
        fails += 0 if cond else 1

    def build(settings=None, agents=None, files=None) -> Path:
        d = Path(tempfile.mkdtemp())
        (d / ".claude" / "agents").mkdir(parents=True)
        (d / ".claude" / "settings.json").write_text(json.dumps(
            settings if settings is not None else {"model": MODEL, "effortLevel": EFFORT}))
        for name, (model, effort) in (agents or {"a": (MODEL, EFFORT)}).items():
            fm = "---\nname: x\n" + (f"model: {model}\n" if model else "") + \
                 (f"effort: {effort}\n" if effort else "") + "---\nbody\n"
            (d / ".claude" / "agents" / f"{name}.md").write_text(fm)
        for rel, text in (files or {}).items():
            (d / rel).parent.mkdir(parents=True, exist_ok=True)
            (d / rel).write_text(text)
        return d

    global REQUIRE_LOCKS
    locked = {"model": MODEL, "effortLevel": EFFORT, "availableModels": [MODEL, SESSION_MODEL],
              "env": {"ANTHROPIC_DEFAULT_OPUS_MODEL": MODEL, "CLAUDE_CODE_SUBAGENT_MODEL": MODEL},
              "hooks": {"PreToolUse": [{"matcher": "Agent|Task", "hooks": [
                  {"type": "command", "command": f"python3 {GUARD}"}]}]}}
    REQUIRE_LOCKS = True
    ok("settings with all four locks pass", check(build(settings=locked)) == [])
    ok("settings with no allowlist go red", check(build(settings={
        **locked, "availableModels": ["claude-opus-5-5", "fable"]})) != [])
    ok("a list that would knock the scheduled task off its own model goes red", check(build(settings={
        **locked, "availableModels": [MODEL]})) != [])
    ok("the session model opens no pin", check(build(settings={**locked, "model": SESSION_MODEL})) != [])
    ok("settings with the subagent env unpinned go red", check(build(settings={
        **locked, "env": {"ANTHROPIC_DEFAULT_OPUS_MODEL": MODEL}})) != [])
    ok("settings with the Agent guard unregistered go red", check(build(settings={
        **locked, "hooks": {}})) != [])
    granted = build(settings={**locked, "availableModels": [MODEL, SESSION_MODEL, "claude-fable-5-2"]}, files={
        model_guard.OVERRIDE: json.dumps({"granted_by": "owner", "request": "an extra run on Fable",
                                          "model": "claude-fable-5-2", "alias": "fable",
                                          "expires": "2026-12-26"})})
    ok("the owner's grant lets the allowlist carry his model", check(granted) == [])
    ok("the same allowlist with no grant goes red", check(build(settings={
        **locked, "availableModels": [MODEL, SESSION_MODEL, "claude-fable-5-2"]})) != [])
    ok("the grant moves no other lock", check(build(settings={
        **locked, "model": "claude-fable-5-2", "availableModels": [MODEL, SESSION_MODEL, "claude-fable-5-2"]},
        files={model_guard.OVERRIDE: (granted / model_guard.OVERRIDE).read_text()})) != [])
    ok("arming writes this checkout's marker", owner_run(granted, "2026-12-24") == 0
       and model_guard.armed(granted, "2026-12-24") is not None)
    ok("arming after the last day is refused", owner_run(granted, "2026-12-27") == 1)
    slotted = build(settings={**locked, "availableModels": [MODEL, SESSION_MODEL, "claude-fable-5-2"]}, files={
        model_guard.OVERRIDE: json.dumps({"granted_by": "owner", "request": "an extra run on Fable",
                                          "model": "claude-fable-5-2", "alias": "fable",
                                          "expires": "2026-12-26", "run_date": "2026-12-22"})})
    ok("a grant with a slot arms while the slot is open", owner_run(slotted, "2026-12-24") == 0)
    (slotted / "runs/carousel/2026-12-22").mkdir(parents=True)
    (slotted / "runs/carousel/2026-12-22/RUN_RECORD.md").write_text("shipped")
    ok("once its slot has shipped the grant is spent", owner_run(slotted, "2026-12-24") == 1)
    fixed = build(settings=locked, agents={"a": ("fable", "high"), "b": (None, None)})
    fix(fixed)
    ok("--fix puts drifted and missing agent pins back", check(fixed) == [])
    REQUIRE_LOCKS = False
    ok("a clean tree passes", check(build()) == [])
    ok("settings on Fable goes red", check(build(settings={"model": "claude-fable-5-2",
                                                           "effortLevel": EFFORT})) != [])
    ok("settings at high effort goes red", check(build(settings={"model": MODEL,
                                                                 "effortLevel": "high"})) != [])
    ok("a subagent model env goes red", check(build(settings={
        "model": MODEL, "effortLevel": EFFORT,
        "env": {"CLAUDE_CODE_SUBAGENT_MODEL": "claude-sonnet-5-5"}})) != [])
    ok("an agent on sonnet goes red", check(build(agents={"a": ("sonnet", EFFORT)})) != [])
    ok("an agent with no model line goes red", check(build(agents={"a": (None, EFFORT)})) != [])
    ok("an agent with no effort line goes red", check(build(agents={"a": (MODEL, None)})) != [])
    ok("an agent at xhigh goes red", check(build(agents={"a": (MODEL, "xhigh")})) != [])
    ok("a skill pinned to haiku goes red", check(build(files={
        ".claude/skills/s/SKILL.md": "---\nname: s\nmodel: haiku\n---\n"})) != [])
    ok("a prompt naming claude-fable-5-2 goes red", check(build(files={
        "prompts/daily_routine.md": "spawn it on claude-fable-5-2\n"})) != [])
    ok("a prompt spawning an agent with model: sonnet goes red", check(build(files={
        "prompts/daily_routine.md": 'Agent(subagent_type="x", model: "sonnet")\n'})) != [])
    ok("a prompt passing --model opus goes red", check(build(files={
        "prompts/x.md": "claude -p --model opus\n"})) != [])
    ok("a --model flag for another vendor's TTS passes", check(build(files={
        "scripts/x.py": 'run(["tts", "--model gemini-3.1-flash-tts"])\n'})) == [])
    ok("a worker on claude-opus-5 goes red", check(build(files={
        "workers/ask/wrangler.toml": 'ASK_MODEL = "claude-opus-5"\n'})) != [])
    ok("a worker on claude-opus-5-5 passes", check(build(files={
        "workers/ask/wrangler.toml": 'ASK_MODEL = "claude-opus-5-5"\n'})) == [])
    ok("prose saying never Fable passes", check(build(files={
        "CLAUDE.md": "Never Fable, Sonnet or Haiku unless the owner names it.\n"})) == [])
    ok("a Python comment about pricing passes", check(build(files={
        "scripts/site/x.py": "# On claude-sonnet-5 at $2.00 a million\nx = 1\n"})) == [])
    ok("a test fixture passes", check(build(files={
        "workers/ask/test.js": 'ok(k, { ASK_MODEL: "claude-sonnet-5" })\n'})) == [])
    ok("history under knowledge/ passes", check(build(files={
        "knowledge/claude/models.md": "model: sonnet\n"})) == [])
    REQUIRE_LOCKS = True
    print("model_pin self-test:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


def fix(root: Path = ROOT) -> list[str]:
    """Put every agent and skill file back on the pair. The run's startup check uses this so a
    drifted file can never start an agent on another model. Settings and prose are not rewritten:
    those need a person, and CI already refuses them on main."""
    changed = []
    files = list((root / ".claude" / "agents").glob("*.md"))
    files += [p for p in (root / ".claude" / "skills").glob("**/SKILL.md")]
    for p in files:
        text = p.read_text()
        if not text.startswith("---"):
            continue
        end = text.find("\n---", 3)
        head, rest = text[:end], text[end:]
        is_agent = p.parent.name == "agents"
        new = re.sub(r"(?m)^model\s*:.*$", f"model: {MODEL}", head)
        new = re.sub(r"(?m)^effort\s*:.*$", f"effort: {EFFORT}", new)
        if is_agent and not re.search(r"(?m)^model\s*:", new):
            new += f"\nmodel: {MODEL}"
        if is_agent and not re.search(r"(?m)^effort\s*:", new):
            new += f"\neffort: {EFFORT}"
        if new != head:
            p.write_text(new + rest)
            changed.append(p.relative_to(root).as_posix())
    return changed


def owner_note(own: dict) -> str:
    return (f"OWNER'S RUN, ARMED: the owner granted this run {own['model']} through {own['expires']} "
            f"(config/model_override.json). Pass model \"{own['alias']}\" on EVERY Agent call this run, "
            "with no effort parameter, so every agent runs on it at medium. Change no setting and no "
            "agent file. Everything else in the routine stands. Put this line at the top of the run record."
            + (f"\nOWNER'S RUN, ITS DATE: this is an EXTRA edition and the owner gave it the open slot "
               f"{own['run_date']}. Use {own['run_date']} as <date> everywhere the routine keys a run (the branch "
               f"claude/daily-{own['run_date']}, out/, runs/, the ledgers, the run id), so it shares nothing with "
               "tonight's nightly run. The slot is this edition's identity only. The real date is still the "
               "America/Chicago date: choose the story, judge freshness and compute every figure that depends on "
               "today from the real date, and publish nothing that presents the slot date as today. Deliver it to "
               "every platform as the routine says. Where a ledger or gate expects dates in order, keep its order."
               if own.get("run_date") else ""))


def owner_run(root: Path = ROOT, today: str | None = None) -> int:
    """Arm the owner's grant for this checkout. Only a session the owner started on the granted
    model runs this. The marker is in out/, which is never committed."""
    own = model_guard.override(root, today)
    if not own:
        print("MODEL PIN: no owner grant is in force, so this run stays on", MODEL, "at", EFFORT)
        return 1
    slot = own.get("run_date")
    if slot and (root / "runs" / "carousel" / slot / "RUN_RECORD.md").exists():
        print(f"MODEL PIN: the owner's extra edition already shipped in its slot {slot}, so the grant is spent. "
              "This run stays on", MODEL, "at", EFFORT, "and takes the routine's own date.")
        return 1
    p = root / model_guard.ARMED
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"model": own["model"], "expires": own["expires"]}) + "\n")
    print(owner_note(own))
    return 0


def main() -> int:
    if "--self-test" in sys.argv:
        return self_test()
    if "--owner-run" in sys.argv:
        return owner_run()
    if "--fix" in sys.argv:
        for c in fix():
            print("MODEL PIN: put back on", MODEL, EFFORT, ":", c)
    bad = check()
    for b in bad:
        print("MODEL PIN:", b)
    if bad:
        print(f"model_pin: {len(bad)} file(s) name a model or level other than {MODEL} at {EFFORT}")
        return 1
    print(f"model_pin: every agent, setting and instruction file is on {MODEL} at {EFFORT}")
    own = model_guard.armed()
    if own:
        print(owner_note(own))
    return 0


if __name__ == "__main__":
    sys.exit(main())
