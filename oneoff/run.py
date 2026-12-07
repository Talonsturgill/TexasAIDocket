#!/usr/bin/env python3
"""Voice and music for the one-off Texas stories queued on this scratch branch.

Run by the nightly Texas routine ("One-off voice queue" in prompts/daily_routine.md on main), the
one place GEMINI_API_KEY lives, from a separate worktree of this branch:

    KIT_REPO=<the routine's checkout of main> python3 oneoff/run.py

Idempotent. For every oneoff/stories/<slug>/story.json:

  voice   without oneoff/out/<slug>/voice/manifest.json, run the story kit's `voice` command
          (oneoff/kit/storykit.py), which narrates through KIT_REPO's own reel_voice and deck_reel.
  music   without oneoff/out/<slug>/music/track.json, a slot marked lyria in oneoff/plan.json gets a
          fresh Lyria beat (scripts/facebook_music.py make_beat, LinkedIn lanes). Every other story
          gets a fresh Kevin MacLeod track from the velocity lane's pool, downloaded and size checked
          by scripts/velocity/velocity.py download. The tracks are all different from each other,
          from any track played in the last few days (velocity posts, logged one-offs, the play log)
          and from the run's own velocity posts that night.

Then `git add oneoff/out`, a commit authored by the owner, and a push to this same branch, verified
against the remote. It refuses to run on any branch but oneoff/voice-*, so it can never touch main.
A story that fails is reported and skipped; the rest go on. Exit 0 when every story is done (or
there is nothing to do), 1 when any story failed, 2 when the run itself cannot start.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import traceback
import wave
from datetime import date as Date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent          # oneoff/
ROOT = HERE.parent                              # this worktree
KIT = HERE / "kit"
STORIES = HERE / "stories"
OUT = HERE / "out"
PLAN = HERE / "plan.json"
BRANCH_PREFIX = "oneoff/voice-"
AUTHOR = ("Talon Sturgill", "Talon.sturgill@gmail.com")
PLAY_LOG = Path(os.environ.get("ONEOFF_PLAY_LOG", "/mnt/project-files/texas-ai-docket/music-play-log.md"))
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep",
                                      "Oct", "Nov", "Dec"], 1)}

# Test seams. None means the real thing.
LYRIA_GENERATOR = None      # facebook_music.make_beat generator(prompt, out) -> path
FETCH = None                # velocity.download fetch(url, dest)


def kit_repo() -> Path:
    repo = Path(os.environ.get("KIT_REPO", "")).expanduser()
    if not str(repo) or not (repo / "scripts" / "reel_voice.py").is_file():
        raise SystemExit("run.py: set KIT_REPO to the routine's checkout of main (scripts/reel_voice.py not found)")
    return repo.resolve()


def load_modules(repo: Path):
    os.environ["KIT_REPO"] = str(repo)
    for p in (str(repo / "scripts"), str(KIT)):
        if p not in sys.path:
            sys.path.insert(0, p)
    import storykit
    from velocity import velocity
    import music_rotation
    import facebook_music
    return SimpleNamespace(storykit=storykit, velocity=velocity, rotation=music_rotation, fbm=facebook_music)


# ---------------------------------------------------------------- the queue

def stories() -> list[str]:
    return sorted(d.name for d in STORIES.iterdir() if (d / "story.json").is_file()) if STORIES.is_dir() else []


def slots(slugs: list[str]) -> dict[str, dict]:
    """Each story's slot in plan.json. A story the plan does not name takes the next empty slot."""
    plan = json.loads(PLAN.read_text())
    named = {s["slug"]: s for s in plan["slots"] if s.get("slug")}
    empty = [s for s in plan["slots"] if not s.get("slug")]
    out = {}
    for slug in slugs:
        if slug in named:
            out[slug] = named[slug]
        elif empty:
            out[slug] = dict(empty.pop(0), slug=slug, assigned_by="run.py, next empty slot")
        else:
            out[slug] = {"slot": None, "slug": slug, "lyria": False, "assigned_by": "no slot left in plan.json"}
    return out


def voice_done(slug: str) -> bool:
    return (OUT / slug / "voice" / "manifest.json").is_file()


def music_done(slug: str) -> bool:
    return (OUT / slug / "music" / "track.json").is_file()


