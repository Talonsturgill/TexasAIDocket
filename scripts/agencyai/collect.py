#!/usr/bin/env python3
"""collect.py — the daily read of how Texas state agencies buy AI, from the state's own data.

WHAT IT READS, AND WHY THESE AND NOT OTHERS

The Texas Department of Information Resources runs the cooperative contracts most state agencies
buy technology through, and every vendor on those contracts files a monthly sales report. DIR
publishes the reports on the Texas Open Data Portal (data.texas.gov), one row per invoice line,
naming the buying agency, the vendor, the brand, the contract and the purchase order. That is the
closest thing Texas publishes to a live ledger of what agencies actually spend on AI.

  dir_sales      monthly vendor sales reports, fiscal 2026 on (a743-wj72) and the archive for
                 fiscal 2010 to 2025 (w64c-ndf7). One register row here is one purchase order.
  dir_contracts  the active cooperative contracts (vipt-h4ye). One row here is one contract DIR
                 awarded under its artificial intelligence solicitation.

WHAT IT DOES NOT READ, AND THE RULE THAT SAYS SO

`dir.texas.gov` names ClaudeBot in its robots file with `Disallow: /`, so DIR's own site is closed
to this project even though its data on data.texas.gov is open. The Comptroller's spending pages
sit under a broad disallow. The Electronic State Business Daily refused our fetcher on robots
grounds. The LBB contracts database is a script-only app with no documented feed. None of these
is worked around. `knowledge/shared/SOURCES_REGISTRY.md` holds the boundary and
`scripts/shared/crawl_boundary.py` is asked before every host here is fetched.

HOW A ROW IS KEPT

Only rows a State Agency bought. Higher education and local government buy through the same
contracts and are left out of this beat, which is about state agencies. A row is kept when it was
bought under DIR's artificial intelligence solicitation (DIR-CPO-TMP-441), or when
`classify.decide` finds AI named in the row's own brand, product or contract text. Nothing a
person filed survives the parser. Purchasers and contacts are not fields this keeps.

    collect.py --collect        read the sources and update ledger/agencyai/records.json
    collect.py --self-test      hermetic, on committed fixtures, no network
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "scripts" / "shared"))
import classify  # noqa: E402

LEDGER = ROOT / "ledger" / "agencyai" / "records.json"
FIXTURES = ROOT / "tests" / "fixtures" / "agencyai"
UA = "TexasAIDocket/1.0 (+https://texasaidocket.com)"
HOST = "https://data.texas.gov"
PAUSE = 1.1          # data.texas.gov asks for Crawl-delay 1
PAGE = 1000
AI_RFO = "DIR-CPO-TMP-441"
STATE = "State Agency"
SALES = (("a743-wj72", "fiscal 2026 on"), ("w64c-ndf7", "fiscal 2010 to 2025"))
CONTRACTS = "vipt-h4ye"
# Full text searches beside the solicitation filter. Each hit is classified on its own text, so a
# search term only widens what is READ, never what is published.
SEARCHES = ("artificial intelligence", "OpenAI", "Anthropic", "ChatGPT", "Copilot",
            "machine learning", "generative", "chatbot", "Gemini", "large language")
EARLIEST = dt.date(2009, 9, 1)

SOURCES = {
    "dir_sales": {
        "name": "DIR cooperative contract sales reports",
        "owner": "Texas Department of Information Resources",
        "url": "https://data.texas.gov/d/a743-wj72",
        "archive_url": "https://data.texas.gov/d/w64c-ndf7",
        "about": ("Vendors on DIR cooperative contracts report every sale to a public customer "
                  "each month. DIR publishes the reports on the Texas Open Data Portal."),
    },
    "dir_contracts": {
        "name": "DIR active cooperative contracts",
        "owner": "Texas Department of Information Resources",
        "url": "https://data.texas.gov/d/vipt-h4ye",
        "about": ("The contracts DIR has awarded that any Texas public customer may buy "
                  "through, with the solicitation each one came from."),
    },
}


# ---------------------------------------------------------------- fetching

def _boundary_ok(url: str) -> None:
    """Ask the project's registry first. A url it forbids is never fetched."""
    try:
        import crawl_boundary
    except ImportError:
        return
    verdict = crawl_boundary.forbidden(url)
    if verdict:
        raise PermissionError(f"crawl boundary refuses {url}: {verdict}")


_ROBOTS: dict[str, urllib.robotparser.RobotFileParser] = {}


