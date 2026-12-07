#!/usr/bin/env python3
"""Telegram alerts for new record items and moved bills, inside the nightly Texas run.

Owner, December 6th, 2026: "Push it hard", and Telegram gets breaking alerts first. The channel had
2 members and every post on it was a copy of the day's deck, scheduled last. A news channel earns a
join by showing a thing first, so every item the run admits to the record and every AI bill the
Legislature's files show moving (ledger/bills/moved.json, written by scripts/bills/tlo_collect.py)
gets one short Telegram post the same night, ahead of every other platform.

This file holds the mechanical part the run should never improvise:

  build   find tonight's alerts, drop every one the durable social state already holds (any record
          for its edition ID, whatever its state), write the copy from the record's own words, pick
          or render the image, and write one helper manifest per alert. Copy that breaks a rule is
          HELD with its problems, never sent: the run rewrites it (--copy) or reports it.
  --self-test  prove the rules can go red.

Edition IDs are the dedupe key: `alert-<item id>` for a record item, `alert-<bill slug>-<action
date>-<action code>` for a bill move. scripts/upload_post_rest.py claims each ID in the durable state
before it posts, and refuses a second claim, so an alert can never go out twice, across re-fired
runs and containers. Nothing here posts: the run passes each manifest to the helper (dry run, then
upload) exactly like any other Telegram delivery, and the helper schedules it (post_windows.plan_alert).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from datetime import date as Date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))

import post_windows  # noqa: E402

REPOSITORY = 'Talonsturgill/TexasAIDocket'
SITE = 'https://texasaidocket.com/'
DOCKET = REPO / 'ledger' / 'docket.json'
BILLS = REPO / 'ledger' / 'bills' / 'tx.json'
MOVED = REPO / 'ledger' / 'bills' / 'moved.json'
DOCS = REPO / 'docs'
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September',
          'October', 'November', 'December']


def long_date(value: str) -> str:
    d = Date.fromisoformat(value)
    n = d.day
    suffix = 'th' if 11 <= n % 100 <= 13 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return f'{MONTHS[d.month - 1]} {n}{suffix}, {d.year}'


def first_sentence(text: str) -> str:
    text = ' '.join((text or '').split())
    m = re.match(r'(.+?[.!?])(?=\s+[A-Z0-9"“]|$)', text)
    return (m.group(1) if m else text).strip()


def slug(text: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', str(text).lower()).strip('-')


def central_today(now: datetime | None = None) -> Date:
    return post_windows.to_local((now or datetime.now(timezone.utc)).astimezone(timezone.utc)).date()


# ---------------------------------------------------------------- what is new tonight

def new_items(docket: dict, since: Date) -> list[dict]:
    """Record items first entered on or after `since` (the earliest date in each item's history)."""
    out = []
    for item in docket.get('items', []):
        dates = [h.get('date') for h in item.get('history') or [] if isinstance(h, dict) and h.get('date')]
        if dates and min(dates) >= since.isoformat():
            out.append(item)
    return out


def moved_bills(moved: dict, bills: dict, since: Date) -> list[dict]:
    out = []
    for move in moved.get('moved') or []:
        if not isinstance(move, dict) or (move.get('date') or '') < since.isoformat():
            continue
        bill = (bills.get('bills') or {}).get(move.get('slug'), {})
        out.append({**move, 'bill': bill})
    return out


def item_edition(item: dict) -> str:
    return 'alert-' + slug(item['id'])


def bill_edition(move: dict) -> str:
    action = move.get('last_action') or {}
    when = action.get('date') or move.get('date') or ''
    code = action.get('code') or '-'.join(move.get('moved') or [])
    return 'alert-' + slug(f"{move['slug']}-{when}-{code}")


# ---------------------------------------------------------------- copy, from the record's own words

def item_copy(item: dict) -> str:
    lines = [' '.join(item['title'].split()), first_sentence(item.get('summary', ''))]
    ahead = sorted((k for k in item.get('key_dates') or [] if isinstance(k, dict)
                    and (k.get('date') or '') > (item.get('last_verified') or '')), key=lambda k: k['date'])
    if ahead and ahead[0].get('note'):
        lines.append('Next date ' + long_date(ahead[0]['date']) + '. ' + first_sentence(ahead[0]['note']))
    return '\n'.join(line for line in lines if line)


def bill_copy(move: dict) -> str:
    bill = move.get('bill') or {}
    action = move.get('last_action') or bill.get('last_action') or {}
    chamber = action.get('chamber') or bill.get('chamber') or ''
    number = move.get('number') or bill.get('number') or move['slug'].upper()
    when = action.get('date') or move.get('date')
    if 'filed' in (move.get('moved') or []):
        head = f'{number} was filed in the Texas {chamber} on {long_date(when)}'.replace('Texas  ', 'Texas ')
    else:
        head = f'{number} moved in the Texas Legislature on {long_date(when)}'
    lines = [head]
    if action.get('action') and 'filed' not in (move.get('moved') or []):
        lines.append('Latest action. ' + action['action'].strip().rstrip('.') + '.')
    caption = ' '.join((bill.get('caption') or '').split())
    if caption:
        # The Legislature's caption opens "Relating to ...", which reads as the bill's own summary.
        lines.append(re.sub(r'^Relating to\b', 'The bill relates to', caption) if caption.startswith('Relating to')
                     else 'Its caption reads ' + caption)
    hearing = next((h for h in bill.get('hearings') or [] if isinstance(h, dict) and (h.get('date') or '') >= (when or '')), None)
    if hearing:
        lines.append('Hearing set for ' + long_date(hearing['date']) + '.')
    lines.append('Every AI bill of the session is tracked on the Docket.')
    return '\n'.join(lines)


def copy_problems(text: str) -> tuple[str, list[str]]:
    """(repaired text, problems). Repairs only punctuation the caption gate may repair."""
    import caption_gate
    import upload_post_rest as rest
    fixed, _, _ = caption_gate.repair('telegram', text)
    problems = rest.public_copy_problems('Telegram alert', fixed, rest.NEW_LIMITS['telegram']['text'])
    problems += caption_gate.problems('telegram', fixed)
    if re.match(r'\s*(?:breaking|just in|alert)\b', fixed, re.I):
        problems.append('Telegram alert opens on a hype word; the first line is the news itself')
    return fixed, sorted(set(problems))


# ---------------------------------------------------------------- build

def page_built(page: str, docs: Path) -> bool:
    rest = page[len(SITE):]
    return (docs / rest / 'index.html').is_file()


def delivered_editions(records) -> set[str]:
    return {r['identity']['edition_id'] for r in records or []
            if isinstance(r, dict) and isinstance(r.get('identity'), dict)}


def state_records():
    from upload_post_state import GitState
    return GitState(REPO, REPOSITORY).records()


def build(out_dir: Path, since: Date, records, overrides: dict | None = None, docket=None, bills=None,
          moved=None, docs: Path = DOCS) -> dict:
    import upload_post_rest as rest
    import pinterest_pin
    docket = docket if docket is not None else json.loads(DOCKET.read_text())
    bills = bills if bills is not None else json.loads(BILLS.read_text())
    moved = moved if moved is not None else json.loads(MOVED.read_text())
    overrides = overrides or {}
    done = delivered_editions(records)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    report = {'since': since.isoformat(), 'ready': [], 'held': [], 'already_alerted': []}
    candidates = [('item', i, item_edition(i)) for i in new_items(docket, since)]
    candidates += [('bill', m, bill_edition(m)) for m in moved_bills(moved, bills, since)]
    seen = set()
    for kind, subject, edition in candidates:
        if edition in seen:
            continue
        seen.add(edition)
        if post_windows.alert_key(edition) is None:
            report['held'].append({'edition_id': edition, 'problems': ['not a valid alert ID']})
            continue
        if edition in done:
            report['already_alerted'].append(edition)
            continue
        if kind == 'item':
            page = SITE + 'item/' + subject['id'] + '/'
            text = overrides.get(edition) or item_copy(subject)
            image = docs / 'og' / (subject['id'] + '.png')
            problems = [] if image.is_file() else ['the record card ' + str(image.relative_to(docs)) + ' is not built yet']
        else:
            page = SITE + 'bills/' + subject['slug'] + '/'
            text = overrides.get(edition) or bill_copy(subject)
            filed = 'filed' in (subject.get('moved') or [])
            number = subject.get('number') or subject['slug'].upper()
            image = out_dir / (edition + '.png')
            problems = []
            try:
                pinterest_pin.build_card('BILL FILED' if filed else 'BILL MOVED',
                                         f'{number} {"filed" if filed else "moved"} in the Texas Legislature',
                                         long_date((subject.get('last_action') or {}).get('date') or subject['date']),
                                         image)
            except pinterest_pin.Refused as e:
                problems.append('alert card refused: ' + str(e))
        if not page_built(page, docs):
            problems.append('the page ' + page + ' is not built yet')
        text, copy_issues = copy_problems(text)
        problems += copy_issues
        entry = {'edition_id': edition, 'kind': kind, 'site_page': page, 'copy': text}
        if problems:
            report['held'].append({**entry, 'problems': problems})
            continue
        manifest = {'repository': REPOSITORY, 'edition_id': edition, 'user': 'default',
                    'platform': 'telegram', 'placement': 'feed', 'segment_index': 0,
                    'media_type': 'photos', 'media': [{'path': str(image.resolve()), 'sha256': rest.file_hash(image)}],
                    'title': text, 'site_page': page}
        path = out_dir / (edition + '.json')
        path.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + '\n')
        report['ready'].append({**entry, 'manifest': str(path)})
    return report


