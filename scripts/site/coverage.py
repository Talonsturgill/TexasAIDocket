#!/usr/bin/env python3
"""coverage.py — what Texas AI Docket has already published, and which tracker leads it covers.

WHY THIS EXISTS (owner, December 2nd, 2026)

The two trackers, the agency AI register and the AI bill tracker, each find leads every morning,
and the stories, the daily deck, the daily film and the agency stories, are made from many
sources. Neither side knew about the other. A tracker could show a purchase as new on the day
after a deck told its story, and a story pipeline could not see what the trackers had found.
This module is the middle point. It reads what was PUBLISHED, from committed files only, and
answers two questions:

    which stories already cover this tracker lead, and
    which fresh tracker leads no story has covered yet.

A lead is one input among many for a story. Nothing here picks a story.

WHAT COUNTS AS A STORY

    deck          a shipped carousel, `runs/carousel/<date>/` through `site_context.load_runs`,
                  joined to its `ledger/carousel/topics.json` entry and its main docket item
    film          a Dispatch film in `docs/videos/videos.json`, with the entities the Dispatch
                  storyboard named, from the entry itself or from `ledger/coverage/films.json`
    agency story  a story the agency story automation published, from `ledger/agencystory/`

WHAT COVERED MEANS, and it is deliberately narrow

    agency AI row   COVERED when a story cites the row itself (its page, its data.texas.gov
                    rows, its id or its purchase order number beside the agency), or names the
                    agency, the vendor or a brand, and the reported amount together. RELATED when
                    a story names the agency and the vendor or a brand without the amount, which
                    is a story about the same buying and not this order.
    bill            COVERED when a story names the bill by number (HB 1139, House Bill 1139, its
                    capitol.texas.gov page or its page here) on or after the day it was filed in
                    the session the tracker reads. HB 149 of an earlier session is another bill.

A story dated before the lead existed never covers it.

    coverage.py stories [--json]                       every published story and what it names
    coverage.py leads --fresh 2 --today <d> [--json]   fresh tracker leads, uncovered first
    coverage.py leads --fresh 10 --uncovered           only the leads no story has covered
    coverage.py row <agency-ai-row-id>                 exit 3 when the row is already covered
    coverage.py bill <hb-1139 | "HB 1139">             exit 3 when the bill is already covered
    coverage.py --self-test                            prove the matching can go red
"""
from __future__ import annotations

import argparse
import datetime as dt
import functools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "site"))
SITE = "https://texasaidocket.com"
TOPICS = ROOT / "ledger" / "carousel" / "topics.json"
DOCKET = ROOT / "ledger" / "docket.json"
VIDEOS = ROOT / "docs" / "videos" / "videos.json"
FILMS = ROOT / "ledger" / "coverage" / "films.json"
AGENCYSTORY = ROOT / "ledger" / "agencystory"
AGENCYAI = ROOT / "ledger" / "agencyai" / "records.json"
BILLS = ROOT / "ledger" / "bills"

# DIR's brand column sometimes holds a category rather than a maker ("Services"), and a
# category word is in nearly every story. A brand on this list never names the seller.
GENERIC = {"services", "service", "software", "hardware", "products", "product", "solutions",
           "consulting", "support", "general", "software / general", "other", "it services"}
_KIND = {"hb": "HB", "sb": "SB", "hjr": "HJR", "sjr": "SJR", "hcr": "HCR", "scr": "SCR",
         "hr": "HR", "sr": "SR"}
_LONG = {"house bill": "HB", "senate bill": "SB", "house joint resolution": "HJR",
         "senate joint resolution": "SJR", "house concurrent resolution": "HCR",
         "senate concurrent resolution": "SCR", "house resolution": "HR",
         "senate resolution": "SR"}
_SHORT_BILL = re.compile(
    r"\b([hs])\.?\s?(j\.?\s?r|c\.?\s?r|b|r)\.?\s?0*(\d{1,5})\b", re.I)
