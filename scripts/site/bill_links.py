#!/usr/bin/env python3
"""bill_links.py, the links that carry a reader, and a crawler, into the bill pages.

WHY (owner, December 7th, 2026). The tracker publishes one page per AI bill filed for the 90th
Legislature, and nothing outside `/bills/` linked to any of them. Every bill page had at most
two inlinks, both from the tracker itself, so the pages a searcher reaches for "Texas HB 1139"
sat one level below a hub and nowhere else on the site. The session opens in January 2027 and
that is when those searches start.

EVERY LINK IS COMPUTED, NEVER WRITTEN BY HAND. Two things are related by what the ledgers already
say about them, read from fields the site already publishes:

  the bill's subjects        the Legislature's own subject index, e.g. "Data Centers (IC4MU)"
  the record entry's beat    the Docket's own filing word, e.g. `data-centers`
  the words they share       the entry's title and summary against the bill's caption

`BEAT_SUBJECTS` is the one table that joins the two vocabularies. It maps each beat to the
subject headings that belong on it, so a bill reaches a beat because the Legislature filed it
under a subject on that beat, and never because a model thought so. A bill whose subjects match
no beat falls back on its own classification (data center bills to `data-centers`, the rest to
`state-policy`), so no bill is ever left with nowhere to be linked from.

WHAT IT PRODUCES

  bills_for_item     up to three bills for one record entry, best first
  items_for_bill     the record entries that picked a bill, which is the exact reverse, so a
                     link from an entry to a bill always has a link back
  bills_for_topic    every bill on a beat, for the beat's hub page
  related_bills      the bills that share the most subject headings with one bill
  link_mentions      a bill number written in a sentence, turned into a link to its page, only
                     when it is safe to say which session the sentence means (see below)

A MENTION IS LINKED ONLY WHEN IT CAN'T MEAN AN EARLIER SESSION. "SB 6" in a 2026 item is the
89th Legislature's large load law, and the 90th has its own SB 6 that is a different bill. So a
mention links to the tracker only when the number is tracked, the text is dated on or after the
first filing day of the tracked session, and the sentence names no earlier session and no
enacted law. A wrong link would be a false statement, so an unsure one is no link.

    python3 scripts/site/bill_links.py --self-test
"""
from __future__ import annotations

import html as _html
import math
import re
import sys

# THE JOIN BETWEEN THE TWO VOCABULARIES. Each beat lists subject heading prefixes, lowercased and
# without the Legislature's code, that belong on it. A heading may sit on two beats.
BEAT_SUBJECTS = {
    "data-centers": ("data centers",),
    "power-and-the-grid": ("utilities--electric", "public utility commission",
                           "electric reliability council", "energy--"),
    "land-water-and-permitting": ("water", "utilities--water", "environment",
                                  "environmental quality", "permits", "platting", "landfills",
                                  "county government--land use", "special districts",
                                  "taxation--property", "reinvestment zones"),
    "state-policy": ("artificial intelligence", "information resources", "state agencies",
                     "electronic information systems", "attorney general", "consumer protection",
                     "elections", "ethics", "governor", "sunset", "cyber command", "internet",
                     "advertising", "texas department of artificial intelligence",
                     "business & commerce--trade practices", "civil remedies"),
    "health-and-education": ("education", "health", "hospitals", "mental health", "literacy",
                             "bullying", "higher education", "insurance--health",
                             "diagnostic imaging", "cancer"),
    "surveillance-and-policing": ("crimes", "safety"),
    "defense-and-federal": ("cyber command",),
}
PER_ITEM = 3
# HOW MUCH TWO TEXTS MUST SHARE. Each shared word scores its inverse document frequency over every
# entry and caption, so "data" (in half the record) scores under one and "cybersecurity" scores
# near five. Three is about one word that appears in a twentieth of the corpus, or two words
# that are merely uncommon. Below it, a water bill was being offered on an agency sandbox entry
# because both said "resource".
MIN_SCORE = 3.0
# OFF THE SITING BEATS THE BAR IS HIGHER. A school, hospital or court entry shares stray words
# with a bill far more easily than a data center vote does with a data center bill ("grant",
# "facility", "operation"), so there the pair must share two uncommon words (each in under a
# twelfth of the corpus) and score twice the bar.
OFF_SITE_SCORE = 6.0
RARE = 2.5

