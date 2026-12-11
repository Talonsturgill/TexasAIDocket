#!/usr/bin/env python3
"""One story check for every Texas lane: no story, and no topic, twice on one platform inside seven days.

Owner, December 7th, 2026 (voice): "We should not be covering the same story two days in a row
ever... we shouldn't even talk about the same thing in a week... unless something is massive."
Owner, December 8th, 2026 (voice): "It should be per platform on the deduplication checks." So
the rule is kept per platform: a story told on X blocks it on X only, never on LinkedIn, Instagram,
Facebook or any other platform. Each platform's own seven days are what count against a post there.
Owner, the same call: "my rules should never block... what I'm doing, like, if I tell a post to go
out, it shouldn't say, 'Oh, it can't go out till a week from now'". A post the owner asked for
directly (`--operator`, the manifest's `operator_request`) is never blocked or delayed by this
rule; the match is printed and logged. The rule binds the automated runs only.

Every Texas pipeline runs this twice: when it picks a story (`check`), and again inside
`upload_post_rest.upload()` before any post is claimed or sent. Both read the same coverage:
every Upload-Post post of the Texas profile ("default") in the last seven days on every platform,
published or still scheduled, plus the deck ledger (`ledger/carousel/topics.json`). It is a cheap
lookup, no model call: the owner asked that this cost nothing extra to run.

How a story is matched, not by title:
  * anchors are read from the lead of each post: bill numbers, named things (companies, agencies,
    products, people), Texas places, and a short list of narrow beats ("concepts");
  * STORY = the same bill, or two shared named things, or one shared named thing at a shared place
    or on a shared beat. The same company at the same place is the deck ledger's thirty day rule.
  * TOPIC = the same narrow beat (robotaxis, autonomous trucks, ERCOT large loads, ...) told again
    with new particulars.
  * A named thing on four or more of the window's days (Austin, NVIDIA) counts half, so a common
    name alone never makes two stories one.
Both verdicts block, on the platform where the story was told. Only a major new development
passes, with a written reason (`--major`) that is logged to `ledger/story_guard/overrides.jsonl`
and to the publish receipt. The local file is only a cache: every line is pushed at once to the
branch `claude/story-guard-overrides-v1` (one file, `overrides.jsonl`, append only), so the run that
lets a repeat through is the run that saves it. Until December 11th, 2026 the file was left
untracked for "the nightly run" to commit, which runs in its own fresh copy and never saw it, so no
override ever reached the repository. `story_guard.py overrides` reads the durable log.

The deck ledger is a fallback: when live Upload-Post coverage was read, every deck post is already
in it under its own platform, so the ledger (which knows no platform) is set aside. When live
coverage could not be read, the ledger counts on every platform.

What does not count against a post: its own edition's other platforms and its own earlier
deliveries. What does: a copy of the same edition that would land on a LATER Central day than the
edition's first post ON THE SAME PLATFORM (an X series extra a day after the edition's main X post).
A copy on a platform the edition has not reached yet is that platform's first telling, any day.
The weekly roundup ("what moved this week") and moved-bill alerts are recap and status formats by
definition. They are checked and their matches printed, never blocked. A record-item alert
(`alert-tx-...`) is news, not a status: it is checked like any post (owner, December 8th, 2026, after
the Telegram alerts retold the Galveston and Ector County stories a day after they ran there).
"""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
from uuid import uuid4

REPO_ROOT = Path(__file__).resolve().parents[1]
TOPICS = REPO_ROOT / 'ledger' / 'carousel' / 'topics.json'
OVERRIDES = REPO_ROOT / 'ledger' / 'story_guard' / 'overrides.jsonl'
DEFAULT_OVERRIDES = OVERRIDES   # tests point OVERRIDES elsewhere; only this path is pushed
OVERRIDES_REF = 'refs/heads/claude/story-guard-overrides-v1'
OVERRIDES_FILE = 'overrides.jsonl'
OWNER_GIT = {'GIT_AUTHOR_NAME': 'Talon Sturgill', 'GIT_AUTHOR_EMAIL': 'Talon.sturgill@gmail.com',
             'GIT_COMMITTER_NAME': 'Talon Sturgill', 'GIT_COMMITTER_EMAIL': 'Talon.sturgill@gmail.com'}
PLACES_FILE = REPO_ROOT / 'assets' / 'geo' / 'tx-places.json'
ZONE = ZoneInfo('America/Chicago')
PROFILE = 'default'
WINDOW_DAYS = 7
COMMON_DAYS = 4          # a named thing on this many window days counts half
LEAD_CHARS = 600         # the story is in the lead; incidental names further down are not
HISTORY_PAGES = 8        # 100 posts a page; the Texas profile posts about 60 a day
# Every Texas platform the rule is kept on (Threads was dropped by the owner on December 5th, 2026).
PLATFORMS = ('x', 'linkedin', 'facebook', 'instagram', 'tiktok', 'youtube', 'pinterest', 'bluesky', 'telegram')
PLATFORM_ALIASES = {'twitter': 'x', 'fb': 'facebook', 'ig': 'instagram', 'yt': 'youtube'}

# Words that are capitalized for grammar or house style, never a named thing of a story.
GENERIC = set('''
a about after again all also an and any are as at be been before both but by can could did do does
for from had has have he her here his how i if in into is it its just may might more most much must
my new no nor not now of on one only or our out over own same she should so some such than that the
their them then there these they this those through to too two under up very was we were what when
where which while who whom why will with would yet you your
texas texan texans ai artificial intelligence state states city county counties council commission
commissioners court courts supreme district department office agency board trustees senate house
legislature lawmakers governor federal national university college school schools isd docket news
ut
story sources source read full record update updated week weekly today tonight tomorrow yesterday
monday tuesday wednesday thursday friday saturday sunday january february march april may june july
august september october november december jan feb mar apr jun jul aug sep sept oct nov dec
project inc llc corp corporation company co ltd group holdings north south east west central
nobody everyone someone people residents parents students teachers officials why what how
mr ms dr st us u.s park parks education energy power technology technologies systems lab labs
institute center centers health services international global america american americans united
tribune kxan kvue kut kriv khou kprc ktrk wfaa ksat kens kens5 kwtx kcbd kltv kfox ktsm kgns kztv kbtx teslarati
reuters bloomberg axios politico chronicle chron statesman express-news star-telegram community impact
morning journal times post ap nbc abc cbs fox cnbc cnn wsj npr pbs via according reported report reports
'''.split())

