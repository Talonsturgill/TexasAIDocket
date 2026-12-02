"""The Texas AI bill tracker: one index and one page per bill, from `ledger/bills/tx.json`.

WHAT THIS PUBLISHES AND WHAT IT DOES NOT. The ledger is the Legislature's own bill history files,
read daily from its bulk FTP by `scripts/bills/tlo_collect.py`. Every fact on these pages is a field
in that ledger, and the
caption and every history line are the Legislature's own words, set in `<blockquote>` and `<cite>`
because a quotation is never rewritten to house style. A plain-English summary appears only when
`ledger/bills/summaries.json` holds one for that bill, written from the bill's text by the daily
routine. The only figure about a bill's prospects is the base rate from `scripts/bills/odds.py`,
which counts how often past bills at the same point became law, labelled as such, with its method
on its own page at `bills/odds/`.

NO LEDGER, NO PAGES. Until the first read lands there is nothing true to say about any bill, so the
build writes nothing at all rather than an empty tracker.

EVERY NUMERAL IS AUTHORISED BY THE CALL THAT RENDERED IT. `Nums` collects the exact strings this
module prints, and the build hands that set to the numeral gate with the page.
"""
from __future__ import annotations

import datetime as _dt
import json
import re
import sys
import unicodedata
from pathlib import Path

import coverage
from site_context import SCHEMA_CTX, SITE_NAME, e, ordinal, page, schema

__all__ = ["bills_index_page", "bill_page", "bills_ledger", "bills_summaries", "bills_odds_page"]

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


# ---- Base rates from past sessions -------------------------------------------------------------

_BILLS_DIR = Path(__file__).resolve().parents[2].parent / "scripts" / "bills"
_ODDS = {}

STAGE_NOW = {
    "filed": "has been filed and has not yet gone to a committee",
    "referred": "is in committee and has not had a hearing",
    "heard": "has had a committee hearing and has not been voted out",
    "reported": "has been voted out of committee and has not passed its chamber",
    "passed_one": "has passed one chamber and not yet the other",
    "passed_both": "has passed both chambers and waits on the governor",
}
STAGE_NAME = {"filed": "Filed", "referred": "In committee", "heard": "Heard in committee",
              "reported": "Voted out of committee", "passed_one": "Passed one chamber",
              "passed_both": "Passed both chambers"}
CHAMBER = {"HB": "House", "SB": "Senate"}


def _odds():
    """The odds module and the past record, loaded once per build. None if either is missing,
    and then no page prints a figure."""
    if "rec" not in _ODDS:
        try:
            if str(_BILLS_DIR) not in sys.path:
                sys.path.insert(0, str(_BILLS_DIR))
            import odds as _o  # noqa: E402
            rec = _o.Record.load()
            _ODDS.update(mod=_o, rec=rec if rec.bills else None)
        except Exception:  # noqa: BLE001  a broken record must not take the bill pages down
            _ODDS.update(mod=None, rec=None)
    return _ODDS.get("mod"), _ODDS.get("rec")


def _years(nums: Nums, mod, rec) -> str:
    ys = [nums.text(str(mod.year_of(t))) for t in rec.sessions]
    return ys[0] if len(ys) == 1 else ", ".join(ys[:-1]) + " and " + ys[-1]


def _when(nums: Nums, off: int) -> str:
    if off < 0:
        return f"{nums.n(-off)} days before the session opened"
    if off == 0:
        return "on the day the session opened"
    return f"{nums.n(off)} days into the session"


def _share(nums: Nums, law: int, n: int) -> str:
    if not law:
        return "none"
    pct = 100 * law / n
    return f"about {nums.n(round(pct))} percent" if pct >= 1 else "less than 1 percent" + nums.text("1")[:0]


