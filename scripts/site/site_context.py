#!/usr/bin/env python3
"""Shared rendering primitives and build state for the site page families.

Page-family modules import this module instead of importing the orchestrator. BuildContext owns
all writes and page-scoped gates, so extracting a renderer cannot widen numeral authorization or
skip revision and CSP bookkeeping.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import argparse
import calendar
import datetime as _dt
import functools
import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "carousel"))

import ask_answers                                                # noqa: E402
import article_media
import ask_pack                                                    # noqa: E402
import ask_corpus                                                 # noqa: E402
import ask_written                                                # noqa: E402
import docket_build as dk                                          # noqa: E402
import favicon                                                     # noqa: E402
import fonts_build                                                 # noqa: E402
import indexnow                                                    # noqa: E402
import lastmod                                                     # noqa: E402
import og                                                          # noqa: E402
import schema                                                      # noqa: E402
import gridwatch_page                                              # noqa: E402
import beyond_panel                                                # noqa: E402
import news_headlines
import frontchip                                                   # noqa: E402
import sky                                                         # noqa: E402
import texas_map                                                   # noqa: E402
import waterwatch_page                                             # noqa: E402
import watch_page as watch_stage                                  # noqa: E402
import grain                                                       # noqa: E402
import mark                                                        # noqa: E402
import csp                                                        # noqa: E402
import numeral_lint                                                # noqa: E402
import docket_calendar as dcal                                     # noqa: E402
import theme                                                       # noqa: E402
import voice_input                                                 # noqa: E402
import facility_dossier
import entities
import registry_changes
import registry_graph
import tdlr_projects
import agency_ai
import run_complete

LEDGER = REPO_ROOT / "ledger" / "docket.json"

SITE_NAME = "Texas AI Docket"
# One key drives every absolute URL, so moving to a custom domain is a one line change.
# It was one, on 2026-08-15, from https://talonsturgill.github.io/TexasAIDocket. The move cost
# nothing beyond this line and the CNAME derived from it, because every link on every page is
# document relative: 77 of them and not one root relative, so dropping a path segment off the
# front of the site moved no href at all. Only the absolute URLs built from here had to change,
# which is the canonical tag, og:url, the sitemap, the feeds and the structured data.
SITE_URL = "https://texasaidocket.com"

# --------------------------------------------------------- proving the site is ours
#
# A SEARCH ENGINE WILL NOT SHOW A SITE IT HAS NEVER BEEN TOLD ABOUT. This record shipped with
# a valid sitemap, a permissive robots.txt and structured data on every page, and did not
# appear in Google at all, because none of that is a submission. Discovery is by link, the
# domain was days old, and nothing on the indexed web pointed at it. The sitemap was never
# handed to anyone.
#
# Verification is what opens that door. It is also the only way to see what the crawler
# actually thinks: which pages are indexed, which were refused and why, and what the record
# is already being found for.
#
# DNS IS THE BETTER METHOD AND NEEDS NEITHER OF THESE. A TXT record on the domain verifies
# every subdomain and both protocols at once and cannot be lost in a rebuild. These two exist
# for the case where editing DNS is not convenient, so the token is a one line change here
# rather than a hunt through a generated page. Empty means the tag is not emitted at all,
# because an empty verification tag is worse than none: it looks done.
GOOGLE_SITE_VERIFICATION = ""     # the content= value from Search Console's HTML tag method
BING_SITE_VERIFICATION = ""       # the content= value from Bing Webmaster Tools
# PINTEREST'S CLAIM TAG, set December 7th, 2026. Pinterest's API returned this code for
# texasaidocket.com with three accepted methods (the tag, a DNS TXT record, or a root file whose
# contents Pinterest supplies). The tag is the one this build can carry on its own, so it goes in
# the head of every page and `seo_check.py` fails a page that drops it.
PINTEREST_DOMAIN_VERIFY = "d15732c46492ce7e1c83a0ce71300e94"

# THE TELEGRAM CHANNEL. The join link was on no page, in no email and in no `sameAs` entry, so
# the channel had two subscribers and no way to gain a third from the site. It now rides beside
# every email signup, at the end of every article, in the footer icon row and in `sameAs`, and
# `seo_check.py` fails a page that loses it. The words are plain and carry no colon or dash.
TELEGRAM_URL = "https://t.me/texas_ai_docket"
TELEGRAM_LINE = "Get breaking Texas AI alerts on Telegram"

# WHAT A SEARCH RESULT SHOWS. Google prints about sixty characters of a title and about one
# hundred and sixty of a description, and rewrites or cuts the rest. `fit_title` and `fit_desc`
# hold the generator to those, and `seo_check.py` holds the built site to the same numbers.
TITLE_MAX = 60
DESC_MAX = 160
# THE LICENCE, AS ONE STRING. Named here because it is printed in three places and its
# version number is a numeral, so the string and the authorisation that lets it through
# the numeral gate have to come from the same constant. Written out at each call site
# they can disagree, and the failure looks like a build error rather than a typo.
LICENCE = "CC BY 4.0"

# THE MARK IS COMPUTED FROM THE STATUTE. It used to be a star path typed into this file, whose
# points were not equidistant from its center and whose inner vertices were not on a common
# circle, sitting in a block that was very nearly square when the flag's blue stripe is twice as
# tall as it is wide. Every one of those is a small wrongness, and small wrongnesses in a mark are
# what amateur means: nobody can name the fault and everybody can see it. See scripts/site/mark.py,
# which derives all of it from Government Code sec. 3100.001.
def star(cls: str = "star") -> str:
    return mark.star_svg(cls)


HOIST = mark.flag_svg()

# THE TOP BAR CARRIES PLACES A READER GOES, and `Data` is not one of them. It is where a
# machine goes, and putting it in the masthead cost a slot in the row that has to survive a
# phone, while the readers it was aimed at were never going to look there.
# `Docket` rather than `The record`, because it is the word the thing is called. The URL stays
# `record/`, since a published address is a promise to anything already linking it and a label
# is not.
#
# `Ask` is gone from the bar because the box is on the front page now. A search field a reader
# has to navigate to is a search field a reader does not use.
# DATA CENTERS SITS SECOND, immediately right of the docket, because it is the thing most
# readers arrive for and the docket is the thing that gives it authority. About folded into
# Services on the owner's call the same day, which is what keeps this at eight: a ninth tab
# wraps the masthead to two rows and `responsive` measures that.
NAV = [("", "Home"), ("record/", "Docket"), ("datacenters/", "Data centers"),
       ("articles/", "Articles"), ("videos/", "Videos"), ("grid/", "Grid"),
       ("water/", "Water"), ("services/", "Services")]

# The footer's way out. Wider than the masthead nav, because the bottom of a page is where
# somebody who did not find what they came for goes looking, and the machine-readable surfaces
# belong there rather than in the top bar.
#
# THE DATA ENTRY IS GONE, and the record is no longer published as a file. The docket is the
# expensive thing this project makes, and handing it over as one parseable download was giving
# away the whole of it to anyone who wanted to reproduce the site. The record is still read on
# `/record/`, item by item, which is where a reader was always going to read it.
# The scan is the free front door under the services ladder, so it belongs in the way out
# rather than in the top bar. Eight items is already a full masthead and a ninth would
# cost the seven that were there first.
# BEATS AND PLACES SIT IN THE FOOTER, not the masthead. Eight items is already a full top bar
# on a phone and these are the two ways INTO the record rather than two more sections beside
# it, so the way out at the bottom of the page is where somebody who did not find what they
# came for actually looks. It also means no hub is itself an orphan, which is the fault they
# were built to fix.
# SOURCES JOINS THEM, and the masthead is still eight. The archive became a family of 51
# publisher pages on 2026-08-18 and had no link from any page on the site, which made the whole
# family reachable only from the sitemap and from `llms.txt`. It is the same kind of thing as
# Beats and Places, a way INTO the record rather than a section beside it, and the argument
# above for keeping those out of the top bar applies to this one word for word. A link in the
# footer is a link on all 221 pages, which is what the family needed and all it needed.
# `questions/` was built as one of these generated views and left out of this list, so it shipped
# with nothing on the site linking to it. It was in the sitemap and reachable by URL, which is
# exactly enough to look fine and to be unread. `link_check.py` is what found it.
FOOTNAV = NAV[1:] + [("about/", "About"), ("topic/", "Beats"), ("place/", "Places"), ("sources/", "Sources"),
                     ("agency-ai/", "Agency AI"), ("questions/", "Questions"), ("scan/", "Scan"), ("subscribe/", "Email list"), ("standards/", "Standards"),
                     ("corrections/", "Corrections"), ("privacy/", "Privacy")]


def _bills_published() -> bool:
    """True when the bill tracker has a reading to build from. The footer links it only then,
    because a link to a page the build did not write is a broken link on every page."""
    try:
        doc = json.loads((REPO_ROOT / "ledger" / "bills" / "tx.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return bool(doc.get("bills"))


if _bills_published():
    FOOTNAV.insert(len(NAV) - 1, ("bills/", "AI bills"))

# THE EMAIL LIST. Reels and posts reach thousands of people a month and almost none of them
# follow, so the one durable way back to a reader is their inbox. The form is a plain POST to
# Buttondown's embed endpoint in a new tab, the embed route Buttondown documents, so it needs no script,
# no key and nothing on this site that could break. Buttondown sends the confirm email itself.
NEWSLETTER_ACTION = "https://buttondown.com/api/emails/embed-subscribe/TexasAIDocket"


def telegram_link(cls: str = "telegram-link") -> str:
    """The channel's join link in plain words. One string, so every placement says the same."""
    return (f'<a class="{cls}" href="{TELEGRAM_URL}" target="_blank" rel="noopener">'
            f'{e(TELEGRAM_LINE)}</a>')


def subscribe_form(slot: str = "foot") -> str:
    """One email field and one button. `slot` keeps ids unique when a page holds two forms.

    THE TELEGRAM LINE SITS INSIDE EVERY SIGNUP FORM. A reader who reached the email box has
    already said they want to hear from the record, and the channel is the faster way to hear,
    so the offer goes exactly there and nowhere it would read as a follow-us line."""
    return (f'<form class="signup" action="{NEWSLETTER_ACTION}" method="post" target="_blank">\n'
            f'  <label class="signup-head" for="signup-{slot}">Get Texas AI Docket by email</label>\n'
            f'  <div class="signup-row"><input type="email" name="email" id="signup-{slot}" required '
            f'placeholder="Your email" autocomplete="email" inputmode="email" spellcheck="false">'
            f'<button class="cta solid" type="submit">Subscribe</button></div>\n'
            f'  <p class="signup-note">New Texas AI stories from the public record. Confirm from the '
            f'email that arrives, and unsubscribe any time.</p>\n'
            f'  <p class="signup-note signup-telegram">{telegram_link()}</p>\n'
            f'</form>')


