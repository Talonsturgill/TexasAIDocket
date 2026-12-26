#!/usr/bin/env python3
"""wait_guard.py — a PreToolUse hook on Bash that keeps a helper agent from idling past its cache.

THE OWNER'S GOAL, 2026-12-16: "get through a week of posting without hitting my weekly limits" by
making the systems more efficient. A cost target is never a stop, and this hook stops nothing.

WHAT IT FIXES, measured on the December 17th nightly run (session cse_0169DKhgZckMQ2Tb1RL41Kv6).
A helper agent's prompt cache lives five minutes (its cache writes are all `ephemeral_5m`), while
the main session's lives an hour. The three `velocity-post` agents waited on their own reel renders
with single tool calls that idled 5 to 14 minutes (`sleep 540; cat ...`, `for i in $(seq 1 58); do
...; sleep 10; done`, a foreground `velocity.py timeline`). Forty such waits let the cache expire,
and the next turn re-wrote the whole 150K to 270K context at the cache-write price: 7.7M tokens,
about $38 of the run's $275. A check every four minutes costs one cache read instead, about a
twenty-fifth of that.

WHAT IT DOES. Only for a call made inside a subagent (the payload carries `agent_id` or
`agent_type`), and only when the call is not `run_in_background`, it denies a command that would
hold the agent idle longer than LIMIT seconds:
  - `sleep` literals adding up past LIMIT, counting a `for ... in $(seq ...)` or `{a..b}` loop's
    sleeps once per pass;
  - a `while` or `until` loop that sleeps with no `timeout` of LIMIT or less in front of it;
  - `velocity.py timeline`, `velocity.py reel` or `velocity.py build` in the foreground (SLOW below);
    the first two ran past five minutes in nearly half their calls, and build runs the reel.
A `timeout N` or the Bash tool's own `timeout` is a cap, not a wait, so neither is judged: replayed
against the December 17th run, judging them would have refused hundreds of commands that finished in
seconds.
The denial says how to do the same work: start it with `run_in_background`, then check with a
`sleep 240` (or shorter) and a look at its output, as often as needed. Nothing is skipped and every
render still runs. It never approves anything, and a malformed payload passes through unjudged.

    python3 <this file>              (as the hook, payload on stdin)
    python3 <this file> --self-test
"""
from __future__ import annotations

import json
import re
import sys

LIMIT = 270  # seconds; under the five-minute helper cache with room for the model's own turn

# Measured Dec 17: these two ran past five minutes in 15 of their 33 foreground calls. Other renders
# (deck_reel, motion_plates, video_gate check) finished well inside it nearly every time, so they stay.
# `velocity.py build` runs the reel and every check around it in one call, so it is always long.
SLOW = re.compile(r"velocity\.py\s+(timeline|reel|build)\b(?!.*--help)")

# A slide artist never renders a full motion plate (2026-12-26): about 38 minutes of the whole machine
# for one slide, measured, and nine artists did it at once in every round. It probes, in about a minute.
# Judged in the background too, because the machine is what it takes, not the artist's turn.
PLATES = re.compile(r"python[0-9.]*\s+(?:\S*/)?motion_plates\.py\b(?![^;&|\n]*--(?:probe|help))")

UNIT = {"": 1, "s": 1, "m": 60, "h": 3600}
SLEEP = re.compile(r"\bsleep\s+(\d+(?:\.\d+)?)([smh]?)\b")
FOR_SEQ = re.compile(
    r"\bfor\s+\w+\s+in\s+(?:\$\(\s*seq\s+(?:(-?\d+)\s+)?(?:(-?\d+)\s+)?(-?\d+)\s*\)|\{(-?\d+)\.\.(-?\d+)\})"
    r"\s*;?\s*do\b(.*?)\bdone\b", re.S)
OPEN_LOOP = re.compile(r"\b(while|until)\b(.*?)\bdo\b(.*?)\bdone\b", re.S)
TIMEOUT = re.compile(r"\btimeout\s+(?:-\S+\s+)*(\d+(?:\.\d+)?)([smh]?)\b")
# scripts/shared/wait_for.py blocks until files land, up to --timeout seconds (540 by default).
# That is right for the main session, whose cache lives an hour, and too long for a helper.
WAIT_FOR = re.compile(r"\bwait_for\.py\b(?![^;&|]*--(?:help|self-test))([^;&|]*)")
WAIT_FOR_T = re.compile(r"--timeout[\s=]+(\d+(?:\.\d+)?)")

