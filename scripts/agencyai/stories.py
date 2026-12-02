#!/usr/bin/env python3
"""stories.py — turn a new find in the agency AI register into an original Texas AI Docket story.

THE OWNER'S ASK (December 2nd, 2026, in substance)

Build a publication so good that people want to pick up its stories, by reporting original ones.
When the agency AI register reads something new that would make a strong story, write the story
and post it everywhere, with no human review step.

WHO DOES WHAT

    agencyai.yml (Actions, every morning)   `stories.py queue`  scores the register's fresh rows,
                                             re-reads each candidate's own rows on data.texas.gov,
                                             and writes ledger/agencyai/story_queue.json.
    the story routine (prompts/agency_story_routine.md)
                                             `stories.py pick`   one verified, uncovered find
                                             `stories.py check`  every gate on the written story
                                             `stories.py record` the story into the ledger

The facts are read and verified by code, the words are written by the routine, and code checks
the words against the facts. No numeral reaches a reader unless the register computed it, which
is the same law every other page on the site is held to (CLAUDE.md, "Numbers are computed").

WHAT MAKES A FIND A STORY (the bar, all of it in `score`)

A row only qualifies when the register first saw it in the last few days, it is published (not
held), it has a source row to re-read, and nothing has been written about it yet. Then points:

    a reported sale of $1,000,000 or more   +3     $250,000 or more  +2     $50,000 or more  +1
    a frontier AI brand named in the sale   +2     (OpenAI, Anthropic, Google, Microsoft and so on)
    any other AI brand named                +1
    the agency's first AI row in the register  +2
    a new DIR contract under the AI solicitation  +3

A find needs BAR points. At most MAX_PER_DAY stories go out a day and one per run, so the
daily posts keep their room on X (ten posts a rolling day per account).

    stories.py queue  --today D       (Actions) score, verify, write the queue
    stories.py pick   --today D       (routine) print one fact sheet as JSON, or [] for none
    stories.py check  --story F --today D     (routine) every gate, exit 1 on any problem
    stories.py record --story F --today D     (routine) append the checked story to the ledger
    stories.py --self-test
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "site"))
sys.path.insert(0, str(ROOT / "scripts" / "carousel"))
sys.path.insert(0, str(ROOT / "scripts" / "agencyai"))
sys.path.insert(0, str(ROOT / "scripts"))
import agency_ai as ag  # noqa: E402

QUEUE = ROOT / "ledger" / "agencyai" / "story_queue.json"
STORIES = ag.STORIES

WINDOW_DAYS = 3          # how far back a first sighting still counts as news
QUEUE_MAX_AGE_HOURS = 40  # a queue older than this is a missed morning, not today's news
VERIFY_MAX = 6           # source re-reads per morning, data.texas.gov asks for a crawl delay
BAR = 3
MAX_PER_DAY = 2
FRONTIER = ("openai", "chatgpt", "anthropic", "claude", "google", "gemini", "microsoft",
            "copilot", "azure openai", "meta", "llama", "xai", "grok", "nvidia", "palantir",
            "amazon", "aws", "ibm", "watsonx", "salesforce", "servicenow")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+){1,11}$")
# A sales figure is what vendors reported to DIR. The register never knows what an agency paid.
NOT_PAID = re.compile(r"\b(paid|pays|paying|spent|spends|spending|spend|cost the state)\b", re.I)
MONEY = re.compile(r"\$\s?\d")
FIELDS_STORY = ("id", "slug", "headline", "dek", "paragraphs", "slides", "social")
SOCIAL_KEYS = ("caption", "x", "threads", "linkedin", "youtube_title")
# Written only for the platforms the profile has connected that morning, and checked when present.
SOCIAL_OPTIONAL = {"bluesky": 300, "pinterest_title": 100, "pinterest_description": 800,
                   "telegram": 1024, "discord": 2000}


# ---------------------------------------------------------------- reading

def load_json(path: Path, empty: dict) -> dict:
    if not path.exists():
        return json.loads(json.dumps(empty))
    return json.loads(path.read_text(encoding="utf-8"))


def load_stories(path: Path = STORIES) -> dict:
    return load_json(path, {"_spec": {"version": 1, "note": (
        "Original stories written from new finds in the agency AI register. One per row, "
        "never repeated. Written by the agencystory routine, checked by scripts/agencyai/"
        "stories.py, rendered under /agency-ai/stories/.")}, "stories": []})


def covered(stories: dict) -> set[str]:
    return {s["id"] for s in stories.get("stories") or []}


# ---------------------------------------------------------------- the bar

def _brands(r: dict) -> list[str]:
    return [str(b) for b in (r.get("brands") or [])]


def frontier(r: dict) -> list[str]:
    hay = " ".join(_brands(r) + [str(r.get("title") or "")]).lower()
    return [f for f in FRONTIER if re.search(r"\b" + re.escape(f) + r"\b", hay)]


def first_for_agency(r: dict, data: dict) -> bool:
    """Is this the agency's first row in the register? Rows read the same morning tie, and the
    baseline morning's back catalogue is never a first."""
    if r.get("kind") != "purchase" or r["first_seen"] == data.get("baseline"):
        return False
    return not any(x["first_seen"] < r["first_seen"] for x in ag.published(data)
                   if x["agency"] == r["agency"])


