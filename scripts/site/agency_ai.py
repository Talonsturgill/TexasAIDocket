#!/usr/bin/env python3
"""agency_ai.py — how Texas state agencies buy and use AI, read from the state's own registers.

WHAT THIS BEAT IS

The docket records DECISIONS. This register records PURCHASES: contracts, solicitations and
orders a Texas state agency reported to a state register, where the agency's own words describe
artificial intelligence. Nobody else keeps this list, and the reason is not secrecy. The facts are
public and scattered across registers that are each searchable one keyword at a time.

WHAT A ROW IS, AND WHAT IT IS NOT

A row is one official record, read by `scripts/agencyai/collect.py` from a register this project
is permitted to poll, kept only when `scripts/agencyai/classify.py` finds AI named in the agency's
own text. Every field on a page is copied from that record or computed from it. The plain English
summary is a template filled from those fields, so it can say nothing the record does not.

A row is NOT a finding that the agency deployed AI, that the money was spent, or that the system
works. A reported contract value is a ceiling the agency reported, and the page says so.

    agency_ai.py                 check the committed register
    agency_ai.py --self-test     prove the checks can go red
    agency_ai.py --fresh 7       rows first seen in the last seven days, for the daily routine
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "ledger" / "agencyai" / "records.json"
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December")
KINDS = {
    "contract": ("contract", "contracts"),
    "solicitation": ("solicitation", "solicitations"),
    "purchase": ("purchase", "purchases"),
    "award": ("award notice", "award notices"),
}
ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)+$")
REQUIRED = ("id", "source", "kind", "agency", "title", "url", "first_seen", "ai")
# Never in a row. A register lists people (a purchaser, a contact, a phone line), and this
# project publishes agencies and vendors, never the staff who filed the paperwork.
PERSONAL = re.compile(r"\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}|[\w.+-]+@[\w-]+\.[\w.]+")
PERSON_FIELDS = ("contact", "contact_name", "buyer", "purchaser", "email", "phone")


def load(path: Path = LEDGER) -> dict:
    if not path.exists():
        return {"records": [], "sources": {}}
    return json.loads(path.read_text(encoding="utf-8"))


def published(data: dict) -> list[dict]:
    """The rows a reader sees, newest first. HOLD rows never reach a page on a keyword alone."""
    rows = [r for r in data.get("records") or [] if (r.get("ai") or {}).get("tier") == "publish"]
    return sorted(rows, key=lambda r: (r.get("date") or r["first_seen"], r["id"]), reverse=True)


def held(data: dict) -> list[dict]:
    return [r for r in data.get("records") or [] if (r.get("ai") or {}).get("tier") == "hold"]


def n0(v) -> str:
    return f"{int(v):,}"


def money(v) -> str:
    """Whole dollars with separators, rounded half up. The rule is stated on the index page."""
    if v is None:
        return ""
    return f"${int(float(v) + 0.5):,}"


def ordinal(iso: str | None) -> str:
    if not iso:
        return ""
    y, m, d = (int(x) for x in str(iso)[:10].split("-"))
    suf = "th" if 11 <= d <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(d % 10, "th")
    return f"{MONTHS[m - 1]} {d}{suf}, {y}"


def plain(text: str) -> str:
    """House punctuation on a value the site writes in its own voice. Quotes are never touched."""
    t = re.sub(r"\s+", " ", str(text or "")).strip()
    t = t.replace("—", " to ").replace("–", " to ")
    t = t.replace(";", ",").replace(":", "")
    return t.strip(" ,")


# A company's legal suffix after a comma ("LEO Technologies, LLC") reads in prose without the
# comma and means the same company. The record's own spelling stays in the quoted fields.
_SUFFIX = re.compile(r",\s*(LLC|L\.L\.C\.|Inc\.?|Incorporated|Corp\.?|Corporation|Co\.?|Ltd\.?|"
                     r"LP|L\.P\.|LLP|PLLC|PC|P\.C\.|NA|N\.A\.)(?=$|[\s,.])", re.I)


def name(text: str) -> str:
    """A vendor or agency name in the site's own voice, legal suffix kept, its comma dropped."""
    return plain(_SUFFIX.sub(lambda m: " " + m.group(1), str(text or "")))


def listing(items) -> str:
    """One, two or three things as a reader says them. "A and B" or "A, B and C"."""
    items = [i for i in items if i]
    if len(items) <= 2:
        return " and ".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def quote(text: str, limit: int = 420) -> str:
    """The source's own words, whitespace collapsed, cut at a word with an ellipsis if long."""
    t = re.sub(r"\s+", " ", str(text or "")).strip()
    t = t.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    if len(t) <= limit:
        return t
    cut = t[:limit].rsplit(" ", 1)[0]
    return cut.rstrip(",;:") + "..."


