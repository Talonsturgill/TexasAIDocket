#!/usr/bin/env python3
"""render_one.py: render ONE slide privately, then merge it into the deck's render directory under a lock.

    python3 scripts/carousel/render_one.py --slides-dir <slides dir> --out-dir <render dir> --only NN [--timeout 300000]
    python3 scripts/carousel/render_one.py --self-test

WHY (weekly machine pass 2026-12-08, queue concurrent-renders-race-render-report at repeat 2, and its older twin
render-report-clobbered-by-parallel-renders). BESPOKE MODE runs nine slide artists at once, and each ran
`render.py --only NN` into the SAME render directory. render.py reads render_report.json, renders, and writes the
whole report back with no lock, and it removes the shared `.resolved` folder when it finishes. So:

  no. 80   render_report.json kept round 1's headlines, and slide 8 died on a .resolved file another artist removed
  no. 82   a stale error from one artist read as another frame's FAIL, and the deck was re-rendered whole four times
  no. 89   slide 2 carried a page error from a failed attempt after a good render; seven frames re-rendered by hand
  no. 98   slide 9's stale page error stayed in the report and qa failed a frame that had rendered clean

The fix inside render.py (a flock round its read-merge-write and a per-invocation .resolved folder) is a protected
path under .claude/ and has waited in UPGRADE_BACKLOG since 2026-11-27. no. 90 and no. 98 both got out of it the same
way: every artist rendered into its own folder, and the run combined them. This is that workaround as a tool. It
calls render.py UNCHANGED into a private folder, so render.py's own report, crops and exit code are exactly what a
single render would give, then under an exclusive lock on the deck folder it moves in the PNG and its native crops
by atomic rename and replaces that slide's ONE entry in render_report.json, written by atomic rename too. Two artists
can never interleave a read and a write, and nothing one artist does can delete another's working files.

The exit code is render.py's. A slide that failed to render still merges, so the deck report tells the truth about
the newest attempt rather than keeping an older pass.
"""
import argparse
import contextlib
import fcntl
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RENDER = REPO / ".claude" / "skills" / "carousel-engine" / "render.py"