# ---------------------------------------------------------------- self-test

def self_test() -> int:
    import upload_post_rest as rest
    fails = []

    def ok(label, cond):
        print(('ok   ' if cond else 'FAIL ') + label)
        if not cond:
            fails.append(label)

    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        docs = t / 'docs'
        for page in ('item/tx-2026-0500', 'item/tx-2026-0501', 'bills/sb-481', 'bills/hb-9'):
            (docs / page).mkdir(parents=True)
            (docs / page / 'index.html').write_text('<html></html>')
        (docs / 'og').mkdir()
        from PIL import Image
        Image.new('RGB', (1200, 630), (20, 16, 30)).save(docs / 'og' / 'tx-2026-0500.png')
        docket = {'items': [
            {'id': 'tx-2026-0499', 'title': 'An older item', 'summary': 'Old.', 'last_verified': '2026-12-07',
             'history': [{'date': '2026-11-01', 'note': 'Admitted.'}, {'date': '2026-12-07', 'note': 'Checked.'}]},
            {'id': 'tx-2026-0500', 'title': 'Lubbock City Council postpones its large data center zoning rules to January 26th, 2027',
             'summary': 'The council voted 6 to 1 on December 1st, 2026 to move the rules. A moratorium hearing follows.',
             'last_verified': '2026-12-07', 'key_dates': [{'date': '2026-12-10', 'note': 'Second public hearing on the moratorium.'}],
             'history': [{'date': '2026-12-07', 'note': 'Admitted to the record.'}]},
            {'id': 'tx-2026-0501', 'title': 'Short title', 'summary': 'Too short.', 'last_verified': '2026-12-07',
             'history': [{'date': '2026-12-07', 'note': 'Admitted.'}]},
        ]}
        bills = {'bills': {'sb-481': {'number': 'SB 481', 'chamber': 'Senate',
                                      'caption': 'Relating to the use of artificial intelligence systems by state agencies; providing a civil penalty.',
                                      'hearings': []}}}
        moved = {'date': '2026-12-07', 'moved': [
            {'date': '2026-12-07', 'slug': 'sb-481', 'number': 'SB 481', 'moved': ['filed'],
             'last_action': {'date': '2026-12-06', 'action': 'Filed', 'chamber': 'Senate', 'code': 'S001'}},
            {'date': '2026-11-30', 'slug': 'hb-9', 'number': 'HB 9', 'moved': ['action'],
             'last_action': {'date': '2026-11-29', 'action': 'Referred', 'chamber': 'House', 'code': 'H100'}}]}
        report = build(t / 'out', Date(2026, 12, 7), [], docket=docket, bills=bills, moved=moved, docs=docs)
        ready = {r['edition_id']: r for r in report['ready']}
        held = {r['edition_id']: r for r in report['held']}
        ok('a newly admitted item with its card and page is ready', 'alert-tx-2026-0500' in ready)
        ok('an item admitted before the window is not alerted', not any('0499' in e for e in list(ready) + list(held)))
        ok('a filed bill is ready with a rendered card', 'alert-sb-481-2026-12-06-s001' in ready
           and Path(t / 'out' / 'alert-sb-481-2026-12-06-s001.png').is_file())
        ok('a bill move before the window is not alerted', not any('hb-9' in e for e in list(ready) + list(held)))
        ok('copy too short or without its card is held, never sent', 'alert-tx-2026-0501' in held
           and any('not built' in p for p in held['alert-tx-2026-0501']['problems']))
        bill_text = ready['alert-sb-481-2026-12-06-s001']['copy']
        ok('the bill copy carries no semicolon or colon after repair', ';' not in bill_text and ':' not in bill_text)
        ok('the bill copy names the bill, the chamber and the date',
           bill_text.startswith('SB 481 was filed in the Texas Senate on December 6th, 2026'))
        m = json.loads(Path(ready['alert-tx-2026-0500']['manifest']).read_text())
        saved = rest.DOCS
        rest.DOCS = docs
        try:
            _, fields, _, identity = rest.build(m)
            ok('the manifest passes the publish helper as a Telegram alert linking the item page',
               fields['platform[]'] == 'telegram' and identity['edition_id'] == 'alert-tx-2026-0500'
               and 'https://texasaidocket.com/item/tx-2026-0500/' in fields['telegram_title'])
            wrong = dict(m, platform='bluesky')
            try:
                rest.build(wrong)
                ok('an alert anywhere but Telegram is refused', False)
            except ValueError:
                ok('an alert anywhere but Telegram is refused', True)
        finally:
            rest.DOCS = saved
        again = build(t / 'out2', Date(2026, 12, 7),
                      [{'identity': {'edition_id': 'alert-tx-2026-0500'}, 'state': 'SCHEDULED'},
                       {'identity': {'edition_id': 'alert-sb-481-2026-12-06-s001'}, 'state': 'UNKNOWN'}],
                      docket=docket, bills=bills, moved=moved, docs=docs)
        ok('an alert the durable state already holds, in any state, is never built again',
           sorted(again['already_alerted']) == ['alert-sb-481-2026-12-06-s001', 'alert-tx-2026-0500']
           and not again['ready'])
        fixed = build(t / 'out3', Date(2026, 12, 7), [], overrides={'alert-tx-2026-0501': 'Texas Short title ' * 12},
                      docket=docket, bills=bills, moved=moved, docs=docs)
        ok('a rewrite still needs the record card before it is ready',
           any(h['edition_id'] == 'alert-tx-2026-0501' for h in fixed['held']))
    now = datetime(2026, 12, 8, 5, 0, tzinfo=timezone.utc)   # 11 PM Central
    alert = post_windows.plan_alert(now)
    ok('an overnight alert waits for 5:30 AM Central, ahead of every other platform',
       post_windows.describe(alert) == 'Tue Dec 8, 5:30 AM Central'
       and all(alert < post_windows.plan(p, 'feed', now) for p in ('telegram', 'instagram', 'facebook', 'youtube',
                                                                    'tiktok', 'linkedin', 'x', 'bluesky', 'pinterest')))
    print(f"{'FAILED' if fails else 'passed'}: {len(fails)} failure(s)")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--self-test', action='store_true')
    sub = ap.add_subparsers(dest='cmd')
    b = sub.add_parser('build', help="write tonight's alert manifests")
    b.add_argument('--out-dir', type=Path, required=True)
    b.add_argument('--since', help='first date to alert, YYYY-MM-DD (default: yesterday, Central)')
    b.add_argument('--copy', type=Path, help='JSON {edition_id: rewritten copy} for alerts held on copy')
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd != 'build':
        ap.print_help()
        return 2
    since = Date.fromisoformat(a.since) if a.since else central_today() - timedelta(days=1)
    try:
        records = state_records()
    except Exception as error:  # noqa: BLE001 - an unreadable state means no alert may go out
        print('BLOCKED: the durable social state could not be read, so no alert is built (' +
              type(error).__name__ + ')', file=sys.stderr)
        return 2
    overrides = json.loads(a.copy.read_text()) if a.copy else None
    print(json.dumps(build(a.out_dir, since, records, overrides), indent=1, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