_LONG_BILL = re.compile(
    r"\b(house|senate)\s+(bill|joint resolution|concurrent resolution|resolution)\s+"
    r"(?:no\.?\s*)?0*(\d{1,5})\b", re.I)
_URL_BILL = re.compile(r"[?&]bill=([a-z]{2,3})0*(\d{1,5})", re.I)
_URL_SESS = re.compile(r"[?&]legsess=(\d{2}[a-z0-9]?)", re.I)
_SLUG_BILL = re.compile(r"/bills/([a-z]{2,3})-0*(\d{1,5})/", re.I)


def norm(text) -> str:
    """Lower case, straight quotes, single spaces. Matching is on words, never on layout."""
    s = str(text or "").replace("’", "'").replace("‘", "'").replace(" ", " ")
    s = s.replace("“", '"').replace("”", '"').replace("&amp;", "&")
    return " " + " ".join(s.lower().split()) + " "


def has(text: str, phrase) -> bool:
    """A whole-word phrase in normalised text. "Texas Department of Insurance" never matches
    inside a longer agency name by accident of a substring, and an empty phrase matches nothing."""
    p = " ".join(str(phrase or "").lower().replace("’", "'").split())
    if len(p) < 3:
        return False
    return re.search(r"(?<![a-z0-9])" + re.escape(p) + r"(?![a-z0-9])", text) is not None


def bill_key(kind: str, number) -> str:
    k = re.sub(r"[^a-z]", "", str(kind).lower())
    k = _KIND.get(k, k.upper())
    return f"{k} {int(number)}"


def bills_named(text: str, urls=()) -> dict[str, set]:
    """Every bill a story names, as {"HB 1139": {sessions named, or "" when unsaid}}."""
    out: dict[str, set] = {}
    for m in _SHORT_BILL.finditer(text):
        k = re.sub(r"[^a-z]", "", (m.group(1) + m.group(2)).lower())
        if k in _KIND:
            out.setdefault(bill_key(k, m.group(3)), set()).add("")
    for m in _LONG_BILL.finditer(text):
        kind = _LONG.get(f"{m.group(1).lower()} {m.group(2).lower()}")
        if kind:
            out.setdefault(bill_key(kind, m.group(3)), set()).add("")
    for u in urls:
        u = str(u or "")
        sess = (_URL_SESS.search(u).group(1).upper() if _URL_SESS.search(u) else "")
        for m in _URL_BILL.finditer(u):
            if m.group(1).lower() in _KIND:
                out.setdefault(bill_key(m.group(1), m.group(2)), set()).add(sess)
        for m in _SLUG_BILL.finditer(u):
            if m.group(1).lower() in _KIND:
                out.setdefault(bill_key(m.group(1), m.group(2)), set()).add("")
    return out


def money_forms(amount) -> list[str]:
    """How a reported amount can appear in copy. "$43,512", "43,512", "$43,512.00"."""
    if amount is None:
        return []
    a = float(amount)
    forms = {f"${a:,.0f}", f"{a:,.0f}", f"${a:,.2f}"}
    if a >= 1_000_000:
        forms |= {f"${a / 1e6:.1f} million", f"${a / 1e6:.2f} million"}
    return sorted(f for f in forms if len(f.strip("$")) >= 4)


