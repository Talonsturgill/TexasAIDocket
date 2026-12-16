#!/usr/bin/env python3
"""Paid Gemini output keeper and guard.

The owner, December 8th, 2026, after a nightly run paid $17.73 for 13 video clips and $3.41 for
paintings, published nothing, and lost every file with its temporary machine: "Don't you ever burn
money and receive no output." And the same day: no paid video anywhere.

Three rules live here, in code, so a prompt can't drift past them:

1. refuse(model_or_url) raises before any video model is called (Veo, Omni, predictLongRunning,
   or a request whose model is a video model). There is no switch that turns video back on.
2. paid(model) is called by the real network path the moment paid media bytes come back, and
   keep(path, kind, model) right after those bytes are written. keep writes a ledger line and
   pushes the file and the ledger to the `paid-assets` branch on GitHub, under the run's folder.
   may_spend() refuses the next paid call while any paid output is still unkept, and keep raises
   NotSaved if the push fails twice: money is never spent on top of an unsaved output. A test
   that stubs the network never calls paid(), so keep() does nothing for it.
3. `verify` runs at the end of a run. A run whose ledger shows paid outputs and that published
   nothing exits 3, loudly, and names where its assets are kept so the next run can reuse them
   (`restore`).

TexasAIDispatch holds the first copy of this file. This copy differs only where this repository
needs it to. The nightly Texas run is many separate processes (deck_reel.py, velocity.py,
upload_post_rest.py), so the run's id is written once at wake to out/paid/RUN_ID
(`start`, which scripts/carousel/studio_clock.py calls on its wake checkpoint) and every later
process reads it. Every real upload that upload_post_rest.py gets accepted marks the run published,
and covers the paid outputs kept so far, so outputs paid for after the last upload of a run are
still carried into the next run.

Commands:
  paid_outputs.py start --date YYYY-MM-DD     (at wake: name the run, bring back what an earlier
                                              run paid for and never published)
  paid_outputs.py keep PATH --kind voice --model gemini-3.1-flash-tts
  paid_outputs.py verify [--published N]      (end of run; N defaults to the uploads this run
                                              marked published; a docket- run also exits 4 while
                                              tonight's velocity posts are owed, and 5 while a
                                              released deck has not reached its platforms)
  paid_outputs.py restore [RUN] [--to DIR]    (bring a run's kept assets back; no RUN = the
                                              newest run that paid and never published)
  paid_outputs.py published                   (mark this run's kept assets as published)
  paid_outputs.py scan                        (fails if any code can reach a video model)
  paid_outputs.py --self-test
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

BRANCH = os.environ.get("PAID_ASSETS_BRANCH", "paid-assets")
FOLDER = "paid-assets"
RUN_PREFIX = "docket-"
CARRIED = Path("out") / "paid" / "carried"   # where `start` restores an unpublished run's outputs
IDENTITY = {
    "GIT_AUTHOR_NAME": "Talon Sturgill", "GIT_AUTHOR_EMAIL": "Talon.sturgill@gmail.com",
    "GIT_COMMITTER_NAME": "Talon Sturgill", "GIT_COMMITTER_EMAIL": "Talon.sturgill@gmail.com",
}

# Video models and endpoints. Matched case-insensitively against a model name or a URL.
VIDEO = re.compile(r"(veo|omni|predictlongrunning|generatevideos|video-generation|text_to_video|image_to_video)", re.I)

# A video model name for other files' self-tests to prove the refusal with, so no other file needs
# to name one (scan would fail it).
VIDEO_PROBE = "veo-3.1-generate-preview"

# Files that may name video models: this file and tests that prove the refusal.
SCAN_ALLOW = {"paid_outputs.py", "paid_outputs_test.py"}
# A line is a video call when it names a video endpoint or video model next to a request.
SCAN_CALL = re.compile(r"(predictLongRunning|generateVideos?\b|text_to_video|image_to_video|"
                       r"(?<![\w/])veo-?\d[\w.\-]*|gemini-omni[\w.\-]*|(?<![\w/])omni-\d[\w.\-]*|"
                       r"models/veo[\w.\-]*)", re.I)
SCAN_SUFFIXES = {".py", ".sh", ".mjs", ".js", ".ts", ".tsx", ".yml", ".yaml", ".md", ".json", ".txt", ".toml"}
CODE_SUFFIXES = {".py", ".sh", ".mjs", ".js", ".ts", ".tsx"}
SCAN_SKIP = {".git", "node_modules", "archive", "archives", "runs", "out", "public", "dist", "build",
             "ledger", "experiments", "examples", ".task-notes", "paid-assets"}


GEMINI_HOST = re.compile(r"generativelanguage\.googleapis\.com|aiplatform\.googleapis\.com|"
                         r"from google import genai|import google\.generativeai")


class Refused(PermissionError):
    """A paid call that the owner's rules forbid."""