# Narrow beats. Broad ones ("data centers", "grid") would block the whole publication, so each of
# these names one recurring storyline a reader would call "the same thing again".
CONCEPTS = {
    'robotaxis': r'\brobo-?taxis?\b|\bdriverless (?:car|ride|vehicle)s?\b|\bself-driving (?:car|ride|taxi)s?\b|\bwaymos?\b|\bzoox\b',
    'autonomous trucks': r'\b(?:autonomous|driverless|self-driving) (?:truck|semi|big rig|freight)\w*|\bnobody in the cab\b|\bkodiak\b|\bwaabi\b|\baurora innovation\b',
    'ERCOT large loads': r'\blarge(?:[- ]computational)? loads?\b|\bbatch zero\b|\binterconnection queue\b|\bercot\b[^.]{0,150}\bdata cent(?:er|re)s?\b|\bdata cent(?:er|re)s?\b[^.]{0,150}\bercot\b',
    'local data center rules': r'\bdata cent(?:er|re)s?\b[^.]{0,80}\b(?:ordinance|rules?|zoning|moratorium|setbacks?|noise|decibels?)\b|\b(?:ordinance|zoning|moratorium|setbacks?|noise ceiling)\b[^.]{0,80}\bdata cent(?:er|re)s?\b',
    'power plants for AI': r'\b(?:gas|power|nuclear) plant\b[^.]{0,120}\b(?:data cent(?:er|re)|ai|meta|campus)\b|\b(?:data cent(?:er|re)|ai campus|ai lab)\b[^.]{0,120}\b(?:its own power|gas plant|power plant|behind the meter)\b|\bgigawatts? of (?:gas|natural gas|power)\b',
    'police surveillance AI': r'\bfacial recognition\b|\bflock\b|\blicense plate (?:reader|camera)s?\b|\bsurveillance cameras?\b|\bcamera trailers?\b',
    'potholes': r'\bpotholes?\b',
    'screwworm': r'\bscrew ?worms?\b',
    'school AI policy': r'\b(?:isd|school district|school board|trustees)\b[^.]{0,150}\bai (?:polic\w*|rules?|risk|items?|officer|vetting|guidelines?)\b|\bai (?:polic\w*|rules?|guidelines?)\b[^.]{0,150}\b(?:isd|school district|school board|trustees)\b',
    'AI rules for chatbots and minors': r'\bchatbots?\b[^.]{0,80}\b(?:minors?|children|kids|teens?)\b',
    'bitcoin reserve': r'\bbitcoin reserve\b',
    'moon landers': r'\bmoon lander\b|\blunar lander\b|\bblue ghost\b',
    'medical billing AI': r'\bupcod\w*\b|\bmedical bill\w*\b[^.]{0,60}\bai\b',
}
CONCEPT_RE = {name: re.compile(pattern, re.IGNORECASE) for name, pattern in CONCEPTS.items()}
BILL = re.compile(r'\b(H\.?\s?B|S\.?\s?B|H\.?\s?J\.?\s?R|S\.?\s?J\.?\s?R|H\.?\s?R|H\.?\s?C\.?\s?R|S\.?\s?C\.?\s?R)\.?\s?(\d{1,5})\b')
MUSIC_LINE = re.compile(r'(?i)macleod|incompetech|licensed under|creative commons|^\s*(?:music|track|song)\s*[:\-]|♪|🎵')
WORD = re.compile(r"[A-Za-z][A-Za-z0-9&'’.\-]*[A-Za-z0-9]|[A-Za-z]")
_PLACES = []
_PLACE_SET = set()
_ANCHORS = {}


def now_utc():
    return datetime.now(timezone.utc)


def parse_time(value):
    if not isinstance(value, str) or not value:
        return None
    try:
        moment = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def central_day(moment):
    return moment.astimezone(ZONE).date()


def norm_platform(name):
    """'x', 'linkedin', ... or None when the item names no platform (a ledger row)."""
    if not isinstance(name, str) or not name.strip():
        return None
    name = name.strip().lower()
    return PLATFORM_ALIASES.get(name, name)


def counts_on(item, platform):
    """True when this coverage item counts against a post on `platform`.

    A post counts on its own platform only (owner, December 8th, 2026). A row that names no
    platform (the deck or film ledger, used only when live coverage was unreadable) counts on all."""
    mine = norm_platform(item.get('platform'))
    if item.get('source') == 'ledger' or mine is None:
        return True
    return platform is None or mine == norm_platform(platform)


def places():
    if not _PLACES:
        names = {'permian basin', 'permian', 'rio grande valley', 'hill country', 'gulf coast', 'panhandle', 'dfw',
                 'west texas', 'east texas', 'south texas', 'north texas', 'central texas'}
        try:
            rows = json.loads(PLACES_FILE.read_text(encoding='utf-8'))['places']
        except (OSError, ValueError, KeyError, TypeError):
            rows = []
        for row in rows:
            if not isinstance(row, dict):
                continue
            for key in ('name', 'full_name'):
                if isinstance(row.get(key), str):
                    names.add(row[key].lower())
            metro = row.get('metro') or {}
            for key in ('cbsa_name', 'csa_name'):
                name = metro.get(key) if isinstance(metro, dict) else None
                if isinstance(name, str):
                    for city in re.split(r'[-,]', name.replace(', TX', '')):
                        city = city.strip().lower()
                        if city and city not in {'tx', 'ok', 'la', 'nm', 'ar'}:
                            names.add(city)
        names -= {'texas', ''}
        _PLACES.extend(sorted(names, key=lambda n: -len(n.split())))
    return _PLACES


def place_set():
    if not _PLACE_SET:
        _PLACE_SET.update(' '.join(re.findall(r'[a-z0-9]+', name)) for name in places())
    return _PLACE_SET


def clean(text):
    text = re.sub(r'https?://\S+|\b[\w.-]+\.(?:com|org|gov|net|edu|io|us|ai)\b\S*', ' ', text or '')
    text = re.sub(r'@\[([^\]]+)\]\([^)]*\)', r'\1', text)     # LinkedIn and Facebook tag markup
    text = re.sub(r'(?<!\w)@(\w+)', r'\1', text)
    text = re.sub(r'#(\w+)', ' ', text)                          # hashtags are reach tags, not the story
    return '\n'.join(line for line in text.split('\n') if not MUSIC_LINE.search(line))


def lead(text):
    return clean(text)[:LEAD_CHARS]


def bills(text):
    return {'bill:' + re.sub(r'[^a-z]', '', m.group(1).lower()) + m.group(2) for m in BILL.finditer(text)}