def _robots_ok(url: str) -> None:
    parts = urllib.parse.urlsplit(url)
    base = f"{parts.scheme}://{parts.netloc}"
    if base not in _ROBOTS:
        rp = urllib.robotparser.RobotFileParser()
        try:
            body = _get(base + "/robots.txt", check=False)
            rp.parse(body.decode("utf-8", "replace").splitlines())
        except urllib.error.HTTPError as err:
            if err.code not in (404, 410):
                raise
            rp.parse([])
        _ROBOTS[base] = rp
    rp = _ROBOTS[base]
    for agent in (UA, "ClaudeBot"):
        if not rp.can_fetch(agent, url):
            raise PermissionError(f"robots.txt disallows {url} for {agent}")


def _get(url: str, *, check: bool = True) -> bytes:
    if check:
        _boundary_ok(url)
        _robots_ok(url)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    last = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
            time.sleep(PAUSE)
            return body
        except urllib.error.HTTPError as err:
            # A wrong dataset id is a 404, and a 404 is a schema break, never an empty day.
            if err.code in (400, 401, 403, 404):
                raise
            last = err
        except (urllib.error.URLError, TimeoutError) as err:
            last = err
        time.sleep(2 ** attempt * 3)
    raise RuntimeError(f"could not read {url}: {last}")


def soql(dataset: str, params: dict) -> str:
    return f"{HOST}/resource/{dataset}.json?" + urllib.parse.urlencode(params, safe="$,'=() ")\
        .replace(" ", "%20")


def rows(dataset: str, where: str = "", q: str = "") -> list[dict]:
    out: list[dict] = []
    offset = 0
    while True:
        params = {"$limit": PAGE, "$offset": offset, "$order": ":id"}
        if where:
            params["$where"] = where
        if q:
            params["$q"] = q
        batch = json.loads(_get(soql(dataset, params)))
        if not isinstance(batch, list):
            raise ValueError(f"{dataset}: expected a list, got {type(batch).__name__}")
        out += batch
        if len(batch) < PAGE:
            return out
        offset += PAGE


# ---------------------------------------------------------------- parsing

def _date(v, *, future: bool = False) -> str | None:
    """An ISO day from a Socrata floating timestamp, or None when the value is impossible.

    The sales reports carry vendor typed dates, and at least one reads 2926. A date outside the
    life of the dataset is dropped rather than published.
    """
    if not v:
        return None
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(v))
    if not m:
        return None
    try:
        d = dt.date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        return None
    # A contract may end years ahead. An order can't be placed years ahead.
    if d < EARLIEST or (not future and d > dt.date.today() + dt.timedelta(days=31)):
        return None
    return d.isoformat()


def _money(v) -> float | None:
    if v in (None, ""):
        return None
    try:
        return float(str(v).replace(",", "").replace("$", ""))
    except ValueError:
        return None


def _clean(v) -> str:
    return re.sub(r"\s+", " ", str(v or "")).strip()


