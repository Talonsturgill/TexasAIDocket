#!/usr/bin/env python3
"""wait_for.py: block until files exist (or a log ends with a marker), in one tool call.

WHY, measured on the December 17th, 2026 nightly run (session cse_0169DKhgZckMQ2Tb1RL41Kv6). The
main session waited on its background agents with short polls, `sleep 60; ls ...` and the like,
because the Bash tool stops a foreground call after two minutes unless it is given a longer
timeout. That was 183 of its 638 calls, about $11.39 at list price, each one re-reading a context
of about 190K tokens. The main session's cache lives an hour, so one call that blocks for up to
nine minutes costs the same cache read as one that blocks for one, and the waiting takes a third
to a fifth of the calls.

    python3 scripts/shared/wait_for.py PATH [PATH ...] [--any] [--timeout 540] [--marker TEXT]

It returns as soon as every PATH exists (or any one, with --any), or a PATH that is a log ends
with a line containing --marker (for example "BUILD DONE"). A directory PATH ending in /*.png or
any other glob waits for at least one match. On timeout it exits 1 and prints which are still
missing, so the caller decides the next step; it never kills, skips or retries anything. Give
the Bash tool a timeout above --timeout (600000 ms for the default).

Exit 0: all present. Exit 1: timed out. Exit 2: bad arguments.

    python3 scripts/shared/wait_for.py --self-test
"""
from __future__ import annotations

import argparse
import glob
import sys
import tempfile
import threading
import time
from pathlib import Path

STEP = 5.0


def present(path: str, marker: str | None) -> bool:
    if any(ch in path for ch in "*?["):
        return bool(glob.glob(path))
    p = Path(path)
    if not p.exists():
        return False
    if marker and p.is_file():
        try:
            tail = p.read_text(errors="replace").splitlines()[-5:]
        except OSError:
            return False
        return any(marker in line for line in tail)
    return True


def wait(paths: list[str], any_one: bool, timeout: float, marker: str | None, step: float = STEP) -> tuple[int, list[str], float]:
    start = time.monotonic()
    while True:
        missing = [p for p in paths if not present(p, marker)]
        done = len(missing) < len(paths) if any_one else not missing
        waited = time.monotonic() - start
        if done:
            return 0, missing, waited
        if waited >= timeout:
            return 1, missing, waited
        time.sleep(min(step, max(0.05, timeout - waited)))


def self_test() -> int:
    fails = []

    def ok(label, cond):
        print(("ok   " if cond else "FAIL ") + label)
        if not cond:
            fails.append(label)

    with tempfile.TemporaryDirectory() as tmp:
        a, b = f"{tmp}/a.json", f"{tmp}/b.json"
        Path(a).write_text("{}")
        code, missing, _ = wait([a, b], False, 0.2, None, 0.05)
        ok("times out and names what is missing", code == 1 and missing == [b])
        code, _, _ = wait([a, b], True, 0.2, None, 0.05)
        ok("--any returns once one is there", code == 0)
        threading.Timer(0.15, lambda: Path(b).write_text("{}")).start()
        code, missing, waited = wait([a, b], False, 3, None, 0.05)
        ok("returns as soon as the last file lands", code == 0 and not missing and waited < 2)
        log = f"{tmp}/build.log"
        Path(log).write_text("step 1\nstep 2\n")
        code, _, _ = wait([log], False, 0.2, "BUILD DONE", 0.05)
        ok("a log without its marker is still waited on", code == 1)
        Path(log).write_text("step 1\nBUILD DONE 0\n")
        code, _, _ = wait([log], False, 0.2, "BUILD DONE", 0.05)
        ok("a log ending with its marker is done", code == 0)
        Path(f"{tmp}/frames").mkdir()
        code, _, _ = wait([f"{tmp}/frames/*.png"], False, 0.2, None, 0.05)
        ok("a glob with no match waits", code == 1)
        Path(f"{tmp}/frames/slide-01.png").write_bytes(b"x")
        code, _, _ = wait([f"{tmp}/frames/*.png"], False, 0.2, None, 0.05)
        ok("a glob with a match is done", code == 0)
    print("wait_for self-test: " + ("PASS" if not fails else f"{len(fails)} failure(s)"))
    return 0 if not fails else 1


def main() -> int:
    if "--self-test" in sys.argv[1:]:
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--any", action="store_true", help="return when any one is present")
    ap.add_argument("--timeout", type=float, default=540, help="seconds, default 540")
    ap.add_argument("--marker", help="a file PATH counts only once one of its last lines contains this")
    a = ap.parse_args()
    if a.timeout <= 0:
        print("wait_for: --timeout must be positive", file=sys.stderr)
        return 2
    code, missing, waited = wait(a.paths, a.any, a.timeout, a.marker)
    have = [p for p in a.paths if p not in missing]
    print(f"wait_for: {'done' if code == 0 else 'timed out'} after {waited:.0f}s; "
          f"present {len(have)}/{len(a.paths)}" + (f"; missing: {', '.join(missing)[:600]}" if missing else ""))
    return code


if __name__ == "__main__":
    sys.exit(main())