# ---------------------------------------------------------------- voice

def voice(m, slug: str) -> tuple[bool, str]:
    rc = m.storykit.cmd_voice(SimpleNamespace(story=STORIES / slug / "story.json", out=OUT / slug))
    man = OUT / slug / "voice" / "manifest.json"
    if rc == 0 and man.is_file():
        acc = json.loads(man.read_text()).get("accuracy")
        return True, f"voiced (accuracy {acc})"
    if rc == 3 and man.is_file():
        # Below the soundcheck floor after deck_reel's two tries. Keep nothing, so the next night
        # tries again rather than shipping a misheard read.
        acc = json.loads(man.read_text()).get("accuracy")
        shutil.rmtree(OUT / slug / "voice")
        return False, f"voice under the soundcheck floor (accuracy {acc}), takes dropped, retried next run"
    return False, {1: "story.json has problems (see output above)", 2: "GEMINI_API_KEY is not set"}.get(
        rc, f"storykit voice exit {rc}")


def voice_seconds(m, slug: str) -> float:
    """About how long the Reel runs: the full read, deck_reel's room per line and the end card."""
    try:
        story = m.storykit.load_story(STORIES / slug / "story.json")
        full, _ = m.storykit.voiced_lines(m.storykit.rows_of(story))
        man = json.loads((OUT / slug / "voice" / "manifest.json").read_text())
        total = 0.0
        for line in full:
            rec = man["lines"][m.storykit.key(line)]
            with wave.open(str(OUT / slug / "voice" / rec["file"]), "rb") as w:
                total += w.getnframes() / w.getframerate()
        dr = m.storykit.deck_reel
        return round(min(120.0, max(30.0, total + dr.VOICE_ROOM * len(full) + dr.END_CARD)), 1)
    except Exception:
        return 75.0


# ---------------------------------------------------------------- music

def play_log_tracks(since: Date, ids: set[str]) -> set[str]:
    """Track IDs the owner's play log names on or after `since` ("- Dec 6: <post>, <track>")."""
    out = set()
    if not PLAY_LOG.is_file():
        return out
    for line in PLAY_LOG.read_text().splitlines():
        line = line.strip()
        if not line.startswith("- ") or ":" not in line:
            continue
        head, rest = line[2:].split(":", 1)
        parts = head.split()
        if len(parts) != 2 or parts[0] not in MONTHS or not parts[1].isdigit():
            continue
        when = Date(since.year, MONTHS[parts[0]], int(parts[1]))
        if when > since + timedelta(days=60):                   # a December line read in January
            when = when.replace(year=since.year - 1)
        if when >= since:
            out |= {t for t in ids if t in rest}
    return out


def velocity_tracks(m, repo: Path, day: Date) -> set[str]:
    """What the velocity lane plays on `day`: its planned picks and any track.json it wrote."""
    got = {m.velocity.picks(day, n)[0] for n in range(1, m.velocity.POSTS + 1)}
    for f in (repo / "out" / "velocity" / day.isoformat()).glob("*/track.json"):
        try:
            got.add(json.loads(f.read_text())["id"])
        except (OSError, ValueError, KeyError):
            pass
    return got


def blocked(m, repo: Path, now: datetime, plan: dict) -> tuple[set[str], Date]:
    """Tracks no one-off may take tonight, and the velocity day this run is posting for."""
    tonight = m.velocity.target_day(now)
    first = Date.fromisoformat(plan.get("velocity_first_day", "2026-12-06"))
    days = int(plan.get("recent_days", 3))
    out = velocity_tracks(m, repo, tonight)                     # the run's own velocity posts tonight
    for k in range(1, days + 1):
        d = tonight - timedelta(days=k)
        if d >= first:
            out |= velocity_tracks(m, repo, d)
    since = now.date() - timedelta(days=days)
    for d, tracks in m.rotation.OTHER_USES.items():
        if Date.fromisoformat(d) >= since:
            out |= set(tracks)
    for k in range(-days, 2):
        out.add(m.rotation.slot("deck", tonight + timedelta(days=k)))
    every = {t["id"] for t in m.velocity.pool()} | set(m.rotation.ORDER)
    out |= play_log_tracks(since, every)
    for f in OUT.glob("*/music/track.json"):                    # the other one-offs already scored
        try:
            rec = json.loads(f.read_text())
            if rec.get("id"):
                out.add(rec["id"])
        except (OSError, ValueError):
            pass
    return out, tonight