def _odds_section(b: dict, doc: dict, today: str, nums: Nums) -> str:
    mod, rec = _odds()
    if not mod or not rec:
        return ""
    chamber = b["number"].split()[0]
    est = mod.estimate(rec, chamber, b.get("history") or [], (doc.get("session") or {}).get("tag", ""), today)
    if not est:
        return ""
    now = STAGE_NOW[est["stage"]]
    how = ('<p class="meta" data-prose="data">A base rate from past sessions, not a forecast. It counts '
           'only chamber, stage and timing, and knows nothing about what this bill says or who backs it. '
           '<a href="../odds/">How the odds are worked out</a></p>')
    if est["thin"]:
        return (f'<h2>Odds from past sessions</h2><div class="prose"><p>This bill {e(now)}. Too few past '
                f'bills stood at that point on this day of a session to give a fair figure.</p>{how}</div>')
    years = _years(nums, mod, rec)
    paras = [f"This bill {e(now)}.",
             f"In {years}, {nums.n(est['n'])} {CHAMBER.get(chamber, chamber)} bills stood at the same point "
             f"{_when(nums, est['offset'])}.",
             f"Of those, {nums.n(est['law'])} became law, {_share(nums, est['law'], est['n'])}."
             if est["law"] else "None of those became law."]
    if est["twin_law"]:
        paras.append(f"Another {nums.n(est['twin_law'])} were set aside for a matching bill from the other "
                     f"chamber, and that bill became law.")
    if est["ai_n"] >= mod.MIN_N:
        paras.append(f"Among the {nums.n(est['ai_n'])} AI bills in that group, {nums.n(est['ai_law'])} "
                     f"became law.")
    return (f'<h2>Odds from past sessions</h2><div class="prose"><p>{" ".join(paras)}</p>{how}</div>')