class NotSaved(RuntimeError):
    """A paid output could not be saved. No further paid call may run."""


class OverBudget(NotSaved):
    """The run has spent its cap of paid calls of this kind. No further call of that kind may run.
    A subclass of NotSaved, so every caller that already stops spending on NotSaved stops here too."""


# SPEND CAPS, IN CODE (owner, December 11th, 2026: "the caps on spend, you need to enforce those
# things. And if it was hitting the Gemini API more than it should, you need to enforce that."). The
# first Texas Velocity run paid for 81 voice takes for three posts of about eight lines each, a
# soundcheck transcription on every rebuild and two Lyria beats for one post, because nothing counted.
# Every paid request now passes may_spend(model), which counts it against the run's cap for its kind
# before the request is sent, retries included. A run past its cap raises OverBudget: the voice then
# reads its kept takes, the beat falls back to its rotation track, and the run reports the cap it hit.
# PAID_CAP_TTS, PAID_CAP_TEXT and PAID_CAP_MUSIC raise a cap for one run, when an operator says so.
CAPS = {"tts": 72, "text": 24, "music": 3}
# Each velocity post has its own share, so one post's recuts can never starve the other two
# (velocity.py reel sets PAID_EDITION for the post it builds). Eight to ten lines voiced, a full re-read
# and a few line fixes fit inside 24 takes; `velocity.py budget` prints what is left before any build.
EDITION_CAPS = {"tts": 24, "text": 8, "music": 2}


def kind_of(model: str) -> str:
    m = (model or "").lower()
    if "tts" in m:
        return "tts"
    if "lyria" in m or "music" in m:
        return "music"
    return "text"


def budget_path(root: Path | None = None) -> Path:
    return Path(os.environ.get("PAID_BUDGET", (root or _root()) / "out" / "paid" / f"{run_id()}.budget.json"))


def cap_of(kind: str) -> int:
    try:
        return int(os.environ.get(f"PAID_CAP_{kind.upper()}", CAPS.get(kind, 0)))
    except ValueError:
        return CAPS.get(kind, 0)


def spent(root: Path | None = None) -> dict:
    try:
        return json.loads(budget_path(root).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def remaining(kind: str, edition: str | None = None, root: Path | None = None) -> int:
    """Paid calls of `kind` this run may still make, for `edition` when one is named."""
    counts = spent(root)
    left = cap_of(kind) - int(counts.get(kind, 0))
    if edition:
        per = int(((counts.get("editions") or {}).get(edition) or {}).get(kind, 0))
        left = min(left, EDITION_CAPS.get(kind, cap_of(kind)) - per)
    return max(0, left)


def charge(model: str, root: Path | None = None) -> int:
    """Count one paid request of `model` against the run's cap for its kind, and against the post's own
    share when PAID_EDITION names it, or raise OverBudget."""
    kind = kind_of(model)
    counts = spent(root)
    used = int(counts.get(kind, 0))
    cap = cap_of(kind)
    if used >= cap:
        raise OverBudget(f"the run has made {used} paid {kind} calls, its cap of {cap} "
                         f"(scripts/paid_outputs.py CAPS); reuse the kept outputs")
    edition = os.environ.get("PAID_EDITION", "").strip()
    if edition:
        eds = counts.setdefault("editions", {})
        mine = eds.setdefault(edition, {})
        per_cap = EDITION_CAPS.get(kind, cap)
        if int(mine.get(kind, 0)) >= per_cap:
            raise OverBudget(f"{edition} has made {mine.get(kind, 0)} paid {kind} calls, its share of {per_cap} "
                             f"(scripts/paid_outputs.py EDITION_CAPS); build with its kept outputs")
        mine[kind] = int(mine.get(kind, 0)) + 1
    counts[kind] = used + 1
    path = budget_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(counts, indent=1), encoding="utf-8")
    return used + 1


