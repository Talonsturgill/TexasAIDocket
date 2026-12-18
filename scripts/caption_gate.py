#!/usr/bin/env python3
"""The one caption gate every Texas AI Docket post passes, before it goes out and after it lands.

WHY THIS FILE EXISTS (owner, December 6th, 2026). Twice in one day the owner found a Texas post
breaking a rule the owner had already given: LinkedIn posts that carried only the headline, then a
"Sources are ..." line in the LinkedIn body when the owner had said sources go in the first comment. The
rules lived in prompts and notes, and nothing in code held a post to them at the moment it was
sent. His words: "if I have rules and I give them to you and you put them in your notes and in your
instructions, then why the fuck would you not put them in the code?"

So the rules live here, once, and three callers use this one copy:

1. `upload_post_rest.build()` in this repository and in TexasAIDispatch calls `gate_fields()` on
   the exact fields it is about to send. Every lane that publishes through the helper (the deck,
   the deck Reel, the daily film, the velocity lane, the weekly roundup, the X series) passes it.
   A rule that can be repaired without changing what the post says is repaired in place (a
   sources line moves to the first comment, a dash becomes a full stop, a short opening paragraph
   on LinkedIn joins the next one). Anything left is a blocker: the helper exits 2 and sends
   nothing, so the run rewrites that copy and tries again. Nothing passes silently.
2. `python3 scripts/caption_gate.py args <file.json>` checks a one-off publish written in the
   Upload-Post MCP shape (`title`, `description`, `platformOptions`) before it is sent, and
   `--write` saves the repaired arguments.
3. `python3 scripts/caption_gate.py audit` reads every Texas post back from Upload-Post history
   after a publish run, judges the text that actually went out, and with `--fix` edits the ones
   that break a rule on the platforms that allow an edit (LinkedIn, Facebook, YouTube, Telegram).
   Instagram, TikTok, Threads, Bluesky, Pinterest and free-plan X can't be edited, which is why
   the gate before publishing is the one that has to hold.

TexasAIDispatch carries this file byte for byte. Change both copies in the same change.
"""
import argparse
import json
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

PROFILE = 'default'
LINKEDIN_PAGE = '78748279'
EDITABLE = {'linkedin', 'facebook', 'youtube', 'telegram'}  # X edits need X Premium
LINK_COMMENT = {'linkedin', 'facebook', 'instagram', 'tiktok'}  # sources move to the first comment
SOURCES_ALLOWED = {'youtube'}  # a YouTube description is where viewers look for sources
DROPPED = {'threads': 'Texas posts nothing to Threads (owner, December 5th, 2026)'}

# Where Upload-Post takes each platform's post body from, first field present wins. Photo posts on
# LinkedIn, Facebook and Telegram read `description`, not the title (December 6th, 2026: five
# posts went out with only the headline because the body sat in a title field).
BODY_KEYS = {
    'linkedin': ('linkedin_description', 'description', 'title'),
    'facebook': ('facebook_description', 'description', 'title'),
    'instagram': ('description', 'title'),
    'tiktok': ('tiktok_description', 'title'),
    'youtube': ('youtube_description',),
    'x': ('title',),
    'threads': ('title',),
    'bluesky': ('title',),
    'telegram': ('title',),
    'discord': ('title',),
    'pinterest': ('pinterest_description', 'description', 'title'),
}
# The shortest body that is a post rather than a headline. LinkedIn's is the owner's: a caption
# there is a full post, never a headline and never the X copy.
FLOOR = {'linkedin': 400, 'facebook': 150, 'telegram': 150, 'instagram': 150, 'bluesky': 80,
         'tiktok': 60}
LINKEDIN_OPENING = 250  # the first 250+ characters read as one paragraph, above the fold
# The longest body each platform takes. Upload-Post refuses a Pinterest description over 500
# characters ("is too long (constraint: maxLength=500)"), which cost velocity post 3 of December
# 9th, 2026 its pin: the helper allowed 800, so the copy passed every check here and failed there.
# A body over its limit is shortened by `fit` before it leaves, whole sentences at a time.
BODY_LIMIT = {'pinterest': 500}
# A sentence that qualifies the story (who says so, what is not known, what is only claimed).
# `fit` never drops one, so shortening never turns a hedged report into a bare claim.
CAVEAT = re.compile(r"\b(?:not|no|never|none|neither|nor|without|unnamed|unverified|only|own|claims?|"
                    r"claimed|alleg\w*|estimat\w*|according|account|unclear|unknown|yet|baseline)\b|n't\b", re.I)
SENTENCE_END = re.compile(r'[.!?]["\u201d\u2019)]*(\s+)(?=["\u201c]?[A-Z0-9])')

# Owner and growth rules added December 7th, 2026 (growth review, findings 08-marketing section 1.5).
#
# Instagram cuts a feed caption off at about 125 characters behind "more", so the opening sentence
# has to finish inside them or the hook reads as a fragment.
INSTAGRAM_OPENING = 125
# Hashtags per post. X, Bluesky and Telegram are the routine's "zero or one hashtag, never a tag
# stack" and Pinterest is its "No hashtags". LinkedIn is config/brand.yaml
# `linkedin_post.hashtags_exactly` (3, "at the very end"), which the self-test holds this number to
# so the two never disagree. Instagram, TikTok and YouTube take a short, specific set, and Facebook
# does not surface posts by hashtag, so one is plenty there. Extra tags on a tag-only line are
# dropped and extra inline tags lose their # sign, which changes no word of the post. Anything
# still over the cap is refused.
HASHTAG_CAP = {'x': 1, 'bluesky': 1, 'telegram': 1, 'pinterest': 0, 'threads': 0, 'linkedin': 3,
               'instagram': 3, 'tiktok': 3, 'youtube': 3, 'facebook': 1}
# LinkedIn's tags go at the very end (brand.yaml), never inside a sentence.
TAGS_AT_END = {'linkedin'}
# "No question as a hook" on X, Bluesky, Pinterest and Telegram (prompts/daily_routine.md, the X
# rules and the rules for all five). Meta, TikTok and YouTube may open on the film's own question.
NO_QUESTION_HOOK = {'x', 'bluesky', 'telegram', 'pinterest'}
HASHTAG = re.compile(r'(?<![\w&#/])#[A-Za-z][A-Za-z0-9_]*')

