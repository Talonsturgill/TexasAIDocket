"""The Texas AI bill tracker: one index and one page per bill, from `ledger/bills/tx.json`.

WHAT THIS PUBLISHES AND WHAT IT DOES NOT. The ledger is the Legislature's own bill history files,
read daily from its bulk FTP by `scripts/bills/tlo_collect.py`. Every fact on these pages is a field
in that ledger, and the
caption and every history line are the Legislature's own words, set in `<blockquote>` and `<cite>`
because a quotation is never rewritten to house style. A plain-English summary appears only when
`ledger/bills/summaries.json` holds one for that bill, written from the bill's text by the daily
routine. Nothing here estimates whether a bill will pass.

NO LEDGER, NO PAGES. Until the first read lands there is nothing true to say about any bill, so the
build writes nothing at all rather than an empty tracker.

EVERY NUMERAL IS AUTHORISED BY THE CALL THAT RENDERED IT. `Nums` collects the exact strings this
module prints, and the build hands that set to the numeral gate with the page.
"""
from __future__ import annotations

import datetime as _dt
import json
import re
import unicodedata
from pathlib import Path

from site_context import SCHEMA_CTX, SITE_NAME, e, ordinal, page, schema

__all__ = ["bills_index_page", "bill_page", "bills_ledger", "bills_summaries"]

LEDGER = Path(__file__).resolve().parents[3] / "ledger" / "bills" / "tx.json"
SUMMARIES = LEDGER.parent / "summaries.json"

VERSION_WORDS = {"I": "introduced", "H": "House committee report", "E": "engrossed",
                 "S": "Senate committee report", "F": "enrolled"}
_NUMERAL = re.compile(r"\d(?:[\d,]*\d)?(?:\.\d+)?")

TIERS = (("core", "Artificial intelligence"),
         ("synthetic_media", "Deepfakes and synthetic media"),
         ("adjacent", "Data centers, biometrics and autonomous vehicles"))
REASON_WORDS = {"artificial intelligence": "artificial intelligence",
                "machine learning": "machine learning", "generative system": "a generative system",
                "large language model": "a large language model", "neural network": "a neural network",
                "chatbot": "chatbots", "algorithm": "an algorithm",
                "automated decision": "automated decisions", "high-risk system": "a high-risk system",
                "deepfake": "deepfakes", "synthetic media": "synthetic media",
                "digital replica": "digital replicas",
                "artificially generated media": "artificially generated or altered media",
                "altered media": "altered media", "data center": "data centers",
                "facial recognition": "facial recognition", "biometric identifier": "biometric identifiers",
                "autonomous vehicle": "autonomous vehicles", "autonomous system": "autonomous systems"}


class Nums:
    """Format and authorise in one call, so a printed figure and an allowed one can't differ."""

    def __init__(self) -> None:
        self.allowed: set[str] = set()

    def n(self, v) -> str:
        s = f"{int(v):,}"
        self.allowed.add(s)
        return s

    def date(self, iso: str) -> str:
        if not iso:
            return ""
        d = _dt.date.fromisoformat(str(iso)[:10])
        s = f"{ordinal(d)}, {d.year}"
        self.allowed.add(s)
        return s

    def when(self, iso: str) -> str:
        """A date as the site's `<time>` chip, already escaped. The house style check exempts a
        `<time>` whose text renders its own `datetime`, which keeps a table cell's date from
        being read with whatever bill number stands next to it once the quoted cells are gone
        ("SB 35" then a date reads as "35 November")."""
        s = self.date(iso)
        return f'<time datetime="{e(str(iso)[:10])}">{e(s)}</time>' if s else ""

    def text(self, s: str) -> str:
        """A string the record supplied whole, like a bill number or a room."""
        s = str(s or "")
        if s:
            self.allowed.add(s)
        return s

    def time(self, hhmm: str) -> str:
        try:
            t = _dt.time.fromisoformat(str(hhmm)[:5])
        except ValueError:
            return ""
        s = t.strftime("%I:%M %p").lstrip("0")
        self.allowed.add(s)
        return s


