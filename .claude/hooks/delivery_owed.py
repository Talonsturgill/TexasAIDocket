#!/usr/bin/env python3
"""delivery_owed.py: the nightly run can't end while its released deck is undelivered.

The owner, December 16th, 2026: "I need for Texas to not skip its reel." The December 15th run
merged the Kodiak deck, wrote the Gmail draft and stopped, saying delivery was "more than this run
has left". The prompt said the run ends after the draft, and nothing in code disagreed. This is the
Stop hook that disagrees.

When Claude Code is about to end the turn of an UNATTENDED nightly run (no_stall.verdict, and the
run id `docket-<date>` that wake writes to out/paid/RUN_ID), it asks scripts/deck_delivery.py
whether a released deck is owed. If one is, the stop is refused with the reason, and the run goes
back to PHASE 19b. It refuses at most MAX_BLOCKS times per run, so a platform that is truly down
can't hold a session open forever; past that the stop goes through and `paid_outputs.py verify`
still reports what is owed.

It never acts in a person's session, never in another routine (Machine Fix, Videos), and it FAILS
OPEN: any error, an unreadable state included, prints nothing and the stop goes through.

    delivery_owed.py            the hook (stdin: the Stop event JSON)
    delivery_owed.py --self-test
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
MAX_BLOCKS = 3
MAX_VELOCITY_BLOCKS = 3
sys.path.insert(0, str(HERE))
import no_stall  # noqa: E402


def run_id(root: Path) -> str:
    try:
        return (root / "out" / "paid" / "RUN_ID").read_text(encoding="utf-8").strip()
    except OSError:
        return ""


def _count(path: Path) -> int:
    try:
        return int(path.read_text().strip() or 0)
    except (OSError, ValueError):
        return 0


def _bump(path: Path, n: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(str(n + 1))


def decide(event: dict, env, root: Path, check, vcheck=None) -> dict | None:
    """The Stop answer, or None to let the stop go through. `check()` returns (code, result) for
    the deck; `vcheck()` returns velocity.owed's dict for tonight's three velocity posts."""
    unattended, _ = no_stall.verdict(event, env)
    if not unattended:
        return None
    rid = run_id(root)
    if not rid.startswith("docket-"):
        return None
    count_file = root / "out" / "paid" / "deck_stop_blocks"
    blocks = _count(count_file)
    if blocks < MAX_BLOCKS:
        try:
            code, res = check()
        except Exception:  # noqa: BLE001  FAILS OPEN
            code, res = 0, {}
        if code == 5 and res.get("refused"):
            _bump(count_file, blocks)
            return {"decision": "block",
                    "reason": res["why"] + f" (Stop refused {blocks + 1} of {MAX_BLOCKS}: the run does not end "
                              "while a released deck is undelivered. Deliver it, then run "
                              "`python3 scripts/deck_delivery.py owed` until it exits 0, then the "
                              "Velocity lane, then Phase 20.)"}
    # Owner, December 16th, 2026 (voice): the three velocity posts live inside this routine, not
    # in a routine of their own. The December 15th run ended before the lane. The stop is refused while
    # any of tonight's three editions has no delivery claim.
    if vcheck is None:
        return None
    vfile = root / "out" / "paid" / "velocity_stop_blocks"
    vblocks = _count(vfile)
    if vblocks >= MAX_VELOCITY_BLOCKS:
        return None
    try:
        vres = vcheck()
    except Exception:  # noqa: BLE001  FAILS OPEN
        return None
    if not isinstance(vres, dict) or not vres.get("refused"):
        return None
    _bump(vfile, vblocks)
    return {"decision": "block",
            "reason": str(vres.get("why") or "VELOCITY OWED.") +
                      f" (Stop refused {vblocks + 1} of {MAX_VELOCITY_BLOCKS}: the run does not end while "
                      f"{', '.join(vres.get('missing') or [])} have no delivery claim. Run the Velocity lane "
                      "now, one agent per post, then `python3 scripts/velocity/velocity.py owed` until it "
                      "exits 0, then Phase 20.)"}


def handle(raw: str, env) -> str:
    try:
        event = json.loads(raw) if raw and raw.strip() else {}
        if not isinstance(event, dict):
            return ""
        root = Path(env.get("CLAUDE_PROJECT_DIR") or REPO)
        sys.path.insert(0, str(root / "scripts"))
        import deck_delivery

        def vcheck():
            sys.path.insert(0, str(root / "scripts" / "velocity"))
            import velocity
            return velocity.owed_now()

        out = decide(event, env, root, lambda: deck_delivery.check(root=root), vcheck)
        return json.dumps(out) if out else ""
    except Exception:  # noqa: BLE001  FAILS OPEN
        return ""


def self_test() -> int:
    import tempfile
    fails: list[str] = []

    def ok(label: str, cond: bool) -> None:
        print(("ok   " if cond else "FAIL ") + label)
        if not cond:
            fails.append(label)

    owed = lambda: (5, {"refused": True, "why": "DECK DELIVERY OWED. 2026-12-15 ..."})  # noqa: E731
    clear = lambda: (0, {"refused": False})  # noqa: E731
    unread = lambda: (6, {"refused": True, "why": "could not read"})  # noqa: E731
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        un = {"TXDOCKET_UNATTENDED": "1", "CLAUDE_PROJECT_DIR": t}
        att = {"TXDOCKET_UNATTENDED": "0", "CLAUDE_PROJECT_DIR": t}
        ok("no run id: another routine or a person's session is left alone",
           decide({}, un, root, owed) is None)
        (root / "out" / "paid").mkdir(parents=True)
        (root / "out" / "paid" / "RUN_ID").write_text("docket-2026-12-15\n")
        ok("an attended session is never held", decide({}, att, root, owed) is None)
        got = decide({}, un, root, owed)
        ok("the December 15th stop, deck merged and undelivered, is refused",
           got is not None and got["decision"] == "block" and "DECK DELIVERY OWED" in got["reason"])
        ok("a delivered night stops", decide({}, un, root, clear) is None)
        ok("an unreadable state fails open", decide({}, un, root, unread) is None)
        decide({}, un, root, owed)
        decide({}, un, root, owed)
        ok(f"after {MAX_BLOCKS} refusals the stop goes through", decide({}, un, root, owed) is None)
        ok("garbage input fails open", handle("{not json", un) == "")
    vowed = lambda: {"refused": True, "missing": ["velocity-2026-12-17-1"], "why": "velocity short: 2 of 3."}  # noqa: E731
    vclear = lambda: {"refused": False, "missing": []}  # noqa: E731
    def vboom():
        raise RuntimeError("state branch unreachable")
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        un = {"TXDOCKET_UNATTENDED": "1", "CLAUDE_PROJECT_DIR": t}
        att = {"TXDOCKET_UNATTENDED": "0", "CLAUDE_PROJECT_DIR": t}
        (root / "out" / "paid").mkdir(parents=True)
        (root / "out" / "paid" / "RUN_ID").write_text("docket-2026-12-16\n")
        got = decide({}, un, root, clear, vowed)
        ok("deck delivered, velocity owed: the stop is refused",
           got is not None and got["decision"] == "block" and "velocity-2026-12-17-1" in got["reason"])
        got = decide({}, un, root, owed, vowed)
        ok("deck owed comes first", got is not None and "DECK DELIVERY OWED" in got["reason"])
        ok("both delivered: the stop goes through", decide({}, un, root, clear, vclear) is None)
        ok("an attended session is never held for velocity", decide({}, att, root, clear, vowed) is None)
        ok("a velocity check that raises fails open", decide({}, un, root, clear, vboom) is None)
        decide({}, un, root, clear, vowed)
        decide({}, un, root, clear, vowed)
        ok(f"after {MAX_VELOCITY_BLOCKS} velocity refusals the stop goes through",
           decide({}, un, root, clear, vowed) is None)
        (root / "out" / "paid" / "RUN_ID").write_text("videos-2026-12-16\n")
        ok("another routine is never held for velocity", decide({}, un, root, clear, vowed) is None)
    settings = json.loads((REPO / ".claude" / "settings.json").read_text())
    stops = [h.get("command", "") for g in settings.get("hooks", {}).get("Stop", []) for h in g.get("hooks", [])]
    ok("settings.json registers this hook on Stop", any("delivery_owed.py" in c for c in stops))
    print(f"delivery_owed self-test: {'FAIL ' + str(len(fails)) if fails else 'all passed'}")
    return 1 if fails else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv[1:]:
        sys.exit(self_test())
    sys.stdout.write(handle(sys.stdin.read(), os.environ))
