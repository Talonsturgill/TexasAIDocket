#!/usr/bin/env python3
"""model_guard.py — a PreToolUse hook that refuses any subagent started on another model.

THE OWNER'S RULE, 2026-12-09: "Everything should run on Opus 5.5 medium by default." and "Don't
ever run anything on Fable unless I explicitly say so." Repeated on 2026-12-17 after the sibling
product found helper agents on Fable: there may never be a Fable agent burning money again.

WHY A HOOK AS WELL AS THE FILES. Claude Code picks a subagent's model in this order: the `model`
parameter on the Agent call, then the agent file's `model:` line, then CLAUDE_CODE_SUBAGENT_MODEL,
then the session's model (code.claude.com/docs/en/sub-agents, "Choose a model"). The agent files
and settings are pinned and CI fails if they drift, but the per-call parameter outranks all of
them and no file can see it. This hook sees every Agent call before it runs and denies one that
names a model other than `opus` (pinned to claude-opus-5-5 by ANTHROPIC_DEFAULT_OPUS_MODEL in
settings) or an effort other than medium. The denial tells the run to call again without the
parameter, so nothing stops and the agent still runs, on Opus 5.5 at medium.

THE OWNER'S FABLE RUN, 2026-12-24. "I want the automation to do an extra run on Fable ... You have
my permission to do so." config/model_override.json is his grant: a model, its alias and a last
day. While it is in force AND this run armed it (`model_pin.py --owner-run`, which only a session
the owner started on that model runs), an Agent call may name that alias. A nightly run never arms
it, so nothing changes there, and after the last day the grant does nothing. Effort stays medium.

It never approves anything. A malformed payload passes through unjudged, so a bug here can never
stop a nightly run, and the pinned files still hold in that case.

    python3 <this file>              (as the hook, payload on stdin)
    python3 <this file> --self-test
"""
from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OVERRIDE = "config/model_override.json"
ARMED = "out/model_override/armed.json"


def _today() -> str:
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("America/Chicago")).date().isoformat()
    except Exception:  # no zone data: UTC is at most a few hours ahead, so the grant ends early, never late
        return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def grant(root: Path = ROOT) -> dict | None:
    """The owner's grant as written, in force or not. None when there is none or it is malformed."""
    try:
        d = json.loads((root / OVERRIDE).read_text())
    except (OSError, ValueError):
        return None
    if not isinstance(d, dict) or d.get("granted_by") != "owner":
        return None
    if not all(isinstance(d.get(k), str) and d[k] for k in ("model", "alias", "expires", "request")):
        return None
    return d


def override(root: Path = ROOT, today: str | None = None) -> dict | None:
    """The owner's grant while it is in force, else None."""
    d = grant(root)
    return d if d and (today or _today()) <= d["expires"] else None


def armed(root: Path = ROOT, today: str | None = None) -> dict | None:
    """The grant, when it is in force and this run's checkout armed it. A cloud run is a fresh clone
    and `out/` is never committed, so one run's arming can never reach another run."""
    d = override(root, today)
    if not d:
        return None
    try:
        a = json.loads((root / ARMED).read_text())
    except (OSError, ValueError):
        return None
    return d if a.get("model") == d["model"] and a.get("expires") == d["expires"] else None


ALLOWED_MODELS = {"", "opus", "claude-opus-5-5", "inherit"}
ALLOWED_EFFORT = {"", "medium"}


def verdict(payload: dict, root: Path = ROOT, today: str | None = None) -> str | None:
    """Return a denial reason, or None to let the call through."""
    if payload.get("tool_name") not in ("Agent", "Task"):
        return None
    ti = payload.get("tool_input") or {}
    model = str(ti.get("model") or "").strip().lower()
    effort = str(ti.get("effort") or "").strip().lower()
    if model not in ALLOWED_MODELS:
        try:
            own = armed(root, today)
        except Exception:
            own = None
        if own and model in (own["alias"].lower(), own["model"].lower()):
            model = ""
    if model not in ALLOWED_MODELS:
        return (f"MODEL GUARD: this Agent call asks for model {model!r}. Every agent in this repo "
                "runs on claude-opus-5-5 at medium (owner, 2026-12-09), never Fable, Sonnet or "
                "Haiku. Call the Agent tool again with the same arguments and no `model` "
                "parameter. The agent file already pins Opus 5.5.")
    if effort not in ALLOWED_EFFORT:
        return (f"MODEL GUARD: this Agent call asks for effort {effort!r}. Every agent runs at "
                "medium (owner, 2026-12-09). Call the Agent tool again with no `effort` parameter.")
    return None


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except (ValueError, OSError):
        return 0
    reason = verdict(payload if isinstance(payload, dict) else {})
    if reason:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                 "permissionDecision": "deny",
                                                 "permissionDecisionReason": reason}}))
    return 0


def self_test() -> int:
    fails = 0

    def ok(label, cond):
        nonlocal fails
        print(("PASS " if cond else "FAIL ") + label)
        fails += 0 if cond else 1

    a = lambda **ti: {"tool_name": "Agent", "tool_input": dict(subagent_type="x", prompt="p", **ti)}
    ok("an Agent call with no model passes", verdict(a()) is None)
    ok("an Agent call on opus passes", verdict(a(model="opus")) is None)
    ok("an Agent call on fable is denied", verdict(a(model="fable")) is not None)
    ok("an Agent call on sonnet is denied", verdict(a(model="sonnet")) is not None)
    ok("an Agent call on haiku is denied", verdict(a(model="haiku")) is not None)
    ok("a Task call on fable is denied",
       verdict({"tool_name": "Task", "tool_input": {"model": "fable"}}) is not None)
    ok("an Agent call at high effort is denied", verdict(a(effort="high")) is not None)
    ok("an Agent call at medium effort passes", verdict(a(effort="medium")) is None)
    ok("another tool passes", verdict({"tool_name": "Bash", "tool_input": {"model": "fable"}}) is None)
    ok("an empty payload passes", verdict({}) is None)
    import tempfile
    d = Path(tempfile.mkdtemp())
    (d / "config").mkdir()
    g = {"granted_by": "owner", "request": "an extra run on Fable", "model": "claude-fable-5-2",
         "alias": "fable", "expires": "2026-12-26"}
    (d / OVERRIDE).write_text(json.dumps(g))
    ok("a grant nobody armed still denies fable", verdict(a(model="fable"), d, "2026-12-24") is not None)
    (d / "out" / "model_override").mkdir(parents=True)
    (d / ARMED).write_text(json.dumps({"model": g["model"], "expires": g["expires"]}))
    ok("the owner's armed run may start an agent on fable", verdict(a(model="fable"), d, "2026-12-24") is None)
    ok("on its last day too", verdict(a(model="fable"), d, "2026-12-26") is None)
    ok("the day after the grant ends fable is denied again", verdict(a(model="fable"), d, "2026-12-27") is not None)
    ok("the grant opens no other model", verdict(a(model="sonnet"), d, "2026-12-24") is not None)
    ok("the grant opens no other effort", verdict(a(model="fable", effort="high"), d, "2026-12-24") is not None)
    (d / ARMED).write_text(json.dumps({"model": g["model"], "expires": "2026-12-01"}))
    ok("an arming left from an older grant does not count", verdict(a(model="fable"), d, "2026-12-24") is not None)
    (d / OVERRIDE).write_text(json.dumps({**g, "granted_by": "daily"}))
    ok("a grant the owner did not write is no grant", grant(d) is None)
    print("model_guard self-test:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