_CODE = re.compile(r"\s*\([A-Z0-9]{4,6}\)\s*$")
_WORD = re.compile(r"[a-z][a-z0-9]+")
STOP = set("""
a about after against all also an and any are as at be been before but by can certain could
does for from had has have how in into is it its more new no not of on one only or our out over
relating says than that the their them then there these they this those through to under up
use used was what when where which who why will with would texas texan texans state ai
artificial intelligence system systems bill bills act provide providing establishment creation
requirements regarding person persons entity entities certain public information department
proposed board district county city local policy policies program programs service services
government governmental agency agencies office commission require required report reports plan
project projects related relating other including include general purpose purposes response
support technology technologies customer customers automated study studies
""".split())


def _stem(w: str) -> str:
    if len(w) > 6 and w.endswith("ing"):
        w = w[:-3]
    return w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w


def words(text: str) -> set:
    out = set()
    for w in _WORD.findall((text or "").lower()):
        if len(w) > 2 and w not in STOP:
            st = _stem(w)
            if st not in STOP:
                out.add(st)
    return out


def subjects(b: dict) -> list:
    return [_CODE.sub("", s).strip().lower() for s in b.get("subjects") or []]


def beats_of(b: dict) -> set:
    subs = subjects(b)
    beats = {beat for beat, pre in BEAT_SUBJECTS.items()
             if any(s.startswith(p) for s in subs for p in pre)}
    if not beats:
        reasons = (b.get("classification") or {}).get("reasons") or []
        beats = {"data-centers"} if "data center" in reasons else {"state-policy"}
    return beats


def _bill_words(b: dict) -> set:
    """The caption's own words. Subject headings place a bill on a beat, but their words
    ("board", "district", "department") are the vocabulary of government in general and
    matched a school AI policy to a data center bill."""
    return words(b.get("caption") or "")


def _item_words(it: dict) -> set:
    return words(f'{it.get("title") or ""} {it.get("summary") or ""}')


def _order(b: dict) -> tuple:
    kind, num = (b["number"].split() + ["0"])[:2]
    return (kind, int(num) if num.isdigit() else 0)


def sorted_bills(bills) -> list:
    return sorted(bills, key=_order)


# THE BEATS A DATA CENTER BILL CAN BE OFFERED ON. A bill on the list only because it names data
# centers is about siting, power, water and tax, and a robotaxi or a drone delivery entry shares
# words with it ("large", "operation") without sharing a subject.
SITE_BEATS = {"data-centers", "power-and-the-grid", "land-water-and-permitting"}


def _fits(it: dict, b: dict) -> bool:
    cls = b.get("classification") or {}
    if ("data center" in (cls.get("reasons") or [])
            or "data center" in str(b.get("caption") or "").lower()):
        return it.get("topic") in SITE_BEATS
    return True


def idf(items: list, bills: list) -> dict:
    docs = [_item_words(it) for it in items] + [_bill_words(b) for b in bills]
    df: dict = {}
    for d in docs:
        for w in d:
            df[w] = df.get(w, 0) + 1
    n = len(docs)
    return {w: math.log(n / (1 + c)) for w, c in df.items()}


def bills_for_item(it: dict, bills: list, weights: dict, n: int = PER_ITEM) -> list:
    """The bills most like one record entry: same beat, then the most shared meaning.

    A bill needs the beat AND enough shared words, so an entry about a hospital's scheduling
    tool is not handed every education bill just because both sit on one beat."""
    mine = _item_words(it)
    scored = []
    for b in bills:
        if it.get("topic") not in beats_of(b) or not _fits(it, b):
            continue
        shared = mine & _bill_words(b)
        score = round(sum(weights.get(w, 0.0) for w in shared), 6)
        site = it.get("topic") in SITE_BEATS
        rare = [w for w in shared if weights.get(w, 0.0) >= RARE]
        if score >= (MIN_SCORE if site else OFF_SITE_SCORE) and (site or len(rare) >= 2):
            # An AI bill outranks a bill that is only adjacent to AI on an equal score, since
            # every entry on the record is about AI.
            core = (b.get("classification") or {}).get("tier") == "core"
            scored.append((-score, not core, _order(b), b))
    return [b for *_k, b in sorted(scored, key=lambda x: x[:3])[:n]]


