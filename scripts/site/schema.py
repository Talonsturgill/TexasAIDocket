#!/usr/bin/env python3
"""schema.py — the record as structured data, so a machine can read what a person reads.

WHY THIS EXISTS

Every one of the 148 built pages shipped the same two blocks, `WebSite` and `Organization`,
and nothing else. Five distinct types across the whole site, three of them on one page. The
sibling ships twenty, including 208 question and answer pairs, 122 articles, 69 breadcrumb
trails and a `Report` per decision carrying its own citations.

That gap is invisible from the page, which is how a build wave was marked complete over it.
Nothing renders differently, nothing throws, and the site simply does not say in machine
readable form any of what it says in prose.

It matters twice over. Search engines build rich results, breadcrumbs and dataset entries out
of exactly these blocks, and answer engines ingest them as the cleanest statement of what a
page asserts. A record whose whole argument is that it is checkable should be the easiest
record on the internet for a machine to check.

WHAT IS EMITTED, AND WHY EACH TYPE IS THE HONEST ONE

  Organization    one node at `/#org`, referenced by `@id` everywhere else. Repeating the
                  publisher object on 151 pages, which is what we did, builds no graph at all.
  Dataset         the record itself, at `/record/#dataset`. This is what Google Dataset Search
                  reads, and the docket is a genuine dataset with a licence and a schema.
  Report          one per tracked decision, `isPartOf` the dataset, carrying its citations,
                  the body that decides, where it applies and the span it covers.
  FAQPage         the questions a reader actually arrives with, answered from the record.
  BreadcrumbList  the trail, on every page that has one.
  CollectionPage  the hubs, so a listing is not mistaken for an article.

NO `NewsArticle`, DELIBERATELY. The sibling ships 122 because its item pages are written
articles. These are a RECORD. `Report` plus `Dataset` is what a tracked decision actually is,
and wearing `NewsArticle` to catch a rich result would be a small lie told to a machine, which
is the same as telling it to a reader.

`FAQPage` IS EMITTED WITH ITS EYES OPEN, and this reverses an earlier call in this repo that
was right about its own facts. `docket_dataset_ld` carried the note that `Dataset` is "the one
structured-data type with a documented, currently operating consumer" and that FAQ rich results
were retired. **That is true and it stays true.** Google cut FAQ rich results back to
well-known government and health sites in 2023, and this site is not one, so nothing here
should be justified by a rich result it will not get.

It is emitted for the other consumer, which is the one the owner actually asked about. Answer
engines and model crawlers read `FAQPage` as the cleanest available statement of what a page
asserts, question paired to answer, with no layout to strip. 633 pairs computed from a
fact-checked record is the most machine-legible form this record has. The honest summary is
that this buys ingestion quality rather than a blue-link decoration, and if that ever stops
being true the block should come out rather than be re-justified.

EVERY ANSWER IS COMPUTED, NEVER WRITTEN

An FAQ answer is published copy and the compute-not-generate law owns it. The question shapes
are a fixed list and each answer is assembled from named ledger fields and from arithmetic done
here in Python. No model writes one. A model writing an answer would be writing a claim, and a
claim in this project needs a claim-id and a fetched source.

The house rules apply to every sentence below: no first person, no colons or semicolons, no em
dashes, ordinal dates, "can't" rather than "cannot".

WHAT THIS FILE CANNOT DO. Check itself. JSON-LD lives inside a `<script>` and
`house_style_check` strips those before linting, for a good reason of its own, so the prose
here is the largest unlinted surface on the site until `schema_check.py` reads it. That gate is
not optional and ships with this.

    schema.py --self-test
"""
from __future__ import annotations

import argparse
import datetime as _dt
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# Schema.org's own vocabulary for a body that decides. `type` in the ledger is our filing
# word; this is the public one, and the mapping is here rather than in the ledger so a
# vocabulary change never rewrites the record.
DECIDER_TYPE = {
    "state-agency": "GovernmentOrganization",
    "federal-agency": "GovernmentOrganization",
    "legislature": "GovernmentOrganization",
    "court": "GovernmentOrganization",
    "city": "GovernmentOrganization",
    "county": "GovernmentOrganization",
    "special-district": "GovernmentOrganization",
    "utility": "Organization",
    "company": "Organization",
    "university": "CollegeOrUniversity",
    "nonprofit": "Organization",
}

LICENSE = "https://creativecommons.org/licenses/by/4.0/"


class Ctx:
    """What the builder knows and this module needs, passed in rather than imported.

    `site_build` imports this file, so this file importing it back would be a cycle. The three
    label functions are passed rather than reimplemented because each one is a house rule with
    a written reason, and a second copy is how a URL and a heading drift apart.
    """

    def __init__(self, *, site_url, site_name, topic_label, room_label, ordinal,
                 same_as=(), linked_pages=()):
        self.site_url = site_url.rstrip("/")
        self.site_name = site_name
        self.topic_label = topic_label
        self.room_label = room_label
        self.ordinal = ordinal
        # The profiles this record keeps elsewhere. Passed in for the same reason the label
        # functions are: `site_build` owns the list, and this file importing it back is a cycle.
        # One profile named twice is still one claim, so the list is deduplicated in order.
        self.same_as = list(dict.fromkeys(same_as))
        # The paths every page links to in its footer. A trust page counts as published when
        # it is in this list, because the footer link is what `link_check` proves resolves.
        self.linked_pages = list(linked_pages)

    def url(self, path: str = "") -> str:
        return f"{self.site_url}/{path.lstrip('/')}" if path else f"{self.site_url}/"


# ------------------------------------------------------------------ small computed helpers
def _date(s: str):
    try:
        return _dt.date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def _dates(it: dict) -> list:
    out = [(_date(k.get("date")), k) for k in it.get("key_dates") or []]
    return sorted([(d, k) for d, k in out if d], key=lambda p: p[0])


def _counties(it: dict) -> list:
    return sorted((it.get("geography") or {}).get("counties") or [])


def _sources(it: dict) -> list:
    """Distinct sources behind an item, in first-seen order, deduplicated by URL.

    Deduplicated because a claim set of six routinely rests on three documents, and a citation
    list that repeats one URL four times tells a machine the record is thinner than it is.
    """
    seen, out = set(), []
    for c in it.get("claims") or []:
        u = c.get("source_url")
        if u and u not in seen:
            seen.add(u)
            out.append(c)
    return out