def kind_word(r: dict) -> str:
    return KINDS.get(r.get("kind"), (r.get("kind") or "record",))[0]


def article(word: str) -> str:
    return "an" if word[:1].lower() in "aeiou" else "a"


def summary(r: dict, sources: dict) -> list[str]:
    """The plain English account of one row, as sentences, filled only from the row's fields.

    No sentence here may carry a figure or a name the row does not hold. The house rules hold
    too: no colon, no semicolon, no dash, and a date in the ordinal form.
    """
    src = (sources.get(r["source"]) or {}).get("name") or r["source"]
    agency = name(r["agency"])
    out = []
    words = listing([f'"{w}"' for w in (r["ai"].get("matched") or [])[:3]])
    if r.get("kind") == "purchase":
        what = listing([name(b) for b in (r.get("brands") or [])][:3]) or "products or services"
        lead = f"{agency} bought {what}"
        if r.get("vendor"):
            lead += f" from {name(r['vendor'])}"
        if r.get("contract"):
            lead += f" through DIR contract {plain(r['contract'])}"
        out.append(lead + ".")
        if r.get("amount") is not None:
            po = f" on purchase order {plain(r['ref'])}" if r.get("ref") and \
                r["ref"] != "no purchase order" else ""
            out.append(f"Vendors reported {money(r['amount'])} in sales{po} in the {src}.")
        if r.get("date"):
            first = f"The first order is dated {ordinal(r['date'])}"
            if r.get("last_order") and r["last_order"] != r["date"]:
                first += f" and the latest {ordinal(r['last_order'])}"
            out.append(first + ".")
        if words:
            out.append(f"It is listed here because the sales record names {words}.")
        return out
    if r.get("kind") == "contract":
        lead = f"DIR awarded contract {plain(r.get('contract') or r.get('ref') or r['title'])}"
        if r.get("vendor"):
            lead += f" to {name(r['vendor'])}"
        if r.get("solicitation"):
            lead += f" under solicitation {plain(r['solicitation'])}"
        out.append(lead + ".")
        out.append("State agencies and other Texas public customers can buy through it.")
        if r.get("start") and r.get("end"):
            out.append(f"It runs from {ordinal(r['start'])} to {ordinal(r['end'])}.")
        if words:
            out.append(f"It is listed here because the contract record names {words}.")
        return out
    k = kind_word(r)
    when = ordinal(r.get("date"))
    lead = f"{agency} {'posted' if r.get('kind') == 'solicitation' else 'reported'} {article(k)} {k}"
    if r.get("vendor"):
        lead += f" with {name(r['vendor'])}"
    lead += f" in the {src}"
    if when:
        lead += f", dated {when}"
    out.append(lead + ".")
    if r.get("amount") is not None:
        label = r.get("amount_label") or "reported value"
        out.append(f"The {label} is {money(r['amount'])}.")
    if r.get("start") and r.get("end"):
        out.append(f"It runs from {ordinal(r['start'])} to {ordinal(r['end'])}.")
    if words:
        out.append(f"It is listed here because the agency's own record names {words}.")
    return out


def numerals(data: dict) -> set[str]:
    """Every figure the pages may print, computed here so the numeral gate can authorise it."""
    rows = published(data)
    figs: set[str] = set()
    for r in rows:
        figs |= {money(r.get("amount")), r.get("date", "")[:4], (r.get("start") or "")[:4],
                 (r.get("end") or "")[:4], r["first_seen"][:4]}
        for f in ("date", "start", "end", "first_seen", "last_order", "last_seen"):
            if r.get(f):
                d = int(r[f][8:10])
                figs |= {str(d), r[f][:10]}
        if r.get("last_order"):
            figs.add(r["last_order"][:4])
        if r.get("lines") is not None:
            figs.add(n0(r["lines"]))
        for v in (r.get("title"), r.get("description"), r.get("agency"), r.get("vendor"),
                  r.get("ref"), r.get("id"), r.get("contract"), r.get("solicitation"),
                  " ".join(r.get("brands") or []), " ".join(r.get("products") or [])):
            figs |= set(re.findall(r"\d[\d,.]*", str(v or "")))
    t = totals(rows)
    figs |= {n0(t["rows"]), n0(t["agencies"]), n0(t["vendors"]), money(t["amount"]),
             n0(t["with_amount"])}
    for a in by_agency(rows):
        figs |= {n0(a["rows"]), money(a["amount"])}
    for s in (data.get("sources") or {}).values():
        figs |= set(re.findall(r"\d[\d,.]*", str(s.get("statute") or "")))
        figs |= set(re.findall(r"\d[\d,.]*", str(s.get("name") or "")))
    return {f for f in figs if f}