def bills_ledger() -> dict | None:
    try:
        doc = json.loads(LEDGER.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return doc if doc.get("bills") else None


def bills_summaries() -> dict:
    try:
        return json.loads(SUMMARIES.read_text(encoding="utf-8")).get("bills") or {}
    except (OSError, ValueError):
        return {}


def next_hearing(b: dict, today: str) -> dict | None:
    return next((h for h in b.get("hearings") or [] if h.get("date", "") >= today), None)


def _people(ps: list) -> str:
    return ", ".join(e(p["name"]) + (f" ({e(p['party'])})" if p.get("party") else "") for p in ps)


def _why(b: dict) -> str:
    words = [REASON_WORDS.get(r, r) for r in (b.get("classification") or {}).get("reasons") or []]
    if not words:
        return ""
    said = words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]
    return f"It is on this list because its caption or subject list names {e(said)}."


def _desc_caption(cap: str) -> str:
    """The caption for a search description, cut at its first semicolon or colon.

    The page metadata is house prose and the house uses neither mark, but a Legislature caption
    often joins clauses with one ("...incidents; authorizing civil penalties."). Rewriting the
    clause would put words in the Legislature's mouth, so the description keeps only the caption's
    first clause, whole, and the full caption stays on the page in its blockquote."""
    cap = " ".join(str(cap or "").split())
    for mark in (";", ":"):
        cap = cap.split(mark, 1)[0]
    cap = cap.rstrip(" ,.")
    return f"{cap}." if cap else ""


def _fold(s: str) -> str:
    """Lowercase with accents stripped, so "Gonzalez" finds "González"."""
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))


def _search_key(b: dict) -> str:
    """Everything a reader might type to find a bill: its number with and without the space,
    its caption, every author, coauthor and sponsor, its committee and its subjects."""
    num = b.get("number", "")
    people = [p.get("name", "") for k in ("authors", "coauthors", "sponsors", "cosponsors")
              for p in b.get(k) or [] if isinstance(p, dict)]
    # "Doe, Jane" is also typed "Jane Doe"
    people += [" ".join(reversed(n.split(", ", 1))) for n in people if ", " in n]
    subjects = [x if isinstance(x, str) else (x.get("name") or "") for x in b.get("subjects") or []]
    parts = [num, num.replace(" ", ""), b.get("caption", ""), b.get("committee", ""), *people, *subjects]
    return _fold(" | ".join(p for p in parts if p))


def _bills_filter() -> str:
    """Progressive search for the tracker. The box stays hidden until this runs, so with script
    off the reader still gets every table whole and no dead control."""
    return """<script>
(function () {
  var tools = document.getElementById('btools');
  var search = document.getElementById('bsearch');
  var clear = document.getElementById('bclear');
  var count = document.getElementById('bcount');
  var empty = document.getElementById('bempty');
  if (!tools || !search || !clear || !count || !empty) return;
  var groups = [].slice.call(document.querySelectorAll('[data-bill-group]'));
  function fold(s) {
    return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
  }
  function apply() {
    var words = fold(search.value).trim().split(/\\s+/).filter(Boolean);
    var shown = 0;
    groups.forEach(function (g) {
      var inGroup = 0;
      [].slice.call(g.querySelectorAll('tbody tr')).forEach(function (row) {
        var key = row.getAttribute('data-bill-search') || '';
        var match = words.every(function (w) { return key.indexOf(w) !== -1; });
        row.hidden = !match;
        if (match) inGroup++;
      });
      g.hidden = inGroup === 0;
      shown += inGroup;
    });
    count.textContent = String(shown);
    empty.hidden = shown !== 0;
    clear.disabled = !words.length;
  }
  search.addEventListener('input', apply);
  clear.addEventListener('click', function () { search.value = ''; apply(); search.focus(); });
  tools.classList.add('live');
  apply();
})();
</script>"""


def _session_label(doc: dict) -> str:
    name = (doc.get("session") or {}).get("name") or ""
    return name.replace(" Regular Session", "") or "Texas Legislature"


_DANGLING = {"a", "an", "and", "artificial", "as", "at", "by", "certain", "for", "from", "in", "of", "on",
             "or", "related", "that", "the", "to", "under", "which", "with"}


def _title_caption(cap: str, room: int = 72) -> str:
    """The caption's first clause, short enough to sit in a search result's title.

    A bill number alone is the one thing a searcher who doesn't already know the bill can't
    type. "HB 1139" finds nobody who is looking for the deepfake bill, so the title carries
    what the bill is about, in the Legislature's own words and cut at a whole word."""
    cap = _desc_caption(cap).rstrip(".")
    for lead in ("Relating to ", "relating to ", "the ", "The "):
        cap = cap.removeprefix(lead)
    words = cap.split()
    if len(cap) > room:
        words = cap[:room + 1].split()[:-1] if cap[room:room + 1] != " " else cap[:room].split()
    # A cut that ends on "for" or "that" reads as a broken sentence in a result, so the cut
    # walks back to the last word that carries meaning.
    while words and words[-1].lower().strip(",") in _DANGLING:
        words.pop()
    return " ".join(words).rstrip(",")