def source_titles(items: list) -> set:
    """Every source title in the record, which is QUOTED MATERIAL and never linted.

    `house_style_check` strips `<blockquote>` and `<cite>` before it reads a page, because
    rewriting a source's own words to fit house style is falsifying a quotation, which is a
    far worse failure than an inconsistent dash. **A document's TITLE is the document's own
    words by exactly the same argument.** The Federal Register really did name a notice
    "Proposed Information Collection; ATUS Artificial Intelligence (AI) Questions", and the
    Southwest Power Pool really is joined to the Association of Electric Companies of Texas by
    an em dash in the title of the thing that was fetched. Neither is ours to tidy.

    So the exemption is DERIVED FROM THE RECORD rather than declared. A span is exempt only if
    it appears verbatim as a `source_title` on a claim, which means it cannot be used to smuggle
    a sentence this project wrote past the punctuation rules.
    """
    return {c["source_title"] for it in items for c in (it.get("claims") or [])
            if c.get("source_title")}


def strip_quoted(text: str, titles: set) -> str:
    """`text` with every verbatim source title removed, for linting the rest.

    Longest first, so a title that contains another is not left in fragments.
    """
    for t in sorted(titles, key=len, reverse=True):
        text = text.replace(t, " ")
    return text


def authorised_numerals(it: dict, today: str) -> set:
    """Every numeral a generated sentence about this item is allowed to state.

    DERIVED FROM THE LEDGER, NEVER FROM THE GENERATOR. That distinction is the whole value.
    Building the allow-list from the same code that writes the sentence would be circular and
    would prove nothing, so this reads the record's own fields and the counts of its own
    collections. If the generator ever computed nineteen counties where the record holds
    twenty two, nineteen would not be in this set.

    It is the same discipline the ask lane arrived at, written down in its worklog: a machine
    may state a number only if that number was in what it was given.

    WHAT THIS PROVES, said exactly. That every figure traces to a value in the record or to a
    sanctioned count over it. It does NOT prove the arithmetic chose the right operation, which
    is what the self-test's own assertions are for. Two different questions, two mechanisms.
    """
    out: set[str] = set()

    def add(n):
        out.add(str(n))

    for d, k in _dates(it):
        add(d.year), add(d.day), add(d.month)
        add(f"{d.day:02d}"), add(f"{d.month:02d}")
        # The gap to today, which is what "in three days" and "tomorrow" are rendered from.
        now = _date(today)
        if now:
            add(abs((d - now).days))
    counties = _counties(it)
    for n in (len(counties), max(0, len(counties) - 4)):
        add(n)
    srcs = _sources(it)
    add(len(srcs))
    add(sum(1 for c in srcs if str(c.get("source_type", "")).startswith("primary")))
    # THE DAY THE RECORD WAS LAST CHECKED, which one generated sentence states and which is
    # not in key_dates. Missing it made a correctly rendered date look invented.
    lv = _date(it.get("last_verified"))
    if lv:
        add(lv.year), add(lv.day), add(lv.month)
        add(f"{lv.day:02d}"), add(f"{lv.month:02d}")

    # Numerals already inside ledger prose. `summary` and `public_access.how` are reader copy
    # and are gated by the page's own numeral lint, so a figure quoted out of them is one the
    # record already stands behind.
    for field in (it.get("summary"), (it.get("public_access") or {}).get("how"),
                  it.get("title"), *[k.get("note") for k in it.get("key_dates") or []]):
        if field:
            out |= set(numerals_in(field))
    return out


# ONE TOKENISER FOR THE WHOLE PROJECT, borrowed rather than written again.
#
# This file had its own, `\d[\d,]*(?:\.\d+)?%?`, and it was wrong in the exact way
# `numeral_lint` had already documented and fixed: a token that may contain a comma but need not
# END on a digit swallows the sentence's punctuation. "Room 170, Austin" came back as the token
# "170," which then matched the identical figure nowhere, so a correctly rendered address looked
# like an invented number.
#
# The lesson is not "fix the regex". It is that there was a second regex at all. `numeral_lint`
# owns what a numeral is, so it is imported, and the two halves of every comparison are now
# incapable of disagreeing.
import numeral_lint as _nl                                                        # noqa: E402

# THE SAME ARGUMENT, FOR STATE RATHER THAN FOR NUMERALS. `docket_build.window_state` owns
# whether a comment window is open TODAY, and it is imported here for exactly the reason
# `numeral_lint` above is: a second copy of that arithmetic is a second copy that will
# eventually disagree. `site_context` imports this module, so the helper is taken from
# `docket_build`, which imports neither.
import docket_build as _dk                                                        # noqa: E402


def numerals_in(text: str) -> list:
    return _nl.NUMERAL.findall(text or "")


def _plural(n: int, one: str, many: str) -> str:
    return one if n == 1 else many


def _spell(n: int) -> str:
    """Small counts as words, so a sentence does not open on a digit.

    Every one of these is still a COMPUTED value. Spelling a number the code counted is a
    rendering rule, the same as rounding, and not a numeral anybody typed.
    """
    words = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
             "ten", "eleven", "twelve")
    return words[n] if 0 <= n < len(words) else str(n)


# ------------------------------------------------------------------ the nodes
# THE PERSON WHO BUILDS THE PUBLICATION, defined once. The footer credit, the about page and the
# Organization node all read these two values, so the name and the profile cannot drift apart.
# The owner asked on 2026-12-02 for a "built by" credit so a reader can connect the publication
# to the person behind it. The URL is the owner's own LinkedIn profile.
BUILDER_NAME = "Talon Sturgill"
BUILDER_URL = "https://www.linkedin.com/in/talonsturgill"
# The visible credit reads exactly "Built by Talon", the owner's words on 2026-12-03. The full
# name stays in the structured data, where it identifies the person.
BUILDER_LINK_TEXT = "Talon"


def builder_node(ctx: Ctx) -> dict:
    """The founder as a Person, with `sameAs` tying this site to the builder's own profile."""
    return {
        "@type": "Person",
        "@id": ctx.url("#founder"),
        "name": BUILDER_NAME,
        "url": BUILDER_URL,
        "sameAs": [BUILDER_URL],
    }


# THE TRUST PAGES, AS THE NEWS VOCABULARY NAMES THEM. Google's news systems and answer engines
# read these properties on a `NewsMediaOrganization` as the publisher's own statement of how it
# works. Each property lists the paths that can honestly answer it, best first, and is emitted
# only when one of them is a page this site links in its footer. So a standards or corrections
# page starts being claimed the day it ships and never a day before, and no property points at
# a page that does not say what the property promises. `about/` answers only the two questions
# it actually covers, how this publication checks a fact and what it is.
TRUST_PROPERTIES = [
    ("publishingPrinciples", ("standards/", "editorial-standards/", "about/")),
    ("verificationFactCheckingPolicy", ("standards/", "editorial-standards/", "about/")),
    ("correctionsPolicy", ("corrections/",)),
    ("actionableFeedbackPolicy", ("corrections/",)),
    ("ethicsPolicy", ("ethics/", "standards/", "editorial-standards/")),
    ("ownershipFundingInfo", ("ownership/", "funding/")),
    ("masthead", ("masthead/",)),
]