def _read(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _story(kind, sid, date, title, url, texts, urls=(), entities=(), counties=(), rows=()):
    blob = norm(" ".join(str(t) for t in texts if t))
    urls = sorted({str(u) for u in urls if u})
    return {"kind": kind, "id": sid, "date": str(date)[:10], "title": str(title or "").strip(),
            "url": url, "entities": sorted({str(x) for x in entities if x}),
            "counties": sorted({str(c) for c in counties if c}),
            "agencyai_rows": sorted({str(r) for r in rows if r}),
            "bills": sorted(bills_named(blob, urls)), "_text": blob, "_urls": urls,
            "_bills": bills_named(blob, urls)}


def _decks() -> list[dict]:
    from site_context import load_runs   # the site's own definition of a shipped deck
    topics = {}
    for t in (_read(TOPICS, {}).get("entries") or []):
        topics.setdefault(str(t.get("date")), []).append(t)
    items = {i["id"]: i for i in (_read(DOCKET, {}).get("items") or []) if i.get("id")}
    out = []
    for r in load_runs():
        claims = r.get("claims") or []
        tops = topics.get(r["date"], [])
        main = {t.get("docket_item") for t in tops} - {None}
        cited = {c.get("item_id") for c in claims} - {None}
        counties, ents, texts = set(), set(), [r.get("title"), r.get("hook"), r.get("story")]
        for block in r.get("prose") or []:
            texts += [x.get("text") for x in block]
        for c in claims:
            texts += [c.get("text"), c.get("quote"), c.get("document")]
        for t in tops:
            texts += [t.get("topic"), t.get("angle"), *(t.get("entities") or []),
                      *(t.get("keywords") or [])]
            ents.update(t.get("entities") or [])
        for iid in main:
            it = items.get(iid) or {}
            texts.append(it.get("title"))
        for iid in main | cited:
            counties.update(((items.get(iid) or {}).get("geography") or {}).get("counties") or [])
        out.append(_story("deck", f"deck-{r['date']}", r["date"], r.get("title"),
                          f"{SITE}/articles/{r['date']}/", texts,
                          urls=[c.get("url") for c in claims], entities=ents,
                          counties=counties))
    return out


def _films() -> list[dict]:
    feed = _read(VIDEOS, {})
    rows = feed.get("videos") if isinstance(feed, dict) else feed
    back = (_read(FILMS, {}).get("films") or {})
    out = []
    for v in rows or []:
        if not isinstance(v, dict) or not v.get("id"):
            continue
        extra = back.get(v["id"]) or {}
        ents = v.get("entities") or extra.get("entities") or []
        out.append(_story("film", f"film-{v['id']}", v.get("date"), v.get("title"),
                          f"{SITE}/videos/#{v['id']}",
                          [v.get("title"), v.get("caption"), extra.get("topic"), *ents],
                          entities=ents, counties=[v.get("county")]))
    return out


def _agency_stories(root: Path | None = None) -> list[dict]:
    """Stories the agency story automation published. Read tolerantly: any JSON file under
    `ledger/agencystory/` holding story records with a row id. A record without a page or a
    title is not a published story and is skipped."""
    out = []
    root = AGENCYSTORY if root is None else root
    if not root.is_dir():
        return out
    for f in sorted(root.rglob("*.json")):
        doc = _read(f, None)
        recs = doc if isinstance(doc, list) else (
            (doc or {}).get("stories") or (doc or {}).get("published") or
            ([doc] if isinstance(doc, dict) and doc.get("title") else []))
        if isinstance(recs, dict):
            recs = list(recs.values())
        for s in recs or []:
            if not isinstance(s, dict):
                continue
            # `ledger/agencystory/stories.json` (scripts/agencyai/stories.py) keys a story by the
            # register row's own id, titles it `headline` and serves it at its slug.
            row = (s.get("row_id") or s.get("row") or s.get("agencyai_id") or s.get("source_row")
                   or s.get("id"))
            rows = row if isinstance(row, list) else [row]
            title = s.get("title") or s.get("headline")
            url = s.get("url") or s.get("page") or s.get("path") or (
                f"/agency-ai/stories/{s['slug']}/" if s.get("slug") else None)
            if not (title and url and any(rows)):
                continue
            if url.startswith("/"):
                url = SITE + url
            elif not url.startswith("http"):
                url = f"{SITE}/{url.strip('/')}/"
            texts = [title, s.get("dek"), s.get("summary"), s.get("caption"),
                     *(s.get("paragraphs") or []), *(s.get("entities") or [])]
            out.append(_story("agency story", f"agencystory-{s.get('slug') or rows[0]}",
                              s.get("date") or s.get("published") or "", title, url, texts,
                              urls=[*(s.get("sources") or []), url], rows=rows,
                              entities=s.get("entities") or []))
    return out


@functools.lru_cache(maxsize=1)
def stories() -> tuple:
    """Every published story, oldest first. Cached for one process."""
    allx = _decks() + _films() + _agency_stories()
    return tuple(sorted(allx, key=lambda s: (s["date"], s["kind"], s["id"])))


def public(s: dict) -> dict:
    return {k: v for k, v in s.items() if not k.startswith("_")}


def _agency_name(text) -> str:
    import agency_ai
    return agency_ai.name(text)


def row_status(row: dict, pool=None) -> dict | None:
    """{"status": "covered"|"related", "stories": [...], "why": str} or None."""
    pool = stories() if pool is None else pool
    rid, ref = str(row.get("id") or ""), str(row.get("ref") or "")
    since = min(x for x in (row.get("date"), row.get("first_seen"), row.get("start"), "9999")
                if x)
    agency = [row.get("agency"), _agency_name(row.get("agency") or "")]
    makers = [row.get("vendor"), _agency_name(row.get("vendor") or ""),
              *(b for b in row.get("brands") or [] if norm(b).strip() not in GENERIC)]
    money = money_forms(row.get("amount"))
    covered, related = [], []
    for s in pool:
        if s["date"] < since[:10]:
            continue
        t, urls = s["_text"], " ".join(s["_urls"]).lower()
        named_agency = any(has(t, a) for a in agency)
        if rid and (rid in s["agencyai_rows"] or rid.lower() in urls or has(t, rid)):
            covered.append((s, "cites this purchase"))
        elif ref and (f"po_number={ref}".lower() in urls or (named_agency and has(t, ref))):
            covered.append((s, f"cites purchase order {ref}"))
        elif named_agency and any(has(t, m) for m in makers):
            if money and any(f.lower() in t for f in money):
                covered.append((s, "names the agency, the seller and the amount"))
            else:
                related.append((s, "names the agency and the seller"))
    if covered:
        return {"status": "covered", "stories": [public(s) for s, _ in covered],
                "why": covered[0][1]}
    if related:
        return {"status": "related", "stories": [public(s) for s, _ in related],
                "why": related[0][1]}
    return None


def bill_status(bill: dict, session: str = "", pool=None) -> dict | None:
    pool = stories() if pool is None else pool
    key = bill_key(*str(bill["number"]).split())
    hist = [h.get("date") for h in bill.get("history") or [] if h.get("date")]
    since = min(hist) if hist else (bill.get("status_date") or "")
    hit = []
    for s in pool:
        if since and s["date"] < since[:10]:
            continue
        sess = s["_bills"].get(key)
        if sess is None:
            continue
        if session and sess - {""} and session.upper() not in sess:
            continue
        hit.append(s)
    if not hit:
        return None
    return {"status": "covered", "stories": [public(s) for s in hit],
            "why": f"names {key}"}


def session_tag(doc: dict) -> str:
    s = doc.get("session") or ""
    return str(s.get("tag") or "") if isinstance(s, dict) else str(s)


def bills_doc() -> dict:
    doc = _read(BILLS / "tx.json", {})
    raw = doc.get("bills") or {}
    doc["bills"] = raw if isinstance(raw, dict) else {b["slug"]: b for b in raw}
    return doc


def leads(fresh_days: int, today: str) -> list[dict]:
    """Fresh tracker leads with their coverage, uncovered first, then related, then covered."""
    import agency_ai
    sys.path.insert(0, str(ROOT / "scripts" / "bills"))
    import moved
    data = agency_ai.load()
    out = []
    for r in agency_ai.fresh(data, fresh_days, today):
        c = row_status(r)
        out.append({"tracker": "agency AI register", "id": r["id"],
                    "lead": " ".join(agency_ai.summary(r, data.get("sources") or {})),
                    "first_seen": r["first_seen"], "page": f"{SITE}/agency-ai/{r['id']}/",
                    "source": r.get("rows_url") or r.get("url"),
                    "coverage": c["status"] if c else "uncovered",
                    "covered_by": [{k: s[k] for k in ("kind", "date", "title", "url")}
                                   for s in (c or {}).get("stories", [])]})
    doc = bills_doc()
    for b in moved.fresh(moved.load_changes(BILLS / "changes.jsonl"), doc["bills"],
                         fresh_days, today):
        c = bill_status(doc["bills"][b["slug"]], session_tag(doc))
        out.append({"tracker": "AI bill tracker", "id": b["slug"],
                    "lead": f'{b["number"]}, {", ".join(b["moved_words"])}. {b["caption"]}',
                    "first_seen": b["read_on"], "page": b["page"], "source": b["official_url"],
                    "coverage": c["status"] if c else "uncovered",
                    "covered_by": [{k: s[k] for k in ("kind", "date", "title", "url")}
                                   for s in (c or {}).get("stories", [])]})
    rank = {"uncovered": 0, "related": 1, "covered": 2}
    return sorted(out, key=lambda x: (rank[x["coverage"]], x["first_seen"], x["id"]))


def site_map() -> dict:
    """For the site build: {"rows": {row id: status}, "bills": {slug: status}}."""
    import agency_ai
    rows = {r["id"]: row_status(r) for r in agency_ai.published(agency_ai.load())}
    doc = bills_doc()
    bills = {s: bill_status(b, session_tag(doc)) for s, b in doc["bills"].items()}
    return {"rows": {k: v for k, v in rows.items() if v},
            "bills": {k: v for k, v in bills.items() if v}}


def published_record(cov: dict | None = None) -> dict:
    """The shared coverage record the site publishes at `/coverage/leads.json`.

    A pure function of committed files, so `site_fresh_check` can rebuild it byte for byte.
    It lists every published story with what it names, and every tracker lead with its dates and
    its coverage. Nothing in it is windowed by today's date: a reader of the file filters by
    `first_seen` itself. It carries no docket item, only the stories and leads already on pages.
    """
    import agency_ai
    cov = site_map() if cov is None else cov
    data = agency_ai.load()
    doc = bills_doc()

    def by(st):
        return [{k: x[k] for k in ("kind", "date", "title", "url")}
                for x in (st or {}).get("stories", [])]

    rows = [{"tracker": "agency AI register", "id": r["id"], "kind": r["kind"],
             "agency": agency_ai.name(r["agency"]),
             "seller": agency_ai.name(r.get("vendor") or r["title"]),
             "brands": [b for b in r.get("brands") or [] if norm(b).strip() not in GENERIC],
             "date": r.get("date") or r.get("start") or "", "first_seen": r["first_seen"],
             "page": f"{SITE}/agency-ai/{r['id']}/",
             "coverage": (cov["rows"].get(r["id"]) or {}).get("status", "uncovered"),
             "covered_by": by(cov["rows"].get(r["id"]))}
            for r in agency_ai.published(data)]
    bills = [{"tracker": "AI bill tracker", "id": slug, "number": b["number"],
              "caption": b.get("caption", ""), "status": b.get("status", ""),
              "date": (b.get("last_action") or {}).get("date") or b.get("status_date") or "",
              "page": f"{SITE}/bills/{slug}/",
              "coverage": (cov["bills"].get(slug) or {}).get("status", "uncovered"),
              "covered_by": by(cov["bills"].get(slug))}
             for slug, b in sorted(doc["bills"].items())]
    return {"_spec": {"version": 1, "writer": "scripts/site/coverage.py",
                      "law": "Read from published stories and the two trackers only. Covered "
                             "means a story already told the lead. A lead is one input among "
                             "many for a story, never the only one."},
            "stories": [{k: v for k, v in public(x).items()} for x in stories()],
            "leads": rows + bills}


def link_html(status: dict | None, esc) -> str:
    """One reader-facing sentence under a lead. Covered names the story, related says it is
    related, and nothing at all is printed for a lead no story has touched. House style holds
    here like everywhere, so no first person and no bare date."""
    if not status:
        return ""
    s = status["stories"][-1]
    word = "film" if s["kind"] == "film" else "story"
    a = f'<a href="{esc(s["url"])}">{esc(s["title"])}</a>'
    more = len(status["stories"]) - 1
    tail = (f", one of {more + 1} that name it" if more else "")
    if status["status"] == "covered":
        return f'<p class="covered">Texas AI Docket covered this in the {word} {a}{tail}.</p>'
    return f'<p class="covered">Related coverage is in the {word} {a}{tail}.</p>'


def mark_html(status: dict | None, esc) -> str:
    """The short marker a tracker table carries beside a lead."""
    if not status:
        return ""
    s = status["stories"][-1]
    label = "Covered" if status["status"] == "covered" else "Related story"
    return f' <a class="covmark" href="{esc(s["url"])}">{label}</a>'


def numerals(status_map: dict) -> set[str]:
    """Story titles are our own published copy. A page that links one may print its figures."""
    out = set()
    for group in status_map.values():
        for st in group.values():
            for s in st["stories"]:
                out.update(re.findall(r"\d[\d,.]*", s["title"]))
                out.add(s["title"])
    return out


def self_test() -> int:
    fails = []

    def ok(name, cond):
        print(f"  {'ok  ' if cond else 'FAIL'} {name}")
        if not cond:
            fails.append(name)

    deck = _story("deck", "deck-2026-12-05", "2026-12-05", "Cyber Command buys Claude",
                  f"{SITE}/articles/2026-12-05/",
                  ["Texas Cyber Command ordered Anthropic software worth $43,512 through "
                   "Carahsoft. House Bill 1139 would repeal the tax break."])
    old = _story("deck", "deck-2025-05-01", "2025-05-01", "TRAIGA", "u",
                 ["HB 149 passed the House"],
                 urls=["https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB149"])
    late89 = _story("deck", "deck-2026-12-06", "2026-12-06", "TRAIGA a year on", "u",
                    ["The law began as HB 149"],
                    urls=["https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB149"])
    near = _story("film", "film-x", "2026-12-05", "Cyber Command and Anthropic", "u",
                  ["Texas Cyber Command works with Anthropic tools"])
    row = {"id": "dir-1-ab", "agency": "Texas Cyber Command", "vendor": "Carahsoft Technology "
           "Corporation", "brands": ["Anthropic"], "amount": 43512.0, "date": "2026-05-19",
           "first_seen": "2026-12-01", "ref": "0000010255"}
    ok("agency, brand and amount together cover a row", (row_status(row, [deck]) or {}).get(
        "status") == "covered")
    ok("agency and brand without the amount are only related",
       (row_status(row, [near]) or {}).get("status") == "related")
    ok("a story dated before the order never covers it",
       row_status({**row, "date": "2026-12-09", "first_seen": "2026-12-09"}, [deck]) is None)
    ok("a cited row page covers it even with no names",
       (row_status(row, [_story("deck", "d", "2026-12-05", "t", "u", ["x"],
                                urls=[f"{SITE}/agency-ai/dir-1-ab/"])]) or {}).get(
           "status") == "covered")
    ok("a category in the brand column is not a seller",
       row_status({**row, "vendor": "Nagarro", "brands": ["Services"]},
                   [_story("deck", "d", "2026-12-05", "t", "u",
                           ["Texas Cyber Command services"])]) is None)
    ok("an unrelated agency is not covered",
       row_status({**row, "agency": "Texas Department of Transportation"}, [deck, near]) is None)
    bill = {"number": "HB 1139", "history": [{"date": "2026-11-13"}]}
    ok("a bill named in words is covered", (bill_status(bill, "90R", [deck]) or {}).get(
        "status") == "covered")
    ok("a bill named before it was filed is not",
       bill_status({"number": "HB 149", "history": [{"date": "2026-11-10"}]}, "90R", [old]) is None)
    ok("a bill of another session, by its own link, is not",
       bill_status({"number": "HB 149", "history": [{"date": "2026-11-10"}]}, "90R",
                   [late89]) is None)
    ok("HB 1139 never matches HB 113", bill_status({"number": "HB 113", "history": []}, "90R",
                                                   [deck]) is None)
    ok("S.B. 12 and Senate Bill 12 are the same bill",
       set(bills_named(norm("S.B. 12 and Senate Bill 12"))) == {"SB 12"})
    ok("an empty phrase matches nothing", not has(norm("anything"), ""))
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "stories.json").write_text(json.dumps({"stories": [
            {"id": "dir-1-ab", "slug": "cyber-command-buys-claude", "date": "2026-12-05",
             "headline": "Cyber Command buys Claude", "dek": "d", "paragraphs": ["p"]}]}))
        got = _agency_stories(Path(tmp))
        ok("an agency story record covers its own row at its own page",
           len(got) == 1 and got[0]["url"] == f"{SITE}/agency-ai/stories/cyber-command-buys-claude/"
           and (row_status(row, got) or {}).get("status") == "covered")
    print(f"coverage: {len(fails)} failure(s)")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("stories")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("leads")
    p.add_argument("--fresh", type=int, default=2, metavar="DAYS")
    p.add_argument("--today", default=dt.date.today().isoformat())
    p.add_argument("--uncovered", action="store_true")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("row")
    p.add_argument("id")
    p = sub.add_parser("bill")
    p.add_argument("bill")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd == "stories":
        allx = [public(s) for s in stories()]
        if a.json:
            print(json.dumps(allx, indent=2, ensure_ascii=False))
        else:
            for s in allx:
                extra = ", ".join(s["bills"] + s["agencyai_rows"])
                print(f'{s["date"]}  {s["kind"]:<12} {s["title"][:80]}'
                      + (f"  [{extra}]" if extra else ""))
            print(f"coverage: {len(allx)} published stories")
        return 0
    if a.cmd == "leads":
        rows = leads(a.fresh, a.today)
        if a.uncovered:
            rows = [r for r in rows if r["coverage"] == "uncovered"]
        if a.json:
            print(json.dumps(rows, indent=2, ensure_ascii=False))
        else:
            for r in rows:
                by = r["covered_by"][-1] if r["covered_by"] else None
                print(f'{r["coverage"].upper():<9} {r["tracker"]}: {r["lead"][:150]}')
                print(f'          {r["page"]}')
                if by:
                    print(f'          {r["coverage"]} by {by["kind"]} {by["date"]} '
                          f'"{by["title"]}" {by["url"]}')
            print(f"coverage: {len(rows)} lead(s) from the last {a.fresh} day(s). A lead is one "
                  "input among many, and a covered one is not news again unless it moved.")
        return 0
    if a.cmd == "row":
        import agency_ai
        row = next((r for r in agency_ai.load().get("records") or [] if r.get("id") == a.id), None)
        if row is None:
            print(f"coverage: no agency AI row {a.id}", file=sys.stderr)
            return 2
        st = row_status(row)
        print(json.dumps(st or {"status": "uncovered"}, indent=2, ensure_ascii=False))
        return 3 if st and st["status"] == "covered" else 0
    if a.cmd == "bill":
        doc = bills_doc()
        want = a.bill.lower().replace(" ", "-")
        b = doc["bills"].get(want) or next(
            (x for x in doc["bills"].values() if x["number"].lower() == a.bill.lower()), None)
        if b is None:
            print(f"coverage: no tracked bill {a.bill}", file=sys.stderr)
            return 2
        st = bill_status(b, session_tag(doc))
        print(json.dumps(st or {"status": "uncovered"}, indent=2, ensure_ascii=False))
        return 3 if st else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