# WHERE THIS RECORD IS, ELSEWHERE ON THE WEB.
#
# Two jobs from one list, and the second is the one that is easy to forget. The visible job is
# the icon row at the bottom of every page. The invisible one is `sameAs` on the Organization
# node, which is how a search engine and an answer engine learn that this site, that LinkedIn
# page and that Facebook page are ONE entity rather than three unrelated things with similar
# names. Without it the record's authority is split across three strangers.
#
# So the list is the single source and `SAME_AS` is derived from it. Adding a profile in one
# place makes it appear in the footer and in the structured data at once, and there is no way
# to add one to the row and forget the claim.
#
# THE URLS ARE CANONICAL PAGE URLS, NOT SHARE LINKS. The Facebook profile arrived as
# facebook.com/share/1EgcaoaUmG/, which works for a person clicking it and is the wrong thing
# to put in `sameAs`: a share token identifies a share, it can be rotated, and it resolves
# through a login wall. Facebook's own redirect from that token names the page, and the page is
# what goes here.
#
# The glyphs are each brand's own mark on a 24 by 24 grid, drawn as a path rather than fetched,
# because an icon font or a CDN sprite is a third party request on every page of a site that
# makes none.
SOCIALS = [
    ("LinkedIn", "https://www.linkedin.com/company/texasaidocket/",
     "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 "
     "1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 "
     "3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 "
     "0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 "
     "2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 "
     ".774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 "
     "22.271V1.729C24 .774 23.2 0 22.225 0z"),
    ("Facebook", "https://www.facebook.com/Texasaidocket",
     "M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 "
     "11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 "
     "2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 "
     "3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"),
    ("Instagram", "https://www.instagram.com/texasaidocket",
     "M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 "
     "1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 12s.015 3.667"
     ".072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 2.126.667.666 1.336 "
     "1.079 2.126 1.384.766.296 1.636.499 2.913.558C8.333 23.988 8.74 24 12 24s3.667-.015 "
     "4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 1.459-.718 2.126-1.384.666-.667 "
     "1.079-1.335 1.384-2.126.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.015"
     "-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913-.306-.789-.718-1.459-1.384-2.126C21"
     ".319 1.347 20.651.935 19.86.63c-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 "
     "0zm0 2.16c3.203 0 3.585.016 4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382"
     ".896.419.42.679.819.896 1.381.164.422.36 1.057.413 2.227.057 1.266.07 1.646.07 4.85s"
     "-.015 3.585-.074 4.85c-.061 1.17-.256 1.805-.421 2.227-.224.562-.479.96-.899 1.382-.419"
     ".419-.824.679-1.38.896-.42.164-1.065.36-2.235.413-1.274.057-1.649.07-4.859.07-3.211 "
     "0-3.586-.015-4.859-.074-1.171-.061-1.816-.256-2.236-.421-.569-.224-.96-.479-1.379-.899"
     "-.421-.419-.69-.824-.9-1.38-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061"
     "-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9-1.381"
     ".419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65-.06 4.859"
     "-.06l.045.03zm0 3.678c-3.405 0-6.162 2.76-6.162 6.162 0 3.405 2.76 6.162 6.162 6.162 "
     "3.405 0 6.162-2.76 6.162-6.162 0-3.405-2.76-6.162-6.162-6.162zM12 16c-2.21 0-4-1.79-4-4"
     "s1.79-4 4-4 4 1.79 4 4-1.79 4-4 4zm7.846-10.405c0 .795-.646 1.44-1.44 1.44-.795 0-1.44"
     "-.646-1.44-1.44 0-.794.646-1.439 1.44-1.439.793-.001 1.44.645 1.44 1.439z"),
    ("YouTube", "https://www.youtube.com/@TexasAIDocket",
     "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 "
     "0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 "
     "0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 "
     "2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 "
     "3.568z"),
    # X, AT THE ADDRESS THE PROFILE ACTUALLY LIVES AT. twitter.com/TexasAIDocket still resolves,
    # by a redirect the company runs and could stop running, and `sameAs` is a claim that should
    # survive that. The mark is the current one for the same reason: a bird would be a drawing of
    # a company that no longer exists next to a link to one that does.
    ("X", "https://x.com/TexasAIDocket",
     "M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 "
     "1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"),
    # ARRIVED AS A SHARE LINK TOO, tiktok.com/@texas.ai.docket?_r=1&_t=ZT-994j3vYObvh. The
    # query is a share session, not the profile, and it is the same mistake the Facebook URL
    # above was corrected for: it identifies who passed the link on rather than whose page it
    # is, and `sameAs` is a claim about the page.
    ("TikTok", "https://www.tiktok.com/@texas.ai.docket",
     "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 "
     "4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 "
     "8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03"
     "-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 "
     "3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 "
     "1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 "
     "2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"),
    # THE TELEGRAM CHANNEL, December 7th, 2026. In the row and therefore in `sameAs`, so the
    # channel is tied to the publication the same way every other profile is.
    ("Telegram", TELEGRAM_URL,
     "M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 "
     "0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306"
     ".02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9"
     "-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 "
     "3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 "
     "3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297"
     "-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025"
     "-1.627 4.476-1.635z"),
]
SAME_AS = [url for _name, url, _path in SOCIALS]
# PROFILES WITH NO ICON IN THE ROW YET. Each is the brand's own account, opened December 2nd,
# 2026. `sameAs` is the entity claim Google reads to tie the brand's profiles to the site, so a
# profile belongs here the day it exists, whether or not the footer has a drawing for it yet.
SAME_AS += ["https://bsky.app/profile/texasaidocket.bsky.social",
            "https://www.pinterest.com/texasaidocket/",
            # The brand's Telegram channel, @texas_ai_docket. A row icon may follow, and the
            # list is deduplicated in `schema.Ctx`, so adding one then cannot double the claim.
            "https://t.me/texas_ai_docket"]

# A PAGE THAT EXISTS FOR READERS AND NOT FOR SEARCH. A county with nothing on the record is a
# page with a map and the sentence that nothing was found, and three hundred of them tell a
# crawler the site is mostly empty. `follow` keeps the links on it counted. The sitemap leaves
# such a page out, and `seo_check.py` holds the two to the same rule.
ROBOTS_NOINDEX = '\n<meta name="robots" content="noindex,follow">'


# THE CONTACT CONTROL IS NOT A PROFILE, AND IS DELIBERATELY NOT IN `SOCIALS`.
#
# It sits in the same row and wears the same 44px target, so it belongs with them visually.
# It does NOT belong in `sameAs`, which is a claim that a given URL is this organisation
# somewhere else on the web. A page on this site is not somewhere else, and putting it there
# would be a false statement in the structured data to save one list.
#
# THE HREF IS A REAL DESTINATION, not a dead anchor waiting for script. Without JavaScript the
# link goes to the form on the services page, which reaches the same mailbox by the same route.
# With script it opens the dialog instead. A control that does nothing without JavaScript is a
# promise a reader tests once.
CONTACT = ("Send a message", "services/#start",
           "M1.5 5.25A2.25 2.25 0 0 1 3.75 3h16.5a2.25 2.25 0 0 1 2.25 2.25v.38l-10.5 "
           "6.3-10.5-6.3v-.38Zm0 2.87V18.75A2.25 2.25 0 0 0 3.75 21h16.5a2.25 2.25 0 0 0 "
           "2.25-2.25V8.12l-9.92 5.95a1.5 1.5 0 0 1-1.66 0L1.5 8.12Z")

# The shared contact dialog and the services family post through the same opaque mailbox alias.
FORM_ACTION = "https://formsubmit.co/228f72bce4f9b0e50b49d8d501374771"


def socials(depth: int = 0) -> str:
    """The icon row: one link per profile, then the way to send a message.

    `aria-label` NAMES THE DESTINATION, because the link's only visible content is a drawing.
    Without it a screen reader announces "link" and nothing else, which is the whole row gone.
    The mark itself is `aria-hidden`, so the name is announced once rather than twice.

    `rel="noopener"` on every profile. Those open in a new tab, and a new tab opened from a
    link gets a handle back to this page unless that is refused. The contact control opens
    nothing and stays in this tab, so it carries neither.
    """
    name, href, path = CONTACT
    icon = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<path d="{path}"/></svg>')
    return "".join(
        f'<li><a href="{url}" target="_blank" rel="noopener"'
        f' aria-label="{e(SITE_NAME)} on {e(sname)}">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        f'<path d="{spath}"/></svg></a></li>'
        for sname, url, spath in SOCIALS) + (
        f'<li><a href="{rel(depth)}{href}" id="contactopen"'
        f' aria-label="{e(name)} to {e(SITE_NAME)}">{icon}</a></li>')

def contact_dialog() -> str:
    """A message to this desk, without the address being on the page.

    THE READER NEVER SEES WHERE IT GOES, and that is the point rather than a side effect. The
    action is FormSubmit's opaque alias for the mailbox, the same one the services form and the
    search feedback already post to, so the raw address appears nowhere in the served bytes and
    a scraper reading this page finds a hash. It also means no backend: there is no server to
    keep running and no secret to rotate.

    IT WEARS `askfb`, WHICH IS THE FEEDBACK DIALOG'S OWN DRESS. Not a shortcut. It is the same
    object at a different door, a small form in a dialog posting to the same endpoint, and
    giving it a second set of classes would be a second set of rules to keep in step with the
    first. The stylesheet has 513 bytes of gzip left inside the initial congestion window, so a
    duplicate would also have cost the whole site a second round trip to first paint.

    A NATIVE <dialog>. It gets focus trapping, escape to close, an inert background and the
    browser's top layer for free, and each of those is otherwise a few hundred lines of the
    kind of code that is wrong on one phone and nobody's phone is the one it was tested on.
    """
    return (
        '<dialog class="askfb" id="contactbox" aria-labelledby="contacth">\n'
        f'  <form id="contactform" method="POST" action="{FORM_ACTION}">\n'
        '    <h2 id="contacth">Send a message</h2>\n'
        '    <p class="askfbnote">It reaches the desk that publishes this record. An address '
        'below is only needed if a reply is wanted, and it is used for that and nothing '
        'else.</p>\n'
        f'    <p class="askfbnote"><a href="{SITE_URL}/privacy/">How messages are handled</a></p>\n'
        '    <label class="askfbl" for="contactmsg">Your message</label>\n'
        '    <textarea id="contactmsg" name="message" rows="5" required></textarea>\n'
        '    <label class="askfbl" for="contactmail">Email, only if a reply is wanted</label>\n'
        '    <input id="contactmail" name="email" type="email" autocomplete="email" '
        'inputmode="email" spellcheck="false" placeholder="Optional">\n'
        '    <input type="hidden" name="_subject" value="Texas AI Docket, a message from '
        'the site">\n'
        '    <input type="hidden" name="_captcha" value="false">\n'
        '    <input type="hidden" name="_template" value="table">\n'
        # THE HONEYPOT THE OTHER TWO FORMS ALREADY CARRY. A bot fills every field it finds;
        # a reader cannot see this one, so anything in it came from something that is not one.
        '    <input type="text" name="_honey" style="display:none" tabindex="-1" '
        'autocomplete="off">\n'
        '    <p class="askfbmsg" id="contactstatus" role="status" aria-live="polite"></p>\n'
        '    <div class="askfbrow">\n'
        '      <button type="submit" class="askfbsend" id="contactsend">Send</button>\n'
        '      <button type="button" class="asklink" id="contactclose">Close</button>\n'
        '    </div>\n'
        '  </form>\n'
        '</dialog>')