def trust_links(ctx: Ctx) -> dict:
    """Each trust property this site can back with a published page, and that page's URL."""
    have = set(ctx.linked_pages)
    out = {}
    for prop, paths in TRUST_PROPERTIES:
        hit = next((p for p in paths if p in have), None)
        if hit:
            out[prop] = ctx.url(hit)
    return out


def org_node(ctx: Ctx) -> dict:
    """The publisher, defined once. Everything else points at this by `@id`.

    `NewsMediaOrganization`, because that is what this is: a publication with a byline, an
    archive of dated stories and a corrections practice. Plain `Organization` told a news
    reader nothing a business card would not. It is a subtype, so every reader of the old type
    still reads it."""
    node = {
        "@type": "NewsMediaOrganization",
        "@id": ctx.url("#org"),
        "name": ctx.site_name,
        "url": ctx.url(),
        "description": "A public, fact-checked record of decisions about artificial "
                       "intelligence in Texas.",
        # The square hoist mark already ships for saved home screens and clears Google's
        # published minimum for an Organization logo. Naming that exact asset here joins the
        # visual identity to the entity instead of leaving a crawler to infer one from a tab
        # icon or the social card.
        "logo": {
            "@type": "ImageObject",
            "@id": ctx.url("#logo"),
            "url": ctx.url("apple-touch-icon.png"),
            "contentUrl": ctx.url("apple-touch-icon.png"),
            "width": 180,
            "height": 180,
        },
    }
    # `sameAs` IS THE ENTITY CLAIM, and it is the whole reason the social row is worth more
    # than decoration. It tells a search engine and an answer engine that this site and those
    # profiles are one organisation, so a mention of any of them resolves to the same thing.
    # Emitted only when there is something to claim, because an empty array is a smaller lie
    # than a wrong one but it is still noise in the graph.
    if ctx.same_as:
        node["sameAs"] = list(ctx.same_as)
    node.update(trust_links(ctx))
    node["founder"] = builder_node(ctx)
    return node


def dataset_agent(ctx: Ctx) -> dict:
    """Who made and publishes a dataset, typed the one way Google's Dataset reader accepts.

    Search Console, December 8th, 2026, "Invalid object type for field creator" and the same
    for "publisher", on every page whose Dataset pointed at `/#org` once that node became a
    `NewsMediaOrganization` on December 7th. Google's Dataset reader takes Person or
    Organization here and rejects a subtype, exactly as it rejected State under
    spatialCoverage in August. So the dataset names the publisher as a plain Organization,
    inline and with no `@id`. An `@id` would merge it back into the news node and carry the
    subtype with it. The news node stays a `NewsMediaOrganization` for the readers that
    want one, and `url` still ties the two to the same site.
    """
    return {"@type": "Organization", "name": ctx.site_name, "url": ctx.url()}


def dataset_node(ctx: Ctx, items: list, today: str) -> dict:
    """The record as a dataset, which is what it is and what Dataset Search reads."""
    spans = [d for it in items for d, _ in _dates(it)]
    node = {
        "@type": "Dataset",
        "@id": ctx.url("record/#dataset"),
        "name": f"{ctx.site_name}, the tracked record",
        "description": "Every tracked decision about artificial intelligence in Texas, with "
                       "the body that decides, the dates that matter, whether the public has "
                       "a way in, and a fetched source behind every fact.",
        "url": ctx.url("record/"),
        "license": LICENSE,
        "isAccessibleForFree": True,
        "inLanguage": "en-US",
        "creator": dataset_agent(ctx),
        "publisher": dataset_agent(ctx),
        "dateModified": today,
        "keywords": ["Texas", "artificial intelligence", "data centers", "ERCOT",
                     "public records", "state policy"],
        # Place, not State (Search Console, August 20th, 2026, "Invalid object type for field
        # spatialCoverage"). Google's Dataset reader takes Text or Place here and rejects a
        # subtype. The Report nodes keep their State and County places, which it doesn't read.
        "spatialCoverage": {"@type": "Place", "name": "Texas, United States"},
        "variableMeasured": [
            {"@type": "PropertyValue", "name": "status",
             "description": "Whether the decision is pending, decided or withdrawn."},
            {"@type": "PropertyValue", "name": "public_access",
             "description": "Whether a member of the public has a dated way to take part."},
            {"@type": "PropertyValue", "name": "claims",
             "description": "Each fact with its verbatim quote and the source it was "
                            "fetched from."},
        ],
    }
    if spans:
        node["temporalCoverage"] = f"{min(spans).isoformat()}/{max(spans).isoformat()}"
    return node


def _is_iso_date(s: str) -> bool:
    try:
        _dt.date.fromisoformat(s)
    except (TypeError, ValueError):
        return False
    return True


def item_modified(it: dict, today: str) -> str:
    """When this item's PAGE last changed, which is not the same day its source was checked.

    `last_verified` answers "when was this re-read against the source", and it is the right
    field for that and the wrong one for `dateModified`. A correction changes the published text
    without re-reading anything: on 2026-09-10 `tx-2026-0130` lost two sentences its own claims
    did not carry, and its `last_verified` stayed at the 8th because nothing was re-fetched.
    The item page then went out with materially different prose and JSON-LD saying it had not
    been modified since the 8th, which is a promise to a crawler that the page is stale.

    Moving `last_verified` forward instead would have been the worse fix. It would say the
    source was checked on a day it was not, and the staleness gate reads that field.

    So the page's modification date is the later of the two dates the item actually holds, and
    the two questions stay separate.
    """
    dates = [d for d in [it.get("last_verified")]
             + [h.get("date") for h in (it.get("history") or []) if isinstance(h, dict)]
             if isinstance(d, str) and _is_iso_date(d)]
    return max(dates) if dates else today


