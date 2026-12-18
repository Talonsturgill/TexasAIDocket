#!/usr/bin/env python3
"""Every Texas story on every Texas platform, queued or live.

Owner, December 8th, 2026, after Harmattan AI reached Telegram and nothing else: "When did I ever
tell you to put stories on only 1 platform and not across all platforms?", "No post should ever skip
platforms" and "if it finds that, it should fix it and make sure the post is going to all
platforms... they don't all have to get posted at the same time, but they at least all have to be
queued."

This reads seven days of the Texas profile's posts and queue (the same coverage the seven day story
rule reads), groups every post told or queued in the last `--hours` into stories, and lists for each
story the Texas platforms it has not reached:

- `missing`: never told there, published or queued, so a copy can be queued there now. The run that
  sees it queues that platform's copy, paced, the same night.
- `blocked`: the story is not there, but its beat ran there this week, so the seven day rule would
  refuse a copy. Listed so a person can see it, not counted as missing.

It exits 1 when any story misses a platform, so the run that finds it fixes it or fails loudly. The
weekly roundup is a recap and is left out. Threads is not a Texas platform (owner, December 5th).

    python3 scripts/platform_coverage.py [--hours 24]                 # live, from Upload-Post
    python3 scripts/platform_coverage.py --files history.json sched.json  # saved MCP pages
    python3 scripts/platform_coverage.py self-test

One upload's platform copies are one story even when each opens on its own headline: a post whose
request or job ID is in the social state branch's receipts is grouped by that receipt's
`edition_id` first, and only a post with no receipt falls back to the text match. Until December
18th, 2026 grouping was by text alone, so velocity-2026-12-17-1 (the PUC power line vote, on eight
of nine platforms) was reported as two stories, each short of platforms.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import story_guard  # noqa: E402

PLATFORMS = story_guard.PLATFORMS
WORD = re.compile(r"[a-z0-9][a-z0-9']{3,}")


def words(text):
    return set(WORD.findall(story_guard.clean(text).lower()))


def title(text):
    return ' '.join(story_guard.clean(text.split('\n', 1)[0]).lower().split())[:80]


def edition_of(item, editions):
    """The edition a post's receipt names, or None when the post has no receipt."""
    for v in sorted(item.get('ids') or ()):
        if v in (editions or {}):
            return editions[v]
    return None


def same_story(group, item, a, common, editions=None):
    """One story retold per platform: the seven day rule's own STORY match, the same title line (one
    upload's per-platform copies share it), a name no other day uses, or half the words in common.
    A post with a receipt joins the group of its edition and no other; text decides the rest."""
    edition = edition_of(item, editions)
    if edition is not None and group['editions']:
        return edition in group['editions']
    if story_guard.compare(group['anchors'], a, common)[0] == 'STORY':
        return True
    if title(item['text']) in group['titles']:
        return True
    if marks(a, common) & group['entities']:
        return True
    w, g = words(item['text']), group['words']
    return bool(w and g) and len(w & g) / len(w | g) >= 0.5


# Cities where many stories happen: sharing one says nothing about being the same story.
METROS = {'texas', 'austin', 'houston', 'dallas', 'san antonio', 'fort worth', 'el paso', 'dfw',
          'north texas', 'central texas', 'west texas', 'south texas', 'east texas'}


def marks(a, common):
    """The names and the small places a story is known by: Hughey, Harmattan, Galveston, Ector County."""
    return (a['entities'] | (a['places'] - METROS)) - common


RECAP = re.compile(r"(?i)\bwhat moved (?:in (?:texas )?ai )?this week\b|\bweekly roundup\b")


