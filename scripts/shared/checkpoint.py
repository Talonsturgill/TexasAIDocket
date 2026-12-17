#!/usr/bin/env python3
"""Save the nightly run's work to GitHub as it goes, so a run that dies keeps what it made.

The owner, December 17th, 2026: "I definitely don't want any runs to like fail in the middle
because they go over the cost and then just delete my whole run and I lose everything, because
that's happened before too." The run's working files live in `out/<date>/`, which `.gitignore`
keeps out of every commit, and the branch is pushed only at Phase 16. A run that stops before
then (a usage limit, a reclaimed container) loses every render, voice take and review it paid for.

  save <date> [--phase NAME]   commit out/<date>/ and runs/carousel/<date>/ onto the branch
                               wip/deck-<date> with a private index and push it. The working tree,
                               the run's index and the run's own branch are never touched. Never
                               fails the run: a push that can't land is reported and the run goes on.
  restore <date>               bring a saved wip/deck-<date> back into the working tree, writing only
                               files that are missing, so a rerun of a killed night picks up where it
                               stopped. Nothing saved means nothing to do.
  done <date>                  delete wip/deck-<date> once the run has finished.
  --self-test                  prove save, restore and done against a throwaway local remote.

Cost is never a reason to stop a run here. This file only keeps work; it ends nothing.
"""
from __future__ import annotations

import datetime as dt
import os
import subprocess
import sys
import tempfile
from pathlib import Path

PREFIX = "wip/deck-"
# GitHub refuses a blob over 100 MB. A file that large is reported and left to the run's own copy.
MAX_BYTES = int(os.environ.get("CHECKPOINT_MAX_BYTES", 95 * 1024 * 1024))
SKIP_DIRS = {"node_modules", "__pycache__", ".cache"}
IDENTITY = {
    "GIT_AUTHOR_NAME": "Talon Sturgill", "GIT_AUTHOR_EMAIL": "Talon.sturgill@gmail.com",
    "GIT_COMMITTER_NAME": "Talon Sturgill", "GIT_COMMITTER_EMAIL": "Talon.sturgill@gmail.com",
}


def _root() -> Path:
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return Path(out.stdout.strip()) if out.returncode == 0 else Path.cwd()


def _git(root: Path, *args: str, env: dict | None = None, check: bool = True,
         stdin: str | None = None) -> str:
    out = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True,
                         env={**os.environ, **(env or {})}, input=stdin, check=False)
    if check and out.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {out.stderr.strip()[:300]}")
    return out.stdout.strip()


def _ref(date: str) -> str:
    dt.date.fromisoformat(date)
    return f"refs/heads/{PREFIX}{date}"


def _tip(root: Path, ref: str) -> str:
    line = _git(root, "ls-remote", "origin", ref, check=False)
    return line.split()[0] if line else ""


def _files(root: Path, date: str) -> tuple[list[str], list[str]]:
    keep, big = [], []
    for base in (Path("out") / date, Path("runs") / "carousel" / date):
        top = root / base
        if not top.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(top):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
            for name in sorted(filenames):
                p = Path(dirpath) / name
                if p.is_symlink() or not p.is_file():
                    continue
                rel = p.relative_to(root).as_posix()
                (big if p.stat().st_size > MAX_BYTES else keep).append(rel)
    return keep, big


def save(date: str, phase: str = "", root: Path | None = None) -> int:
    root = root or _root()
    ref = _ref(date)
    try:
        files, big = _files(root, date)
        if not files:
            print(f"checkpoint: nothing under out/{date} or runs/carousel/{date} yet.")
            return 0
        for attempt in (1, 2):
            tip = _tip(root, ref)
            with tempfile.TemporaryDirectory() as tmp:
                env = {"GIT_INDEX_FILE": str(Path(tmp) / "index"), **IDENTITY}
                _git(root, "read-tree", "--empty", env=env)
                shas = _git(root, "hash-object", "-w", "--no-filters", "--stdin-paths",
                            stdin="\n".join(files) + "\n").split("\n")
                info = "".join(f"100644 {s}\t{f}\n" for s, f in zip(shas, files))
                _git(root, "update-index", "--index-info", env=env, stdin=info)
                tree = _git(root, "write-tree", env=env)
                if tip:
                    _git(root, "fetch", "-q", "--depth=1", "origin", ref, check=False)
                    if _git(root, "rev-parse", f"{tip}^{{tree}}", check=False) == tree:
                        print(f"checkpoint: {PREFIX}{date} already holds this state.")
                        return 0
                msg = f"Checkpoint {date}" + (f" after {phase}" if phase else "")
                commit = _git(root, "commit-tree", tree, *(["-p", tip] if tip else []), "-m", msg, env=env)
            _git(root, "-c", "push.negotiate=true", "push", "-q", "origin",
                 f"{commit}:{ref}", check=False)
            # A push can report "cannot lock ref" after it landed. What origin holds is the answer.
            if _tip(root, ref) == commit:
                print(f"checkpoint: saved {len(files)} file(s) to {PREFIX}{date}"
                      + (f" after {phase}" if phase else "") + ".")
                for b in big:
                    print(f"checkpoint: {b} is over {MAX_BYTES // (1024 * 1024)} MB and stays only on this machine.")
                return 0
        print(f"checkpoint: could not push {PREFIX}{date}. The run goes on; its files are still on disk.")
    except Exception as exc:  # noqa: BLE001
        print(f"checkpoint: save failed ({exc}). The run goes on; its files are still on disk.")
    return 0