# The one script the shell carries, and the four things it does. All four are progressive:
# with script off the page keeps its atmosphere, its content and its layout, and loses only the
# arrival animations and the glass on the bar.
SHELL_JS = """<script>
document.documentElement.classList.add('js');
addEventListener('scroll',function(){
  document.querySelector('.masthead').classList.toggle('scrolled',scrollY>8);
},{passive:true});
// A CLIPPED LABEL IS USUALLY THE PHONE NAV'S SCROLL CUE, but an edge can land exactly in the
// gap between two labels. In that narrow band the remaining sections are reachable and still
// look absent. The cue follows actual scroll state, so it never points past the final section
// and never appears merely because the small-screen layout rule is active.
(function(){
  var nav=document.querySelector('nav.main'), cue=document.querySelector('.navcue');
  if(!nav||!cue) return;
  function edge(){
    cue.hidden=!(nav.scrollLeft+nav.clientWidth<nav.scrollWidth-1);
  }
  cue.addEventListener('click',function(){
    nav.scrollBy({left:nav.clientWidth,
      behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
  });
  nav.addEventListener('scroll',edge,{passive:true});
  addEventListener('resize',edge,{passive:true});
  edge();
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(edge);
})();
// THE SKY'S PAUSE CONTROL (WCAG 2.2.2). One class on the root stops every sky layer, and the
// choice is remembered, so a reader who stopped it once is not asked again on the next page.
(function(){
  var b=document.querySelector('.skyhold'), root=document.documentElement, KEY='tad-still-sky';
  if(!b) return;
  b.hidden=false;
  // Pausing holds each layer where it is, and playing resumes it from there. The label names
  // what a press will do, so it needs no pressed state.
  function set(on){ root.classList.toggle('stillsky',on);
    b.textContent=on?'Play the sky':'Pause the sky';
    document.querySelectorAll('.sky, .sky *').forEach(function(el){
      el.style.animationPlayState=on?'paused':''; }); }
  var saved=false; try{ saved=localStorage.getItem(KEY)==='1'; }catch(err){}
  set(saved);
  b.addEventListener('click',function(){
    var on=!root.classList.contains('stillsky'); set(on);
    try{ localStorage.setItem(KEY,on?'1':'0'); }catch(err){}
  });
})();
if('IntersectionObserver' in window){
  var els=document.querySelectorAll('[data-reveal]');
  var io=new IntersectionObserver(function(es){
    es.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add('in');
      io.unobserve(en.target); } });
  },{rootMargin:'0px 0px -8% 0px'});
  els.forEach(function(el){ el.classList.add('pending'); io.observe(el); });
  // Last resort. If the callback never runs, every section is shown anyway rather than left
  // present and invisible.
  setTimeout(function(){ els.forEach(function(el){ el.classList.add('in'); }); },2500);
}
// THE MAP UNDER A THUMB.
// On a laptop the map answers "what is this county" with a hover title. A phone has no hover,
// so the only way to ask was to commit to a county and load its page, come back, and commit to
// the next one. That is not looking around, it is a survey taken one page load at a time.
// Dragging a thumb across the state now names each county and says what it holds, and lifting
// the thumb without moving still opens the county, so the link is not taken away.
(function(){
  var read=document.getElementById('mapread'), map=document.querySelector('svg.txmap'),
      rb=document.getElementById('mapreset');
  if(!read||!map||!('ontouchstart' in window)) return;
  var moved=false, sx=0, sy=0, last=null, clearAt=0;
  // PINCH TO ZOOM, TWO FINGERS TO MOVE.
  // Even with the readout naming what is under the thumb, a county in the Panhandle is a few
  // millimetres of glass and the thumb covers all of it. So the map moves like a map.
  //
  // ONE FINGER STAYS THE PICKER and two fingers do the navigating, which is the opposite of a
  // slippy map and is right here: this drawing is a chooser, not a place to wander. One finger
  // already reads out and opens a county, and taking that away to pan would trade the working
  // interaction for a familiar one.
  //
  // THE VIEWBOX MOVES, not a transform on a group. Strokes here are `vector-effect:
  // non-scaling-stroke`, so a viewBox change keeps every hairline at its drawn weight instead
  // of fattening the borders as you zoom, and `elementFromPoint` keeps working because it asks
  // in screen coordinates either way.
  var VB={x:0,y:0,w:0,h:0}, HOME=null, MAXZ=8;
  (function(){
    var v=(map.getAttribute('viewBox')||'').split(/[ ,]+/).map(Number);
    if(v.length===4&&v.every(function(n){return !isNaN(n);})){
      HOME={x:v[0],y:v[1],w:v[2],h:v[3]}; VB={x:v[0],y:v[1],w:v[2],h:v[3]};
    }
  })();
  function apply(){
    if(!HOME) return;
    // CLAMPED SO THE MAP CANNOT BE LOST. Zooming out past the full extent and panning the
    // state off the glass are both ways to end up looking at nothing with no way back that a
    // reader would guess.
    VB.w=Math.min(HOME.w,Math.max(HOME.w/MAXZ,VB.w));
    VB.h=VB.w*(HOME.h/HOME.w);
    VB.x=Math.min(HOME.x+HOME.w-VB.w,Math.max(HOME.x,VB.x));
    VB.y=Math.min(HOME.y+HOME.h-VB.h,Math.max(HOME.y,VB.y));
    map.setAttribute('viewBox',VB.x+' '+VB.y+' '+VB.w+' '+VB.h);
    // The button is resolved once at the top with the readout, because this runs on every
    // touchmove of a pinch, roughly sixty times a second on the device with the least headroom.
    if(rb) rb.hidden=!(VB.w<HOME.w-0.5);
  }
  function reset(){ if(HOME){ VB={x:HOME.x,y:HOME.y,w:HOME.w,h:HOME.h}; apply(); } }
  if(rb) rb.addEventListener('click',function(){ reset(); show(null); });
  function span(e){
    var a=e.touches[0], b=e.touches[1];
    return Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);
  }
  function mid(e){
    var a=e.touches[0], b=e.touches[1];
    return {x:(a.clientX+b.clientX)/2,y:(a.clientY+b.clientY)/2};
  }
  var pinch=null;
  map.addEventListener('touchstart',function(e){
    if(e.touches.length===2&&HOME){
      show(null);
      pinch={d:span(e),m:mid(e),vb:{x:VB.x,y:VB.y,w:VB.w,h:VB.h},box:map.getBoundingClientRect()};
    }
  },{passive:true});
  map.addEventListener('touchmove',function(e){
    if(e.touches.length!==2||!pinch) return;
    e.preventDefault();                       // or the browser zooms the whole page instead
    var d=span(e), m=mid(e), box=pinch.box;
    var k=Math.max(0.05,d/Math.max(1,pinch.d));
    var w=pinch.vb.w/k;
    w=Math.min(HOME.w,Math.max(HOME.w/MAXZ,w));
    var h=w*(HOME.h/HOME.w);
    // ZOOM ABOUT THE FINGERS, not the centre of the drawing. Anchoring at the midpoint is what
    // makes a pinch feel like it is holding the paper rather than driving a slider.
    var fx=(pinch.m.x-box.left)/box.width, fy=(pinch.m.y-box.top)/box.height;
    VB.x=pinch.vb.x+fx*pinch.vb.w-fx*w-(m.x-pinch.m.x)/box.width*w;
    VB.y=pinch.vb.y+fy*pinch.vb.h-fy*h-(m.y-pinch.m.y)/box.height*h;
    VB.w=w; VB.h=h;
    apply();
  },{passive:false});
  map.addEventListener('touchend',function(e){
    if(e.touches.length<2) pinch=null;
  },{passive:true});
  function at(t){
    var el=document.elementFromPoint(t.clientX,t.clientY);
    return el&&el.closest?el.closest('path.c'):null;
  }
  function show(p){
    if(p===last) return;
    if(last) last.classList.remove('under');
    last=p;
    if(!p){ read.textContent=''; return; }
    p.classList.add('under');
    var n=p.getAttribute('data-n');
    read.textContent=p.getAttribute('data-county')+' County. '+
      (n? n+(n==='1'?' decision':' decisions')+' on the record. Lift to open.'
        : 'Nothing on the record yet.');
  }
  map.addEventListener('touchstart',function(e){
    if(e.touches.length>1) return;   // two fingers are a gesture, never a pick
    clearTimeout(clearAt);           // a new touch outlives the last one's timer
    var t=e.touches[0]; moved=false; sx=t.clientX; sy=t.clientY; show(at(t));
  },{passive:true});
  map.addEventListener('touchmove',function(e){
    if(e.touches.length>1||pinch) return;
    var t=e.touches[0];
    if(Math.abs(t.clientX-sx)>6||Math.abs(t.clientY-sy)>6) moved=true;
    if(moved){ show(at(t)); e.preventDefault(); }
    // NOT PASSIVE, because a drag across the map has to stop the page scrolling under it. The
    // guard is the 6 pixel threshold: until the thumb has actually moved, the browser keeps
    // its scroll, so a reader who starts a page scroll on top of the map still scrolls.
  },{passive:false});
  map.addEventListener('touchend',function(e){
    if(!moved) return;               // a tap: leave the link alone, it is the whole point
    // A DRAG IS NOT A CLICK. Without this the county under the lifted thumb navigates, so
    // looking around the map would keep throwing the reader onto a county page.
    var kill=function(ev){ ev.preventDefault(); ev.stopPropagation(); };
    map.addEventListener('click',kill,{capture:true,once:true});
    setTimeout(function(){ map.removeEventListener('click',kill,{capture:true}); },400);
    // HELD AND CANCELLED, because it used to be armed on every release and never cleared.
    // Drag, lift, drag again, then hold still on a county to read it, and the FIRST timer
    // fired at 2.6s and blanked the readout under a stationary thumb.
    clearTimeout(clearAt); clearAt=setTimeout(function(){ show(null); },2600);
  });
})();
// SEND A MESSAGE WITHOUT LEARNING WHERE IT GOES.
// The address is nowhere in this page and is not needed here: the form posts to FormSubmit's
// opaque alias for the mailbox and that service forwards it. What the reader gets is a box to
// type in; what a scraper gets is a hash.
//
// THE LINK UNDER THIS IS REAL. Without script the icon goes to the form on the services page,
// which reaches the same mailbox by the same route, so nothing here is the only way through.
// With script the navigation is refused and the dialog opens over the page instead.
(function(){
  var open=document.getElementById('contactopen'), box=document.getElementById('contactbox');
  if(!open||!box||!window.fetch||!window.AbortController) return;
  var form=document.getElementById('contactform'), note=document.getElementById('contactstatus'),
      send=document.getElementById('contactsend'), shut=document.getElementById('contactclose');
  var busy=false, label=send.textContent, closeTimer;
  function cancelClose(){clearTimeout(closeTimer);}
  function close(){
    cancelClose();
    if(typeof box.close==='function') box.close(); else box.removeAttribute('open');
  }
  box.addEventListener('close',cancelClose);
  open.addEventListener('click',function(ev){
    // A MODIFIED CLICK IS A REQUEST FOR THE OTHER THING. Command, control, shift or a middle
    // button means open it in a tab, and taking that away is taking away a browser.
    if(ev.metaKey||ev.ctrlKey||ev.shiftKey||ev.altKey||ev.button) return;
    ev.preventDefault();
    cancelClose();
    if(!busy){note.textContent=''; delete note.dataset.state;}
    if(typeof box.showModal==='function') box.showModal(); else box.setAttribute('open','');
    var t=document.getElementById('contactmsg');
    if(busy) shut.focus(); else if(t) t.focus();
  });
  shut.addEventListener('click',close);
  form.addEventListener('submit',function(ev){
    ev.preventDefault();
    if(busy||!form.reportValidity()) return;
    cancelClose();
    var payload=Object.fromEntries(new FormData(form).entries());
    var controls=Array.from(form.querySelectorAll('input,textarea,button[type="submit"]'));
    var disabled=controls.map(function(el){return el.disabled;});
    busy=true;
    form.setAttribute('aria-busy','true');
    controls.forEach(function(el){el.disabled=true;});
    send.textContent='Sending';
    note.textContent='Sending your message.';
    note.dataset.state='pending';
    var abort=new AbortController();
    var timer=setTimeout(function(){abort.abort();},15000);
    // THE AJAX ADDRESS IS DERIVED FROM THE ONE IN THE MARKUP rather than written a second
    // time. The form carries the plain endpoint because that is what the policy's form-action
    // is checked against, and a second copy of an endpoint is one of them going stale.
    fetch(form.action.replace('formsubmit.co/','formsubmit.co/ajax/'),{
      method:'POST', signal:abort.signal,
      headers:{'content-type':'application/json','accept':'application/json'},
      body:JSON.stringify(payload)
    }).then(function(r){
      if(!r.ok) throw new Error('unconfirmed');
      return r.json();
    }).then(function(result){
      if(result.success!==true&&result.success!=='true') throw new Error('rejected');
      form.reset();
      note.dataset.state='success';
      note.textContent='Thank you. Your message was accepted for forwarding.';
      if(box.open) closeTimer=setTimeout(close,1600);
    }).catch(function(error){
      // WHAT WAS TYPED STAYS IN THE BOX. Losing somebody's message and telling them it failed
      // is two bad things where one would do.
      note.dataset.state='error';
      note.textContent=error.message==='rejected'
        ? 'That did not send. Your message is still here. Try again.'
        : 'A confirmation did not arrive. Your message is still here. Try again.';
    }).finally(function(){
      clearTimeout(timer);
      controls.forEach(function(el,i){el.disabled=disabled[i];});
      form.removeAttribute('aria-busy');
      send.textContent=label;
      busy=false;
    });
  });
})();
</script>"""


def e(s) -> str:
    return html.escape(str(s if s is not None else ""), quote=True)


# A CUT THAT ENDS ON ONE OF THESE READS AS A BROKEN SENTENCE in a search result, so a shortened
# title or description walks back to the last word that carries meaning.
_DANGLING = frozenset({
    "a", "an", "and", "as", "at", "be", "but", "by", "for", "from", "has", "have", "in",
    "into", "is", "its", "it", "of", "on", "or", "than", "that", "the", "their", "these",
    "this", "those", "to", "under", "was", "were", "which", "who", "whose", "will", "with",
    "would", "after", "before", "about", "over", "are", "can", "could", "so", "if", "not",
    "no", "nor", "while", "when", "where", "his", "her", "our", "your", "then", "also",
    "more", "most", "less", "each", "every", "any", "all", "such", "only", "via",
})


def _cut_words(text: str, room: int) -> str:
    """`text` cut to at most `room` characters at a whole word, never ending on a filler word."""
    text = " ".join(str(text or "").split())
    if len(text) <= room:
        return text
    words = text[:room + 1].split()
    if text[room:room + 1] not in (" ", ""):
        words = words[:-1]
    while words and (words[-1].lower().strip(",.;:") in _DANGLING or not words[-1].strip(",.;:")):
        words.pop()
    return " ".join(words).rstrip(" ,;:")


