"""Texas state agency AI purchases and contracts, read daily from DIR's own registers."""
from __future__ import annotations

import agency_ai as ag

from site_context import SCHEMA_CTX, SITE_NAME, e, page, schema

__all__ = ["agency_ai_index", "agency_ai_item", "agency_story_page"]


def _declare(rows) -> str:
    """The record's proper names, declared to the house style gate the way the rest of the site
    does it. A vendor named "Example US LLP" is a company, never a first person "us", and the
    comma in "enChoice, Inc." is the registry's spelling, never a sentence this desk wrote."""
    names = set()
    for r in rows:
        for v in [r.get("agency"), r.get("vendor"), *(r.get("brands") or [])]:
            if v:
                names.update({str(v).strip(), ag.name(v)})
    return "".join(f'<span hidden data-proper-name="{e(n)}"></span>' for n in sorted(names) if n)


def _dated(sentence: str, r: dict) -> str:
    """One summary sentence, escaped, with each of the row's own dates marked as a `<time>`."""
    html = e(sentence)
    for key in ("date", "last_order", "start", "end"):
        iso = r.get(key)
        txt = e(ag.ordinal(iso)) if iso else ""
        if txt and txt in html and f">{txt}</time>" not in html:
            html = html.replace(txt, f'<time datetime="{e(iso)}">{txt}</time>', 1)
    return html

NOT = ("This register is built from what vendors on DIR cooperative contracts report each "
       "month. Agencies also buy outside those contracts. A sale appears here only when its own "
       "record names AI, so the list is a floor and never a full count. A sales figure is what "
       "vendors reported to DIR. That can differ from what an agency finally paid.")


def _row(r: dict, depth: str) -> str:
    amt = (f'<span class="cbm"><strong class="num">{e(ag.money(r["amount"]))}</strong></span>'
           if r.get("amount") is not None else '<span class="cbm"></span>')
    what = ag.listing([ag.name(b) for b in (r.get("brands") or [])][:3]) or \
        ag.name(r.get("vendor") or r["title"])
    when = ag.ordinal(r.get("date")) or ag.ordinal(r.get("start"))
    return (f'<div class="cbrow"><span class="cbd"><a href="{depth}{e(r["id"])}/">'
            f'{e(ag.name(r["agency"]))}</a></span>{amt}'
            f'<span class="cbs">{e(what)}</span>'
            f'<span class="cbc">{e(when)}</span></div>')


def _story_list(stories: list[dict], depth: str) -> str:
    """Stories this desk wrote from the register, newest first, one line each."""
    items = "".join(
        f'<li><a href="{depth}stories/{e(s["slug"])}/">{e(s["headline"])}</a> '
        f'<time datetime="{e(s["date"])}">{e(ag.ordinal(s["date"]))}</time></li>'
        for s in sorted(stories, key=lambda s: (s["date"], s["slug"]), reverse=True))
    return f'<ul class="agstories">{items}</ul>' if items else ""