def stories(items, now, hours=24, editions=None):
    """Group the posts of the last `hours` into stories and say where each has not run."""
    now = now.astimezone(timezone.utc)
    since = now - timedelta(hours=hours)
    live = [i for i in items if i.get('source') != 'ledger']
    vocab = story_guard.vocabulary([i['text'] for i in live]) | story_guard.GENERIC
    days = defaultdict(set)
    read = []
    for item in live:
        a = story_guard.anchors(item['text'], vocab)
        read.append((item, a))
        for name in a['entities'] | a['places']:
            days[name].add(story_guard.central_day(item['at']))
    common = {n for n, seen in days.items() if len(seen) >= story_guard.COMMON_DAYS}
    recent = sorted(((i, a) for i, a in read
                     if i['at'] >= since and story_guard.norm_platform(i.get('platform')) in PLATFORMS
                     and not RECAP.search(i['text'])), key=lambda r: r[0]['at'])
    groups = []
    for item, a in recent:
        edition = edition_of(item, editions)
        for group in groups:
            if same_story(group, item, a, common, editions):
                group['items'].append(item)
                group['editions'] |= {edition} - {None}
                group['words'] |= words(item['text'])
                group['titles'].add(title(item['text']))
                group['entities'] |= marks(a, common)
                break
        else:
            groups.append({'anchors': a, 'items': [item], 'words': words(item['text']),
                           'titles': {title(item['text'])}, 'entities': marks(a, common),
                           'editions': {edition} - {None}})
    # A story's earlier tellings (a deck two days ago, a film last week) count too: any post of the
    # seven days that is the same story marks its platform as told.
    texas = [(i, a) for i, a in read if story_guard.norm_platform(i.get('platform')) in PLATFORMS]
    for group in groups:
        for item, a in texas:
            if item not in group['items'] and same_story(group, item, a, common, editions):
                group['items'].append(item)
    out = []
    for group in groups:
        first = group['items'][0]
        result = story_guard.check(first['text'], live, now)
        verdicts = result['by_platform']
        told = sorted({story_guard.norm_platform(i.get('platform')) for i in group['items']} - {None})
        out.append({
            'headline': ' '.join(story_guard.clean(first['text']).split())[:100],
            'first_at': first['at'].astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'told_on': told,
            'missing': [p for p in PLATFORMS if verdicts.get(p, 'CLEAR') == 'CLEAR' and p not in told],
            'blocked': [p for p in PLATFORMS if verdicts.get(p) == 'TOPIC' and p not in told],
        })
    return out


def report(items, now, hours=24, editions=None):
    found = stories(items, now, hours, editions)
    short = [s for s in found if s['missing']]
    return {'checked_at': now.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'hours': hours,
            'stories': len(found), 'short_of_platforms': len(short), 'short': short,
            'complete': [s['headline'] for s in found if not s['missing']]}


def live_items(now):
    import upload_post_rest as rest
    return story_guard.coverage(lambda route, query: rest.read(route, query, rest.transport), now)


def receipt_editions():
    """{request or job ID: edition_id} from this repository's social state receipts. Empty when the
    state can't be read, so the text match decides as before."""
    try:
        from upload_post_state import GitState
        records = GitState(story_guard.REPO_ROOT, 'Talonsturgill/TexasAIDocket').records()
    except Exception:  # noqa: BLE001 - no remote or no state yet: fall back to text
        return {}
    out = {}
    for entry in records:
        result = entry.get('result') or {}
        for v in (result.get('request_id'), result.get('job_id')):
            if isinstance(v, str) and v:
                out[v] = entry['identity']['edition_id']
    return out