def fit_title(head: str, limit: int = TITLE_MAX, brand: str = SITE_NAME) -> str:
    """A page title a search result prints whole, at most `limit` characters.

    MEANINGFUL WORDS FIRST AND THE BRAND ONLY WHEN IT FITS. Google prints the site's name on
    its own line, so a brand suffix that pushes the subject past the cut is spent twice. The
    order of preference is the whole headline with the brand, the whole headline, its first
    sentence, its leading clauses, and last a cut at a whole word. Text is only removed, so no
    word or figure appears here that the headline does not hold.
    """
    head = " ".join(str(head or "").split())
    branded = f"{head} · {brand}" if brand else head
    if len(branded) <= limit:
        return branded
    if len(head) <= limit:
        return head
    first = re.split(r"(?<=[.!?])\s+", head)[0].rstrip(".!? ")
    if 25 <= len(first) <= limit:
        return first
    kept = ""
    for clause in first.replace(", and ", ", ").split(", "):
        nxt = f"{kept}, {clause}" if kept else clause
        if len(nxt) > limit:
            break
        kept = nxt
    if len(kept) >= 25:
        return kept.rstrip(" ,")
    return _cut_words(first, limit)


def distinct_titles(heads: dict) -> dict:
    """`fit_title` for every headline in `heads`, keyed the same, with no two titles alike.

    Two headlines that share their opening words cut to the same sixty characters, and a search
    engine shown two pages under one title picks one and drops the other. Where that happens,
    each title keeps its leading words and adds, after an ellipsis, the closing words where its
    headline parts from the others. Words are only removed, as in `fit_title`. Headlines that
    are identical word for word stay identical, since nothing in them tells the pages apart.
    """
    titles = {k: fit_title(h) for k, h in heads.items()}
    groups: dict[str, list] = {}
    for k, t in titles.items():
        groups.setdefault(t, []).append(k)
    for keys in (g for g in groups.values() if len(g) > 1):
        for k in keys:
            words = " ".join(str(heads[k] or "").split()).split()
            parts = []
            for other in keys:
                if other == k:
                    continue
                theirs = " ".join(str(heads[other] or "").split()).split()
                n = 0
                while n < min(len(words), len(theirs)) and words[n] == theirs[n]:
                    n += 1
                parts.append(n)
            split = max(parts)
            if split >= len(words):
                continue
            tail = _cut_words(" ".join(words[max(split - 2, 0):]), TITLE_MAX // 2 + 10)
            lead = _cut_words(" ".join(words), TITLE_MAX - len(tail) - 3)
            titles[k] = f"{lead} … {tail}" if lead else tail
    return titles


def fit_desc(desc: str, limit: int = DESC_MAX) -> str:
    """A meta description a search result prints whole, at most `limit` characters.

    Whole sentences first, so the cut lands on a full stop wherever the opening sentences fit.
    A first sentence that is itself too long is cut at a whole word and marked with an
    ellipsis, which says honestly that the line goes on.
    """
    desc = " ".join(str(desc or "").split())
    if len(desc) <= limit:
        return desc
    kept = ""
    for sentence in re.split(r"(?<=[.!?])\s+", desc):
        nxt = f"{kept} {sentence}" if kept else sentence
        if len(nxt) > limit:
            break
        kept = nxt
    if len(kept) >= 50:
        return kept
    return _cut_words(desc, limit - 1).rstrip(" .") + "\u2026"


def short_date(iso: str) -> str:
    """"AUG 19", for a deadline set at display size. The long form stays in the prose."""
    d = _dt.date.fromisoformat(iso)
    return f"{d:%b} {d.day}".upper()


def ordinal(d: _dt.date) -> str:
    """House style: month first, with the ordinal. August 11th, never 11 August."""
    n = d.day
    suf = "th" if 11 <= n <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{d:%B} {n}{suf}"


def rel(depth: int) -> str:
    return "../" * depth


# --------------------------------------------------------------------------- shell
def _body_class(home_page: bool, extra: str) -> str:
    """The body's classes, from a bool that predates the string and a string that supersedes it.

    `home_page` shipped first and marks exactly one page. The watch stage needs a second, so the
    bool is folded in here rather than left as a parallel mechanism, which is how a page ends up
    able to be both and neither.
    """
    names = (["home"] if home_page else []) + ([extra] if extra else [])
    return f' class="{" ".join(names)}"' if names else ""


def _verification() -> str:
    """The ownership tags, and nothing when there is nothing to say."""
    out = ""
    if PINTEREST_DOMAIN_VERIFY:
        out += f'\n<meta name="p:domain_verify" content="{PINTEREST_DOMAIN_VERIFY}">'
    if GOOGLE_SITE_VERIFICATION:
        out += f'\n<meta name="google-site-verification" content="{GOOGLE_SITE_VERIFICATION}">'
    if BING_SITE_VERIFICATION:
        out += f'\n<meta name="msvalidate.01" content="{BING_SITE_VERIFICATION}">'
    return out

@functools.lru_cache(maxsize=1)
def _extra_sheet(name: str, p: str) -> str:
    """A second sheet, for a page whose component the other pages do not have.

    Versioned on its own CONTENT for the same reason site.css is: markup and stylesheet are
    cached independently, so for the length of one cache window a reader can hold new markup
    and the previous sheet, and what they see is the page rendered as bare bones.
    """
    if not name:
        return ""
    return f'\n<link rel="stylesheet" href="{p}{name}?v={_sheet_version(name)}">'


@functools.lru_cache(maxsize=4)
def _sheet_version(name: str) -> str:
    if name == "document-demo.css":
        body = Path(__file__).with_name("document_demo.css").read_text(encoding="utf-8")
        return hashlib.sha256(body.encode("utf-8")).hexdigest()[:10]
    body = {"home.css": theme.home_css, "record.css": theme.record_css,
            "facility.css": theme.facility_css, "finishing.css": theme.finishing_css,
            "bills.css": theme.bills_css}[name]()
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:10]


@functools.lru_cache(maxsize=1)
def _css_version() -> str:
    """A content hash on the stylesheet URL, because shipping is not the same as being seen.

    The sheet is served from a fixed name with `cache-control: max-age=600`, and so is the HTML
    that links it, INDEPENDENTLY. So for ten minutes after any deploy a visitor can hold one and
    fetch the other, and the page they get is new markup wearing the previous stylesheet. That
    is not hypothetical: the owner watched the scanner section render as a bare ordered list on
    a page whose own bytes were correct, and whose stylesheet, fetched at that same moment,
    already held every rule the section needed.

    HASHING THE CONTENT AND NOT THE BUILD TIME. A timestamp would bust the cache on every run,
    including the daily ones that change nothing here, and hand every returning reader a fresh
    download for nothing. This changes only when the CSS does.

    theme.css() is deterministic, which its own self-test asserts by building twice and
    comparing bytes, so this is stable within a build and identical across identical builds.

    A full build calls page once for every page. The hash is shared by all of them, so computing
    the same generated stylesheet again on every call only repeats YAML parsing and colour work.
    Keep the result for this process, which is the lifetime of a normal build and its inputs.
    """
    return hashlib.sha256(theme.css().encode("utf-8")).hexdigest()[:10]


def _canonical(path: str) -> str:
    """The canonical is a path RELATIVE to the site, because `page()` prefixes the site itself.

    Five call sites passed an absolute URL and every one of them shipped
    `https://texasaidocket.com/https://texasaidocket.com/...` as its canonical and its og:url, on
    every facility page and every company page. Nothing looked, because a canonical is markup
    rather than copy and no gate here read markup for a doubled host.

    So it is refused at the point of use. A path that already carries a scheme is a bug in the
    caller and the build stops rather than publishing it.
    """
    if "://" in path:
        raise ValueError(
            f"canonical {path!r} is absolute. page() prefixes SITE_URL, so pass a relative path")
    return path.lstrip("/")


def _auto_breadcrumbs(title: str, canonical: str, extra_ld: list) -> list:
    """A trail for every page that did not bring its own.

    THE TRAIL WAS PER FAMILY, AND TEN FAMILIES HAD NONE. Grid Watch, every Water Watch page,
    the articles and company hubs, services, subscribe and privacy shipped no BreadcrumbList,
    so search showed a bare URL under them and an answer engine had no stated place for them
    in the site. A family that writes its own trail keeps it. Every other indexable page gets
    one from its canonical path: Home, then each parent that is a section the site names in its
    navigation, then the page. A parent the site has no page for is left out rather than linked.
    """
    def is_trail(n) -> bool:
        return isinstance(n, dict) and (n.get("@type") == "BreadcrumbList"
                                        or any(is_trail(x) for x in n.get("@graph") or []))
    if any(is_trail(n) for n in extra_ld):
        return []
    path = _canonical(canonical).split("#")[0]
    if not path or path.endswith(".html") and not path.endswith("index.html"):
        return []
    labels = {h: t for h, t in NAV + FOOTNAV if h}
    segs = [x for x in path.strip("/").split("/") if x]
    trail = [(SITE_NAME, "")]
    for i in range(1, len(segs)):
        parent = "/".join(segs[:i]) + "/"
        if parent in labels:
            trail.append((labels[parent], parent))
    own = path if path.endswith("/") else path + "/"
    name = labels.get(own) or title.removesuffix(f" · {SITE_NAME}").strip()
    trail.append((name, own))
    return [schema.breadcrumbs(SCHEMA_CTX, trail)]


# THE PAGE CARDS' ADDRESSES, named once so the page that declares a card and the build that
# draws it cannot spell the path two ways. See `og.page_card` and `site_build.share_cards`.
RECORD_CARD = "og/record.png"
SERVICES_CARD = "og/services.png"