_pending: list[str] = []


def refuse(*names: str) -> None:
    """Raise Refused if any model name, URL or payload text names a video model."""
    for name in names:
        if name and VIDEO.search(str(name)):
            raise Refused(f"video generation is refused in code (owner, Dec 8 2026): {name!r}")


def refuse_request(url: str, body: dict | None = None) -> None:
    """The client-layer check every Gemini request passes through: the URL, the model in the body
    and any VIDEO output modality."""
    refuse(url, str((body or {}).get("model") or ""))
    mods = (((body or {}).get("generationConfig") or {}).get("responseModalities") or []) + \
        list((body or {}).get("response_modalities") or [])
    if any(str(m).upper() == "VIDEO" for m in mods):
        raise Refused("video output is refused in code (owner, Dec 8 2026)")


def may_spend(model_or_url: str = "") -> None:
    """Call before a paid request. Refuses a video model, and refuses any paid call while an
    earlier paid output is still unkept."""
    refuse(model_or_url)
    if _pending:
        raise NotSaved(f"paid output from {_pending[0]} is not kept yet; no further paid call may run")
    if model_or_url:
        charge(model_or_url)


def paid(model: str) -> None:
    """The real network path calls this the moment paid media bytes come back."""
    refuse(model)
    _pending.append(model or "a paid model")


def unkept() -> int:
    return len(_pending)


def _root() -> Path:
    try:
        out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True)
        return Path(out.stdout.strip())
    except Exception:  # noqa: BLE001
        return Path.cwd()


def _git(root: Path, *args: str, env: dict | None = None, check: bool = True) -> str:
    full = {**os.environ, **(env or {})}
    out = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, env=full, check=False)
    if check and out.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {out.stderr.strip()[:300]}")
    return out.stdout.strip()


def _marker(root: Path | None = None) -> Path:
    return (root or _root()) / "out" / "paid" / "RUN_ID"


def run_id() -> str:
    """PAID_RUN_ID, else the id `start` wrote at wake, else the GitHub run, else today's date."""
    rid = os.environ.get("PAID_RUN_ID")
    if not rid:
        try:
            rid = _marker().read_text(encoding="utf-8").strip()
        except OSError:
            rid = ""
    rid = rid or os.environ.get("GITHUB_RUN_ID") or \
        RUN_PREFIX + dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    return re.sub(r"[^\w.\-]", "_", rid)


def ledger_path(root: Path | None = None) -> Path:
    root = root or _root()
    return Path(os.environ.get("PAID_LEDGER", root / "out" / "paid" / f"{run_id()}.jsonl"))


def _push(root: Path, files: list[tuple[Path, str]], message: str) -> str:
    """Commit files onto the paid-assets branch with a private index and push. Never touches the
    working tree or the run's index."""
    tip_line = _git(root, "ls-remote", "origin", f"refs/heads/{BRANCH}", check=False)
    tip = tip_line.split()[0] if tip_line else ""
    with tempfile.TemporaryDirectory() as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index"), **IDENTITY}
        if tip:
            _git(root, "fetch", "-q", "--depth=1", "origin", f"refs/heads/{BRANCH}")
            _git(root, "read-tree", tip, env=env)
        else:
            _git(root, "read-tree", "--empty", env=env)
        for src, dest in files:
            sha = _git(root, "hash-object", "-w", str(src))
            _git(root, "update-index", "--add", "--cacheinfo", f"100644,{sha},{dest}", env=env)
        tree = _git(root, "write-tree", env=env)
        commit = _git(root, "commit-tree", tree, *(["-p", tip] if tip else []), "-m", message, env=env)
        _git(root, "push", "-q", "origin", f"{commit}:refs/heads/{BRANCH}")
        return commit