DASHES = re.compile(r'\s*[—–‒―]\s*')
SEMICOLON = re.compile(r'\s*;\s*')
COLON = re.compile(r'(?<!\d)\s*:(?!\d)\s*')
# No platform renders Markdown in a caption: a writer's **bold** shows its asterisks, and Telegram's
# own <b> head wrapped them twice on velocity-2026-12-17-1 and -3 (December 16th, 2026).
MARKDOWN_EMPHASIS = re.compile(r'\*\*|__')
URL = re.compile(r'(?:https?://|www\.)\S+|(?<![\w@./-])(?:[a-z0-9-]+\.)+(?:com|org|net|gov|edu|io|ai|co|us|news)(?:/\S*)?(?![\w-])', re.I)
MENTION = re.compile(r'@\[([^\]\n]+)\]\(urn:li:[a-z]+:\d+\)')
ENTITY = re.compile(r'&(?:#\d+|#x[0-9a-f]+|[a-z]+);', re.I)  # Telegram's escaped &amp; &lt; &gt;
HTML_TAG = re.compile(r'</?(?:b|i|u|s|em|strong|code|pre|a)(?:\s[^>]*)?>', re.I)
QUOTED = re.compile(r'"[^"\n]{1,400}"|“[^”\n]{1,400}”')
CLOCK = re.compile(r'\b\d{1,2}:\d{2}\b')
EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍⃣←-⇿⌀-⏿]')
# A sources line, not a story sentence that starts with the word ("Sources close to the board say").
SOURCE_LINE = re.compile(
    r'^\s*(?:(?:sources?|citations?|references?)\s+(?:is|are|include|includes)\b'
    r'|(?:sources?|sourcing|citations?|references?)\s*[:.,\-\u2013\u2014]'
    r'|sourced\s+(?:from|by)\b|source\s+(?=(?-i:[A-Z0-9]))|sources?\s*$)', re.I)
# A closing sources sentence: "Sources are the ..." or a bare tag such as "Source. Harmattan AI" or
# "Source: Texas Tribune" at the end of a paragraph (December 8th, 2026: the tag form slipped through).
SOURCE_SENTENCE = re.compile(r'(?:(?<=[.!?])|^)\s*(?:Sources?\s+(?:is|are|include|includes)\b|Sources?\s*[.:]\s+[A-Z])'
                             r'[^\n]*$', re.M)
FOLLOW_LINE = re.compile(
    r'^\s*(?:(?:follow|subscribe)\b[^.!?]*\b(?:every\s*day|daily|each\s+day)\b'
    r'|.*\b(?:story|stories)\s+(?:every\s*day|daily|each\s+day)\b).*$', re.I)
# The CC BY 4.0 credit for Kevin MacLeod tracks is a licence condition the owner keeps on every
# platform (December 3rd, 2026). Its wording, link and colon stay exactly as the music code writes them.
CREDIT_LINE = re.compile(r'kevin\s+macleod|incompetech|broke\s+for\s+free|loyalty\s+freak|creativecommons|creative\s+commons|licen[cs]ed\s+under|'
                         r'\bCC\s+BY\b|^\s*music\s*$', re.I)
LINKS_ALLOWED = {'youtube', 'pinterest', 'bluesky'}  # link cards and descriptions are how these work
# Telegram is where a reader taps through, so one line linking the full story on the site stays.
TELEGRAM_LINK_LINE = re.compile(r'^\s*(?:(?:<a [^>]*>)?Full record on the Texas AI Docket\b.*'
                                r'|(?:https?://)?(?:www\.)?texasaidocket\.com(?:/\S*)?)\s*$', re.I)
BANNED_WORDS = re.compile(r'\b(?:patterns?|gaps?|matters)\b', re.I)
NOT_THIS_THAT = re.compile(
    r"\b(?:it|this|that)(?:['’]s| is)\s+not\b[^.!?\n]*?[,;.]\s*(?:it|this|that)(?:['’]s| is)\b", re.I)
# Never tell readers how many people make this or that agents do the work (owner, December 5th,
# 2026: "This is one guy and a bunch of AI agents. That is a horrible thing to say publicly").
DISCLOSURE = re.compile('|'.join([
    r'\bone[- ](?:person|man|guy|woman)(?:[- ](?:team|army|newsroom|operation|shop|show))?\b',
    r'\b(?:solo|lone)[- ](?:founder|operator|reporter|journalist|editor|builder)\b',
    r'\bteam of (?:one|two|three|\d)\b',
    r'\b(?:our|my) (?:own )?(?:AI )?(?:agents?|bots?|automations?|pipelines?)\b',
    r'\b(?:written|reported|produced|run|made|built|published|edited|researched)(?: entirely| fully)?'
    r' by (?:AI|an AI|AI agents|agents|bots|automation|a bot)\b',
    r'\b(?:this|our) (?:publication|newsroom|desk|newsletter|feed|account|page|outlet|site)'
    r' (?:is|runs)(?: fully| entirely)? (?:automated|run by|written by|powered by|built by)\b',
    r'\bno humans?(?: in the loop| editors?| reporters?| writes?)\b',
    r'\b(?:fully |completely )?automated (?:publication|newsroom|news outlet|outlet)\b',
]), re.I)
# Gen Z slang (owner, December 5th, 2026: the voice is "subtle", never "some weird ass post trying to
# use like Gen Z slang"). Unmistakable slang only, the same list the sister brand's voice check uses.
# Ordinary words slang borrows (bet, fire, lit, ate, mid) and anything news copy uses plainly
# (slaying, ONG the utility) are left out, so a news caption is never failed for plain English.
SLANG = re.compile(
    r"\b(?:no cap|bussin|rizz|rizzler|it'?s giving|slay|lowkey|highkey|periodt|bestie|delulu|skibidi|"
    r"goated|sheesh|fr fr|on god|finna|deadass|yeet|sus|npc energy|main character energy|"
    r"understood the assignment|vibe check|cheugy|gyatt|fanum)\b", re.I)


def body_key(platform, fields):
    for key in BODY_KEYS.get(platform, ('title',)):
        if isinstance(fields.get(key), str) and fields[key].strip():
            return key
    return BODY_KEYS.get(platform, ('title',))[-1]


def without_credit(text):
    return '\n'.join(line for line in text.split('\n') if not CREDIT_LINE.search(line))


def prose(text):
    """The words a reader reads as our sentences: no credit, links, tags, quotes or clock times."""
    text = without_credit(text)
    text = MENTION.sub(r'\1', text)
    text = HTML_TAG.sub('', text)
    text = ENTITY.sub(' ', text)
    text = URL.sub(' ', text)
    text = QUOTED.sub(' ', text)
    return CLOCK.sub(' ', text)


def _capital_after(match_end, text):
    return text[:match_end] + text[match_end:match_end + 1].upper() + text[match_end + 1:]


def _full_stops(rx, text):
    """Replace each match with a full stop and open the next sentence with a capital."""
    out, last = [], 0
    for m in rx.finditer(text):
        before = text[last:m.start()]
        if not before.strip() and not out:
            out.append(before)
            last = m.end()
            continue
        out.append(before.rstrip(' .,') + '. ')
        last = m.end()
        rest = text[last:]
        if rest[:1].islower():
            text = text[:last] + rest[:1].upper() + rest[1:]
    out.append(text[last:])
    return ''.join(out)


def _outside_quotes(fn, text):
    """Apply fn to the text between quotations, URLs and mentions, never inside them."""
    keep = re.compile('|'.join(p.pattern for p in (QUOTED, URL, MENTION, HTML_TAG, ENTITY, CLOCK)), re.I)
    pieces, last = [], 0
    for m in keep.finditer(text):
        pieces.append(fn(text[last:m.start()]))
        pieces.append(m.group(0))
        last = m.end()
    pieces.append(fn(text[last:]))
    return ''.join(pieces)


def split_sources(text):
    """Take every sources line or closing sources sentence out of the text; return both parts."""
    kept, moved = [], []
    for line in text.split('\n'):
        if SOURCE_LINE.match(line):
            moved.append(line.strip())
            continue
        m = SOURCE_SENTENCE.search(line)
        if m and m.start() > 0:
            moved.append(m.group(0).strip())
            line = line[:m.start()].rstrip()
        kept.append(line)
    return '\n'.join(kept), moved


