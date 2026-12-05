#!/usr/bin/env python3
"""dispatch_feed_land.py — land each night's Dispatch film on the site without waiting on a session.

THE FAULT THIS EXISTS FOR.

The Dispatch routine adds its film to `docs/videos/videos.json` by opening a "Dispatch feed:" pull
request here, then is meant to wait for full guards and merge it. On 2026-12-04 and 2026-12-05 the
routine opened the PR, the checks went green, and the session ended before it merged. Nothing
failed, so nothing reported. The homepage's "Our latest video" sat on December 2nd for three days
while two finished films waited in green PRs, and the second PR had been cut from a main that
lacked the first, so merging both as they stood would have dropped one film. Main moved under both
(a design pass rebuilt docs/index.html), so neither could merge any more without a rebuild.

So the merge stops depending on a session being alive. This reads every open feed PR as DATA, never
checking out or running its code: it takes the PR's `videos.json` entries that main does not have,
checks each one's shape, and prepends them to main's own `videos.json`. The workflow then rebuilds
the site from main's code, stays in the `dispatch` lane, pushes, closes the PRs it landed and runs
full guards on the new main, which is the same path every collector already takes to Pages.

AND IT REFUSES TO GO QUIET. `--stale` compares the newest film released on TexasAIDispatch main with
the newest date in the feed. A film that is out on Dispatch, missing from the feed and not waiting
in any open feed PR fails the job with the dates named, so a stuck homepage is a red X the same day
instead of a reader noticing it.

    dispatch_feed_land.py --land      merge open feed PRs into docs/videos/videos.json
    dispatch_feed_land.py --stale     fail if Dispatch released a film the feed does not carry
    dispatch_feed_land.py --self-test hermetic, no network
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FEED = REPO_ROOT / "docs" / "videos" / "videos.json"
DOCKET = os.environ.get("GITHUB_REPOSITORY", "Talonsturgill/TexasAIDocket")
DISPATCH = "Talonsturgill/TexasAIDispatch"
OWNER = "Talonsturgill"
TITLE = "Dispatch feed:"
# A feed PR may only touch the feed and the pages the site program regenerates from it.
ALLOWED_FILES = {
    "docs/videos/videos.json",
    "docs/videos/index.html",
    "docs/index.html",
    "docs/sitemap-video.xml",
}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REQUIRED = ("id", "date", "title", "caption", "video", "poster")


def gh(path: str) -> object:
    out = subprocess.run(["gh", "api", path], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def entry_problems(e: object) -> list[str]:
    """Why an entry from a PR may not be published, or [] when it may."""
    if not isinstance(e, dict):
        return ["the entry is not an object"]
    out = [f"missing {k}" for k in REQUIRED if not isinstance(e.get(k), str) or not e[k].strip()]
    if out:
        return out
    d = e["date"]
    if not DATE.match(d):
        out.append(f"date {d!r} is not YYYY-MM-DD")
    if not e["id"].startswith(d + "-"):
        out.append(f"id {e['id']!r} does not start with its date")
    for k in ("video", "poster", "video_mobile", "poster_thumb"):
        v = e.get(k)
        if v is not None and not (isinstance(v, str) and v.startswith(f"/runs/{d}/")):
            out.append(f"{k} {v!r} is not under /runs/{d}/")
    return out


def merge(main_feed: dict, candidates: list[dict]) -> tuple[dict, list[str]]:
    """Prepend the candidates main does not carry yet, newest first. Returns the feed and the ids added."""
    have = {v.get("id") for v in main_feed.get("videos", [])}
    have_dates = {v.get("date") for v in main_feed.get("videos", [])}
    new: dict[str, dict] = {}
    for e in candidates:
        if e["id"] in have or e["id"] in new or e["date"] in have_dates:
            continue
        new[e["id"]] = e
    added = sorted(new.values(), key=lambda e: (e["date"], e["id"]), reverse=True)
    feed = dict(main_feed)
    feed["videos"] = added + list(main_feed.get("videos", []))
    return feed, [e["id"] for e in added]


def write_feed(feed: dict) -> None:
    FEED.write_text(json.dumps(feed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def open_feed_prs() -> list[dict]:
    prs = gh(f"repos/{DOCKET}/pulls?state=open&per_page=100")
    out = []
    for pr in prs:  # type: ignore[union-attr]
        if not pr["title"].startswith(TITLE):
            continue
        if pr["user"]["login"] != OWNER or pr["head"]["repo"]["full_name"] != DOCKET:
            print(f"skip #{pr['number']}: not the owner's same-repo feed PR")
            continue
        files = {f["filename"] for f in gh(f"repos/{DOCKET}/pulls/{pr['number']}/files?per_page=100")}  # type: ignore[union-attr]
        if not files <= ALLOWED_FILES:
            print(f"skip #{pr['number']}: touches {sorted(files - ALLOWED_FILES)}")
            continue
        out.append(pr)
    return sorted(out, key=lambda p: p["number"])


def pr_entries(pr: dict) -> list[dict]:
    blob = gh(f"repos/{DOCKET}/contents/docs/videos/videos.json?ref={pr['head']['sha']}")
    feed = json.loads(base64.b64decode(blob["content"]))  # type: ignore[index]
    return list(feed.get("videos", []))


def land() -> int:
    main_feed = json.loads(FEED.read_text("utf-8"))
    have = {v.get("id") for v in main_feed.get("videos", [])}
    candidates: list[dict] = []
    wanted: dict[int, set[str]] = {}
    for pr in open_feed_prs():
        fresh = [e for e in pr_entries(pr) if isinstance(e, dict) and e.get("id") not in have]
        bad = {e.get("id", "?"): entry_problems(e) for e in fresh if entry_problems(e)}
        if bad:
            print(f"::warning::#{pr['number']} left open, its entries do not check: {bad}")
            continue
        candidates += fresh
        wanted[pr["number"]] = {e["id"] for e in fresh}
    feed, added = merge(main_feed, candidates)
    # A PR is closed only when everything it carried is now on main. One whose film was skipped
    # (a second film for a date the feed already has) stays open for a person to look at.
    landed = [n for n, ids in wanted.items() if ids <= set(added)]
    for n, ids in wanted.items():
        if not ids <= set(added):
            print(f"::warning::#{n} left open, {sorted(ids - set(added))} was not added")
    if added:
        write_feed(feed)
    print(f"added {added or 'nothing'} from PRs {landed or 'none'}")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"prs={' '.join(map(str, landed))}\n")
            fh.write(f"added={' '.join(added)}\n")
    return 0


GRACE_HOURS = 4  # the routine opens its feed PR about an hour after the film lands on Dispatch


def newest_released_film() -> tuple[str, float] | None:
    """The newest Dispatch edition with a film on main, and how many hours ago that film landed."""
    import datetime as dt
    runs = gh(f"repos/{DISPATCH}/contents/runs")
    dates = sorted((r["name"] for r in runs if r["type"] == "dir" and DATE.match(r["name"])), reverse=True)  # type: ignore[union-attr]
    for d in dates[:5]:
        commits = gh(f"repos/{DISPATCH}/commits?path=runs/{d}/dispatch.mp4&per_page=1")
        if commits:
            when = dt.datetime.fromisoformat(commits[0]["commit"]["committer"]["date"].replace("Z", "+00:00"))  # type: ignore[index]
            return d, (dt.datetime.now(dt.timezone.utc) - when).total_seconds() / 3600
    return None


def stale_problem(feed_newest: str | None, released: tuple[str, float] | None, waiting: set[str]) -> str | None:
    if not released:
        return None
    day, age = released
    if (feed_newest and feed_newest >= day) or day in waiting or age < GRACE_HOURS:
        return None
    return (f"Dispatch released the {day} film {age:.0f} hours ago but the site feed stops at "
            f"{feed_newest} and no open feed PR carries it, so the homepage video is stuck")


def stale() -> int:
    feed = json.loads(FEED.read_text("utf-8"))
    newest = max((v.get("date", "") for v in feed.get("videos", [])), default=None)
    waiting = {e.get("date") for pr in open_feed_prs() for e in pr_entries(pr) if isinstance(e, dict)}
    problem = stale_problem(newest, newest_released_film(), waiting)
    if problem:
        print(f"::error::{problem}")
        return 1
    print(f"feed is current, newest film {newest}")
    return 0


def self_test() -> int:
    fails = 0

    def check(ok: bool, what: str) -> None:
        nonlocal fails
        print(f"  {'ok  ' if ok else 'FAIL'}  {what}")
        fails += not ok

    def film(d: str, slug: str) -> dict:
        return {"id": f"{d}-{slug}", "date": d, "title": slug, "caption": "c",
                "video": f"/runs/{d}/dispatch.mp4", "poster": f"/runs/{d}/poster.png",
                "video_mobile": f"/runs/{d}/dispatch-720.mp4"}

    main = {"media_base": "m", "videos": [film("2026-12-02", "b"), film("2026-12-01", "a")]}
    pr597 = [film("2026-12-03", "c")] + main["videos"]
    pr599 = [film("2026-12-04", "d")] + main["videos"]
    feed, added = merge(main, pr597 + pr599)
    check(added == ["2026-12-04-d", "2026-12-03-c"], "two PRs cut from the same main both land, newest first")
    check([v["date"] for v in feed["videos"]] == ["2026-12-04", "2026-12-03", "2026-12-02", "2026-12-01"],
          "the feed keeps its order and nothing is dropped")
    check(feed["media_base"] == "m", "the rest of the feed is untouched")
    _, again = merge(feed, pr597 + pr599)
    check(again == [], "landing twice adds nothing")
    _, dup = merge(main, [film("2026-12-02", "retitled")])
    check(dup == [], "a second film for a date the feed already has is not added")
    check(entry_problems(film("2026-12-03", "c")) == [], "a good entry passes")
    check(bool(entry_problems({**film("2026-12-03", "c"), "video": "https://evil.example/x.mp4"})),
          "a video outside the edition's run folder is refused")
    check(bool(entry_problems({**film("2026-12-03", "c"), "caption": ""})), "an empty caption is refused")
    check(bool(entry_problems({**film("2026-12-03", "c"), "id": "x"})), "an id without its date is refused")
    check(bool(entry_problems("nope")), "a non-object is refused")
    check(stale_problem("2026-12-02", ("2026-12-04", 12.0), set()) is not None, "a released film missing from the feed fails")
    check(stale_problem("2026-12-02", ("2026-12-04", 12.0), {"2026-12-04"}) is None, "a film waiting in a feed PR does not fail yet")
    check(stale_problem("2026-12-02", ("2026-12-04", 1.0), set()) is None, "a film the routine is still publishing gets its grace")
    check(stale_problem("2026-12-04", ("2026-12-04", 12.0), set()) is None, "a current feed passes")
    check(stale_problem("2026-12-04", None, set()) is None, "no released film reads as nothing to do")
    print(f"dispatch_feed_land self-test: {'all passed' if not fails else f'{fails} failed'}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--land", action="store_true")
    g.add_argument("--stale", action="store_true")
    g.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    return land() if a.land else stale()


if __name__ == "__main__":
    sys.exit(main())