def vocabulary(texts):
    """Words written in lowercase anywhere in the texts: ordinary words, even when a sentence opens on one."""
    vocab = set()
    for text in texts:
        for match in WORD.finditer(clean(text)):
            word = match.group(0).strip(".'’-")
            if word and word[0].islower():
                vocab.add(re.sub(r"['’]s$", '', word).lower())
    return vocab


def anchors(text, vocab=frozenset()):
    key = (text, id(vocab))
    if key not in _ANCHORS:
        _ANCHORS[key] = _anchors(text, vocab)
    return _ANCHORS[key]


def _anchors(text, vocab=frozenset()):
    """{'bills', 'entities', 'names', 'places', 'concepts'}.

    A capitalized word opening a sentence is a name unless the vocabulary shows it in lowercase."""
    text = lead(text)
    words = re.findall(r"[a-z0-9]+", text.lower())
    names = place_set()
    found_places = set()
    for size in (4, 3, 2, 1):
        for i in range(len(words) - size + 1):
            gram = ' '.join(words[i:i + size])
            if gram in names:
                found_places.add(gram)
    place_words = {w for name in found_places for w in name.split()}
    tokens = []
    for match in WORD.finditer(text):
        word = match.group(0).strip(".'’-")
        if not word:
            continue
        before = text[:match.start()].rstrip(' "“(\t')
        start = not before or before[-1] in '.!?:\n…' or before.endswith('—')
        tokens.append((word, start))
    mid_caps = {w.lower() for w, start in tokens if w[0].isupper() and not start}
    entities, groups, run = [], [], []
    for word, start in tokens:
        key = re.sub(r"['’]s$", '', word).lower().strip('.')
        named = False
        if len(key) >= 2 and key not in place_words and not key.isdigit():
            acronym = sum(c.isupper() for c in word) >= 2
            capital = word[0].isupper() and (acronym or not start or key in mid_caps or (vocab and key not in vocab))
            if capital and key in GENERIC:
                continue          # "Texas A&M": a generic word inside a name neither counts nor splits it
            named = capital
        if named:
            entities.append(key)
            run.append(key)
        elif run:
            groups.append(tuple(dict.fromkeys(run)))
            run = []
    if run:
        groups.append(tuple(dict.fromkeys(run)))
    concepts = {name for name, rx in CONCEPT_RE.items() if rx.search(text)}
    # One name may take several words ("Vera Rubin", "A&M AgriLife"); it still counts once.
    return {'bills': bills(text), 'entities': set(entities), 'names': list(dict.fromkeys(groups)),
            'places': found_places, 'concepts': concepts}


def compare(mine, other, common=frozenset()):
    """('STORY'|'TOPIC'|None, why) for two anchor sets."""
    shared_bills = mine['bills'] & other['bills']
    # Words that ever stand in one name, in either text, are one name: "Google" and "Google
    # DeepMind", "A&M" and "A&M AgriLife" are each counted once.
    parent = {}

    def root(word):
        while parent.setdefault(word, word) != word:
            parent[word] = parent[parent[word]]
            word = parent[word]
        return word

    for name in mine['names'] + other['names']:
        for word in name[1:]:
            parent[root(word)] = root(name[0])
    hits = defaultdict(set)
    for word in mine['entities'] & other['entities']:
        hits[root(word)].add(word)
    strong, weak = [], []
    for words in hits.values():
        label = ' '.join(sorted(words))
        (strong if words - set(common) else weak).append(label)
    strong.sort()
    weak.sort()
    places_shared = mine['places'] & other['places']
    concepts = mine['concepts'] & other['concepts']
    if shared_bills:
        return 'STORY', 'the same bill, ' + ', '.join(sorted(b[5:].upper() for b in shared_bills))
    if len(strong) + 0.5 * len(weak) >= 2:
        return 'STORY', 'the same names, ' + ', '.join((strong + weak)[:4])
    if strong and places_shared:
        return 'STORY', 'the same name at the same place, ' + ', '.join(strong) + ' at ' + ', '.join(sorted(places_shared))
    if strong and concepts:
        return 'STORY', 'the same name on the same beat, ' + ', '.join(strong) + ' on ' + ', '.join(sorted(concepts))
    if concepts:
        return 'TOPIC', 'the same beat, ' + ', '.join(sorted(concepts))
    return None, ''


# ---------------------------------------------------------------- coverage

def history_item(entry):
    if not isinstance(entry, dict) or entry.get('profile_username') not in (None, PROFILE):
        return None
    if entry.get('success') is False:
        return None                          # a refused post told nobody anything
    moment = parse_time(entry.get('upload_timestamp'))
    text = '\n'.join(str(entry.get(k) or '') for k in ('post_title', 'post_caption'))
    if moment is None or not text.strip():
        return None
    return {'at': moment, 'platform': entry.get('platform'), 'text': text, 'source': 'posted',
            'ids': {v for v in (entry.get('request_id'), entry.get('job_id')) if isinstance(v, str) and v}}


def scheduled_items(response):
    out = []
    rows = response.get('scheduled_posts') or response.get('posts') or response.get('data') or [] \
        if isinstance(response, dict) else (response if isinstance(response, list) else [])
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict):
            continue
        owner = row.get('profile_username') or row.get('user')
        if owner not in (None, PROFILE):       # another profile's row names it in profile_username alone
            continue
        moment = parse_time(row.get('scheduled_date') or row.get('scheduledDate') or row.get('scheduled_for'))
        text = '\n'.join(str(row.get(k) or '') for k in ('title', 'post_title', 'description', 'caption', 'post_caption'))
        if moment is None or not text.strip():
            continue
        platforms = row.get('platforms') or row.get('platform') or []
        if isinstance(platforms, str):
            platforms = [platforms]
        ids = {v for v in (row.get('job_id'), row.get('request_id'), row.get('id')) if isinstance(v, str) and v}
        for platform in platforms or [None]:
            out.append({'at': moment, 'platform': platform, 'text': text, 'source': 'scheduled', 'ids': ids})
    return out