def agency_ai_index(data: dict, today: str, stories: list[dict] | None = None) -> str:
    rows = ag.published(data)
    buys = [r for r in rows if r["kind"] == "purchase"]
    cons = [r for r in rows if r["kind"] == "contract"]
    t = ag.totals(buys)
    read = ag.ordinal(data.get("checked_at"))
    agencies = "".join(
        f'<div class="cbrow"><span class="cbd">{e(ag.name(a["agency"]))}</span>'
        f'<span class="cbm"><strong class="num">{e(ag.money(a["amount"]))}</strong></span>'
        f'<span class="cbs">{e(ag.n0(a["rows"]))} '
        f'{"purchase order" if a["rows"] == 1 else "purchase orders"}</span>'
        f'<span class="cbc"></span></div>' for a in ag.by_agency(buys))
    body = (
        '<article class="prose agencyai">'
        '<p class="crumb"><a href="../">Texas AI Docket</a> <span aria-hidden="true">/</span> '
        'What Texas agencies buy in AI.</p>'
        '<h1>What Texas agencies buy in AI</h1>'
        + _declare(rows) +
        '<p>Every morning this page reads the sales reports vendors file with the Texas '
        'Department of Information Resources, published on the Texas Open Data Portal. It keeps '
        'each purchase a state agency made when the record names AI. That can be the words '
        'artificial intelligence or a known AI product. It can also be DIR\'s own contract '
        'solicitation for AI. Each purchase links to a page that quotes the record and links '
        'back to it.</p>'
        + (f'<p class="qnote">Last read <time datetime="{e(data["checked_at"])}">'
           f'{e(read)}</time>. Dollar figures are rounded to the nearest whole dollar.</p>'
           if data.get("checked_at") else
           '<p class="qnote">The first reading runs on the next scheduled morning.</p>'))
    if stories:
        body += '<h2>Stories from this register</h2>' + _story_list(stories, "")
    if buys:
        body += (
            f'<p><strong class="num">{e(ag.n0(t["rows"]))}</strong> purchase orders from '
            f'<strong class="num">{e(ag.n0(t["agencies"]))}</strong> state agencies, with '
            f'<strong class="num">{e(ag.money(t["amount"]))}</strong> in reported sales.</p>'
            '<h2>By agency</h2>'
            f'<div class="cbtable cbagency" data-prose="data">{agencies}</div>'
            '<h2>Every purchase, newest first</h2>'
            '<div class="cbtable" data-prose="data">'
            + "".join(_row(r, "") for r in buys) + '</div>')
    else:
        body += '<p>No purchase has been read yet.</p>'
    if cons:
        body += ('<h2>The AI contracts agencies buy through</h2>'
                 '<p>DIR awarded these under its solicitation for artificial intelligence '
                 'products and services.</p>'
                 '<div class="cbtable" data-prose="data">'
                 + "".join(_row(r, "") for r in cons) + '</div>')
    body += f'<h2>What this register is not</h2><p>{e(NOT)}</p></article>'
    return page(
        # THE TITLE SAYS WHAT A SEARCHER TYPES. The heading asks the reader's question, and
        # the title carries the words someone looking for this register would use.
        title=f"Texas state agency AI purchases and contracts · {SITE_NAME}",
        desc="Texas state agency AI purchases and contracts, read every morning from the "
             "sales reports vendors file with the Department of Information Resources.",
        body=body, depth=1, active=None, today=today,
        canonical="agency-ai/", revised=False, extra_css="facility.css",
        extra_ld=[schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""),
                                                  ("What Texas agencies buy in AI", "agency-ai/")]),
                  schema.collection_node(
                      SCHEMA_CTX, name="What Texas agencies buy in AI", path="agency-ai/",
                      description="Texas state agency AI purchases and contracts.",
                      count=len(rows),
                      elements=[(f"{ag.name(r.get('agency') or r.get('vendor') or r['title'])}, "
                                 f"{r.get('ref') or r.get('contract') or r['id']}",
                                 f"agency-ai/{r['id']}/") for r in rows])])