@contextlib.contextmanager
def deck_lock(out_dir: Path):
    """An exclusive lock on the deck folder, held across the whole read, merge and write."""
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / ".render_report.lock", "a+") as fh:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def _atomic_copy(src: Path, dst: Path) -> None:
    tmp = dst.with_name(f".{dst.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)


def _atomic_json(path: Path, data) -> None:
    tmp = path.with_name(f".{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    tmp.write_text(json.dumps(data, indent=2))
    os.replace(tmp, path)


def merge(private: Path, out_dir: Path, *, locked: bool = True, pause: float = 0.0) -> list[str]:
    """Move every slide rendered in `private` into `out_dir` and replace its entry in the deck report.

    Returns the slide files merged. `locked=False` and `pause` exist only so the self-test can replay the
    unlocked read-modify-write render.py does and watch it lose an entry.
    """
    rep = json.loads((private / "render_report.json").read_text())
    ctx = deck_lock(out_dir) if locked else contextlib.nullcontext()
    with ctx:
        out_dir.mkdir(parents=True, exist_ok=True)
        deck_path = out_dir / "render_report.json"
        deck = json.loads(deck_path.read_text()) if deck_path.exists() else {}
        if deck.get("canvas") and deck["canvas"] != rep.get("canvas"):
            raise SystemExit(f"render_one: the deck report's canvas {deck['canvas']} differs from this render's "
                             f"{rep.get('canvas')}; one deck folder can't mix scales")
        entries = {r["file"]: r for r in deck.get("slides", [])}
        if pause:
            time.sleep(pause)
        done = []
        for rec in rep.get("slides", []):
            stem = Path(rec["file"]).stem
            png = private / f"{stem}.png"
            if png.exists():
                _atomic_copy(png, out_dir / png.name)
            crops = private / "crops"
            if crops.is_dir():
                (out_dir / "crops").mkdir(exist_ok=True)
                for old in (out_dir / "crops").glob(f"{stem}-r*c*.png"):
                    old.unlink()
                for tile in sorted(crops.glob(f"{stem}-r*c*.png")):
                    _atomic_copy(tile, out_dir / "crops" / tile.name)
                if (crops / f"{stem}.json").exists():           # the manifest last, after every tile exists
                    _atomic_copy(crops / f"{stem}.json", out_dir / "crops" / f"{stem}.json")
            entries[rec["file"]] = rec
            done.append(rec["file"])
        out = {k: v for k, v in rep.items() if k != "slides"}
        out["slides"] = [entries[k] for k in sorted(entries)]
        _atomic_json(deck_path, out)
    return done


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--slides-dir")
    ap.add_argument("--out-dir")
    ap.add_argument("--only")
    ap.add_argument("--self-test", action="store_true")
    a, rest = ap.parse_known_args(argv)
    if a.self_test:
        return self_test()
    if not (a.slides_dir and a.out_dir and a.only):
        ap.error("--slides-dir, --out-dir and --only are required")
    out_dir = Path(a.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    private = Path(tempfile.mkdtemp(prefix=f".artist-{a.only.replace(',', '-')}-", dir=out_dir))
    try:
        p = subprocess.run([sys.executable, str(RENDER), "--slides-dir", a.slides_dir, "--out-dir", str(private),
                            "--only", a.only, *rest])
        if not (private / "render_report.json").exists():
            print("render_one: render.py wrote no report, nothing merged", file=sys.stderr)
            return p.returncode or 1
        done = merge(private, out_dir)
        print(f"render_one: merged {', '.join(done)} into {out_dir / 'render_report.json'} under the deck lock")
        return p.returncode
    finally:
        shutil.rmtree(private, ignore_errors=True)


def self_test() -> int:
    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        print(("ok    " if cond else "FAIL  ") + name + ("" if cond else f": {detail}"))
        ok = ok and cond

    canvas = {"width": 1080, "height": 1350, "scale": 2.0, "px": [2160, 2700]}

    def private_for(root: Path, n: int, errors=()):
        d = root / f"p{n}"
        (d / "crops").mkdir(parents=True)
        (d / f"slide-{n:02d}.png").write_bytes(b"png%d" % n)
        (d / "crops" / f"slide-{n:02d}-r0c0.png").write_bytes(b"tile%d" % n)
        (d / "crops" / f"slide-{n:02d}.json").write_text(json.dumps({"frame": f"slide-{n:02d}.png"}))
        rec = {"file": f"slide-{n:02d}.html", "png": f"slide-{n:02d}.png", "ok": True, "page_errors": list(errors)}
        (d / "render_report.json").write_text(json.dumps({"canvas": canvas, "text_window": 320, "slides": [rec]}))
        return d

    with tempfile.TemporaryDirectory(dir=REPO / "out" if (REPO / "out").is_dir() else None) as td:
        root = Path(td)
        # THE DEFECT, replayed: nine artists' read-modify-write with no lock, each holding its read a moment
        # before writing, as render.py does while chromium renders. Entries are lost.
        deck = root / "naive"
        ps = [private_for(root / "n", n) for n in range(1, 10)]
        ts = [threading.Thread(target=merge, args=(p, deck), kwargs={"locked": False, "pause": 0.05}) for p in ps]
        [t.start() for t in ts]; [t.join() for t in ts]
        kept = len(json.loads((deck / "render_report.json").read_text())["slides"])
        check("the unlocked merge render.py does loses entries when nine artists write at once", kept < 9,
              f"kept {kept} of 9, so the replay did not reproduce the race")
        # THE FIX: the same nine, locked, keep every entry and every file
        deck = root / "locked"
        ps = [private_for(root / "l", n) for n in range(1, 10)]
        ts = [threading.Thread(target=merge, args=(p, deck), kwargs={"pause": 0.05}) for p in ps]
        [t.start() for t in ts]; [t.join() for t in ts]
        rep = json.loads((deck / "render_report.json").read_text())
        check("under the deck lock all nine entries survive", len(rep["slides"]) == 9, str(len(rep["slides"])))
        check("...in slide order", [r["file"] for r in rep["slides"]] == [f"slide-{n:02d}.html" for n in range(1, 10)])
        check("...with every PNG and crop manifest moved in",
              all((deck / f"slide-{n:02d}.png").read_bytes() == b"png%d" % n and (deck / "crops" / f"slide-{n:02d}.json").exists()
                  for n in range(1, 10)))
        # no. 98's stale error: a failed attempt, then a clean render of the same slide, leaves no error behind
        bad = private_for(root / "s1", 9, errors=["TypeError: stale"])
        merge(bad, deck)
        check("a failed attempt is reported as the newest truth", json.loads((deck / "render_report.json").read_text())["slides"][8]["page_errors"])
        good = private_for(root / "s2", 9)
        merge(good, deck)
        s9 = json.loads((deck / "render_report.json").read_text())["slides"][8]
        check("...and a clean re-render replaces it, leaving no stale page error", s9["page_errors"] == [], str(s9))
        # a render at another scale is refused rather than mixed into the deck
        other = private_for(root / "s3", 4)
        r = json.loads((other / "render_report.json").read_text()); r["canvas"] = dict(canvas, scale=1.0)
        (other / "render_report.json").write_text(json.dumps(r))
        try:
            merge(other, deck); refused = False
        except SystemExit:
            refused = True
        check("a render at a different scale is refused, never merged", refused)
        check("no temporary file is left in the deck folder", not list(deck.glob(".*.tmp")) and not list((deck / "crops").glob(".*.tmp")))
    print("render_one self-test: " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
