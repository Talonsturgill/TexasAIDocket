#!/usr/bin/env python3
"""page_overlay.py: publish a copy-only page without waiting on the record's release.

WHY THIS EXISTS

The full release in pages.yml waits on every guard, and the docket's freshness gate is one of
them. That gate is right to hold docket pages back when a record is overdue for its re-check.
It is wrong to hold back a Services page whose words changed and whose facts come from no
ledger. On 2026-12-01 the shortened Services page sat merged and unpublished for a day while
five overdue docket records held the whole site. Owner's instruction, the same day, was to get
the Services page up and stop waiting on the docket re-check.

WHAT THIS DOES AND DELIBERATELY DOES NOT DO

It takes the site exactly as the last full release published it, then replaces only the
listed page files with main's built copy. Every docket page, data file and feed stays as the
guarded release left it, so no record reaches the web without its gate.

  1. Only pages under the allowed copy sections may be listed. Anything else is refused.
  2. A navigation link in an overlaid page that points to a section the live site does not
     have yet is dropped, so a reader never meets a dead link.
  3. Every remaining relative link and asset in an overlaid page must exist in the result.

The next full release from pages.yml publishes main's whole docs/ and supersedes this.
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

ALLOWED = ("services/", "about/")
NAV_LI = re.compile(r'<li><a href="((?:\.\./)*)([a-z0-9-]+)/"[^>]*>[^<]*</a></li>')
REF = re.compile(r'(?:href|src)="([^"#?]+)')


def allowed(page: str) -> bool:
    if ".." in page or page.startswith("/") or not page.endswith(".html"):
        return False
    return page.startswith(ALLOWED)


def drop_missing_nav(html: str, page: Path, site: Path) -> tuple[str, list[str]]:
    dropped = []

    def keep(m: re.Match) -> str:
        target = (page.parent / (m.group(1) + m.group(2))).resolve()
        if (target / "index.html").exists():
            return m.group(0)
        dropped.append(m.group(2))
        return ""

    return NAV_LI.sub(keep, html), dropped


def missing_refs(html: str, page: Path) -> list[str]:
    bad = []
    for ref in REF.findall(html):
        if re.match(r"^[a-z]+:", ref) or ref.startswith("//") or ref.startswith("/"):
            continue
        target = (page.parent / ref).resolve()
        if ref.endswith("/"):
            target = target / "index.html"
        if not target.exists():
            bad.append(ref)
    return bad


def overlay(base: Path, src: Path, pages: list[str]) -> list[str]:
    report = []
    for page in pages:
        if not allowed(page):
            raise SystemExit(f"page_overlay: refused {page}, only {', '.join(ALLOWED)} pages may skip the release")
        if not (src / page).is_file():
            raise SystemExit(f"page_overlay: {page} is not in main's built site")
        dest = base / page
        dest.parent.mkdir(parents=True, exist_ok=True)
        html, dropped = drop_missing_nav((src / page).read_text(encoding="utf-8"), dest, base)
        dest.write_text(html, encoding="utf-8")
        bad = missing_refs(html, dest)
        if bad:
            raise SystemExit(f"page_overlay: {page} links to files the published site lacks: {', '.join(sorted(set(bad)))}")
        report.append(f"{page}" + (f" (dropped nav links to {', '.join(sorted(set(dropped)))})" if dropped else ""))
    return report


def self_test() -> int:
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        base, src = t / "base", t / "src"
        for d in (base, src):
            for sub in ("services", "about", "grid"):
                (d / sub).mkdir(parents=True)
                (d / sub / "index.html").write_text("old", encoding="utf-8")
        (src / "bills").mkdir()
        (src / "bills" / "index.html").write_text("x", encoding="utf-8")
        (src / "services" / "index.html").write_text(
            '<ul><li><a href="../grid/">Grid</a></li><li><a href="../bills/">AI bills</a></li></ul>',
            encoding="utf-8")
        overlay(base, src, ["services/index.html"])
        out = (base / "services" / "index.html").read_text(encoding="utf-8")
        assert "../grid/" in out and "bills" not in out, out
        for bad in ("record/index.html", "../x.html", "services/../record/index.html"):
            try:
                overlay(base, src, [bad])
            except SystemExit:
                continue
            raise AssertionError(f"{bad} was not refused")
        (src / "services" / "index.html").write_text('<img src="../nope.png">', encoding="utf-8")
        try:
            overlay(base, src, ["services/index.html"])
        except SystemExit:
            pass
        else:
            raise AssertionError("a missing asset was not refused")
    print("page_overlay: self-test ok")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", help="the site as the last full release published it")
    ap.add_argument("--src", default="docs", help="main's built site")
    ap.add_argument("--pages", nargs="*", default=[])
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.base or not a.pages:
        ap.error("--base and --pages are required")
    for line in overlay(Path(a.base), Path(a.src), a.pages):
        print(f"page_overlay: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