def page(*, title: str, desc: str, body: str, depth: int, active: str,
         today: str, canonical: str, extra_ld: list | None = None,
         home_page: bool = False, body_class: str = "", og_image: str = "og.png",
         og_alt: str | None = None, revised: bool = True,
         og_type: str = "website", extra_css: str = "",
         noindex: bool = False, breadcrumb: bool = True, extra_head: str = "") -> str:
    p = rel(depth)
    # EVERY DESCRIPTION IS HELD TO WHAT A RESULT PRINTS, here and not at forty call sites, so a
    # page family added tomorrow cannot ship a description Google cuts mid word.
    desc = fit_desc(desc)
    # `""` USED TO MEAN TWO THINGS AND ONE OF THEM WAS A LIE. It is Home's own href, and it
    # was also what a page with no nav entry passed to mean "none of these". So every item
    # page and every topic page shipped `aria-current="page"` on Home, telling a screen
    # reader it was on the front page while it read an item. Nothing looked wrong, because
    # the underline it draws is small and Home is where a reader's eye is not.
    #
    # `None` is the "none of these" sentinel now, and it is checked before the comparison
    # rather than falling out of it. Item and topic pages mark THE RECORD instead, which
    # is true of both and more useful than marking nothing.
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{p}{h}"{cur if active is not None and h == active else ""}>'
                  f'{e(t)}</a>' for h, t in NAV)

    footnav = "".join(f'<li><a href="{p}{h}">{e(t)}</a></li>' for h, t in FOOTNAV)
    # The colophon is assembled from parts rather than written as a sentence, so the separator
    # is a style decision in one place and the build date can never drift from `today`.
    #
    # IT CARRIED "EVERY NUMERAL COMPUTED FROM DATA" AND NO LONGER DOES. The promise is real and
    # it is the reason to believe a figure here, which is exactly why a four word slogan under
    # every page was the wrong place for it. Stated that way it is an assertion a reader has no
    # way to check, repeated 167 times.
    #
    # It is not lost. `/record/` carries the same commitment where it can also say how it is
    # kept, naming the build gate that fails on a figure tracing to nothing, which is the half
    # that makes it worth reading. A claim with its mechanism on one page beats a claim without
    # one on every page. It lived on `/data/` until that page came down with the download.
    #
    # THE PLACE TAGLINE AND ITS COORDINATE ARE GONE, 2026-12-03. The owner, in their words, "I
    # hate that... It should just say built by Talon. Period." A "built on" place line reads as
    # an AI tell. The strip is the page's revision date and the credit, nothing else.
    colophon = "".join(f"<span>{e(s)}</span>" for s in (
        # THE PAGE'S OWN DATE, NOT THE BUILD'S. This printed the build date under every page
        # on the site, so the about page told a reader it was revised this morning when its last
        # real edit was days earlier. A reader cannot check that, which is what made it the
        # wrong thing to print. `lastmod.py` works out when each page's published bytes last
        # moved and substitutes it here at the end of the build, and the same date goes into
        # the sitemap, so the two surfaces cannot disagree.
        *([lastmod.TOKEN] if revised else []),
    )) + (
        # THE BUILDER CREDIT. The owner asked for it on 2026-12-02 so a reader can connect the
        # publication to the person who builds it, and on 2026-12-03 for exactly "Built by
        # Talon", with no tagline beside it.
        f'<span>Built by <a href="{schema.BUILDER_URL}" target="_blank" rel="noopener author">'
        f'{e(schema.BUILDER_LINK_TEXT)}</a></span>')

    # ONE ORGANIZATION NODE, REFERENCED BY `@id` EVERYWHERE ELSE. This used to repeat the whole
    # publisher object on all 148 pages, which states the same fact 148 times and builds no
    # graph: nothing could tell that the publisher of a decision page and the publisher of the
    # dataset were the same body. With a stable `@id` they are one node that every other node
    # points at, which is what makes the record traversable rather than merely present.
    ld = [{
        "@context": "https://schema.org", "@type": "WebSite",
        "@id": f"{SITE_URL}/#website",
        "name": SITE_NAME, "url": SITE_URL, "inLanguage": "en-US",
        "publisher": {"@id": f"{SITE_URL}/#org"},
    }, {"@context": "https://schema.org", **schema.org_node(SCHEMA_CTX)}] + (extra_ld or [])
    if breadcrumb and not home_page and not noindex:
        ld += _auto_breadcrumbs(title, canonical, extra_ld or [])

    # THE POLICY IS COMPUTED FROM THE FINISHED PAGE, which is why this is a variable and not a
    # return. `csp.apply` hashes every inline block in the exact bytes that ship, so the thing
    # hashed and the thing served cannot be different strings. See scripts/site/csp.py.
    _doc = f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE_URL}/{_canonical(canonical)}">{_verification()}{ROBOTS_NOINDEX if noindex else ""}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{SITE_URL}/{_canonical(canonical)}">{extra_head}
{og.head_html(p, SITE_URL, SITE_NAME, title, desc, og_image, og_alt)}
{favicon.head_html(p)}
<link rel="stylesheet" href="{p}site.css?v={_css_version()}">{_extra_sheet(extra_css, p)}
{voice_input.head(p)}
<link rel="preload" href="{p}fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="alternate" type="application/atom+xml" title="{e(SITE_NAME)}" href="{p}atom.xml">
<script type="application/ld+json">{json.dumps(ld, separators=(",", ":"))}</script>
</head>
<body{_body_class(home_page, body_class)}>
<a class="skip" href="#main">Skip to the record</a>
{sky.sky_markup()}
<header class="masthead">
  <div class="wrap">
    <a class="wordmark" href="{p or './'}">{HOIST}<span>{e(SITE_NAME)}</span></a>
    <button class="navcue" type="button" aria-label="More sections" hidden></button>
    <nav class="main" aria-label="Sections">{nav}</nav>
  </div>
</header>
<main id="main" class="wrap">
{body}
</main>
<footer class="site">
  <div class="wrap block">
    {star("colophon")}
    <div>
      {subscribe_form()}
      <ul class="footnav" data-prose="data">{footnav}</ul>
      <ul class="socials" data-prose="data">{socials(depth)}</ul>
      <p class="colophon-line" data-prose="data">{colophon}</p>
      <button class="skyhold" type="button" hidden>Pause the sky</button>
    </div>
  </div>
  {contact_dialog()}
