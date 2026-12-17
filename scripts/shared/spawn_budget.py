#!/usr/bin/env python3
"""spawn_budget.py: a PreToolUse hook that holds a deck run to its repair budget.

THE OWNER, 2026-12-17: "you keep on making these tiny incremental differences ... it feels like
you're not looking at it architecturally ... I want my total cost to be more like 250." And on
2026-12-16: no run may stop midway or throw its work away for going over cost.

WHAT IT FIXES (measured, Dec 17 deck, session cse_0169DKhgZckMQ2Tb1RL41Kv6). The deck cost $274.81
and $233.89 of it was 140 subagents. 44 were `carousel-slide-artist` and 48 `carousel-slide-critic`,
where the routine's own rule allows 9 initial artists and one repair and one rebuild per frame. Five
separate repair loops (the slide critics, the flow critic, an art director's three-frame review run
four times on one frame, the panel and a gate repair) each spawned their own artists and their own
recheck critics. The prose said "one critic per frame" and "no third round", and the run went past
both, because a rule in a prompt does nothing when the model does it anyway. This hook counts.

THE BUDGET, per session (one nightly run is one session):

  carousel-slide-artist   27   nine first drafts, then 18 repairs across every repair round
  carousel-slide-critic    8   ONE critic per review round scores every frame that changed
                               (BESPOKE.md step 3), and a run has at most five such rounds

A spawn past its budget is DENIED with a message that tells the run to carry on with the frames as
they are: the best version ships and the panel decides. Nothing stops and nothing is thrown away.

THE ONE EXEMPTION. A repair that a HARD gate needs is never capped: a failed factual, render or
legibility gate, a panel hard fail, or an art preflight still at `revise` (which `panel_ready.py`
refuses). The run starts that Agent call's `description` with `hard-fail:` and the hook lets it
through and counts it apart, so a cost cap can never leave a deck unable to ship. Every decision is
logged to `.git/spawn_budget/<session>.json`, which the run record and the cost ledger read.

It never approves anything another rule refused, and it fails open: an unreadable payload, a missing
session id or a crash prints nothing, so a bug here can never stop a nightly run.

    python3 <this file>              (as the hook, payload on stdin)
    python3 <this file> --self-test
    python3 <this file> --report <session_id>
"""
from __future__ import annotations

import json
import os
import re
import sys
import tempfile
from pathlib import Path

BUDGET = {"carousel-slide-artist": 27, "carousel-slide-critic": 8}
EXEMPT = re.compile(r"^\s*hard-fail\s*:", re.I)


def root(env=os.environ) -> Path:
    return Path(env.get("CLAUDE_PROJECT_DIR") or os.getcwd())


def ledger_path(base: Path, session: str) -> Path:
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", session)[:120]
    git = base / ".git"
    folder = (git if git.is_dir() else base / "out" / ".tmp") / "spawn_budget"
    return folder / f"{safe}.json"


