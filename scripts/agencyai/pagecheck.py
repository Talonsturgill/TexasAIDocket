#!/usr/bin/env python3
"""pagecheck.py — render the agency AI pages from the current ledger and run the site's gates.

The collector's pull request dry-run reads live data but writes nothing back, so the first time
real rows would meet the numeral gate and the house style check is the morning run's full site
build. A row that trips either there fails the run with nothing pushed. This renders just those
pages into a scratch directory and runs the same two checks, so the dry-run proves it first.

    pagecheck.py [--out DIR]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "site"))
import agency_ai as ag  # noqa: E402
import numeral_lint  # noqa: E402
import site_pages.agency_ai as pages  # noqa: E402


def pages_for(data: dict, today: str, stories: list[dict]) -> list[tuple[str, str, set]]:
    """Every agency AI page with the numerals its build authorises, the stories included."""
    nums = ag.numerals(data)
    rows = {r["id"]: r for r in ag.published(data)}
    stories = [s for s in stories if s["id"] in rows]
    by_row = {s["id"]: s for s in stories}

    def story_nums(s):
        return set(nums) | set(s.get("figures") or []) | \
            {s["date"], str(int(s["date"][8:10])), s["date"][:4]}
    index_nums = set(nums)
    for s in stories:
        index_nums |= story_nums(s)
    out = [("agency-ai/index.html", pages.agency_ai_index(data, today, stories), index_nums)]
    for r in rows.values():
        out.append((f"agency-ai/{r['id']}/index.html",
                    pages.agency_ai_item(r, data, today, by_row.get(r["id"])), nums))
    for s in stories:
        out.append((f"agency-ai/stories/{s['slug']}/index.html",
                    pages.agency_story_page(s, rows[s["id"]], data, today), story_nums(s)))
    return out


def check(out: Path, data: dict, today: str, stories: list[dict]) -> int:
    stray_total = 0
    written = pages_for(data, today, stories)
    for path, html, nums in written:
        f = out / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html, encoding="utf-8")
        # Only this beat's own copy. The masthead and footer carry site-wide figures the full
        # build authorises once for every page.
        m = re.search(r"<article.*?</article>", html, re.S)
        stray = numeral_lint.scan(m.group(0) if m else html, nums)
        if stray:
            stray_total += 1
            print(f"numeral gate: {path}: {', '.join(stray[:8])}")
    style = subprocess.run([sys.executable, str(ROOT / "scripts/site/house_style_check.py"),
                            "--docs", str(out)], capture_output=True, text=True)
    print((style.stdout + style.stderr).strip()[-6000:])
    print(f"pagecheck: {len(written)} page(s), {stray_total} with unauthorised numerals, "
          f"house style exit {style.returncode}")
    return 1 if stray_total or style.returncode else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--today", default=None)
    a = ap.parse_args()
    out = Path(a.out or tempfile.mkdtemp(prefix="agencyai-pages-"))
    data = ag.load()
    today = a.today or data.get("checked_at") or "2026-12-01"
    return check(out, data, today, ag.load_stories().get("stories") or [])


if __name__ == "__main__":
    sys.exit(main())