def report_node(ctx: Ctx, it: dict, today: str) -> dict:
    """One tracked decision, with everything the record holds about it."""
    ds = _dates(it)
    url = ctx.url(f"item/{it['id']}/")
    dec = it.get("decider") or {}
    node = {
        "@context": "https://schema.org",
        "@type": "Report",
        "@id": url + "#report",
        "headline": it["title"],
        "name": it["title"],
        "description": it["summary"],
        "url": url,
        "identifier": it["id"],
        "inLanguage": "en-US",
        "license": LICENSE,
        "isAccessibleForFree": True,
        "author": {"@id": ctx.url("#org")},
        "publisher": {"@id": ctx.url("#org")},
        "isPartOf": {"@id": ctx.url("record/#dataset")},
        "dateModified": item_modified(it, today),
        "keywords": sorted({ctx.topic_label(it["topic"]), "Texas",
                            "artificial intelligence"} | ({dec["name"]} if dec.get("name")
                                                          else set())),
        "about": {"@type": "Thing", "name": it["title"], "description": it["summary"]},
    }
    if ds:
        node["datePublished"] = ds[0][0].isoformat()
        node["temporalCoverage"] = f"{ds[0][0].isoformat()}/{ds[-1][0].isoformat()}"

    if dec.get("name"):
        node["mentions"] = [{
            "@type": DECIDER_TYPE.get(dec.get("type"), "Organization"),
            "name": dec["name"],
        }]

    node["spatialCoverage"] = _spatial(it)

    cites = [{"@type": "CreativeWork", "name": c.get("source_title") or c["source_url"],
              "url": c["source_url"]}
             for c in _sources(it) if c.get("source_url")]
    if cites:
        node["citation"] = cites
    return node


def _spatial(it: dict):
    """Where the decision applies, as Place nodes rather than as a sentence.

    A county list is the most machine useful thing this record holds about geography and it
    renders today only as prose in a chip row. Twenty two counties on one transmission line is
    twenty two places a query could match.
    """
    g = it.get("geography") or {}
    if g.get("statewide"):
        return {"@type": "State", "name": "Texas"}
    out = []
    if g.get("metro"):
        out.append({"@type": "Place", "name": g["metro"],
                    "containedInPlace": {"@type": "State", "name": "Texas"}})
    for c in _counties(it):
        out.append({"@type": "AdministrativeArea", "name": f"{c} County",
                    "containedInPlace": {"@type": "State", "name": "Texas"}})
    if not out:
        return {"@type": "State", "name": "Texas"}
    return out[0] if len(out) == 1 else out


# ------------------------------------------------------------------ the questions
def _subject(title: str) -> str:
    """A docket title as the opening sentence of a question, with no doubled full stop.

    Titles arrive from the ledger and a few carry trailing whitespace or a full stop of their
    own. Both would render as "... Matador .. Has it been decided?" once a frame appends one.
    """
    return title.strip().rstrip(".").strip()


# THE TWELVE KINDS OF QUESTION, each with the page it gets and the heading that page wears.
#
# WHY A MAP AND NOT A DERIVATION. A shape comes out of `shape_of` reading "Who decides it",
# which is exactly right inside a summary where the headline has just named the subject, and
# unbound as the title of a page, where "it" refers to nothing yet. So the heading binds the
# pronoun once. There is no way to derive "Who decides" from "Who decides it" that would not
# be a worse guess than writing it down.
#
# WHY IT LIVES HERE. Next to the frames it names, so changing a frame and changing its page are
# the same edit in the same file. `questions_check` asserts the map and the frames agree in BOTH
# directions on every build: a frame with no entry fails, and an entry no frame produces fails.
# The second direction is the one that rots quietly, because a stale entry just renders an empty
# page that looks fine.
QUESTION_KINDS = [
    ("What is this decision", "what-it-is", "What each decision is",
     "The record's own summary of every entry it carries."),
    ("Who decides it", "who-decides", "Who decides",
     "The body holding the pen on each decision."),
    ("Can the public take part", "taking-part", "How the public can take part",
     "The room each decision is being made in, and what that room allows."),
    ("Can the public comment on it", "open-comment", "Where a comment window is open",
     "The decisions taking written comment right now."),
    ("Where in Texas does it apply", "where-in-texas", "Where in Texas each one applies",
     "Counties and metros, from the geography on the record."),
    ("Has it been decided", "decided-or-pending", "What has been decided",
     "Settled, pending or withdrawn, for every entry."),
    ("What happens next", "what-happens-next", "What happens next",
     "The next dated step on each decision, counted against today."),
    ("When did it start", "when-it-started", "When each one started",
     "The earliest date on every entry's record."),
    ("What kind of decision is it", "kind-of-decision", "What kind of decision each one is",
     "The topic each entry is filed under."),
    ("What sources back it", "sources-behind-it", "What sources back each one",
     "How many documents stand behind an entry, and how many are primary."),
    ("Is it on the ERCOT grid", "on-the-ercot-grid", "Which are on the ERCOT grid",
     "Inside or outside the interconnection that covers most of Texas."),
    ("When was it last checked", "last-checked", "When each one was last checked",
     "The date every fact on an entry was last verified against its source."),
]


# THE ONE ANSWER SHAPE WHOSE COMMAS ARE DELIMITERS.
#
# `Where in Texas does it apply?` answers with a list of county names, and a page of fifty five
# of those measures 7.3 commas per hundred words against a 3.97 ceiling while containing no
# writer's comma at all. The house cure for a comma is to split the sentence at it, and there
# is no way to split "Carson, Potter and Randall Counties" into sentences. The rule is
# measuring something it has no advice about, which is exactly what `data-prose="data"` is for.
#
# AND THE MARKER IS EARNED, NOT ASSERTED. `list_answer_ok` checks that every comma in the
# answer is followed by a name the record actually holds for that item, so the exemption is a
# promise about the CONTENT of the sentence rather than about where it sits on the page. A
# frame that started writing prose into this shape would fail the check rather than inherit a
# hole. The self test runs it over every item in the ledger.
LIST_ANSWER_SHAPES = {"Where in Texas does it apply"}


def list_answer_ok(it: dict, answer: str) -> bool:
    """Every comma in a list answer separates two names this item's record carries."""
    names = set((it.get("geography") or {}).get("counties") or [])
    if (it.get("geography") or {}).get("metro"):
        # A metro reads "Austin-Round Rock-San Marcos, TX", so its own comma is part of a name.
        names |= {(it["geography"]["metro"].split(",")[-1] or "").strip()}
    for tail in answer.split(",")[1:]:
        word = tail.strip().split(" ")[0].rstrip(".")
        if word not in names:
            return False
    return True


def shape_of(q: str, title: str) -> str:
    """The KIND of question, which is the frame with its subject removed.

    The questions page groups by this, because a reader arrives with a kind of question rather
    than with a decision. It lives here, next to the frames it strips, so that changing a frame
    and changing the grouping are the same edit. The page used to reverse this out with
    `q.replace(it["title"], "")`, which is a second copy of a rule that only one of the two
    files knows.
    """
    head = _subject(title) + ". "
    return (q[len(head):] if q.startswith(head) else q).rstrip("?").strip()


