#!/usr/bin/env python3
"""The daily routine is one file to read at wake and named parts the run opens when it needs them.

WHY IT IS SPLIT (2026-12-17). `prompts/daily_routine.md` had grown to 4,158 lines and 303,719
bytes. On the December 16th deck run the main session read it in 60 pieces with `sed -n` and
`grep '^#'`, about 140K tokens across the night, re-read a quarter of what it had already read,
and carried all of it for the rest of the run (measured from the run's usage records). The
text did not change: every section was moved WORD FOR WORD into a part file, and the routine
keeps a one-line PART marker in its place that says when to open the part.

    prompts/daily_routine.md                 read at wake: the startup preflight, ROLE, the
                                             non-negotiables, CONTEXT, RUN STATE, PHASE 0, the
                                             failure protocol and the success criteria
    prompts/daily_routine.<part>.md          each opened with the Read tool where its marker says

THE WHOLE ROUTINE IS STILL ONE TEXT TO EVERY CHECK. `read_routine()` puts each part back where
its marker stands, byte for byte. Every gate that reads the routine reads it through here, so a
rule that moved into a part is still enforced exactly where it was, and a check that once proved
a phrase was in the routine still proves it.

    python3 scripts/shared/routine_parts.py --check       markers resolve, every part is used once
    python3 scripts/shared/routine_parts.py --self-test
    python3 scripts/shared/routine_parts.py assemble      print the whole routine
"""
from __future__ import annotations

import re
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ROUTINE_REL = "prompts/daily_routine.md"
PART_GLOB = "daily_routine.*.md"
MARKER = re.compile(r"^> \*\*PART: open `(prompts/daily_routine\.[a-z0-9][a-z0-9-]*\.md)` with the "
                    r"Read tool and read it in full\b[^\n]*$", re.M)


def markers(core: str) -> list[str]:
    return MARKER.findall(core)


def assemble(core: str, root: Path = REPO_ROOT) -> str:
    """The routine with every PART marker line replaced by that part's text."""
    def put(m: re.Match) -> str:
        part = root / m.group(1)
        if not part.exists():
            raise FileNotFoundError(f"{ROUTINE_REL} names {m.group(1)}, which does not exist")
        text = part.read_text(encoding="utf-8")
        return text[:-1] if text.endswith("\n") else text
    return MARKER.sub(put, core)


def read_routine(root: Path = REPO_ROOT) -> str:
    """The whole daily routine as one text, the way every check reads it."""
    core = (root / ROUTINE_REL).read_text(encoding="utf-8")
    return assemble(core, root)


def problems(root: Path = REPO_ROOT) -> list[str]:
    core_path = root / ROUTINE_REL
    if not core_path.exists():
        return [f"{ROUTINE_REL} is missing"]
    core = core_path.read_text(encoding="utf-8")
    named = markers(core)
    out = []
    for rel in sorted({r for r in named if named.count(r) > 1}):
        out.append(f"{rel} is named by more than one PART marker")
    for rel in named:
        p = root / rel
        if not p.exists():
            out.append(f"{ROUTINE_REL} names {rel}, which does not exist")
            continue
        text = p.read_text(encoding="utf-8")
        if not text.strip():
            out.append(f"{rel} is empty")
        if markers(text):
            out.append(f"{rel} carries a PART marker; parts are one level deep")
    on_disk = {f"prompts/{p.name}" for p in (root / "prompts").glob(PART_GLOB)}
    for rel in sorted(on_disk - set(named)):
        out.append(f"{rel} is a routine part no PART marker opens, so the run never reads it")
    return out


def self_test() -> int:
    checks = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "prompts").mkdir()
        whole = "# R\n\nwake\n\n## PHASE 1\n\nrule one\n\n## PHASE 2\n\nrule two\n"
        (root / "prompts/daily_routine.p1.md").write_text("## PHASE 1\n\nrule one\n\n")
        (root / "prompts/daily_routine.p2.md").write_text("## PHASE 2\n\nrule two\n")
        core = ("# R\n\nwake\n\n"
                "> **PART: open `prompts/daily_routine.p1.md` with the Read tool and read it in full when you reach PHASE 1.**\n"
                "> **PART: open `prompts/daily_routine.p2.md` with the Read tool and read it in full when you reach PHASE 2.**\n")
        (root / ROUTINE_REL).write_text(core)
        checks.append(("assembly is byte for byte the whole routine", read_routine(root) == whole))
        checks.append(("a clean split has no problems", problems(root) == []))
        (root / "prompts/daily_routine.p3.md").write_text("## PHASE 3\n\nrule three\n")
        checks.append(("a part no marker opens is caught",
                       any("p3" in p and "never reads" in p for p in problems(root))))
        (root / "prompts/daily_routine.p3.md").unlink()
        (root / "prompts/daily_routine.p2.md").unlink()
        checks.append(("a marker naming a missing part is caught",
                       any("does not exist" in p for p in problems(root))))
        try:
            read_routine(root)
            checks.append(("assembly refuses a missing part", False))
        except FileNotFoundError:
            checks.append(("assembly refuses a missing part", True))
        (root / "prompts/daily_routine.p2.md").write_text(
            "> **PART: open `prompts/daily_routine.p1.md` with the Read tool and read it in full now.**\n")
        checks.append(("a nested marker is caught", any("one level" in p for p in problems(root))))
        (root / ROUTINE_REL).write_text("# R\n\nno parts at all\n")
        for p in (root / "prompts").glob(PART_GLOB):
            p.unlink()
        checks.append(("an unsplit routine reads as itself",
                       read_routine(root) == "# R\n\nno parts at all\n" and problems(root) == []))
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    return 1 if bad else 0


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
    if argv[:1] == ["assemble"]:
        sys.stdout.write(read_routine())
        return 0
    found = problems()
    for p in found:
        print("FAIL " + p)
    if not found:
        n = len(markers((REPO_ROOT / ROUTINE_REL).read_text(encoding="utf-8")))
        print(f"ok   {ROUTINE_REL} opens {n} part(s), every one present and used once")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