</footer>
{SHELL_JS}
</body>
</html>
"""
    return csp.apply(_doc)


# --------------------------------------------------------------------------- pieces
def clock(item: dict, today: str) -> str:
    """The question the site exists to answer, for one item."""
    state = dk.window_state(item, today)
    pa = item.get("public_access") or {}
    if state != "open":
        return ""
    days = (_dt.date.fromisoformat(pa["closes"]) - _dt.date.fromisoformat(today)).days
    soon = " soon" if days <= 7 else ""
    unit = "day" if days == 1 else "days"
    when = ordinal(_dt.date.fromisoformat(pa["closes"]))
    # THE NUMBER IS ALREADY THE BIGGEST THING IN THE BOX, so the label does not repeat it. It read
    # "19" and then "19 DAYS LEFT TO COMMENT", which wasted the line, wrapped the column onto four
    # rows and made a screen reader say the figure twice. Dropping the digit fixes all three at
    # once: the DOM order puts the number immediately before the unit, so it is still announced as
    # "19 days left to comment", once.
    left = "closes today" if days == 0 else f"{unit} left to comment"
    return (f'<div class="clock{soon}"><span class="days">{days}</span>'
            f'<span class="lab">{e(left)}</span>'
            f'<span class="lab">Closes {e(when)}</span></div>')


def room_label(room: str) -> str:
    """The badge a reader sees, which has to be true of every item wearing it.

    `contact_only` READ "NO FORMAL PROCESS" AND THAT WAS FLATLY WRONG ON SOME OF THEM. TCEQ's
    preliminary decision on the Crusoe plant at Abilene carried the badge while its own summary
    said written comments are due within thirty days of newspaper publication, and its How to
    take part section told a reader how to file one. The page contradicted itself in two inches
    of screen.
    The cause is upstream and is correct: a comment window with no close date cannot be
    `open_comment`, because the schema refuses a window a reader cannot date, so the batch
    demotes it. What was wrong is that the demotion target then ASSERTED something the record
    does not know. "No formal process" is a claim about the world. What this room actually
    means is narrower and always true: there is a named decider and a way to reach them, and no
    dated window this record can stand behind.
    """
    return {"open_comment": "Comment window open", "open_meeting": "Public meeting",
            "ballot": "Ballot measure",
            "contact_only": "Write to the decider", "closed": "Closed",
            "comment_closed": "Comment window closed"}.get(room, room)


def effective_room(it: dict, today: str) -> str:
    """The room a reader is standing in TODAY, not the kind of room the ledger recorded.

    THE BADGE HAS TO DO THE ARITHMETIC THE CLOCK ALREADY DOES. `window_state` says exactly this in
    its docstring, that the ledger stores what kind of access exists and when it ends and that
    whether it is open right now is computed fresh every build, and the badge was the one place
    that ignored it. It rendered the stored `open_comment` as a green "comment window open" on an
    item whose deadline had passed the day before and whose own headline said the deadline had
    been reached. The clock on the same page knew, because the clock asks.

    That is worse than an inconsistency. Green on this site is a promise that a door is open to a
    reader right now, and the whole record is worth nothing if it points somebody at a window that
    shut yesterday.
    """
    room = (it.get("public_access") or {}).get("room", "")
    if room == "open_comment" and dk.window_state(it, today) == "closed":
        return "comment_closed"
    return room


# The date kinds that are a door a MEMBER OF THE PUBLIC can walk through. `statutory_deadline`
# is a clock on an agency and `effective` is when a rule starts biting, and neither is somewhere
# a Texan turns up and speaks. `comment_opens` is a start, not an end.
DOOR_KINDS = frozenset({"hearing", "comment_closes"})


def next_door(it: dict, today: str) -> str | None:
    """The next date a member of the public can still act on, or None.

    THE SAME LESSON AS `effective_room`, one page further out. `llms.txt` built its "Open right
    now" list from `public_access.room` alone, under a heading reading "Decisions a member of the
    public still has a dated way into". Room is what KIND of access the ledger recorded, never
    whether it is open, so every decided vote held in an open meeting stayed on that list
    forever. On 2026-08-16 that was 28 of 47 entries: Archer County's unanimous denial, Brazoria
    County's 5 to 0 denial, San Angelo's adopted ordinances. A reader following any of them finds
    a finished vote.

    DATED, NOT STATUS. The obvious fix was to drop `decided` and `withdrawn` items, and it is
    the wrong one, because it deletes the case the heading most wants. League City's council has
    DECIDED, and what it decided was to order a special election on November 3rd, which is
    exactly a dated way in. The promise in the heading is a date in the future, so that is what
    gets computed. A finished vote has no future door whatever its status says, and a future
    election has one whatever its status says.
    """
    try:
        t = _dt.date.fromisoformat(today)
    except (ValueError, TypeError):
        return None

    dates = []
    closes = (it.get("public_access") or {}).get("closes")
    if closes:
        dates.append(str(closes))
    for kd in it.get("key_dates") or []:
        if kd.get("kind") not in DOOR_KINDS or not kd.get("date"):
            continue
        # A CANCELED SITTING IS NOT A DOOR. TCEQ called off two hearings in August 2026 and the
        # record kept the original dates with the cancellation in the note, which is correct
        # history and would have published both as live doors.
        #
        # THIS READS A FIELD, NOT THE PROSE. The first version of this matched the word in the
        # note with a regex, which worked and was the wrong shape: a text match against a
        # sentence a person writes is the generated-not-computed failure this project refuses
        # everywhere else, and it would go quiet the day somebody wrote "called off" instead.
        # `gate_schema` now fails any date whose note says canceled while the flag does not, so
        # the sentence cannot drift away from the field it is describing.
        if kd.get("canceled"):
            continue
        dates.append(str(kd["date"]))

    future = []
    for d in dates:
        try:
            if _dt.date.fromisoformat(d) >= t:
                future.append(d)
        except ValueError:
            continue
    return min(future) if future else None


def item_meta(it: dict, today: str) -> str:
    g = it.get("geography") or {}
    where = ("Statewide" if g.get("statewide")
             else ", ".join(g.get("counties") or []) or
             ("ERCOT region" if g.get("on_ercot") else ""))
    # THE SAME LABEL THE FILTER ROW USES. A card that says DEFENSE-AND-FEDERAL beside a chip
    # that says "Defense and federal" is one taxonomy printed two ways, and a reader has to work
    # out that they are the same thing. The slug stays the identifier in the URL and the ledger.
    bits = [f'<span class="tag">{e(topic_label(it["topic"]))}</span>',
            f'<span>{e(it["decider"]["name"])}</span>']
    if where:
        bits.append(f'<span>{e(where if len(where) < 60 else where[:57] + "...")}</span>')
    room = effective_room(it, today)
    bits.append(f'<span class="rooms {e(room)}">{e(room_label(room))}</span>')
    # Chips, not sentences. The comma between two of Oncor's 22 counties is a delimiter, and
    # this row repeats once per card, so leaving it in a comma-density measurement would fail
    # a page for the crime of listing counties. See house_style_check.DATA_REGION.
    return f'<p class="meta" data-prose="data">{"".join(bits)}</p>'


def claims_html(it: dict) -> str:
    """The proof, shown rather than asserted.

    Putting the source's own words on the page is the whole trust mechanism. A reader does not
    have to believe the summary; they can read what the filing actually said.
    """
    from urllib.parse import urlparse
    out = []
    for c in it.get("claims", []):
        kind = {"primary_official": "Primary source, official",
                "primary_corporate": "Primary source, the company",
                "journalism": "Journalism"}.get(c.get("source_type"), "")
        # THE PUBLISHER, AS A DOOR RATHER THAN A LABEL. The citation goes out to the document,
        # which is right and is where a reader checking one fact wants to land. A reader
        # weighing the record wants the other question, which is what else this publisher is
        # carrying here and how much rests on it, and until the archive had a page per
        # publisher there was nowhere to send them.
        host = urlparse(c.get("source_url") or "").netloc.removeprefix("www.")
        # THE HOST IS DECLARED A PROPER NAME. us.harmattan.ai is a publisher's address and the
        # first person check read its 'us' as the pronoun (2026-12-08).
        # THE SEPARATOR IS LOAD BEARING. Set straight after the kind, "PRIMARY SOURCE, OFFICIAL
        # INTERCHANGE.PUC.TEXAS.GOV" reads as one label with the host swallowed into it. The
        # middot is what the rest of the site uses to divide two facts on one line.
        via = (f' · <a class="via" href="../../sources/{e(_host_slug(host))}/" '
               f'data-proper-name="{e(host)}">{e(host)}</a>'
               if host else "")
        out.append(
            f'<div class="claim">'
            f'<blockquote>{e(c["verbatim_quote"])}</blockquote>'
            f'<cite><a href="{e(c["source_url"])}" rel="nofollow noopener">'
            f'{e(c.get("source_title") or c["source_url"][:70])}</a></cite> '
            f'<span class="kind" data-prose="data">{e(kind)}{via}</span></div>')
    return "".join(out)


# --------------------------------------------------------------------- published work
# Raw media is served from the repository rather than copied into `docs/`. A carousel run
# ships six 1080x1350 images and the site would double the repository every day if the build
# copied them. They are already committed on `main` and already public.
RAW = f"https://raw.githubusercontent.com/Talonsturgill/TexasAIDocket/main"


def _scored_from() -> str:
    """The date of the earliest run that carries a score, which is where legacy ends.

    Read off the directory rather than held as a constant, so nobody has to remember to move a
    cutoff when the history changes. Returns "" when nothing has ever been scored, which leaves
    every run legacy and is the correct behaviour for a fresh archive.
    """
    base = REPO_ROOT / "runs" / "carousel"
    if not base.is_dir():
        return ""
    scored = [x.name for x in base.iterdir() if x.is_dir() and (x / "score.json").exists()]
    return min(scored) if scored else ""


def published_at(run: dict) -> str:
    """When an article was published, as a full ISO 8601 datetime with its UTC offset.

    Google reads `datePublished` and the news sitemap's publication date as a moment, and a bare
    day is a moment with no time and no zone. The run's own studio clock records when the
    edition was packaged (`package_done`), which is the deterministic moment the story was
    finished. It is used when it falls on the run's own day in Austin. Otherwise, and for the
    older runs that kept no clock, the stamp is noon in Austin on that day, the same rule the
    video schema uses, so a stamp never moves a story to another day.
    """
    from zoneinfo import ZoneInfo
    central = ZoneInfo("America/Chicago")
    day = _dt.date.fromisoformat(str(run["date"])[:10])
    clock_file = REPO_ROOT / "runs" / "carousel" / run["date"] / "studio_clock.json"
    try:
        stamp = json.loads(clock_file.read_text(encoding="utf-8"))["checkpoints"]["package_done"]
        moment = _dt.datetime.fromisoformat(str(stamp).replace("Z", "+00:00"))
        if moment.tzinfo is None:
            moment = moment.replace(tzinfo=_dt.timezone.utc)
        local = moment.astimezone(central).replace(microsecond=0)
        if local.date() == day:
            return local.isoformat()
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return _dt.datetime(day.year, day.month, day.day, 12, tzinfo=central).isoformat()


def load_runs() -> list:
    """Every carousel this project has shipped, newest first.

    READ FROM THE ARTIFACTS AND THE COMPLETION GATE, NOT FROM A LIST SOMEBODY MAINTAINS.
    A run is published when `runs/carousel/<date>/` has copy and its score, where present,
    satisfies the same completion rule that decides whether the deck shipped. This distinction
    matters because failed runs keep their evidence in this directory too. A standing hard fail
    must not become an article merely because the evidence was committed.

    Legacy runs with no score file keep their historical treatment. A score below the threshold
    may still be publishable on the rubric's round cap or a recorded owner override, so this
    delegates that decision to `run_complete` rather than treating `ship: false` as sufficient.
    A directory that does not parse is skipped rather than guessed at, because a half-written run
    is a run that did not ship.
    """
    out = []
    base = REPO_ROOT / "runs" / "carousel"
    if not base.is_dir():
        return out
    # THE BAR IS PER RUN, NEVER ONE BAR FOR THE WHOLE BUILD.
    #
    # This read `run_complete.threshold()` once and applied today's bar to every deck ever
    # published. That is fine while the bar falls and silently unpublishes the archive when it
    # rises: raising it to 8.0 on 2026-09-16 dropped every deck between 7.09 and 7.58, fifteen
    # article pages and about three hundred media files, and `site_fresh_check` reported it as a
    # rebuild that wanted to DELETE them. A deck answers to the bar it was judged against, which
    # `run_complete.bar_for_run` reads from the deck's own score.json and falls back to the bar
    # that was in force on its date.
    cap = run_complete.max_rounds()
    for d in sorted((x for x in base.iterdir() if x.is_dir()), key=lambda x: x.name,
                    reverse=True):
        # BEFORE READING THE COPY. Failed runs archive the same files as shipped runs so that
        # their evidence survives the container. Presence therefore proves a run happened, not
        # that the panel cleared it. Reuse the gate that already knows about cap and owner paths
        # so the site cannot invent a second definition of shipped.
        if (d / "score.json").exists() and run_complete.check(d, run_complete.bar_for_run(d), cap):
            continue
        # AND A RUN WITH NO SCORE AT ALL IS NOT AUTOMATICALLY LEGACY. The clause above only
        # refuses a run whose score FAILS, so a run that was never scored fell through it and
        # published. On 2026-09-12 that is exactly what happened: the run held for a rate limit
        # with no `score.json`, its evidence was committed so a later session could resume, and
        # the article went live off `copy.json` alone while its own run record read score
        # ABSENT and completion ABSENT. A code review caught it before the merge.
        #
        # LEGACY IS A DATE, NOT AN ABSENCE. The exemption exists for decks shipped before this
        # project scored anything, and those are all older than the first run that carries a
        # score. So the boundary is read off the artifacts rather than written down: any run on
        # or after the earliest scored run is expected to carry one, and a missing score there
        # is an unfinished run rather than a historical one.
        if not (d / "score.json").exists() and _scored_from() and d.name >= _scored_from():
            continue
        try:
            copy = json.loads((d / "copy.json").read_text("utf-8"))
        except Exception:                                            # noqa: BLE001
            continue
        # THE MANIFEST SAYS HOW MANY SLIDES THERE ARE. A GLOB SAYS HOW MANY IMAGES SURVIVED.
        #
        # This counted `slide-*.webp` and then the article page generated URLs by INDEX from
        # that count, which is only correct while the surviving files happen to be a contiguous
        # 1..N. On 2026-08-16 they were not. `ship_images` refused two slides for encoding under
        # its 40 dB quality floor, so the run shipped eight slides with six webp among them, and
        # the count came back 6. The page then emitted slide-01 through slide-06, of which 03
        # and 06 did not exist and rendered as broken images, and slides 07 and 08 were never
        # emitted at all. The homepage said "6 slides" for an eight slide deck.
        #
        # So the count comes from the manifest, which is what the deck actually is, and each
        # slide resolves to a file that is checked to exist. A missing one is reported rather
        # than silently skipped, because a hole here is a broken image on the live site.
        planned = copy.get("slides")
        n = len(planned) if isinstance(planned, (list, dict)) else 0
        files, missing = [], []
        for i in range(1, n + 1):
            # webp is the shipping format and png is what survives when webp could not meet the
            # quality floor. Either is a real slide; neither existing is a defect.
            for ext in ("webp", "png"):
                p = d / f"slide-{i:02d}.{ext}"
                if p.exists():
                    files.append(p.name)
                    break
            else:
                missing.append(f"slide-{i:02d}")
        if missing:
            print(f"  MISSING IMAGE: run {d.name} plans {n} slide(s) and "
                  f"{', '.join(missing)} has no webp and no png. The article page would "
                  f"publish a broken image.", file=sys.stderr)
        if not files:
            continue
        title = article_title(copy)

        # THE DECK'S OWN WORDS, SO THE PAGE IS READABLE AND INDEXABLE WITHOUT THE IMAGES.
        #
        # An article page that is eight pictures and a title publishes nothing a search engine,
        # a screen reader or a reader with images off can use. Everything the slides say is
        # already in `copy.json`, because that manifest is what `copy_sync_check` proves the
        # render against, so the text is right here and was simply never written into the page.
        #
        # PROSE ONLY. A slide's labels ("10,000 FT A SIDE") are furniture and read as noise in
        # running text, so the same shape test the copy gate uses picks sentences out of them.
        # THE CLAIMS COME FIRST NOW, because the prose loop below needs them to tell a
        # quotation from this project's own sentence. See `_is_quotation`.
        claims = []
        try:
            cj = json.loads((d / "claims.json").read_text("utf-8"))
            claims = [c for c in (cj.get("claims") or []) if isinstance(c, dict)]
        except Exception:                                            # noqa: BLE001
            pass

        prose = []
        for key in sorted(normalise_slide_keys(planned), key=lambda k: k[0]):
            said = [_TRAILING_CLAIM_IDS.sub("", _CLAIM_STAMP.sub(" ", " ".join(s.split()))).strip()
                    for s in _join_wrapped(_slide_strings(key[1]), claims)
                    if _reads_as_prose(s, claims)]
            said = [{"quote": _is_quotation(s, claims), "text": s} for s in said if s]
            if said:
                prose.append(said)

        # THE TEASE. One sentence, the deck's own, so a card says what the article is about
        # rather than only what it is called. A title is a name and a name is not a summary.
        #
        # It comes from the FIRST prose the deck speaks, which is slide one's line under the
        # hook, and it stops at the first full stop. Never a quotation, because a source's own
        # words under this project's house rules is the exact thing `house_style_check` exempts
        # `blockquote` to avoid. Derived here so the card and the article page cannot disagree.
        tease = ""
        for block in prose:
            said = next((x for x in block if not x["quote"] and x["text"]), None)
            if said:
                first = said["text"].split(". ")[0].strip().rstrip(".")
                if 12 <= len(first) <= 120:
                    tease = first + "."
                break

        out.append({"date": d.name, "title": str(title), "tease": tease,
                    "hook": str(copy.get("hook") or copy.get("subtitle") or ""),
                    "story": str(copy.get("story") or ""),
                    "slides": len(files), "files": files, "missing": missing,
                    "prose": prose, "claims": claims, "slide_claims": _slide_claim_ids(planned),
                    "cover": files[0]})
    return out


def article_title(copy: dict) -> str:
    """Read the headline from the same authored copy the cover actually displays.

    Recent manifests derive their copy from the render and store the hook on slide one.
    The old top-level-only lookup turned those real headlines into directory dates.
    """
    for key in ("document_title", "title"):
        value = copy.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    slides = sorted(normalise_slide_keys(copy.get("slides")), key=lambda row: row[0])
    first = slides[0][1] if slides else {}
    if isinstance(first, dict):
        for key in ("title", "headline", "hook", "s1"):
            value = first.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
    raise ValueError("A published article needs an authored headline on its cover or manifest")


def normalise_slide_keys(planned) -> list:
    """(order, slide) pairs, from either shape a run writes."""
    if isinstance(planned, dict):
        out = []
        for k, v in planned.items():
            m = re.search(r"(\d+)", str(k))
            out.append((int(m.group(1)) if m else 0, v))
        return out
    if isinstance(planned, list):
        return list(enumerate(planned, start=1))
    return []


# Machinery, never reader copy. Kept in step with copy_sync_check's list by intent: this one
# only has to avoid printing citations and drawing instructions as prose.
_SLIDE_META = frozenset({"claims", "claim_id", "claim_ids", "cid", "n", "slide", "index", "id",
                         "technique", "file", "path", "art", "palette", "notes", "todo"})


def _is_quotation(said: str, claims: list) -> bool:
    """Is this slide string a SOURCE'S OWN WORDS, checked against the run's own claims file.

    THIS USED TO BE `said.startswith('"')`, AND THE PUNCTUATION MARK WAS THE WHOLE TEST.

    House style governs this project's prose and stops at the quotation mark, which is why the
    article page sets a quotation in `<blockquote>` and why `house_style_check` exempts that
    element. Both halves of that are right. What was wrong was HOW a quotation got recognised:
    a deck whose design attributes a quote with a plate and an attribution line rather than with
    quotation marks handed the article page a verbatim sentence wearing no mark, and the page
    published the Public Utility Commission's own sentence as a paragraph this project wrote.

    On 2026-08-28 that put three violations on the board at once, in copy nobody here composed:
    a bare "September 17" against the ordinal rule, a 32 word sentence and a 39 word sentence
    against the backstop. The gate was correct every time and the sentences were unfixable,
    because rewriting them would have been falsifying a quotation.

    **The three it caught were the tip.** Every verbatim dek in that deck arrived unmarked. The
    others passed only because they happened to be short and carried no bare date, so the same
    defect was shipping in silence on the frames that did not trip a rule. Rebuilding the site
    with this fix changes four already-published article pages, 2026-08-20, 08-22, 08-25 and
    08-26, which is the measure of how long it had been live.

    So the test is no longer a mark on the string. `claims.json` holds the quote each fact was
    checked against, the deck may print a source's words only from there, and a string that
    appears inside a claim's quote IS that source's words no matter how the frame dressed it.
    Derived from the fetched source rather than declared by whoever typed the slide, which is
    the same standard every number on this site is held to. A leading quotation mark still
    counts, because a deck that does mark its quotes is not made a liar by this, and a short
    string is excluded so a label is never mistaken for a quotation.
    """
    if said.startswith('"'):
        return True
    body = said.strip().rstrip(".").casefold()
    if len(body) < 24:                    # too short to identify anything. a label, not a quote.
        return False
    return any(body in " ".join(str(c.get("quote") or "").split()).casefold()
               for c in claims)


def _slide_strings(node) -> list:
    """Every display string on one slide, flattened, IN ORDER AND WITHOUT REPEATS.

    THE TRANSCRIPT PUBLISHED EVERY HEADLINE TWICE, found on carousel no. 26, 2026-09-16.

    A run's `copy.json` records a slide as `headline`, `body` and a `strings` list, and the list is
    the complete set of what the frame lays out, so it CONTAINS the headline and the body. That is
    the right shape for the record: `strings` is reconciled against the render's own text nodes,
    and `headline` and `body` are the named roles a reader of the record needs. It is the wrong
    shape to flatten naively, because this walks every non-metadata value and the same sentence
    arrives twice.

    On that deck 21 lines came out doubled, including the opening, which the page also spends as
    its own meta description. A screen reader read the deck's first sentence three times.

    DEDUPED ON THE SQUASHED FORM rather than the literal one, so a string differing only in
    whitespace is still one string, and FIRST WINS so the named role keeps its position in the
    reading order. This is a property of any record that names roles and also lists everything, so
    it is fixed here rather than by asking each run to keep its own copy.json thin.
    """
    out, seen = [], set()

    def walk(n):
        if isinstance(n, str):
            if n.strip():
                key = " ".join(n.split()).casefold()
                if key not in seen:
                    seen.add(key)
                    out.append(n)
        elif isinstance(n, list):
            for x in n:
                walk(x)
        elif isinstance(n, dict):
            for k, v in n.items():
                if k not in _SLIDE_META:
                    walk(v)

    walk(node)
    return out


# The provenance stamp the design prints beside a sourced figure. It belongs on the slide and
# reads as debris in running text, and the claim it names is published in full further down the
# page with its source attached.
# THE ID MUST CARRY A DIGIT (2026-10-07, Codex on PR 408). Any word after "claims" used to count
# as an id, so slide 2 of no. 45, "Its home page claims the first known at-sea rescue", reached
# the article's alt text as "Its home page  first known". Every id this project prints, c24 or
# tx-2026-0101-c3, has a digit in it, and an English word after "claims" does not.
_CLAIM_STAMP = re.compile(
    r"\bCLAIMS?\s+[A-Za-z_.-]*\d[A-Za-z0-9_.-]*\s*\.?(\s*(QUOTED\s+VERBATIM|COMPUTED|MEASURED|MODELED)\s*\.?)?",
    re.IGNORECASE)

# THE BARE TRAILING ID, found on carousel no. 26, 2026-09-16. A frame's attribution furniture ends
# in the id alone rather than in the word `claim`, so the stamp above could not see it and the
# public article printed `FROM THE HEADLINE OF THE UNIVERSITY'S OWN RELEASE SEPTEMBER 10TH, 2026
# c1.` to a reader and to a screen reader.
#
# ANCHORED AT THE END and requiring the `c<digits>` shape, so it takes a stamp and never a word.
# `c1` at the end of an attribution line is provenance; nothing this project writes as prose ends
# in a bare letter-and-number token, and a sentence that did would keep it, because the pattern
# also demands the run of ids be the last thing on the line.
_TRAILING_CLAIM_IDS = re.compile(r"(?:\s+|^)(?:[ac]\d{1,3})(?:\s+[ac]\d{1,3})*\s*\.?\s*$",
                                 re.IGNORECASE)


def _continues(head: str, tail: str, claims: list) -> bool:
    """Is `tail` the rest of the sentence `head` started, broken across two laid-out lines.

    FIVE TESTS, AND EVERY ONE OF THEM WAS EARNED BY A WRONG JOIN. A first pass asked only that
    the head carry no terminal stop and the tail open on a lowercase letter, and rebuilding the
    site with it stitched nonsense into nine article pages that had been merely incomplete:
    "Art of Thinking as the district states it as the district calls it optional" out of three
    separate labels, and a stat line welded to the quotation printed beneath it. Fabricating a
    sentence is a worse failure than dropping one, so the rule is narrow by construction.

      the head opens on a CAPITAL          a sentence starts somewhere, and a fragment that
                                           opens lowercase is a label in a column, not an opener
      the head is not TITLE CASE           "Why This Matters" opens on a capital and carries no
                                           stop, and welding the lowercase line under it makes
                                           a sentence nobody wrote. Sentence case is the
                                           doctrine's mark for body copy, so at least one word
                                           after the first has to be lowercase
      the head has no terminal stop        it is unfinished
      the head is not prose on its own     only an orphan is rescued, never two published lines
      the tail opens LOWERCASE             it is the continuation of something
      the tail ENDS on a stop              the two halves complete one sentence between them
      the tail is not a QUOTATION          a source's own words set under a label are two things
                                           the design deliberately put next to each other

    WHAT IS STILL POSSIBLE, stated rather than left for somebody to find. A sentence-cased
    label with a lowercase word in it, sitting immediately above a lowercase line that ends on
    a stop, would still be joined. No test on two flattened strings can rule that out, because
    `_slide_strings` has already thrown away which component each came from. The defence is
    that the joined text has to read as one sentence to survive `_reads_as_prose`, and that the
    gate in `house_style_check` reads the served page. If a wrong join ever ships, the fix is
    to carry component identity out of the render report rather than to add a seventh test here.
    """
    if not head or not tail:
        return False
    if not (head[:1].isalpha() and head[:1].isupper()):
        return False
    words = head.split()
    if len(words) > 1 and all(w[:1].isupper() or not w[:1].isalpha() for w in words[1:]):
        return False
    if head.rstrip("\"'”’)]").endswith((".", "?", "!")):
        return False
    if _reads_as_prose(head):
        return False
    if len(head.split()) < 3 or len(tail.split()) < 2:
        return False
    if not (tail[:1].isalpha() and tail[:1].islower()):
        return False
    if not tail.rstrip("\"'”’)]").endswith((".", "?", "!")):
        return False
    return not _is_quotation(tail, claims)


def _join_wrapped(strings: list, claims: list | None = None) -> list:
    """Rejoin a sentence the LAYOUT broke into two text nodes, before anything reads it.

    THE ARTICLE PAGE PUBLISHED HALF SENTENCES, and the half it published was the tail. Slide 7
    of deck 20 set two sentences flush left across two lines each, which reaches `copy.json` as
    four separate strings: "The rules a reader is judged by", "are themselves being rewritten.",
    "The Cybercab is carrying riders", "while that is still unfinished." `_reads_as_prose` then
    did exactly what it was written to do. It dropped each opener, which carries no terminal
    punctuation and so reads as a label, and it kept each continuation, which ends in a full
    stop and so reads as a sentence. The transcript went live saying "are themselves being
    rewritten." with nothing to say what was.

    The shape is GATE_LESSONS' oldest: a test that is right about the string in front of it and
    blind to the fact that the string is half of something. The cure is not a cleverer prose
    test, because no test on one fragment can see the other. It is to put the sentence back
    together first, which is a decision about the SEQUENCE and belongs here rather than there.

    Conservative on purpose, and `_continues` states each test and the wrong join that bought
    it. Across the ten decks published to this date the rule fires four times, on four sentences
    a reader would recognise, and leaves the other thirty-four adjacent pairs alone.
    """
    claims = claims or []
    out: list = []
    for raw in strings:
        s = " ".join(str(raw).split())
        if not s:
            continue
        if out and (_continues(out[-1], s, claims) or _continues_citation(out[-1], s)):
            out[-1] = out[-1] + " " + s
        else:
            out.append(s)
    return out


# THE CITATION SPLIT FROM ITS OWN NUMBER, found on carousel no. 26, 2026-09-16, and it cost the
# deck its central distinction on the public page.
#
# Frame 7 sets a footnote ending "…under Grant No." and the grant number beneath it, as the design
# deliberately does, so they reach copy.json as two strings. `_continues` will not join them and
# is right not to: the head ends on a full stop, the tail is one token, and the tail opens on a
# digit, which are three of the six tests it earned the hard way. `_reads_as_prose` then dropped
# the bare identifier for looking like furniture.
#
# What published was "…funded by the U.S. Department of Justice under Grant No." followed straight
# by the NSF blockquote "FY 2026 = $749,999.00". A reader takes the money for the Justice grant,
# which is THE ONE INFERENCE this deck's claims file flatly refutes and the whole frame was built
# to prevent. The deck was right, the transcript was wrong, and nothing on the page said so.
#
# Kept as its own rule rather than by loosening `_continues`, because every test in that function
# was bought by a wrong join. This one cannot join running prose: it demands the head END on an
# explicit number word and the tail be a SINGLE token carrying a digit and no lowercase letters,
# which is a citation's shape and not a sentence's.
_CITES_A_NUMBER = re.compile(r"\b(?:grant|award|docket|case|no|number)\s*\.?\s*(?:no\.?)?\s*$",
                             re.IGNORECASE)
_BARE_IDENTIFIER = re.compile(r"^[A-Z0-9][A-Z0-9\-/.]*\d[A-Z0-9\-/.]*\.?$")


def _continues_citation(head: str, tail: str) -> bool:
    """Is `tail` the identifier the sentence `head` just promised and did not print."""
    if not head or not tail:
        return False
    if not _CITES_A_NUMBER.search(head.rstrip("\"'”’)]")):
        return False
    return len(tail.split()) == 1 and bool(_BARE_IDENTIFIER.match(tail))


# A block the design set in lowercase ON PURPOSE, which announces itself by restarting in
# lowercase after its own full stop: "…are one printed sentence. the council called it…". Two
# published decks write their footnote blocks this way, and they are running prose, complete and
# readable. One fragment is not the same thing as a style, and this is what tells them apart.
_LOWER_RESTART = re.compile(r"[.!?][\"'”’)\]]?\s+[a-z]")
# A NAME THAT IS SPELLED WITH A SMALL FIRST LETTER, and this record is full of them. xAI is a
# party to filings here, and iPhone and eBay are the same shape. "xAI filed an application." is
# a complete sentence with its subject present, and reading its first character as proof of a
# missing subject would reject accurate copy. A continuation never looks like this: the mark is
# a capital INSIDE the first word.
_LOWER_NAME = re.compile(r"^[a-z][a-z]{0,3}[A-Z]")


def _reads_as_prose(text: str, claims: list | None = None) -> bool:
    """Whether a slide string belongs in the story, as opposed to on the slide.

    THREE TESTS, AND THE CASE ONE IS DOING THE REAL WORK. A first pass used length and terminal
    punctuation alone, which is enough to sort a label from a sentence but not enough to sort a
    TAG from one: "SITE PLAN NOT PUBLIC." is four words ending in a full stop. The design
    doctrine sets tags, kickers and labels in capitals and writes body prose in sentence case,
    so the case is the signal, and it is the design's own signal rather than one invented here.

    THE THIRD TEST IS THE OTHER END OF THE SAME SIGNAL, and the length shortcut was letting a
    long label through it. A string that OPENS on a lowercase letter is a continuation or a
    caption, never the start of a sentence, and "compounds screened in one drug discovery
    project, in about a week" was published as a paragraph of its own for a fortnight on the
    strength of being 64 characters long. So an opener in lowercase has to earn it, by ending
    on a stop or by being lowercase throughout as a setting rather than by accident.

    A QUOTATION IS EXEMPT, which is why this needs the claims. A source's own words are lifted
    mid sentence all the time, they are set as a blockquote rather than as this project's prose,
    and half the quotations on the published decks open lowercase.
    """
    t = _CLAIM_STAMP.sub(" ", " ".join(str(text).split())).strip()
    if (claims is not None and t[:1].isalpha() and t[:1].islower()
            and not _LOWER_NAME.match(t)
            and not t.rstrip("\"'”’)]").endswith((".", "?", "!"))
            and not _LOWER_RESTART.search(t)
            and not _is_quotation(text, claims)):
        return False
    if not t:
        return False
    letters = [ch for ch in t if ch.isalpha()]
    if letters and all(ch.isupper() for ch in letters):
        return False
    if len(t) >= 60:
        return True
    return len(t.split()) >= 4 and t.rstrip().endswith((".", "?", "!"))


def js_feed_date() -> str:
    """The house date, in JavaScript, for the two surfaces that render the feed client side.

    ONE COPY, BECAUSE THERE WERE TWO AND ONE OF THEM WAS WRONG. The front page and the videos
    page both take a `date` out of `videos.json` and both have to print it in the house form,
    which is the ordinal, month first. `toLocaleDateString` has no ordinal, so each page wrote
    its own line, and the front page's said "August 18, 2026" for as long as the feed existed.

    Nothing caught it, and this is worth naming because it is the third instance of the shape.
    `house_style_check` reads rendered pages, this text is assembled in the reader's browser
    from a file the build does not own, and a rule enforced on the served HTML cannot see a
    string that does not exist until somebody loads the page. The cure is not a cleverer gate.
    It is one function, so there is only one place for the rule to be.

    Returns an expression-free block defining `fmtFeedDate`.
    """
    return """
  /* The house form is the ordinal, month first. toLocaleDateString has no ordinal, so the
     suffix is derived from the number rather than looked up in a table. */
  var ordDay=function(n){var t=n%100;
    if(t>=11&&t<=13)return n+'th';
    return n+({1:'st',2:'nd',3:'rd'}[n%10]||'th');};
  var fmtFeedDate=function(d){try{
    var dt=new Date(d+'T12:00:00');
    return dt.toLocaleDateString('en-US',{month:'long'})+' '+ordDay(dt.getDate())+', '+
      dt.getFullYear();
  }catch(err){return d}};
