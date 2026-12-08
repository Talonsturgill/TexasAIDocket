#!/usr/bin/env python3
"""View loop for the Texas brand: Texas AI Docket decks and Texas AI Dispatch films.

Every night the brand's own routine runs two steps:

  directive  reads Upload-Post history and the stored per-post analytics, scores every
             Texas feed post against its own platform and format at a comparable age, and
             writes <out>/scorecard.md, <out>/scorecard.json (numbers, private) and
             <out>/directive.json (labels only, no numbers).
  refresh    live-reads the brand's young posts and its posts at milestone ages. Each live
             read stores a dated snapshot in Upload-Post's own cache, which is the history
             the next night's scorecard compares ages against.

December 8th, 2026 analytics review: the loop also watches each Reel format's opening. Instagram
reports a 3-second skip rate per Reel, the share of viewers who swipe away in the first three
seconds, and it widens a Reel past its first test audience only when few people skip. The
scorecard shows every Reel format's skip rate and the follows each format earned, and the
directive's `opening_watch` names the formats this brand makes whose openings sit above the line.
It reads nothing new: the skip rate and follows come in the same cached reads as the views.

Privacy: this repository is public. Account numbers stay in out/ (gitignored) and in the
provider's cache. Never commit the scorecard or copy its numbers into records, prompts,
pull requests, captions or worker packets. The directive holds only labels and dates.

Never blocks a run. Any failure prints one reason line and still writes a directive with
confidence "none", so the run carries on exactly as before.

Authentication is injected by Claude cloud Network secrets for api.upload-post.com, the same
way scripts/upload_post_rest.py works. No credential argument, header or environment lookup.
"""
import argparse
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import re
import statistics
import subprocess
import sys
import tempfile
import time
from urllib.parse import quote, urlencode

BASE = 'https://api.upload-post.com/api'
PROFILE = 'default'
TEXAS_LINKEDIN = '78748279'
CENTRAL = dt.timezone(dt.timedelta(hours=-6))
WINDOW_DAYS = 35
STATE_BRANCH = 'claude/social-delivery-state-v1'
STATE_REPOS = {'dispatch': 'Talonsturgill/TexasAIDispatch', 'docket': 'Talonsturgill/TexasAIDocket'}
# The view number each platform reports for a feed post, in order of preference.
VIEW_FIELDS = {
    'instagram': ('views',), 'facebook': ('views', 'impressions'), 'youtube': ('views',),
    'tiktok': ('views',), 'linkedin': ('impressions',), 'x': ('impressions',),
    'threads': ('views',), 'bluesky': ('views', 'impressions'), 'pinterest': ('impressions', 'views'),
}
# Platforms whose reach decides what the brand makes. X, Threads and the rest are reported only.
LEAD = {'dispatch': ('instagram', 'facebook', 'youtube', 'tiktok'),
        'docket': ('instagram', 'facebook', 'youtube', 'tiktok', 'linkedin')}
# YouTube counts settle later, so a post is mature from day 3 there and day 2 elsewhere.
MATURE_DAYS = {'youtube': 3.0}
MILESTONES = (5, 7, 10, 14, 21, 28)
# A label earns a lean only with enough editions, a clear lift and a consistent direction.
MIN_N, LIFT, CONSISTENT = 5, 1.4, 0.7
TOPICS = {
    'public_safety': r'\b(911|dispatch(er)?|emergenc\w*|wildfire|fire|smoke|police|sheriff|flood\w*|rescue|trauma|non-emergency)\b',
    'health': r'\b(hospital|patients?|scan|cancer|clinic\w*|medical|health|nurses?|doctors?|lung|surgeon)\b',
    'city_services': r'\b(city|cities|water|leaks?|trash|streets?|county|utility|utilities|road|pothole|library|transit)\b',
    'industry_energy': r'\b(refiner\w*|oil|drill\w*|steam|grid|power|solar|pipeline|factory|manufactur\w*|semiconductor|chips?|plant)\b',
    'schools': r'\b(schools?|isd|students?|teachers?|staar|classroom)\b',
    'research': r'\b(universit\w*|researchers?|lab|rice|a&m|ut austin|texas tech|study|professor|sensor)\b',
    'logistics': r'\b(trucks?|freight|port|warehouse|deliver\w*|boxes|box|shipping|driverless|waymo)\b',
    'agriculture': r'\b(farm\w*|cotton|crops?|cattle|ranch\w*|harvest)\b',
    'space': r'\b(mars|nasa|space|orbit)\b',
    'policy_money': r'\b(tax\w*|law|bill|legislat\w*|court|abatement|levy|budget|agency|contract)\b',
}
OPENINGS = ('question', 'statement')
LENGTH_WATCH = ('not_enough_yet', 'short_band_trailing', 'short_band_leading', 'even')
CONFIDENCE = ('none', 'low', 'medium')
# Openings (December 8th, 2026). Instagram's 3-second skip rate, as a percentage. The review that
# day found Texas Reels at or under this line reaching many times the people of the Reels above
# it, in every format, so the line is a pass mark for the first three seconds. The scorecard keeps
# checking it: its "line check" row shows reach on each side of the line every night.
SKIP_LINE = 30.0
OPENING_DAYS = 21
OPENING_MIN_AGE = 1.0   # days; the skip rate is settled once the first test audience has seen it
REEL_FORMATS = ('film', 'deck_reel', 'velocity', 'roundup', 'oneoff')
MAKES = {'dispatch': ('film',), 'docket': ('deck_reel', 'velocity', 'roundup')}