def qa_pairs(ctx: Ctx, it: dict, today: str) -> list:
    """The questions a reader arrives with, answered from the record and nothing else.

    A FIXED LIST OF SHAPES. Every answer is assembled from named fields and from arithmetic
    done here, so the whole set is reproducible from the ledger and none of it is written.

    A question whose answer the record does not hold is DROPPED rather than answered vaguely.
    "No information is available" is a sentence that helps nobody and it would be the most
    repeated sentence on the site.

    THE SUBJECT IS A SENTENCE OF ITS OWN, AND THAT IS THE WHOLE GRAMMAR OF THIS FUNCTION.

    Every one of these frames used to splice the title in as a noun phrase, and a docket title
    is not a noun phrase. It is a headline with a finite verb in it. "Amarillo City Council
    authorizes a twenty year water supply agreement" spliced into "Has X been decided?" produces
    "Has Amarillo City Council authorizes a twenty year water supply agreement been decided?",
    and all 633 published pairs read like that. Eleven of the twelve shapes were broken; the
    twelfth, "What is X?", needs a noun phrase just as much and was broken too.

    That is worse here than anywhere else on the site. This is the copy answer engines quote
    back to people, and it is the page built for somebody who typed a whole sentence into a
    search box.

    The fix costs no new data and loses no search term. The headline becomes the first sentence
    and the question follows it, referring back the way English refers back. "Amarillo City
    Council authorizes a twenty year water supply agreement. Has it been decided?" Every word of
    the title survives for matching, the frame is four words instead of a mangled clause, and it
    reads as what it is, which is a docket entry with a question attached.
    """
    t = _subject(it["title"])
    now = _date(today) or _dt.date.today()
    ds = _dates(it)
    g = it.get("geography") or {}
    dec = (it.get("decider") or {}).get("name")
    pa = it.get("public_access") or {}
    out = []

    def add(q, a):
        if a:
            out.append((q, a))

    add(f"{t}. What is this decision?", it["summary"])

    if dec:
        add(f"{t}. Who decides it?",
            f"{dec} decides. The record names the deciding body for every entry it carries.")

    # CAN THE PUBLIC TAKE PART. The most consequential answer on the page, so it is built from
    # the room the schema assigned rather than from a guess, and `contact_only` is worded to
    # claim only what that room actually means. Saying "no formal process" there was wrong on
    # real items and is a fault this project already paid for once.
    room, how = pa.get("room"), (pa.get("how") or "").strip()

    # THE ROOM THE READER IS STANDING IN TODAY, NOT THE KIND OF ROOM THE LEDGER RECORDED.
    #
    # Found on 2026-09-09 by the Phase 7 look, on the live page. `/questions/` counted SIX
    # decisions under "Where a comment window is open", described on that page as "The
    # decisions taking written comment right now". Three of the six had shut, on August 11th,
    # August 31st and the day before the build. Each of those three was also being told, in
    # its own answer, that a comment window is open, and one of them carried a headline saying
    # its deadline had been reached.
    #
    # This is the badge defect exactly, in a second place. `site_context.effective_room`
    # already carries the fix and its docstring already carries the argument, which is that
    # green on this site is a promise a door is open to a reader RIGHT NOW. The badge learned
    # and the questions page did not, because nothing tied the two together. So the answer is
    # not to repeat the arithmetic here, it is to ask the one function that owns it.
    #
    # A shut window is not silence. The record still holds what the window was and when it
    # closed, and a reader who arrives late is better served by that than by a page that skips
    # the question, which is the other thing GATE_LESSONS 44 warns about.
    if room == "open_comment" and _dk.window_state(it, today) == "closed":
        room = "comment_closed"

    if room == "open_comment":
        add(f"{t}. Can the public comment on it?",
            how or "A comment window is open. The item page carries the filing route.")
    elif room == "comment_closed":
        # NO PROMISE ABOUT A DATE THIS ANSWER CANNOT SEE. It used to say the item page carries
        # the date the window closed. `gate_schema` requires `public_access.closes` and does NOT
        # require a matching `comment_closes` key date, and the page's clock disappears once the
        # deadline passes, so an otherwise valid item can show no close date while this sentence
        # promises one. A review bot found it on the same run that wrote the branch. The answer
        # now states only what is true of every item that reaches it.
        add(f"{t}. Can the public take part?",
            "The comment window on this decision has closed. The deciding body is still named on "
            "the item page and is still reachable.")
    elif room == "open_meeting":
        add(f"{t}. Can the public take part?",
            how or "A public meeting is scheduled where testimony is possible.")
    elif room == "ballot":
        add(f"{t}. Can the public take part?",
            (how + " " if how else "")
            + "This is an election process. Its date is not a public comment deadline.")
    elif room == "contact_only":
        add(f"{t}. Can the public take part?",
            (how + " " if how else "")
            + "No dated public window is on the record. The deciding body is named and "
              "reachable.")
    elif room == "closed":
        add(f"{t}. Can the public take part?",
            how or "No public participation route is open for this decision.")

    # WHERE. Counties are counted rather than listed past a handful, because a sentence naming
    # twenty two of them is not an answer anybody reads.
    counties = _counties(it)
    if g.get("statewide"):
        # AN ERCOT MARKET RULE DOES NOT APPLY IN EVERY COUNTY, and this answer used to say it
        # did. `statewide` in this record means a statewide body acted and the door is open to
        # any Texan, which is the reading tx-2026-0024 established. Applicability is a different
        # question, and `on_ercot` is the record's own signal for it. A review bot found the two
        # collapsed into one sentence on 2026-09-09, telling readers outside ERCOT that a rule
        # governing the ERCOT region covers them.
        #
        # The flag is not the defect and flipping it is not the fix: gate_schema refuses an item
        # that names no county and is not statewide, so there is no third value to set. The
        # sentence is what was wrong.
        add(f"{t}. Where in Texas does it apply?",
            "It is a statewide body's action and it governs the ERCOT region rather than every "
            "county." if g.get("on_ercot") else "It applies statewide.")
    elif g.get("metro") and not counties:
        add(f"{t}. Where in Texas does it apply?", f"It applies in the {g['metro']} area.")
    elif counties:
        n = len(counties)
        # THE COMMAS HERE ARE DELIMITERS AND THE SENTENCE MUST NOT ADD MORE. A county list is
        # already at the density a list is, so the two commas this used to bolt on, one before
        # "and 18 more" and one before "in the Amarillo area", pushed a page of these to 13.5
        # per hundred words. Neither was doing any work a reader could name.
        # A SERIAL "AND", because "Carson, Potter, Randall Counties" is not a list in English,
        # it is a list in a database. It also drops a comma at no cost when the tail is named.
        head4 = counties[:4]
        named = (", ".join(head4[:-1]) + " and " + head4[-1]) if n <= 4 and len(head4) > 1 \
            else ", ".join(head4)
        rest = "" if n <= 4 else f" and {_spell(n - 4) if n - 4 < 13 else n - 4} more"
        where = f"{named} {_plural(n, 'County', 'Counties')}{rest}"
        if g.get("metro"):
            where += f" in the {g['metro']} area"
        add(f"{t}. Where in Texas does it apply?", f"It covers {where}.")

    status = it.get("status")
    if status:
        add(f"{t}. Has it been decided?", {
            "pending": "It is pending. No final decision is on the record.",
            "decided": "It has been decided. The dates on the item page carry when.",
            "withdrawn": "It was withdrawn.",
        }.get(status, f"Its status on the record is {status}."))

    # WHAT HAPPENS NEXT. The next dated thing in the future, computed against today.
    ahead = [(d, k) for d, k in ds if d > now]
    if ahead:
        d, k = ahead[0]
        days = (d - now).days
        when = "tomorrow" if days == 1 else f"in {_spell(days) if days < 13 else days} days"
        # THE KIND, NOT THE NOTE. A `key_dates` note is free text and is not gated as reader
        # copy anywhere, so notes run long: embedding one produced answers of 33 words against
        # a 30 word backstop. The kind is short, always present and always true, and the note
        # itself is on the item page where a reader who wants the detail already is.
        # AND NO ARTICLE HERE EITHER, FOR THE REASON SPELLED OUT TWELVE LINES DOWN. That fix was
        # made on the PAST branch and not on this one, so the same vocabulary that produced "was
        # a ordered" there produced "A expires is set for August 31st" here, on tx-2026-0149's
        # published page and in its JSON-LD FAQ. A code review caught it on 2026-09-12.
        #
        # The two branches read the same `kind` out of the same DATE_KINDS vocabulary, so a
        # repair to one of them was never going to be right for one and wrong for the other.
        # Phrased as the sibling is, the sentence reads for a noun and for a participle alike:
        # "The next dated step is expires, on August 31st" is flat but true, where the article
        # was ungrammatical.
        add(f"{t}. What happens next?",
            f"The next dated step is {k.get('kind', 'a step').replace('_', ' ')}, on "
            f"{ctx.ordinal(d)}, {when}.")
    elif ds:
        d, k = ds[-1]
        # NO ARTICLE AT ALL, BECAUSE THE KIND IS NOT ALWAYS A NOUN. The DATE_KINDS vocabulary
        # carries `ordered`, `signed`, `passed`, `filed`, `decided`, `withdrawn` and `expires`,
        # which are participles and verbs, so the article produced "The last dated step was a
        # ordered on September 1st" on tx-2026-0124's published page and on every item whose
        # last date is one of those. An "a or an" fix would only have made it "an ordered".
        # The sentence reads correctly for every kind in the vocabulary without one.
        add(f"{t}. What happens next?",
            f"No future date is on the record. The last dated step on it was "
            f"{k.get('kind', 'a step').replace('_', ' ')} on {ctx.ordinal(d)}.")

    if ds:
        first, _ = ds[0]
        add(f"{t}. When did it start?",
            f"The earliest date on its record is {ctx.ordinal(first)}, {first.year}.")

    topic = it.get("topic")
    if topic:
        # THE TOPIC AND NOTHING ELSE. This appended ", decided by <body>", which is the answer
        # to "Who decides it?" two questions up, and it arrived as a trailing comma clause on
        # a label that already contains its own serial comma. Repeating another answer is not
        # worth a comma splice.
        add(f"{t}. What kind of decision is it?",
            f"It is filed under {ctx.topic_label(topic).lower()}.")

    srcs = _sources(it)
    if srcs:
        # THE COUNTS, NOT THE BIBLIOGRAPHY.
        #
        # This comma-joined up to four source TITLES into the sentence, and a source title is
        # itself a comma-separated string: "PUCT Interchange, Filings for 58482, Case Style".
        # Four of those produced a single 60 word answer carrying fifteen commas with no way to
        # see where one document ended and the next began. It also dragged the sources' own
        # punctuation into our copy, so answers were publishing "file stamp 7/30/2026" and
        # "Friday, September 4, 2026" in a house that writes neither.
        #
        # The titles are not lost. Every one is on the item page this answer links to, and on
        # /sources/, both of which lay them out as a list, which is what a list wants to be.
        n = len(srcs)
        primary = sum(1 for c in srcs if str(c.get("source_type", "")).startswith("primary"))
        # THE VERB AGREES TOO. `_plural` was pluralising the noun and leaving "back" bare, so a
        # single-source entry published "One source back it." And "them" needs something to be
        # plural about, so one source is "It is primary" rather than "One of them is primary".
        line = (f"{_spell(n).capitalize()} {_plural(n, 'source', 'sources')} "
                f"{_plural(n, 'backs', 'back')} it.")
        if primary and n == 1:
            line += " It is primary."
        elif primary:
            line += (f" {_spell(primary).capitalize()} of them "
                     f"{_plural(primary, 'is', 'are')} primary.")
        add(f"{t}. What sources back it?", line)

    if g.get("on_ercot") is not None:
        add(f"{t}. Is it on the ERCOT grid?",
            "Yes. It sits inside the ERCOT interconnection." if g["on_ercot"]
            else "No. It sits outside the ERCOT interconnection.")

    add(f"{t}. When was it last checked?",
        f"Every fact on it was last verified against its source on "
        f"{ctx.ordinal(_date(it['last_verified']))}, {it['last_verified'][:4]}."
        if _date(it.get("last_verified")) else None)

    return out