def _tidy(text):
    text = '\n'.join(line.rstrip() for line in text.split('\n'))
    text = re.sub(r'[ \t]{2,}', ' ', text)
    text = re.sub(r'[ \t]+([,.!?])', r'\1', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'\.(?:\s*\.)+', '.', text)
    return text.strip()


def sentences(text):
    """The text cut into whole sentences, each keeping the space after it, so they join back exactly."""
    pieces, last = [], 0
    for m in SENTENCE_END.finditer(text):
        pieces.append(text[last:m.end()])
        last = m.end()
    if last < len(text):
        pieces.append(text[last:])
    return pieces


def fit(text, limit, protect=None):
    """Shorten `text` to at most `limit` characters by dropping whole sentences, never cutting one.

    The first sentence is the hook and stays. A sentence that carries a caveat (CAVEAT) stays, so a
    hedged report never loses its hedge. A sentence matching `protect` stays while it is the only
    one that does (Pinterest needs the word Texas). The rest go from the end backward, the least
    load-bearing first. Returns the text unchanged when it already fits, and the shortest text
    those rules allow when it cannot be made to fit, which the length check then refuses."""
    text = (text or '').strip()
    if len(text) <= limit:
        return text
    pieces = sentences(text)
    keep = [True] * len(pieces)

    def joined():
        return _tidy(''.join(p for p, k in zip(pieces, keep) if k))

    for i in range(len(pieces) - 1, 0, -1):
        if len(joined()) <= limit:
            break
        if CAVEAT.search(pieces[i]):
            continue
        if protect is not None and protect.search(pieces[i]) and not any(
                protect.search(p) for j, (p, k) in enumerate(zip(pieces, keep)) if k and j != i):
            continue
        keep[i] = False
    return joined()


TEXAS = re.compile(r'\btexas\b', re.I)
FIT_PROTECT = {'pinterest': TEXAS}  # a pin's description must say Texas (upload_post_rest)


def linkedin_opening(text):
    """Join paragraphs until the first one runs past 250 characters (owner's fold rule)."""
    paras = re.split(r'\n\s*\n', text.strip())
    while len(paras) > 1 and len(paras[0].replace('\n', ' ')) < LINKEDIN_OPENING:
        first = paras[0].replace('\n', ' ').rstrip()
        if first and first[-1] not in '.!?"”':
            first += '.'
        paras[:2] = [first + ' ' + paras[1].replace('\n', ' ').lstrip()]
    paras[0] = paras[0].replace('\n', ' ')
    return '\n\n'.join(paras)


def opening_type(text):
    """'question' or 'statement' for a caption's first line.

    The same rule scripts/view_loop.py `tags_of` uses to score openings, so a caption the gate
    records as a question is the one the view loop counts as one."""
    first = (text or '').strip().split('\n')[0].strip()
    return 'question' if first.endswith('?') or re.search(r'\?\s', first[:120] + ' ') else 'statement'


def opening_sentence(text):
    """The caption's first sentence on its first line, with any markup taken out."""
    first = HTML_TAG.sub('', (text or '').strip().split('\n')[0]).strip()
    m = re.search(r'[.!?](?=["”’)]*\s|["”’)]*$)', first)
    return first[:m.end()] if m else first


def hashtags(text):
    """The hashtags a reader sees, never a link's fragment, an HTML entity or a credit line."""
    return HASHTAG.findall(MENTION.sub(' ', URL.sub(' ', without_credit(text or ''))))


def _is_tag_line(line):
    return bool(line.strip()) and not HASHTAG.sub('', line).strip()


def trim_hashtags(platform, text):
    """Hold the text to its platform's hashtag cap without changing a word of it."""
    cap = HASHTAG_CAP.get(platform)
    if cap is None or not HASHTAG.search(text):
        return text
    lines = text.split('\n')
    last_tag_line = max((i for i, line in enumerate(lines) if _is_tag_line(line)), default=-1)
    kept = 0
    out = []
    for i, line in enumerate(lines):
        tag_line = _is_tag_line(line)
        inline_banned = platform in TAGS_AT_END and not (tag_line and i == last_tag_line)

        def one(m, tag_line=tag_line, inline_banned=inline_banned):
            nonlocal kept
            if not inline_banned and kept < cap:
                kept += 1
                return m.group(0)
            return '' if tag_line else m.group(0)[1:]
        new = HASHTAG.sub(one, line) if '#' in line else line
        if tag_line and not new.strip():
            continue
        out.append(re.sub(r'[ \t]{2,}', ' ', new).rstrip() if tag_line else new)
    return '\n'.join(out)


def gate_record(platform, text):
    """What the gate records about a caption, for the view loop to score: its opening type,
    the length of its opening sentence and its hashtag count."""
    return {'platform': platform, 'opening': opening_type(text),
            'opening_chars': len(opening_sentence(text)), 'hashtags': len(hashtags(text))}


def repair(platform, text, *, body=True):
    """Fix what can be fixed without changing what the post says. Returns text, sources, fixes."""
    fixes, sources = [], []
    original = text
    credit = [line for line in text.split('\n') if CREDIT_LINE.search(line)]
    text = without_credit(text)
    if platform not in SOURCES_ALLOWED:
        text, sources = split_sources(text)
        if sources:
            fixes.append('moved the sources line out of the post text')
    lines = text.split('\n')
    kept = [line for line in lines if not (len(line.strip()) <= 90 and FOLLOW_LINE.match(line))]
    if len(kept) != len(lines):
        fixes.append('dropped a follow-for-daily line')
    text = '\n'.join(kept)
    if platform == 'telegram':
        link_lines = [line for line in text.split('\n') if TELEGRAM_LINK_LINE.match(line)]
        text = '\n'.join(line for line in text.split('\n') if not TELEGRAM_LINK_LINE.match(line))
    else:
        link_lines = []
    if platform not in LINKS_ALLOWED and URL.search(MENTION.sub('', text)):
        text = _outside_mentions(lambda s: URL.sub('', s), text)
        text = re.sub(r'\(\s*\)', '', text)
        fixes.append('took a link out of the post text')
    if EMOJI.search(text):
        text = EMOJI.sub('', text)
        fixes.append('dropped emoji')
    if MARKDOWN_EMPHASIS.search(prose(text)):
        text = _outside_urls(lambda s_: MARKDOWN_EMPHASIS.sub('', s_), text)
        fixes.append('dropped Markdown emphasis no platform renders')
    trimmed = trim_hashtags(platform, text)
    if trimmed != text:
        text = trimmed
        fixes.append('held the hashtags to ' + str(HASHTAG_CAP[platform]) + ' on ' + platform +
                     (', tags only at the end' if platform in TAGS_AT_END else ''))
    for rx, name in ((DASHES, 'dash'), (SEMICOLON, 'semicolon'), (COLON, 'colon')):
        if rx.search(prose(text)):
            text = _outside_quotes(lambda s, rx=rx: _full_stops(rx, s), text)
            fixes.append('rewrote each ' + name + ' as a full stop')
    if body and platform == 'linkedin':
        text = _tidy(text)
        opened = linkedin_opening(text)
        if opened != text:
            text = opened
            fixes.append('joined the opening so the first 250 characters read as one paragraph')
    if credit:
        text = text.rstrip() + '\n\n' + '\n'.join(credit)
    if link_lines:
        text = text.rstrip() + '\n\n' + '\n'.join(link_lines)
    text = _tidy(text)
    limit = BODY_LIMIT.get(platform) if body else None
    if limit and len(text) > limit:
        shorter = fit(text, limit, FIT_PROTECT.get(platform))
        if shorter != text:
            fixes.append('shortened from ' + str(len(text)) + ' to ' + str(len(shorter)) + ' characters by dropping '
                         'whole sentences (' + platform + ' takes ' + str(limit) + ')')
            text = shorter
    if text == _tidy(original):
        fixes = []
    return text, sources, fixes


