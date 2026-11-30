#!/usr/bin/env python3
"""accent_spine.py: the bespoke deck's accent carries ONE meaning, and every slide brief carries it.

    python3 scripts/carousel/accent_spine.py --run out/<date>     exit 0 when the spine's accent holds
    python3 scripts/carousel/accent_spine.py --self-test          replays the defect and must see it fail

WHY (weekly machine pass 2026-11-29, queue accent-meaning-drifts-across-bespoke-frames, repeat 2: nos. 81, 85
and 90). On a bespoke deck nine artists work in parallel and the accent's meaning is the one thing in the spine
that tells each of them what the accent may touch (knowledge/carousel/BESPOKE.md, "the accent's one meaning").
No. 90 wrote its meaning as two: "a figure measured or printed for Horizon itself, or the route of the work it is
named for". The artists drew both halves. Every panel judge in rounds 2 and 3 charged lime with two meanings, the
flood route on frames 1, 2 and 9 and the measured value on 5, 6 and 8, which are exactly the two sides of that
"or". `accent.json` was written every run since November 14th and nothing read it.

WHAT IT CHECKS, for runs dated after SINCE that have a `briefs/` directory (the bespoke route):
  1. `accent.json` exists and carries a `meaning`.
  2. The meaning is one meaning: the word "or" never joins alternatives in it. Measured on every shipped
     accent.json, 2026-11-15 to 2026-11-29: only no. 90's contains the word, so the rule fails the one deck whose
     judges charged two meanings from the declaration and none of the twelve others.
  3. Every brief carries the meaning, word for word, so an artist reads the same one its neighbours do.

WHAT IT CAN'T SEE, said so nobody trusts it for more. Nos. 81 and 85 declared one meaning each ("what the
satellite read", "The AI tool within reach, and nothing else.") and still drifted, because an artist used the
accent's hue on an incidental object. That is a judgement about what a pixel stands for, which belongs to the
slide critic. A brief line asking the critic to check it is a proposal (.claude/agents, UPGRADE_BACKLOG
2026-11-29).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SINCE = "2026-11-29"   # the pass that wrote this; shipped decks are never failed retroactively
OR_RE = re.compile(r"\bor\b", re.IGNORECASE)


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def meaning_problems(accent: dict | None) -> list[str]:
    if not isinstance(accent, dict):
        return ["accent.json is missing or not an object, so the spine names no accent meaning"]
    meaning = accent.get("meaning")
    if not isinstance(meaning, str) or not meaning.strip():
        return ["accent.json carries no `meaning`, so nine artists each decide what the accent marks"]
    if OR_RE.search(meaning):
        return [f"accent.json's meaning {meaning!r} joins alternatives with 'or', which is two meanings, and nine "
                "artists will draw both (no. 90: every judge charged lime with two). Choose the one the story "
                "turns on and give the other thing a neutral hue"]
    return []


def brief_problems(briefs: Path, meaning: str) -> list[str]:
    want, out = _norm(meaning), []
    for f in sorted(briefs.glob("slide-*.md")):
        if f.name.count(".") > 1:      # slide-NN.concepts.md and the like are the artist's notes, not the brief
            continue
        if want not in _norm(f.read_text(encoding="utf-8", errors="replace")):
            out.append(f"briefs/{f.name} does not carry the accent's meaning word for word, so its artist reads a "
                       "different spine from its neighbours")
    return out


def check(base: Path, dated: bool = True) -> list[str]:
    briefs = base / "briefs"
    if not briefs.is_dir():
        return []
    if dated and not (re.fullmatch(r"\d{4}-\d{2}-\d{2}", base.name) and base.name > SINCE):
        return []
    path = base / "accent.json"
    try:
        accent = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    except ValueError as exc:
        return [f"accent.json is unreadable ({exc})"]
    problems = meaning_problems(accent)
    if problems:
        return problems
    return brief_problems(briefs, accent["meaning"])


def self_test() -> int:
    bad = 0

    def test(label, ok):
        nonlocal bad
        print(("ok   " if ok else "FAIL ") + label)
        bad += not ok

    no90 = {"hex": "#a3e635", "name": "lime",
            "meaning": "a figure measured or printed for Horizon itself, or the route of the work it is named for"}
    test("no. 90's two-meaning declaration is refused", bool(meaning_problems(no90)))
    # Every shipped accent.json, read where it exists: only the one with two meanings fails.
    shipped = sorted((ROOT / "runs/carousel").glob("2026-1*/accent.json"))
    failing = [p.parent.name for p in shipped
               if json.loads(p.read_text()).get("meaning") and meaning_problems(json.loads(p.read_text()))]
    if shipped:
        test(f"of {len(shipped)} shipped declarations only no. 90's (2026-11-29) is refused, got {failing}",
             failing == ["2026-11-29"])
    test("a single meaning passes", not meaning_problems({"meaning": "The AI tool within reach, and nothing else."}))
    test("a missing meaning is refused", bool(meaning_problems({"hex": "#e0956a"})))
    test("'order' and 'for' are not the word or", not meaning_problems({"meaning": "the order the court set for Travis"}))
    with tempfile.TemporaryDirectory() as d:
        base = Path(d) / "2026-11-30"
        (base / "briefs").mkdir(parents=True)
        one = "what the software puts out"
        (base / "accent.json").write_text(json.dumps({"hex": "#e0956a", "meaning": one}))
        for n in (1, 2):
            (base / "briefs" / f"slide-{n:02d}.md").write_text(f"- accent meaning: {one.upper()}\n")
        (base / "briefs" / "slide-01.concepts.md").write_text("notes")
        test("a deck whose every brief carries its one meaning passes", not check(base))
        (base / "briefs" / "slide-02.md").write_text("- accent meaning: the route of the work\n")
        test("a brief carrying another meaning is refused", any("slide-02.md" in p for p in check(base)))
        (base / "accent.json").write_text(json.dumps(no90))
        test("no. 90's declaration on a run after SINCE fails the check", bool(check(base)))
        old = Path(d) / SINCE
        (old / "briefs").mkdir(parents=True)
        (old / "accent.json").write_text(json.dumps(no90))
        test("a run dated on or before SINCE is never failed", not check(old))
        test("a run with no briefs directory is not bespoke and is not read", not check(Path(d) / "nothing"))
        # WIRED: panel_ready refuses the round on the same record, through its own entry point.
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import inspect
        import panel_ready
        test("panel_ready.check_accent_spine refuses no. 90's declaration", bool(panel_ready.check_accent_spine(base)))
        test("panel_ready.run groups the accent spine before a round is scored",
             "check_accent_spine(base)" in inspect.getsource(panel_ready.run))
    print("self-test: " + ("ok" if not bad else f"{bad} case(s) failed"))
    return int(bool(bad))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", type=Path)
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.run:
        ap.error("give --run out/<date>")
    problems = check(a.run)
    for p in problems:
        print("FAIL " + p)
    if not problems:
        print("accent spine: one meaning, carried by every brief (or not a bespoke run after " + SINCE + ")")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main())
