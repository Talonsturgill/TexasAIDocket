#!/usr/bin/env python3
"""summaries.py: which AI bills need a plain-English summary, and whether the ones written hold up.

THE SPLIT. `tlo_text.py` stores each AI bill's latest text in `ledger/bills/text/<slug>.json`.
The daily routine reads that text and writes one short summary per bill into
`ledger/bills/summaries.json`. The bill pages print it under "What it would do".

    summaries.py --due              bills with text and no summary of that version, as JSON
    summaries.py --check            every stored summary is well formed and matches a bill
    summaries.py --self-test        prove --due and --check can go red

A SUMMARY SAYS WHAT THE BILL WOULD DO, FROM ITS TEXT. It never says whether the bill will pass,
who supports it, or whether it is good. It names the version it was written from, because a
committee substitute can change what a bill does, and a summary of the filed text must not be
read as a summary of the bill the House passed.

THE SHAPE, one record per slug:

    {"text": "...", "from_text_dated": "2026-11-10", "version": "I", "sha256": "<text hash>",
     "written_at": "2026-12-02", "title": "repealing data center sales tax breaks"}

`title` is optional. It is the plain-English subject the bill page's title carries after the
number ("Texas HB 1139, repealing data center sales tax breaks"), so the whole title has to fit
in the sixty characters a search result prints. Without it the page falls back to the first
sentence of `text`, cut at a whole word.

`sha256` is the hash of the stored text the summary was written from. When the text changes,
the bill is due again.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "ledger" / "bills"
TEXT_DIR = LEDGER / "text"
SUMMARIES = LEDGER / "summaries.json"

MIN_WORDS, MAX_WORDS = 25, 140
# The site's numeral gate allows a figure on a page only when something traced it. A summary's
# figures are traced to the bill text here, and the bill page authorises exactly those.
NUMERAL = re.compile(r"\d(?:[\d,]*\d)?(?:\.\d+)?")
# Outgoing copy on this site never carries these, and a summary is outgoing copy.
BANNED_CHARS = {"—": "an em dash", ";": "a semicolon", ":": "a colon"}
# The whole bill page title, "Texas HB 1139, <title>", is held to what a search result prints.
TITLE_MAX = 60
# A summary describes, it does not forecast or judge.
BANNED_WORDS = re.compile(r"\b(will pass|likely to pass|expected to pass|unlikely|odds|chance of|"
                          r"supporters|opponents|controversial|landmark|sweeping|groundbreaking)\b", re.I)


def _load(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def stored_texts() -> dict:
    out = {}
    if TEXT_DIR.is_dir():
        for p in sorted(TEXT_DIR.glob("*.json")):
            r = _load(p)
            if r.get("slug"):
                out[r["slug"]] = r
    return out


def due(texts: dict, summaries: dict, bills: dict) -> list[dict]:
    """Bills in the tracker with stored text whose summary is missing or was written from other text."""
    out = []
    for slug, t in sorted(texts.items()):
        if slug not in bills:
            continue
        s = summaries.get(slug) or {}
        if s.get("sha256") == t.get("sha256"):
            continue
        out.append({"slug": slug, "number": t["number"], "version": t["version"],
                    "version_words": t.get("version_words", ""),
                    "text_file": str((TEXT_DIR / f"{slug}.json").relative_to(ROOT)),
                    "sha256": t["sha256"], "had_summary": bool(s),
                    "caption": bills[slug].get("caption", "")})
    return out


def problems(summaries: dict, bills: dict, texts: dict) -> list[str]:
    bad = []
    for slug, s in sorted(summaries.items()):
        where = f"{slug}"
        if slug not in bills:
            bad.append(f"{where}: no such bill in the tracker")
            continue
        text = (s.get("text") or "").strip()
        n = len(text.split())
        if not (MIN_WORDS <= n <= MAX_WORDS):
            bad.append(f"{where}: {n} words, keep it between {MIN_WORDS} and {MAX_WORDS}")
        for ch, name in BANNED_CHARS.items():
            if ch in text:
                bad.append(f"{where}: contains {name}")
        m = BANNED_WORDS.search(text)
        if m:
            bad.append(f"{where}: says {m.group(0)!r}, which forecasts or judges")
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", s.get("from_text_dated") or ""):
            bad.append(f"{where}: from_text_dated is not an ISO date")
        if s.get("version") not in tuple("IHESF"):
            bad.append(f"{where}: version is not one of I H E S F")
        t = texts.get(slug)
        if t is None:
            bad.append(f"{where}: no stored text to have been written from")
            continue
        if not s.get("sha256"):
            bad.append(f"{where}: no sha256 of the text it was written from")
        body = t.get("text") or ""
        for num in sorted(set(NUMERAL.findall(text))):
            if not re.search(r"(?<![0-9.,])" + re.escape(num) + r"(?![0-9])", body):
                bad.append(f"{where}: the figure {num} is not in the bill text")
        bad.extend(title_problems(slug, s, bills[slug]))
    return bad


def title_problems(slug: str, s: dict, bill: dict) -> list[str]:
    """The optional short title is outgoing copy too, and it has to fit a search result."""
    if "title" not in s:
        return []
    title = " ".join(str(s.get("title") or "").split())
    if not title:
        return [f"{slug}: title is empty"]
    bad = []
    whole = f"Texas {bill.get('number') or slug.upper()}, {title}"
    if len(whole) > TITLE_MAX:
        bad.append(f"{slug}: the page title {whole!r} is {len(whole)} characters, "
                   f"keep it to {TITLE_MAX}")
    for ch, name in BANNED_CHARS.items():
        if ch in title:
            bad.append(f"{slug}: title contains {name}")
    if NUMERAL.search(title):
        bad.append(f"{slug}: title carries a figure, which the bill number already supplies")
    m = BANNED_WORDS.search(title)
    if m:
        bad.append(f"{slug}: title says {m.group(0)!r}, which forecasts or judges")
    return bad


def page_problems(summaries: dict) -> list[str]:
    """Render each summarised bill page exactly as the build does and run the site's own house
    style checks on it, so a summary that would turn the published build red is caught here.
    The page is judged as a whole (sentence length, comma rate, ranges), which is what CI judges."""
    site = ROOT / "scripts" / "site"
    for d in (site, site / "site_pages"):
        if str(d) not in sys.path:
            sys.path.insert(0, str(d))
    import house_style_check as hs  # noqa: E402
    import caption_check  # noqa: E402
    from site_pages.bills import bill_page, bills_ledger  # noqa: E402
    doc = bills_ledger() or {}
    today = dt.date.today().isoformat()
    bad = []
    for slug, s in sorted(summaries.items()):
        b = (doc.get("bills") or {}).get(slug)
        if not b:
            continue
        html, _ = bill_page(b, doc, today, s)
        found = caption_check.check(hs.our_prose(html)) + hs.orphan_problems(html)
        running = hs.our_sentences(html)
        found += caption_check.long_sentences(running)
        rate = caption_check.rate_problem(running, caption_check.SITE_COMMA_CEILING)
        if rate:
            found.append(rate)
        bad += [f"{slug}: page house style: {f}" for f in found]
    return bad


def self_test() -> int:
    fails = 0

    def expect(name, cond):
        nonlocal fails
        print(("ok    " if cond else "FAIL  ") + name)
        if not cond:
            fails += 1

    bills = {"hb-1": {"caption": "Relating to AI."}, "hb-2": {"caption": "Relating to deepfakes."}}
    texts = {"hb-1": {"slug": "hb-1", "number": "HB 1", "version": "I", "sha256": "a",
                      "text": "A notice must be sent within 30 days. The penalty is $1,000."},
             "hb-2": {"slug": "hb-2", "number": "HB 2", "version": "H", "sha256": "b"},
             "hb-9": {"slug": "hb-9", "number": "HB 9", "version": "I", "sha256": "c"}}
    good = ("This bill would require a state agency that uses an artificial intelligence system to make "
            "decisions about benefits to tell each person affected and to let that person ask for a human "
            "to review the decision before it takes effect.")
    sums = {"hb-1": {"text": good, "from_text_dated": "2026-11-10", "version": "I", "sha256": "a"},
            "hb-2": {"text": good, "from_text_dated": "2026-11-10", "version": "I", "sha256": "old"}}
    d = due(texts, sums, bills)
    expect("a summary of the current text is not due", "hb-1" not in [x["slug"] for x in d])
    expect("a summary of older text is due again", [x["slug"] for x in d] == ["hb-2"])
    expect("a bill outside the tracker is never due", "hb-9" not in [x["slug"] for x in d])
    expect("a missing summary is due", [x["slug"] for x in due(texts, {}, bills)] == ["hb-1", "hb-2"])
    expect("a good summary passes", problems({"hb-1": sums["hb-1"]}, bills, texts) == [])
    bad = dict(sums["hb-1"], text=good + " It is likely to pass.")
    expect("a forecast is refused", any("forecasts" in p for p in problems({"hb-1": bad}, bills, texts)))
    expect("a colon is refused",
           any("colon" in p for p in problems({"hb-1": dict(sums["hb-1"], text=good.replace(" to tell", ": tell"))},
                                               bills, texts)))
    expect("a one-liner is refused",
           any("words" in p for p in problems({"hb-1": dict(sums["hb-1"], text="It bans AI.")}, bills, texts)))
    with_fig = dict(sums["hb-1"], text=good + " It must answer within 30 days.")
    expect("a figure the bill states is allowed", problems({"hb-1": with_fig}, bills, texts) == [])
    made_up = dict(sums["hb-1"], text=good + " It must answer within 45 days.")
    expect("a figure the bill never states is refused",
           any("45" in p for p in problems({"hb-1": made_up}, bills, texts)))
    expect("an unknown bill is refused", problems({"hb-7": sums["hb-1"]}, bills, texts) != [])
    titled = dict(sums["hb-1"], title="state notice before AI benefit decisions")
    expect("a short plain title passes", problems({"hb-1": titled}, bills, texts) == [])
    long_title = dict(sums["hb-1"], title="a very long plain English title that runs past the cut")
    expect("a title past sixty characters is refused",
           any("characters" in p for p in problems({"hb-1": long_title}, bills, texts)))
    expect("a title with a colon is refused",
           any("colon" in p for p in problems({"hb-1": dict(titled, title="AI: notices")},
                                               bills, texts)))
    expect("a title with a figure is refused",
           any("figure" in p for p in problems({"hb-1": dict(titled, title="notice in 30 days")},
                                                bills, texts)))
    print(f"summaries self-test: {'all passed' if not fails else f'{fails} failure(s)'}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--due", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    bills = (_load(LEDGER / "tx.json").get("bills") or {})
    summaries = _load(SUMMARIES).get("bills") or {}
    texts = stored_texts()
    if a.due:
        print(json.dumps(due(texts, summaries, bills), indent=1, ensure_ascii=False))
        return 0
    if a.check:
        bad = problems(summaries, bills, texts) + page_problems(summaries)
        for b in bad:
            print(f"summaries: {b}")
        print(f"summaries: {len(summaries)} checked, {len(bad)} problem(s)")
        return 1 if bad else 0
    ap.error("--due, --check or --self-test")


if __name__ == "__main__":
    sys.exit(main())