def agency_ai_item(r: dict, data: dict, today: str, story: dict | None = None) -> str:
    src = (data.get("sources") or {}).get(r["source"]) or {}
    facts = []
    for label, key in (("Agency", "agency"), ("Vendor", "vendor"), ("Contract", "contract"),
                       ("Solicitation", "solicitation"), ("Purchase order", "ref")):
        v = r.get(key)
        if v and not (key == "ref" and r["kind"] == "contract"):
            facts.append((label, v))
    if r.get("brands"):
        facts.append(("Brand", ", ".join(r["brands"])))
    if r.get("products"):
        facts.append(("Product", ", ".join(r["products"])))
    if r.get("description"):
        facts.append(("Solicitation title", ag.quote(r["description"])))
    dl = "".join(f"<dt>{e(k)}</dt><dd><cite>{e(v)}</cite></dd>" for k, v in facts)
    head = (f'{ag.name(r["agency"])} buys '
            f'{ag.listing([ag.name(b) for b in r.get("brands") or []][:3])}'
            if r["kind"] == "purchase" and r.get("brands")
            else f'{ag.name(r.get("vendor") or r["title"])} AI contract')
    tag = (f'purchase order {r["ref"]}' if r["kind"] == "purchase" and r.get("ref")
           else f'contract {r["contract"]}' if r.get("contract") else "")
    links = (f'<a href="{e(src.get("url") or r["url"])}">{e(src.get("name") or r["source"])}</a>')
    if r.get("rows_url"):
        links += f' and <a href="{e(r["rows_url"])}">the rows behind this page</a>'
    body = (
        '<article class="prose agencyai">'
        '<p class="crumb"><a href="../">What Texas agencies buy in AI</a> '
        f'<span aria-hidden="true">/</span> {e(head)}.</p>'
        f'<h1>{e(head)}</h1>'
        + _declare([r])
        + "".join(f"<p>{_dated(s, r)}</p>" for s in ag.summary(r, data.get("sources") or {}))
        + (f'<p><a href="../stories/{e(story["slug"])}/">Read the story on this purchase</a>.</p>'
           if story else "")
        + '<h2>What the record says</h2>'
        f'<dl class="agfacts" data-prose="data">{dl}</dl>'
        f'<p class="qnote">Source {links}. First read '
        f'<time datetime="{e(r["first_seen"])}">{e(ag.ordinal(r["first_seen"]))}</time>, '
        f'last read <time datetime="{e(r.get("last_seen") or r["first_seen"])}">'
        f'{e(ag.ordinal(r.get("last_seen") or r["first_seen"]))}</time>.</p>'
        f'<h2>What this page is not</h2><p>{e(NOT)}</p></article>')
    return page(
        # AN AGENCY BUYS THE SAME BRAND ON MANY ORDERS, so the headline repeats across pages
        # and seo_check refuses duplicate titles. The order or contract number tells them apart.
        title=f"{head}, {tag} · {SITE_NAME}" if tag else f"{head} · {SITE_NAME}",
        desc=" ".join(ag.summary(r, data.get("sources") or {}))[:180].rsplit(" ", 1)[0],
        body=body, depth=2, active=None, today=today,
        canonical=f"agency-ai/{r['id']}/", revised=False, extra_css="facility.css",
        extra_ld=[schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""),
                                                  ("What Texas agencies buy in AI", "agency-ai/"),
                                                  (head, f"agency-ai/{r['id']}/")])])


def agency_story_page(story: dict, r: dict, data: dict, today: str) -> str:
    """One original story written from a new find in the register.

    The words were written by the story routine and checked by scripts/agencyai/stories.py
    against the register the morning it ran. The page says when, and links the record and the
    source rows, so a reader can check every figure in it."""
    src = (data.get("sources") or {}).get(r["source"]) or {}
    links = (f'<a href="../../{e(r["id"])}/">the record page</a>, '
             f'<a href="{e(src.get("url") or r["url"])}">{e(src.get("name") or r["source"])}</a>')
    if r.get("rows_url"):
        links += f' and <a href="{e(r["rows_url"])}">the source rows</a>'
    body = (
        '<article class="prose agencyai agstory">'
        '<p class="crumb"><a href="../../">What Texas agencies buy in AI</a> '
        f'<span aria-hidden="true">/</span> Story.</p>'
        f'<h1>{e(story["headline"])}</h1>'
        + _declare([r])
        + f'<p class="dek">{e(story["dek"])}</p>'
        + f'<p class="qnote">Published <time datetime="{e(story["date"])}">'
          f'{e(ag.ordinal(story["date"]))}</time>, from the register as read that morning.</p>'
        + "".join(f"<p>{_dated(p, r)}</p>" for p in story["paragraphs"])
        + f'<p class="qnote">Every figure here comes from {links}. A sales figure is what '
          f'vendors reported to DIR.</p>'
        f'<h2>What this story is not</h2><p>{e(NOT)}</p></article>')
    return page(
        title=f"{story['headline']} · {SITE_NAME}",
        desc=story["dek"][:180].rsplit(" ", 1)[0] if len(story["dek"]) > 180 else story["dek"],
        body=body, depth=3, active=None, today=today,
        canonical=f"agency-ai/stories/{story['slug']}/", revised=False, extra_css="facility.css",
        extra_ld=[schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""),
                                                  ("What Texas agencies buy in AI", "agency-ai/"),
                                                  (story["headline"],
                                                   f"agency-ai/stories/{story['slug']}/")])])