def ledger_items(ref, path=None):
    try:
        entries = json.loads(Path(path or TOPICS).read_text(encoding='utf-8')).get('entries') or []
    except (OSError, ValueError, AttributeError):
        return []
    out = []
    for entry in entries:
        try:
            day = datetime.fromisoformat(str(entry.get('date'))[:10]).date()
        except ValueError:
            continue
        if not 0 <= (ref - day).days < WINDOW_DAYS:
            continue
        text = '\n'.join([' '.join(entry.get('entities') or []), ' '.join(entry.get('places') or []),
                          str(entry.get('topic') or '')])
        moment = datetime(day.year, day.month, day.day, 12, tzinfo=ZONE)
        out.append({'at': moment, 'platform': 'deck ledger', 'text': text, 'source': 'ledger',
                    'ids': set(), 'deck_date': day.isoformat()})
    return out


def coverage(reader, now=None, schedule=True):
    """Seven days of Texas coverage. reader(route, query) -> (status, json). Raises on unreadable."""
    now = now or now_utc()
    since = now - timedelta(days=WINDOW_DAYS)
    items = []
    for page in range(1, HISTORY_PAGES + 1):
        code, response = reader('history', {'page': str(page), 'limit': '100'})
        history = response.get('history') if isinstance(response, dict) else None
        if not 200 <= code < 300 or not isinstance(history, list):
            raise RuntimeError('history page ' + str(page) + ' unreadable')
        oldest = None
        for entry in history:
            item = history_item(entry)
            if item is None:
                continue
            oldest = item['at'] if oldest is None else min(oldest, item['at'])
            if item['at'] >= since:
                items.append(item)
        if not history or (oldest is not None and oldest < since):
            break
    if schedule:
        query = {'profile_username': PROFILE, 'from': since.strftime('%Y-%m-%dT%H:%M:%SZ'),
                 'to': (now + timedelta(days=14)).strftime('%Y-%m-%dT%H:%M:%SZ'), 'limit': '100'}
        code, response = reader('schedule', query)
        if not 200 <= code < 300:
            raise RuntimeError('schedule unreadable')
        items.extend(scheduled_items(response))
    return items


def history_file_items(paths, now=None):
    """Coverage from saved MCP get_history / list_scheduled JSON, for hand-built one-off posts."""
    now = now or now_utc()
    since = now - timedelta(days=WINDOW_DAYS)
    items = []
    for path in paths:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
        if isinstance(data, dict) and isinstance(data.get('result'), (dict, list)):
            data = data['result']           # the MCP wraps both tools' pages in {"result": ...}
        rows = data.get('history') if isinstance(data, dict) and 'history' in data else data
        if isinstance(rows, list) and rows and isinstance(rows[0], dict) and 'upload_timestamp' in rows[0]:
            items.extend(i for i in map(history_item, rows) if i and i['at'] >= since)
        else:
            items.extend(scheduled_items(data))
    return items


# ---------------------------------------------------------------- verdict

def check(text, items, now=None, exclude_ids=(), exclude_deck_date=None, platform=None):
    """{'verdict': CLEAR|TOPIC|STORY, 'matches': [...], 'by_platform': {...}} for a candidate.

    With `platform`, the verdict and matches are that platform's own: only posts on that platform
    (and, when live coverage is missing, the ledger) count against it. Without it, the verdict says
    whether the story was told anywhere in the window, and `by_platform` / `clear_platforms` say
    where it may still run."""
    now = now or now_utc()
    since = now - timedelta(days=WINDOW_DAYS)
    exclude_ids = set(exclude_ids)
    # Live coverage already holds every deck and film post under its own platform, so the ledger,
    # which knows no platform, only stands in when live coverage could not be read.
    live = any(i.get('source') != 'ledger' for i in items)
    pool = [i for i in items if i['at'] >= since and not (i['ids'] & exclude_ids)
            and not (exclude_deck_date and i.get('deck_date') == exclude_deck_date)
            and not (live and i.get('source') == 'ledger')]
    vocab = vocabulary([text] + [i['text'] for i in items]) | GENERIC
    mine = anchors(text, vocab)
    days = defaultdict(set)
    read = []
    for item in pool:
        a = anchors(item['text'], vocab)
        read.append((item, a))
        for name in a['entities']:
            days[name].add(central_day(item['at']))
    # How common a name is, is judged across every platform's posts: a name in the news all week is
    # common however many platforms carried it.
    common = {name for name, seen in days.items() if len(seen) >= COMMON_DAYS}
    hits = []
    for item, a in read:
        verdict, why = compare(mine, a, common)
        if verdict:
            hits.append((item, verdict, why))

    def worst(rows):
        found = {verdict for _, verdict, _ in rows}
        return 'STORY' if 'STORY' in found else 'TOPIC' if found else 'CLEAR'

    seen_platforms = {norm_platform(i.get('platform')) for i in pool} - {None}
    by_platform = {p: worst([h for h in hits if counts_on(h[0], p)])
                   for p in sorted(set(PLATFORMS) | seen_platforms)}
    target = norm_platform(platform)
    shown = [h for h in hits if target is None or counts_on(h[0], target)]
    grouped = {}
    for item, verdict, why in shown:
        head = ' '.join(clean(item['text']).split())[:90]
        key = (central_day(item['at']).isoformat(), head[:50].lower())
        rank = 2 if verdict == 'STORY' else 1
        old = grouped.get(key)
        if old is None or rank > old['rank']:
            platforms = old['platforms'] if old else set()
            grouped[key] = {'rank': rank, 'verdict': verdict, 'why': why, 'day': key[0], 'headline': head,
                            'platforms': platforms, 'source': item['source']}
        grouped[key]['platforms'].add(item['platform'])
    matches = sorted(grouped.values(), key=lambda m: (-m['rank'], m['day']))
    for m in matches:
        m['platforms'] = sorted(p for p in m['platforms'] if p)
        del m['rank']
    return {'verdict': worst(shown), 'matches': matches, 'platform': target,
            'by_platform': by_platform,
            'clear_platforms': [p for p, v in by_platform.items() if v == 'CLEAR'],
            'anchors': {k: sorted(v) if isinstance(v, set) else [' '.join(n) for n in v] if k == 'names' else v
                        for k, v in mine.items() if k != 'entities'},
            'window': [central_day(since).isoformat(), central_day(now).isoformat()], 'compared': len(pool)}


ITEM_ALERT = re.compile(r'alert-tx-\d{4}-\d+')


def exempt(edition_id):
    """Recap and status formats: checked and printed, never blocked. A weekly roundup and a moved-bill
    alert are; a record-item alert (`alert-tx-2026-0418`) is a story and is not (December 8th, 2026)."""
    edition_id = edition_id or ''
    if ITEM_ALERT.fullmatch(edition_id):
        return False
    return edition_id.startswith('weekly-') or edition_id.startswith('alert-')