def _outside_urls(fn, text):
    """Apply fn to every stretch of text that is not a link, so a link keeps its characters."""
    out, last = [], 0
    for m in URL.finditer(text):
        out.append(fn(text[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(fn(text[last:]))
    return ''.join(out)


def _outside_mentions(fn, text):
    pieces, last = [], 0
    for m in MENTION.finditer(text):
        pieces.append(fn(text[last:m.start()]))
        pieces.append(m.group(0))
        last = m.end()
    pieces.append(fn(text[last:]))
    return ''.join(pieces)


def problems(platform, text, *, body=True, headline='', x_text='', story=False, profile=PROFILE):
    """Every rule the text breaks. An empty list means it may go out."""
    if profile != PROFILE:
        return []
    found = []
    if platform in DROPPED:
        return [DROPPED[platform]]
    if not isinstance(text, str):
        return [platform + ' copy must be text']
    words = prose(text)
    if body and not story:
        floor = FLOOR.get(platform, 0)
        stripped = text.strip()
        if len(stripped) < floor:
            found.append(f'{platform} body is {len(stripped)} characters, a headline rather than a post '
                         f'(floor {floor})')
        elif platform in {'linkedin', 'facebook', 'telegram'} and x_text.strip() and stripped == x_text.strip():
            found.append(f'{platform} body is only the X copy')
        # A headline-only post is short, so the floor above refuses it. A body that repeats a long
        # title is the house convention for video posts (title and description carry the same post).
    limit = BODY_LIMIT.get(platform)
    if body and limit and len(text.strip()) > limit:
        found.append(f'{platform} body is over {limit} characters ({len(text.strip())}), the most {platform} takes')
    if platform not in SOURCES_ALLOWED and split_sources(text)[1]:
        found.append('a sources line is in the post text' +
                     (' (LinkedIn sources go only in the first comment)' if platform == 'linkedin' else ''))
    if any(len(line.strip()) <= 90 and FOLLOW_LINE.match(line) for line in text.split('\n')):
        found.append('a follow-for-daily line makes the publication read as an automation')
    link_text = '\n'.join(line for line in without_credit(text).split('\n')
                          if not (platform == 'telegram' and TELEGRAM_LINK_LINE.match(line)))
    if platform not in LINKS_ALLOWED and URL.search(MENTION.sub('', link_text)):
        found.append('a link or domain is in the post text')
    if DASHES.search(words):
        found.append('an em or en dash is in the text')
    if ';' in words:
        found.append('a semicolon is in the text')
    if COLON.search(words):
        found.append('a colon is in the text')
    if EMOJI.search(without_credit(text)):
        found.append('an emoji is in the text')
    if MARKDOWN_EMPHASIS.search(words):
        found.append('Markdown emphasis (** or __) is in the text, and no platform renders it')
    if BANNED_WORDS.search(words):
        found.append('a banned word (pattern, gap or matters) is in the text: ' +
                     BANNED_WORDS.search(words).group(0))
    if NOT_THIS_THAT.search(words):
        found.append('the "it is not X, it is Y" construction is in the text')
    hit = DISCLOSURE.search(words)
    if hit:
        found.append('the text tells readers about team size or the agent setup: ' + repr(hit.group(0)))
    slang = SLANG.search(words.replace('\u2019', "'"))
    if slang:
        found.append('Gen Z slang is in the text: ' + repr(slang.group(0)) + '; the voice stays subtle and plain')
    tags = hashtags(text)
    cap = HASHTAG_CAP.get(platform)
    if cap is not None and len(tags) > cap:
        found.append(f'{platform} allows {cap} hashtag{"" if cap == 1 else "s"} and the text carries '
                     f'{len(tags)} ({" ".join(tags)})')
    if platform in TAGS_AT_END and tags:
        lines = without_credit(text).split('\n')
        last = max((i for i, line in enumerate(lines) if _is_tag_line(line)), default=-1)
        if any(HASHTAG.search(MENTION.sub(' ', URL.sub(' ', line))) for i, line in enumerate(lines) if i != last):
            found.append(f'{platform} hashtags go together at the very end, never inside the post')
    if platform in NO_QUESTION_HOOK and opening_type(text) == 'question':
        found.append(f'{platform} copy opens on a question, and the hook there is the most concrete fact')
    if body and platform == 'instagram' and not story:
        opening = opening_sentence(text)
        if len(opening) > INSTAGRAM_OPENING:
            found.append(f'the Instagram opening sentence runs {len(opening)} characters, past the '
                         f'{INSTAGRAM_OPENING} Instagram shows before "more"')
    if body and platform == 'linkedin' and not story:
        paras = re.split(r'\n\s*\n', text.strip())
        if len(paras) > 1 and len(paras[0].replace('\n', ' ')) < LINKEDIN_OPENING:
            found.append('the LinkedIn opening breaks before 250 characters (first paragraph is '
                         f'{len(paras[0])})')
    return found


def _with_sources_comment(comment, sources):
    lines = [s if s.rstrip().endswith(('.', '!', '?')) else s.rstrip() + '.' for s in sources]
    block = ' '.join(lines)
    if not comment or not str(comment).strip():
        return block
    if block in comment:
        return comment
    return block + '\n\n' + str(comment).strip()


TEXT_FIELD = re.compile(r'^(?:title|description|caption|[a-z]+_(?:title|description|caption))$')


def gate_fields(platform, kind, placement, fields, *, user=PROFILE, allowed_comment=True,
                x_text='', record=None, strict=True):
    """Repair and check the outbound fields in place. Returns fixes; raises ValueError if blocked.

    `strict=False` is for a post the owner asked for directly (owner, December 8th, 2026: "my rules
    should never block... what I'm doing"). Every repair still runs, and what the gate would have
    refused comes back as a line starting 'not fixed: ' instead of a refusal.

    Pass a dict as `record` to get the gate's record of the body that goes out (its opening type,
    question or statement, its opening sentence's length and its hashtag count), which the caller
    keeps with the delivery so the view loop can score caption openings."""
    if user != PROFILE:
        return []
    if platform in DROPPED and strict:
        raise ValueError('caption gate: ' + DROPPED[platform])
    key = body_key(platform, fields)
    headline = fields.get('title', '') if key != 'title' else ''
    fixes, moved = [], []
    for name in sorted(k for k in fields if TEXT_FIELD.match(k) and isinstance(fields[k], str)):
        is_body = name == key
        if platform == 'youtube' and name == 'title':
            is_body = False
        new, sources, done = repair(platform, fields[name], body=is_body)
        if sources and not is_body and name == 'title' and key != 'title':
            sources = []  # a headline never carries sources; nothing to move
        moved += sources
        if done:
            fixes += [name + ': ' + d for d in done]
            fields[name] = new
    if moved:
        if allowed_comment and platform in LINK_COMMENT and placement == 'feed':
            fields['first_comment'] = _with_sources_comment(fields.get('first_comment'), dict.fromkeys(moved))
            fixes.append('first_comment: carries the sources')
    blockers = []
    # A TikTok video's caption travels as its title, which the film and Reel lanes keep short and
    # punchy, so the post floor holds only for photo posts, whose caption is tiktok_description.
    story = placement == 'story' or (platform == 'tiktok' and key == 'title')
    for name in sorted(k for k in fields if TEXT_FIELD.match(k) and isinstance(fields[k], str)):
        is_body = name == key and not (platform == 'youtube' and name == 'title')
        for p in problems(platform, fields[name], body=is_body, headline=headline,
                          x_text=x_text if is_body else '', story=story):
            blockers.append(name + ': ' + p)
    if isinstance(record, dict):
        record.update(gate_record(platform, fields.get(key) or ''))
    if blockers and strict:
        raise ValueError('caption gate refused the ' + platform + ' post. ' + '; '.join(blockers) +
                         '. Rewrite that copy and send it again')
    return fixes + ['not fixed: ' + b for b in blockers]


# ---------------------------------------------------------------- one-off posts, MCP shape
MCP_KEYS = {
    'linkedin': ('linkedinDescription', 'description', 'linkedinTitle', 'title'),
    'facebook': ('facebookDescription', 'description', 'facebookTitle', 'title'),
    'telegram': ('telegramDescription', 'description', 'telegramTitle', 'title'),
    'instagram': ('instagramTitle', 'description', 'title'),
    'tiktok': ('tiktokDescription', 'tiktokTitle', 'title'),
    'youtube': ('youtubeDescription', 'description'),
    'x': ('xTitle', 'title'),
    'bluesky': ('blueskyTitle', 'title'),
    'threads': ('threadsTitle', 'title'),
    'pinterest': ('pinterestDescription', 'description', 'title'),
    'discord': ('discordTitle', 'title'),
}


def check_args(args, write=False):
    """Gate an Upload-Post MCP upload argument object. Returns (args, fixes, blockers)."""
    po = dict(args.get('platformOptions') or {})
    user = args.get('user', PROFILE)
    fixes, blockers = [], []
    x_text = po.get('xTitle') or ''
    for platform in args.get('platforms', []):
        story = (platform == 'facebook' and po.get('facebookMediaType') == 'STORIES') or \
                (platform == 'instagram' and po.get('instagramMediaType') == 'STORIES')
        keys = MCP_KEYS.get(platform, ('title',))
        body_name = next((k for k in keys if isinstance(po.get(k) or args.get(k), str)
                          and (po.get(k) or args.get(k)).strip()), keys[-1])
        source = po if body_name in po else args
        text = source.get(body_name, '') or ''
        new, sources, done = repair(platform, text)
        if done and write:
            if body_name in ('title', 'description'):
                po[{'title': platform + 'Title', 'description': platform + 'Description'}[body_name]] = new
            else:
                po[body_name] = new
        fixes += [platform + ': ' + d for d in done]
        if sources and platform in LINK_COMMENT and not story:
            fixes.append(platform + ': put the sources in the first comment: ' + ' '.join(sources))
            if write:
                po[platform + 'FirstComment'] = _with_sources_comment(po.get(platform + 'FirstComment'), sources)
        judged = new if write else text
        for p in problems(platform, judged, headline=args.get('title', ''), x_text=x_text if platform != 'x' else '',
                          story=story, profile=user):
            blockers.append(platform + ': ' + p)
    if write:
        args = dict(args, platformOptions=po)
    return args, fixes, blockers


# ---------------------------------------------------------------- after publishing
def history_rows(read, since):
    """Successful Texas posts since `since`, newest first, from Upload-Post history."""
    rows, page = [], 1
    while page <= 30:
        status, response = read('history', {'page': str(page), 'limit': '100'})
        if not 200 <= status < 300:
            raise RuntimeError('history read failed with HTTP ' + str(status))
        items = (response.get('history') if isinstance(response, dict) else None) or []
        for item in items:
            if item.get('upload_timestamp', '') < since:
                return rows
            rows.append(item)
        if len(items) < 100:
            return rows
        page += 1
    return rows


def judged(item):
    """Is this history row a Texas brand post the gate judges?"""
    if item.get('profile_username') != PROFILE or not item.get('success'):
        return False
    if item.get('platform') == 'linkedin':
        return LINKEDIN_PAGE in str(item.get('target_linkedin_page_id') or '')  # never the owner's own profile
    return True


def is_story(item):
    url = item.get('post_url') or ''
    return '/stories/' in url or (item.get('platform') in {'facebook', 'instagram'} and not url
                                  and len(item.get('post_caption') or '') < 60)


def edit_fields(platform, user, post_id, text, media_type):
    body = {'platform': platform, 'user': user, 'post_id': post_id}
    if platform == 'facebook':
        body['message'] = text
    elif platform == 'linkedin':
        body['commentary'] = text
    elif platform == 'youtube':
        body['description'] = text
    elif platform == 'telegram':
        body['text' if media_type == 'text' else 'caption'] = text  # Texas Telegram posts carry media
    return body


def audit(read, edit, since, fix=False, live=None, log=None, comment=None, openings=None):
    """Judge every Texas post since `since`; with fix, edit those that can be repaired in place.

    With a list as `openings`, every judged post's gate record lands in it, keyed by the same
    request_id and platform the view loop keys posts by."""
    report = []
    for item in history_rows(read, since):
        if not judged(item):
            continue
        platform = item['platform']
        text = item.get('post_caption') or ''
        if live is not None:
            current = live(platform, item.get('platform_post_id'))
            if isinstance(current, str):
                text = current
        story = is_story(item)
        body = platform not in {'tiktok'} or bool(text)
        if isinstance(openings, list):
            openings.append({'request_id': item.get('request_id'), 'post_id': item.get('platform_post_id'),
                             'at': item.get('upload_timestamp'), **gate_record(platform, text)})
        found = problems(platform, text, story=story, body=body)
        if not found:
            continue
        entry = {'at': item.get('upload_timestamp'), 'platform': platform,
                 'post_id': item.get('platform_post_id'), 'url': item.get('post_url'),
                 'title': (item.get('post_title') or '')[:80], 'problems': found}
        new, sources, done = repair(platform, text, body=not story)
        left = problems(platform, new, story=story, body=body)
        entry['repairable'] = not left
        entry['left'] = left
        entry['sources'] = sources
        if platform in DROPPED:
            entry['action'] = 'cannot edit, Threads is off for Texas; report only'
        elif platform not in EDITABLE:
            entry['action'] = 'cannot edit on ' + platform + '; the publish gate holds it from now on'
        elif not fix:
            entry['action'] = 'would edit' if not left else 'needs new copy'
        elif left:
            entry['action'] = 'needs new copy, not edited'
        else:
            ok, detail = edit(edit_fields(platform, PROFILE, item.get('platform_post_id'), new,
                                          item.get('media_type')))
            entry['action'] = 'edited' if ok else 'edit failed: ' + detail
            entry['fixes'] = done
            if ok and sources and platform in LINK_COMMENT:
                if comment is None:
                    entry['comment'] = 'not posted, no comment route given'
                else:
                    done_c, why = comment(platform, item.get('platform_post_id'),
                                          _with_sources_comment('', list(dict.fromkeys(sources))))
                    entry['comment'] = 'sources posted as a comment' if done_c else 'sources comment failed: ' + why
        report.append(entry)
    if log:
        Path(log).parent.mkdir(parents=True, exist_ok=True)
        with open(log, 'a') as stream:
            for entry in report:
                stream.write(json.dumps(entry, ensure_ascii=False) + '\n')
    return report


def _rest():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import upload_post_rest as rest
    return rest


def _post(path, body):
    rest = _rest()
    try:
        status, response = rest.transport(path, json_body=body)
    except RuntimeError as error:
        return False, str(error)
    ok = 200 <= status < 300 and (not isinstance(response, dict) or response.get('success', True) is not False)
    return ok, '' if ok else 'HTTP ' + str(status) + ' ' + json.dumps(rest.redact(response))[:300]


def rest_edit(fields):
    """POST /api/uploadposts/posts/edit (JSON) through the helper's transport; the proxy adds the key."""
    return _post('/uploadposts/posts/edit', fields)


def rest_comment(platform, post_id, message):
    """POST /api/uploadposts/comments/create, a top-level comment carrying the sources."""
    rest = _rest()
    try:  # never post the sources twice: a later read-back sees the old history text again
        status, response = rest.read('comments', {'platform': platform, 'user': PROFILE, 'post_id': str(post_id)})
    except (RuntimeError, ValueError) as error:
        return False, 'could not read its comments first: ' + str(error)
    if not 200 <= status < 300:
        return False, 'could not read its comments first, HTTP ' + str(status)
    for item in (response.get('comments') or []) if isinstance(response, dict) else []:
        text = (item.get('message') or item.get('text') or '') if isinstance(item, dict) else ''
        if text.lstrip().lower().startswith(('sources', 'source ')):
            return True, ''
    body = {'platform': platform, 'user': PROFILE, 'post_id': post_id, 'message': message}
    if platform == 'linkedin':
        body['target_linkedin_page_id'] = 'urn:li:organization:' + LINKEDIN_PAGE
    return _post('/uploadposts/comments/create', body)


LITTLE_HASHTAG = re.compile(r'\{hashtag\|\\?#\|([^}]+)\}')
LITTLE_ESCAPE = re.compile(r'\\([\\|{}@\[\]()<>#*_~])')


def plain_little_text(text):
    """LinkedIn returns commentary in its "little text" markup: write it back the way we post it."""
    text = LITTLE_HASHTAG.sub(lambda m: '#' + m.group(1), text)
    keep = []
    for piece in re.split(r'(@\[[^\]\n]+\]\(urn:li:[a-z]+:\d+\))', text):
        keep.append(piece if MENTION.fullmatch(piece) else LITTLE_ESCAPE.sub(r'\1', piece))
    return ''.join(keep)


def rest_live(platform, post_id):
    """The text a post carries now, read from the platform through Upload-Post, when it can be."""
    rest = _rest()
    if platform not in {'linkedin', 'facebook'} or not post_id:
        return None
    query = {'user': PROFILE, 'platform': platform, 'limit': '100'}
    if platform == 'linkedin':
        query['page_urn'] = LINKEDIN_PAGE
    try:
        status, response = rest.read('media', query)
    except (RuntimeError, ValueError):
        return None
    if not 200 <= status < 300:
        return None
    for item in (response.get('media') or response.get('data') or []) if isinstance(response, dict) else []:
        ids = {str(item.get(k)) for k in ('id', 'post_id', 'platform_post_id', 'urn')}
        if str(post_id) in ids:
            text = item.get('caption') or item.get('text') or item.get('commentary') or item.get('message')
            return plain_little_text(text) if platform == 'linkedin' and isinstance(text, str) else text
    return None


# ---------------------------------------------------------------- self test
def self_test():
    failures = []

    def expect(name, condition):
        if not condition:
            failures.append(name)

    bryan = ('Bryan ISD trustees have three AI items on the agenda for a December 7th meeting, and the '
             'district would name an AI risk officer who monitors compliance across every campus and runs '
             'risk assessments before any tool reaches a classroom.\n\nThe draft policy also asks every campus to '
             'list the AI tools it already uses and to stop any tool that cannot show where student data goes. '
             'Nothing is final until the vote.'
             '\n\nSources are the Bryan ISD board agenda on BoardBook, Community Impact and the SB 1964 '
             'enrolled text.')
    fields = {'title': 'Bryan ISD trustees vote', 'linkedin_description': bryan}
    fixes = gate_fields('linkedin', 'video', 'feed', fields)
    expect('sources leave the LinkedIn body', 'Sources are' not in fields['linkedin_description'])
    expect('sources land in the first comment', fields.get('first_comment', '').startswith('Sources are'))
    expect('fixes are reported', any('sources' in f for f in fixes))

    try:
        gate_fields('linkedin', 'photos', 'feed', {'title': 'Tesla zone grows', 'description': 'Tesla zone grows'})
        expect('a headline-only LinkedIn post is refused', False)
    except ValueError as error:
        expect('the refusal names the floor', 'headline rather than a post' in str(error))

    try:
        gate_fields('threads', 'video', 'feed', {'title': 'x' * 300})
        expect('Texas Threads is refused', False)
    except ValueError:
        pass

    # December 9th, 2026: Upload-Post refused a 504-character pin description (maxLength 500).
    pin = ("SLB says its software helped an operator drill a four-mile lateral in the Texas Permian Basin. "
           "By SLB's account the rig system ran the steps between. SLB sells the software as drilling "
           "automation that sets the pace on bottom. Crews on other rigs have watched the same software "
           "for months. Drilling contractors across the basin are weighing similar systems for next year. "
           "In field use SLB claims a gain of 15% to more than 30%. That range is not this well's result. "
           "The release names no operator and gives no baseline or outside measurement.")
    fields = {'title': 'AI drilling software in the Texas Permian Basin', 'pinterest_description': pin}
    done = gate_fields('pinterest', 'photos', 'feed', fields)
    kept = fields['pinterest_description']
    expect('a long pin description is shortened to 500', len(pin) > 500 and len(kept) <= 500)
    expect('shortening keeps the hook and every caveat', kept.startswith('SLB says') and
           "That range is not this well's result." in kept and 'names no operator' in kept and 'claims' in kept)
    expect('the shortening is reported', any('shortened' in d for d in done))
    expect('a pin over 500 that cannot be shortened is refused',
           any('over 500' in x for x in problems('pinterest', 'Texas ' + 'grid ' * 120 + 'forecast.')))

    fixed, _, done = repair('instagram', 'Austin set a limit \U0001F319\n\nIt runs at night; the city says so.')
    expect('emoji dropped', '\U0001F319' not in fixed)
    expect('semicolon becomes a full stop', 'night. The city' in fixed)
    fixed, _, _ = repair('facebook', 'The rule — approved Thursday — caps noise.')
    expect('dash becomes a full stop', '—' not in fixed and 'The rule. Approved Thursday. Caps noise.' == fixed)
    fixed, _, _ = repair('x', 'Meeting at 6:30 p.m. Why it counts: a vote.')
    expect('clock colon kept, prose colon rewritten', '6:30' in fixed and 'counts. A vote.' in fixed)
    fixed, _, _ = repair('linkedin', 'Short hook.\n\n' + 'Long second paragraph. ' * 15, body=True)
    expect('LinkedIn opening joined', not fixed.startswith('Short hook.\n'))
    expect('follow line refused', problems('facebook', 'x' * 200 + '\nFollow for a new Texas AI story every day.'))
    expect('disclosure refused', problems('x', 'A one-person newsroom with our AI agents covers Texas.'))
    expect('Gen Z slang refused', any('slang' in p for p in problems('x', 'No cap, this bill is bussin.')))
    expect('plain English that slang borrows passes',
           not problems('x', 'A safe bet for the session. The plant fire was lit by a fault, police said.'))
    expect('a closing Source tag is a sources line',
           split_sources('Austin approved the rule. Source. Harmattan AI')[1] == ['Source. Harmattan AI'])
    expect('story copy not held to the floor', not problems('instagram', 'Nobody in the cab', story=True))
    expect('quoted colon is a quote', not problems('x', 'He said "it works: every time" in court.'))
    expect('mention keeps its urn', not problems('linkedin', 'x' * 420 + ' @[NVIDIA](urn:li:organization:3608) said so.'))
    music = 'x' * 420 + '\n\nMusic "Immersed" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0\n\ntexasaidocket.com'
    fixed, _, _ = repair('linkedin', music)
    expect('the site domain leaves the LinkedIn body', 'texasaidocket.com' not in fixed)
    expect('the MacLeod credit stays whole', 'Kevin MacLeod (incompetech.com), licensed' in fixed and not problems('linkedin', fixed))
    credit = 'x' * 420 + '\n\nMUSIC\n"Amazing Plan" by Kevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0'
    expect('the standard credit block passes as written', not problems('facebook', credit) and repair('facebook', credit)[0] == credit)
    tg = '<b>Bryan ISD sets a vote</b>\n\n' + 'y' * 200 + '\n\nFull record on the Texas AI Docket https://texasaidocket.com/item/x/'
    expect('Telegram link line allowed', not problems('telegram', tg))
    expect('YouTube keeps its sources', not problems('youtube', 'Body.\n\nSources are the Crusoe release.'))
    expect('another profile is not judged here', not problems('linkedin', 'x', profile='other_brand'))
    args = {'user': 'default', 'platforms': ['linkedin', 'facebook'], 'title': 'Headline',
            'description': 'Headline'}
    _, _, blockers = check_args(args)
    expect('one-off headline-only post refused', len(blockers) >= 2)

    calls = []

    # A post the owner asked for directly: repairs run, nothing is refused (owner, December 8th, 2026).
    asked = {'title': 'Headline only.'}
    lines = gate_fields('linkedin', 'photos', 'feed', asked, strict=False)
    expect('an owner-requested post is noted, never refused', any(l.startswith('not fixed: ') for l in lines))
    try:
        gate_fields('linkedin', 'photos', 'feed', {'title': 'Headline only.'})
        expect('the same post from a routine is still refused', False)
    except ValueError:
        expect('the same post from a routine is still refused', True)

    def fake_read(route, query):
        return 200, {'history': [
            {'profile_username': 'default', 'success': True, 'platform': 'linkedin',
             'target_linkedin_page_id': 'urn:li:organization:78748279', 'platform_post_id': 'p1',
             'upload_timestamp': '2026-12-06T19:00:10Z', 'post_caption': bryan, 'media_type': 'video'},
            {'profile_username': 'default', 'success': True, 'platform': 'linkedin',
             'target_linkedin_page_id': None, 'platform_post_id': 'me',
             'upload_timestamp': '2026-12-06T03:42:00Z', 'post_caption': 'Sources are mine.'},
            {'profile_username': 'default', 'success': True, 'platform': 'instagram',
             'platform_post_id': 'ig', 'upload_timestamp': '2026-12-06T02:00:00Z',
             'post_caption': 'x' * 200 + '\n\nSource Texas Tribune'},
        ]}

    def fake_edit(fields_):
        calls.append(fields_)
        return True, ''

    comments = []
    report = audit(fake_read, fake_edit, '2026-12-05T00:00:00Z', fix=True,
                   comment=lambda *a: comments.append(a) or (True, ''))
    expect('audit puts the moved sources in a comment', comments and comments[0][2].startswith('Sources are'))
    expect('audit edits the LinkedIn post', calls and calls[0]['commentary'] and 'Sources are' not in calls[0]['commentary'])
    expect('audit never judges the personal profile', all(e['post_id'] != 'me' for e in report))
    expect('audit reports what it cannot edit', any(e['platform'] == 'instagram' and 'cannot edit' in e['action'] for e in report))

    # December 7th, 2026: hashtag caps, Instagram's opening, question hooks and the gate's record.
    caption = ('As little as 14 days at a prepared site.\n\n' + ('Foxconn in Houston will build the containers. ' * 4).strip() +
               '\n\n#Houston #Foxconn #DSXPOD')
    expect('the shared deck caption passes Instagram as written',
           not problems('instagram', caption) and repair('instagram', caption)[0] == caption)
    fb, _, done = repair('facebook', caption)
    expect('Facebook keeps one hashtag and every word', hashtags(fb) == ['#Houston'] and not problems('facebook', fb)
           and fb.replace('\n\n#Houston', '') == caption.replace('\n\n#Houston #Foxconn #DSXPOD', '')
           and any('hashtags' in d for d in done))
    expect('Facebook refuses a tag stack before repair', any('hashtag' in p for p in problems('facebook', caption)))
    li = 'x' * 420 + ' and #Houston gets the boxes.\n\n#Houston #Foxconn #DSXPOD #NVIDIA'
    expect('LinkedIn refuses an inline tag and a fourth tag',
           sum('hashtag' in p for p in problems('linkedin', li)) == 2)
    li_fixed, _, _ = repair('linkedin', li)
    expect('LinkedIn repair keeps three tags at the end and the word inline',
           li_fixed.endswith('#Houston #Foxconn #DSXPOD') and 'and Houston gets' in li_fixed
           and not problems('linkedin', li_fixed))
    expect('Pinterest takes no hashtag', problems('pinterest', 'How ERCOT forecasts demand #TexasGrid')
           and repair('pinterest', 'How ERCOT forecasts demand #TexasGrid')[0] == 'How ERCOT forecasts demand TexasGrid')
    expect('an HTML entity, a link fragment and a number are not hashtags',
           hashtags('It&#39;s on https://texasaidocket.com/bills/#hb149 and ranks #1') == [])
    brand = Path(__file__).resolve().parents[1] / 'config' / 'brand.yaml'
    if brand.is_file():
        m = re.search(r'hashtags_exactly:\s*(\d+)', brand.read_text())
        expect('the LinkedIn cap is brand.yaml hashtags_exactly', m and int(m.group(1)) == HASHTAG_CAP['linkedin'])
    long_open = ('An estimated $354,128,128 off the school levy on the Brazos County plant is what the '
                 'appraisal district now puts on the table for the trustees to weigh')
    expect('Instagram refuses an opening sentence past 125 characters',
           any('Instagram opening' in p for p in problems('instagram', long_open + '.\n\n' + 'y' * 200)))
    expect('Instagram counts the opening sentence, not the whole first line',
           not problems('instagram', 'Houston gets the first boxes. ' + 'y' * 150 + '.\n\n' + 'z' * 100))
    expect('Instagram story copy is not held to the opening rule',
           not problems('instagram', long_open, story=True))
    for platform in ('x', 'bluesky', 'telegram', 'pinterest'):
        expect(platform + ' refuses a question hook',
               any('opens on a question' in p for p in problems(platform, 'Who builds AI factories in a box? ' + 'y' * 160)))
    expect('X may end on a question', not problems('x', 'Foxconn in Houston builds the boxes.\nWould your town say yes?'))
    expect('Instagram may open on the film question',
           not problems('instagram', 'Who builds an AI factory in a box? A plant in Houston. ' + 'y' * 120))
    rec = {}
    gate_fields('instagram', 'video', 'feed', {'title': 'Boxes', 'description': 'Who builds it? ' + 'y' * 160 +
                                               '\n\n#Houston'}, record=rec)
    expect('the gate records the caption opening for the view loop',
           rec == {'platform': 'instagram', 'opening': 'question', 'opening_chars': 14, 'hashtags': 1})
    expect('opening type reads a statement', opening_type(caption) == 'statement')
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import view_loop
        for sample in ('Who builds it? A plant.', 'A plant builds it.', 'Is it?', 'Texas wins? No.\nMore?'):
            expect('the gate and the view loop agree on ' + repr(sample),
                   view_loop.tags_of({'title': sample, 'format': 'deck'})['opening'] == opening_type(sample))
    except ImportError:
        pass
    opened = []
    audit(fake_read, lambda f: (True, ''), '2026-12-05T00:00:00Z', openings=opened)
    expect('audit records every judged post with its opening',
           len(opened) == 2 and all(o['opening'] == 'statement' and 'request_id' in o for o in opened))

    little = ('Line \\(incompetech.com\\) here @[NVIDIA](urn:li:organization:3608)\n\n'
              '{hashtag|\\#|Houston} {hashtag|\\#|DSXPOD}')
    expect('LinkedIn little text reads back as posted',
           plain_little_text(little) == 'Line (incompetech.com) here @[NVIDIA](urn:li:organization:3608)\n\n#Houston #DSXPOD')

    starred = '**Texas votes Thursday on who pays for the power lines**\nThe PUC decides who carries the cost.'
    expect('literal Markdown bold is refused on every platform',
           all(any('Markdown emphasis' in p for p in problems(pl, starred, body=False))
               for pl in ('telegram', 'x', 'linkedin', 'facebook', 'bluesky')))
    fixed, _, why = repair('telegram', starred, body=False)
    expect('repair drops the asterisks and keeps the words',
           fixed.startswith('Texas votes Thursday on who pays') and '*' not in fixed and why)
    expect('a link keeps its underscores through the repair',
           'https://example.org/a__b' in repair('bluesky', '__Bold__ https://example.org/a__b', body=False)[0])
    for name in failures:
        print('FAIL', name)
    print('caption_gate self-test: ' + ('ok' if not failures else str(len(failures)) + ' failed'))
    return 1 if failures else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = parser.add_subparsers(dest='command', required=True)
    one = sub.add_parser('check', help='check one text for one platform')
    one.add_argument('--platform', required=True)
    one.add_argument('--file', required=True)
    one.add_argument('--story', action='store_true')
    one.add_argument('--repair', action='store_true', help='print the repaired text instead')
    mcp = sub.add_parser('args', help='gate a one-off Upload-Post MCP upload argument file')
    mcp.add_argument('path')
    mcp.add_argument('--write', action='store_true', help='save the repaired arguments back to the file')
    mcp.add_argument('--operator', help='what the owner asked for, when he asked for this post directly: '
                                        'repairs still run, what is left is noted, and the post is never refused')
    aud = sub.add_parser('audit', help='read every Texas post back from Upload-Post and judge it')
    aud.add_argument('--since', help='ISO time; default 26 hours ago')
    aud.add_argument('--hours', type=float, default=26)
    aud.add_argument('--fix', action='store_true', help='edit the posts that break a rule where the platform allows')
    aud.add_argument('--log', help='append one JSON line per finding here')
    sub.add_parser('self-test')
    args = parser.parse_args()
    if args.command == 'self-test':
        return self_test()
    if args.command == 'check':
        text = Path(args.file).read_text()
        if args.repair:
            new, sources, done = repair(args.platform, text, body=not args.story)
            print(new)
            for line in done:
                print('FIXED ' + line, file=sys.stderr)
            for line in sources:
                print('SOURCES ' + line, file=sys.stderr)
            text = new
        found = problems(args.platform, text, story=args.story)
        print('RECORD ' + json.dumps(gate_record(args.platform, text)), file=sys.stderr)
        for p in found:
            print('REFUSE ' + p, file=sys.stderr)
        return 1 if found else 0
    if args.command == 'args':
        data = json.loads(Path(args.path).read_text())
        data, fixes, blockers = check_args(data, write=args.write)
        for f in fixes:
            print('FIXED ' + f)
        for b in blockers:
            print('REFUSE ' + b)
        if args.write:
            Path(args.path).write_text(json.dumps(data, ensure_ascii=False, indent=2))
            _, _, blockers = check_args(data)
        po = data.get('platformOptions') or {}
        for platform in data.get('platforms', []):
            keys = MCP_KEYS.get(platform, ('title',))
            text = next(((po.get(k) or data.get(k)) for k in keys
                         if isinstance(po.get(k) or data.get(k), str) and (po.get(k) or data.get(k)).strip()), '')
            print('RECORD ' + json.dumps(gate_record(platform, text)))
        if blockers and args.operator and args.operator.strip():
            # Owner, December 8th, 2026: a post he asked for directly is never refused by his rules.
            for b in blockers:
                print('NOTED ' + b)
            print('OK (owner asked for this post directly: ' + args.operator.strip()[:120] + ')')
            return 0
        print('OK' if not blockers else 'REFUSED')
        return 1 if blockers else 0
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import upload_post_rest as rest
    since = args.since or (datetime.now(timezone.utc) - timedelta(hours=args.hours)).strftime('%Y-%m-%dT%H:%M:%S')
    openings = []
    report = audit(rest.read, rest_edit, since, fix=args.fix, live=rest_live, log=args.log, comment=rest_comment,
                   openings=openings)
    print(json.dumps({'since': since, 'findings': len(report),
                      'edited': sum(e.get('action') == 'edited' for e in report),
                      'items': report, 'openings': openings}, ensure_ascii=False))
    return 0 if all(e.get('action') in {'edited'} or 'cannot edit' in e.get('action', '') for e in report) else 1


if __name__ == '__main__':
    sys.exit(main())