def candidates(m, taken: set[str], tonight: Date) -> list[dict]:
    """Free pool tracks, the one the velocity lane comes back to latest first."""
    pool = m.velocity.pool()

    def next_use(t):
        for k in range(1, 60):
            d = tonight + timedelta(days=k)
            if any(m.velocity.picks(d, n)[0] == t["id"] for n in range(1, m.velocity.POSTS + 1)):
                return k
        return 60

    free = [t for t in pool if t["id"] not in taken]
    return sorted(free, key=lambda t: (-next_use(t), t["id"]))


def kevin(m, slug: str, taken: set[str], tonight: Date, note: str = "") -> tuple[bool, str, str | None]:
    mdir = OUT / slug / "music"
    cache = HERE / ".cache" / "music"
    tried = []
    for t in candidates(m, taken, tonight):
        got = m.velocity.download(t, cache, FETCH)
        if got is None:
            tried.append(t["id"])
            continue
        mdir.mkdir(parents=True, exist_ok=True)
        dest = mdir / f"{t['id']}.mp3"
        shutil.copyfile(got, dest)
        if dest.stat().st_size != t["size_bytes"]:
            dest.unlink()
            tried.append(t["id"])
            continue
        rec = dict(t, source="library", lyria=False, file=f"{t['id']}.mp3", sha256=m.velocity.sha256(dest),
                   credit=m.velocity.credit(t), chosen_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                   velocity_day=tonight.isoformat())
        if tried:
            rec["note"] = "did not download: " + ", ".join(tried)
        if note:
            rec["note"] = (note + "; " + rec.get("note", "")).strip("; ")
        (mdir / "track.json").write_text(json.dumps(rec, indent=1) + "\n")
        return True, f"track {t['id']} ({t['title']})" + (f", {note}" if note else ""), t["id"]
    return False, "no free pool track downloaded" + (f" (tried {', '.join(tried)})" if tried else
                                                     " (none free)"), None


def lyria(m, slug: str, seconds: float) -> tuple[bool, str]:
    story = json.loads((STORIES / slug / "story.json").read_text())
    text = " ".join([story.get("card", {}).get("headline", "")] +
                    [sc.get("headline", "") for sc in story.get("scenes", [])])
    mdir = OUT / slug / "music"
    mdir.mkdir(parents=True, exist_ok=True)
    rec = m.fbm.make_beat(text, f"oneoff-{slug}", seconds, mdir / "beat.mp3", under_voice=True,
                          platform="linkedin", generator=LYRIA_GENERATOR)
    rec["file"] = Path(rec["file"]).name
    rec.update(lyria=True, credit="", id=None, chosen_at=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    (mdir / "track.json").write_text(json.dumps(rec, indent=1) + "\n")
    return True, f"Lyria beat, {rec['lane']}, {rec['seconds']} s asked {seconds} s"


def music(m, slug: str, slot: dict, taken: set[str], tonight: Date) -> tuple[bool, str]:
    if slot.get("lyria"):
        if not voice_done(slug):
            return False, "Lyria slot waits for the voice, so the beat is made to the Reel's length next run"
        if not os.environ.get("GEMINI_API_KEY", "").strip() and LYRIA_GENERATOR is None:
            return False, "Lyria slot but GEMINI_API_KEY is not set, retried next run"
        try:
            return lyria(m, slug, voice_seconds(m, slug))
        except Exception as exc:                                # no beat: the rotation track plays
            ok, msg, tid = kevin(m, slug, taken, tonight, note=f"Lyria made no beat ({str(exc)[:120]})")
            if tid:
                taken.add(tid)
            return ok, msg
    ok, msg, tid = kevin(m, slug, taken, tonight)
    if tid:
        taken.add(tid)
    return ok, msg


# ---------------------------------------------------------------- git

def git(*args, check=True) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=check, capture_output=True, text=True).stdout.strip()


def branch() -> str:
    return git("rev-parse", "--abbrev-ref", "HEAD")