def edition_day(edition_id):
    m = re.search(r'(\d{4}-\d{2}-\d{2})', edition_id or '')
    return datetime.fromisoformat(m.group(1)).date() if m else None


def spill(first_moment, landing):
    """Reason a copy of an edition lands on a later Central day than its first post, or None."""
    if first_moment is None or landing is None:
        return None
    first, day = central_day(first_moment), central_day(landing)
    if day > first:
        return ('this copy would land on ' + day.isoformat() + ', after the edition first ran on '
                + first.isoformat() + '; a story runs one day, so a late copy is dropped, not delayed')
    return None


def log_override(record, path=None):
    """Append one override locally, then save every local line to the durable branch at once.

    A failed push never blocks a post: the line stays in the local cache, is retried by the next
    override or by `story_guard.py overrides --sync`, and a warning goes to stderr."""
    path = Path(path or OVERRIDES)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as stream:
        stream.write(json.dumps(record, sort_keys=True, ensure_ascii=False) + '\n')
    if path.resolve() == DEFAULT_OVERRIDES.resolve() and not os.environ.get('STORY_GUARD_NO_PUSH'):
        try:
            sync_overrides(REPO_ROOT, path)
        except Exception as error:  # noqa: BLE001 - the record is kept locally and retried
            sys.stderr.write('story_guard: override kept locally, durable save failed (' + str(error)
                             + '); run `python3 scripts/story_guard.py overrides --sync`\n')


def _git(repo, *args, data=None, check=True):
    result = subprocess.run(['git', '-C', str(repo), *args], input=data, capture_output=True,
                            timeout=90, env={**os.environ, **OWNER_GIT}, check=False)
    if check and result.returncode:
        raise RuntimeError('git ' + args[0] + ' failed: ' + result.stderr.decode(errors='replace').strip()[:200])
    return result


def durable_overrides(repo=None):
    """(commit or None, [lines]) of the durable override log on its branch."""
    repo = repo or REPO_ROOT
    listing = _git(repo, 'ls-remote', '--heads', 'origin', OVERRIDES_REF).stdout.decode().strip()
    if not listing:
        return None, []
    sha = listing.split()[0]
    private = 'refs/story-guard-read/' + uuid4().hex
    try:
        _git(repo, 'fetch', '--quiet', '--no-tags', '--no-write-fetch-head', 'origin', OVERRIDES_REF + ':' + private)
        commit = _git(repo, 'rev-parse', private + '^{commit}').stdout.decode().strip()
        raw = _git(repo, 'show', commit + ':' + OVERRIDES_FILE).stdout.decode('utf-8')
        return commit, [line for line in raw.splitlines() if line.strip()]
    finally:
        if _git(repo, 'rev-parse', '--verify', '--quiet', private, check=False).returncode == 0:
            _git(repo, 'update-ref', '-d', private)


def local_overrides(path=None):
    path = Path(path or OVERRIDES)
    if not path.exists():
        return []
    return [line for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]


def sync_overrides(repo=None, path=None, attempts=4):
    """Push every local override line the branch does not hold yet. Fast-forward only, never forced;
    a push that lost a race re-reads the branch and tries again. Returns the number of lines added."""
    repo = repo or REPO_ROOT
    for _ in range(attempts):
        parent, durable = durable_overrides(repo)
        held = set(durable)
        missing = [line for line in dict.fromkeys(local_overrides(path)) if line not in held]
        if not missing:
            return 0
        body = ('\n'.join(durable + missing) + '\n').encode('utf-8')
        blob = _git(repo, 'hash-object', '-w', '--stdin', data=body).stdout.decode().strip()
        tree = _git(repo, 'mktree', data=('100644 blob ' + blob + '\t' + OVERRIDES_FILE + '\n').encode()).stdout.decode().strip()
        args = ['commit-tree', tree, '-m', 'Record story rule overrides']
        if parent:
            args += ['-p', parent]
        commit = _git(repo, *args).stdout.decode().strip()
        pushed = _git(repo, 'push', '--porcelain', '--quiet', '--no-follow-tags', 'origin',
                      commit + ':' + OVERRIDES_REF, check=False)
        if pushed.returncode == 0:
            return len(missing)
        report = pushed.stdout.decode(errors='replace') + pushed.stderr.decode(errors='replace')
        if 'non-fast-forward' not in report and 'fetch first' not in report and 'stale info' not in report:
            raise RuntimeError('override push refused: ' + report.strip()[:200])
    raise RuntimeError('override push kept losing races; the lines stay local')


def operator_ok(operator):
    """A post the owner asked for directly names what he asked for: never empty."""
    return isinstance(operator, str) and len(operator.strip()) >= 3


def decide(result, edition_id=None, major=None, operator=None):
    """(allowed: bool, reason: str). Blocks STORY and TOPIC on the checked platform unless exempt,
    a major reason is given, or the owner asked for the post directly (`operator`)."""
    where = (' on ' + result['platform']) if result.get('platform') else ''
    if result['verdict'] == 'CLEAR':
        return True, 'clear' + where
    first = result['matches'][0]
    told = (first['verdict'].lower() + ' told' + where + ' on ' + first['day'] + ' (' + first['why'] + '): '
            + first['headline'][:70])
    if operator_ok(operator):
        return True, 'owner asked for this post directly (' + operator.strip()[:120] + '), match noted: ' + told
    if exempt(edition_id):
        return True, 'recap format, match noted: ' + told
    if major and len(major.strip()) >= 20:
        return True, 'major new development: ' + major.strip()
    return False, 'repeat of a ' + told


# ---------------------------------------------------------------- CLI

def api_reader():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import upload_post_rest
    return lambda route, query: upload_post_rest.read(route, query)


def edition_ids(edition_id):
    """Request and job IDs this repository already sent for the edition, so a resumed run never
    refuses its own posts."""
    if not edition_id:
        return set()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from upload_post_state import GitState, REPOSITORIES
    for repository in sorted(REPOSITORIES):
        try:
            records = GitState(REPO_ROOT, repository).records(edition_id)
        except Exception:  # noqa: BLE001 - the other brand repository's remote, or no state yet
            continue
        return {v for entry in records for v in ((entry.get('result') or {}).get('request_id'),
                                                 (entry.get('result') or {}).get('job_id')) if v}
    return set()


