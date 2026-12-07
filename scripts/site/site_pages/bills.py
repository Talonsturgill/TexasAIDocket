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

from site_context import SCHEMA_CTX, SITE_NAME, TITLE_MAX, _cut_words, e, ordinal, page, schema

__all__ = ["bills_index_page", "bill_page", "bills_ledger", "bills_summaries", "bills_odds_page",
           "bill_share_cards"]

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
             f"In the end {nums.n(est['law'])} of them became law. That is {_share(nums, est['law'], est['n'])}."
             if est["law"] else "None of those became law."]
    if est["twin_law"]:
        paras.append(f"Another {nums.n(est['twin_law'])} were set aside for a matching bill from the other "
                     f"chamber. That bill became law.")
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
    """Search, topic chips and sort for the tracker. The finder stays hidden until this runs,
    so with script off the reader still gets every card and no dead control.

    The search and topic live in the address as `?q=` and `?topic=`, so a filtered list can be
    shared or bookmarked and comes back the way it was left."""
    return """<script>
(function () {
  var tools = document.getElementById('btools');
  var search = document.getElementById('bsearch');
  var clear = document.getElementById('bclear');
  var count = document.getElementById('bcount');
  var empty = document.getElementById('bempty');
  var sort = document.getElementById('bsortsel');
  if (!tools || !search || !clear || !count || !empty || !sort) return;
  var groups = [].slice.call(document.querySelectorAll('[data-bill-group]'));
  var chips = [].slice.call(tools.querySelectorAll('[data-topic]'));
  var topic = '';
  function fold(s) {
    return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
  }
  function remember() {
    try {
      var u = new URL(location.href);
      if (search.value.trim()) u.searchParams.set('q', search.value.trim()); else u.searchParams.delete('q');
      if (topic) u.searchParams.set('topic', topic); else u.searchParams.delete('topic');
      history.replaceState(null, '', u.pathname + u.search + u.hash);
    } catch (err) { /* an address that cannot be rewritten just is not remembered */ }
  }
  function order() {
    var by = sort.value;
    groups.forEach(function (g) {
      var list = g.querySelector('.blist');
      if (!list) return;
      var cards = [].slice.call(list.children);
      cards.sort(function (a, b) {
        if (by === 'last') {
          var d = (b.getAttribute('data-last') || '').localeCompare(a.getAttribute('data-last') || '');
          if (d) return d;
        }
        return Number(a.getAttribute('data-n')) - Number(b.getAttribute('data-n'));
      });
      cards.forEach(function (c) { list.appendChild(c); });
    });
  }
  function apply() {
    var words = fold(search.value).trim().split(/\\s+/).filter(Boolean);
    var shown = 0;
    groups.forEach(function (g) {
      var inGroup = 0;
      var inTopic = !topic || g.getAttribute('data-bill-group') === topic;
      [].slice.call(g.querySelectorAll('[data-bill]')).forEach(function (card) {
        var key = card.getAttribute('data-bill-search') || '';
        var match = inTopic && words.every(function (w) { return key.indexOf(w) !== -1; });
        card.hidden = !match;
        if (match) inGroup++;
      });
      g.hidden = inGroup === 0;
      shown += inGroup;
    });
    chips.forEach(function (c) {
      c.setAttribute('aria-pressed', String(c.getAttribute('data-topic') === topic));
    });
    count.textContent = String(shown);
    empty.hidden = shown !== 0;
    clear.hidden = !words.length && !topic;
    remember();
  }
  function stick() {
    var head = document.querySelector('.masthead');
    var top = 0;
    if (head && getComputedStyle(head).position === 'sticky') top = head.getBoundingClientRect().height;
    tools.style.top = top + 'px';
    tools.classList.toggle('stuck', tools.getBoundingClientRect().top <= top + 1 && window.scrollY > 0);
  }
  search.addEventListener('input', apply);
  search.addEventListener('keydown', function (ev) { if (ev.key === 'Enter') search.blur(); });
  chips.forEach(function (c) {
    c.addEventListener('click', function () { topic = c.getAttribute('data-topic') || ''; apply(); });
  });
  sort.addEventListener('change', order);
  clear.addEventListener('click', function () { search.value = ''; topic = ''; apply(); search.focus(); });
  window.addEventListener('resize', stick);
  window.addEventListener('scroll', stick, { passive: true });
  try {
    var q = new URL(location.href).searchParams;
    search.value = q.get('q') || '';
    var t = q.get('topic') || '';
    if (chips.some(function (c) { return c.getAttribute('data-topic') === t; })) topic = t;
  } catch (err) { /* no saved state */ }
  tools.classList.add('live');
  stick();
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


def bill_title(b: dict, summary: dict | None = None) -> str:
    """The bill page's title in plain English, at most `TITLE_MAX` characters.

    A Legislature caption cut to fit ("prohibiting certain governmental entities from entering
    into") left six bill pages sharing one broken phrase. The title now comes, in order, from the
    plain-English reading's own short `title`, from the first sentence of that reading ("Texas
    HB 1139 would repeal the state sales and use tax..."), and only when neither exists from the
    caption. Every source is text the reading or the Legislature already holds, cut at a whole
    word, so the title says nothing the page does not.
    """
    number = " ".join(str(b.get("number") or "").split())
    summary = summary or {}
    short = " ".join(str(summary.get("title") or "").split())
    if short and len(f"Texas {number}, {short}") <= TITLE_MAX:
        return f"Texas {number}, {short}"
    text = " ".join(str(summary.get("text") or "").split())
    first = re.split(r"(?<=[.!?])\s+", text)[0].rstrip(".") if text else ""
    if first.startswith("This bill would "):
        lead = f"Texas {number} would "
        phrase = _cut_words(first.removeprefix("This bill would "), TITLE_MAX - len(lead))
        if len(phrase) >= 12:
            return lead + phrase
    lead = f"Texas {number}, "
    about = _title_caption(b.get("caption") or "", room=TITLE_MAX - len(lead))
    return lead + about if about else f"Texas {number}, Texas AI bills"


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
    node.update(_bill_ld_people_and_dates(b))
    return [node, schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""), ("Texas AI bills", "bills/"),
                                                  (b["number"], f"bills/{b['slug']}/")])]


CHAMBER_BODY = {"House": "Texas House of Representatives", "Senate": "Texas Senate"}
OTHER_CHAMBER = {"House": "Senate", "Senate": "House"}
# The history actions that make a bill law. `legislationDate` is schema.org's "date of adoption
# or signature", so a bill that is only filed carries `dateCreated` (its filing day) and no
# `legislationDate`, rather than a filing date passed off as an adoption.
_ADOPTED = re.compile(r"^(Signed by the Governor|Filed without the Governor's signature)", re.I)
_SUBJECT_CODE = re.compile(r"\s*\([A-Z0-9]{4,6}\)\s*$")


def _ld_name(raw: str) -> str:
    """The Legislature writes "Last, First" when two members share a surname. Schema.org reads
    a name in reading order, so the pair is turned round. A lone surname stays as written,
    because a first name the ledger does not hold would be invented."""
    parts = [x.strip() for x in raw.split(",")]
    return f"{parts[1]} {parts[0]}" if len(parts) == 2 and all(parts) else raw.strip()


def _ld_people(ps: list, chamber: str | None) -> list:
    out = []
    for p in ps or []:
        if not (isinstance(p, dict) and p.get("name")):
            continue
        person = {"@type": "Person", "name": _ld_name(p["name"])}
        if chamber in CHAMBER_BODY:
            person["memberOf"] = {"@type": "GovernmentOrganization",
                                  "name": CHAMBER_BODY[chamber]}
        out.append(person)
    return out


def _bill_ld_people_and_dates(b: dict) -> dict:
    """Who filed it, who carries it in the other chamber, and the dates the ledger holds.

    Authors and coauthors sit in the chamber the bill was filed in. Sponsors and cosponsors
    carry it in the other one, which is how the Legislature uses the two words."""
    out = {}
    home = b.get("chamber")
    other = OTHER_CHAMBER.get(home)
    if b.get("authors"):
        out["author"] = _ld_people(b["authors"], home)
    if b.get("coauthors"):
        out["contributor"] = _ld_people(b["coauthors"], home)
    sponsors = _ld_people(b.get("sponsors"), other) + _ld_people(b.get("cosponsors"), other)
    if sponsors:
        out["sponsor"] = sponsors
    hist = [h for h in b.get("history") or [] if isinstance(h, dict) and h.get("date")]
    filed = next((h["date"] for h in hist if str(h.get("action", "")).startswith("Filed")),
                 None)
    if filed:
        out["dateCreated"] = filed
    adopted = next((h["date"] for h in hist if _ADOPTED.match(str(h.get("action", "")))), None)
    if adopted:
        out["legislationDate"] = adopted
    last = (b.get("last_action") or {}).get("date")
    if last:
        out["dateModified"] = last
    subjects = [_SUBJECT_CODE.sub("", s).strip() for s in b.get("subjects") or []]
    if subjects:
        out["keywords"] = [s for s in subjects if s]
    return out


TIER_SHORT = {"core": "AI", "synthetic_media": "Deepfakes", "adjacent": "Data centers and more"}


def _person(p: dict) -> str:
    """"Doe, Jane" as a reader says it, "Jane Doe"."""
    n = (p.get("name") or "") if isinstance(p, dict) else str(p or "")
    return " ".join(reversed(n.split(", ", 1))) if ", " in n else n


def _short_when(nums: Nums, iso: str) -> str:
    """A card's date as a compact `<time>` chip, "Nov 9". The house style check exempts a chip
    that renders its own datetime, and this form is one it lists."""
    if not iso:
        return ""
    d = _dt.date.fromisoformat(str(iso)[:10])
    s = f"{d:%b} {d.day}"
    nums.allowed.add(s)
    return f'<time datetime="{e(d.isoformat())}">{e(s)}</time>'


def _plain_title(summary: dict | None, nums: Nums) -> str:
    """The opening of a bill's plain-English summary, as the card's headline.

    The summary opens "This bill would ...", so the card keeps the words after that and
    capitalises the first one. Every figure in it was traced to the bill text by
    `summaries.py --check`, so the page authorises exactly those."""
    text = (summary or {}).get("text") or ""
    parts = re.split(r"(?<=[a-z0-9\)])\.\s", text.strip(), maxsplit=2)
    first = parts[0].rstrip(".")
    for lead in ("This bill would ", "The bill would ", "This bill "):
        if first.startswith(lead):
            first = first[len(lead):]
            break
    # A short opener only sets the scene ("This bill would cover any retailer doing business in
    # Texas."), so the second sentence comes with it and the card says what the bill does.
    if first and len(first) < 95 and len(parts) > 1:
        first = f"{first}. {parts[1].rstrip('.')}"
    if not first:
        return ""
    for fig in _NUMERAL.findall(first):
        nums.text(fig)
    return first[0].upper() + first[1:] + "."


def _card(b: dict, summary: dict | None, today: str, nums: Nums) -> str:
    title = _plain_title(summary, nums)
    authors = [a for a in b.get("authors") or [] if isinstance(a, dict) and a.get("name")]
    who = ""
    if authors:
        who = e(_person(authors[0]))
        if len(authors) > 1:
            more = len(authors) - 1
            who += f" and {nums.n(more)} {'other' if more == 1 else 'others'}"
    last = (b.get("last_action") or {}).get("date") or b.get("status_date") or ""
    nh = next_hearing(b, today)
    meta = [f'<span class="bwho">{who}</span>' if who else "",
            f'<span>{e(b.get("chamber") or "")}</span>' if b.get("chamber") else "",
            _short_when(nums, last),
            f'<span class="bhear">Hearing {_short_when(nums, nh["date"])}</span>' if nh else ""]
    number = nums.text(b["number"])
    num_key = int(b["number"].split()[1])
    sort_num = (0 if b["number"].startswith("H") else 100000) + num_key
    key = _search_key(b) + " | " + _fold(" ".join(x for x in (title, b.get("chamber") or "") if x))
    tier = (b.get("classification") or {}).get("tier") or ""
    return (f'<li class="bcard" data-bill data-bill-search="{e(key)}" data-tier="{e(tier)}" '
            f'data-n="{sort_num}" data-last="{e(str(last)[:10])}">'
            f'<div class="btop"><h3><a href="{e(b["slug"])}/">{e(number)}</a></h3>'
            f'<span class="bstage"><cite>{e(b.get("status") or "")}</cite></span></div>'
            + (f'<p class="btitle">{e(title)}</p>' if title else "")
            + f'<p class="bcap"><cite>{e(b["caption"])}</cite></p>'
            f'<p class="bmeta" data-prose="data">{"".join(m for m in meta if m)}</p></li>')


_SEARCH_ICON = ('<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle cx="8.5" '
                'cy="8.5" r="5.75" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m13 13 '
                '4.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>')


def _nth(n: int) -> str:
    return f"{n}{'th' if 11 <= n % 100 <= 13 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def prefiled_pace(doc: dict, today: str) -> list[dict] | None:
    """AI bills filed by this point, this session against each past one, counted at build time.

    THE POINT IS THE SAME DISTANCE FROM OPENING DAY. Today's offset from this session's start
    is applied to each past session's start, and a past bill counts when its first filing date
    falls on or before that day. The past bills are judged AI by the same caption and subject
    test (`ai_classify`) that put each bill on this list, run by `odds.Record`. Nothing here is
    typed: every figure is a `len` of a ledger, and the chart prints only what this returns.
    None when the past record or the date arithmetic is missing, and then no chart is drawn."""
    mod, rec = _odds()
    if mod is None or rec is None:
        return None
    tag = (doc.get("session") or {}).get("tag") or "90R"
    try:
        offset = mod.offset_of(tag, today)
    except Exception:  # noqa: BLE001  a bad date drops the chart, never the page
        return None
    rows = []
    for past in rec.sessions:
        cut = (mod.session_start(past) + _dt.timedelta(days=offset)).isoformat()
        n = sum(1 for b in rec.bills if b["session"] == past and b["ai"]
                and b["first"].get("filed") and b["first"]["filed"] <= cut)
        rows.append({"tag": past, "year": mod.year_of(past), "n": n, "now": False})
    live = 0
    for b in (doc.get("bills") or {}).values():
        filed = mod.stage_dates([(h.get("date") or "", h.get("action") or "")
                                 for h in b.get("history") or []]).get("filed")
        if not filed or filed <= today:
            live += 1
    rows.append({"tag": tag, "year": mod.year_of(tag), "n": live, "now": True})
    return {"rows": rows, "offset": offset}


def _pace_section(doc: dict, today: str, nums: Nums) -> str:
    """The headline chart above the list. A table, drawn as bars.

    ONE SERIES, SO ONE HUE. The dataviz rule for a single series is no legend and direct
    labels, and the current session is set apart by lightness within the brand ember (the
    validated ordinal pair `--accent-deep` then `--accent`, 4.75 to 1 at the light end on the
    page ground). THE CHART IS THE TABLE: the figures are real cells a screen reader reads as a
    table, and the bars are decoration beside them, so there is no second copy to drift."""
    pace = prefiled_pace(doc, today)
    if not pace or not any(r["n"] for r in pace["rows"]):
        return ""
    rows, offset = pace["rows"], pace["offset"]
    top = max(r["n"] for r in rows) or 1
    now = rows[-1]
    leg = _session_label(doc)
    days = abs(offset)
    if offset < 0:
        when = f"{nums.n(days)} {'day' if days == 1 else 'days'} before the session opens"
        point = "the same point before each earlier session"
    else:
        when = f"{nums.n(days + 1)} {'day' if days == 0 else 'days'} into the session"
        point = "the same day of each earlier session"
    body = []
    for r in rows:
        label = f"{_nth(int(r['tag'][:-1]))} Legislature"
        pct = round(100 * r["n"] / top, 2)
        bar = (f'<span class="pbar{" pnow" if r["now"] else ""}" style="width:{pct}%"></span>'
               if r["n"] else "")
        row_cls = ' class="pnowrow"' if r["now"] else ""
        body.append(
            f'<tr{row_cls}>'
            f'<th scope="row">{e(nums.text(str(r["year"])))} <span>{e(nums.text(label))}</span></th>'
            f'<td class="ptrack" aria-hidden="true">{bar}</td>'
            f'<td class="pn">{nums.n(r["n"])}</td></tr>')
    prev = rows[-2] if len(rows) > 1 else None
    lede = (f"{nums.n(now['n'])} AI bills are filed for the {e(leg)}, {when}. "
            + (f"At the same point before the {nums.text(str(prev['year']))} session there were "
               f"{nums.n(prev['n'])}." if prev else ""))
    return f"""
<section class="bpace" aria-labelledby="g-pace">
<h2 id="g-pace">Filed this early</h2>
<p class="plede">{lede}</p>
<table class="ptable">
<caption class="vh">AI bills filed by {when}, this session and at {point}</caption>
<thead><tr><th scope="col">Session</th><th scope="col"><span class="vh">Bar</span></th><th scope="col" class="pn">AI bills filed</th></tr></thead>
<tbody>{"".join(body)}</tbody>
</table>
<p class="meta pnote" data-prose="data">Counted at each build from the Legislature's own bill files for every session, with the same caption and subject test that puts a bill on this list. A bill that touches AI without naming it there is not counted.</p>
</section>
"""


def _card_line(b: dict, summary: dict | None) -> str:
    """The plain line a bill's share card and its card alt text carry."""
    return _plain_title(summary, Nums()) or _desc_caption(b.get("caption") or "")


def bill_share_cards(doc: dict) -> dict:
    """The share cards for the tracker and every bill, keyed by the path each page declares.

    Until 2026-12-07 all of these pages shared the generic flag card, so a bill posted anywhere
    looked like a link to the front page. Each bill's card carries its number, its plain line
    and its stage, all read from the ledger the page itself is built from."""
    leg = _session_label(doc)
    summaries = bills_summaries()
    bills = doc.get("bills") or {}
    out = {"og/bills.png": {
        "title": "Texas AI bills", "kicker": f"Texas AI Docket \u00b7 {leg}",
        "sub": f"Every AI bill filed for the {leg}, in plain English.",
        "chip": f"{len(bills)} {'bill' if len(bills) == 1 else 'bills'} tracked"}}
    for b in bills.values():
        out[f"og/bill-{b['slug']}.png"] = {
            "title": b["number"], "kicker": f"Texas AI bills \u00b7 {leg}",
            "sub": _card_line(b, summaries.get(b["slug"])),
            "chip": b.get("status") or ""}
    return out


def bills_index_page(doc: dict, today: str) -> tuple[str, set]:
    nums = Nums()
    summaries = bills_summaries()
    bills = sorted(doc["bills"].values(),
                   key=lambda b: (b["number"].split()[0], int(b["number"].split()[1])))
    leg = _session_label(doc)
    nums.text(leg)
    heard = [b for b in bills if next_hearing(b, today)]
    read = nums.date((doc.get("read_at") or today)[:10])
    house = sum(1 for b in bills if b.get("chamber") == "House")
    senate = sum(1 for b in bills if b.get("chamber") == "Senate")
    sections, chips = [], []
    for key, label in TIERS:
        rows = [b for b in bills if (b.get("classification") or {}).get("tier") == key]
        if not rows:
            continue
        cards = "".join(_card(b, summaries.get(b["slug"]), today, nums) for b in rows)
        count = nums.n(len(rows))
        sections.append(
            f'<section class="bgroup" data-bill-group="{e(key)}" aria-labelledby="g-{e(key)}">'
            f'<h2 id="g-{e(key)}">{e(label)} <span class="bn">{count}</span></h2>'
            f'<ul class="blist" role="list">{cards}</ul></section>')
        chips.append(f'<button class="bchip" type="button" data-topic="{e(key)}" aria-pressed="false">'
                     f'{e(TIER_SHORT.get(key, label))} <span>{count}</span></button>')
    total = nums.n(len(bills))
    opens = ""
    year = ""
    mod, _rec = _odds()
    if mod is not None:
        tag = (doc.get("session") or {}).get("tag") or "90R"
        try:
            start = mod.session_start(tag)
            opens = nums.date(start.isoformat())
            # THE YEAR PEOPLE SEARCH WITH. A reader looking for these bills types the year the
            # session meets, "Texas AI bills 2027", and never the Legislature's ordinal. It is
            # read off the same start date the tile prints, so the two can't disagree.
            year = nums.text(str(start.year))
        except Exception:  # noqa: BLE001  a missing date drops a tile, never the page
            opens = ""
    tiles = [("Bills", total), ("House", nums.n(house)), ("Senate", nums.n(senate))]
    stats = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in tiles)
    if opens:
        stats += f'<div class="bwide"><dt>Session opens</dt><dd class="bsmall">{e(opens)}</dd></div>'
    body = f"""
<header class="bhero">
<h1>Texas AI bills</h1>
<p class="blede">Every AI bill filed for the {e(leg)}, in plain English. Open any bill for its history, its authors and its odds from past sessions.</p>
<dl class="bstats" data-prose="data">{stats}</dl>
</header>
{_pace_section(doc, today, nums)}
<div class="btools" id="btools" role="search">
  <label class="bfind" for="bsearch"><span class="vh">Find a bill</span>{_SEARCH_ICON}
    <input id="bsearch" type="search" autocomplete="off" enterkeyhint="search" placeholder="Search by bill, topic or author"></label>
  <div class="brow">
    <button class="bchip" type="button" data-topic="" aria-pressed="true">All <span>{total}</span></button>
    {"".join(chips)}
    <label class="bsort" for="bsortsel">Sort
      <select id="bsortsel"><option value="n">Bill number</option><option value="last">Latest action</option></select></label>
  </div>
  <p class="bcount" aria-live="polite"><span><strong class="num" id="bcount">{total}</strong> shown</span>
    <button class="bclear" id="bclear" type="button" hidden>Clear</button></p>
</div>
<p class="bempty" id="bempty" hidden>No bill matches that search.</p>
{"".join(sections)}
<section class="babout" aria-labelledby="g-about">
<h2 id="g-about">How this list is made</h2>
<div class="prose">
  <p>Every bill filed for the {e(leg)} whose caption or subject list names artificial intelligence, synthetic media or the systems built around them. The list counts {total} bills, and {nums.n(len(heard))} have a hearing date in their history.</p>
  <p>Every bill's caption, authors and actions are the Legislature's own, read {read} from the bill history files it publishes for download. Each bill links to its page at Texas Legislature Online.</p>
  <p>Each bill page also gives its odds from past sessions. They count how often bills at the same point became law. <a href="odds/">How the odds are worked out</a></p>
</div>
</section>
{_bills_filter()}
"""
    html = page(title=(f"Texas AI bills {year}, all {total} filed for the {leg} · {SITE_NAME}"
                       if year else f"Texas AI bills, all {total} filed for the {leg} · {SITE_NAME}"),
                desc=f"Every AI bill filed for the {leg}, with each bill's status, authors, history and next hearing.",
                body=body, depth=1, active=None, today=today, canonical="bills/", extra_css="bills.css",
                og_image="og/bills.png",
                og_alt=e(f"Texas AI bills. Every AI bill filed for the {leg}, {total} in all."),
                extra_ld=[schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""), ("Texas AI bills", "bills/")]),
                          schema.collection_node(
                              SCHEMA_CTX, name=f"Texas AI bills, {leg}", path="bills/",
                              description=f"Every AI bill filed for the {leg}.",
                              count=len(bills),
                              elements=[(b["number"], f"bills/{b['slug']}/") for b in bills])])
    return html, nums.allowed