def _bill_ld(b: dict, leg: str) -> list:
    """The bill as a `Legislation` node and the trail back to the tracker.

    `sameAs` points at Texas Legislature Online, which is the bill's own record, so an engine
    resolving "Texas HB 1139" can tie this page to the official one rather than treat it as a
    stranger with the same name."""
    url = SCHEMA_CTX.url(f"bills/{b['slug']}/")
    node = {
        "@context": "https://schema.org", "@type": "Legislation",
        "@id": f"{url}#bill",
        "name": f"Texas {b['number']}",
        "alternateName": b["number"],
        "legislationIdentifier": b["number"],
        "description": " ".join(str(b.get("caption") or "").split()),
        "legislationType": "Bill",
        "legislationJurisdiction": {"@type": "State", "name": "Texas"},
        "isPartOf": {"@type": "CreativeWorkSeries", "name": f"Texas Legislature, {leg}"},
        "url": url,
        "inLanguage": "en-US",
        "publisher": {"@id": SCHEMA_CTX.url("#org")},
    }
    if b.get("official_url"):
        node["sameAs"] = b["official_url"]
    if b.get("authors"):
        node["author"] = [{"@type": "Person", "name": p["name"]}
                          for p in b["authors"] if isinstance(p, dict) and p.get("name")]
    return [node, schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""), ("Texas AI bills", "bills/"),
                                                  (b["number"], f"bills/{b['slug']}/")])]


def bills_index_page(doc: dict, today: str) -> tuple[str, set]:
    nums = Nums()
    bills = sorted(doc["bills"].values(),
                   key=lambda b: (b["number"].split()[0], int(b["number"].split()[1])))
    leg = _session_label(doc)
    nums.text(leg)
    heard = [b for b in bills if next_hearing(b, today)]
    read = nums.date((doc.get("read_at") or today)[:10])
    sections = []
    for key, label in TIERS:
        rows = [b for b in bills if (b.get("classification") or {}).get("tier") == key]
        if not rows:
            continue
        trs = []
        for b in rows:
            nh = next_hearing(b, today)
            trs.append(
                f'<tr data-bill-search="{e(_search_key(b))}"><th scope="row"><a href="{e(b["slug"])}/">{e(nums.text(b["number"]))}</a></th>'
                f'<td><cite>{e(b["caption"])}</cite></td>'
                f'<td><cite>{e(b["status"])}</cite></td>'
                f'<td>{nums.when((b.get("last_action") or {}).get("date") or b.get("status_date"))}</td>'
                f'<td>{nums.when(nh["date"]) if nh else ""}</td></tr>')
        sections.append(
            f'<section data-bill-group>'
            f'<h2>{e(label)} <span class="meta">{nums.n(len(rows))}</span></h2>'
            f'<table class="rtable" data-prose="data"><thead><tr><th scope="col">Bill</th>'
            f'<th scope="col">Caption</th><th scope="col">Latest action</th>'
            f'<th scope="col">Date</th><th scope="col">Next hearing</th></tr></thead>'
            f'<tbody>{"".join(trs)}</tbody></table></section>')
    body = f"""
<h1>Texas AI bills</h1>
<div class="prose">
  <p>Every bill filed for the {e(leg)} whose caption or subject list names artificial intelligence, synthetic media or the systems built around them. The list counts {nums.n(len(bills))} bills, and {nums.n(len(heard))} have a hearing date in their history.</p>
  <p>Every bill's caption, authors and actions are the Legislature's own, read {read} from the bill history files it publishes for download. Each bill links to its page at Texas Legislature Online.</p>
</div>
<div class="rtools" id="btools" role="search">
  <label class="rfind" for="bsearch"><span>Find a bill</span>
    <input id="bsearch" type="search" autocomplete="off" placeholder="Bill number, caption or author"></label>
  <p class="rresult" id="bresult" aria-live="polite"><strong class="num" id="bcount">{nums.n(len(bills))}</strong> shown</p>
  <button class="rclear" id="bclear" type="button" disabled>Clear</button>
</div>
<p class="rempty" id="bempty" hidden>No bill matches that search.</p>
{"".join(sections)}
{_bills_filter()}
"""
    html = page(title=f"Texas AI bills, {leg} · {SITE_NAME}",
                desc=f"Every AI bill filed for the {leg}, with each bill's status, authors, history and next hearing.",
                body=body, depth=1, active=None, today=today, canonical="bills/",
                extra_ld=[schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""), ("Texas AI bills", "bills/")]),
                          schema.collection_node(
                              SCHEMA_CTX, name=f"Texas AI bills, {leg}", path="bills/",
                              description=f"Every AI bill filed for the {leg}.",
                              count=len(bills),
                              elements=[(b["number"], f"bills/{b['slug']}/") for b in bills])])
    return html, nums.allowed