def print_result(result, allowed, reason, stream=sys.stdout):
    stream.write('VERDICT ' + result['verdict'] + ('' if allowed or result['verdict'] == 'CLEAR' else ' (BLOCKED)')
                 + (' on ' + result['platform'] if result.get('platform') else ' on some platform' if result['verdict'] != 'CLEAR' else '')
                 + '\n')
    stream.write('window ' + ' to '.join(result['window']) + ', ' + str(result['compared']) + ' posts compared\n')
    stream.write('anchors ' + json.dumps({k: v for k, v in result['anchors'].items() if v}, ensure_ascii=False) + '\n')
    for m in result['matches'][:5]:
        stream.write('  ' + m['verdict'] + ' ' + m['day'] + ' [' + ', '.join(m['platforms']) + '] ' + m['why']
                     + '\n      ' + m['headline'] + '\n')
    stream.write(reason + '\n')


def recent(items):
    """Stories told in the window, one row per story and day (its platforms merged), for a picker."""
    vocab = vocabulary([i['text'] for i in items]) | GENERIC
    rows = []
    for item in sorted(items, key=lambda i: i['at']):
        a = anchors(item['text'], vocab)
        day = central_day(item['at']).isoformat()
        for row in rows:
            if row['day'] == day and compare(a, row['_anchors'])[0] == 'STORY':
                row['platforms'].add(item['platform'])
                break
        else:
            rows.append({'day': day, 'headline': ' '.join(clean(item['text']).split())[:100],
                         'platforms': {item['platform']}, '_anchors': a,
                         'anchors': sorted({' '.join(n) for n in a['names']} | a['places'] | a['concepts']
                                           | {b[5:].upper() for b in a['bills']})[:10]})
    return [{k: (sorted(p for p in v if p) if k == 'platforms' else v) for k, v in r.items() if k != '_anchors'}
            for r in rows]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('check', 'recent'):
        p = sub.add_parser(name)
        p.add_argument('--history-file', action='append', default=[],
                       help='saved MCP get_history or list_scheduled JSON (one-off posts); repeatable')
        p.add_argument('--no-ledger', action='store_true',
                       help='never compare the ledger (by default it stands in only when live coverage is empty)')
    c = sub.choices['check']
    c.add_argument('--text', help='headline and lead of the candidate story')
    c.add_argument('--text-file', help='file with the candidate headline and lead (or copy.json)')
    c.add_argument('--edition-id', default='')
    c.add_argument('--exclude-deck-date', help="the deck's own ledger date at publish")
    c.add_argument('--major', help='why this is a major new development (logged); at least 20 characters')
    c.add_argument('--platform', action='append', default=[],
                   help='platform the post goes to (repeatable); default every Texas platform. '
                        'The rule is per platform: exit 0 while any of them is clear')
    c.add_argument('--operator', help="what the owner asked for, when he asked for this post directly. "
                                      "Such a post is never blocked by this rule (logged)")
    o = sub.add_parser('overrides', help='print the durable override log (the repeats let through, with reasons)')
    o.add_argument('--days', type=int, default=0, help='only the last N days (default all)')
    o.add_argument('--sync', action='store_true', help='first push any local line the durable log does not hold')
    sub.add_parser('self-test')
    args = parser.parse_args(argv)
    if args.command == 'self-test':
        return self_test()
    if args.command == 'overrides':
        return print_overrides(args.days, args.sync)
    now = now_utc()
    operator = getattr(args, 'operator', None)
    try:
        items = history_file_items(args.history_file, now) if args.history_file else coverage(api_reader(), now)
    except (RuntimeError, OSError, ValueError) as error:
        if args.command == 'check' and operator_ok(operator):
            print('coverage unreadable (' + str(error) + '); the owner asked for this post directly, so it goes out unchecked')
            log_override({'at': now.isoformat(), 'edition_id': args.edition_id, 'operator': operator.strip(),
                          'verdict': 'UNCHECKED', 'reason': 'owner asked for this post directly'})
            return 0
        print('BLOCKED coverage unreadable (' + str(error) + '); nothing may be picked or posted on an unchecked story',
              file=sys.stderr)
        return 2
    if not args.no_ledger:
        items += ledger_items(central_day(now))
    if args.command == 'recent':
        for row in recent(items):
            print(row['day'], '[' + ', '.join(row['platforms']) + ']', row['headline'])
            print('    anchors:', ', '.join(row['anchors']))
        return 0
    text = args.text or ''
    if args.text_file:
        text += '\n' + Path(args.text_file).read_text(encoding='utf-8')
    if not text.strip():
        parser.error('check needs --text or --text-file')
    exclude = edition_ids(args.edition_id) if not args.history_file else ()
    targets = [norm_platform(p) for p in args.platform] or list(PLATFORMS)
    result = check(text, items, now, exclude_ids=exclude, exclude_deck_date=args.exclude_deck_date)
    clear, blocked, passed = [], [], []
    for platform in targets:
        mine = check(text, items, now, exclude_ids=exclude, exclude_deck_date=args.exclude_deck_date,
                     platform=platform)
        allowed, reason = decide(mine, args.edition_id, args.major, operator)
        if mine['verdict'] == 'CLEAR':
            clear.append(platform)
        elif allowed:
            passed.append((platform, mine, reason))
        else:
            blocked.append((platform, reason))
    for platform, mine, reason in passed:
        if exempt(args.edition_id):
            continue
        log_override({'at': now.isoformat(), 'edition_id': args.edition_id, 'platform': platform,
                      'verdict': mine['verdict'],
                      **({'operator': operator.strip()} if operator_ok(operator) else {'reason': (args.major or '').strip()}),
                      'matches': [m['day'] + ' ' + m['headline'][:80] for m in mine['matches'][:5]]})
    allowed = bool(clear or passed)
    print_result(result, True, 'per platform, seven days each:')
    for platform in clear:
        print('  ' + platform + ': clear')
    for platform, _, reason in passed:
        print('  ' + platform + ': allowed, ' + reason)
    for platform, reason in blocked:
        print('  ' + platform + ': SKIP, ' + reason)
    if not allowed:
        print('BLOCKED on every platform it would go to; pick another story')
    elif blocked:
        print('post on ' + ', '.join(clear + [p for p, _, _ in passed]) + '; the publish helper skips '
              + ', '.join(p for p, _ in blocked))
    return 0 if allowed else 3


# ---------------------------------------------------------------- self-test

def _item(day, hour, platform, text, ids=()):
    moment = datetime.fromisoformat(day).replace(hour=hour, tzinfo=ZONE)
    return {'at': moment, 'platform': platform, 'text': text, 'source': 'posted', 'ids': set(ids)}