# ---------------------------------------------------------------- provider reads

def get(path, query=None):
    """One curl GET. Never follows redirects, reads curlrc or prints request details."""
    url = BASE + path + ('?' + urlencode(query) if query else '')
    args = ['curl', '--disable', '--silent', '--show-error', '--retry', '0',
            '--connect-timeout', '20', '--max-time', '90', '--proto', '=https',
            '--header', 'Accept: application/json', '--write-out', '\n%{http_code}', url]
    result = subprocess.run(args, capture_output=True, text=True, timeout=100, check=False)
    if result.returncode:
        raise RuntimeError('transport failed with curl exit ' + str(result.returncode))
    raw, status = result.stdout.rsplit('\n', 1)
    code = int(status)
    try:
        body = json.loads(raw)
    except ValueError:
        body = None
    return code, body


def read_history(today):
    rows, oldest = [], today - dt.timedelta(days=WINDOW_DAYS)
    for page in range(1, 30):
        code, body = get('/uploadposts/history', {'profile_username': PROFILE, 'page': page, 'limit': 100})
        if code != 200 or not isinstance(body, dict):
            raise RuntimeError('history read returned HTTP ' + str(code))
        batch = body.get('history') or []
        rows += batch
        stamps = [parse_time(r.get('upload_timestamp')) for r in batch]
        if not batch or min(s for s in stamps if s).date() < oldest:
            break
    return rows


def read_cached(today):
    rows, cursor = [], None
    since = (today - dt.timedelta(days=WINDOW_DAYS)).isoformat()
    for _ in range(60):
        query = {'user': PROFILE, 'since': since, 'until': today.isoformat(), 'limit': 200}
        if cursor:
            query['cursor'] = cursor
        code, body = get('/uploadposts/post-analytics/cached', query)
        if code != 200 or not isinstance(body, dict):
            raise RuntimeError('cached analytics read returned HTTP ' + str(code))
        rows += body.get('posts') or []
        cursor = body.get('next_cursor')
        if not body.get('has_more') or not cursor:
            break
    return rows


def read_state():
    """request_id -> brand from each Texas repository's public delivery state branch."""
    out = {}
    for brand, repo in STATE_REPOS.items():
        raw = None
        url = 'https://raw.githubusercontent.com/' + repo + '/refs/heads/' + STATE_BRANCH + '/state.json'
        fetched = subprocess.run(['curl', '--disable', '--silent', '--fail', '--max-time', '60', '--proto', '=https', url],
                                 capture_output=True, timeout=70, check=False)
        if fetched.returncode == 0:
            raw = fetched.stdout
        else:
            try:
                with tempfile.TemporaryDirectory(prefix='view-state-') as scratch:
                    git = ['git', '-c', 'credential.interactive=never', '-C', scratch]
                    env = {**os.environ, 'GIT_TERMINAL_PROMPT': '0'}
                    subprocess.run(git + ['init', '--quiet'], check=True, capture_output=True, env=env, timeout=15)
                    subprocess.run(git + ['fetch', '--quiet', '--depth=1', '--no-tags',
                                          'https://github.com/' + repo + '.git', STATE_BRANCH],
                                   check=True, capture_output=True, env=env, timeout=60)
                    raw = subprocess.run(git + ['show', 'FETCH_HEAD:state.json'], check=True, capture_output=True,
                                         env=env, timeout=15).stdout
            except Exception as exc:  # the title heuristic covers a missing branch
                print('view_loop: state for ' + brand + ' unavailable (' + type(exc).__name__ + ')', file=sys.stderr)
        if raw:
            try:
                out.update(state_map(json.loads(raw), brand))
            except ValueError:
                print('view_loop: state for ' + brand + ' unreadable', file=sys.stderr)
    return out