def pick_all(items: list, bills: list) -> dict:
    """{item id: [bills]} for every record entry, computed once per build."""
    weights = idf(items, bills)
    return {it["id"]: bills_for_item(it, bills, weights) for it in items}


def items_for_bill(b: dict, items: list, picks: dict, n: int = 6) -> list:
    """The record entries that picked this bill, newest check first. The exact reverse of
    `bills_for_item`, so every link into a bill page from an entry has a link back."""
    mine = [it for it in items if any(x["slug"] == b["slug"] for x in picks.get(it["id"], []))]
    return sorted(mine, key=lambda it: (it.get("last_verified") or "", it["id"]),
                  reverse=True)[:n]


def bills_for_topic(topic: str, bills: list) -> list:
    return sorted_bills(b for b in bills if topic in beats_of(b))


def related_bills(b: dict, bills: list, n: int = 4) -> list:
    """The bills sharing the most subject headings with this one, then the most caption words."""
    mine, my_words = set(subjects(b)), _bill_words(b)
    scored = []
    for o in bills:
        if o["slug"] == b["slug"]:
            continue
        shared = len(mine & set(subjects(o)))
        if shared:
            scored.append((-shared, -len(my_words & _bill_words(o)), _order(o), o))
    return [o for *_k, o in sorted(scored, key=lambda x: x[:3])[:n]]


def numerals(bills: list) -> set:
    """The bill numbers a block prints, as the phrases the numeral gate reads them as."""
    return {b["number"] for b in bills} | {f'Texas {b["number"]}' for b in bills}


# ------------------------------------------------------------------ mentions in prose
_MENTION = re.compile(r"\b(H\.?\s?B\.?|S\.?\s?B\.?|House Bill|Senate Bill)\s?(\d{1,5})\b")
# Words that put a sentence in a session that is not the one tracked, or make the bill an
# enacted law, which a filed bill in the tracker never is.
_EARLIER = re.compile(
    r"\b(8\d(st|nd|rd|th)\b|8\dR\b|law\b|laws\b|act\b|enacted|signed|took effect|in effect|"
    r"effective|passed|chapter\b|statute|codified|20(1\d|2[0-5])\b)", re.I)
_SENTENCE = re.compile(r"[^.!?]*[.!?]?")


def _key(kind: str, num: str) -> str:
    return ("HB" if kind.upper().startswith("H") else "SB") + " " + num


def first_filed(bills: list) -> str:
    """The first filing day in the tracked session, read from the bills' own histories."""
    days = [h["date"] for b in bills for h in b.get("history") or []
            if isinstance(h, dict) and str(h.get("action", "")).startswith("Filed")
            and h.get("date")]
    return min(days) if days else "9999-12-31"


def link_mentions(fragment: str, dated: str, bills: list, base: str) -> str:
    """Link each safe bill mention in an HTML fragment to its page under `base`bills/.

    Only text outside tags and outside an existing link is touched, so markup, attributes and a
    link the writer already made are never rewritten."""
    by_key = {b["number"]: b for b in bills}
    if not by_key or (dated or "") < first_filed(bills):
        return fragment
    out, depth = [], 0
    for part in re.split(r"(<[^>]+>)", fragment):
        if part.startswith("<"):
            low = part.lower()
            if low.startswith("<a ") or low == "<a>":
                depth += 1
            elif low.startswith("</a"):
                depth = max(0, depth - 1)
            out.append(part)
            continue
        if depth or not _MENTION.search(part):
            out.append(part)
            continue
        text = _html.unescape(part)
        pieces = []
        for sent in _SENTENCE.findall(text):
            if not sent:
                continue
            if _EARLIER.search(sent):
                pieces.append(_html.escape(sent, quote=False))
                continue
            last, buf = 0, []
            for m in _MENTION.finditer(sent):
                b = by_key.get(_key(m.group(1), m.group(2)))
                if not b:
                    continue
                buf.append(_html.escape(sent[last:m.start()], quote=False))
                buf.append(f'<a href="{base}bills/{_html.escape(b["slug"], quote=True)}/">'
                           f'{_html.escape(m.group(0), quote=False)}</a>')
                last = m.end()
            buf.append(_html.escape(sent[last:], quote=False))
            pieces.append("".join(buf))
        out.append("".join(pieces))
    return "".join(out)