def score(r: dict, data: dict) -> tuple[int, list[str]]:
    pts, why = 0, []
    amt = r.get("amount")
    if r.get("kind") == "purchase" and amt is not None:
        for floor, p in ((1_000_000, 3), (250_000, 2), (50_000, 1)):
            if float(amt) >= floor:
                pts += p
                why.append(f"reported sales of {ag.money(amt)}")
                break
    if frontier(r):
        pts += 2
        why.append("a frontier AI brand (" + ", ".join(_brands(r)[:3]) + ")")
    elif _brands(r):
        pts += 1
        why.append("a named AI brand")
    if first_for_agency(r, data):
        pts += 2
        why.append("the agency's first AI row in the register")
    if r.get("kind") == "contract":
        pts += 3
        why.append("a new DIR contract under the AI solicitation")
    return pts, why


def candidates(data: dict, stories: dict, today: str, days: int = WINDOW_DAYS) -> list[dict]:
    done = covered(stories)
    out = []
    for r in ag.fresh(data, days, today):
        if r["id"] in done or not r.get("rows_url"):
            continue
        pts, why = score(r, data)
        out.append({"id": r["id"], "score": pts, "reasons": why, "passes": pts >= BAR})
    return sorted(out, key=lambda c: (-c["score"], c["id"]))


# ---------------------------------------------------------------- the source re-read

COMPARE = ("agency", "vendor", "brands", "amount", "date", "last_order", "contract",
           "solicitation", "ref", "start", "end")


def rebuild(r: dict, raw: list[dict]) -> dict | None:
    """The row rebuilt from its own source lines by the collector's own parser."""
    import collect
    if r.get("kind") == "purchase":
        found = [x for x in collect.purchases(raw, r.get("dataset") or collect.SALES[0][0])
                 if x["id"] == r["id"]]
    else:
        found = [x for x in collect.contracts(raw) if x["id"] == r["id"]]
    return found[0] if found else None


def differences(r: dict, fresh_row: dict | None) -> list[str]:
    if fresh_row is None:
        return ["the source no longer returns this row"]
    out = []
    for k in COMPARE:
        a, b = r.get(k), fresh_row.get(k)
        if k == "amount" and a is not None and b is not None:
            if abs(float(a) - float(b)) > 0.005:
                out.append(f"amount {ag.money(a)} in the register, {ag.money(b)} at the source")
            continue
        if (a or None) != (b or None):
            out.append(f"{k} {a!r} in the register, {b!r} at the source")
    return out


def verify(r: dict) -> dict:
    import collect
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        raw = json.loads(collect._get(r["rows_url"]))
    except Exception as err:  # noqa: BLE001 - a failed read is recorded, never guessed past
        return {"verified": False, "verified_at": now, "diffs": [f"could not read source: {err}"]}
    diffs = differences(r, rebuild(r, raw if isinstance(raw, list) else []))
    return {"verified": not diffs, "verified_at": now, "diffs": diffs, "source_lines": len(raw)}


def queue(today: str, *, reader=verify) -> dict:
    data = ag.load()
    stories = load_stories()
    rows = {r["id"]: r for r in ag.published(data)}
    items = []
    for c in candidates(data, stories, today):
        if c["passes"] and sum(1 for i in items if "verified_at" in i) < VERIFY_MAX:
            c.update(reader(rows[c["id"]]))
        items.append(c)
    return {"_spec": {"version": 1, "note": (
        "Fresh agency AI rows scored for a story, with passing ones re-read at their source. "
        "Written each morning by agencyai.yml through scripts/agencyai/stories.py queue.")},
        "checked_at": data.get("checked_at"), "built": today,
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "bar": BAR, "items": items}