def state_map(state, brand):
    out = {}
    for item in (state.get('deliveries') or {}).values():
        result = item.get('result') or {}
        identity = item.get('identity') or {}
        if identity.get('placement', 'feed') != 'feed':
            continue
        # A scheduled post's receipt can carry its job_id, and history rows carry both IDs.
        for key in (result.get('request_id'), result.get('job_id')):
            if key:
                out[key] = {'brand': brand, 'edition': identity.get('edition_id')}
    return out


# ---------------------------------------------------------------- shaping

def parse_time(value):
    if not value:
        return None
    value = str(value).replace('Z', '+00:00')
    try:
        stamp = dt.datetime.fromisoformat(value)
    except ValueError:
        return None
    return stamp if stamp.tzinfo else stamp.replace(tzinfo=dt.timezone.utc)


def is_story(row):
    url = row.get('post_url') or ''
    return '/stories/' in url or (row.get('platform') == 'facebook' and not url)


def norm_title(text):
    first = (text or '').strip().split('\n')[0].lower()
    return re.sub(r'[^a-z0-9 ]+', '', first)[:48]


def texas_posts(history, state):
    """Texas feed posts keyed by (request_id, platform), each tagged with brand and format."""
    posts = {}
    for row in history:
        rid, platform = row.get('request_id'), row.get('platform')
        if (row.get('profile_username') != PROFILE or not row.get('success') or not rid
                or platform not in VIEW_FIELDS or is_story(row)):
            continue
        known = state.get(rid) or state.get(row.get('job_id'))
        target = str(row.get('target_linkedin_page_id') or '')
        if platform == 'linkedin' and not known and TEXAS_LINKEDIN not in target:
            continue  # the owner's personal LinkedIn posts share this profile
        posted = parse_time(row.get('upload_timestamp'))
        if not posted:
            continue
        title = (row.get('post_title') or '').strip()
        meta = row.get('prevalidation_metadata') or {}
        posts[(rid, platform)] = {
            'request_id': rid, 'platform': platform, 'media_type': row.get('media_type'),
            'posted': posted, 'title': title, 'caption': row.get('post_caption') or '',
            'duration': meta.get('duration'), 'brand': known['brand'] if known else None,
            'edition': known['edition'] if known else None, 'url': row.get('post_url'),
            'client': str(row.get('client') or ''), 'known': bool(known),
        }
    # Without state, a deck is any image or document post, and a video whose first line
    # matches a deck posted within a day is that deck's Reel. Everything else is a film.
    deck_titles = [(norm_title(p['title']), p['posted']) for p in posts.values()
                   if p['brand'] == 'docket' or p['media_type'] in ('photo', 'photos', 'image', 'document')]
    for p in posts.values():
        if p['brand']:
            continue
        if p['client'] not in ('', 'None', 'curl'):
            # Both routines publish through scripts/upload_post_rest.py, which uses curl. A post
            # sent any other way (a hand-built one-off) is neither a film nor a deck, and its
            # numbers would skew both baselines.
            p['brand'] = 'oneoff'
            continue
        if p['media_type'] in ('photo', 'photos', 'image', 'document', 'text'):
            p['brand'] = 'docket' if p['media_type'] != 'text' else 'unknown'
        elif any(t and t == norm_title(p['title']) and abs((s - p['posted']).total_seconds()) < 86400
                 for t, s in deck_titles):
            p['brand'] = 'docket'
        else:
            p['brand'] = 'dispatch'
    for p in posts.values():
        local = p['posted'].astimezone(CENTRAL)
        p['edition'] = p['edition'] or local.date().isoformat()
        p['format'] = format_of(p)
    return posts


def format_of(p):
    if p['brand'] == 'oneoff':
        return 'oneoff'
    if p['brand'] == 'dispatch':
        return 'film'
    if p['brand'] == 'docket':
        if p['media_type'] == 'video':
            edition = p.get('edition') or ''
            return ('velocity' if edition.startswith('velocity-') else
                    'roundup' if edition.startswith('weekly-') else 'deck_reel')
        return 'document' if p['media_type'] == 'document' else 'deck'
    return 'other'