def keep(path: str | Path, kind: str, model: str = "", usd: float | None = None, note: str = "",
         force: bool = False) -> str | None:
    """Record a paid output and push it to the paid-assets branch before anything else is spent.
    Returns the path it is kept at on the branch, or None when no real paid call is waiting (a
    stubbed test). Raises NotSaved if it can't be pushed."""
    if not _pending and not force:
        return None
    root = _root()
    src = Path(path).resolve()
    rid = run_id()
    try:
        rel = src.relative_to(root).as_posix()
    except ValueError:
        # Outside the repository (a temporary folder): name it by its bytes so two outputs called
        # beat.mp3 in one run never overwrite each other on the branch.
        digest = hashlib.sha256(src.read_bytes()).hexdigest()[:12] if src.is_file() else "missing"
        rel = f"outside/{digest}-{src.name}"
    dest = f"{FOLDER}/{rid}/{rel}"
    entry = {
        "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "run": rid, "kind": kind,
        "model": model, "usd": usd, "file": rel, "kept_at": f"{BRANCH}:{dest}", "note": note,
        "bytes": src.stat().st_size if src.exists() else 0,
    }
    led = ledger_path(root)
    led.parent.mkdir(parents=True, exist_ok=True)
    with led.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")
    if os.environ.get("PAID_OUTPUTS_OFFLINE") == "1":
        if _pending:
            _pending.pop(0)
        return dest
    last = None
    for _ in range(2):
        try:
            _push(root, [(src, dest), (led, f"{FOLDER}/{rid}/paid_ledger.jsonl")], f"Keep paid {kind}: {rel}")
            if _pending:
                _pending.pop(0)
            return dest
        except Exception as exc:  # noqa: BLE001
            last = exc
    raise NotSaved(f"paid {kind} {rel} could not be saved to {BRANCH}: {last}")


def read_ledger(root: Path | None = None) -> list[dict]:
    led = ledger_path(root)
    if not led.exists():
        return []
    return [json.loads(line) for line in led.read_text(encoding="utf-8").splitlines() if line.strip()]


def published_count(root: Path | None = None) -> int:
    """Uploads this run marked published (mark_published), counted locally."""
    p = ledger_path(root).with_suffix(".published")
    try:
        return len([line for line in p.read_text(encoding="utf-8").splitlines() if line.strip()])
    except OSError:
        return 0


def verify(published: int | None = None) -> int:
    entries = read_ledger()
    if published is None:
        published = published_count()
    if not entries:
        print("paid_outputs: no paid calls this run.")
        return 0
    usd = sum(e.get("usd") or 0 for e in entries)
    if published > 0:
        print(f"paid_outputs: {len(entries)} paid outputs (~${usd:.2f} counted) and {published} published.")
        mark_published()
        return 0
    print("::error::PAID AND PUBLISHED NOTHING. This run spent on Gemini and published nothing.", file=sys.stderr)
    print(f"paid_outputs: {len(entries)} paid outputs (~${usd:.2f} counted) are kept on branch "
          f"{BRANCH}, folder {FOLDER}/{entries[-1]['run']}/. The next run must restore and use them "
          f"(paid_outputs.py restore {entries[-1]['run']}) before spending anything new.", file=sys.stderr)
    for e in entries:
        print(f"  {e['kind']:<8} {e.get('model') or '':<28} {e['file']}", file=sys.stderr)
    return 3


def velocity_owed() -> int:
    """The nightly Docket run's last command also asks whether tonight's three velocity posts were
    made (owner, December 8th, 2026: "it's supposed to output 3 stories per day, and it did not, you
    need to figure out what the gap is"). December 7th claimed one of three and December 8th none,
    and no step failed. Exit 4 while any edition has no delivery claim, whatever `velocity.py short`
    recorded (owner, December 9th, 2026: no exit from the loop); the message names the next rung.
    Runs after the edition, the merge and the draft, so it delays none
    of them. An unreadable delivery state is refused too: a check that can't read can't vouch."""
    try:
        sys.path.insert(0, str(_root() / "scripts" / "velocity"))
        import velocity
        res = velocity.owed_now()
    except Exception as error:  # noqa: BLE001
        print(f"::error::velocity owed: the delivery state could not be read ({str(error)[:200]}). "
              "Run `python3 scripts/velocity/velocity.py owed` and report its answer.", file=sys.stderr)
        return 4
    if res["refused"]:
        print("::error::" + res["why"], file=sys.stderr)
        return 4
    print(f"velocity: {len(res['made'])} of {res['owed']} made for {res['day']}.")
    return 0