def _slug(*parts: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", "-".join(p.lower() for p in parts if p)).strip("-")
    return re.sub(r"-{2,}", "-", s)


def _distinct(values) -> list[str]:
    seen: list[str] = []
    for v in values:
        v = _clean(v)
        if v and v.lower() not in (s.lower() for s in seen):
            seen.append(v)
    return seen


def sale_text(r: dict) -> list[str]:
    return [_clean(r.get(k)) for k in ("brand_name", "product_type", "product_subtype",
                                       "vendor_name", "reseller_name", "rfo_description")]


def purchases(raw: list[dict], dataset: str) -> list[dict]:
    """Invoice lines, grouped into one row per agency, contract and purchase order."""
    groups: dict[tuple, list[dict]] = {}
    for r in raw:
        if _clean(r.get("customer_type")) != STATE:
            continue
        key = (_clean(r.get("customer_name")), _clean(r.get("contract_number")),
               _clean(r.get("po_number")) or "no purchase order")
        groups.setdefault(key, []).append(r)
    out = []
    for (agency, contract, po), lines in groups.items():
        brands = _distinct(r.get("brand_name") for r in lines)
        products = _distinct(" / ".join(x for x in (_clean(r.get("product_type")),
                                                    _clean(r.get("product_subtype"))) if x)
                             for r in lines)
        rfo = _distinct(r.get("rfo_description") for r in lines)
        rfo_num = _distinct(r.get("rfo_number") for r in lines)
        vendors = _distinct(r.get("vendor_name") for r in lines)
        resellers = _distinct(r.get("reseller_name") for r in lines)
        title = ", ".join(brands) or ", ".join(vendors)
        description = " ".join(rfo)
        decision = classify.decide(title, description, " ".join(products), " ".join(vendors))
        if AI_RFO in rfo_num and decision["tier"] != "publish":
            # Bought under the AI solicitation. The solicitation's own title names AI, and it is
            # in `description`, so the words that published the row are on the page.
            decision = classify.decide(description)
        if decision["tier"] == "none":
            continue
        amounts = [_money(r.get("purchase_amount")) for r in lines]
        amounts = [a for a in amounts if a is not None]
        if amounts and sum(amounts) <= 0:
            # Credits and returns with no sale left standing are not purchases.
            continue
        dates = sorted(d for d in (_date(r.get("order_date")) for r in lines) if d)
        months = sorted(_distinct(r.get("reporting_month") for r in lines))
        digest = hashlib.sha1(f"{agency}|{contract}|{po}".encode()).hexdigest()[:6]
        out.append({
            "id": _slug("dir", po if po != "no purchase order" else contract, digest),
            "source": "dir_sales",
            "kind": "purchase",
            "agency": agency,
            "vendor": vendors[0] if vendors else None,
            "resellers": [x for x in resellers if x not in vendors],
            "brands": brands,
            "products": products,
            "title": title,
            "description": description,
            "contract": contract,
            "solicitation": rfo_num[0] if rfo_num else None,
            "ref": po,
            "amount": round(sum(amounts), 2) if amounts else None,
            "amount_label": "total of the sales vendors reported",
            "lines": len(lines),
            "date": dates[0] if dates else None,
            "last_order": dates[-1] if dates else None,
            "months": [months[0], months[-1]] if months else [],
            "dataset": dataset,
            "url": SOURCES["dir_sales"]["url" if dataset == SALES[0][0] else "archive_url"],
            "rows_url": soql(dataset, {"po_number": po, "contract_number": contract})
                        if po != "no purchase order" else None,
            "ai": decision,
        })
    return out


def contracts(raw: list[dict]) -> list[dict]:
    """One row per contract DIR awarded under the AI solicitation, however many lines it has."""
    by: dict[str, list[dict]] = {}
    for r in raw:
        num = _clean(r.get("contract_number"))
        if num:
            by.setdefault(num, []).append(r)
    out = []
    for num, lines in by.items():
        first = lines[0]
        vendor = _clean(first.get("primary_vendor_name") or first.get("vendor_name"))
        desc = " ".join(_distinct(r.get("rfo_description") for r in lines))
        kinds = _distinct(" / ".join(x for x in (_clean(r.get("contract_type")),
                                                 _clean(r.get("contract_subtype"))) if x)
                          for r in lines)
        title = f"{vendor} {num}".strip()
        decision = classify.decide(title, desc)
        if decision["tier"] == "none":
            continue
        # vipt-h4ye names these contract_start and contract_termination_date (read Nov 30, 2026).
        start = _date(first.get("contract_start") or first.get("contract_start_date"))
        end = _date(first.get("contract_termination_date") or first.get("contract_end_date"),
                    future=True)
        out.append({
            "id": _slug("dir-contract", re.sub(r"(?i)^dir-", "", num)),
            "source": "dir_contracts",
            "kind": "contract",
            "agency": "Texas Department of Information Resources",
            "vendor": vendor or None,
            "title": title,
            "description": desc,
            "contract_kinds": kinds,
            "contract": num,
            "solicitation": _clean(first.get("rfo_number")) or None,
            "ref": num,
            "amount": None,
            "date": start,
            "start": start,
            "end": end,
            "url": SOURCES["dir_contracts"]["url"],
            "rows_url": soql(CONTRACTS, {"contract_number": num}),
            "ai": decision,
        })
    return out


# ---------------------------------------------------------------- the ledger

STABLE = ("first_seen",)


def merge(old: dict, found: list[dict], today: str) -> dict:
    """Fold today's rows into the ledger. A row is never deleted, and first_seen never moves.

    Sales accrue month by month, so a purchase order's total moves. The page shows the current
    total and the day it was last read, and each change is kept in `amount_history` so a reader
    can see the figure grow rather than find it silently replaced.
    """
    prev = {r["id"]: r for r in old.get("records") or []}
    out = dict(prev)
    for r in found:
        r = dict(r)
        p = prev.get(r["id"])
        r["first_seen"] = p["first_seen"] if p else today
        r["last_seen"] = today
        hist = list((p or {}).get("amount_history") or [])
        if r.get("amount") is not None and (not hist or hist[-1]["amount"] != r["amount"]):
            hist.append({"seen": today, "amount": r["amount"]})
        if hist:
            r["amount_history"] = hist
        out[r["id"]] = r
    return {
        "_spec": {"version": 1, "note": "Texas state agency AI purchases and contracts, read "
                  "daily from official registers. Rows are never deleted. See "
                  "scripts/agencyai/collect.py."},
        "checked_at": today,
        "baseline": old.get("baseline") or today,
        "sources": {k: {**SOURCES[k], **((old.get("sources") or {}).get(k, {}) | {})}
                    for k in SOURCES},
        "records": sorted(out.values(), key=lambda r: r["id"]),
    }


def collect(today: str) -> int:
    old = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
    found: list[dict] = []
    status: dict[str, dict] = {}
    failures = 0
    # Sales: the AI solicitation, then each full text search, both current and archive.
    for dataset, span in SALES:
        try:
            raw = rows(dataset, where=f"rfo_number='{AI_RFO}' AND customer_type='{STATE}'")
            for term in SEARCHES:
                raw += rows(dataset, where=f"customer_type='{STATE}'", q=term)
            seen = set()
            uniq = []
            for r in raw:
                k = json.dumps(r, sort_keys=True)
                if k not in seen:
                    seen.add(k)
                    uniq.append(r)
            got = purchases(uniq, dataset)
            found += got
            status[f"dir_sales:{dataset}"] = {"ok": True, "lines_read": len(uniq),
                                              "rows": len(got), "span": span}
        except Exception as err:  # noqa: BLE001 - one dataset failing must not cost the other
            failures += 1
            status[f"dir_sales:{dataset}"] = {"ok": False, "error": str(err)[:300]}
            print(f"::warning::{dataset} failed: {err}", file=sys.stderr)
    try:
        raw = rows(CONTRACTS, where=f"rfo_number='{AI_RFO}'")
        got = contracts(raw)
        found += got
        status["dir_contracts"] = {"ok": True, "lines_read": len(raw), "rows": len(got)}
    except Exception as err:  # noqa: BLE001
        failures += 1
        status["dir_contracts"] = {"ok": False, "error": str(err)[:300]}
        print(f"::warning::{CONTRACTS} failed: {err}", file=sys.stderr)

    data = merge(old, found, today)
    data["status"] = {"checked_at": today, **status}
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    new = [r for r in data["records"] if r["first_seen"] == today
           and r["ai"]["tier"] == "publish"]
    print(f"agencyai: {len(found)} rows read, {len(new)} new published row(s), "
          f"{len(data['records'])} in the register, {failures} source failure(s)")
    # Every source failing is an outage worth a red run. One failing is a warning.
    return 1 if failures == len(SALES) + 1 else 0


# ---------------------------------------------------------------- self-test

def self_test() -> int:
    fails = 0

    def expect(name, cond):
        nonlocal fails
        if not cond:
            print(f"FAIL {name}")
            fails += 1

    sales = json.loads((FIXTURES / "sales.json").read_text())
    got = purchases(sales, "a743-wj72")
    ids = {r["id"] for r in got}
    expect("only state agencies are kept",
           all(r["agency"] != "University Of Example" for r in got))
    expect("a row with no AI words is dropped",
           not any("Road Paint" in r["title"] for r in got))
    expect("the AI solicitation publishes on its own title",
           any(r["solicitation"] == AI_RFO and r["ai"]["tier"] == "publish" for r in got))
    expect("a brand named in the row publishes", any("Anthropic" in r["title"] for r in got))
    expect("lines of one purchase order are summed once",
           any(r["lines"] == 2 and r["amount"] == 1500.5 for r in got))
    expect("an impossible order date is dropped, not published",
           all((r.get("date") or "2000") < "2900" for r in got))
    expect("ids are unique", len(ids) == len(got))
    expect("no person field survives",
           not any(k in r for r in got for k in ("contact", "email", "phone", "buyer")))
    con = contracts(json.loads((FIXTURES / "contracts.json").read_text()))
    expect("an AI contract is kept", any(r["kind"] == "contract" for r in con))
    m1 = merge({}, got, "2026-11-30")
    again = [dict(r, amount=(r["amount"] or 0) + 10) for r in got]
    m2 = merge(m1, again, "2026-12-01")
    r0 = m2["records"][0]
    expect("first_seen never moves", r0["first_seen"] == "2026-11-30")
    expect("a moved total keeps its history", len(r0.get("amount_history") or []) == 2)
    m3 = merge(m2, [], "2026-12-02")
    expect("a row is never deleted", len(m3["records"]) == len(m2["records"]))
    expect("a far future date reads as no date", _date("2926-04-01T00:00:00.000") is None)
    sys.path.insert(0, str(ROOT / "scripts" / "site"))
    import agency_ai
    expect("the merged ledger passes the site's own checks", agency_ai.problems(m1) == [])
    print(f"collect self-test: {'ok' if not fails else f'{fails} failure(s)'}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--collect", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--today", default=dt.date.today().isoformat())
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.collect:
        return collect(a.today)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