def view_value(platform, metrics):
    for field in VIEW_FIELDS.get(platform, ()):
        value = metrics.get(field)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return None


def attach_snapshots(posts, cached):
    """Each post gets its dated snapshots: one per capture day, the latest that day."""
    by_day = {}
    for row in cached:
        key = (row.get('request_id'), row.get('platform'))
        post = posts.get(key)
        captured = parse_time(row.get('captured_at'))
        views = view_value(key[1], row.get('metrics') or {})
        if not post or not captured or views is None:
            continue
        day = captured.date()
        old = by_day.get((key, day))
        if not old or captured > old['captured']:
            by_day[(key, day)] = {'captured': captured, 'views': views, 'metrics': row.get('metrics') or {},
                                  'age': (captured - post['posted']).total_seconds() / 86400}
    for p in posts.values():
        p['snapshots'] = []
    for (key, _), snap in by_day.items():
        posts[key]['snapshots'].append(snap)
    for p in posts.values():
        p['snapshots'].sort(key=lambda s: s['age'])
        p['latest'] = p['snapshots'][-1] if p['snapshots'] else None


def tags_of(p):
    text = p['title'][:220].lower()
    topics = sorted(t for t, rx in TOPICS.items() if re.search(rx, text))
    first = p['title'].split('\n')[0].strip()
    opening = 'question' if first.endswith('?') or re.search(r'\?\s', first[:120] + ' ') else 'statement'
    duration = p.get('duration')
    length = None
    if p['format'] == 'film' and isinstance(duration, (int, float)):
        length = 'under_60s' if duration < 60 else ('60_to_100s' if duration < 100 else 'over_100s')
    return {'topics': topics or ['other'], 'opening': opening, 'length': length}


# ---------------------------------------------------------------- openings and follows

def skip_of(p):
    value = ((p.get('latest') or {}).get('metrics') or {}).get('reels_skip_rate')
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def openings(posts, today):
    """Instagram 3-second skip rate by Reel format, and reach on each side of SKIP_LINE.

    Formats count only posts the delivery state names (or one-offs), because a guessed format
    would mix a format's openings with another's. The line check uses every mature Reel."""
    cutoff = today - dt.timedelta(days=OPENING_DAYS)
    reels = [p for p in posts.values() if p['platform'] == 'instagram' and p.get('latest')
             and skip_of(p) is not None and p['latest']['age'] >= OPENING_MIN_AGE
             and p['posted'].astimezone(CENTRAL).date() >= cutoff]
    by_format = {}
    for p in reels:
        if p.get('known') or p['format'] == 'oneoff':
            by_format.setdefault(p['format'], []).append(p)
    stats = {}
    for fmt, members in sorted(by_format.items()):
        skips = [skip_of(p) for p in members]
        stats[fmt] = {'n': len(members), 'median_skip': statistics.median(skips),
                      'passing': sum(x <= SKIP_LINE for x in skips),
                      'median_views': statistics.median(p['latest']['views'] for p in members)}
    under = [p['latest']['views'] for p in reels if skip_of(p) <= SKIP_LINE]
    over = [p['latest']['views'] for p in reels if skip_of(p) > SKIP_LINE]
    check = {'under_n': len(under), 'under_median_views': statistics.median(under) if under else None,
             'over_n': len(over), 'over_median_views': statistics.median(over) if over else None}
    return stats, check


# The per-post follow count each platform reports, where it reports one.
FOLLOW_FIELDS = {'tiktok': 'new_followers', 'youtube': 'subscribers_gained', 'instagram': 'follows'}


def follows(posts, today):
    """Follows each format earned per platform over the window, with views for the rate."""
    out = {}
    for p in posts.values():
        field = FOLLOW_FIELDS.get(p['platform'])
        metrics = (p.get('latest') or {}).get('metrics') or {}
        value = metrics.get(field) if field else None
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            continue
        row = out.setdefault((p['platform'], p['format']), {'posts': 0, 'views': 0.0, 'follows': 0.0,
                                                            'profile_views': 0.0})
        row['posts'] += 1
        row['views'] += p['latest']['views']
        row['follows'] += value
        pv = metrics.get('profile_views')
        if isinstance(pv, (int, float)) and not isinstance(pv, bool):
            row['profile_views'] += pv
    return out


