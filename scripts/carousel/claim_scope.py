#!/usr/bin/env python3
"""claim_scope.py: a claim's text may not say more than its verbatim quote carries.

THE DEFECT THIS EXISTS FOR, three decks in three days (MACHINE_QUEUE
`claim-text-outruns-its-quote-unchecked`, repeat 2, weekly pass 2026-12-04).

`claims_check` proves a QUOTE is in a fetched source. Nothing proved the claim's TEXT, the
sentence the copywriter actually reads and the slide actually prints, is in the quote. So a
fact-checker's paraphrase could widen the quote and every gate stayed green:

  2026-12-02 no. 92  c20's text said "From 2042 the levy is the same" where its quote is the
                     2042 table row only, and slide 6 printed a range the deck's own c47 to c50
                     refute. Round 1 integrity hard fail.
  2026-12-02 no. 92  c27's text said TSMC's ONLY signed agreement is with a broker, where the
                     quote says "simply with a real estate broker". Round 2 integrity hard fail.
  2026-12-03 no. 93  c16's text added "and asked who would pay if a facility shuts down", which
                     its quote does not carry. Round 1 integrity judge.
  2026-12-04 no. 94  c12's text and the caption glossed QSA as "the stability assessment", which
                     no fetched source defines, and ERCOT's own page 6 lists Stability Study and
                     QSA as separate phases. Round 2 integrity hard fail.

Each repair landed on the slide that was named. The cause was upstream, in claims.json, so it is
checked there, at Phase 6, and again before every panel round (panel_ready), because a copy
repair often rewrites a claim's text.

WHAT IT CHECKS, three shapes, each a measured defect above.

  SCOPE   a universal or range word in the text (only, every, all, never, none, from 2042, since
          2019 ...) that the quote does not carry. The word list is the queue's named fix and the
          words of the two hard fails. It is a list of scope words, never a threshold.
  GLOSS   an acronym the text explains, as "the stability assessment ERCOT calls a QSA",
          "the quick study (QSA)" or "QSA (the stability assessment)", where the explaining
          words are not in the quote. An expansion is a fact about the acronym and it needs a
          source of its own. "what ERCOT calls a QSA" explains nothing and passes.
  TAIL    an added clause: the text joins a second predicate with "and" whose content words are
          all absent from the quote, as c16's "and asked who would pay if a facility shuts
          down". Stated narrowly on purpose: a context clause BEFORE the quoted fact ("Asked by
          the Comptroller about this application, TSMC said ...") is the fact-checker naming
          the speaker, and is not read.

The GLOSS shape is also read on the published caption and slide copy, since no. 94's caption
carried the same gloss. An expansion on a surface has to be in some claim's quote.

A claim that legitimately widens its quote (the quote's own context says "only") carries the word
in the quote: lengthen the quote. That is the repair, and it is the same one the judges asked for.

Run it by EXIT CODE. 0 clean, 1 a claim says more than its quote, 2 could not run.
Runs dated after SINCE only: earlier decks shipped under the old contract and are not re-judged.
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
# The day the gate was added. Decks dated after it are judged; earlier shipped decks are not.
SINCE = "2026-12-04"

# Universal and range words. Each one widens a quote when the quote does not carry it.
# Measured on 2026-12-04 over the shipped claims of November 2nd to December 4th: "each", "whole",
# "any" and "not one" fired mostly on distributive or idiomatic uses ("each year", "any category",
# "not one of those 42 states") and were dropped. "all" stays and takes "all solid state" with it,
# because a wrong "all" is the one this gate is for.
SCOPE_WORDS = ("only", "solely", "sole", "every", "all", "always", "never", "none", "nobody",
               "nothing", "entire", "neither", "no one")
SCOPE_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in SCOPE_WORDS) + r")\b", re.I)
# A range over years: "From 2042", "since 2019", "through 2030", "after 2042", "until 2035".
RANGE_RE = re.compile(r"\b(from|since|through|after|until|beyond|onward from)\s+((?:19|20)\d\d)\b",
                      re.I)

ACR = r"[A-Z][A-Z0-9&]{1,9}s?"
# "the stability assessment ERCOT calls a QSA", "a review known as an IA"
GLOSS_CALLS = re.compile(
    r"\b(?:the|a|an)\s+((?:[a-z][\w-]*\s+){1,5}?)(?:(?:[A-Z][\w-]*\s+){0,3})"
    r"(?:calls?|called|terms?|termed|known as|refers? to as)\s+(?:an?\s+|the\s+)?(" + ACR + r")\b")
# "the stability assessment (QSA)"
GLOSS_PAREN_AFTER = re.compile(r"\b((?:[a-z][\w-]*\s+){1,5}?)\((" + ACR + r")\)")
# "QSA (the stability assessment)" or "QSA, short for quick study,"
GLOSS_PAREN_BEFORE = re.compile(
    r"\b(" + ACR + r")\s*(?:\(\s*(?:the\s+|a\s+|an\s+)?([^)]{3,60})\)"
    r"|,\s*(?:short for|which stands for|meaning)\s+(?:the\s+|a\s+|an\s+)?([^,.;]{3,60}))")

STOP = frozenset("""a an the of to in on at for by with from and or but as is are was were be been
being that this these those it its their his her they them he she we which who whom whose what
than then there here not no so if into over under about after before up down out off per via
will would can could should may might must shall do does did has have had also said says""".split())


def _words(s: str) -> list[str]:
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower())


def _content(s: str) -> list[str]:
    return [w for w in _words(s) if w not in STOP and len(w) > 2]


def _stem(w: str) -> str:
    for suf in ("ing", "ed", "es", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def _in(word: str, haystack_words: set[str]) -> bool:
    return word in haystack_words or _stem(word) in {_stem(h) for h in haystack_words}


def glosses(text: str) -> list[tuple[str, str]]:
    """Every (acronym, explaining words) pair the text asserts."""
    out = []
    for m in GLOSS_CALLS.finditer(text):
        out.append((m.group(2), m.group(1).strip()))
    for m in GLOSS_PAREN_AFTER.finditer(text):
        out.append((m.group(2), m.group(1).strip()))
    for m in GLOSS_PAREN_BEFORE.finditer(text):
        out.append((m.group(1), (m.group(2) or m.group(3) or "").strip()))
    return [(a, g) for a, g in out if _content(g)]


def gloss_unsupported(gloss: str, quotes: str) -> list[str]:
    qw = set(_words(quotes))
    return [w for w in _content(gloss) if not _in(w, qw)]


def claim_problems(c: dict) -> list[str]:
    cid = c.get("id", "?")
    t, q = str(c.get("text") or ""), str(c.get("quote") or "")
    if not t.strip() or not q.strip():
        return []
    probs = []
    qlow = q.lower()
    for m in SCOPE_RE.finditer(t):
        w = m.group(1).lower()
        if not re.search(r"\b" + re.escape(w) + r"\b", qlow):
            probs.append(f"{cid}: the text says {w!r} ({t[max(0, m.start() - 30):m.end() + 30]!r}) "
                         f"and the quote does not carry it. A scope word is a claim about a set. "
                         f"Lengthen the quote to the words that state it, or cut the word")
    for m in RANGE_RE.finditer(t):
        year = m.group(2)
        if not re.search(r"\b" + re.escape(m.group(1).lower()) + r"\s+" + year, qlow):
            probs.append(f"{cid}: the text says {m.group(0)!r}, a range, and the quote does not. "
                         f"A row for one year proves that year. Scope the text to the year the quote "
                         f"carries, or quote the range")
    for acr, g in glosses(t):
        miss = gloss_unsupported(g, q)
        if miss:
            probs.append(f"{cid}: the text explains {acr} as {g!r} and the quote carries none of "
                         f"{miss}. An expansion is a fact about the acronym: quote a source that "
                         f"defines it, or say only what the source calls it")
    # TAIL: "..., and <verb> <clause>" whose every content word is absent from the quote.
    qw = set(_words(q))
    for m in re.finditer(r"\band\s+((?:also\s+)?[a-z]+(?:ed|s)\b[^.;]*)", t):
        # The first word is the clause's verb, often the quote's own verb repeated ("asked ...
        # and asked who would pay"), so the clause is judged on what follows it.
        tail = _content(m.group(1))[1:]
        if len(tail) >= 3 and not any(_in(w, qw) for w in tail):
            probs.append(f"{cid}: the text adds {('and ' + m.group(1)).strip()!r}, and none of its "
                         f"words are in the quote. Quote the sentence that says it, or make it its "
                         f"own claim")
    return probs


def check_claims(doc: dict) -> list[str]:
    claims = doc.get("claims") if isinstance(doc, dict) else None
    if not isinstance(claims, list):
        return []
    return [p for c in claims if isinstance(c, dict) for p in claim_problems(c)]


def surface_texts(base: Path) -> list[tuple[str, str]]:
    out = []
    cap = base / "caption.txt"
    if cap.exists():
        out.append(("caption", cap.read_text(encoding="utf-8", errors="replace")))
    cp = base / "copy.json"
    if cp.exists():
        try:
            doc = json.loads(cp.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return out
        slides = doc.get("slides") if isinstance(doc, dict) else doc
        for i, s in enumerate(slides or [], 1):
            if isinstance(s, dict):
                for k in ("kicker", "headline", "body", "dek", "foot"):
                    if isinstance(s.get(k), str):
                        out.append((f"slide {s.get('n', i)} {k}", s[k]))
    return out


def check_surfaces(base: Path, doc: dict) -> list[str]:
    quotes = " ".join(str(c.get("quote") or "") for c in (doc.get("claims") or [])
                      if isinstance(c, dict))
    probs = []
    for where, text in surface_texts(base):
        for acr, g in glosses(text):
            miss = gloss_unsupported(g, quotes)
            if miss:
                probs.append(f"{where}: explains {acr} as {g!r} and no claim's quote carries "
                             f"{miss}. Source the expansion or print only the source's own term")
    return probs


def dated(base: Path) -> bool:
    return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", base.name)) and base.name > SINCE


def check(base: Path, force: bool = False) -> list[str]:
    if not force and not dated(base):
        return []
    cp = base / "claims.json"
    if not cp.exists():
        return [f"no claims.json in {base}, so no claim's text could be read against its quote"]
    doc = json.loads(cp.read_text(encoding="utf-8"))
    return check_claims(doc) + check_surfaces(base, doc)


def self_test() -> int:
    import tempfile
    fails = 0

    def ok(label, cond):
        nonlocal fails
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}")
        fails += 0 if cond else 1

    def one(text, quote, cid="c1"):
        return claim_problems({"id": cid, "text": text, "quote": quote})

    # The four shipped defects, as the judges found them, must each go red.
    ok("no. 92 c20 'From 2042' over a one-year row goes red", one(
        "From 2042 the levy with and without the limitation is the same $35,000,215.",
        "2042 $35,000,215 $623,828,285 $35,000,215 $269,700,157 $0 $354,128,128"))
    ok("no. 92 c27 'only' over 'simply with a broker' goes red", one(
        "TSMC's only executed agreement is with a real estate broker it authorized to negotiate for land.",
        "simply with a real estate broker that Applicant authorized to begin negotiating for land"))
    ok("no. 93 c16's added clause goes red", one(
        "Residents asked for wider setbacks to protect neighbors from persistent noise and asked who "
        "would pay if a facility shuts down.",
        "residents asked for wider setbacks to protect neighbors from persistent noise"))
    ok("no. 94 c12's QSA gloss goes red", one(
        "Batch Zero projects whose models fail won't be eligible for the stability assessment ERCOT "
        "calls a QSA.",
        "Batch Zero projects subject to the NOG Section 2.15 VRT requirements will not be eligible "
        "for QSA if their dynamic models do not demonstrate the applicable ride-through performance."))
    ok("a parenthetical gloss goes red", one(
        "Projects reach the quick stability assessment (QSA) after review.",
        "Projects reach QSA after the review is complete and accepted by staff"))
    # The shipped repairs, which the round 3 judges accepted, must pass.
    ok("no. 92 c20 as repaired passes", not one(
        "In 2042 the levy with and without the limitation is the same $35,000,215 and the annual loss is $0.",
        "2042 $35,000,215 $623,828,285 $35,000,215 $269,700,157 $0 $354,128,128"))
    ok("no. 92 c27 as repaired passes", not one(
        "Asked by the Comptroller about this application, TSMC said its executed agreement is with a "
        "real estate broker it authorized to begin negotiating for land.",
        "simply with a real estate broker that Applicant authorized to begin negotiating for land"))
    ok("no. 94 c12 as repaired ('what ERCOT calls a QSA') passes", not one(
        "Batch Zero projects subject to ERCOT's NOG Section 2.15 ride-through requirements whose models "
        "fail to show the required performance won't be eligible for what ERCOT calls a QSA.",
        "Batch Zero projects subject to the NOG Section 2.15 VRT requirements will not be eligible for "
        "QSA if their dynamic models do not demonstrate the applicable ride-through performance."))
    ok("a scope word the quote carries passes", not one(
        "Only two counties filed a notice this year.",
        "only two counties filed the required notice in the calendar year"))
    ok("a sourced expansion passes", not one(
        "The quick stability assessment (QSA) follows the study.",
        "the Quick Stability Assessment (QSA) follows the Stability Study"))

    # Surfaces: no. 94's caption gloss goes red, and the date gate holds.
    with tempfile.TemporaryDirectory() as td:
        base = Path(td) / "2026-12-05"
        base.mkdir()
        (base / "claims.json").write_text(json.dumps({"claims": [{
            "id": "c12", "text": "Projects won't be eligible for what ERCOT calls a QSA.",
            "quote": "Batch Zero projects will not be eligible for QSA if their dynamic models fail"}],
            "rejected": []}))
        (base / "caption.txt").write_text("Most fail the stability assessment ERCOT calls a QSA.\n")
        got = check(base)
        ok("no. 94's caption gloss goes red on a dated run", any(g.startswith("caption") for g in got))
        (base / "caption.txt").write_text("Most will not be eligible for what ERCOT calls a QSA.\n")
        ok("the repaired caption passes", check(base) == [])
        old = Path(td) / "2026-12-03"
        old.mkdir()
        ok("a deck dated before SINCE is not re-judged", check(old) == [])

    print(f"\nclaim_scope self-test: {'all passed' if not fails else f'{fails} FAILED'}")
    return 1 if fails else 0


def main(argv: list[str]) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--date")
    ap.add_argument("--dir", help="a run directory (out/<date> or runs/carousel/<date>)")
    ap.add_argument("--force", action="store_true", help="judge a run dated before SINCE")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    base = Path(a.dir) if a.dir else (REPO_ROOT / "out" / a.date if a.date else None)
    if base is None:
        ap.error("give --date, --dir or --self-test")
    try:
        probs = check(base, force=a.force)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"claim_scope: could not run: {exc}", file=sys.stderr)
        return 2
    for p in probs:
        print(f"  - {p}")
    if probs:
        print(f"claim_scope: {len(probs)} claim text(s) say more than their quote", file=sys.stderr)
        return 1
    print(f"claim_scope: clean ({base.name})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