def faq_node(ctx: Ctx, it: dict, today: str) -> dict | None:
    pairs = qa_pairs(ctx, it, today)
    if not pairs:
        return None
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": ctx.url(f"item/{it['id']}/") + "#faq",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}}
                       for q, a in pairs],
    }


def article_node(ctx: Ctx, r: dict, desc: str, image: str, item_url: str | None) -> dict:
    """One published article, as the news object it is.

    WHY THIS EXISTS. The articles are the only pages here that are reporting rather than
    record, and they were the only pages carrying no schema of their own beyond the
    site-wide publisher. So the three pages most likely to be surfaced for a topical
    question, and most likely to be quoted by an answer engine, were the three telling a
    crawler the least about themselves. `Report` covers the decisions and `FAQPage` covers
    the questions. Nothing covered the writing.

    `dateModified` EQUALS `datePublished` AND THAT IS NOT AN OVERSIGHT. A shipped article is
    not revised here. Claiming a later modification date to look fresh is the same move as
    stamping every page with today's build date, and it fails the same way.
    """
    url = ctx.url(f"articles/{r['date']}/")
    node = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "@id": url + "#article",
        "headline": r["title"],
        "description": desc,
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "inLanguage": "en-US",
        "isAccessibleForFree": True,
        "license": LICENSE,
        "datePublished": r["date"],
        "dateModified": r["date"],
        "author": {"@id": ctx.url("#org")},
        "publisher": {"@id": ctx.url("#org")},
        "image": [image],
        "articleSection": "Texas artificial intelligence",
        "keywords": ["Texas", "artificial intelligence", "data centers", "ERCOT"],
    }
    # THE ARTICLE POINTS AT THE DECISION IT IS ABOUT. Without it the writing and the record
    # are two unconnected islands to a crawler, and the whole argument for this site is that
    # the writing rests on the record.
    if item_url:
        node["about"] = {"@id": item_url + "#report"}
        node["citation"] = {"@id": item_url + "#report"}
    return node