def commit_and_push(lines: list[str], push: bool) -> str:
    git("add", "-f", "--", "oneoff/out")                     # the repo's .gitignore ignores out/
    if not git("diff", "--cached", "--name-only"):
        return "nothing new to commit"
    env = dict(os.environ, GIT_AUTHOR_NAME=AUTHOR[0], GIT_AUTHOR_EMAIL=AUTHOR[1],
               GIT_COMMITTER_NAME=AUTHOR[0], GIT_COMMITTER_EMAIL=AUTHOR[1])
    msg = "One-off voice queue: voice and music from the nightly Texas run\n\n" + "\n".join(lines) + "\n"
    subprocess.run(["git", "-c", f"user.name={AUTHOR[0]}", "-c", f"user.email={AUTHOR[1]}", "commit", "-q",
                    "-m", msg], cwd=ROOT, check=True, env=env)
    sha = git("rev-parse", "HEAD")
    if not push:
        return f"committed {sha[:12]}, not pushed (--no-push)"
    b = branch()
    for _ in range(3):
        subprocess.run(["git", "push", "-q", "origin", f"HEAD:refs/heads/{b}"], cwd=ROOT, check=False)
        remote = git("ls-remote", "origin", f"refs/heads/{b}", check=False).split()
        if remote and remote[0] == sha:
            return f"committed and pushed {sha[:12]} to {b}"
        git("pull", "-q", "--rebase", "origin", b, check=False)
        sha = git("rev-parse", "HEAD")
    raise SystemExit(f"run.py: push of {sha[:12]} to {b} did not land")


# ---------------------------------------------------------------- run

def run(push: bool = True, commit: bool = True, now: datetime | None = None) -> int:
    b = branch()
    if not b.startswith(BRANCH_PREFIX):
        print(f"run.py: refusing to run on {b!r}; only an {BRANCH_PREFIX}* scratch branch, never main")
        return 2
    queue = stories()
    todo = [s for s in queue if not (voice_done(s) and music_done(s))]
    if not todo:
        print(f"one-off voice queue: {len(queue)} stor{'y' if len(queue) == 1 else 'ies'}, nothing left to do")
        return 0
    try:
        repo = kit_repo()
        m = load_modules(repo)
    except (SystemExit, ImportError) as exc:
        print(f"run.py: cannot start: {exc}")
        return 2
    now = now or datetime.now(timezone.utc)
    plan = json.loads(PLAN.read_text())
    where = slots(queue)
    taken, tonight = blocked(m, repo, now, plan)
    lines, failed = [], 0
    for slug in todo:
        parts, ok_all = [], True
        for label, done, step in (("voice", voice_done, lambda: voice(m, slug)),
                                  ("music", music_done, lambda: music(m, slug, where[slug], taken, tonight))):
            if done(slug):
                parts.append(f"{label} on file")
                continue
            try:
                ok, msg = step()
            except BaseException as exc:                        # one story never stops the rest
                if isinstance(exc, KeyboardInterrupt):
                    raise
                ok, msg = False, f"{type(exc).__name__}: {str(exc)[:200]}"
                traceback.print_exc()
            ok_all &= ok
            parts.append(("" if ok else "FAILED ") + f"{label} {msg}")
        failed += not ok_all
        line = f"{slug} [slot {where[slug].get('slot')}]: {'done' if ok_all else 'FAILED'}; " + "; ".join(parts)
        lines.append(line)
        print(line, flush=True)
    for slug in queue:
        if slug not in todo:
            print(f"{slug}: done earlier, skipped")
    if commit:
        try:
            print(commit_and_push(lines, push))
        except (subprocess.CalledProcessError, SystemExit) as exc:
            detail = getattr(exc, "stderr", None) or str(exc)
            print(f"one-off voice queue: outputs NOT committed or pushed: {str(detail)[:300]}")
            return 1
    print(f"one-off voice queue: {len(todo) - failed} done, {failed} failed, {len(queue) - len(todo)} already done")
    return 1 if failed else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-push", action="store_true", help="commit but do not push")
    ap.add_argument("--no-commit", action="store_true", help="write outputs only")
    a = ap.parse_args()
    return run(push=not a.no_push, commit=not a.no_commit)


if __name__ == "__main__":
    sys.exit(main())
