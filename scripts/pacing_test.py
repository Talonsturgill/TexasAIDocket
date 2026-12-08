#!/usr/bin/env python3
"""Human pacing (owner, December 8th, 2026). Replays the December 7th YouTube burst and the lock it
caused, then checks the publish path moves a post rather than sending it into a burst."""
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pacing  # noqa: E402
import upload_post_rest as rest  # noqa: E402


def at(text):
    return datetime.fromisoformat(text.replace('Z', '+00:00'))


# Live Upload-Post history, profile "default", YouTube, December 6th and 7th, 2026 (UTC).
DEC_7_YOUTUBE = [
    '2026-12-06T23:30:06Z',
    '2026-12-07T12:30:07Z', '2026-12-07T13:45:06Z', '2026-12-07T14:15:05Z',
    '2026-12-07T21:36:14Z', '2026-12-07T21:36:22Z', '2026-12-07T21:36:29Z', '2026-12-07T21:36:35Z',
    '2026-12-07T21:36:43Z', '2026-12-07T21:36:52Z', '2026-12-07T21:36:59Z', '2026-12-07T21:37:05Z',
]
DEC_6_YOUTUBE = ['2026-12-06T02:07:27Z', '2026-12-06T12:30:07Z', '2026-12-06T13:45:05Z',
                 '2026-12-06T14:15:06Z', '2026-12-06T18:15:08Z', '2026-12-06T23:30:06Z']


def batch(platform, wanted, count, known=()):
    """Pace `count` posts that all want the same moment, one after another, the way a one-off
    batch or a routine run sends them."""
    known = [at(k) if isinstance(k, str) else k for k in known]
    out = []
    for _ in range(count):
        moment, _note = pacing.pace(platform, wanted, known)
        out.append(moment)
        known.append(moment)
    return out


class Pacing(unittest.TestCase):
    def test_dec_6_was_paced(self):
        # The day YouTube accepted everything passes as it stands: six uploads, none closer than 30 minutes.
        known = []
        for moment in DEC_6_YOUTUBE:
            self.assertEqual(pacing.burst_problems('youtube', known, at(moment)), [])
            known.append(at(moment))

    def test_dec_7_burst_is_refused(self):
        known = [at(k) for k in DEC_7_YOUTUBE[:5]]
        problems = pacing.burst_problems('youtube', known, at(DEC_7_YOUTUBE[5]))
        self.assertTrue(any('within 30 minutes' in p for p in problems), problems)

    def test_eight_at_once_are_spread_and_capped(self):
        known = DEC_7_YOUTUBE[:4]  # the 24 hours before the one-off batch
        moments = batch('youtube', at('2026-12-07T21:36:14Z'), 8, known)
        everything = sorted([at(k) for k in known] + moments)
        for a, b in zip(moments, moments[1:]):
            self.assertGreaterEqual(abs(b - a), timedelta(minutes=30))
        for start in everything:
            inside = [m for m in everything if start <= m < start + timedelta(hours=24)]
            self.assertLessEqual(len(inside), pacing.CAP_24H['youtube'])
        # Never dropped, and the posts the cap pushes out still land in the day (6 AM to 10 PM Central).
        self.assertEqual(len(moments), 8)
        for moment in moments:
            self.assertTrue(pacing.in_day(moment), moment)

    def test_dec_8_robot_slot_moves_past_the_lock(self):
        known = [at(k) for k in DEC_7_YOUTUBE]
        moment, note = pacing.pace('youtube', at('2026-12-08T12:30:00Z'), known)
        self.assertIsNotNone(note)
        self.assertTrue(pacing.cap_ok('youtube', known, moment))
        self.assertTrue(pacing.gap_ok('youtube', known, moment))

    def test_dec_8_lock_holds_youtube_until_after_midnight_pacific(self):
        refusal = [{'platform': 'youtube', 'profile_username': 'default', 'error_code': 'youtube_channel_daily_limit',
                    'upload_timestamp': '2026-12-08T12:30:02.670Z'},
                   {'platform': 'tiktok', 'profile_username': 'default', 'upload_timestamp': '2026-12-08T12:30:02Z'}]
        clears = pacing.lock_until(refusal, 'youtube')
        self.assertEqual(clears, at('2026-12-09T08:15:00Z'))   # midnight PST plus the margin
        self.assertIsNone(pacing.lock_until(refusal, 'tiktok'))
        self.assertIsNone(pacing.lock_until(refusal, 'youtube', profile='other_brand'))
        moment, note = pacing.pace('youtube', at('2026-12-08T22:00:00Z'), [], not_before=clears)
        self.assertGreaterEqual(moment, clears)
        self.assertTrue(pacing.in_day(moment), moment)          # 4 PM Central slot stays in the day
        self.assertIn('locked', note)
        moment, note = pacing.pace('youtube', at('2026-12-09T15:00:00Z'), [], not_before=clears)
        self.assertEqual(moment, at('2026-12-09T15:00:00Z'))
        self.assertIsNone(note)

    def test_paced_slot_is_kept(self):
        moment, note = pacing.pace('instagram', at('2026-12-08T12:15:00Z'), [at('2026-12-08T11:00:00Z')])
        self.assertEqual(moment, at('2026-12-08T12:15:00Z'))
        self.assertIsNone(note)

    def test_every_platform_has_a_gap_over_a_minute(self):
        for platform in ('youtube', 'tiktok', 'instagram', 'facebook', 'linkedin', 'x', 'threads',
                         'bluesky', 'pinterest', 'telegram'):
            moments = batch(platform, at('2026-12-08T15:00:00Z'), 8)
            for a, b in zip(moments, moments[1:]):
                self.assertGreater((b - a).total_seconds(), 60, platform)

    def test_schedule_shapes(self):
        tool = {'result': {'scheduled_posts': [{'profile_username': 'default', 'platforms': ['youtube'],
                                                'scheduled_date': '2026-12-09T13:30:00'},
                                               {'profile_username': 'other_brand', 'platforms': ['youtube'],
                                                'scheduled_date': '2026-12-09T13:40:00'}]}}
        self.assertEqual(pacing.schedule_times(tool, 'youtube'), [at('2026-12-09T13:30:00Z')])
        self.assertEqual(pacing.schedule_times(tool['result'], 'x'), [])