HOW = ("Start the long step with the Bash tool's `run_in_background: true`, then check on it with a "
       "separate call such as `sleep 240; tail -5 <its output file>`, as many times as it needs. "
       "Each check keeps your cached context warm for a cache read, where an idle stretch over five "
       "minutes makes your next turn re-pay your whole context at the cache-write price (measured "
       "Dec 17: about $38 in one night). Nothing is skipped: the step still runs to the end.")


def _secs(num: str, unit: str) -> float:
    return float(num) * UNIT.get(unit or "", 1)


def _sleeps(text: str) -> float:
    return sum(_secs(n, u) for n, u in SLEEP.findall(text))


def idle_seconds(cmd: str) -> float:
    """Upper bound on the seconds a command spends in explicit sleeps (inf for an open loop)."""
    total = 0.0
    rest = cmd
    for m in FOR_SEQ.finditer(cmd):
        nums = [x for x in m.group(1, 2, 3) if x is not None]
        if m.group(4) is not None:
            first, last = int(m.group(4)), int(m.group(5))
        elif len(nums) == 1:
            first, last = 1, int(nums[0])
        elif len(nums) == 2:
            first, last = int(nums[0]), int(nums[1])
        else:
            first, last = int(nums[0]), int(nums[2])
        passes = max(0, last - first + 1)
        total += passes * _sleeps(m.group(6))
        rest = rest.replace(m.group(0), " ")
    for m in OPEN_LOOP.finditer(rest):
        body = m.group(2) + " " + m.group(3)
        if _sleeps(body) > 0:
            before = rest[:m.start()]
            t = TIMEOUT.findall(before)
            bound = min((_secs(n, u) for n, u in t), default=None)
            total += float("inf") if bound is None else bound
            rest = rest.replace(m.group(0), " ")
    for m in WAIT_FOR.finditer(rest):
        t = WAIT_FOR_T.search(m.group(1))
        total += float(t.group(1)) if t else 540.0
    return total + _sleeps(rest)