# ------------------------------------------------------------------ the build's one computation
# `site_build` calls `prepare` once, before any page renders, so every page family reads the
# same picks and a link from an entry to a bill always has its link back. Nothing prepared means
# no tracker, and then every accessor answers empty, so no page links a bill that has no page.
_STATE: dict = {"bills": [], "picks": {}, "items": []}


def prepare(items: list, bills_doc: dict | None) -> None:
    bills = sorted_bills((bills_doc or {}).get("bills", {}).values())
    _STATE.update(bills=bills, items=list(items), picks=pick_all(items, bills) if bills else {})


def tracked() -> list:
    return list(_STATE["bills"])


def for_item(item_id: str) -> list:
    return list(_STATE["picks"].get(item_id, []))


def for_items(item_ids: list, n: int = PER_ITEM) -> list:
    """The bills a group of entries picked, most picked first, for a story that rests on them."""
    count: dict = {}
    first: dict = {}
    for i, iid in enumerate(item_ids):
        for j, b in enumerate(for_item(iid)):
            count[b["slug"]] = count.get(b["slug"], 0) + 1
            first.setdefault(b["slug"], (i, j, b))
    ranked = sorted(first.values(), key=lambda t: (-count[t[2]["slug"]], t[0], t[1]))
    return [b for _i, _j, b in ranked[:n]]


def entries_for(b: dict, n: int = 6) -> list:
    return items_for_bill(b, _STATE["items"], _STATE["picks"], n)


def topic_bills(topic: str) -> list:
    return bills_for_topic(topic, _STATE["bills"])


def mention_links(fragment: str, dated: str, base: str) -> str:
    return link_mentions(fragment, dated, _STATE["bills"], base) if _STATE["bills"] else fragment


# ------------------------------------------------------------------ rendering
def _caption(b: dict, words_max: int = 14) -> str:
    cap = " ".join(str(b.get("caption") or "").split())
    cap = re.sub(r"^Relating to (the )?", "", cap).rstrip(".")
    ws = cap.split()
    return " ".join(ws[:words_max]) + ("..." if len(ws) > words_max else "")


def list_html(bills: list, base: str) -> str:
    """One row per bill, its number as the link and the Legislature's caption in its own words.

    The caption sits in `<cite>`, because it is quoted material and house style does not rewrite
    a quotation."""
    return "".join(
        f'<li><a href="{base}bills/{_html.escape(b["slug"], quote=True)}/">'
        f'{_html.escape(b["number"])}</a> <cite>{_html.escape(_caption(b))}</cite></li>'
        for b in bills)


def section_html(title: str, lede: str, bills: list, base: str) -> str:
    if not bills:
        return ""
    return (f'<section><h2>{_html.escape(title)}</h2><div class="prose"><p>{lede}</p></div>'
            f'<ul class="billrefs" data-prose="data">{list_html(bills, base)}</ul></section>\n\n')