def breadcrumbs(ctx: Ctx, trail: list) -> dict:
    """`trail` is [(name, path)], site root first, current page last."""
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n,
                             "item": ctx.url(p)} for i, (n, p) in enumerate(trail)],
    }


def collection_node(ctx: Ctx, *, name: str, path: str, description: str, count: int,
                    elements: list | None = None) -> dict:
    """A hub page, and what is actually in it.

    `elements` IS [(name, path)] AND IT IS WHAT MAKES THIS NODE WORTH EMITTING. An
    `ItemList` carrying only `numberOfItems` states that a collection has a size and
    refuses to say what is in it, which tells a crawler nothing it could not have counted
    itself. The list is how a hub page is read AS a hub rather than as one more page that
    happens to have links on it, and it is the difference between a page family being
    understood as a family and being crawled as 73 unrelated strangers.

    It stays OPTIONAL because two callers legitimately have no list to give. The questions
    pages are generated per kind and their entries are the questions themselves, which are
    already emitted as a `FAQPage`, and duplicating them here would state the same thing
    twice in one head.
    """
    lst = {"@type": "ItemList", "numberOfItems": count}
    if elements:
        lst["itemListElement"] = [
            {"@type": "ListItem", "position": i + 1, "name": n, "url": ctx.url(pth)}
            for i, (n, pth) in enumerate(elements)]
    return {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": name,
        "description": description,
        "url": ctx.url(path),
        "isPartOf": {"@id": ctx.url("#org")},
        "mainEntity": lst,
    }


def item_nodes(ctx: Ctx, it: dict, today: str) -> list:
    """Everything an item page emits, in a stable order so the build stays byte identical."""
    out = [report_node(ctx, it, today)]
    f = faq_node(ctx, it, today)
    if f:
        out.append(f)
    out.append(breadcrumbs(ctx, [(ctx.site_name, ""), ("The record", "record/"),
                                 (it["title"], f"item/{it['id']}/")]))
    return out