def print_overrides(days=0, sync=False):
    """Print the durable override log, then any local line it does not hold yet. Exit 2 when the
    durable log cannot be read, 1 when local lines are still unsaved, else 0."""
    if sync:
        try:
            added = sync_overrides()
            print('saved ' + str(added) + ' local line(s) to the durable log')
        except Exception as error:  # noqa: BLE001
            print('sync failed: ' + str(error), file=sys.stderr)
    try:
        _, durable = durable_overrides()
    except Exception as error:  # noqa: BLE001
        print('BLOCKED durable override log unreadable (' + str(error) + ')', file=sys.stderr)
        return 2
    cutoff = (datetime.now(timezone.utc) - timedelta(days=days)) if days else None

    def keep(line):
        if cutoff is None:
            return True
        try:
            at = datetime.fromisoformat(json.loads(line)['at'].replace('Z', '+00:00'))
            return at.astimezone(timezone.utc) >= cutoff
        except (ValueError, KeyError, TypeError, AttributeError):
            return True
    unsaved = [line for line in dict.fromkeys(local_overrides(DEFAULT_OVERRIDES)) if line not in set(durable)]
    for line in durable:
        if keep(line):
            print(line)
    for line in unsaved:
        print('UNSAVED ' + line)
    print(str(len(durable)) + ' durable override(s), ' + str(len(unsaved)) + ' unsaved', file=sys.stderr)
    return 1 if unsaved else 0


def durable_self_test():
    """The override log round trip against a throwaway origin: saved at once, appended, raced, deduped."""
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        origin, a, b = tmp / 'origin.git', tmp / 'a', tmp / 'b'
        subprocess.run(['git', 'init', '--quiet', '--bare', str(origin)], check=True)
        for clone in (a, b):
            subprocess.run(['git', 'init', '--quiet', str(clone)], check=True)
            _git(clone, 'remote', 'add', 'origin', str(origin))
        la, lb = a / 'overrides.jsonl', b / 'overrides.jsonl'
        la.write_text('{"n": 1}\n', encoding='utf-8')
        good = sync_overrides(a, la) == 1 and durable_overrides(a)[1] == ['{"n": 1}']
        lb.write_text('{"n": 2}\n', encoding='utf-8')
        good &= sync_overrides(b, lb) == 1          # another run, its own fresh copy
        la.write_text('{"n": 1}\n{"n": 3}\n', encoding='utf-8')
        good &= sync_overrides(a, la) == 1 and sync_overrides(a, la) == 0
        good &= durable_overrides(b)[1] == ['{"n": 1}', '{"n": 2}', '{"n": 3}']
        return good