def bill_extras(b: dict, topic_label, stories: list, base: str = "../../") -> tuple:
    """The blocks a bill page carries out to the rest of the site, and the items they print.

    `stories` is [(date, title)] for the published articles that rest on an entry linked to this
    bill. Returns (html, entries printed) so the build can authorise each entry's own numerals."""
    entries = entries_for(b)
    related = related_bills(b, _STATE["bills"])
    topics = {it.get("topic") for it in _STATE["items"]}
    beats = [t for t in sorted(beats_of(b)) if t in topics]
    out = ""
    if entries:
        rows = "".join(f'<li><a href="{base}item/{_html.escape(it["id"], quote=True)}/">'
                       f'{_html.escape(it["title"])}</a></li>' for it in entries)
        out += ('<section><h2>On the record</h2><div class="prose"><p>Decisions on the Docket '
                'that share this bill\'s subject, matched from its caption and subject '
                f'headings.</p></div><ul class="billrefs" data-prose="data">{rows}</ul>'
                '</section>\n\n')
    if stories:
        rows = "".join(f'<li><a href="{base}articles/{_html.escape(d, quote=True)}/">'
                       f'{_html.escape(t)}</a></li>' for d, t in stories)
        out += ('<section><h2>In the stories</h2><div class="prose"><p>Published stories that '
                'rest on one of those decisions.</p></div>'
                f'<ul class="billrefs" data-prose="data">{rows}</ul></section>\n\n')
    out += section_html("Related bills", "Bills that share the most subject headings with this "
                        "one.", related, base)
    if beats:
        rows = "".join(f'<li><a href="{base}topic/{_html.escape(t, quote=True)}/">'
                       f'{_html.escape(topic_label(t))}</a></li>' for t in beats)
        out += ('<section><h2>Beats</h2><div class="prose"><p>Its subject headings put it on '
                'these beats, each with every decision on the record there.</p></div>'
                f'<ul class="billrefs" data-prose="data">{rows}</ul></section>\n\n')
    return out, entries


def stories_for(b: dict, runs: list, related_of) -> list:
    """[(date, title)] of the published stories resting on an entry linked to this bill,
    newest first, at most four. `related_of(run)` gives a run's related entry ids."""
    ids = {it["id"] for it in items_for_bill(b, _STATE["items"], _STATE["picks"], n=10_000)}
    if not ids:
        return []
    hits = [(r["date"], r["title"]) for r in runs if ids & set(related_of(r))]
    return sorted(hits, reverse=True)[:4]