def opening_watch(posts, brand, today):
    stats, _ = openings(posts, today)
    return sorted(f for f in MAKES[brand] if f in stats and stats[f]['n'] >= MIN_N
                  and stats[f]['median_skip'] > SKIP_LINE)


# ---------------------------------------------------------------- scoring

def mature(platform, age):
    return age >= MATURE_DAYS.get(platform, 2.0)


def score(posts, today):
    """Index each post's latest views against its platform and format at a comparable age."""
    groups = {}
    for p in posts.values():
        if p['latest']:
            groups.setdefault((p['platform'], p['format']), []).append(p)
    for (platform, _), members in groups.items():
        mature_views = [p['latest']['views'] for p in members if mature(platform, p['latest']['age'])]
        base = statistics.median(mature_views) if len(mature_views) >= 3 else None
        all_snaps = [s for p in members for s in p['snapshots']]
        for p in members:
            age = p['latest']['age']
            if mature(platform, age):
                ref = base
            else:  # young: compare with every sibling's snapshot at a similar age
                near = [s['views'] for s in all_snaps if age * 0.6 <= s['age'] <= age * 1.6 + 0.2]
                ref = statistics.median(near) if len(near) >= 3 else None
            p['index'] = None if not ref else (p['latest']['views'] + 1) / (ref + 1)
            p['mature'] = mature(platform, age)
    editions = {}
    for p in posts.values():
        if p['latest'] and p['brand'] in LEAD and p['platform'] in LEAD[p['brand']]:
            editions.setdefault((p['brand'], p['edition']), []).append(p)
    rows = []
    for (brand, edition), members in editions.items():
        scored = [p for p in members if p.get('index') and p['mature']]
        if not scored:
            continue
        logs = [math.log(p['index']) for p in scored]
        anchor = max(members, key=lambda p: len(p['title']))
        rows.append({'brand': brand, 'edition': edition, 'score': math.exp(sum(logs) / len(logs)),
                     'platforms': len(scored), 'title': anchor['title'].split('\n')[0][:90],
                     'tags': tags_of(anchor), 'posts': members})
    return groups, rows


def tag_effects(rows, brand):
    mine = [r for r in rows if r['brand'] == brand]
    effects = {'topics': {}, 'opening': {}, 'length': {}}
    for r in mine:
        for t in r['tags']['topics']:
            effects['topics'].setdefault(t, []).append(r['score'])
        effects['opening'].setdefault(r['tags']['opening'], []).append(r['score'])
        if r['tags']['length']:
            effects['length'].setdefault(r['tags']['length'], []).append(r['score'])
    middle = statistics.median(r['score'] for r in mine) if mine else 1.0
    out = {}
    for kind, values in effects.items():
        out[kind] = {k: {'n': len(v), 'lift': math.exp(statistics.mean(math.log(x) for x in v)),
                         'above': sum(x > middle for x in v) / len(v)} for k, v in values.items()}
    return out, len(mine)


def build_directive(groups, rows, brand, today, posts=None):
    effects, n = tag_effects(rows, brand)
    explore = int(hashlib.sha256((today.isoformat() + ':' + brand).encode()).hexdigest(), 16) % 4 == 0
    lean = sorted(t for t, e in effects['topics'].items() if t != 'other' and e['n'] >= MIN_N
                  and e['lift'] >= LIFT and e['above'] >= CONSISTENT)
    avoid = sorted(t for t, e in effects['topics'].items() if t != 'other' and e['n'] >= MIN_N
                   and e['lift'] <= 1 / LIFT and e['above'] <= 1 - CONSISTENT)
    opening = None
    q, s = effects['opening'].get('question'), effects['opening'].get('statement')
    if q and s and q['n'] >= MIN_N and s['n'] >= MIN_N:
        ratio = q['lift'] / s['lift']
        opening = 'question' if ratio >= LIFT else ('statement' if ratio <= 1 / LIFT else None)
    length = 'not_enough_yet'
    if brand == 'dispatch':
        short = effects['length'].get('under_60s')
        longer = [e for k, e in effects['length'].items() if k != 'under_60s']
        if short and short['n'] >= MIN_N and longer:
            other = math.exp(sum(math.log(e['lift']) * e['n'] for e in longer) / sum(e['n'] for e in longer))
            ratio = short['lift'] / other
            length = 'short_band_trailing' if ratio <= 1 / LIFT else ('short_band_leading' if ratio >= LIFT else 'even')
    hold = sorted(p for p, f, top, bottom, n in retention_split(groups)
                  if (brand == 'dispatch') == (f == 'film') and n >= 8 and top >= 1.4 * bottom)
    watch = opening_watch(posts, brand, today) if posts else []
    signals = bool(lean or avoid or opening or hold or watch)
    confidence = 'none' if not signals else ('medium' if n >= 12 else 'low')
    return validate({
        'schema': 'texas-view-directive/1', 'brand': brand, 'created_on': today.isoformat(),
        'expires_on': (today + dt.timedelta(days=3)).isoformat(), 'explore_today': explore,
        'lean_topics': lean, 'avoid_topics': avoid, 'lean_opening': opening,
        'length_watch': length, 'hold_platforms': hold, 'opening_watch': watch, 'confidence': confidence,
    })


