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

It never approves anything. A malformed payload passes through unjudged, so a bug here can never
stop a nightly run, and the pinned files still hold in that case.

    python3 <this file>              (as the hook, payload on stdin)
    python3 <this file> --self-test
"""
from __future__ import annotations

import json
import sys

ALLOWED_MODELS = {"", "opus", "claude-opus-5-5", "inherit"}
ALLOWED_EFFORT = {"", "medium"}


def verdict(payload: dict) -> str | None:
    """Return a denial reason, or None to let the call through."""
    if payload.get("tool_name") not in ("Agent", "Task"):
        return None
    ti = payload.get("tool_input") or {}
    model = str(ti.get("model") or "").strip().lower()
    effort = str(ti.get("effort") or "").strip().lower()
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
    print("model_guard self-test:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