# ------------------------------------------------------------------ self-test
def _self_test() -> int:
    fails = 0

    def ok(name, cond, extra=""):
        nonlocal fails
        print(("  ok    " if cond else "  FAIL  ") + name + ("" if cond else f"  {extra}"))
        fails += not cond

    def bill(num, caption, subs, reasons=("artificial intelligence",)):
        return {"number": num, "slug": num.lower().replace(" ", "-"), "caption": caption,
                "subjects": list(subs), "classification": {"reasons": list(reasons)},
                "history": [{"date": "2026-11-10", "action": "Filed"}]}

    dc = bill("HB 1139", "Relating to the repeal of sales tax exemptions for data centers.",
              ["Data Centers (IC4MU)", "Taxation--Sales (I0800)"], ["data center"])
    grid = bill("SB 33", "Relating to recovery of costs of electricity service to large loads.",
                ["Utilities--Electric (I0831)", "Data Centers (IC4MU)"], ["data center"])
    school = bill("HB 605", "Relating to artificial intelligence in public schools.",
                  ["Education--School Districts (I0220)", "Artificial Intelligence (IQ7C5)"])
    bare = bill("SB 156", "Relating to a study.", [])
    bills = [dc, grid, school, bare]

    ok("a data center bill sits on the data centers beat", "data-centers" in beats_of(dc))
    ok("a power bill sits on the power beat too", {"data-centers", "power-and-the-grid"}
       <= beats_of(grid))
    ok("a bill with no mapped subject still gets a beat", beats_of(bare) == {"state-policy"})

    item = {"id": "tx-1", "topic": "data-centers", "last_verified": "2026-12-01",
            "title": "County approves tax abatement for a data center",
            "summary": "A sales tax question for data centers in the county."}
    other = {"id": "tx-2", "topic": "health-and-education", "title": "Lunar lander",
             "summary": "A spacecraft."}
    filler = [{"id": f"f{i}", "topic": "research-and-science", "title": f"Filler {i}",
               "summary": "Data center news."} for i in range(40)]
    w = idf([item, other] + filler, bills)
    picks = bills_for_item(item, bills, w)
    ok("an entry picks the bills on its beat with shared words",
       [b["number"] for b in picks][:1] == ["HB 1139"], [b["number"] for b in picks])
    ok("an entry never picks a bill off its beat", school not in picks)
    ok("at most three", len(bills_for_item(item, bills * 3, w)) <= 3)
    ok("no shared word, no link", bills_for_item(other, bills, w) == [])
    common = {"id": "tx-3", "topic": "data-centers", "title": "Data center", "summary": "Data."}
    ok("a word half the corpus uses is not enough on its own",
       bills_for_item(common, bills, w) == [], [b["number"] for b in
                                                bills_for_item(common, bills, w)])
    allp = pick_all([item, other] + filler, bills)
    ok("the reverse is exact", items_for_bill(dc, [item, other], allp) == [item]
       and items_for_bill(school, [item, other], allp) == [])
    ok("related bills share a subject heading", related_bills(dc, bills) == [grid])
    ok("a beat lists every bill on it", bills_for_topic("data-centers", bills) == [dc, grid])
    ok("the numeral gate gets the printed numbers", "HB 1139" in numerals([dc]))

    # MENTIONS. Every guard goes red on a planted case.
    s = "<p>The bill HB 1139 would end the exemption.</p>"
    got = link_mentions(s, "2026-12-01", bills, "../../")
    ok("a tracked mention in a dated sentence links",
       '<a href="../../bills/hb-1139/">HB 1139</a>' in got, got)
    ok("House Bill spelt out links too", 'href="../../bills/hb-1139/"' in link_mentions(
        "<p>House Bill 1139 was filed.</p>", "2026-12-01", bills, "../../"))
    ok("text dated before the session's first filing is left alone",
       link_mentions(s, "2026-08-01", bills, "../../") == s)
    ok("a sentence naming an enacted law is left alone",
       "<a " not in link_mentions("<p>SB 33 became law in 2025.</p>", "2026-12-01", bills, ""))
    ok("a sentence naming an earlier session is left alone",
       "<a " not in link_mentions("<p>The 89th Legislature passed SB 33.</p>", "2026-12-01",
                                  bills, ""))
    ok("an untracked number is left alone",
       "<a " not in link_mentions("<p>HB 9999 was filed.</p>", "2026-12-01", bills, ""))
    ok("a mention inside an existing link is left alone",
       link_mentions('<p><a href="x">HB 1139</a> x.</p>', "2026-12-01", bills, "") ==
       '<p><a href="x">HB 1139</a> x.</p>')
    ok("attributes are never rewritten",
       'title="HB 1139"' in link_mentions('<p><span title="HB 1139">y</span></p>',
                                          "2026-12-01", bills, ""))
    ok("escaped text stays escaped",
       "&amp;" in link_mentions("<p>A &amp; B and HB 1139.</p>", "2026-12-01", bills, ""))

    prepare([item, other] + filler, {"bills": {b["slug"]: b for b in bills}})
    ok("the prepared build reads the same picks", for_item("tx-1") == picks)
    ok("a story's bills are its entries' bills", for_items(["tx-1", "tx-2"]) == picks)
    html, shown = bill_extras(dc, lambda t: t.replace("-", " "),
                              [("2026-12-01", "A story")])
    ok("a bill page links back to the entry that linked it",
       'href="../../item/tx-1/"' in html and shown == [item], html)
    ok("...and to its stories, related bills and beat",
       'articles/2026-12-01/' in html and 'bills/sb-33/' in html
       and 'topic/data-centers/' in html, html)
    ok("a story is found through the entries it rests on",
       stories_for(dc, [{"date": "2026-12-01", "title": "T"}], lambda r: ["tx-1"]) ==
       [("2026-12-01", "T")])
    prepare([], None)
    ok("no tracker, no links", for_item("tx-1") == [] and mention_links(s, "2027-01-01", "")
       == s)

    block = section_html("Bills", "Filed for the session.", [dc], "../../")
    ok("the block quotes the caption in cite", "<cite>repeal of sales tax" in block, block)
    ok("an empty list writes nothing", section_html("Bills", "x", [], "") == "")
    print("\nbill_links self-test: " + ("all passed" if not fails else f"{fails} FAILED"))
    return 1 if fails else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(_self_test())
    print(__doc__)