def totals(rows: list[dict]) -> dict:
    amts = [float(r["amount"]) for r in rows if r.get("amount") is not None]
    return {"rows": len(rows), "agencies": len({r["agency"] for r in rows}),
            "vendors": len({r["vendor"] for r in rows if r.get("vendor")}),
            "amount": sum(amts), "with_amount": len(amts)}


def by_agency(rows: list[dict]) -> list[dict]:
    out: dict[str, dict] = {}
    for r in rows:
        a = out.setdefault(r["agency"], {"agency": r["agency"], "rows": 0, "amount": 0.0})
        a["rows"] += 1
        a["amount"] += float(r.get("amount") or 0)
    return sorted(out.values(), key=lambda a: (-a["rows"], -a["amount"], a["agency"]))


def fresh(data: dict, days: int, today: str) -> list[dict]:
    """Published rows first seen in the window, oldest first. The daily routine's hook.

    The first collection reads years of history at once, and every row it finds is "first seen"
    that day. Those rows are the register's back catalogue, not news, so on the baseline day only
    a row whose own order or start date is recent counts as fresh.
    """
    t = dt.date.fromisoformat(today)
    start = (t - dt.timedelta(days=days)).isoformat()
    recent = (t - dt.timedelta(days=days + 45)).isoformat()
    base = data.get("baseline")

    def new(r):
        if r["first_seen"] < start:
            return False
        if base and r["first_seen"] == base:
            latest = max(r.get(k) or "" for k in ("date", "last_order", "start"))
            return latest >= recent
        return True
    return sorted((r for r in published(data) if new(r)),
                  key=lambda r: (r["first_seen"], r["id"]))


def problems(data: dict) -> list[str]:
    bad = []
    seen = set()
    sources = data.get("sources") or {}
    for r in data.get("records") or []:
        rid = r.get("id", "?")
        for f in REQUIRED:
            if not r.get(f):
                bad.append(f"{rid}: missing {f}")
        if rid in seen:
            bad.append(f"{rid}: duplicate id")
        seen.add(rid)
        if not ID.match(rid):
            bad.append(f"{rid}: id is not a lowercase slug")
        if r.get("source") not in sources:
            bad.append(f"{rid}: source {r.get('source')!r} is not declared")
        if r.get("kind") not in KINDS:
            bad.append(f"{rid}: unknown kind {r.get('kind')!r}")
        if not str(r.get("url", "")).startswith("https://"):
            bad.append(f"{rid}: url is not https")
        for f in PERSON_FIELDS:
            if f in r:
                bad.append(f"{rid}: carries a person field {f!r}")
        for f in ("title", "description", "agency", "vendor"):
            if PERSONAL.search(str(r.get(f) or "")):
                bad.append(f"{rid}: {f} carries a phone number or an email address")
        tier = (r.get("ai") or {}).get("tier")
        if tier not in ("publish", "hold"):
            bad.append(f"{rid}: a row that matched nothing has no place in the register")
        if tier == "publish" and not (r.get("ai") or {}).get("matched"):
            bad.append(f"{rid}: published without the words that decided it")
        for f in ("date", "start", "end", "first_seen", "last_seen"):
            if r.get(f):
                try:
                    dt.date.fromisoformat(str(r[f])[:10])
                except ValueError:
                    bad.append(f"{rid}: {f} is not a date")
        if r.get("amount") is not None:
            try:
                if float(r["amount"]) < 0:
                    bad.append(f"{rid}: negative amount")
            except (TypeError, ValueError):
                bad.append(f"{rid}: amount is not a number")
        # The words that published a row must be in the row. A match the text cannot show is
        # a claim nobody can check.
        text = " ".join(str(r.get(f) or "") for f in ("title", "description", "vendor"))
        for w in (r.get("ai") or {}).get("matched") or []:
            if w.lower() not in text.lower():
                bad.append(f"{rid}: matched words {w!r} are not in the row's own text")
    for key, s in sources.items():
        for f in ("name", "owner", "url"):
            if not s.get(f):
                bad.append(f"source {key}: missing {f}")
    return bad