def empty_directive(brand, today):
    return validate({'schema': 'texas-view-directive/1', 'brand': brand, 'created_on': today.isoformat(),
                     'expires_on': (today + dt.timedelta(days=3)).isoformat(), 'explore_today': False,
                     'lean_topics': [], 'avoid_topics': [], 'lean_opening': None,
                     'length_watch': 'not_enough_yet', 'hold_platforms': [], 'opening_watch': [],
                     'confidence': 'none'})


def validate(d):
    """Labels and dates only. A number or free text in the directive is a bug."""
    keys = {'schema', 'brand', 'created_on', 'expires_on', 'explore_today', 'lean_topics', 'avoid_topics',
            'lean_opening', 'length_watch', 'hold_platforms', 'opening_watch', 'confidence'}
    if set(d) != keys or d['schema'] != 'texas-view-directive/1' or d['brand'] not in LEAD:
        raise ValueError('directive shape')
    dt.date.fromisoformat(d['created_on']), dt.date.fromisoformat(d['expires_on'])
    if type(d['explore_today']) is not bool:
        raise ValueError('explore flag')
    for field in ('lean_topics', 'avoid_topics'):
        if not isinstance(d[field], list) or any(t not in TOPICS for t in d[field]):
            raise ValueError(field)
    if not isinstance(d['hold_platforms'], list) or any(p not in VIEW_FIELDS for p in d['hold_platforms']):
        raise ValueError('hold_platforms')
    if not isinstance(d['opening_watch'], list) or any(f not in REEL_FORMATS for f in d['opening_watch']):
        raise ValueError('opening_watch')
    if set(d['lean_topics']) & set(d['avoid_topics']):
        raise ValueError('topic both lean and avoid')
    if d['lean_opening'] not in (None,) + OPENINGS or d['length_watch'] not in LENGTH_WATCH \
            or d['confidence'] not in CONFIDENCE:
        raise ValueError('label')
    return d


# ---------------------------------------------------------------- scorecard