def self_test():
    """Replays the repeats of November 30th to December 7th, 2026 and the pairs that must stay apart."""
    now = datetime(2026, 12, 7, 20, tzinfo=ZONE)
    week = [
        _item('2026-12-05', 9, 'linkedin', "Nobody was driving. The car still reported the pothole. In Austin, Waymo cars now report the potholes they hit to the city."),
        _item('2026-12-06', 9, 'x', "Kodiak sand trucks with nobody in the cab already haul frac sand on Permian Basin lease roads."),
        _item('2026-12-04', 9, 'linkedin', "31% of ERCOT's tested large computational loads rode through. Updated models for Batch Zero large load projects."),
        _item('2026-12-06', 10, 'x', 'Foxconn in Houston will be the first to build NVIDIA\'s DSX POD containers for Vera Rubin.', ids={'req-foxconn'}),
        _item('2026-12-05', 11, 'linkedin', 'Parents took Google to court in Marshall, Texas. The fight over AI in classrooms reached federal court.'),
        _item('2026-12-07', 8, 'linkedin', 'Austin parks camera trailers, the AI switched off. Austin City Council voted to turn off the AI in its park camera trailers.'),
        _item('2026-12-06', 12, 'linkedin', 'Texas HB 1201 would require frontier AI developers to report "rogue" incidents to the attorney general.'),
        _item('2026-11-29', 9, 'linkedin', 'Old story outside the window about Kodiak trucks in the Permian Basin.'),
        _item('2026-12-06', 15, 'x', 'Texas A&M is using machine learning to read eggshells in commercial hatcheries.'),
        _item('2026-12-07', 9, 'linkedin', 'RoboTTT, a robot built at UT Austin, learned to play table tennis against people.'),
        _item('2026-12-04', 9, 'linkedin', 'Researchers at UT Arlington are tracking screwworm flies with a new trap network.'),
    ]
    cases = [
        # (candidate, expected verdict, label)
        ("Tesla expanded its Robotaxi service area in Austin from 442.5 to 690.1 square miles.", 'TOPIC', 'robotaxi a day after Waymo'),
        ("Waabi's autonomous trucks now haul cement from Dallas to Crusoe's West Texas campus.", 'TOPIC', 'autonomous trucks same week'),
        ("ERCOT has collected details from more than 400 data center projects in its large load queue.", 'STORY', 'ERCOT large loads again'),
        ('Foxconn Houston builds the first NVIDIA DSX POD units, arriving with Vera Rubin inside.', 'STORY', 'Foxconn deck spilled to X'),
        ('Parents sued Google in federal court in Marshall over AI in classrooms.', 'STORY', 'Google Marshall suit next day'),
        ('The Austin City Council approved its first noise rules for large data centers, 55 decibels by day.', 'CLEAR', 'Austin cameras vs Austin data center noise'),
        ('Texas SB 481 would cap what an insurer may deny with an algorithm.', 'CLEAR', 'HB 1201 vs SB 481'),
        ('Texas HB 1201 gets a hearing date in the House committee.', 'STORY', 'same bill'),
        ('Galveston police test AI on cold case homicides with a new genealogy tool.', 'CLEAR', 'fresh story'),
        ('Kodiak trucks expand across the Permian Basin.', 'STORY', 'inside the window, not the old one'),
        ('ERCOT collected data from 400+ Texas data center projects and asked each to go public.', 'STORY', 'ERCOT data center queue again'),
        ('A Texas A&M AgriLife digital twin of a South Texas cotton field said harvest in June.', 'CLEAR', 'same university, other research'),
        ('A Spring restaurant lost its only server, so the owner, a former Google engineer, built a robot.', 'CLEAR', 'one shared big name is not a story'),
        # December 9th, 2026: "UT" is the system's prefix, not a named thing. Two different UT Austin
        # stories held all three velocity posts that night; the campus is already the place.
        ('ClearDay, a UT Austin tool, reads the sky for clear days to schedule solar work.', 'CLEAR', 'UT Austin, another story'),
        ('UT Arlington opened an AI lab where students sort hundreds of floor plans for one building.', 'CLEAR', 'UT Arlington, another story'),
        ('RoboTTT at UT Austin now beats club players at table tennis.', 'STORY', 'the same UT Austin robot again'),
    ]
    failed = 0
    for text, want, label in cases:
        got = check(text, week, now)
        mark = 'ok ' if got['verdict'] == want else 'FAIL'
        failed += got['verdict'] != want
        print(mark, label, '->', got['verdict'], (got['matches'][0]['why'] if got['matches'] else ''))
    # Own edition's earlier platforms never count against it.
    own = check('Foxconn in Houston builds NVIDIA DSX POD containers.', week, now, exclude_ids={'req-foxconn'})
    failed += own['verdict'] != 'CLEAR'
    print('ok ' if own['verdict'] == 'CLEAR' else 'FAIL', 'own edition excluded ->', own['verdict'])
    # A copy that lands the next Central day is dropped; the same day passes.
    first = datetime(2026, 12, 7, 9, tzinfo=ZONE)
    late = spill(first, datetime(2026, 12, 8, 8, tzinfo=ZONE))
    same = spill(first, datetime(2026, 12, 7, 22, 30, tzinfo=ZONE))
    failed += late is None or same is not None
    print('ok ' if late and same is None else 'FAIL', 'next-day spill dropped, same-day copy kept')
    # Blocks unless exempt or a written major reason; short reasons do not pass.
    blocked = decide(check('ERCOT large loads queue passes 400 projects.', week, now), '2026-12-08')
    weekly = decide(check('ERCOT large loads queue passes 400 projects.', week, now), 'weekly-2026-12-11')
    major = decide(check('ERCOT large loads queue passes 400 projects.', week, now), '2026-12-08',
                   'ERCOT ordered rolling outages for large loads on Dec 8, the first time ever')
    terse = decide(check('ERCOT large loads queue passes 400 projects.', week, now), '2026-12-08', 'big')
    good = not blocked[0] and weekly[0] and major[0] and not terse[0]
    failed += not good
    print('ok ' if good else 'FAIL', 'blocks, recap exempt, major passes with a reason, terse reason refused')
    # A record-item alert is a story (December 8th, 2026): it repeats like any post. A moved-bill alert
    # stays a status format.
    item_alert = decide(check('ERCOT large loads queue passes 400 projects.', week, now), 'alert-tx-2026-0418')
    bill_alert = decide(check('Texas HB 1201 moved in committee.', week, now), 'alert-hb-1201-2026-12-07-referred')
    good = not item_alert[0] and bill_alert[0]
    failed += not good
    print('ok ' if good else 'FAIL', 'a record-item alert is blocked on a repeat, a bill-move alert is not')
    # Per platform (owner, December 8th, 2026): the Foxconn story ran on X on Dec 6th, so it is a
    # repeat on X and clear on LinkedIn and every other platform.
    fox = 'Foxconn Houston builds the first NVIDIA DSX POD units, arriving with Vera Rubin inside.'
    on_x = check(fox, week, now, platform='x')
    on_li = check(fox, week, now, platform='linkedin')
    anywhere = check(fox, week, now)
    good = (on_x['verdict'] == 'STORY' and on_li['verdict'] == 'CLEAR' and anywhere['verdict'] == 'STORY'
            and anywhere['by_platform']['x'] == 'STORY' and 'linkedin' in anywhere['clear_platforms']
            and 'instagram' in anywhere['clear_platforms'] and not decide(on_x, '2026-12-08')[0]
            and decide(on_li, '2026-12-08')[0])
    failed += not good
    print('ok ' if good else 'FAIL', 'per platform: told on X blocks X only, LinkedIn and the rest stay clear')
    # The robotaxi beat ran on LinkedIn (Waymo, Dec 5th), so Tesla's robotaxi story is a topic repeat
    # there and clear on X.
    tesla = "Tesla expanded its Robotaxi service area in Austin from 442.5 to 690.1 square miles."
    good = check(tesla, week, now, platform='linkedin')['verdict'] == 'TOPIC' and check(tesla, week, now, platform='x')['verdict'] == 'CLEAR'
    failed += not good
    print('ok ' if good else 'FAIL', 'per platform: a topic told on LinkedIn blocks LinkedIn only')
    # Platform names are matched however they are written.
    good = check(fox, week, now, platform='Twitter')['verdict'] == 'STORY'
    failed += not good
    print('ok ' if good else 'FAIL', 'platform aliases (Twitter is X)')
    # The ledger knows no platform: set aside while live coverage exists, counted everywhere when not.
    ledger_row = {'at': datetime(2026, 12, 6, 12, tzinfo=ZONE), 'platform': 'deck ledger', 'source': 'ledger',
                  'text': 'SB 481 insurer algorithm denials', 'ids': set(), 'deck_date': '2026-12-06'}
    sb481 = 'Texas SB 481 would cap what an insurer may deny with an algorithm.'
    with_live = check(sb481, week + [ledger_row], now, platform='x')['verdict']
    ledger_only = check(sb481, [ledger_row], now, platform='x')['verdict']
    good = with_live == 'CLEAR' and ledger_only == 'STORY'
    failed += not good
    print('ok ' if good else 'FAIL', 'ledger is a fallback only, counted on every platform when live coverage is missing')
    # A post the owner asked for directly is never blocked, on any platform (owner, December 8th, 2026).
    asked = decide(on_x, '2026-12-08', operator='T asked to post the Foxconn story now')
    empty = decide(on_x, '2026-12-08', operator='  ')
    good = asked[0] and 'owner asked' in asked[1] and not empty[0]
    failed += not good
    print('ok ' if good else 'FAIL', 'owner-requested post passes, an empty request does not')
    # Music credit lines and links never make two stories one.
    a = anchors('Robot counts the corn.\nMusic: Kevin MacLeod (incompetech.com), licensed under CC BY 4.0')
    good = 'kevin' not in a['entities'] and 'macleod' not in a['entities']
    failed += not good
    print('ok ' if good else 'FAIL', 'music credit stripped')
    try:
        good = durable_self_test()
    except Exception as error:  # noqa: BLE001
        print('durable log error:', error)
        good = False
    failed += 0 if good else 1
    print('ok ' if good else 'FAIL', 'override log saved by the run that writes it, raced and deduped')
    print('FAILED ' + str(failed) if failed else 'all passed')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