# ---------------------------------------------------------------- the routine's side

def published_on(stories: dict, day: str) -> int:
    return sum(1 for s in stories.get("stories") or [] if s.get("date") == day)


def context(r: dict, data: dict) -> dict:
    """The register around one row, every figure pre-formatted by the register's own calls."""
    buys = [x for x in ag.published(data) if x["kind"] == "purchase"]
    agency_rows = [x for x in buys if x["agency"] == r["agency"]]
    tot = ag.totals(buys)
    by = {a["agency"]: a for a in ag.by_agency(buys)}
    ranked = sorted((x for x in buys if x.get("amount") is not None),
                    key=lambda x: (-float(x["amount"]), x["id"]))
    rank = next((i + 1 for i, x in enumerate(ranked) if x["id"] == r["id"]), None)
    return {
        "register_purchase_orders": ag.n0(tot["rows"]),
        "register_agencies": ag.n0(tot["agencies"]),
        "register_reported_sales": ag.money(tot["amount"]),
        "agency_purchase_orders": ag.n0(len(agency_rows)),
        "agency_reported_sales": ag.money((by.get(r["agency"]) or {}).get("amount") or 0),
        "rank_by_reported_sales": ag.n0(rank) if rank else None,
        "ranked_purchases": ag.n0(len(ranked)),
        "agency_first_ai_row": first_for_agency(r, data),
    }


def sheet(r: dict, data: dict, item: dict) -> dict:
    """Everything the writer may say, and nothing else. Figures come pre-formatted."""
    src = (data.get("sources") or {}).get(r["source"]) or {}
    return {
        "row": r,
        "score": item.get("score"), "reasons": item.get("reasons"),
        "verified_at": item.get("verified_at"),
        "summary": ag.summary(r, data.get("sources") or {}),
        "say_it_like_this": {
            "agency": ag.name(r["agency"]),
            "vendor": ag.name(r.get("vendor") or ""),
            "brands": [ag.name(b) for b in _brands(r)],
            "amount": ag.money(r.get("amount")) if r.get("amount") is not None else None,
            "amount_rule": "Always vendors reported this much in sales to DIR. Never paid or spent.",
            "first_order": ag.ordinal(r.get("date")),
            "latest_order": ag.ordinal(r.get("last_order")),
            "start": ag.ordinal(r.get("start")), "end": ag.ordinal(r.get("end")),
            "first_read": ag.ordinal(r["first_seen"]),
        },
        "context": context(r, data),
        "source": {"name": src.get("name"), "url": src.get("url") or r["url"],
                   "rows_url": r["rows_url"]},
        "page": f"https://texasaidocket.com/agency-ai/{r['id']}/",
    }


def authorised(r: dict, data: dict) -> set[str]:
    nums = set(ag.numerals(data))
    nums |= {v for v in context(r, data).values() if isinstance(v, str)}
    return {n for n in nums if n}