def restore(date: str, root: Path | None = None) -> int:
    root = root or _root()
    ref = _ref(date)
    tip = _tip(root, ref)
    if not tip:
        print(f"checkpoint: no saved work for {date}. Starting fresh.")
        return 0
    try:
        _git(root, "fetch", "-q", "--depth=1", "origin", ref)
        names = _git(root, "ls-tree", "-r", "--name-only", tip).splitlines()
        brought = 0
        for name in names:
            dest = root / name
            if dest.exists():
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            blob = subprocess.run(["git", "cat-file", "blob", f"{tip}:{name}"], cwd=root,
                                  capture_output=True, check=True).stdout
            dest.write_bytes(blob)
            brought += 1
        print(f"CHECKPOINT RESTORED: {brought} file(s) from {PREFIX}{date} "
              f"({len(names) - brought} already on disk). Resume from out/{date}/run_state.json.")
    except Exception as exc:  # noqa: BLE001
        print(f"checkpoint: restore failed ({exc}). Starting fresh.")
    return 0


def done(date: str, root: Path | None = None) -> int:
    root = root or _root()
    ref = _ref(date)
    if _tip(root, ref):
        _git(root, "push", "-q", "origin", f":{ref}", check=False)
        print(f"checkpoint: {PREFIX}{date} " + ("removed." if not _tip(root, ref) else "could not be removed."))
    return 0


def self_test() -> int:
    ok = True

    def check(cond: bool, what: str) -> None:
        nonlocal ok
        ok &= bool(cond)
        print(("ok   " if cond else "FAIL ") + what)

    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        remote, a, b = t / "remote.git", t / "a", t / "b"
        run = lambda *c, cwd=t: subprocess.run(c, cwd=cwd, check=True, capture_output=True)  # noqa: E731
        run("git", "init", "-q", "--bare", str(remote))
        for w in (a, b):
            run("git", "init", "-q", str(w))
            run("git", "remote", "add", "origin", str(remote), cwd=w)
        (a / "tracked.txt").write_text("main\n")
        run("git", "add", "tracked.txt", cwd=a)
        run("git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "init", cwd=a)
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=a, capture_output=True, text=True).stdout
        date = "2026-12-17"
        (a / "out" / date / "art").mkdir(parents=True)
        (a / "out" / date / "run_state.json").write_text('{"phases": {"art": "done"}}\n')
        (a / "out" / date / "art" / "slide-01.png").write_bytes(b"\x89PNG" + bytes(range(256)))
        (a / "runs" / "carousel" / date).mkdir(parents=True)
        (a / "runs" / "carousel" / date / "RUN_RECORD.md").write_text("record\n")
        global MAX_BYTES
        saved_max, MAX_BYTES = MAX_BYTES, 1000
        (a / "out" / date / "huge.wav").write_bytes(b"0" * 2000)
        save(date, "art", root=a)
        MAX_BYTES = saved_max
        (a / "out" / date / "huge.wav").unlink()
        tip = _tip(a, _ref(date))
        check(bool(tip), "save pushes wip/deck-<date> to origin")
        names = _git(a, "ls-tree", "-r", "--name-only", tip).splitlines() if tip else []
        check(f"out/{date}/art/slide-01.png" in names and f"runs/carousel/{date}/RUN_RECORD.md" in names,
              "the ignored out/<date> and the tracked run folder are both saved")
        check(f"out/{date}/huge.wav" not in names, "a file over the size GitHub takes is left on disk, not pushed")
        check("tracked.txt" not in names, "nothing outside the run's own folders is saved")
        check(subprocess.run(["git", "rev-parse", "HEAD"], cwd=a, capture_output=True, text=True).stdout == head
              and not _git(a, "diff", "--cached", "--name-only"), "the run's branch and index are untouched")
        save(date, "art", root=a)
        check(_tip(a, _ref(date)) == tip, "saving the same state twice adds nothing")
        (a / "out" / date / "score.json").write_text("{}\n")
        save(date, "scoring", root=a)
        tip2 = _tip(a, _ref(date))
        check(tip2 != tip and _git(a, "rev-parse", f"{tip2}^") == tip, "a later save stacks on the earlier one")
        (b / "out" / date).mkdir(parents=True)
        (b / "out" / date / "run_state.json").write_text("newer\n")
        restore(date, root=b)
        check((b / "out" / date / "art" / "slide-01.png").read_bytes() ==
              (a / "out" / date / "art" / "slide-01.png").read_bytes(), "restore brings the renders back byte for byte")
        check((b / "out" / date / "score.json").exists(), "restore brings back the newest save")
        check((b / "out" / date / "run_state.json").read_text() == "newer\n", "restore never overwrites a file on disk")
        check(restore("2026-12-18", root=b) == 0, "nothing saved for a date means a fresh start")
        run("git", "remote", "set-url", "origin", str(t / "missing.git"), cwd=a)
        check(save(date, "art", root=a) == 0, "a push that can't land never fails the run")
        run("git", "remote", "set-url", "origin", str(remote), cwd=a)
        done(date, root=a)
        check(not _tip(a, _ref(date)), "done removes the wip branch")
    print("checkpoint self-test: " + ("all passed" if ok else "FAILED"))
    return 0 if ok else 1


def main(argv: list[str]) -> int:
    if argv[:1] == ["--self-test"]:
        return self_test()
    if len(argv) < 2 or argv[0] not in {"save", "restore", "done"}:
        print(__doc__)
        return 2
    cmd, date = argv[0], argv[1]
    phase = argv[argv.index("--phase") + 1] if "--phase" in argv[:-1] else ""
    return {"save": lambda: save(date, phase), "restore": lambda: restore(date),
            "done": lambda: done(date)}[cmd]()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