def _load(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {"counts": {}, "exempt": {}, "denied": {}, "log": []}


def decide(payload: dict, base: Path) -> str | None:
    """Count this spawn and return a denial reason, or None to let it through."""
    if payload.get("tool_name") not in ("Agent", "Task"):
        return None
    ti = payload.get("tool_input") or {}
    kind = str(ti.get("subagent_type") or "").strip()
    session = str(payload.get("session_id") or "").strip()
    if kind not in BUDGET or not session:
        return None
    desc = str(ti.get("description") or "")
    path = ledger_path(base, session)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = open(path.with_suffix(".lock"), "w")
    try:
        try:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX)
        except (ImportError, OSError):
            pass
        state = _load(path)
        for key in ("counts", "exempt", "denied"):
            state.setdefault(key, {})
        state.setdefault("log", [])
        used = state["counts"].get(kind, 0)
        if EXEMPT.match(desc):
            state["exempt"][kind] = state["exempt"].get(kind, 0) + 1
            verdict, reason = "exempt", None
        elif used >= BUDGET[kind]:
            state["denied"][kind] = state["denied"].get(kind, 0) + 1
            verdict = "denied"
            reason = (
                f"SPAWN BUDGET: this run has used all {BUDGET[kind]} `{kind}` spawns it is allowed "
                "(scripts/shared/spawn_budget.py, owner 2026-12-17: cost per run, about $250 a night for "
                "all four runs). This is not a failure and the run does not stop. Carry on with the "
                "frames as they are: each frame keeps its newest render and critique, the best version "
                "ships, and the panel decides. If a HARD gate needs this repair (a failed factual, render "
                "or legibility gate, a panel hard fail, or art_preflight still at revise), call the Agent "
                "tool again with the same arguments and a description that starts with `hard-fail:` and "
                "names the gate.")
        else:
            state["counts"][kind] = used + 1
            verdict, reason = "allowed", None
        state["log"].append({"kind": kind, "verdict": verdict, "description": desc[:120]})
        tmp = tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, suffix=".tmp")
        with tmp:
            json.dump(state, tmp, indent=1)
        os.replace(tmp.name, path)
        return reason
    finally:
        lock.close()


def main(argv: list[str]) -> int:
    if argv[1:2] == ["--self-test"]:
        return self_test()
    if argv[1:2] == ["--report"] and len(argv) > 2:
        print(json.dumps(_load(ledger_path(root(), argv[2])), indent=1))
        return 0
    try:
        payload = json.loads(sys.stdin.read() or "{}")
        reason = decide(payload if isinstance(payload, dict) else {}, root())
    except Exception:  # fail open: a bug here must never stop a run
        return 0
    if reason:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                 "permissionDecision": "deny",
                                                 "permissionDecisionReason": reason}}))
    return 0


def self_test() -> int:
    fails = []

    def test(name, ok):
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            fails.append(name)

    with tempfile.TemporaryDirectory() as d:
        base = Path(d)
        (base / ".git").mkdir()

        def spawn(kind, desc="Rework slide 03", session="s1", tool="Agent"):
            return decide({"tool_name": tool, "session_id": session,
                           "tool_input": {"subagent_type": kind, "description": desc}}, base)

        test("the first 27 artists are allowed",
             all(spawn("carousel-slide-artist") is None for _ in range(27)))
        r = spawn("carousel-slide-artist")
        test("the 28th artist is denied with a carry-on message",
             bool(r) and "does not stop" in r and "hard-fail:" in r)
        test("a hard-fail repair past the budget still runs",
             spawn("carousel-slide-artist", "hard-fail: qa refused slide 02") is None)
        test("the Task tool name is counted the same way", spawn("carousel-slide-artist", tool="Task") is not None)
        test("another session has its own budget", spawn("carousel-slide-artist", session="s2") is None)
        test("eight critics are allowed and the ninth is denied",
             all(spawn("carousel-slide-critic") is None for _ in range(8))
             and spawn("carousel-slide-critic") is not None)
        test("an uncapped agent type is never counted or denied",
             all(spawn("carousel-scorer") is None for _ in range(40))
             and all(spawn("general-purpose") is None for _ in range(40)))
        test("a non-Agent tool passes", decide({"tool_name": "Bash", "session_id": "s1"}, base) is None)
        test("a payload without a session id passes",
             decide({"tool_name": "Agent", "tool_input": {"subagent_type": "carousel-slide-artist"}}, base) is None)
        state = _load(ledger_path(base, "s1"))
        test("the ledger records counts, exemptions and denials",
             state["counts"]["carousel-slide-artist"] == 27 and state["exempt"]["carousel-slide-artist"] == 1
             and state["denied"]["carousel-slide-artist"] == 2 and state["denied"]["carousel-slide-critic"] == 1)
        test("a session id cannot write outside the ledger folder",
             ledger_path(base, "../../etc/x").parent == base / ".git" / "spawn_budget")
    print(f"{'FAILED' if fails else 'passed'}: spawn_budget self-test")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