def self_test() -> int:
    zone = story_guard.ZONE
    now = datetime(2026, 12, 8, 14, tzinfo=zone)

    def item(hour, platform, text, day='2026-12-08', source='posted'):
        moment = datetime.fromisoformat(day).replace(hour=hour, tzinfo=zone)
        return {'at': moment, 'platform': platform, 'text': text, 'source': source, 'ids': set()}

    harmattan = 'Harmattan AI signed an agreement for DUNE Austin, a 100,000 square foot manufacturing site.'
    galveston = 'Galveston police test AI on cold case homicides with a new genealogy tool.'
    items = [item(6, 'telegram', harmattan)]
    items += [item(9, p, galveston) for p in PLATFORMS if p != 'youtube']
    items += [item(23, 'youtube', galveston, day='2026-12-08', source='scheduled')]
    items += [item(10, 'linkedin', 'Tesla widened its Robotaxi area in Austin to 690 square miles.')]
    items += [item(8, 'x', 'Waymo cars in Austin report potholes to the city.', day='2026-12-05')]
    items += [item(7, 'telegram', 'What moved in Texas AI this week: ERCOT, Foxconn and HB 1201.')]
    out = report(items, now)
    by = {s['headline'][:9]: s for s in out['short']}
    failed = 0

    def ok(label, good):
        nonlocal failed
        failed += not good
        print('ok ' if good else 'FAIL', label)

    ok('a story told only on Telegram misses the other eight platforms',
       'Harmattan' in by and set(by['Harmattan']['missing']) == set(PLATFORMS) - {'telegram'})
    ok('a story live on eight platforms and queued on YouTube is complete',
       not any(s['headline'].startswith('Galveston') for s in out['short'])
       and any(h.startswith('Galveston') for h in out['complete']))
    tesla = next((s for s in out['short'] if s['headline'].startswith('Tesla')), None)
    ok('a beat told on X this week is listed as blocked on X, not missing there',
       tesla is not None and 'x' in tesla['blocked'] and 'x' not in tesla['missing'])
    ok('the weekly roundup is left out', not any('What moved' in s['headline'] for s in out['short']))
    ok('three stories found, two short', out['stories'] == 3 and out['short_of_platforms'] == 2)

    # velocity-2026-12-17-1: one upload, each platform's copy on its own headline (December 17th).
    vote = ['Texas votes Thursday on who pays for the power lines. The PUC takes up the transmission cost rule.',
            'Who pays for new Texas transmission? Regulators decide this week how the bill is split.',
            'A utility commission ruling on grid upgrade costs lands Thursday for big loads.']
    split = [item(11, p, vote[n % 3]) for n, p in enumerate(p for p in PLATFORMS if p != 'pinterest')]
    for n, row in enumerate(split):
        row['ids'] = {f'req-vote-{n}'}
    editions = {f'req-vote-{n}': 'velocity-2026-12-17-1' for n in range(len(split))}
    loose = split + [item(12, 'x', vote[1] + '\nA second look at the vote.')]
    by_text = stories(loose, now)
    by_receipt = stories(loose, now, editions=editions)
    ok('without receipts the three headlines of one upload read as more than one story', len(by_text) > 1)
    ok('with receipts one edition is one story told on eight platforms',
       len([s for s in by_receipt if len(s['told_on']) >= 8]) == 1
       and next(s for s in by_receipt if len(s['told_on']) >= 8)['told_on']
       == sorted(set(PLATFORMS) - {'pinterest'}))
    ok('a post with no receipt still joins by text', len(by_receipt) == 1)
    other = dict(split[0], ids={'req-other'}, text=vote[0])
    two = stories(split + [other], now, editions={**editions, 'req-other': 'velocity-2026-12-17-3'})
    ok('a different edition never joins on shared words', len(two) == 2)
    print('all passed' if not failed else f'{failed} failed')
    return 1 if failed else 0


def main(argv=None) -> int:
    if (argv if argv is not None else sys.argv[1:])[:1] == ['self-test']:
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--hours', type=float, default=24, help='stories told or queued in this many hours')
    ap.add_argument('--files', nargs='+', type=Path, help='saved get_history / list_scheduled JSON instead of the live API')
    a = ap.parse_args(argv)
    now = datetime.now(timezone.utc)
    items = story_guard.history_file_items(a.files, now) if a.files else live_items(now)
    out = report(items, now, a.hours, receipt_editions())
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 1 if out['short'] else 0


if __name__ == '__main__':
    sys.exit(main())