# ------------------------------------------------------------------ self-test
def self_test() -> int:
    failures = 0

    def ok(label, cond, extra=""):
        nonlocal failures
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + extra}")
        if not cond:
            failures += 1

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import json
    import site_build as sb

    ctx = Ctx(site_url=sb.SITE_URL, site_name=sb.SITE_NAME, topic_label=sb.topic_label,
              room_label=sb.room_label, ordinal=sb.ordinal)
    # The ledger is committed UTF-8. Relying on the host code page made this self-test fail on
    # Windows before it could judge any structured data.
    items = json.loads((REPO_ROOT / "ledger" / "docket.json").read_text(encoding="utf-8"))["items"]
    today = "2026-08-15"

    ok("the record loads", len(items) > 10, str(len(items)))

    # ---- the graph joins up
    org = org_node(ctx)
    ds = dataset_node(ctx, items, today)
    ok("the organization has a stable id", org["@id"].endswith("/#org"))
    # Not by `@id`. Google's Dataset reader rejects the news subtype the org node carries, so
    # the dataset names the same site as a plain Organization (Search Console, December 8th).
    ok("the dataset names the publisher as a plain Organization on the same site",
       all(ds[f] == {"@type": "Organization", "name": org["name"], "url": org["url"]}
           for f in ("creator", "publisher")), str((ds.get("creator"), org.get("url"))))
    # THE DATASET ADVERTISES NO DOWNLOAD, because there is not one. It carried a DataDownload
    # pointing at `docket.json` until the record stopped being published as a file, and a
    # structured-data node promising a download that 404s is worse than one that promises
    # nothing: a crawler acts on it, fails, and learns the site is unreliable.
    ok("the dataset carries a licence and advertises no download",
       ds["license"] == LICENSE and "distribution" not in ds)
    ok("...and a temporal span computed from the record", "/" in ds.get("temporalCoverage", ""))

    r = report_node(ctx, items[2], today)
    ok("a report is part of the dataset", r["isPartOf"]["@id"] == ds["@id"])
    ok("...and authored by the organization", r["author"]["@id"] == org["@id"])
    ok("...and carries its citations", len(r.get("citation", [])) >= 1, str(r.get("citation")))
    ok("...deduplicated by url",
       len({c["url"] for c in r.get("citation", [])}) == len(r.get("citation", [])))
    ok("...and names the deciding body as a government organization",
       r["mentions"][0]["@type"] == "GovernmentOrganization", str(r.get("mentions")))
    ok("...and its counties as places",
       isinstance(r["spatialCoverage"], list) and len(r["spatialCoverage"]) > 5,
       str(type(r["spatialCoverage"])))

    # ---- NO NewsArticle anywhere. The type is the claim, and these are a record.
    every = [n for it in items for n in item_nodes(ctx, it, today)]
    ok("nothing is marked as a news article",
       not any(n.get("@type") == "NewsArticle" for n in every))

    # ---- the questions
    pairs = qa_pairs(ctx, items[2], today)
    ok("an item yields a useful question set", len(pairs) >= 7, str(len(pairs)))
    ok("...with no duplicate questions", len({q for q, _ in pairs}) == len(pairs))
    ok("...and no empty answer", all(a and a.strip() for _, a in pairs))
    ok("every item yields at least four questions",
       min(len(qa_pairs(ctx, it, today)) for it in items) >= 4,
       str(min((len(qa_pairs(ctx, it, today)), it["id"]) for it in items)))

    # THE HOUSE RULES, on every generated sentence. This is the surface no other gate reads.
    #
    # Linted with the source TITLES stripped first, on `house_style_check`'s own reasoning: a
    # quotation is never rewritten to fit house style, and a document's title is the document's
    # own words. Four real answers carry a semicolon or a dash for that reason and every one of
    # them is a federal notice or an organisation naming itself.
    titles = source_titles(items)
    raw = [a for it in items for _, a in qa_pairs(ctx, it, today)]
    answers = [strip_quoted(a, titles) for a in raw]
    quests = [q for it in items for q, _ in qa_pairs(ctx, it, today)]
    ok(f"no em or en dash in {len(answers)} generated answers",
       not any("—" in a or "–" in a for a in answers),
       next((a for a in answers if "—" in a or "–" in a), ""))
    ok("no semicolon in a generated answer", not any(";" in a for a in answers),
       next((a for a in answers if ";" in a), ""))
    # THE EXEMPTION IS NARROW AND IS PROVED SO. It may only ever remove a span that really is
    # in the record, never a sentence this file wrote.
    ok("the quoted exemption is derived from the record and not declared",
       len(titles) > 20 and all(any(t == c.get("source_title")
                                    for it in items for c in (it.get("claims") or []))
                                for t in list(titles)[:5]), str(len(titles)))
    ok("...and it does not exempt our own prose",
       ";" in strip_quoted("our own sentence; written here", titles))
    ok("no first person in a generated answer",
       not any(w in f" {a.lower()} " for a in answers
               for w in (" i ", " we ", " our ", " us ", " my ")),
       next((a for a in answers if " we " in f" {a.lower()} "), ""))
    ok("never \"cannot\"", not any("cannot" in a.lower() for a in answers))
    ok("no answer opens with And or But",
       not any(a.lstrip().startswith(("And ", "But ")) for a in answers))
    # A QUESTION IS COPY TOO, and it is the half a reader sees in a search result.
    ok("every question ends in a question mark", all(q.rstrip().endswith("?") for q in quests))

    # ---- determinism, which site_fresh_check requires
    ok("two runs produce identical nodes",
       json.dumps(item_nodes(ctx, items[3], today), sort_keys=True)
       == json.dumps(item_nodes(ctx, items[3], today), sort_keys=True))
    ok("...and every node is JSON serialisable", bool(json.dumps(every)))

    # ---- the breadcrumb
    b = breadcrumbs(ctx, [("A", ""), ("B", "record/"), ("C", "item/x/")])
    ok("the breadcrumb is positioned from one",
       [e["position"] for e in b["itemListElement"]] == [1, 2, 3])
    ok("...and its last entry is the page itself",
       b["itemListElement"][-1]["item"].endswith("/item/x/"))

    # ---- the drop rule: a bare item must not produce invented answers
    bare = {"id": "x", "title": "A bare item", "summary": "A summary.", "topic": "state-policy",
            "status": "pending", "decider": {}, "geography": {}, "key_dates": [],
            "public_access": {}, "claims": [], "last_verified": "2026-08-01"}
    bp = qa_pairs(ctx, bare, today)
    ok("an item with no sources is not asked about its sources",
       not any("sources back" in q for q, _ in bp))
    ok("...and no geography answer is invented",
       not any("Where in Texas" in q for q, _ in bp), str([q for q, _ in bp]))
    ok("...but what the record does hold is still answered", len(bp) >= 3, str(len(bp)))

    # A SHUT COMMENT WINDOW IS NOT AN OPEN ONE, and until 2026-09-09 nothing here could tell.
    #
    # `/questions/` published SIX decisions under "The decisions taking written comment right
    # now" while three of the six had closed, one of them the day before the build, and each of
    # those three was told in its own answer that a comment window was open. Every check in this
    # file passed on that page, because all of them read the STORED room and none of them read
    # the clock.
    #
    # Both directions are asserted, because a gate that only proves the shut case would pass a
    # build that had stopped saying anything is ever open.
    def _window(closes):
        return {"id": "x", "title": "A dated window", "summary": "A summary.",
                "topic": "state-policy", "status": "open", "decider": {}, "geography": {},
                "key_dates": [{"date": closes, "kind": "comment_closes", "note": ""}],
                "public_access": {"room": "open_comment", "closes": closes, "how": ""},
                "claims": [], "last_verified": today}

    shut = [q for q, _ in qa_pairs(ctx, _window("2026-08-01"), today)]
    live = [q for q, _ in qa_pairs(ctx, _window("2026-12-01"), today)]
    ok("a window that closed is not asked whether the public can comment on it",
       not any("comment on it" in q for q in shut), str(shut))
    ok("...and is still answered, on the question it can honestly answer",
       any("take part" in q for q in shut), str(shut))
    ok("...while a window still open IS asked whether the public can comment on it",
       any("comment on it" in q for q in live), str(live))

    # SUBJECT AND VERB AGREE, over every answer the real ledger produces.
    #
    # `_plural` was pluralising the noun and leaving the verb alone, so a single-source entry
    # published "One source back it." A count of one is rare in a record of 58 decisions, which
    # is exactly why nothing caught it by eye: most items have three or four sources and read
    # correctly, and the broken form only appears on the handful that have one.
    #
    # So this checks the CLASS, not the instance. Any spelled singular followed by a bare
    # plural verb, over everything `qa_pairs` can emit for the whole ledger. A new frame that
    # writes "One county cover it" fails here without anyone remembering this happened.
    import re as _re
    singular_verb = _re.compile(
        r"\b(?:One|A|An)\s+[a-z]+\s+(?:back|cover|apply|start|are|were|have|do|include)\b")
    produced = [a for it in items for _q, a in qa_pairs(ctx, it, today)]
    bad_agreement = sorted({a for a in produced if singular_verb.search(a)})
    ok(f"a singular subject takes a singular verb, over {len(produced)} live answers",
       not bad_agreement, "\n         ".join(bad_agreement[:5]))
    ok("...and that read real answers rather than an empty list",
       len(produced) >= 100, f"only {len(produced)} answer(s) produced")

    # A HUB'S LIST SAYS WHAT IS IN IT, which is the whole reason the node is worth emitting.
    bare = collection_node(ctx, name="Beats", path="topic/", description="d", count=2)
    full = collection_node(ctx, name="Beats", path="topic/", description="d", count=2,
                           elements=[("Data centers", "topic/data-centers/"),
                                     ("State policy", "topic/state-policy/")])
    ok("a collection with no elements still states its size",
       bare["mainEntity"]["numberOfItems"] == 2
       and "itemListElement" not in bare["mainEntity"])
    ok("...and one with elements names every child and links it",
       [x["name"] for x in full["mainEntity"]["itemListElement"]]
       == ["Data centers", "State policy"]
       and full["mainEntity"]["itemListElement"][1]["url"].endswith("/topic/state-policy/"))
    ok("...positions are one based and in order, which is what a ListItem means",
       [x["position"] for x in full["mainEntity"]["itemListElement"]] == [1, 2])

    print("\nschema self-test: " + ("all passed" if not failures else f"{failures} FAILED"))
    return 0 if not failures else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    ap.print_help()
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:                                            # noqa: BLE001
        print(f"schema: broke: {exc}", file=sys.stderr)
        sys.exit(2)