def scorecard(groups, rows, today, brand, posts=None):
    lines = ['# Texas view scorecard, ' + today.isoformat(), '',
             'Private. Numbers never go into this public repository, its records, PRs or captions.',
             'Index 1.0 is the median post of the same platform and format at a comparable age.', '']
    payload = {'date': today.isoformat(), 'platforms': [], 'editions': []}
    lines += ['## Platforms', '', '| platform | format | posts | mature | median views (mature) | total views |',
              '|---|---|---|---|---|---|']
    for (platform, fmt), members in sorted(groups.items()):
        views = [p['latest']['views'] for p in members]
        mat = [p['latest']['views'] for p in members if p['mature']]
        med = statistics.median(mat) if mat else None
        lines.append('| %s | %s | %d | %d | %s | %d |' % (platform, fmt, len(members), len(mat),
                     '-' if med is None else '%g' % med, sum(views)))
        payload['platforms'].append({'platform': platform, 'format': fmt, 'posts': len(members),
                                     'mature': len(mat), 'median_mature_views': med, 'total_views': sum(views)})
    for b in ('dispatch', 'docket'):
        mine = sorted((r for r in rows if r['brand'] == b), key=lambda r: -r['score'])
        if not mine:
            continue
        lines += ['', '## ' + ('Films' if b == 'dispatch' else 'Decks') + ', best and worst editions', '']
        show = mine[:5] + ([None] if len(mine) > 10 else []) + (mine[-5:] if len(mine) > 5 else [])
        for r in show:
            if r is None:
                lines.append('- ...')
                continue
            per = ', '.join('%s %g' % (p['platform'], p['latest']['views']) for p in
                            sorted(r['posts'], key=lambda p: p['platform']) if p['latest'])
            lines.append('- %s index %.2f, %s. %s (%s)' % (r['edition'], r['score'], r['title'], per,
                                                           '/'.join(r['tags']['topics'])))
        effects, n = tag_effects(rows, b)
        lines += ['', 'Tag lift over %d mature editions (1.0 is the brand average):' % n]
        for kind in ('topics', 'opening', 'length'):
            items = sorted(effects[kind].items(), key=lambda kv: -kv[1]['lift'])
            if items:
                lines.append('- %s: ' % kind + ', '.join('%s %.2f (n=%d)' % (k, e['lift'], e['n']) for k, e in items))
        for r in mine:
            payload['editions'].append({'brand': b, 'edition': r['edition'], 'index': round(r['score'], 3),
                                        'title': r['title'], 'tags': r['tags'],
                                        'views': {p['platform']: p['latest']['views'] for p in r['posts'] if p['latest']}})
    hold = retention_split(groups)
    if hold:
        lines += ['', '## Hold versus reach', '']
        lines += ['- %s %s: average watch %.1fs in the top half by views, %.1fs in the bottom half (n=%d)'
                  % h for h in hold]
        payload['hold'] = [dict(zip(('platform', 'format', 'top_avg_watch', 'bottom_avg_watch', 'n'), h)) for h in hold]
    if posts:
        stats, check = openings(posts, today)
        if stats or check['under_n'] or check['over_n']:
            lines += ['', '## Openings: Instagram 3-second skip rate, last %d days' % OPENING_DAYS, '',
                      'The pass mark is %g%% or less. Only formats the delivery state names are counted.' % SKIP_LINE, '',
                      '| format | Reels | median skip % | at or under the line | median views |', '|---|---|---|---|---|']
            for fmt, e in stats.items():
                lines.append('| %s | %d | %.1f | %d | %g |' % (fmt, e['n'], e['median_skip'], e['passing'],
                                                                e['median_views']))
            fmt_views = lambda v: '-' if v is None else '%g' % v
            lines.append('')
            lines.append('Line check, every Reel a day old or more: %d at or under the line, median views %s; %d above it, '
                         'median views %s.' % (check['under_n'], fmt_views(check['under_median_views']),
                                               check['over_n'], fmt_views(check['over_median_views'])))
            payload['openings'] = {'line': SKIP_LINE, 'formats': stats, 'line_check': check}
        earned = follows(posts, today)
        if earned:
            lines += ['', '## Follows each format earned (platforms that report them per post)', '',
                      '| platform | format | posts | views | follows | follows per 1,000 views | profile views |',
                      '|---|---|---|---|---|---|---|']
            for (platform, fmt), e in sorted(earned.items()):
                rate = 1000 * e['follows'] / e['views'] if e['views'] else 0.0
                lines.append('| %s | %s | %d | %g | %g | %.2f | %g |' % (platform, fmt, e['posts'], e['views'],
                                                                          e['follows'], rate, e['profile_views']))
            payload['follows'] = [{'platform': k[0], 'format': k[1], **v} for k, v in sorted(earned.items())]
    return '\n'.join(lines) + '\n', payload


def retention_split(groups):
    out = []
    for (platform, fmt), members in sorted(groups.items()):
        rows = [(p['latest']['views'], p['latest']['metrics'].get('avg_watch_seconds')) for p in members if p['mature']]
        rows = [(v, w) for v, w in rows if isinstance(w, (int, float)) and w > 0]
        if len(rows) < 6:
            continue
        rows.sort(key=lambda r: -r[0])
        half = len(rows) // 2
        out.append((platform, fmt, statistics.median(w for _, w in rows[:half]),
                    statistics.median(w for _, w in rows[half:]), len(rows)))
    return out


# ---------------------------------------------------------------- commands

def compute(history, cached, state, brand, today, out):
    posts = texas_posts(history, state)
    attach_snapshots(posts, cached)
    groups, rows = score(posts, today)
    directive = build_directive(groups, rows, brand, today, posts)
    text, payload = scorecard(groups, rows, today, brand, posts)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'scorecard.md').write_text(text)
    (out / 'scorecard.json').write_text(json.dumps(payload, indent=1, default=str))
    (out / 'directive.json').write_text(json.dumps(directive, indent=1) + '\n')
    return posts, directive


