#!/usr/bin/env python3
"""indexnow.py — tell the engines a page changed, instead of waiting to be crawled.

WHY

A crawler reaches a small site on its own schedule, which for a new domain is measured in days
to weeks. This record's most perishable content is a comment window with a close date on it, so
a decision that lands on Monday and closes on Friday is worth nothing if it is indexed the
following month.

IndexNow inverts that. One POST names the changed URLs and they are queued for fetch in minutes.

WHO ACTUALLY HONOURS IT, said accurately rather than optimistically. Bing, Yandex, Seznam and
Naver share one IndexNow pool, and Bing's index is what several answer engines are built on.
**Google does not participate** and has said so. So this does not touch the engine the owner
named, and pretending otherwise would be exactly the unverifiable claim this project refuses.
What reaches Google faster is the sitemap, the feeds and the internal linking, which are the
other waves of this work.

THE KEY IS A COMMITTED CONSTANT, NOT A GENERATED ONE. IndexNow verifies ownership by fetching
`https://<host>/<key>.txt` and matching its contents to the key in the request. A key generated
at build time would change on every build, so the file served and the key submitted would drift
apart within one deploy, and every submission would fail verification. It is public by design:
it proves control of the host, it is not a secret, and it grants nothing but the right to say
"this page changed".

FAILS SOFT, DELIBERATELY. A refused submission must never fail a deploy. The site being live is
the product and a crawl hint is a courtesy on top of it, so every network path here reports and
returns zero unless `--strict` is passed.

    indexnow.py --dry-run            # print what would be sent
    indexnow.py --since 2026-08-01   # only urls whose lastmod is on or after
    indexnow.py                      # submit every url in the sitemap
    indexnow.py --self-test
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DOCS = REPO_ROOT / "docs"
ENDPOINT = "https://api.indexnow.org/IndexNow"

# Generated once, committed, and never rotated without also changing the file the build writes.
# Hex only and 32 characters, which is what the protocol accepts.
KEY = "b7d41f6a2c8e45739af0d51e6c3b8a92"
KEY_FILE = f"{KEY}.txt"

# The protocol's own ceiling on one request.
MAX_URLS = 10_000


def key_file_contents() -> str:
    """What is served at /<key>.txt. The key and nothing else, which is the whole spec."""
    return KEY + "\n"


def sitemap_urls(sitemap: Path | None = None, since: str | None = None) -> list:
    """Every url in the built sitemap, optionally only those changed on or after `since`."""
    sm = sitemap or (DOCS / "sitemap.xml")
    xml = sm.read_text(encoding="utf-8")
    out = []
    for block in re.findall(r"<url>(.*?)</url>", xml, re.S):
        loc = re.search(r"<loc>(.*?)</loc>", block)
        if not loc:
            continue
        if since:
            mod = re.search(r"<lastmod>(\d{4}-\d{2}-\d{2})", block)
            if not mod or mod.group(1) < since:
                continue
        out.append(loc.group(1))
    return out


# A previous sitemap smaller than this is not trusted as "what was live". An empty or broken
# fetch would otherwise make every url look new and send the whole site on every deploy, which
# is the flood the `since` filter exists to prevent.
MIN_PREVIOUS = 100


def new_urls(current: list, previous: Path | None) -> list:
    """Urls in the current sitemap that the previously published sitemap did not list.

    WHY (2026-12-02). `since` only catches a url whose lastmod is today, and a page with no
    honest date carries no lastmod. Every bill page and every agency AI page is in that set, so
    the 119 of them published on 2026-12-01 were never sent to Bing at all, and no future bill
    or purchase order would have been either. A brand new page is exactly what a crawler most
    needs to hear about, so a url that was not in the live sitemap before this deploy is sent
    whether or not it carries a date.
    """
    if not previous or not previous.exists():
        return []
    try:
        before = set(sitemap_urls(previous))
    except (OSError, UnicodeDecodeError):
        return []
    if len(before) < MIN_PREVIOUS:
        print(f"indexnow: the previous sitemap listed {len(before)} url(s), too few to trust; "
              f"sending only what changed", file=sys.stderr)
        return []
    return [u for u in current if u not in before]


def merge(*lists: list) -> list:
    """One list, first appearance wins, so the order a reader would recognise is kept."""
    seen, out = set(), []
    for lst in lists:
        for u in lst:
            if u not in seen:
                seen.add(u)
                out.append(u)
    return out


def payload(host: str, urls: list) -> dict:
    return {
        "host": host,
        "key": KEY,
        "keyLocation": f"https://{host}/{KEY_FILE}",
        "urlList": urls[:MAX_URLS],
    }


def submit(host: str, urls: list, *, dry: bool = False, strict: bool = False) -> int:
    if not urls:
        print("indexnow: nothing to submit")
        return 0
    body = payload(host, urls)
    if dry:
        print(f"indexnow: would submit {len(body['urlList'])} url(s) for {host}")
        for u in body["urlList"][:10]:
            print(f"  {u}")
        if len(body["urlList"]) > 10:
            print(f"  ... and {len(body['urlList']) - 10} more")
        return 0
    req = urllib.request.Request(
        ENDPOINT, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8",
                 "User-Agent": f"{host} IndexNow submitter"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"indexnow: {r.status} for {len(body['urlList'])} url(s)")
            return 0
    except (urllib.error.URLError, OSError) as exc:
        # FAILS SOFT. The site is live either way and a crawl hint is not worth a red deploy.
        print(f"indexnow: submission did not go through ({exc}). The site is published and "
              f"this is a courtesy on top of it.", file=sys.stderr)
        return 1 if strict else 0


def self_test() -> int:
    failures = 0

    def ok(label, cond, extra=""):
        nonlocal failures
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + extra}")
        if not cond:
            failures += 1

    ok("the key is 32 hex characters, which is what the protocol accepts",
       len(KEY) == 32 and re.fullmatch(r"[0-9a-f]{32}", KEY) is not None, KEY)
    ok("the served file is the key and nothing else",
       key_file_contents().strip() == KEY)
    ok("the key file is named for the key",
       KEY_FILE == f"{KEY}.txt")

    b = payload("example.com", ["https://example.com/a/", "https://example.com/b/"])
    ok("the payload names the host", b["host"] == "example.com")
    ok("...and where the key can be verified",
       b["keyLocation"] == f"https://example.com/{KEY_FILE}")
    ok("...and carries the urls", len(b["urlList"]) == 2)
    ok("a submission is capped at the protocol's ceiling",
       len(payload("h", [f"u{i}" for i in range(MAX_URLS + 50)])["urlList"]) == MAX_URLS)

    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False) as fh:
        fh.write('<urlset><url><loc>https://x/a/</loc><lastmod>2026-08-10</lastmod></url>'
                 '<url><loc>https://x/b/</loc><lastmod>2026-08-01</lastmod></url>'
                 '<url><loc>https://x/c/</loc></url></urlset>')
    sm = Path(fh.name)
    try:
        ok("every url is read out of the sitemap", len(sitemap_urls(sm)) == 3)
        ok("...and `since` keeps only what changed on or after it",
           sitemap_urls(sm, since="2026-08-05") == ["https://x/a/"],
           str(sitemap_urls(sm, since="2026-08-05")))
        ok("...treating an entry with no lastmod as not known to have changed",
           "https://x/c/" not in sitemap_urls(sm, since="2026-08-05"))

        with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False) as fh:
            fh.write("<urlset>" + "".join(f"<url><loc>https://x/{i}/</loc></url>"
                                          for i in range(MIN_PREVIOUS)) +
                     "<url><loc>https://x/a/</loc></url></urlset>")
        prev = Path(fh.name)
        cur = ["https://x/a/", "https://x/c/", "https://x/0/"]
        ok("a url the previous sitemap did not list is new, with or without a lastmod",
           new_urls(cur, prev) == ["https://x/c/"], str(new_urls(cur, prev)))
        prev.write_text("<urlset><url><loc>https://x/a/</loc></url></urlset>")
        ok("...but a previous sitemap too small to trust adds nothing",
           new_urls(cur, prev) == [], str(new_urls(cur, prev)))
        ok("...nor does one that could not be fetched",
           new_urls(cur, Path("/nonexistent/sitemap.xml")) == [])
        prev.unlink()
        ok("merging keeps each url once, in first-seen order",
           merge(["a", "b"], ["b", "c"]) == ["a", "b", "c"])
    finally:
        sm.unlink()

    ok("nothing is submitted for an empty list", submit("h", [], dry=True) == 0)
    ok("a dry run sends no request", submit("h", ["u"], dry=True) == 0)

    real = DOCS / "sitemap.xml"
    if real.exists():
        ok("the real sitemap parses to something", len(sitemap_urls(real)) > 50,
           str(len(sitemap_urls(real))))
        ok("...and the key file is served beside it", (DOCS / KEY_FILE).exists(),
           f"{KEY_FILE} is not in docs/, so every submission would fail verification")

    print("\nindexnow self-test: " + ("all passed" if not failures else f"{failures} FAILED"))
    return 0 if not failures else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--since", metavar="YYYY-MM-DD")
    ap.add_argument("--previous", metavar="SITEMAP", type=Path,
                    help="the sitemap that was live before this deploy; urls absent from it "
                         "are sent too")
    ap.add_argument("--prefix", action="append", default=[], metavar="PATH",
                    help="only urls under this path, such as bills/ (repeatable)")
    ap.add_argument("--host", default="texasaidocket.com")
    ap.add_argument("--strict", action="store_true",
                    help="fail the run if the submission does not go through")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    try:
        urls = sitemap_urls(since=a.since)
        if a.previous:
            urls = merge(urls, new_urls(sitemap_urls(), a.previous))
        if a.prefix:
            urls = [u for u in urls
                    if any(u.startswith(f"https://{a.host}/{p.lstrip('/')}") for p in a.prefix)]
    except OSError as exc:
        print(f"indexnow: cannot read the sitemap ({exc})", file=sys.stderr)
        return 2
    return submit(a.host, urls, dry=a.dry_run, strict=a.strict)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:                                            # noqa: BLE001
        print(f"indexnow: broke: {exc}", file=sys.stderr)
        sys.exit(2)