class PublishPath(unittest.TestCase):
    """upload_post_rest.pace_post reads history and the schedule and moves the slot."""

    def reader(self, history, scheduled):
        calls = []

        def send(path, *_args, **_kwargs):
            calls.append(path)
            route = urlsplit(path).path
            query = parse_qs(urlsplit(path).query)
            if route.endswith('/history'):
                page = int(query.get('page', ['1'])[0])
                return 200, {'history': history if page == 1 else []}
            if route.endswith('/schedule'):
                return 200, {'scheduled_posts': scheduled}
            return 404, {}
        return send, calls

    def test_routine_post_moves_off_a_burst(self):
        now = at('2026-12-07T21:30:00Z')
        history = [{'platform': 'youtube', 'profile_username': 'default', 'upload_timestamp': t}
                   for t in DEC_7_YOUTUBE[:4]]
        scheduled = [{'profile_username': 'default', 'platforms': ['youtube'], 'scheduled_date': '2026-12-07T21:40:00'}]
        send, _calls = self.reader(history, scheduled)
        fields = {'scheduled_date': '2026-12-07T21:45:00Z'}
        info = {}
        with tempfile.TemporaryDirectory() as tmp:
            rest.pace_post({'user': 'default', 'platform': 'youtube', 'placement': 'feed', 'segment_index': 0},
                           info, fields, send, now, tmp)
        moved = at(fields['scheduled_date'])
        self.assertGreaterEqual(moved - at('2026-12-07T21:40:00Z'), timedelta(minutes=30))
        self.assertIn('human paced', info['pacing'])

    def test_owner_post_goes_now_when_clear(self):
        now = at('2026-12-08T15:00:00Z')
        send, _calls = self.reader([], [])
        fields = {'async_upload': 'true'}
        info = {}
        with tempfile.TemporaryDirectory() as tmp:
            rest.pace_post({'user': 'default', 'platform': 'tiktok', 'placement': 'feed', 'segment_index': 0},
                           info, fields, send, now, tmp)
        self.assertNotIn('scheduled_date', fields)
        self.assertEqual(info['pacing'], 'human paced')

    def test_owner_post_waits_minutes_not_days(self):
        now = at('2026-12-08T15:00:00Z')
        history = [{'platform': 'tiktok', 'profile_username': 'default', 'upload_timestamp': '2026-12-08T14:55:00Z'}]
        send, _calls = self.reader(history, [])
        fields = {'async_upload': 'true'}
        info = {}
        with tempfile.TemporaryDirectory() as tmp:
            rest.pace_post({'user': 'default', 'platform': 'tiktok', 'placement': 'feed', 'segment_index': 0},
                           info, fields, send, now, tmp)
        self.assertNotIn('async_upload', fields)
        self.assertEqual(at(fields['scheduled_date']), at('2026-12-08T15:25:00Z'))

    def test_locked_youtube_post_waits_for_the_reset(self):
        now = at('2026-12-08T22:00:00Z')
        history = [{'platform': 'youtube', 'profile_username': 'default', 'upload_timestamp': '2026-12-08T12:30:02Z',
                    'error_code': 'youtube_channel_daily_limit'}]
        send, _calls = self.reader(history, [])
        fields = {'async_upload': 'true'}
        info = {}
        with tempfile.TemporaryDirectory() as tmp:
            rest.pace_post({'user': 'default', 'platform': 'youtube', 'placement': 'feed', 'segment_index': 0},
                           info, fields, send, now, tmp)
        self.assertGreaterEqual(at(fields['scheduled_date']), at('2026-12-09T08:15:00Z'))
        self.assertIn('locked', info['pacing'])

    def test_unreadable_never_drops(self):
        def broken(path, *_a, **_k):
            raise RuntimeError('down')
        fields = {'scheduled_date': '2026-12-08T15:00:00Z'}
        info = {}
        rest.pace_post({'user': 'default', 'platform': 'youtube', 'placement': 'feed', 'segment_index': 0},
                       info, fields, broken, at('2026-12-08T14:00:00Z'), None)
        self.assertEqual(fields['scheduled_date'], '2026-12-08T15:00:00Z')
        self.assertIn('unreadable', info['pacing'])

    def test_history_is_read_once_per_run(self):
        now = at('2026-12-08T15:00:00Z')
        send, calls = self.reader([], [])
        with tempfile.TemporaryDirectory() as tmp:
            for platform in ('youtube', 'tiktok', 'instagram'):
                rest.pace_post({'user': 'default', 'platform': platform, 'placement': 'feed', 'segment_index': 0},
                               {}, {'scheduled_date': '2026-12-08T16:00:00Z'}, send, now, tmp)
            with open(os.path.join(tmp, rest.PACING_HISTORY_CACHE)) as stream:
                saved = json.load(stream)
        self.assertEqual(sum('/history' in c for c in calls), 1)
        self.assertEqual(sum('/schedule' in c for c in calls), 3)
        self.assertEqual(saved['entries'], [])


if __name__ == '__main__':
    unittest.main()