"""


def video_feed() -> dict:
    """The Dispatch feed, or an empty one.

    `docs/videos/videos.json` is written by the publish step in `TexasAIDispatch` and by
    nothing here. It legitimately does not exist until the first video ships, so an absent
    feed is zero videos and never an error. Counted at every build, which means the number
    is right as of the last rebuild and the front page re-reads it live for the rest.
    """
    try:
        d = json.loads((REPO_ROOT / "docs" / "videos" / "videos.json").read_text("utf-8"))
        return d if isinstance(d, dict) else {"videos": d}
    except Exception:                                                # noqa: BLE001
        return {}


def video_media_url(feed: dict, value: str) -> str:
    """Resolve one media path against the feed's declared base.

    The page, VideoObject graph and video sitemap all publish these addresses. One resolver
    keeps the three surfaces from disagreeing when Dispatch changes hosts or switches from
    root relative paths to absolute ones.
    """
    value = str(value or "")
    if re.match(r"^https?://", value):
        return value
    base = str(feed.get("media_base") or "").rstrip("/")
    return f"{base}/{value.lstrip('/')}" if base and value else value


def video_description(video: dict) -> str:
    """A concise crawl description from fields the Dispatch manifest actually carries.

    The full caption belongs over the film. Search descriptions need a shorter sentence and
    cannot inherit a long caption's punctuation or spelling unchecked. This names the film and
    its Texas location without inventing a second account of what happens in it.
    """
    title = " ".join(str(video.get("title") or "Texas AI film").split()).rstrip(".!?")
    county = " ".join(str(video.get("county") or "").split())
    where = f" from {county} County" if county else ""
    return f"{title}. A sourced Texas AI Docket film{where}."


def video_count() -> int:
    return len([v for v in (video_feed().get("videos") or []) if v])


# --------------------------------------------------------------------------- pages
def telemetry(today: str) -> str:
    """The headline is committed data, selected by the separate news cron."""
    return news_headlines.markup(today)



def topic_label(topic: str) -> str:
    """The reader-facing name of a topic, derived from its slug and never typed twice.

    A slug is a filing convention. `DEFENSE-AND-FEDERAL` shouted in monospace is what a
    database looks like, not what a record reads like, and it was the label on the record
    page's filter row for as long as that row existed. The slug stays the identifier
    everywhere it is one, in the URL, the ledger and the ask engine's vocabulary, and this
    is the only place it becomes English.

    THE COMMA IS A RULE, NOT AN EXCEPTION FOR ONE SLUG. `land-water-and-permitting` is a list
    of three and reads wrong without it. `power-and-the-grid` is a list of two and reads wrong
    with it. What separates them is how many items sit before the "and", so that is what is
    counted: two or more means a serial list, and a serial list takes a comma between every
    item but the last pair. A hand-written label for the one awkward slug would be the same
    string typed in two places, which is how a URL and a heading drift apart.
    """
    words = topic.split("-")
    if "and" in words:
        i = words.index("and")
        head, tail = words[:i], words[i + 1:]
        if len(head) >= 2:
            phrase = ", ".join(head) + " and " + " ".join(tail)
            return phrase[0].upper() + phrase[1:]
    return topic.replace("-", " ").capitalize()


# WHAT schema.py NEEDS FROM HERE, assembled once. It is built at this point in the file rather
# than at the top because it closes over the three label functions above, and it passes them
# rather than letting that module reimplement them: each label is a house rule with a written
# reason, and a second copy is how a URL and a heading drift apart.
SCHEMA_CTX = schema.Ctx(site_url=SITE_URL, site_name=SITE_NAME, topic_label=topic_label,
                        room_label=room_label, ordinal=ordinal, same_as=SAME_AS,
                        linked_pages=[h for h, _t in FOOTNAV])

def _place_slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def _place_facts() -> dict:
    """The two figures the place pages state about Texas itself, COMPUTED.

    The first draft of this page typed "121 of 254" into prose, which is exactly the
    thing `CLAUDE.md` forbids and exactly the thing nobody caught, because the numeral
    gate had never been run over a docket page. Both come out of the gazetteer now, so
    a redelineation changes the sentence rather than dating it.
    """
    doc = json.loads((REPO_ROOT / "assets" / "geo" / "tx-places.json").read_text("utf-8"))
    counties = [p for p in doc["places"] if p.get("kind") == "county"]
    return {
        "counties": len(counties),
        "in_a_metro": sum(1 for c in counties if c.get("metro")),
        "outside_any_metro": sum(1 for c in counties if not c.get("metro")),
    }


def _made_at() -> str:
    """The footer coordinate, read from the gazetteer rather than typed.

    ROUNDING IS A COMPUTATION WITH A STATED RULE, per `CLAUDE.md`, so the rule is here:
    degrees are truncated and the remaining fraction is rounded to the nearest whole
    minute. Seconds are dropped because a centroid is not accurate to a second and
    printing one would claim a precision the source does not carry.
    """
    doc = json.loads((REPO_ROOT / "assets" / "geo" / "tx-places.json").read_text("utf-8"))
    tr = next(p for p in doc["places"] if p.get("id") == "county-travis")

    def dm(v: float, pos: str, neg: str) -> tuple:
        d, m = int(abs(v)), round((abs(v) - int(abs(v))) * 60)
        if m == 60:                                    # 30.9999 must read 31°0', not 30°60'
            d, m = d + 1, 0
        return d, m, (pos if v >= 0 else neg)

    lat, lon = dm(tr["lat"], "N", "S"), dm(tr["lon"], "E", "W")
    return f"{lat[0]}°{lat[1]}'{lat[2]} {lon[0]}°{lon[1]}'{lon[2]}"


def _made_at_numerals() -> tuple:
    """The four figures `_made_at` prints, for the authorised set. Same call, same values."""
    return tuple(re.findall(r"\d+", _made_at()))



def all_places(items: list, today: str) -> list:
    """Every place that gets a page: touched metros, then every touched county."""
    proj = dk.project(items, today)
    out = []
    for mid, m in proj["by_metro"].items():
        out.append({**m, "kind": "metro"})

    # A COUNTY PAGE MUST KEEP ITS GAZETTEER ASSIGNMENT. The page list used to rebuild each
    # county from only its docket ids, discarding the `metro` field in tx-places.json. The
    # renderer therefore had no way to distinguish Travis County, which is in the Austin
    # metropolitan area, from Loving County, which genuinely is outside every CBSA. Forty of
    # the fifty-nine published county pages consequently stated the opposite of the same
    # gazetteer this build had read. Carry the resolved CBSA record with the page instead of
    # making the renderer derive or remember a second geography.
    gazetteer = json.loads(
        (REPO_ROOT / "assets" / "geo" / "tx-places.json").read_text("utf-8"))
    counties = {p["name"]: p for p in gazetteer["places"]
                if p.get("kind") == "county"}
    metros = {p["code"]: p for p in gazetteer["places"]
              if p.get("kind") == "cbsa"}
    by_county = {}
    for it in items:
        for c in (it.get("geography") or {}).get("counties") or []:
            by_county.setdefault(c, []).append(it["id"])
    # EVERY TOUCHED COUNTY, not only the ones in no metro. The map is the way into this now
    # and a reader clicking Taylor wants Taylor, not the Abilene area that contains it. A
    # county page that only existed for the unmetroed half would leave two thirds of the lit
    # counties on the map pointing at nothing.
    for c in sorted(by_county):
        county = counties[c]       # docket_build already refuses an unresolved county
        membership = county.get("metro")
        metro = metros[membership["cbsa"]] if membership else None
        out.append({"id": f"county-{_place_slug(c)}", "kind": "county", "name": c,
                    "full_name": f"{c} County", "counties": [c],
                    "touched_counties": [c], "items": by_county.get(c, []),
                    "metro": metro})
    return out



def _host_slug(host: str) -> str:
    """A publisher's own page path, derived from its host and from nothing else.

    NOT A TITLE SLUG. A source title is the document's words and changes when the publisher
    retitles a page, and a URL that moves loses whatever rank it had. The host is the one part
    of a citation that is stable for as long as the publisher exists, so it is what the address
    is built from. `interchange.puc.texas.gov` becomes `interchange-puc-texas-gov`, which is
    ugly and permanent, and permanent is the half that matters for an address.
    """
    return re.sub(r"[^a-z0-9]+", "-", host.lower()).strip("-")



# Files this build must preserve rather than produce. Externally owned, listed rather than
# pattern-matched so adding one is a deliberate act with a name attached.
CARRY_THROUGH = (Path("videos") / "videos.json",)



@dataclass
class BuildContext:
    """Mutable state shared by the single orchestrator and every page family.

    Renderers return bytes or text; this context is the only path that writes them. Keeping the
    numeral allowlist and revision inventory here makes those release gates independent of which
    module owns a page renderer.
    """

    out: Path
    today: str
    items: list
    runs: list
    authorised: set
    by_item: dict[str, set]
    written: list[str] = field(default_factory=list)
    unauthorised: list[str] = field(default_factory=list)
    broken: list[str] = field(default_factory=list)
    connect_seen: set[str] = field(default_factory=set)
    pages: dict[str, tuple[str, set]] = field(default_factory=dict)

    def write(self, path: str, text: str, extra: set | None = None) -> None:
        """Write one output and apply the page-scoped numeral gate."""
        target = self.out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        self.written.append(path)
        if path.endswith(".html"):
            allowed = extra or set()
            self.pages[path] = (text, allowed)
            stray = numeral_lint.scan(text, self.authorised | allowed)
            if stray:
                self.unauthorised.append(f"{path}: {', '.join(stray[:8])}")

    def listed(self, subset: list) -> set:
        """Return the numeral union for exactly the listed docket items."""
        return (set().union(*(self.by_item[item["id"]] for item in subset))
                if subset else set())


__all__ = [name for name in globals() if not name.startswith("__")]


def _slide_claim_ids(planned) -> list:
    """The claim ids the visual edition itself cites, read off each slide's own `claims` list or
    its source line. The article's evidence list and its JSON-LD citations are built from these
    and from the edition's own paragraphs, so a run's unrelated record claims (another item's
    reverification, say) are never published as support for an article that never uses them."""
    out = []
    slides = planned.values() if isinstance(planned, dict) else (planned if isinstance(planned, list) else [])
    for slide in slides:
        if not isinstance(slide, dict):
            continue
        for ref in list(slide.get("claims") or []) + re.findall(r"\bc\d+\b", str(slide.get("cite") or "")):
            if isinstance(ref, str) and ref not in out:
                out.append(ref)
    return out