def verdict(payload: dict) -> str | None:
    """Return a denial reason, or None to let the call through."""
    if payload.get("tool_name") != "Bash":
        return None
    if not (payload.get("agent_id") or payload.get("agent_type")):
        return None  # the main session's cache lives an hour
    ti = payload.get("tool_input") or {}
    cmd = str(ti.get("command") or "")
    if payload.get("agent_type") == "carousel-slide-artist" and PLATES.search(cmd):
        return ("PLATE GUARD: a slide artist never renders the full motion plate, it takes the whole machine "
                "for many minutes and starves the other artists' renders. Run the same command with "
                "`--probe` in place of `--strict`: three frames, about a minute, and it says whether the rig "
                "moves. The run renders and measures every plate once, in Phase 19b.")
    if ti.get("run_in_background") is True:
        return None
    idle = idle_seconds(cmd)
    if idle > LIMIT:
        shown = "an open-ended loop" if idle == float("inf") else f"about {int(idle)} seconds"
        return (f"WAIT GUARD: this command would sit idle for {shown}, longer than {LIMIT} seconds. "
                + HOW)
    if SLOW.search(cmd):
        return "WAIT GUARD: this render runs for several minutes in the foreground. " + HOW
    return None


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except (ValueError, OSError):
        return 0
    try:
        reason = verdict(payload if isinstance(payload, dict) else {})
    except Exception:  # never let a bug here stop a run
        return 0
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

    def b(cmd, sub=True, **ti):
        p = {"tool_name": "Bash", "tool_input": dict(command=cmd, **ti)}
        if sub:
            p["agent_id"] = "a1"
            p["agent_type"] = "velocity-post"
        return verdict(p)

    def artist(cmd, kind="carousel-slide-artist", **ti):
        return verdict({"tool_name": "Bash", "agent_id": "a1", "agent_type": kind,
                        "tool_input": dict(command=cmd, **ti)})

    plate = "python3 scripts/carousel/motion_plates.py s/slide-03.html --out-dir r/plate"
    ok("a slide artist's strict plate is denied", artist(plate + " --strict") is not None)
    ok("...in the background too", artist(plate, run_in_background=True) is not None)
    ok("a slide artist's probe passes", artist(plate + " --probe") is None)
    ok("a slide artist reading the script passes", artist("grep -n probe scripts/carousel/motion_plates.py") is None)
    ok("a velocity agent's plates pass", artist(plate, "velocity-post") is None)
    ok("the main session's plates pass",
       verdict({"tool_name": "Bash", "tool_input": {"command": plate + " --strict"}}) is None)

    # The December 17th waits, as the run wrote them.
    ok("sleep 540 in a helper is denied", b("sleep 540; cat out/velocity/x/src/reel.ex") is not None)
    ok("a 58-pass poll of 10s is denied",
       b("for i in $(seq 1 58); do [ -s f ] && break; sleep 10; done") is not None)
    ok("sleep 30 then 55 passes of 10s is denied",
       b("sleep 30; for i in $(seq 1 55); do grep -q PIN f && break; sleep 10; done") is not None)
    ok("an open while loop with sleep is denied",
       b("while ! test -s f; do sleep 15; done") is not None)
    ok("a foreground velocity timeline is denied",
       b("cd /x && python3 scripts/velocity/velocity.py timeline --copy a") is not None)
    ok("a foreground velocity reel is denied",
       b("python3 scripts/velocity/velocity.py reel out/velocity/x") is not None)
    ok("a foreground velocity build is denied",
       b("python3 scripts/velocity/velocity.py build out/velocity/x") is not None)
    ok("a backgrounded velocity build passes",
       b("python3 scripts/velocity/velocity.py build out/velocity/x", run_in_background=True) is None)
    ok("velocity stills and scene-plan run in the foreground",
       b("python3 scripts/velocity/velocity.py stills out/velocity/x --sheet") is None
       and b("python3 scripts/velocity/velocity.py scene-plan out/velocity/x") is None)
    ok("sleep 15m is denied", b("sleep 15m") is not None)
    ok("wait_for.py at its default 540 seconds is denied in a helper",
       b("python3 scripts/shared/wait_for.py out/a.json") is not None)
    ok("wait_for.py --timeout 600 is denied in a helper",
       b("python3 scripts/shared/wait_for.py out/a.json --timeout 600") is not None)
    # What it must let through.
    ok("wait_for.py --timeout 240 passes in a helper",
       b("python3 scripts/shared/wait_for.py out/a.json --timeout 240") is None)
    ok("wait_for.py at 540 passes in the main session",
       b("python3 scripts/shared/wait_for.py out/a.json --timeout 540", sub=False) is None)
    ok("sleep 240 then a look passes", b("sleep 240; tail -5 out.log") is None)
    ok("a 24-pass poll of 10s passes", b("for i in $(seq 1 24); do sleep 10; done") is None)
    ok("a brace loop of 20 x 10s passes", b("for i in {1..20}; do sleep 10; done") is None)
    ok("a while loop under timeout 240 passes",
       b("timeout 240 bash -c 'while ! test -s f; do sleep 5; done'") is None)
    ok("a backgrounded render passes",
       b("python3 scripts/velocity/velocity.py reel a", run_in_background=True) is None)
    ok("a long sleep in the main session passes", b("sleep 540", sub=False) is None)
    ok("a timeout cap alone passes", b("timeout 900 python3 scripts/video_gate.py check a") is None)
    ok("a long tool timeout alone passes", b("python3 x.py", timeout=600000) is None)
    ok("velocity reel --help passes", b("python3 scripts/velocity/velocity.py reel --help") is None)
    ok("an ordinary command passes", b("python3 scripts/velocity/velocity.py plan") is None)
    ok("another tool passes", verdict({"tool_name": "Read", "agent_id": "a",
                                       "tool_input": {"command": "sleep 900"}}) is None)
    ok("an empty payload passes", verdict({}) is None)
    print("wait_guard self-test:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