def _sample() -> dict:
    return {
        "sources": {"dir_sales": {"name": "DIR cooperative contract sales reports",
                                  "owner": "Texas Department of Information Resources",
                                  "url": "https://data.texas.gov/d/a743-wj72"}},
        "records": [{
            "id": "dir-po-12345-abc123", "source": "dir_sales", "kind": "purchase",
            "agency": "Texas Workforce Commission", "vendor": "Example Vendor LLC",
            "brands": ["Example Chatbot"], "title": "Example Chatbot",
            "description": "Generative AI chatbot for claims", "contract": "DIR-CPO-0001",
            "ref": "PO-12345", "amount": 1250000.4, "lines": 3, "date": "2026-10-02",
            "last_order": "2026-10-20", "url": "https://data.texas.gov/d/a743-wj72",
            "first_seen": "2026-11-30", "last_seen": "2026-11-30",
            "ai": {"tier": "publish", "matched": ["Generative AI", "chatbot"], "rule_version": 1}}],
    }


def self_test() -> int:
    fails = 0

    def expect(name, cond):
        nonlocal fails
        if not cond:
            print(f"FAIL {name}")
            fails += 1

    good = _sample()
    expect("clean sample passes", problems(good) == [])
    s = " ".join(summary(good["records"][0], good["sources"]))
    expect("summary keeps house punctuation", not re.search(r"[;:—–]", s))
    expect("summary states the figure", "$1,250,000" in s)
    expect("summary uses the ordinal date", "October 2nd, 2026" in s)
    expect("figure is authorised", "$1,250,000" in numerals(good))
    for mutate, why in (
        (lambda r: r.update(email="a@b.gov"), "person field"),
        (lambda r: r.update(description="call 512-555-0100"), "phone in text"),
        (lambda r: r.update(url="http://x"), "http url"),
        (lambda r: r["ai"].update(matched=["neural network"]), "match not in text"),
        (lambda r: r.update(kind="rumor"), "unknown kind"),
        (lambda r: r.update(source="nowhere"), "undeclared source"),
        (lambda r: r["ai"].update(tier="none"), "no match"),
        (lambda r: r.update(amount=-4), "negative amount"),
        (lambda r: r.update(date="2026-13-40"), "bad date"),
    ):
        bad = json.loads(json.dumps(good))
        mutate(bad["records"][0])
        expect(f"goes red on {why}", problems(bad) != [])
    held_row = json.loads(json.dumps(good))
    held_row["records"][0]["ai"] = {"tier": "hold", "matched": ["chatbot"], "rule_version": 1}
    expect("hold rows are never published", published(held_row) == [])
    expect("fresh window", [r["id"] for r in fresh(good, 7, "2026-12-01")]
           == ["dir-po-12345-abc123"])
    backfill = dict(good, baseline="2026-11-30")
    old = dict(backfill["records"][0], id="dir-po-1-abc999", date="2019-05-01",
               last_order="2019-06-01")
    backfill["records"] = backfill["records"] + [old]
    expect("the first day's backfill of old orders is not news",
           [r["id"] for r in fresh(backfill, 7, "2026-12-01")] == ["dir-po-12345-abc123"])
    expect("fresh window closes", fresh(good, 0, "2026-12-05") == [])
    print(f"agency_ai self-test: {'ok' if not fails else f'{fails} failure(s)'}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--fresh", type=int, metavar="DAYS")
    ap.add_argument("--today", default=dt.date.today().isoformat())
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    data = load()
    if a.fresh is not None:
        rows = fresh(data, a.fresh, a.today)
        # EACH LEAD SAYS WHETHER A STORY ALREADY TOLD IT (owner, 2026-12-02). `covered` is not
        # news again unless the row itself moved, and `related` is context, never a reason.
        import coverage
        cov = {r["id"]: coverage.row_status(r) for r in rows}
        print(json.dumps([{**r, "summary": summary(r, data.get("sources") or {}),
                           "page": f"https://texasaidocket.com/agency-ai/{r['id']}/",
                           "coverage": (cov[r["id"]] or {}).get("status", "uncovered"),
                           "covered_by": [{k: x[k] for k in ("kind", "date", "title", "url")}
                                          for x in (cov[r["id"]] or {}).get("stories", [])]}
                          for r in rows], indent=2, ensure_ascii=False))
        return 0
    bad = problems(data)
    for b in bad:
        print(f"  {b}")
    print(f"agency_ai: {len(published(data))} published, {len(held(data))} held, "
          f"{len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
