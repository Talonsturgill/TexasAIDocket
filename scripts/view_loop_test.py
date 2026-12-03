#!/usr/bin/env python3
"""Offline contract for scripts/view_loop.py. Every fixture here is synthetic."""
import datetime as dt
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import view_loop as vl  # noqa: E402

TODAY = dt.date(2030, 1, 20)


def hist(rid, platform, day, title, media='video', url='https://example.invalid/p', duration=120, target=None):
    return {'profile_username': 'default', 'success': True, 'request_id': rid, 'platform': platform,
            'media_type': media, 'upload_timestamp': '2030-01-%02dT12:00:00Z' % day, 'post_title': title,
            'post_caption': '', 'post_url': url, 'target_linkedin_page_id': target,
            'prevalidation_metadata': {'duration': duration}}


def cache(rid, platform, day, views, captured_day=20, **extra):
    field = 'impressions' if platform == 'linkedin' else 'views'
    return {'request_id': rid, 'platform': platform, 'captured_at': '2030-01-%02dT11:00:00' % captured_day,
            'metrics': {field: views, **extra}}


def synthetic():
    history, cached = [], []
    for i in range(12):
        day = 2 + i
        good = i % 2 == 0
        title = ('Why does the hospital scan line move? Synthetic film %d' % i) if good else \
                ('A synthetic county road crew film %d.' % i)
        for platform in ('instagram', 'facebook', 'youtube', 'tiktok'):
            rid = 'f%d%s' % (i, platform[:2])
            history.append(hist(rid, platform, day, title))
            views = (1000 if good else 100) + i
            cached.append(cache(rid, platform, day, views, avg_watch_seconds=40 if good else 15))
        rid = 'd%dtt' % i
        history.append(hist(rid, 'tiktok', day, 'Synthetic deck %d' % i, media='photo'))
        cached.append(cache(rid, 'tiktok', day, 100 + i))
        rid = 'd%dig' % i
        history.append(hist(rid, 'instagram', day, 'Synthetic deck %d' % i))  # its deck Reel
        cached.append(cache(rid, 'instagram', day, 50 + i))
    history.append(hist('story1', 'instagram', 10, 'Synthetic story', url='https://example.invalid/stories/x/1'))
    cached.append(cache('story1', 'instagram', 10, 99999))
    history.append(hist('personal', 'linkedin', 10, 'Synthetic personal post', media='text'))
    cached.append(cache('personal', 'linkedin', 10, 99999))
    history.append(hist('orgli', 'linkedin', 10, 'Synthetic deck 8', media='document', target='78748279'))
    cached.append(cache('orgli', 'linkedin', 10, 7))
    return history, cached


class ViewLoopTest(unittest.TestCase):
    def run_offline(self, brand):
        history, cached = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            posts, directive = vl.compute(history, cached, {}, brand, TODAY, out)
            text = (out / 'scorecard.md').read_text()
            on_disk = json.loads((out / 'directive.json').read_text())
        return posts, directive, text, on_disk

    def test_scope_excludes_stories_and_personal_linkedin(self):
        posts, _, _, _ = self.run_offline('dispatch')
        self.assertNotIn(('story1', 'instagram'), posts)
        self.assertNotIn(('personal', 'linkedin'), posts)
        self.assertIn(('orgli', 'linkedin'), posts)

    def test_formats(self):
        posts, _, _, _ = self.run_offline('dispatch')
        self.assertEqual(posts[('d3ig', 'instagram')]['format'], 'deck_reel')
        self.assertEqual(posts[('d3tt', 'tiktok')]['format'], 'deck')
        self.assertEqual(posts[('f3in', 'instagram')]['format'], 'film')

    def test_directive_finds_the_planted_signal(self):
        _, d, text, on_disk = self.run_offline('dispatch')
        self.assertEqual(d, on_disk)
        self.assertIn('health', d['lean_topics'])
        self.assertIn('city_services', d['avoid_topics'])
        self.assertEqual(d['lean_opening'], 'question')
        self.assertIn('instagram', d['hold_platforms'])
        self.assertEqual(d['confidence'], 'medium')
        self.assertIn('Private', text)

    def test_directive_has_no_numbers_or_free_text(self):
        _, d, _, _ = self.run_offline('dispatch')
        flat = json.dumps({k: v for k, v in d.items() if k not in ('schema', 'created_on', 'expires_on')})
        self.assertNotRegex(flat, r'\d')
        bad = dict(d, lean_topics=['health', 'views 1200'])
        with self.assertRaises(ValueError):
            vl.validate(bad)
        with self.assertRaises(ValueError):
            vl.validate(dict(d, extra=1))
        with self.assertRaises(ValueError):
            vl.validate(dict(d, explore_today=1))

    def test_too_little_data_means_no_lean(self):
        history, cached = synthetic()
        keep = {r['request_id'] for r in history[:12]}
        with tempfile.TemporaryDirectory() as tmp:
            _, d = vl.compute([r for r in history if r['request_id'] in keep],
                              [c for c in cached if c['request_id'] in keep], {}, 'dispatch', TODAY, Path(tmp))
        self.assertEqual((d['lean_topics'], d['avoid_topics'], d['lean_opening']), ([], [], None))

    def test_empty_directive_is_valid(self):
        d = vl.empty_directive('docket', TODAY)
        self.assertEqual(d['confidence'], 'none')

    def test_young_posts_are_due_daily_and_milestones_only_later(self):
        history, cached = synthetic()
        posts = vl.texas_posts(history, {})
        film = lambda rid, n: rid.startswith('f%d' % n) and rid[len('f%d' % n)].isalpha()
        reads = []
        for c in cached:
            if film(c['request_id'], 1):
                continue  # film 1 was never read
            day = '20' if film(c['request_id'], 11) else '19'
            reads.append(dict(c, captured_at='2030-01-%sT11:00:00' % day))
        vl.attach_snapshots(posts, reads)
        now = dt.datetime(2030, 1, 20, 18, tzinfo=dt.timezone.utc)
        picked = {p['request_id'] for p in vl.due(posts, 'dispatch', now)}
        # Ages are 18 minus the film number. Day 10 and day 14 are milestones, film 11 (day 7)
        # was read today, film 1 (day 17) is not a milestone, and decks belong to the Docket.
        self.assertEqual(picked, {'f8in', 'f8fa', 'f8yo', 'f8ti', 'f4in', 'f4fa', 'f4yo', 'f4ti'})

    def test_state_map_keeps_feed_only(self):
        state = {'deliveries': {
            'a': {'identity': {'placement': 'feed', 'edition_id': '2030-01-01'}, 'result': {'request_id': 'r1'}},
            'b': {'identity': {'placement': 'story', 'edition_id': '2030-01-01'}, 'result': {'request_id': 'r2'}}}}
        self.assertEqual(vl.state_map(state, 'docket'), {'r1': {'brand': 'docket', 'edition': '2030-01-01'}})


if __name__ == '__main__':
    unittest.main(verbosity=2)