def bill_page(b: dict, doc: dict, today: str, summary: dict | None = None,
              extra: str = "") -> tuple[str, set]:
    """One bill. `extra` is the block of links out to the rest of the site that
    `bill_links.bill_extras` computes, so a reader arriving from a search for the bill number
    can reach the decisions, stories and beats it touches."""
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
{_odds_section(b, doc, today, nums)}
{f'<h2>History</h2><table class="rtable" data-prose="data"><thead><tr><th scope="col">Date</th><th scope="col">Action</th></tr></thead><tbody>{hist}</tbody></table>' if hist else ""}
{extra}<h2>Sources</h2>
<div class="prose">
  <p>The official record for {e(number)} is its <a href="{e(b["official_url"])}">page at Texas Legislature Online</a>.</p>
  <p>The details above are copied from the bill's history file on the Legislature's download server, read {read}.</p>
</div>
"""
    desc = f"{number}, {leg}. {_desc_caption(b['caption'])}"
    if len(desc) > 155:
        desc = desc[:152].rsplit(" ", 1)[0] + "..."
    html = page(title=bill_title(b, summary),
                desc=desc, body=body, depth=2, active=None, today=today,
                canonical=f"bills/{b['slug']}/", extra_ld=_bill_ld(b, leg),
                og_image=f"og/bill-{b['slug']}.png",
                og_alt=e(" ".join(x for x in (f"{number}. {b.get('status') or 'Filed'}.",
                                              _card_line(b, summary)) if x)))
    return html, nums.allowed