def pick(today: str) -> list[dict]:
    q = load_json(QUEUE, {"items": []})
    stories = load_stories()
    if published_on(stories, today) >= MAX_PER_DAY:
        return []
    made = q.get("generated_at") or ""
    if made:
        age = dt.datetime.now(dt.timezone.utc) - dt.datetime.strptime(
            made, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
        if age.total_seconds() > QUEUE_MAX_AGE_HOURS * 3600:
            return []
    data = ag.load()
    rows = {r["id"]: r for r in ag.published(data)}
    done = covered(stories)
    for item in q.get("items") or []:
        if item.get("passes") and item.get("verified") and item["id"] not in done \
                and item["id"] in rows:
            return [sheet(rows[item["id"]], data, item)]
    return []


def _texts(story: dict) -> list[tuple[str, str]]:
    out = [("headline", story.get("headline") or ""), ("dek", story.get("dek") or "")]
    out += [(f"paragraph {i + 1}", p) for i, p in enumerate(story.get("paragraphs") or [])]
    for i, s in enumerate(story.get("slides") or []):
        for k in ("kicker", "headline", "body"):
            out.append((f"slide {i + 1} {k}", s.get(k) or ""))
    for k in (*SOCIAL_KEYS, *SOCIAL_OPTIONAL):
        out.append((f"social {k}", (story.get("social") or {}).get(k) or ""))
    return out


def problems(story: dict, today: str, *, data: dict | None = None, queue_doc: dict | None = None,
             stories: dict | None = None) -> list[str]:
    import numeral_lint
    import caption_check
    import upload_post_rest as up
    data = data if data is not None else ag.load()
    queue_doc = queue_doc if queue_doc is not None else load_json(QUEUE, {"items": []})
    stories = stories if stories is not None else load_stories()
    bad = []
    for f in FIELDS_STORY:
        if not story.get(f):
            bad.append(f"missing {f}")
    if bad:
        return bad
    rows = {r["id"]: r for r in ag.published(data)}
    item = next((i for i in queue_doc.get("items") or [] if i["id"] == story["id"]), None)
    r = rows.get(story["id"])
    if r is None:
        return [f"{story['id']} is not a published row in the register"]
    if item is None or not item.get("passes") or not item.get("verified"):
        bad.append(f"{story['id']} is not a verified find over the bar in the story queue")
    if story["id"] in covered(stories):
        bad.append(f"{story['id']} already has a story")
    if any(s.get("slug") == story["slug"] for s in stories.get("stories") or []):
        bad.append(f"slug {story['slug']} is taken")
    if not SLUG.match(story["slug"]):
        bad.append("slug must be lowercase words joined by hyphens, two to twelve words")
    if len(story["headline"]) > 90:
        bad.append("headline is over 90 characters")
    paras = story["paragraphs"]
    if not 3 <= len(paras) <= 8:
        bad.append("a story is three to eight paragraphs")
    slides = story["slides"]
    if not 3 <= len(slides) <= 5:
        bad.append("three to five slides, the source slide is added by the renderer")
    for i, s in enumerate(slides):
        if len(s.get("headline") or "") > 70:
            bad.append(f"slide {i + 1} headline is over 70 characters")
        if len(s.get("body") or "") > 220:
            bad.append(f"slide {i + 1} body is over 220 characters")
    soc = story["social"]
    for k in SOCIAL_KEYS:
        if not soc.get(k):
            bad.append(f"social {k} is missing")
    if bad:
        return bad

    nums = authorised(r, data)
    body = " ".join(paras)
    agency = ag.name(r["agency"])
    if agency not in body:
        bad.append(f"the story never names the agency as the record does, {agency!r}")
    for b in _brands(r)[:3]:
        if ag.name(b) not in body:
            bad.append(f"the story never names the brand as the record does, {ag.name(b)!r}")
    if r.get("vendor") and ag.name(r["vendor"]) not in body:
        bad.append(f"the story never names the vendor as the record does, {ag.name(r['vendor'])!r}")
    if "DIR" not in body and "Department of Information Resources" not in body:
        bad.append("the story never says the figures come from DIR's sales reports")

    for label, text in _texts(story):
        if not text.strip():
            continue
        stray = numeral_lint.scan(text, nums)
        if stray:
            bad.append(f"{label} carries figures the register did not compute: {', '.join(stray)}")
        if NOT_PAID.search(text):
            bad.append(f"{label} says paid or spent. The register holds what vendors reported "
                       f"to DIR, never what an agency paid")
        if MONEY.search(text) and not re.search(r"\breport", text, re.I) \
                and not label.startswith("slide"):
            bad.append(f"{label} gives a dollar figure without saying vendors reported it")
        for p in caption_check.check(text):
            bad.append(f"{label}: {p}")
    for p in caption_check.long_sentences(body):
        bad.append(f"story: {p}")
    for p in up.x_copy_problems(soc["x"]):
        bad.append(f"social x: {p}")
    for k, limit in (("caption", 2200), ("threads", 500), ("linkedin", 3000),
                     ("youtube_title", 100)):
        for p in up.public_copy_problems(f"social {k}", soc[k], limit):
            bad.append(p)
    for k, limit in SOCIAL_OPTIONAL.items():
        if soc.get(k):
            for p in up.public_copy_problems(f"social {k}", soc[k], limit):
                bad.append(p)
    if ":" in soc["youtube_title"]:
        bad.append("social youtube_title has a colon")
    return bad


def figures(story: dict, nums: set[str]) -> list[str]:
    """The authorised figures the story actually prints, kept with it. The register moves on
    (a new order changes a rank, a month adds to a total), and the story is a dated account of
    what it read that morning, so the site build authorises these with the story itself."""
    text = " ".join(t for _, t in _texts(story))
    return sorted(n for n in nums if n and n in text)


def page_problems(story: dict, today: str) -> list[str]:
    """Render the story's page beside the rest of the beat and run the site's own gates on it,
    the numeral gate and the house style check, exactly as the morning build will."""
    import io
    import contextlib
    import tempfile
    import pagecheck
    data = ag.load()
    rows = {r["id"]: r for r in ag.published(data)}
    stories = (load_stories().get("stories") or []) + \
        [entry(story, today, authorised(rows[story["id"]], data))]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = pagecheck.check(Path(tempfile.mkdtemp(prefix="agencystory-")), data, today,
                               stories)
    if code:
        return ["the story page fails the site's gates", *buf.getvalue().strip().splitlines()[-25:]]
    return []


def entry(story: dict, today: str, nums: set[str] | None = None) -> dict:
    keep = {k: story[k] for k in FIELDS_STORY}
    keep["date"] = today
    if nums is not None:
        keep["figures"] = figures(story, nums)
    keep["published_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return keep


def record(story: dict, today: str) -> dict:
    stories = load_stories()
    data = ag.load()
    rows = {r["id"]: r for r in ag.published(data)}
    nums = authorised(rows[story["id"]], data)
    stories.setdefault("stories", []).append(entry(story, today, nums))
    STORIES.parent.mkdir(parents=True, exist_ok=True)
    STORIES.write_text(json.dumps(stories, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return stories


# ---------------------------------------------------------------- self-test

def self_test() -> int:
    fails = 0

    def expect(name, cond):
        nonlocal fails
        print(("ok   " if cond else "FAIL ") + name)
        fails += 0 if cond else 1

    base = "2026-12-01"
    old = {"id": "dir-1-aaaaaa", "source": "dir_sales", "kind": "purchase", "agency": "Agency A",
           "vendor": "Vendor V", "brands": ["Copilot"], "amount": 1000.0, "date": "2024-01-02",
           "last_order": "2024-01-02", "first_seen": base, "url": "https://data.texas.gov/d/x",
           "rows_url": "https://data.texas.gov/resource/a.json?po_number=1", "title": "Copilot",
           "contract": "DIR-1", "ref": "1", "ai": {"tier": "publish", "matched": ["Copilot"]}}
    big = dict(old, id="dir-2-bbbbbb", agency="Agency B", brands=["OpenAI"], amount=1_200_000.0,
               date="2026-12-01", last_order="2026-12-01", first_seen="2026-12-03",
               title="OpenAI", ref="2")
    small = dict(old, id="dir-3-cccccc", brands=["Acme Vision"], amount=900.0,
                 date="2026-12-02", first_seen="2026-12-03", title="Acme Vision", ref="3")
    data = {"baseline": base, "checked_at": "2026-12-03",
            "sources": {"dir_sales": {"name": "DIR sales"}}, "records": [old, big, small]}
    sb, why = score(big, data)
    expect("a seven figure frontier sale by a new agency clears the bar", sb >= BAR)
    expect("the bar says why", any("frontier" in w for w in why))
    ss, _ = score(small, data)
    expect("a small sale by an agency already in the register stays under the bar", ss < BAR)
    expect("the agency's first row counts", first_for_agency(big, data))
    expect("a baseline back catalogue row is never a first", not first_for_agency(old, data))
    cs = candidates(data, {"stories": []}, "2026-12-03")
    expect("both fresh rows are candidates, best first", [c["id"] for c in cs][:1] == [big["id"]])
    expect("a covered row is never a candidate again",
           big["id"] not in [c["id"] for c in candidates(data, {"stories": [{"id": big["id"]}]},
                                                         "2026-12-03")])
    expect("the window closes", candidates(data, {"stories": []}, "2026-12-20") == [])
    expect("a matching source has no differences", differences(big, dict(big)) == [])
    expect("a changed amount is caught",
           differences(big, dict(big, amount=1_100_000.0)) != [])
    expect("a vanished row is caught", differences(big, None) != [])

    q = {"items": [{"id": big["id"], "score": sb, "reasons": why, "passes": True,
                    "verified": True}]}
    good = {
        "id": big["id"], "slug": "agency-b-buys-openai",
        "headline": "Agency B buys OpenAI through a DIR contract",
        "dek": "Vendors reported $1,200,000 in sales to Agency B on one purchase order.",
        "paragraphs": [
            "Agency B bought OpenAI from Vendor V through DIR contract DIR-1.",
            "Vendors reported $1,200,000 in sales on that order to the Department of "
            "Information Resources.",
            "It is the first AI purchase this register has read for Agency B."],
        "slides": [{"kicker": "New purchase", "headline": "Agency B buys OpenAI",
                    "body": "Vendor V sold it through DIR contract DIR-1."},
                   {"kicker": "The figure", "headline": "$1,200,000",
                    "body": "Reported in sales to DIR."},
                   {"kicker": "Why it is news", "headline": "A first for Agency B",
                    "body": "No earlier AI purchase by the agency is in the register."}],
        "social": {"caption": "Agency B just bought OpenAI. Vendors reported $1,200,000 in "
                              "sales to DIR on one order.",
                   "x": "Agency B just bought OpenAI.\n\nVendors reported $1,200,000 in sales "
                        "to DIR on one order.",
                   "threads": "Agency B just bought OpenAI. Vendors reported $1,200,000 in "
                              "sales to DIR on one order.",
                   "linkedin": "Agency B just bought OpenAI. Vendors reported $1,200,000 in "
                               "sales to DIR on one order.",
                   "youtube_title": "Agency B buys OpenAI through a Texas DIR contract"}}
    p = problems(good, "2026-12-03", data=data, queue_doc=q, stories={"stories": []})
    expect("a clean story passes every gate" + (f" ({p})" if p else ""), p == [])
    bad = json.loads(json.dumps(good))
    bad["paragraphs"][1] = "Agency B paid $1,300,000 for it."
    p = problems(bad, "2026-12-03", data=data, queue_doc=q, stories={"stories": []})
    expect("an invented figure is refused", any("did not compute" in x for x in p))
    expect("paid is refused", any("paid or spent" in x for x in p))
    bad = json.loads(json.dumps(good))
    bad["social"]["x"] = "Agency B: OpenAI buyer."
    p = problems(bad, "2026-12-03", data=data, queue_doc=q, stories={"stories": []})
    expect("a colon in the X post is refused", any("colon" in x for x in p))
    p = problems(good, "2026-12-03", data=data, queue_doc=q,
                 stories={"stories": [{"id": big["id"], "slug": "x-y"}]})
    expect("a second story on the same row is refused", any("already has" in x for x in p))
    p = problems(good, "2026-12-03", data=data, queue_doc={"items": []}, stories={"stories": []})
    expect("an unverified row is refused", any("verified" in x for x in p))

    print(f"stories self-test: {fails} failure(s)")
    return 1 if fails else 0


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("command", nargs="?", choices=("queue", "pick", "check", "record"))
    ap.add_argument("--today", default=dt.date.today().isoformat())
    ap.add_argument("--story")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.command == "queue":
        doc = queue(a.today)
        before = load_json(QUEUE, {"items": []})
        # An empty queue that was already empty is not news, and writing it would put a commit
        # on main every morning for nothing. Anything else is written, stamp and all.
        if doc["items"] or before.get("items"):
            QUEUE.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        ok = [i for i in doc["items"] if i.get("verified")]
        print(f"story queue: {len(doc['items'])} fresh row(s), "
              f"{sum(1 for i in doc['items'] if i['passes'])} over the bar, {len(ok)} verified")
        for i in doc["items"]:
            print(f"  {i['id']} score {i['score']} {'VERIFIED' if i.get('verified') else ''} "
                  f"{'; '.join(i.get('diffs') or [])}")
        return 0
    if a.command == "pick":
        print(json.dumps(pick(a.today), indent=1, ensure_ascii=False))
        return 0
    if a.command in ("check", "record"):
        if not a.story:
            ap.error("--story is required")
        story = json.loads(Path(a.story).read_text(encoding="utf-8"))
        bad = problems(story, a.today)
        if not bad:
            bad += page_problems(story, a.today)
        for b in bad:
            print(f"  {b}")
        print(f"story check: {len(bad)} problem(s)")
        if bad:
            return 1
        if a.command == "record":
            record(story, a.today)
            print(f"recorded {story['id']} as {story['slug']}")
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