def bills_odds_page(today: str, session: str = "90R") -> tuple[str, set] | None:
    """The method behind every bill's base rate, with today's full table."""
    nums = Nums()
    mod, rec = _odds()
    if not mod or not rec:
        return None
    years = _years(nums, mod, rec)
    total = nums.n(len(rec.bills))
    off = mod.offset_of(session, today)
    opens = nums.date(mod.session_start(session).isoformat())
    rules = "".join(
        f'<tr><th scope="row">{e(STAGE_NAME[s])}</th><td>{" or ".join("<cite>" + e(w) + "</cite>" for w in ws)}</td></tr>'
        for s, ws in (
            ("filed", ["Filed", "Received by the Secretary of the Senate"]),
            ("referred", ["Referred to"]),
            ("heard", ["Considered in public hearing", "Considered in formal meeting", "Testimony taken"]),
            ("reported", ["Reported favorably", "Reported from committee", "Recommended to be sent to Local"]),
            ("passed_one", ["Reported engrossed", "Received from the House", "Received from the Senate"]),
            ("passed_both", ["Reported enrolled", "Sent to the Governor", "Transmitted to the Governor"])))
    rows = []
    if 0 <= off + 200 and off <= mod.LAST_DAY:
        t = rec.table(off)
        for ch in ("HB", "SB"):
            for s in mod.STAGES:
                c = t.get((ch, s))
                if not c or c["n"] < mod.MIN_N:
                    continue
                share = f"{nums.n(round(100 * c['law'] / c['n']))}%" if c["law"] else nums.text("0") + "%"
                nums.text(share)
                rows.append(f'<tr><th scope="row">{CHAMBER[ch]}</th><td>{e(STAGE_NAME[s])}</td>'
                            f'<td>{nums.n(c["n"])}</td><td>{nums.n(c["law"])}</td><td>{e(share)}</td></tr>')
    table = (f'<h2>Today\'s table</h2><div class="prose"><p>These are the groups every bill page draws on '
             f'today, {_when(nums, off)} of the {nums.text(session[:2])}th Legislature, which opens {opens}.</p></div>'
             f'<table class="rtable" data-prose="data"><thead><tr><th scope="col">Chamber</th>'
             f'<th scope="col">Stage</th><th scope="col">Past bills</th><th scope="col">Became law</th>'
             f'<th scope="col">Share</th></tr></thead><tbody>{"".join(rows)}</tbody></table>') if rows else ""
    body = f"""
<p class="meta" data-prose="data"><a href="../">Texas AI bills</a></p>
<h1>How the bill odds are worked out</h1>
<div class="prose">
  <p>Each bill page gives a base rate. It answers one question. Of the past bills from the same chamber that stood at the same stage on the same day of their session, how many became law?</p>
  <p>The record is every House and Senate bill of the regular sessions of {years}, {total} bills in all. It is copied from the bill history files the Legislature publishes for download. The counting rules are kept with this site's code.</p>
  <p>It is a count and not a model. It knows a bill's chamber, its stage and the date. It knows nothing about what the bill says, who wrote it, who backs it or the politics of the year.</p>
</div>
<h2>What counts as each stage</h2>
<div class="prose"><p>Each stage is read from the Legislature's own wording in a bill's history. A later stage counts as reaching the earlier ones too.</p></div>
<table class="rtable" data-prose="data"><thead><tr><th scope="col">Stage</th><th scope="col">History lines that count</th></tr></thead><tbody>{rules}</tbody></table>
<h2>What counts as law</h2>
<div class="prose">
  <p>A bill became law when the governor signed it or let it become law without a signature. A history line giving an effective date also counts. A line-item veto still leaves a bill law. A full veto does not.</p>
  <p>Joint resolutions are left out of the record and get no figure, because voters decide them at an election.</p>
</div>
<h2>Lining up the calendar</h2>
<div class="prose">
  <p>A bill still waiting in committee in May has far worse odds than one waiting there in February. So every past bill is lined up by days since its own session opened. A regular session opens on the second Tuesday of January.</p>
  <p>Before a session opens, the same rule compares a prefiled bill with past bills that had been prefiled by the same point.</p>
  <p>When fewer than {nums.n(mod.MIN_N)} past bills stood at a point, the bill page gives no figure. A share of a handful of bills says little.</p>
</div>
<h2>Companion bills</h2>
<div class="prose">
  <p>The House and Senate often pass one of two matching bills and set the other aside. A bill set aside this way did not become law, and its count says so. Each bill page also says how many in its group were set aside for a matching bill that did become law.</p>
</div>
<h2>What it leaves out</h2>
<div class="prose">
  <p>Special sessions are not in the record. Sessions differ. A year with a crowded calendar or a fight between the chambers can move every share. A bill whose ideas are folded into another bill counts as not becoming law.</p>
</div>
{table}
"""
    html = page(title=f"How the Texas bill odds are worked out · {SITE_NAME}",
                desc="How each Texas AI bill's odds are counted from past sessions, with the rules and today's table.",
                body=body, depth=2, active=None, today=today, canonical="bills/odds/",
                extra_ld=[schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""), ("Texas AI bills", "bills/"),
                                                          ("How the bill odds are worked out", "bills/odds/")])])
    return html, nums.allowed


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


def bills_index_page(doc: dict, today: str, cov: dict | None = None) -> tuple[str, set]:
    nums = Nums()
    cov = cov or {}
    for st in cov.values():
        for x in st["stories"]:
            nums.text(x["title"])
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
                f'<tr data-bill-search="{e(_search_key(b))}"><th scope="row"><a href="{e(b["slug"])}/">{e(nums.text(b["number"]))}</a>{coverage.mark_html(cov.get(b["slug"]), e)}</th>'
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
  <p>Each bill page also gives its odds from past sessions. They count how often bills at the same point became law. <a href="odds/">How the odds are worked out</a></p>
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


def bill_page(b: dict, doc: dict, today: str, summary: dict | None = None,
              cov: dict | None = None) -> tuple[str, set]:
    nums = Nums()
    for x in (cov or {}).get("stories") or []:
        nums.text(x["title"])
    # Folded onto the line above so a bill no story covers renders byte for byte as before.
    cov_html = ("\n<h2>Coverage</h2><div class=\"prose\">" + coverage.link_html(cov, e) + "</div>"
                if cov else "")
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
<div class="prose"><p>{_why(b)}</p></div>{cov_html}
{_odds_section(b, doc, today, nums)}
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