def guard_out(out):
    """Refuse to write numbers anywhere git would track."""
    inside = subprocess.run(['git', 'rev-parse', '--is-inside-work-tree'], capture_output=True, text=True,
                            check=False).stdout.strip() == 'true'
    probe = subprocess.run(['git', 'check-ignore', '--quiet', '--no-index', str(out) + '/'],
                           capture_output=True, check=False)
    if inside and probe.returncode != 0:
        raise SystemExit('view_loop: --out must be a gitignored path such as out/views')
    out.mkdir(parents=True, exist_ok=True)


def cmd_directive(args):
    today = dt.date.fromisoformat(args.today) if args.today else dt.datetime.now(CENTRAL).date()
    out = Path(args.out)
    guard_out(out)
    try:
        posts, directive = compute(read_history(today), read_cached(today), read_state(), args.brand, today, out)
        print(json.dumps(directive))
    except Exception as exc:
        (out / 'directive.json').write_text(json.dumps(empty_directive(args.brand, today), indent=1) + '\n')
        print('view_loop: no directive today (' + type(exc).__name__ + ': ' + str(exc)[:120] + ')')
    return 0


def due(posts, brand, now):
    """Young posts every day, older posts on milestone days, never twice in one day."""
    picks = []
    for p in posts.values():
        if p['brand'] != brand or p['platform'] == 'x':
            continue  # X reads spend the plan's daily X allowance
        age = (now - p['posted']).total_seconds() / 86400
        read_today = any(s['captured'].date() == now.date() for s in p['snapshots'])
        if age < 0.5 or age > 29 or read_today:
            continue
        if age < 3.5 or int(age) in MILESTONES:
            picks.append((age, p))
    picks.sort(key=lambda t: t[0])
    return [p for _, p in picks]


def cmd_refresh(args):
    now = dt.datetime.now(dt.timezone.utc)
    today = now.astimezone(CENTRAL).date()
    try:
        posts = texas_posts(read_history(today), read_state())
        attach_snapshots(posts, read_cached(today))
    except Exception as exc:
        print('view_loop: refresh skipped (' + type(exc).__name__ + ')')
        return 0
    todo, done, failed = due(posts, args.brand, now)[:args.max_live], 0, 0
    for i, p in enumerate(todo):
        if i:
            time.sleep(args.pace)
        try:
            code, _ = get('/uploadposts/post-analytics/' + quote(p['request_id'], safe=''), {'platform': p['platform']})
        except Exception:
            code = 0
        if code == 429:
            print('view_loop: live limit reached, stopping after %d reads' % done)
            break
        done, failed = (done + 1, failed) if code == 200 else (done, failed + 1)
    print('view_loop: refreshed %d of %d due posts, %d failed' % (done, len(todo), failed))
    return 0


def load_rows(paths, key):
    rows = []
    for path in paths:
        doc = json.loads(Path(path).read_text())
        doc = doc.get('result', doc) if isinstance(doc, dict) else doc
        rows += doc.get(key, []) if isinstance(doc, dict) else doc
    return rows


def cmd_offline(args):
    today = dt.date.fromisoformat(args.today)
    state = {}
    for path in args.state or ():
        brand = 'docket' if 'docket' in Path(path).name.lower() else 'dispatch'
        state.update(state_map(json.loads(Path(path).read_text()), brand))
    _, directive = compute(load_rows(args.history, 'history'), load_rows(args.cached, 'posts'), state,
                           args.brand, today, Path(args.out))
    print(json.dumps(directive))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = parser.add_subparsers(dest='command', required=True)
    d = sub.add_parser('directive')
    d.add_argument('--brand', choices=LEAD, required=True)
    d.add_argument('--out', default='out/views')
    d.add_argument('--today')
    r = sub.add_parser('refresh')
    r.add_argument('--brand', choices=LEAD, required=True)
    r.add_argument('--max-live', type=int, default=45)
    r.add_argument('--pace', type=float, default=6.5)
    o = sub.add_parser('offline')
    o.add_argument('--brand', choices=LEAD, required=True)
    o.add_argument('--history', nargs='+', required=True)
    o.add_argument('--cached', nargs='+', required=True)
    o.add_argument('--state', nargs='*')
    o.add_argument('--out', required=True)
    o.add_argument('--today', required=True)
    args = parser.parse_args(argv)
    return {'directive': cmd_directive, 'refresh': cmd_refresh, 'offline': cmd_offline}[args.command](args)


if __name__ == '__main__':
    sys.exit(main())