def deck_owed() -> int:
    """The nightly Docket run's last command also asks whether the released deck and its Reel were
    delivered (owner, December 16th, 2026: "I need for Texas to not skip its reel"). The December
    15th run merged the Kodiak deck, wrote the draft and stopped with nothing posted, and no step
    failed. scripts/deck_delivery.py reads origin/main and the durable delivery state; exit 5 names
    what is owed, 6 means it could not read, and a check that can't read can't vouch."""
    try:
        sys.path.insert(0, str(_root() / "scripts"))
        import deck_delivery
        code, res = deck_delivery.check()
    except Exception as error:  # noqa: BLE001
        print(f"::error::deck delivery: the check could not run ({str(error)[:200]}). "
              "Run `python3 scripts/deck_delivery.py owed` and report its answer.", file=sys.stderr)
        return 6
    if res["refused"]:
        print("::error::" + res["why"], file=sys.stderr)
        return code
    print(f"deck delivery: nothing owed for {res['day']}.")
    return 0


def mark_published() -> None:
    """Called each time this run publishes. The kept assets stay. The marker records how many of
    them the publication covers, so the next run carries forward only what was paid for after it."""
    root = _root()
    entries = read_ledger(root)
    marks = ledger_path(root).with_suffix(".published")
    marks.parent.mkdir(parents=True, exist_ok=True)
    try:
        already = json.loads(marks.read_text(encoding="utf-8").splitlines()[-1]).get("covered")
    except (OSError, IndexError, ValueError, AttributeError):
        already = None
    with marks.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                             "covered": len(entries)}) + "\n")
    if not entries or already == len(entries) or os.environ.get("PAID_OUTPUTS_OFFLINE") == "1":
        return   # nothing paid, or the branch already says these outputs were published
    rid = run_id()
    with tempfile.TemporaryDirectory() as tmp:
        m = Path(tmp) / "PUBLISHED"
        m.write_text(json.dumps({"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                                 "covered": len(entries)}) + "\n")
        try:
            _push(root, [(m, f"{FOLDER}/{rid}/PUBLISHED")], f"Paid assets of {rid} published")
        except Exception as exc:  # noqa: BLE001
            print(f"paid_outputs: could not mark {rid} published ({exc}); its assets stay kept.", file=sys.stderr)


def _covered(root: Path, tip: str, rid: str) -> tuple[int, int]:
    """(paid outputs in a kept run's ledger, how many of them a publication covered)."""
    led = _git(root, "show", f"{tip}:{FOLDER}/{rid}/paid_ledger.jsonl", check=False)
    total = len([line for line in led.splitlines() if line.strip()])
    mark = _git(root, "show", f"{tip}:{FOLDER}/{rid}/PUBLISHED", check=False)
    if not mark:
        return total, 0
    try:
        return total, int(json.loads(mark).get("covered", total))
    except (ValueError, AttributeError, TypeError):
        return total, total   # an older marker with only a time covered the whole run


def latest_unpublished(root: Path | None = None) -> str | None:
    """The newest run folder on the paid-assets branch that paid and never published."""
    root = root or _root()
    tip_line = _git(root, "ls-remote", "origin", f"refs/heads/{BRANCH}", check=False)
    if not tip_line:
        return None
    tip = tip_line.split()[0]
    _git(root, "fetch", "-q", "--depth=1", "origin", f"refs/heads/{BRANCH}", check=False)
    names = _git(root, "ls-tree", "-r", "--name-only", tip, FOLDER, check=False).splitlines()
    runs = {n.split("/")[1] for n in names if len(n.split("/")) >= 3}
    current = run_id()
    waiting = []
    for r in sorted(runs):
        if r == current:
            continue
        total, covered = _covered(root, tip, r)
        if total > covered:
            waiting.append(r)
    return waiting[-1] if waiting else None


def restore(rid: str | None, to: Path) -> int:
    root = _root()
    tip_line = _git(root, "ls-remote", "origin", f"refs/heads/{BRANCH}", check=False)
    if not tip_line:
        print("paid_outputs: nothing kept yet.")
        return 0
    tip = tip_line.split()[0]
    _git(root, "fetch", "-q", "--depth=1", "origin", f"refs/heads/{BRANCH}")
    if not rid:
        rid = latest_unpublished(root)
        if not rid:
            print("paid_outputs: every run that paid also published. Nothing to carry forward.")
            return 0
    tar = subprocess.run(["git", "archive", tip, f"{FOLDER}/{rid}"], cwd=root, capture_output=True, check=True).stdout
    to.mkdir(parents=True, exist_ok=True)
    subprocess.run(["tar", "-x", "-C", str(to)], input=tar, check=True)
    print(f"paid_outputs: restored {FOLDER}/{rid} into {to}")
    return 0


def start(date: str, root: Path | None = None) -> int:
    """At wake: name this run docket-<date> for every process after it, then bring back what the
    newest earlier run paid for and never published, loudly, so it is used before anything new is
    paid for. Never fails the run: a branch that can't be read is reported and the run goes on."""
    root = root or _root()
    dt.date.fromisoformat(date)
    rid = RUN_PREFIX + date
    m = _marker(root)
    m.parent.mkdir(parents=True, exist_ok=True)
    m.write_text(rid + "\n", encoding="utf-8")
    os.environ["PAID_RUN_ID"] = rid
    try:
        waiting = latest_unpublished(root)
    except Exception as exc:  # noqa: BLE001
        print(f"paid_outputs: could not read the {BRANCH} branch ({exc}); carrying on.")
        return 0
    if not waiting:
        print(f"paid_outputs: run {rid}. No earlier run left paid outputs unpublished.")
        return 0
    to = root / CARRIED
    try:
        restore(waiting, to)
    except Exception as exc:  # noqa: BLE001
        print(f"paid_outputs: could not restore {waiting} ({exc}); it stays kept on {BRANCH}.")
        return 0
    print(f"::warning::PAID OUTPUTS CARRIED. Run {waiting} paid Gemini for outputs it never published. "
          f"They are in {CARRIED.as_posix()}/{FOLDER}/{waiting}/ with their ledger. Reuse what fits "
          f"tonight's work before paying for anything new.")
    return 0


def scan(root: Path | None = None) -> list[str]:
    """Every line of code, outside this module and its test, that can reach a video model."""
    root = root or _root()
    hits = []
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in SCAN_SUFFIXES or p.stat().st_size > 2_000_000:
            continue
        parts = set(p.relative_to(root).parts)
        if parts & SCAN_SKIP:
            continue
        if p.name in SCAN_ALLOW or p.name.endswith("_test.py") or p.name.startswith("test_"):
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            if SCAN_CALL.search(line) and "refuse" not in line and not line.lstrip().startswith("#"):
                hits.append(f"{p.relative_to(root)}:{n}: {line.strip()[:120]}")
        if p.suffix in CODE_SUFFIXES and GEMINI_HOST.search(text) and "paid_outputs" not in text:
            hits.append(f"{p.relative_to(root)}: calls Gemini without the paid_outputs guard")
    return hits


def _self_test_branch(tmp: Path) -> bool:
    """keep, mark_published, latest_unpublished, start and restore against a throwaway remote."""
    remote, work = tmp / "remote.git", tmp / "work"
    for cmd, cwd in ((["git", "init", "-q", "--bare", str(remote)], tmp),
                     (["git", "init", "-q", str(work)], tmp),
                     (["git", "remote", "add", "origin", remote.as_uri()], work)):
        subprocess.run(cmd, cwd=cwd, check=True, capture_output=True)
    here, saved = Path.cwd(), os.environ.get("PAID_RUN_ID")
    checks = []
    try:
        os.chdir(work)
        os.environ["PAID_RUN_ID"] = RUN_PREFIX + "2026-12-07"
        beat = work / "out" / "beat.mp3"
        beat.parent.mkdir(parents=True)
        beat.write_bytes(b"ID3 paid beat")
        paid("lyria-3-clip-preview")
        kept = keep(beat, "music", "lyria-3-clip-preview")
        checks.append(kept == f"{FOLDER}/docket-2026-12-07/out/beat.mp3" and unkept() == 0)
        checks.append(verify() == 3)
        os.environ["PAID_RUN_ID"] = RUN_PREFIX + "2026-12-08"
        checks.append(latest_unpublished() == "docket-2026-12-07")
        os.environ.pop("PAID_RUN_ID")
        start("2026-12-08")
        checks.append((work / CARRIED / FOLDER / "docket-2026-12-07" / "out" / "beat.mp3").read_bytes()
                      == b"ID3 paid beat")
        os.environ.pop("PAID_RUN_ID")
        checks.append(run_id() == "docket-2026-12-08")
        os.environ["PAID_RUN_ID"] = RUN_PREFIX + "2026-12-07"
        mark_published()
        os.environ["PAID_RUN_ID"] = RUN_PREFIX + "2026-12-08"
        checks.append(latest_unpublished() is None)
        os.environ["PAID_RUN_ID"] = RUN_PREFIX + "2026-12-07"
        paid("gemini-3.1-flash-tts-preview")
        take = work / "out" / "take.wav"
        take.write_bytes(b"RIFF paid voice")
        keep(take, "voice", "gemini-3.1-flash-tts-preview")
        os.environ["PAID_RUN_ID"] = RUN_PREFIX + "2026-12-08"
        checks.append(latest_unpublished() == "docket-2026-12-07")   # paid for after the upload
    except Exception as exc:  # noqa: BLE001
        print(f"        {type(exc).__name__}: {exc}")
        checks.append(False)
    finally:
        os.chdir(here)
        os.environ.pop("PAID_RUN_ID", None)
        if saved is not None:
            os.environ["PAID_RUN_ID"] = saved
        _pending.clear()
    if not all(checks):
        print(f"        branch checks: {checks}")
    return all(checks)


def self_test() -> int:
    bad = 0

    def ok(label: str, cond: bool) -> None:
        nonlocal bad
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}")
        bad += 0 if cond else 1

    for name in ("veo-3.1-generate-preview", "gemini-omni-1.1-flash",
                 "https://generativelanguage.googleapis.com/v1beta/models/veo-3:predictLongRunning"):
        try:
            refuse(name)
            ok(f"refuses {name}", False)
        except Refused:
            ok(f"refuses {name}", True)
    try:
        refuse_request("https://x/v1beta/interactions", {"model": "veo-3.1-generate-preview"})
        ok("refuses a video model named in the request body", False)
    except Refused:
        ok("refuses a video model named in the request body", True)
    try:
        refuse_request("https://x/v1beta/models/gemini-3.8-flash:generateContent",
                       {"generationConfig": {"responseModalities": ["VIDEO"]}})
        ok("refuses VIDEO output from any model", False)
    except Refused:
        ok("refuses VIDEO output from any model", True)
    for name in ("gemini-3.1-flash-tts-preview", "lyria-3-clip-preview", "gemini-3-pro-image", "gemini-3.8-flash"):
        try:
            refuse(name)
            ok(f"allows {name}", True)
        except Refused:
            ok(f"allows {name}", False)
    # Spend caps (owner, December 11th, 2026): a run past its cap of a kind makes no further call of it.
    with tempfile.TemporaryDirectory() as tmp:
        old = {k: os.environ.get(k) for k in ("PAID_BUDGET", "PAID_CAP_MUSIC")}
        os.environ["PAID_BUDGET"] = str(Path(tmp) / "budget.json")
        os.environ.pop("PAID_CAP_MUSIC", None)
        for _ in range(CAPS["music"]):
            may_spend("lyria-3-clip-preview")
        try:
            may_spend("lyria-3-clip-preview")
            ok("a run past its music cap makes no further beat", False)
        except OverBudget:
            ok("a run past its music cap makes no further beat", True)
        try:
            may_spend("gemini-3.1-flash-tts-preview")
            ok("a cap of one kind does not stop another kind", spent()["tts"] == 1)
        except OverBudget:
            ok("a cap of one kind does not stop another kind", False)
        ok("the kinds are read off the model name", kind_of("gemini-2.5-pro-preview-tts") == "tts"
           and kind_of("lyria-3-clip-preview") == "music" and kind_of("gemini-3-flash-preview") == "text")
        ok("OverBudget stops every caller that already stops on NotSaved", issubclass(OverBudget, NotSaved))
        for k, v in old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["PAID_OUTPUTS_OFFLINE"] = "1"
        os.environ["PAID_LEDGER"] = str(Path(tmp) / "ledger.jsonl")
        f = Path(tmp) / "take1.wav"
        f.write_bytes(b"RIFF")
        ok("a stubbed call (no paid bytes) keeps nothing", keep(f, "voice", "stub") is None and not read_ledger())
        paid("gemini-3.1-flash-tts-preview")
        try:
            may_spend("gemini-3.1-flash-tts-preview")
            ok("no paid call while an output is unkept", False)
        except NotSaved:
            ok("no paid call while an output is unkept", True)
        keep(f, "voice", "gemini-3.1-flash-tts-preview", 0.02)
        ok("a paid output is written to the ledger", len(read_ledger()) == 1 and unkept() == 0)
        try:
            may_spend("gemini-3.1-flash-tts-preview")
            ok("paid calls may go on once the output is kept", True)
        except NotSaved:
            ok("paid calls may go on once the output is kept", False)
        try:
            may_spend("https://x/v1beta/models/veo-3.1:predictLongRunning")
            ok("may_spend refuses a video model", False)
        except Refused:
            ok("may_spend refuses a video model", True)
        ok("paid and published nothing fails loudly", verify(0) == 3)
        ok("with no upload marked published, the end of run check fails loudly", verify() == 3)
        mark_published()
        ok("an upload marked published passes the end of run check", verify() == 0)
        ok("paid and published passes", verify(1) == 0)
        os.environ.pop("PAID_OUTPUTS_OFFLINE")
        os.environ.pop("PAID_LEDGER")
        ok("carried runs are kept, end to end, on a local remote", _self_test_branch(Path(tmp)))
        d = Path(tmp) / "repo"
        (d / "scripts").mkdir(parents=True)
        (d / "scripts" / "clip.py").write_text('URL = BASE + "/models/veo-3:predictLongRunning"\n')
        (d / "scripts" / "voice.py").write_text('MODEL = "gemini-3.1-flash-tts-preview"\n')
        (d / "scripts" / "guard.py").write_text('if "veo" in u or "omni" in u: raise SystemExit\n')
        (d / "scripts" / "omni.py").write_text('MODEL = "gemini-omni-1.1-flash"\n')
        (d / "scripts" / "raw.py").write_text('U = "https://generativelanguage.googleapis.com/v1beta"\n')
        (d / "scripts" / "ok.py").write_text('import paid_outputs\nU = "https://generativelanguage.googleapis.com/v1"\n')
        hits = scan(d)
        ok("scan finds video calls and passes a guard", any("clip.py" in h for h in hits)
           and any("omni.py" in h for h in hits) and not any("guard.py" in h for h in hits))
        ok("scan fails a Gemini caller that skips the guard", any("raw.py" in h for h in hits)
           and not any("ok.py" in h for h in hits) and len(hits) == 3)
    hits = scan()
    ok("this repository has no code that can reach a video model" + (": " + "; ".join(hits[:5]) if hits else ""), not hits)
    print("paid_outputs self-test:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    k = sub.add_parser("keep")
    k.add_argument("path")
    k.add_argument("--kind", required=True)
    k.add_argument("--model", default="")
    k.add_argument("--usd", type=float)
    v = sub.add_parser("verify")
    v.add_argument("--published", type=int, help="posts published this run (default: the uploads "
                                                      "upload_post_rest.py marked published)")
    s = sub.add_parser("start")
    s.add_argument("--date", required=True)
    r = sub.add_parser("restore")
    r.add_argument("run", nargs="?")
    r.add_argument("--to", default=".")
    sub.add_parser("scan")
    sub.add_parser("published")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd == "keep":
        refuse(a.model)
        print(keep(a.path, a.kind, a.model, a.usd, force=True))
        return 0
    if a.cmd == "verify":
        code = verify(a.published)
        return max(code, velocity_owed(), deck_owed()) if run_id().startswith(RUN_PREFIX) else code
    if a.cmd == "start":
        return start(a.date)
    if a.cmd == "restore":
        return restore(a.run, Path(a.to))
    if a.cmd == "published":
        mark_published()
        return 0
    if a.cmd == "scan":
        hits = scan()
        for h in hits:
            print(h)
        return 1 if hits else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