def bill_page(b: dict, doc: dict, today: str, summary: dict | None = None) -> tuple[str, set]:
    nums = Nums()
    leg = nums.text(_session_label(doc))
    number = nums.text(b["number"])
    nh = next_hearing(b, today)
    last = b.get("last_action") or {}
    facts = []
    if b.get("authors"):
        facts.append(("Filed by", _people(b["authors"])))
    if b.get("coauthors"):
        facts.append(("Coauthors", _people(b["coauthors"])))
    if b.get("sponsors"):
        facts.append(("Senate sponsors", _people(b["sponsors"])))
    if b.get("committee"):
        facts.append(("Committee", e(b["committee"])))
    if nh:
        where = " ".join(x for x in (nums.time(nh.get("time")), nums.text(nh.get("location"))) if x)
        facts.append(("Next hearing", nums.when(nh["date"]) + (f" at {e(where)}" if where else "")))
    if last:
        facts.append(("Latest action", f'{nums.when(last["date"])} <cite>{e(last["action"])}</cite>'))
    dl = "".join(f'<div class="drow"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)
    hist = "".join(f'<tr><td>{nums.when(h["date"])}</td><td><cite>{e(h["action"])}</cite></td></tr>'
                   for h in reversed(b.get("history") or []))
    plain = ""
    if summary and summary.get("text"):
        # Every figure in a summary was traced to the bill text by `summaries.py --check`, so
        # the page authorises exactly those and nothing else.
        for fig in _NUMERAL.findall(summary["text"]):
            nums.text(fig)
        made = VERSION_WORDS.get(summary.get("version", ""), "filed")
        dated = nums.date(summary.get("from_text_dated"))
        plain = (f'<h2>What it would do</h2><div class="prose"><p>{e(summary["text"])}</p>'
                 f'<p class="meta" data-prose="data">A plain-English reading of the {e(made)} text'
                 f'{" listed " + e(dated) if dated else ""}. It describes the bill and says nothing about '
                 f'whether it will pass.</p></div>')
    read = nums.date((b.get("fetched_at") or today)[:10])
    body = f"""
<p class="meta" data-prose="data"><a href="../">Texas AI bills</a> · {e(leg)}</p>
<h1>{e(number)}</h1>
<blockquote>{e(b["caption"])}</blockquote>
<p class="meta" data-prose="data">The bill's caption, in the Legislature's words</p>
{plain}
<dl class="dfacts" data-prose="data">{dl}</dl>
<div class="prose"><p>{_why(b)}</p></div>
{f'<h2>History</h2><table class="rtable" data-prose="data"><thead><tr><th scope="col">Date</th><th scope="col">Action</th></tr></thead><tbody>{hist}</tbody></table>' if hist else ""}
<h2>Sources</h2>
<div class="prose">
  <p>The official record for {e(number)} is its <a href="{e(b["official_url"])}">page at Texas Legislature Online</a>.</p>
  <p>The details above are copied from the bill's history file on the Legislature's download server, read {read}.</p>
</div>
"""
    desc = f"{number}, {leg}. {_desc_caption(b['caption'])}"
    if len(desc) > 155:
        desc = desc[:152].rsplit(" ", 1)[0] + "..."
    about = _title_caption(b["caption"])
    html = page(title=(f"Texas {number}, {about} · {SITE_NAME}" if about
                       else f"Texas {number} · Texas AI bills · {SITE_NAME}"),
                desc=desc, body=body, depth=2, active=None, today=today,
                canonical=f"bills/{b['slug']}/", extra_ld=_bill_ld(b, leg))
    return html, nums.allowed

