#!/usr/bin/env python3
"""Offline regression tests. No live provider calls or publishing."""
import copy
from datetime import date
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import upload_post_rest as rest
import caption_gate

# The tests below drive transport, scheduling and platform contracts with short placeholder copy, and
# some still exercise the Threads route that Texas no longer posts to. The caption gate's post floors
# and its Threads refusal are therefore switched off for them and tested on real copy in
# CaptionGateTests, which puts both back. Every other caption rule stays on for every test.
REAL_FLOOR, REAL_DROPPED = dict(caption_gate.FLOOR), dict(caption_gate.DROPPED)
caption_gate.FLOOR.clear()
caption_gate.DROPPED.clear()

FIXTURES = tempfile.TemporaryDirectory()
# The seven day story rule reads the live deck ledger; tests read an empty one (StoryRuleTests writes its own)
# and log overrides to scratch, so no test depends on, or writes to, what the routine committed.
import story_guard
story_guard.TOPICS = Path(FIXTURES.name) / 'topics.json'
story_guard.TOPICS.write_text('{"entries": []}')
story_guard.OVERRIDES = Path(FIXTURES.name) / 'overrides.jsonl'
MEDIA = Path(FIXTURES.name) / 'released.mp4'
MEDIA.write_bytes(b'released')
SECOND = Path(FIXTURES.name) / 'second.jpg'
SECOND.write_bytes(b'second')
SHA = rest.file_hash(MEDIA)
# The Texas Facebook copy (owner, December 6th, 2026): it plays a Lyria beat, so Pinterest, which
# takes only a copy with no music, still refuses this file.
Path(str(MEDIA) + '.music.json').write_text(json.dumps({'video_sha256': SHA, 'source': 'lyria'}))
SECOND_SHA = rest.file_hash(SECOND)


# Pinterest made for search (owner, December 6th, 2026). Tests pin the builder's real 2:3 pin, to a
# board config of their own, linking story pages that exist in a docs tree of their own.
import pinterest_pin
PIN_DIR = Path(FIXTURES.name) / 'pin'
PIN_ART = Path(FIXTURES.name) / 'plate.png'
pinterest_pin.Image.new('RGB', (2160, 2700), (90, 70, 110)).save(PIN_ART)
PIN = pinterest_pin.build_pin(PIN_ART, 'How ERCOT uses AI to forecast Texas power demand', 'The grid desk', PIN_DIR / 'pin.png')
TEST_BOARDS = {'profile': 'default',
               'brand_board': {'id': '555', 'name': 'Texas AI Docket'},
               'topic_boards': [{'id': '556', 'name': 'Texas Power Grid and ERCOT',
                                 'routing_keywords': ['ercot', 'grid', 'power grid', 'megawatt']},
                                {'id': '557', 'name': 'Texas Data Centers',
                                 'routing_keywords': ['data center', 'abilene', 'zoning', 'megawatt']}]}
rest.PINTEREST_BOARDS = TEST_BOARDS
DOCS = Path(FIXTURES.name) / 'docs'
STORY_PAGES = ('decisions/2026-12-01-ercot-ai-forecast/', 'decisions/2026-12-01-rrc/',
               'item/tx-2026-0412/', 'bills/sb-481/')
for _page in STORY_PAGES + ('videos/', 'videos/clip/', 'record/'):
    (DOCS / _page).mkdir(parents=True, exist_ok=True)
    (DOCS / _page / 'index.html').write_text('<html></html>')
rest.DOCS = DOCS
REAL_VIDEO_CLEARED = rest.video_cleared
rest.video_cleared = lambda path, platform: None  # the gate's own replays live in quality_rules_test.py
PIN_TITLE = 'How ERCOT uses AI to forecast Texas power grid demand'
PIN_DESCRIPTION = ('ERCOT, the Texas power grid operator, uses AI models to forecast electric demand as new data '
                   'centers come online in Abilene and across West Texas. What the forecast changes for grid '
                   'reliability and electric bills.')
PIN_PAGE = 'https://texasaidocket.com/decisions/2026-12-01-ercot-ai-forecast/'


def manifest(platform='facebook', kind='video', placement='feed', repo='TexasAIDispatch'):
    return {'repository': 'Talonsturgill/' + repo, 'edition_id': '2026-11-10',
            'user': 'default', 'platform': platform,
            'placement': placement, 'segment_index': 0, 'media_type': kind,
            'media': [{'path': str(MEDIA), 'sha256': SHA}],
            'title': 'Released daily edition',
            'options': ({'facebook_page_id': '113073681274871'} if platform == 'facebook' else
                        {'first_comment': 'The record is at https://texasaidocket.com/'} if kind == 'document' else {})}


class VideoGateWiringTests(unittest.TestCase):
    def test_every_automated_video_passes_the_gate(self):
        seen = []
        rest.video_cleared = lambda path, platform: seen.append(platform)
        try:
            rest.build(manifest('instagram', 'video', repo='TexasAIDocket'))
        finally:
            rest.video_cleared = lambda path, platform: None
        self.assertEqual(seen, ['instagram'])

    def test_a_cut_nobody_watched_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            fake = Path(d) / 'cut.mp4'
            fake.write_bytes(b'not a video')
            with self.assertRaisesRegex(ValueError, 'video gate refused'):
                REAL_VIDEO_CLEARED(fake, 'instagram')


class FacebookMusicTests(unittest.TestCase):
    def test_x_is_never_read_live(self):
        # Dec 7th, 2026: live X reads spent the shared daily X budget and X posts failed.
        def send(path, *a, **k): raise AssertionError('no X read may reach Upload-Post')
        for route, query in (('media', {'user': 'default', 'platform': 'x'}),
                             ('media', {'user': 'default', 'platform': 'X'})):
            with self.assertRaisesRegex(ValueError, 'X is never read live'):
                rest.read(route, query, send)

    # Owner, December 6th, 2026: Facebook takes the Facebook copy, with the music its sidecar names.
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def video(self, name, source=None, sha=None):
        path = Path(self.dir.name) / name
        path.write_bytes(name.encode())
        digest = rest.file_hash(path)
        if source:
            Path(str(path) + '.music.json').write_text(json.dumps({'video_sha256': sha or digest, 'source': source}))
        return {'path': str(path), 'sha256': digest}

    def facebook(self, item, title='Released daily edition', placement='feed', **options):
        m = manifest('facebook', 'video', placement)
        m['media'], m['title'] = [item], title
        if placement == 'story':
            m['segment_index'] = 1
        m['options'].update(options)
        return m

    def test_a_video_without_its_sidecar_is_refused(self):
        for placement in ('feed', 'story'):
            with self.assertRaisesRegex(ValueError, 'Facebook copy'):
                rest.build(self.facebook(self.video('master.mp4'), placement=placement))

    def test_the_facebook_copy_goes_with_its_music(self):
        # Owner, December 6th, 2026: Facebook gets music again, the rotation track or a Lyria beat.
        for source in ('library', 'lyria', 'none'):
            rest.build(self.facebook(self.video(source + '.mp4', source)))

    def test_an_unknown_or_changed_sidecar_is_refused(self):
        for source in ('kevin_macleod', 'cc-by-4.0'):
            with self.assertRaisesRegex(ValueError, 'library track, a Lyria beat or no music'):
                rest.build(self.facebook(self.video(source + '.mp4', source)))
        with self.assertRaisesRegex(ValueError, 'does not match'):
            rest.build(self.facebook(self.video('stale.mp4', 'lyria', sha='0' * 64)))

    def test_a_library_credit_goes_only_with_a_library_track(self):
        credit = 'Music "Immersed" by Kevin MacLeod, incompetech.com'
        rest.build(self.facebook(self.video('lib.mp4', 'library'), title=credit))
        item = self.video('fb.mp4', 'lyria')
        for title in (credit, 'Score from incompetech'):
            with self.assertRaisesRegex(ValueError, 'credits no library track'):
                rest.build(self.facebook(item, title=title))
        with self.assertRaisesRegex(ValueError, 'credits no library track'):
            rest.build(self.facebook(item, description='Music by Kevin  MacLeod'))
        with self.assertRaisesRegex(ValueError, 'credits no library track'):
            rest.build(self.facebook(self.video('quiet.mp4', 'none'), title=credit))

    def test_other_platforms_keep_the_master_and_its_credit(self):
        item = self.video('master.mp4')
        for platform in ('instagram', 'tiktok'):
            m = manifest(platform, 'video')
            m['media'], m['title'] = [item], 'Music "Immersed" by Kevin MacLeod (incompetech.com)'
            rest.build(m)


# Placeholder bytes stand in for videos here, so the sound and motion check is given a passing verdict
# for them; SoundMotionGateTests puts the real decision back and drives it.
PASSING = {'passed': True, 'problems': [], 'work_orders': []}
REAL_VERDICT = rest.sound_motion_verdict
_SOUND_MOTION = patch.object(rest, 'sound_motion_verdict', return_value=PASSING)


def setUpModule():
    _SOUND_MOTION.start()


def tearDownModule():
    _SOUND_MOTION.stop()


class SoundMotionGateTests(unittest.TestCase):
    """Owner, December 9th, 2026: no Texas video posts from this repository without passing the sound
    and motion check, from any lane."""
    FAILING = {'passed': False, 'problems': ['motion: this is a slideshow'],
               'work_orders': ['motion: rebuild the film with rigged, acting characters']}

    def test_a_failing_video_is_refused_with_its_work_orders(self):
        with patch.object(rest, 'sound_motion_verdict', return_value=self.FAILING):
            with self.assertRaisesRegex(ValueError, 'sound and motion check failed.*slideshow.*Remake it.*rigged'):
                rest.build(manifest(repo='TexasAIDocket'))

    def test_a_passing_video_goes_on(self):
        with patch.object(rest, 'sound_motion_verdict', return_value=PASSING) as verdict:
            rest.build(manifest(repo='TexasAIDocket'))
        verdict.assert_called_once_with(str(MEDIA))

    def test_an_unreadable_video_is_never_posted(self):
        with patch.object(rest, 'sound_motion_verdict', REAL_VERDICT), \
                patch.object(rest.sound_motion_check, 'cached', side_effect=RuntimeError('video decode failed')):
            with self.assertRaisesRegex(ValueError, 'could not read the video'):
                rest.build(manifest(repo='TexasAIDocket'))
        # Placeholder bytes that are no video at all are refused by the real check, and on the owner's
        # own post too, because an unreadable file is no verdict to note.
        with patch.object(rest, 'sound_motion_verdict', REAL_VERDICT):
            with self.assertRaisesRegex(ValueError, 'sound and motion'):
                rest.build(manifest(repo='TexasAIDocket'))
            mine = dict(manifest(repo='TexasAIDocket'), edition_id='operator-2026-12-09-reel',
                        operator_request='post this reel now')
            with self.assertRaisesRegex(ValueError, 'could not read the video'):
                rest.build(mine, [])

    def test_every_platform_placement_and_lane_is_checked(self):
        cases = [('instagram', 'story', 'TexasAIDispatch'), ('instagram', 'feed', 'TexasAIDocket'),
                 ('youtube', 'feed', 'TexasAIDocket'), ('facebook', 'feed', 'TexasAIDocket'),
                 ('tiktok', 'feed', 'TexasAIDispatch'), ('linkedin', 'feed', 'TexasAIDispatch')]
        for platform, placement, repo in cases:
            m = manifest(platform, placement=placement, repo=repo)
            if platform == 'youtube':
                m['options'] = {'youtube_description': 'Released daily edition'}
            with patch.object(rest, 'sound_motion_verdict', return_value=self.FAILING):
                with self.assertRaisesRegex(ValueError, 'sound and motion', msg=platform + ' ' + repo):
                    rest.build(m)

    def test_a_velocity_video_is_checked_before_its_approval(self):
        m = dict(manifest('linkedin', repo='TexasAIDocket'), edition_id='velocity-2026-12-09-1')
        with patch.object(rest, 'sound_motion_verdict', return_value=self.FAILING):
            with self.assertRaisesRegex(ValueError, 'sound and motion'):
                rest.build(m)

    def test_photos_and_documents_are_not_this_check(self):
        with patch.object(rest, 'sound_motion_verdict', side_effect=AssertionError('not a video')):
            m = manifest('instagram', 'photos', repo='TexasAIDocket')
            m['media'] = [{'path': str(SECOND), 'sha256': SECOND_SHA}]
            try:
                rest.build(m)
            except ValueError as error:
                self.assertNotIn('sound and motion', str(error))

    def test_the_owners_own_post_carries_the_verdict_as_a_note(self):
        m = dict(manifest(repo='TexasAIDocket'), edition_id='operator-2026-12-09-reel',
                 operator_request='post this reel now')
        notes = []
        with patch.object(rest, 'sound_motion_verdict', return_value=self.FAILING):
            rest.build(m, notes)
        self.assertTrue(any('sound and motion check failed' in n for n in notes))


class MemoryState:
    def __init__(self):
        self.entries = {}
        self.results = {}

    def claim(self, identity, fingerprint):
        key = rest.digest(identity)
        if key in self.entries:
            raise ValueError('existing durable intent')
        claim = {'key': key, 'owner': 'unique-owner', 'fingerprint': fingerprint}
        self.entries[key] = claim
        return claim

    def save_result(self, claim, receipt):
        self.results[claim['key']] = receipt


class RestTests(unittest.TestCase):
    def setUp(self):
        self.remote = MemoryState()
        mock = patch.object(rest, 'GitState', return_value=self.remote)
        mock.start()
        self.addCleanup(mock.stop)
        # A Monday, so the Tuesday and Thursday BILLS ask never changes another test's caption.
        day = patch.object(rest, 'central_today', return_value=date(2026, 12, 7))
        day.start()
        self.addCleanup(day.stop)

    def test_bills_ask_on_deck_instagram_tuesday_and_thursday_only(self):
        m = manifest('instagram', 'video', repo='TexasAIDocket')
        _, fields, _, _ = rest.build(m)
        self.assertEqual(fields['title'], 'Released daily edition')
        for day in (date(2026, 12, 8), date(2026, 12, 10)):
            with patch.object(rest, 'central_today', return_value=day):
                _, fields, _, _ = rest.build(manifest('instagram', 'video', repo='TexasAIDocket'))
                self.assertTrue(fields['title'].startswith('Released daily edition\n\nComment BILLS'))
                self.assertIn('January 12', fields['title'])
                self.assertEqual(rest.public_copy_problems('ask', fields['title'], 2200), [])
        with patch.object(rest, 'central_today', return_value=date(2027, 1, 14)):
            _, fields, _, _ = rest.build(manifest('instagram', 'photos', repo='TexasAIDocket'))
            self.assertTrue(fields['title'].endswith('daily Texas AI email, bills included.'))

    def test_bills_ask_goes_in_the_description_when_it_carries_the_caption(self):
        # December 3rd, 2026: the Reel sent a headline as title and the caption as description,
        # Instagram showed the description, and the ask on the title never appeared.
        with patch.object(rest, 'central_today', return_value=date(2026, 12, 3)):
            m = manifest('instagram', 'video', repo='TexasAIDocket')
            m['title'] = 'Lubbock headline'
            m['options'] = {'description': 'Body of the caption.\n\nFollow for a new Texas AI story every day.'}
            _, fields, _, _ = rest.build(m)
            self.assertEqual(fields['title'], 'Lubbock headline')
            self.assertTrue(fields['description'].startswith('Body of the caption.'))
            self.assertIn('\n\nComment BILLS', fields['description'])
            self.assertEqual(fields['description'].count('BILLS'), 1)

    def test_bills_ask_never_on_other_placements_brands_or_twice(self):
        with patch.object(rest, 'central_today', return_value=date(2026, 12, 8)):
            for m in (manifest('instagram', 'video', repo='TexasAIDispatch'),
                      manifest('facebook', 'video', repo='TexasAIDocket'),
                      manifest('instagram', 'video', placement='story', repo='TexasAIDispatch')):
                _, fields, _, _ = rest.build(m)
                self.assertNotIn('BILLS', fields['title'])
            m = manifest('instagram', 'video', repo='TexasAIDocket')
            m['title'] = 'Released daily edition\n\nComment BILLS for alerts.'
            _, fields, _, _ = rest.build(m)
            self.assertEqual(fields['title'].count('BILLS'), 1)

    # LinkedIn organization tags (owner, November 30th, 2026).
    HM = {'name': 'Houston Methodist', 'urn': 'urn:li:organization:4529'}
    UT = {'name': 'The University of Texas at Austin', 'urn': 'urn:li:organization:3065'}

    def tagged_manifest(kind='document', repo='TexasAIDocket', **options):
        m = manifest('linkedin', kind, repo=repo)
        m['options'].update(options)
        m['mentions'] = [dict(RestTests.HM)]
        return m

    def test_tag_goes_on_exact_name_in_commentary(self):
        m = RestTests.tagged_manifest(description='Houston Methodist now reads scans with AI. Houston Methodist said so.')
        fields = rest.build(m)[1]
        self.assertEqual(fields['description'],
                         '@[Houston Methodist](urn:li:organization:4529) now reads scans with AI. Houston Methodist said so.')
        self.assertNotIn('@[', fields['title'])

    def test_tag_skipped_when_name_is_not_written_exactly(self):
        for text in ('houston methodist reads scans.', 'Houston Methodists read scans.', 'No name here.'):
            m = RestTests.tagged_manifest(description=text)
            self.assertEqual(rest.build(m)[1]['description'], text)

    def test_video_commentary_moves_title_into_linkedin_description(self):
        m = RestTests.tagged_manifest('video', 'TexasAIDispatch')
        m['title'] = 'Houston Methodist tests an AI nurse line.'
        fields = rest.build(m)[1]
        self.assertEqual(fields['linkedin_description'],
                         '@[Houston Methodist](urn:li:organization:4529) tests an AI nurse line.')
        self.assertEqual(fields['title'], 'Houston Methodist tests an AI nurse line.')

    def test_no_tag_inside_another_tag(self):
        m = RestTests.tagged_manifest(description='The University of Texas at Austin and Houston Methodist.')
        m['mentions'] = [dict(RestTests.UT), {'name': 'Texas', 'urn': 'urn:li:organization:1'}, dict(RestTests.HM)]
        self.assertEqual(rest.build(m)[1]['description'],
                         '@[The University of Texas at Austin](urn:li:organization:3065) and '
                         '@[Houston Methodist](urn:li:organization:4529).')

    def test_tags_only_on_linkedin_and_raw_tokens_become_names(self):
        m = manifest('facebook')
        m['mentions'] = [dict(RestTests.HM)]
        with self.assertRaises(ValueError): rest.build(m)
        m = manifest('facebook')
        m['title'] = '@[Houston Methodist](urn:li:organization:4529) reads scans.'
        self.assertEqual(rest.build(m)[1]['title'], 'Houston Methodist reads scans.')
        m = manifest('linkedin', 'document', repo='TexasAIDocket')
        m['options']['description'] = 'Ask @[Somebody](urn:li:organization:99) today.'
        self.assertEqual(rest.build(m)[1]['description'], 'Ask Somebody today.')

    def test_bad_tags_refused(self):
        for bad in ([{'name': 'Houston Methodist', 'urn': 'urn:li:person:abc'}],
                    [{'name': '', 'urn': 'urn:li:organization:4529'}],
                    [{'name': 'A](urn:li:organization:1) [B', 'urn': 'urn:li:organization:4529'}],
                    [dict(RestTests.HM), dict(RestTests.HM)],
                    [{'name': 'Texas AI Docket', 'urn': 'urn:li:organization:78748279'}],
                    [{'name': 'N' + str(i), 'urn': 'urn:li:organization:' + str(i)} for i in range(1, 7)]):
            m = RestTests.tagged_manifest(description='Houston Methodist reads scans.')
            m['mentions'] = bad
            with self.assertRaises(ValueError): rest.build(m)

    def test_org_lookup_is_texas_only_and_well_formed(self):
        code, response = rest.read('linkedin-org', {'user': 'default', 'url': 'https://www.linkedin.com/company/houston-methodist/'},
                                   send=lambda path: (200, {'success': True, 'name': 'Houston Methodist'}))
        self.assertEqual(response['name'], 'Houston Methodist')
        for query in ({'user': 'other', 'url': 'houston-methodist'},
                      {'user': 'default', 'url': 'https://www.linkedin.com/in/someone'},
                      {'user': 'default', 'url': 'https://evil.example/company/x'},
                      {'user': 'default'}):
            with self.assertRaises(ValueError):
                rest.read('linkedin-org', query, send=lambda *a: self.fail('network'))

    def test_upload_keeps_only_tags_upload_post_confirms(self):
        answers = {'urn:li:organization:4529': (200, {'success': True, 'urn': 'urn:li:organization:4529', 'name': 'Houston Methodist'}),
                   'urn:li:organization:3065': (200, {'success': True, 'urn': 'urn:li:organization:3065', 'name': 'UT Austin'})}

        def send(path, *rest_args):
            self.assertFalse(rest_args, 'dry run must not post')
            self.assertIn('/uploadposts/linkedin/resolve-organization?', path)
            for urn, answer in answers.items():
                if urn.replace(':', '%3A') in path:
                    return answer
            raise RuntimeError('transport failed')

        m = RestTests.tagged_manifest(description='The University of Texas at Austin and Houston Methodist and Port Houston.')
        m['mentions'] = [dict(RestTests.UT), dict(RestTests.HM), {'name': 'Port Houston', 'urn': 'urn:li:organization:77'}]
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(m, d, True, send=send)
        self.assertEqual(result['fields']['description'],
                         'The University of Texas at Austin and @[Houston Methodist](urn:li:organization:4529) and Port Houston.')
        self.assertEqual(result['untagged'], ['The University of Texas at Austin', 'Port Houston'])

    def test_facebook_full_video_is_explicit(self):
        path, fields, _, _ = rest.build(manifest())
        self.assertEqual(path, '/upload')
        self.assertEqual(fields['facebook_media_type'], 'VIDEO')
        self.assertEqual(fields['video_state'], 'PUBLISHED')
        self.assertEqual(fields['platform[]'], 'facebook')

    def test_reels_cannot_override_facebook_feed(self):
        m = manifest(); m['options']['facebook_media_type'] = 'REELS'
        with self.assertRaises(ValueError): rest.build(m)

    def test_facebook_needs_verified_page(self):
        m = manifest(); m['options'] = {}
        with self.assertRaises(ValueError): rest.build(m)

    def test_only_texas_repositories_are_bound(self):
        self.assertEqual(set(rest.BRANDS), {'Talonsturgill/TexasAIDocket',
                                           'Talonsturgill/TexasAIDispatch'})
        with self.assertRaises(ValueError):
            rest.build(manifest(repo='other-brand'))

    def test_all_brand_bindings(self):
        for repo, (user, org, kind) in rest.BRANDS.items():
            m = manifest('linkedin', 'video' if kind == 'video' else 'document', repo=repo.split('/')[1])
            _, fields, _, _ = rest.build(m)
            self.assertEqual(fields['user'], user)
            self.assertEqual(fields['target_linkedin_page_id'], 'urn:li:organization:' + org)
            self.assertEqual(fields['visibility'], 'PUBLIC')
            m['user'] = 'other'
            with self.assertRaises(ValueError): rest.build(m)

    def test_bound_linkedin_numeric_and_urn_normalize(self):
        for selector in ('78748279', 'urn:li:organization:78748279'):
            for repo, kind in [('TexasAIDispatch', 'video'), ('TexasAIDocket', 'document')]:
                m = manifest('linkedin', kind, repo=repo)
                m['options']['target_linkedin_page_id'] = selector
                self.assertEqual(rest.build(m)[1]['target_linkedin_page_id'], 'urn:li:organization:78748279')
        m['options']['target_linkedin_page_id'] = 'urn:li:organization:117084989'
        with self.assertRaises(ValueError): rest.build(m)

    def test_media_read_rejects_other_organization(self):
        with self.assertRaises(ValueError):
            rest.read('media', {'user': 'default', 'platform': 'linkedin',
                                'page_urn': '117084989'},
                      send=lambda *args: self.fail('network'))

    def test_read_only_pins_and_email_redaction(self):
        for route in ('linkedin-pin', 'facebook-pin'):
            code, response = rest.read(route, {'profile_username': 'default'},
                                      send=lambda path: (200, {'user_email': 'private', 'selected_page_id': 'bound'}))
            self.assertEqual(response, {'selected_page_id': 'bound'})
            with self.assertRaises(ValueError): rest.read(route, {'profile_username': 'other'})
        response = {'history': [{'user_email': 'private', 'post_caption': 'copy', 'request_id': 'r1'}]}
        self.assertEqual(rest.redact(response)['history'][0], {'post_caption': 'copy', 'request_id': 'r1'})
        self.assertIn('user_email', response['history'][0])

    def test_unexpected_credentials_and_signed_urls_redacted(self):
        data = {'request_id': 'r1', 'job_id': 'j1', 'privacy_level': 'PUBLIC_TO_EVERYONE',
                'result': {'access_token': 'secret', 'Authorization': 'secret',
                           'refresh_token': 'secret', 'api_key': 'secret',
                           'url': 'https://storage.example/file?X-Amz-Signature=secret'},
                'post_url': 'https://facebook.com/story.php?story_fbid=123&id=456'}
        clean = rest.redact(data)
        self.assertNotIn('secret', json.dumps(clean))
        self.assertEqual(clean['post_url'], data['post_url'])
        self.assertEqual(clean['request_id'], 'r1')
        self.assertEqual(clean['privacy_level'], 'PUBLIC_TO_EVERYONE')

    def test_wrong_organization_refused(self):
        m = manifest('linkedin'); m['options']['target_linkedin_page_id'] = '117084989'
        with self.assertRaises(ValueError): rest.build(m)

    def test_unknown_platform_and_batch_refused(self):
        for platform in ('threads', ['facebook', 'linkedin']):
            m = manifest(); m['platform'] = platform
            with self.assertRaises((ValueError, TypeError)): rest.build(m)

    def test_stories_have_explicit_placement(self):
        for platform, key in [('facebook', 'facebook_media_type'), ('instagram', 'media_type')]:
            m = manifest(platform, placement='story')
            self.assertEqual(rest.build(m)[1][key], 'STORIES')
            m['media'] *= 2
            with self.assertRaises(ValueError): rest.build(m)

    def test_no_story_on_linkedin(self):
        with self.assertRaises(ValueError): rest.build(manifest('linkedin', placement='story'))

    def test_instagram_photo_carousel_enum_and_order(self):
        m = manifest('instagram', 'photos', repo='TexasAIDocket')
        m['media'].append({'path': str(SECOND), 'sha256': SECOND_SHA})
        path, fields, media, _ = rest.build(m)
        self.assertEqual(path, '/upload_photos')
        self.assertEqual(fields['media_type'], 'IMAGE')
        self.assertEqual(media[1]['sha256'], SECOND_SHA)
        m['options']['media_type'] = 'CAROUSEL'
        with self.assertRaises(ValueError): rest.build(m)

    def test_deck_reel_goes_to_instagram_facebook_youtube_feed(self):
        m = manifest('instagram', 'video', repo='TexasAIDocket')
        _, fields, _, _ = rest.build(m)
        self.assertEqual(fields['media_type'], 'REELS')
        m = manifest('facebook', 'video', repo='TexasAIDocket')
        _, fields, _, _ = rest.build(m)
        self.assertEqual(fields['facebook_media_type'], 'REELS')
        m = manifest('youtube', 'video', repo='TexasAIDocket')
        m['options'] = {'youtube_description': 'Released deck'}
        _, fields, _, _ = rest.build(m)
        self.assertEqual(fields['privacyStatus'], 'public')

    def test_deck_reel_refused_elsewhere(self):
        # Owner, December 24th, 2026: "we always want reels, not photos". TikTok and X take the deck
        # Reel; LinkedIn keeps the released PDF.
        with self.assertRaises(ValueError): rest.build(manifest('linkedin', 'video', repo='TexasAIDocket'))
        _, fields, _, _ = rest.build(manifest('tiktok', 'video', repo='TexasAIDocket'))
        self.assertEqual(fields['platform[]'], 'tiktok')
        with self.assertRaises(ValueError): rest.build(manifest('instagram', 'video', placement='story', repo='TexasAIDocket'))

    def test_film_facebook_stays_full_video(self):
        _, fields, _, _ = rest.build(manifest('facebook', 'video', repo='TexasAIDispatch'))
        self.assertEqual(fields['facebook_media_type'], 'VIDEO')

    def test_youtube_photos_refused(self):
        with self.assertRaises(ValueError): rest.build(manifest('youtube', 'photos', repo='TexasAIDocket'))

    def test_document_has_only_document_schema(self):
        m = manifest('linkedin', 'document', repo='TexasAIDocket')
        path, fields, _, _ = rest.build(m)
        self.assertEqual(path, '/upload_document')
        self.assertNotIn('async_upload', fields)
        m['options']['media_type'] = 'IMAGE'
        with self.assertRaises(ValueError): rest.build(m)

    def test_tiktok_public_not_draft(self):
        m = manifest('tiktok')
        fields = rest.build(m)[1]
        self.assertEqual(fields['post_mode'], 'DIRECT_POST')
        self.assertEqual(fields['privacy_level'], 'PUBLIC_TO_EVERYONE')
        m['options']['post_mode'] = 'MEDIA_UPLOAD'
        with self.assertRaises(ValueError): rest.build(m)

    def test_tiktok_photos_need_caption(self):
        m = manifest('tiktok', kind='photos', repo='TexasAIDocket')
        with self.assertRaises(ValueError): rest.build(m)
        m['options']['description'] = '   '
        with self.assertRaises(ValueError): rest.build(m)
        m['options']['description'] = 'Standard tests can miss the struggle.'
        fields = rest.build(m)[1]
        # Upload-Post ignores `description` on TikTok when a title is present, so it must ship as tiktok_description
        self.assertEqual(fields['tiktok_description'], 'Standard tests can miss the struggle.')
        self.assertNotIn('description', fields)

    def test_youtube_separate_description(self):
        m = manifest('youtube')
        with self.assertRaises(ValueError): rest.build(m)
        m['options']['youtube_description'] = 'Read more at https://texasaidocket.com/'
        self.assertEqual(rest.build(m)[1]['privacyStatus'], 'public')

    def test_outbound_copy_is_url_free_for_every_social_placement(self):
        cases = [('TexasAIDispatch', 'video', p, 'feed')
                 for p in ('facebook', 'linkedin', 'instagram', 'tiktok', 'youtube')]
        cases += [('TexasAIDocket', 'photos', p, 'feed')
                  for p in ('facebook', 'instagram', 'tiktok')]
        cases += [('TexasAIDocket', 'document', 'linkedin', 'feed')]
        cases += [(repo, kind, p, 'story')
                  for repo, kind in (('TexasAIDispatch', 'video'), ('TexasAIDocket', 'photos'))
                  for p in ('facebook', 'instagram')]
        for repo, kind, platform, placement in cases:
            with self.subTest(repo=repo, kind=kind, platform=platform, placement=placement):
                m = manifest(platform, kind, placement, repo)
                m['title'] = 'What changed? texasaidocket.com/news'
                comment = 'The record is at https://texasaidocket.com/'
                m['options'].update(description='Read [the public record](https://example.gov/a).',
                                    first_comment=comment)
                overrides = {'youtube_title', 'youtube_description'} if platform == 'youtube' else {
                    platform + '_description'
                }
                overrides &= rest.OPTIONS[kind]
                for key in overrides:
                    m['options'][key] = 'What happens next? bit.ly/case'
                with tempfile.TemporaryDirectory() as d:
                    fake_curl = subprocess.CompletedProcess([], 0, stdout='{"request_id":"r1"}\n200')
                    with patch.object(rest.subprocess, 'run', return_value=fake_curl) as run:
                        result = rest.upload(m, d, state_store=MemoryState())
                    self.assertEqual(result['state'], 'SCHEDULED')
                    args = run.call_args.args[0]
                    fields = dict(args[i + 1].split('=', 1) for i, arg in enumerate(args) if arg == '--form-string')
                    self.assertEqual(fields['title'], 'What changed?')
                    if platform == 'tiktok' and kind == 'photos':
                        self.assertNotIn('description', fields)  # the caption ships as tiktok_description
                    else:
                        self.assertEqual(fields['description'], 'Read the public record.')
                    self.assertTrue(any(arg.startswith(rest.ENDPOINTS[kind][1] + '=@') for arg in args))
                    for key in overrides:
                        # The one link a Texas YouTube description gains is the Telegram join line
                        # (owner, December 6th, 2026), added after every URL is stripped.
                        self.assertEqual(fields[key], 'What happens next?' + (
                            '\n\n' + rest.TELEGRAM_JOIN if key == 'youtube_description' else ''))
                    if placement == 'story':
                        self.assertNotIn('first_comment', fields)
                    else:
                        self.assertEqual(fields['first_comment'], comment)

    def test_comment_is_optional_and_never_promoted(self):
        m = manifest('tiktok')
        m['options'].update(description='Watch the hearing. www.example.gov',
                            first_comment='https://texasaidocket.com/', disable_comment=True)
        _, fields, _, _ = rest.build(m)
        self.assertEqual(fields['description'], 'Watch the hearing.')
        self.assertNotIn('first_comment', fields)
        doc = manifest('linkedin', 'document', repo='TexasAIDocket')
        doc['options'] = {'description': 'What comes next?'}
        # Owner, December 6th, 2026: a LinkedIn post with no comment still sends readers to the site.
        self.assertIn('https://texasaidocket.com/', rest.build(doc)[1]['first_comment'])

    def test_sources_line_moves_to_the_first_comment_on_linkedin_and_facebook(self):
        # Owner, December 6th, 2026: sources go in the first comment, never in the post body.
        body = 'Bryan ISD votes on three AI items.\n\nSources are the board agenda and Community Impact.'
        for platform in ('linkedin', 'facebook'):
            with self.subTest(platform=platform):
                m = manifest(platform, 'video', repo='TexasAIDispatch')
                m['title'] = body
                m['options']['description'] = body
                fields = rest.build(m)[1]
                self.assertNotIn('Sources are', fields['title'])
                self.assertNotIn('Sources are', fields['description'])
                self.assertTrue(fields['first_comment'].startswith('Sources are the board agenda and Community Impact.'))
                self.assertIn('texasaidocket.com', fields['first_comment'])
        # A story sentence that only mentions sources stays, and other platforms are untouched here.
        m = manifest('linkedin', 'video', repo='TexasAIDispatch')
        m['title'] = 'Sources close to the board say the vote is set.'
        self.assertEqual(rest.build(m)[1]['title'], m['title'])
        self.assertEqual(rest.split_sources('Body.\n\nSource. Alston & Bird, December 1, 2026')[0], 'Body.')

    def test_every_feed_post_points_back_to_the_site(self):
        with tempfile.TemporaryDirectory() as d:
            docs = Path(d)
            (docs / 'articles' / '2026-11-10').mkdir(parents=True)
            (docs / 'articles' / '2026-11-10' / 'index.html').write_text('story')
            (docs / 'item' / 'tx-2026-0001').mkdir(parents=True)
            (docs / 'item' / 'tx-2026-0001' / 'index.html').write_text('record')
            with patch.object(rest, 'DOCS', docs):
                story = 'https://texasaidocket.com/articles/2026-11-10/'
                for platform, kind in (('linkedin', 'document'), ('facebook', 'video'), ('youtube', 'video')):
                    with self.subTest(platform=platform):
                        m = manifest(platform, kind, repo='TexasAIDocket')
                        m['options'].pop('first_comment', None)
                        if platform == 'youtube':
                            m['options'].update(youtube_title='Released', youtube_description='Released daily edition')
                        comment = rest.build(m)[1]['first_comment']
                        self.assertEqual(comment, 'Read the full story with every source on the Texas AI Docket ' + story)
                        self.assertNotIn('texasaidocket', rest.build(m)[1]['title'])
                # A comment of the routine's own keeps its words and gains the link once.
                m = manifest('linkedin', 'document', repo='TexasAIDocket')
                m['options']['first_comment'] = 'Sources are in the PDF.'
                self.assertEqual(rest.build(m)[1]['first_comment'],
                                 'Sources are in the PDF.\n\nRead the full story with every source on the Texas AI Docket ' + story)
                m['options']['first_comment'] = 'The record is at https://texasaidocket.com/item/tx-2026-0001/'
                self.assertEqual(rest.build(m)[1]['first_comment'], m['options']['first_comment'])
                # A named page is used, and only when the site builds it.
                m = manifest('linkedin', 'document', repo='TexasAIDocket')
                m['options'].pop('first_comment')
                m['site_page'] = 'https://texasaidocket.com/item/tx-2026-0001/'
                self.assertTrue(rest.build(m)[1]['first_comment'].endswith(m['site_page']))
                m['site_page'] = 'https://texasaidocket.com/item/tx-2026-9999/'
                with self.assertRaisesRegex(ValueError, 'site_page is not a page'):
                    rest.build(m)
                m['site_page'] = 'https://example.com/'
                with self.assertRaisesRegex(ValueError, 'site_page'):
                    rest.build(m)
                # A deck with no built page yet, and a film, fall back to the home page.
                m = manifest('linkedin', 'document', repo='TexasAIDocket')
                m['options'].pop('first_comment')
                m['edition_id'] = '2026-11-11'
                self.assertTrue(rest.build(m)[1]['first_comment'].endswith(' https://texasaidocket.com/'))
                # Instagram, TikTok and Stories carry no link, because no link there can be tapped.
                for platform, placement, repo in (('instagram', 'feed', 'TexasAIDocket'), ('tiktok', 'feed', 'TexasAIDocket'),
                                                  ('facebook', 'story', 'TexasAIDispatch')):
                    m = manifest(platform, 'video', placement, repo=repo)
                    m['segment_index'] = 1 if placement == 'story' else 0
                    if platform == 'tiktok':
                        m['media_type'], m['options'] = 'photos', {'description': 'Released daily edition'}
                    self.assertNotIn('first_comment', rest.build(m)[1])
                self.assertEqual(rest.story_page({'repository': 'Talonsturgill/TexasAIDocket',
                                                  'edition_id': '2026-11-10'}), story)

    def test_follow_for_daily_line_is_stripped(self):
        # Owner, December 3rd, 2026: no "Follow for a new Texas AI story every day" line, anywhere.
        body = 'Lubbock voted 6 to 1.\n\nWhat comes next?\n\n#Lubbock'
        for line in ('Follow for a new Texas AI story every day.', 'Follow us for daily Texas AI news',
                     'A new Texas AI story every day.', 'FOLLOW for a new story every day'):
            m = manifest('tiktok')
            m['title'] = body + '\n\n' + line
            m['options'].update(description=body + '\n\n' + line, first_comment=line + '\nMore context.')
            _, fields, _, _ = rest.build(m)
            self.assertEqual(fields['title'], body)
            self.assertEqual(fields['description'], body)
            self.assertEqual(fields['first_comment'], 'More context.')
        story = 'Follow the money. The district meets daily through the hearing and votes in January.'
        self.assertEqual(rest.follow_line_free(story), story)
        m = manifest()
        m['title'] = 'Follow for a new Texas AI story every day.'
        with self.assertRaisesRegex(ValueError, 'title/caption'):
            rest.build(m)

    def test_plain_public_copy_is_unchanged(self):
        copy = 'The U.S. share rose by 0.5 percent.\n\nWhat comes next?'
        self.assertEqual(rest.url_free_copy(copy), copy)
        self.assertEqual(rest.url_free_copy('Watch now. ftp://example.org/files'), 'Watch now.')
        m = manifest()
        m['title'] = 'https://example.com'
        with self.assertRaisesRegex(ValueError, 'besides a URL'):
            rest.build(m)

    def test_unknown_options_and_headers_refused(self):
        for option in ('Authorization', 'api_key', 'scheduled_date', 'add_to_queue', 'platformOptions'):
            m = manifest(); m['options'][option] = 'bad'
            with self.assertRaises(ValueError): rest.build(m)

    def test_local_hash_verified_before_send(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'a.mp4'; path.write_bytes(b'video')
            m = manifest('instagram'); m['media'] = [{'path': str(path), 'sha256': hashlib.sha256(b'video').hexdigest()}]
            rest.build(m)
            path.write_bytes(b'changed')
            with self.assertRaises(ValueError): rest.build(m)

    def test_signed_or_credential_media_url_refused(self):
        for url in ('http://example.com/a', 'https://a:b@example.com/a', 'https://example.com/a?sig=secret', 'https://api.upload-post.com/a'):
            m = manifest(); m['media'][0]['url'] = url
            with self.assertRaises(ValueError): rest.build(m)

    def test_dry_run_does_not_write_or_send(self):
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(manifest(), d, True, send=lambda *a: self.fail('network'))
            self.assertEqual(result['state'], 'DRY_RUN')
            self.assertEqual(list(Path(d).iterdir()), [])

    def test_intent_durable_before_send_and_accepted_not_published(self):
        with tempfile.TemporaryDirectory() as d:
            def send(*args):
                self.assertEqual(json.loads(next(Path(d).glob('*.json')).read_text())['state'], 'UNKNOWN')
                return 200, {'request_id': 'r1', 'success': True}
            result = rest.upload(manifest(), d, send=send)
            self.assertEqual(result['state'], 'SCHEDULED')
            self.assertEqual(result['request_id'], 'r1')
            saved = json.loads(Path(result['receipt']).read_text())
            self.assertEqual(saved, result)

    def test_changed_copy_and_media_cannot_repeat_logical_delivery(self):
        with tempfile.TemporaryDirectory() as d:
            rest.upload(manifest(), d, send=lambda *a: (200, {'request_id': 'r1'}))
            m = manifest(); m['title'] = 'Changed'; m['media'][0] = {'path': str(SECOND), 'sha256': SECOND_SHA}
            with self.assertRaises(ValueError): rest.upload(m, d, send=lambda *a: self.fail('duplicate send'))

    def test_timeout_is_unknown_and_cannot_repeat(self):
        with tempfile.TemporaryDirectory() as d:
            def send(*a): raise subprocess.TimeoutExpired('curl', 190)
            self.assertEqual(rest.upload(manifest(), d, send=send)['state'], 'UNKNOWN')
            with self.assertRaises(ValueError): rest.upload(manifest(), d, send=send)

    def test_500_is_unknown_not_failed(self):
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(manifest(), d, send=lambda *a: (500, {'error': 'server'}))
            self.assertEqual(result['state'], 'UNKNOWN')
            self.assertEqual(result['response']['error'], 'server')

    def test_empty_crash_receipt_blocks_retry(self):
        with tempfile.TemporaryDirectory() as d:
            preview = rest.upload(manifest(), d, True)
            Path(preview['receipt']).touch()
            with self.assertRaises(ValueError): rest.upload(manifest(), d, send=lambda *a: self.fail('send'))

    def test_segment_receipts_are_distinct(self):
        with tempfile.TemporaryDirectory() as d:
            m = manifest(placement='story')
            first = rest.upload(m, d, True)
            m['segment_index'] = 1
            self.assertNotEqual(first['receipt'], rest.upload(m, d, True)['receipt'])

    def test_read_routes_use_exact_query_contract(self):
        cases = [('tiktok-settings', {'profile': 'default'}),
                 ('media', {'user': 'default', 'platform': 'linkedin', 'page_urn': '78748279'}),
                 ('history', {'page': '2', 'limit': '100'}), ('status', {'request_id': 'r1'})]
        for route, query in cases:
            rest.read(route, query, send=lambda path: (200, {'path': path}))
        for route, query in [('tiktok-settings', {'user': 'default'}), ('media', {'user': 'default', 'platform': 'linkedin'}), ('status', {}), ('history', {'limit': '1'})]:
            with self.assertRaises(ValueError): rest.read(route, query, send=lambda *a: self.fail('network'))

    def test_remote_claim_exists_before_post(self):
        with tempfile.TemporaryDirectory() as d:
            def send(*args):
                self.assertEqual(len(self.remote.entries), 1)
                return 200, {'request_id': 'r1'}
            result = rest.upload(manifest(), d, send=send)
            self.assertTrue(result['remote_receipt_saved'])
            self.assertEqual(next(iter(self.remote.results.values()))['request_id'], 'r1')

    def test_remote_claim_failure_never_posts(self):
        with tempfile.TemporaryDirectory() as d:
            with patch.object(self.remote, 'claim', side_effect=RuntimeError('uncertain push')):
                with self.assertRaises(RuntimeError):
                    rest.upload(manifest(), d, send=lambda *a: self.fail('POST after failed claim'))
            self.assertEqual(list(Path(d).glob('*.json')), [])

    def test_fresh_container_existing_remote_claim_blocks(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            rest.upload(manifest(), first, send=lambda *a: (200, {'request_id': 'r1'}))
            with self.assertRaises(ValueError):
                rest.upload(manifest(), second, send=lambda *a: self.fail('duplicate POST'))

    def test_remote_receipt_failure_keeps_local_id_without_post_retry(self):
        calls = []
        with tempfile.TemporaryDirectory() as d:
            def send(*args):
                calls.append(args)
                return 200, {'request_id': 'r1', 'user_email': 'private'}
            with patch.object(self.remote, 'save_result', side_effect=RuntimeError('uncertain push')):
                result = rest.upload(manifest(), d, send=send)
            self.assertEqual(len(calls), 1)
            self.assertFalse(result['remote_receipt_saved'])
            self.assertEqual(result['request_id'], 'r1')
            self.assertEqual(json.loads(Path(result['receipt']).read_text())['request_id'], 'r1')

    def test_request_id_is_local_before_remote_receipt_write(self):
        with tempfile.TemporaryDirectory() as d:
            def save(claim, compact):
                local = json.loads(next(Path(d).glob('*.json')).read_text())
                self.assertEqual(local['request_id'], 'r1')
                self.assertFalse(local['remote_receipt_saved'])
                raise RuntimeError('interrupted metadata write')
            with patch.object(self.remote, 'save_result', side_effect=save):
                result = rest.upload(manifest(), d, send=lambda *a: (200, {'request_id': 'r1'}))
            self.assertEqual(result['request_id'], 'r1')

    def test_remote_receipt_contains_no_caption_paths_or_raw_errors(self):
        info = {'state': 'ACCEPTED', 'http_status': 200, 'request_id': 'r1',
                'receipt': '/private/local.json', 'response': {'caption': 'PRIVATE COPY',
                'error': 'PRIVATE ERROR', 'user_email': 'PRIVATE EMAIL', 'results': {
                'facebook': {'platform_post_id': '123_456', 'post_url': 'https://facebook.com/123_456'}}}}
        result = rest.compact_receipt(info)
        self.assertEqual(result, {'state': 'ACCEPTED', 'http_status': 200, 'request_id': 'r1',
                                 'platform_post_id': '123_456', 'post_url': 'https://facebook.com/123_456'})
        self.assertNotIn('PRIVATE', json.dumps(result))

    def test_transport_no_auth_no_redirect_no_retry_and_literal_caption(self):
        completed = subprocess.CompletedProcess([], 0, '{"request_id":"r1"}\n200', '')
        with patch.object(rest.subprocess, 'run', return_value=completed) as run:
            rest.transport('/upload', {'title': '@not-a-file', 'platform[]': 'facebook'},
                           [{'path': str(MEDIA), 'sha256': SHA}], 'video')
        args = run.call_args.args[0]
        self.assertEqual(args[:2], ['curl', '--disable'])
        self.assertNotIn('--location', args)
        self.assertEqual(args[args.index('--retry') + 1], '0')
        self.assertEqual([args[i + 1] for i, v in enumerate(args) if v == '--header'], ['Accept: application/json'])
        self.assertIn('title=@not-a-file', args)
        self.assertEqual(args[-1], rest.BASE + '/upload')

    def test_transport_nonjson_is_uncertain(self):
        completed = subprocess.CompletedProcess([], 0, '<html>error</html>\n502', '')
        with patch.object(rest.subprocess, 'run', return_value=completed):
            with self.assertRaises(RuntimeError): rest.transport('/uploadposts/users')


class XProbeTests(unittest.TestCase):
    def test_missing_ffprobe_refuses_cleanly(self):
        with patch.object(rest.subprocess, 'run', side_effect=FileNotFoundError('ffprobe')):
            with self.assertRaises(ValueError): rest.x_video_seconds('clip.mp4')


class XTests(unittest.TestCase):
    """X (Twitter) posts, added 2026-11-30. Offline; the video probe is stubbed."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.slides = []
        for n in range(9):
            path = Path(self.dir.name) / ('slide-%02d.jpg' % (n + 1))
            path.write_bytes(b'slide %d' % n)
            self.slides.append({'path': str(path), 'sha256': rest.file_hash(path)})
        film = Path(self.dir.name) / 'film.mp4'
        film.write_bytes(b'film')
        self.film = [{'path': str(film), 'sha256': rest.file_hash(film)}]
        probe = patch.object(rest, 'x_video_seconds', return_value=58.0)
        self.probe = probe.start()
        self.addCleanup(probe.stop)

    def routes(self):
        for repo, (user, _, routine) in rest.BRANDS.items():
            yield repo, user, routine

    def x_manifest(self, repo, user, routine, title='Texas just put AI on the grid desk.', **options):
        kind = 'video' if routine == 'video' else 'photos'
        media = self.film if kind == 'video' else self.slides[:4]
        return {'repository': repo, 'edition_id': '2026-11-30', 'user': user, 'platform': 'x',
                'placement': 'feed', 'segment_index': 0, 'media_type': kind, 'media': media,
                'title': title, 'options': dict(options)}

    def test_x_post_builds_for_every_route(self):
        for repo, user, routine in self.routes():
            path, fields, _, identity = rest.build(self.x_manifest(repo, user, routine))
            self.assertEqual(fields['platform[]'], 'x')
            self.assertEqual(fields['user'], user)
            self.assertEqual(identity['platform'], 'x')
            self.assertNotIn('first_comment', fields)
            self.assertEqual(path, '/upload' if routine == 'video' else '/upload_photos')

    def test_x_never_sends_a_first_comment(self):
        for repo, user, routine in self.routes():
            m = self.x_manifest(repo, user, routine, first_comment='More on the record.')
            _, fields, _, _ = rest.build(m)
            self.assertNotIn('first_comment', fields)

    def test_x_copy_rules(self):
        bad = ['x' * 281,
               'Read it at texasaidocket.com today',
               'Read it at https://example.org now',
               'A big day — for Texas',
               'Three things; all new',
               'The verdict: yes',
               'A new pattern in Austin',
               "It's not a pilot, it's a rollout",
               'Grid news #AI #Texas']
        for repo, user, routine in self.routes():
            for title in bad:
                with self.assertRaises(ValueError, msg=title):
                    rest.build(self.x_manifest(repo, user, routine, title=title))

    def test_x_weight_counts_wide_characters_double(self):
        self.assertEqual(rest.x_weight('abc'), 3)
        self.assertEqual(rest.x_weight('\U0001F916'), 2)
        for repo, user, routine in self.routes():
            rest.build(self.x_manifest(repo, user, routine, title='a' * 280))
            with self.assertRaises(ValueError):
                rest.build(self.x_manifest(repo, user, routine, title='a' * 279 + '\U0001F916'))

    def test_x_one_hashtag_is_allowed(self):
        for repo, user, routine in self.routes():
            rest.build(self.x_manifest(repo, user, routine, title='Texas puts AI on the grid desk #TexasAI'))

    def test_x_deck_needs_a_layout_past_four_images(self):
        for repo, user, routine in self.routes():
            if routine == 'video':
                continue
            m = self.x_manifest(repo, user, routine)
            m['media'] = self.slides
            with self.assertRaises(ValueError):
                rest.build(m)
            m['options']['x_thread_image_layout'] = '1,4,4'
            _, fields, _, _ = rest.build(m)
            self.assertEqual(fields['x_thread_image_layout'], '1,4,4')
            for layout in ('4,4', '0,4,4,1', '5,4', '1,4,3'):
                m['options']['x_thread_image_layout'] = layout
                with self.assertRaises(ValueError, msg=layout):
                    rest.build(m)

    def test_x_has_no_story_or_document(self):
        for repo, user, routine in self.routes():
            m = self.x_manifest(repo, user, routine)
            m['placement'] = 'story'
            with self.assertRaises(ValueError):
                rest.build(m)

    def test_x_video_length_and_layout_limits(self):
        for repo, user, routine in self.routes():
            if routine != 'video':
                continue
            self.probe.return_value = 141.0
            with self.assertRaises(ValueError):
                rest.build(self.x_manifest(repo, user, routine))
            self.probe.return_value = 140.0
            rest.build(self.x_manifest(repo, user, routine))
            with self.assertRaises(ValueError):
                rest.build(self.x_manifest(repo, user, routine, x_thread_image_layout='1'))

    def test_x_options_stay_on_x(self):
        for repo, user, routine in self.routes():
            m = self.x_manifest(repo, user, routine, x_thread_image_layout='4')
            m['platform'] = 'tiktok'
            with self.assertRaises(ValueError):
                rest.build(m)

    def test_x_receipt_keeps_an_x_permalink(self):
        info = {'state': 'ACCEPTED', 'response': {'results': {'x': {
            'platform_post_id': '1995000000000000000',
            'post_url': 'https://x.com/TexasAIDocket/status/1995000000000000000'}}}}
        receipt = rest.compact_receipt(info)
        self.assertEqual(receipt['post_url'], 'https://x.com/TexasAIDocket/status/1995000000000000000')


class NewPlatformTests(unittest.TestCase):
    """Threads, Bluesky, Pinterest, Telegram and Discord, added 2026-12-01. Offline; the probe is stubbed."""

    COPY = 'Texas put an AI rule on the grid desk today. The board votes again in March.'

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.slides = [self.file('slide-%02d.jpg' % (n + 1), b'slide %d' % n) for n in range(21)]
        self.film = [self.file('film.mp4', b'film')]
        self.cleared(self.film[0], source='none')
        self.prober = patch.object(rest, 'video_seconds', return_value=120.0)
        self.probe = self.prober.start()
        self.addCleanup(self.prober.stop)
        self.posts = []

    def file(self, name, data=b'x', size=None):
        path = Path(self.dir.name) / name
        path.write_bytes(data)
        if size is not None:
            with path.open('r+b') as stream:
                stream.truncate(size)
        return {'path': str(path), 'sha256': rest.file_hash(path)}

    def cleared(self, item, source='none', sha=None):
        side = Path(item['path'] + '.music.json')
        side.write_text(json.dumps({'video_sha256': sha or item['sha256'], 'source': source}))
        return side

    def test_pinterest_video_must_be_the_copy_without_library_music(self):
        # Owner, December 3rd, 2026: a deck Reel pin was muted for copyright over its library track.
        for repo, user, routine in self.routes():
            reel = [self.file('reel.mp4', b'reel with library music')]
            Path(reel[0]['path'] + '.music.json').unlink(missing_ok=True)
            with self.assertRaisesRegex(ValueError, 'Pinterest copy'):
                rest.build(self.new_manifest(repo, user, routine, 'pinterest', media=reel))
            # Every other platform takes the same file without a sidecar.
            rest.build(self.new_manifest(repo, user, routine, 'bluesky', media=reel))
            for source in ('kevin_macleod', 'original_score'):
                self.cleared(reel[0], source=source)
                with self.assertRaisesRegex(ValueError, 'no music'):
                    rest.build(self.new_manifest(repo, user, routine, 'pinterest', media=reel))
            self.cleared(reel[0], sha='0' * 64)
            with self.assertRaisesRegex(ValueError, 'does not match'):
                rest.build(self.new_manifest(repo, user, routine, 'pinterest', media=reel))
            self.cleared(reel[0])
            rest.build(self.new_manifest(repo, user, routine, 'pinterest', media=reel))

    def routes(self):
        for repo, (user, _, routine) in rest.BRANDS.items():
            if user == rest.NEW_PLATFORM_USER:
                yield repo, user, routine

    def options(self, platform):
        return {'pinterest': {'pinterest_description': PIN_DESCRIPTION, 'pinterest_board_id': '555',
                              'pinterest_link': PIN_PAGE},
                'bluesky': {'bluesky_alt_text': 'Cover slide of the Texas AI Docket deck'}}.get(platform, {})

    def new_manifest(self, repo, user, routine, platform, media=None, title=None, **options):
        kind = 'video' if routine == 'video' else 'photos'
        if media is None:
            media = self.film if kind == 'video' else ([{'path': PIN['path'], 'sha256': PIN['sha256']}]
                                                       if platform == 'pinterest' else self.slides[:4])
        merged = {**self.options(platform), **options}
        return {'repository': repo, 'edition_id': '2026-12-01', 'user': user, 'platform': platform,
                'placement': 'feed', 'segment_index': 0,
                'media_type': 'video' if Path(media[0]['path']).suffix in {'.mp4', '.mov', '.avi'} else kind,
                'media': media, 'title': PIN_TITLE if title is None and platform == 'pinterest' else (title or self.COPY),
                'options': merged}

    def users(self, **accounts):
        social = {name: {'handle': 'texasaidocket', 'reauth_required': False} for name in accounts.get('connected', rest.NEW_PLATFORMS)}
        social.update(accounts.get('extra', {}))
        return {'success': True, 'profiles': [{'username': 'default', 'social_accounts': social},
                                              {'username': 'another_brand', 'social_accounts': {}}]}

    def sender(self, users=None, boards=None, users_status=200):
        users = self.users() if users is None else users
        boards = {'success': True, 'boards': [{'id': '555', 'name': 'Texas AI Docket'}, {'id': '9', 'name': 'Recipes'}]} if boards is None else boards

        def send(path, fields=None, media=(), media_field=None):
            if fields is None:
                if path == '/uploadposts/users':
                    return users_status, users
                self.assertEqual(path, '/uploadposts/pinterest/boards?profile=default')
                return 200, boards
            self.posts.append((path, fields, media_field))
            return 200, {'success': True, 'request_id': 'req-1'}
        return send

    def test_each_new_platform_builds_for_every_texas_route(self):
        for repo, user, routine in self.routes():
            for platform in rest.NEW_PLATFORMS:
                m = self.new_manifest(repo, user, routine, platform, first_comment='More at https://texasaidocket.com/')
                path, fields, _, identity = rest.build(m)
                self.assertEqual(fields['platform[]'], platform)
                self.assertEqual(fields['user'], 'default')
                self.assertEqual(identity['platform'], platform)
                if platform == 'threads':
                    self.assertEqual(fields['first_comment'], 'More at https://texasaidocket.com/')
                else:
                    self.assertNotIn('first_comment', fields)
                self.assertEqual(path, '/upload' if routine == 'video' else '/upload_photos')

    def test_copy_rules_on_every_new_platform(self):
        bad = ['Read it at texasaidocket.com today',
               'Read it at https://example.org now',
               'A big day — for Texas',
               'A big day – for Texas',
               'Three things; all new',
               'The verdict: yes',
               'A new pattern in Austin',
               "It's not a pilot, it's a rollout",
               'Grid news #AI #Texas',
               '   ']
        for repo, user, routine in self.routes():
            for platform in rest.NEW_PLATFORMS:
                for title in bad:
                    with self.assertRaises(ValueError, msg=(platform, title)):
                        rest.build(self.new_manifest(repo, user, routine, platform, title=title))
                # Threads takes its topic through the API and refuses a hashtag in the text, and
                # Pinterest search reads words, so a pin carries none.
                tag = '' if platform in {'threads', 'pinterest'} else ' #TexasAI'
                rest.build(self.new_manifest(repo, user, routine, platform,
                                             title=(PIN_TITLE if platform == 'pinterest' else 'Texas AI rules') + tag))
                if platform == 'pinterest':
                    with self.assertRaises(ValueError):
                        rest.build(self.new_manifest(repo, user, routine, platform, title=PIN_TITLE + ' #TexasAI'))

    def test_length_limits(self):
        for repo, user, routine in self.routes():
            for platform, limit in (('threads', 500), ('bluesky', 300), ('pinterest', 100),
                                    ('telegram', 988), ('discord', 2000)):
                base = PIN_TITLE + ' ' if platform == 'pinterest' else ''
                rest.build(self.new_manifest(repo, user, routine, platform, title=base + 'a' * (limit - len(base))))
                with self.assertRaises(ValueError, msg=platform):
                    rest.build(self.new_manifest(repo, user, routine, platform, title=base + 'a' * (limit + 1 - len(base))))
            long = 'b' * 801
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'pinterest', pinterest_description=long))

    def test_text_options_obey_copy_rules(self):
        for repo, user, routine in self.routes():
            for platform, key in (('pinterest', 'pinterest_description'), ('pinterest', 'pinterest_alt_text'),
                                  ('threads', 'threads_alt_text'), ('bluesky', 'bluesky_alt_text'),
                                  ('discord', 'discord_alt_text')):
                for text in ('Read it at https://texasaidocket.com/', 'The verdict: yes', 'A clear pattern'):
                    with self.assertRaises(ValueError, msg=(key, text)):
                        rest.build(self.new_manifest(repo, user, routine, platform, **{key: text}))

    def test_image_counts(self):
        for repo, user, routine in self.routes():
            if routine == 'video':
                continue
            # A pin is one 2:3 image (owner, December 6th, 2026), never a carousel of slides.
            pin = [{'path': PIN['path'], 'sha256': PIN['sha256']}]
            rest.build(self.new_manifest(repo, user, routine, 'pinterest', media=pin))
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'pinterest', media=pin * 2))
            for platform, low, high in (('threads', 1, 20), ('bluesky', 1, 4),
                                        ('telegram', 1, 10), ('discord', 1, 10)):
                rest.build(self.new_manifest(repo, user, routine, platform, media=self.slides[:high]))
                rest.build(self.new_manifest(repo, user, routine, platform, media=self.slides[:low]))
                with self.assertRaises(ValueError, msg=platform):
                    rest.build(self.new_manifest(repo, user, routine, platform, media=self.slides[:high + 1]))

    def test_image_format_and_size(self):
        webp = [self.file('slide.webp', b'webp')]
        for repo, user, routine in self.routes():
            if routine == 'video':
                continue
            for platform in rest.NEW_PLATFORMS:
                with self.assertRaises(ValueError, msg=platform):
                    rest.build(self.new_manifest(repo, user, routine, platform, media=webp))
            big = [self.file('big.png', size=8 * rest.MB + 1)]
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'threads', media=big))
            rest.build(self.new_manifest(repo, user, routine, 'telegram', media=big))
            heavy = [self.file('heavy-%d.png' % n, size=9 * rest.MB) for n in range(3)]
            rest.build(self.new_manifest(repo, user, routine, 'telegram', media=heavy))
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'discord', media=heavy))

    def test_video_limits(self):
        for repo, user, routine in self.routes():
            if routine != 'video':
                continue
            for platform, longest in (('threads', 300), ('bluesky', 600), ('pinterest', 900)):
                self.probe.return_value = float(longest)
                rest.build(self.new_manifest(repo, user, routine, platform, media=self.film))
                self.probe.return_value = longest + 1.0
                with self.assertRaises(ValueError, msg=platform):
                    rest.build(self.new_manifest(repo, user, routine, platform, media=self.film))
            self.probe.return_value = 3.0
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'pinterest', media=self.film))
            self.probe.return_value = 120.0
            large = [self.file('large.mp4', size=11 * rest.MB)]
            rest.build(self.new_manifest(repo, user, routine, 'telegram', media=large))
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'discord', media=large))
            huge = [self.file('huge.mp4', size=51 * rest.MB)]
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'telegram', media=huge))
            avi = [self.file('film.avi', b'avi')]
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'threads', media=avi))

    def test_video_probe_fails_closed(self):
        self.prober.stop()
        with patch.object(rest.subprocess, 'run', side_effect=FileNotFoundError('ffprobe')):
            with self.assertRaises(ValueError): rest.video_seconds('clip.mp4')
        for output in ('', 'N/A', 'nan', 'inf', '0', '-3'):
            completed = subprocess.CompletedProcess([], 0, output + '\n', '')
            with patch.object(rest.subprocess, 'run', return_value=completed):
                with self.assertRaises(ValueError, msg=output): rest.video_seconds('clip.mp4')
        self.probe = self.prober.start()

    def test_options_stay_on_their_platform(self):
        for repo, user, routine in self.routes():
            m = self.new_manifest(repo, user, routine, 'bluesky', threads_topic_tag='TexasAI')
            with self.assertRaises(ValueError):
                rest.build(m)
            for platform, option in (('x', 'bluesky_langs'), ('tiktok', 'telegram_disable_notification'),
                                     ('threads', 'description'), ('discord', 'discord_max_file_mb'),
                                     ('pinterest', 'pinterest_title'), ('bluesky', 'bluesky_thread_overflow')):
                m = self.new_manifest(repo, user, routine, platform if platform in rest.NEW_PLATFORMS else 'threads')
                m['platform'] = platform
                m['options'][option] = 'en' if option == 'bluesky_langs' else True
                with self.assertRaises(ValueError, msg=(platform, option)):
                    rest.build(m)

    def test_threads_topic_tag_and_bluesky_language(self):
        for repo, user, routine in self.routes():
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'threads', threads_topic_tag='Texas',
                                                           threads_is_made_with_ai=True))
            self.assertEqual(fields['threads_topic_tag'], 'Texas')
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'threads'))
            self.assertEqual(fields['threads_topic_tag'], 'Texas')
            for tag in ('', 'a.b', 'A&B', 'x' * 51, '#tag', 'Texas AI', 'Other Brand'):
                with self.assertRaises(ValueError, msg=tag):
                    rest.build(self.new_manifest(repo, user, routine, 'threads', threads_topic_tag=tag))
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'bluesky'))
            self.assertEqual(fields['bluesky_langs'], 'en')
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'bluesky', bluesky_langs='english please'))

    def test_threads_site_link_rides_in_the_reply(self):
        for repo, user, routine in self.routes():
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'threads'))
            self.assertEqual(fields['first_comment'], rest.THREADS_REPLY)
            self.assertNotIn('http', fields['title'])
            good = 'The full record for this vote https://texasaidocket.com/decisions/'
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'threads', first_comment=good))
            self.assertEqual(fields['first_comment'], good)
            for reply in ('More at https://example.com/', 'No link here',
                          'Two https://texasaidocket.com/ https://texasaidocket.com/a/',
                          'Read it: https://texasaidocket.com/', 'A new pattern https://texasaidocket.com/',
                          'Follow #TexasAI https://texasaidocket.com/', 'x' * 401 + ' https://texasaidocket.com/'):
                with self.assertRaises(ValueError, msg=reply):
                    rest.build(self.new_manifest(repo, user, routine, 'threads', first_comment=reply))
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'threads', title='Texas put AI on the agenda #TexasAI'))

    def test_no_story_or_document(self):
        for repo, user, routine in self.routes():
            for platform in rest.NEW_PLATFORMS:
                m = self.new_manifest(repo, user, routine, platform)
                m['placement'] = 'story'
                with self.assertRaises(ValueError):
                    rest.build(m)
                m = self.new_manifest(repo, user, routine, platform)
                m['media_type'] = 'document'
                with self.assertRaises(ValueError):
                    rest.build(m)

    def test_pinterest_needs_description_board_and_brand_link(self):
        for repo, user, routine in self.routes():
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'pinterest'))
            self.assertEqual(fields['pinterest_link'], PIN_PAGE)
            self.assertEqual(fields['pinterest_board_id'], '555')
            # Only boards from config/pinterest_boards.json.
            rest.build(self.new_manifest(repo, user, routine, 'pinterest', pinterest_board_id='556'))
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'pinterest', pinterest_board_id='9'))
            m = self.new_manifest(repo, user, routine, 'pinterest')
            del m['options']['pinterest_description']
            with self.assertRaises(ValueError): rest.build(m)
            m = self.new_manifest(repo, user, routine, 'pinterest')
            del m['options']['pinterest_board_id']
            with self.assertRaises(ValueError): rest.build(m)
            with self.assertRaises(ValueError):
                rest.build(self.new_manifest(repo, user, routine, 'pinterest', pinterest_link='https://example.org/'))
            if routine == 'video':
                rest.build(self.new_manifest(repo, user, routine, 'pinterest', pinterest_cover_image_key_frame_time=3))
                with self.assertRaises(ValueError):
                    rest.build(self.new_manifest(repo, user, routine, 'pinterest', pinterest_cover_image_key_frame_time='3'))

    def test_pinterest_links_to_the_edition_page(self):
        for repo, user, routine in self.routes():
            page = 'https://texasaidocket.com/decisions/2026-12-01-ercot-ai-forecast/'
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'pinterest', pinterest_link=page))
            self.assertEqual(fields['pinterest_link'], page)
            for bad in ('http://texasaidocket.com/x', 'https://texasaidocket.com.evil.org/', 'https://evil.org/texasaidocket.com/',
                        'https://texasaidocket.com/../x', 'https://texasaidocket.com/a?b=c', 'https://texasaidocket.com/a b', 7):
                with self.assertRaises(ValueError, msg=bad):
                    rest.build(self.new_manifest(repo, user, routine, 'pinterest', pinterest_link=bad))

    def test_telegram_caption_bold_headline_and_link(self):
        for repo, user, routine in self.routes():
            copy = 'Austin & Dallas <get> new AI rules\nThe Railroad Commission voted 3 to 0\nIt takes effect Jan. 1'
            page = 'https://texasaidocket.com/decisions/2026-12-01-rrc/'
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'telegram', title=copy, telegram_link=page))
            self.assertEqual(fields['telegram_parse_mode'], 'HTML')
            self.assertNotIn('telegram_link', fields)
            self.assertEqual(fields['telegram_title'],
                             '<b>Austin &amp; Dallas &lt;get&gt; new AI rules</b>\nThe Railroad Commission voted 3 to 0\n'
                             'It takes effect Jan. 1\n\n<a href="' + page + '">Full record on the Texas AI Docket</a>')
            _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, 'telegram', title='One line'))
            self.assertEqual(fields['telegram_title'],
                             '<b>One line</b>\n\n<a href="https://texasaidocket.com/">Full record on the Texas AI Docket</a>')
            for bad in ('https://t.me/x', 'https://texasaidocket.com/"><b>x', 'javascript:alert(1)'):
                with self.assertRaises(ValueError, msg=bad):
                    rest.build(self.new_manifest(repo, user, routine, 'telegram', telegram_link=bad))
            for option in ('telegram_title', 'telegram_parse_mode'):
                with self.assertRaises(ValueError, msg=option):
                    rest.build(self.new_manifest(repo, user, routine, 'telegram', **{option: 'HTML'}))

    def test_telegram_caption_never_doubles_markdown_bold(self):
        link = 'https://texasaidocket.com/'
        for wrapped in ('**Texas votes Thursday on who pays for the power lines**',
                        '__Texas votes Thursday on who pays for the power lines__'):
            caption, visible = rest.telegram_caption(wrapped + '\nMore here', link)
            self.assertTrue(caption.startswith('<b>Texas votes Thursday on who pays for the power lines</b>\n'))
            self.assertNotIn('*', caption)
            self.assertNotIn('__', caption)

    def test_new_platforms_are_texas_only(self):
        with self.assertRaises(ValueError):
            rest.read('pinterest-boards', {'profile': 'another_brand'}, self.sender())
        for repo, (user, _, routine) in rest.BRANDS.items():
            if user == rest.NEW_PLATFORM_USER:
                continue
            m = self.new_manifest(repo, user, routine, 'threads')
            with self.assertRaises(ValueError):
                rest.build(m)
            with self.assertRaises(ValueError):
                rest.upload(m, self.dir.name, send=self.sender(), state_store=MemoryState())

    def test_not_connected_is_skipped_with_no_claim_or_post(self):
        for repo, user, routine in self.routes():
            for platform in rest.NEW_PLATFORMS:
                if platform in rest.DROPPED_PLATFORMS:
                    continue
                store = MemoryState()
                others = [p for p in rest.NEW_PLATFORMS if p != platform]
                for users in (self.users(connected=others),
                              self.users(connected=others, extra={platform: {'handle': 'h', 'reauth_required': True}}),
                              self.users(connected=others, extra={platform: {'handle': 'h'}}),
                              self.users(connected=others, extra={platform: {}})):
                    result = rest.upload(self.new_manifest(repo, user, routine, platform), self.dir.name,
                                         send=self.sender(users), state_store=store)
                    self.assertEqual(result['state'], 'SKIPPED')
                    self.assertEqual(result['skip_reason'], 'not connected')
                self.assertEqual(store.entries, {})
                self.assertEqual(self.posts, [])
                self.assertEqual(list(Path(self.dir.name).glob('upload-post-*.json')), [])

    def test_skip_needs_no_valid_copy_but_a_connected_post_does(self):
        for repo, user, routine in self.routes():
            m = self.new_manifest(repo, user, routine, 'discord', title='The verdict: yes')
            result = rest.upload(m, self.dir.name, send=self.sender(self.users(connected=['threads'])), state_store=MemoryState())
            self.assertEqual(result['state'], 'SKIPPED')
            with self.assertRaises(ValueError):
                rest.upload(m, self.dir.name, dry_run=True, send=self.sender(), state_store=MemoryState())

    def test_connected_platform_posts_once_after_its_claim(self):
        for repo, user, routine in self.routes():
            with tempfile.TemporaryDirectory() as receipts:
                for platform in rest.NEW_PLATFORMS:
                    if platform in rest.DROPPED_PLATFORMS:
                        continue
                    store = MemoryState()
                    result = rest.upload(self.new_manifest(repo, user, routine, platform), receipts,
                                         send=self.sender(), state_store=store)
                    self.assertEqual(result['state'], 'SCHEDULED')
                    self.assertEqual(len(store.entries), 1)
                    path, fields, field = self.posts[-1]
                    self.assertEqual(fields['platform[]'], platform)
                    self.assertEqual(field, 'video' if routine == 'video' else 'photos[]')
                    with self.assertRaises(ValueError):
                        rest.upload(self.new_manifest(repo, user, routine, platform), receipts,
                                    send=self.sender(), state_store=store)

    def test_threads_is_dropped_even_when_connected(self):
        for repo, user, routine in self.routes():
            store = MemoryState()
            result = rest.upload(self.new_manifest(repo, user, routine, 'threads'), self.dir.name,
                                 send=self.sender(self.users(connected=list(rest.NEW_PLATFORMS))), state_store=store)
            self.assertEqual(result['state'], 'SKIPPED')
            self.assertEqual(result['skip_reason'], 'dropped by the owner')
            self.assertEqual(store.entries, {})
            self.assertEqual(self.posts, [])

    def test_telegram_and_discord_accounts_keyed_by_name(self):
        nested = self.users(connected=[], extra={'telegram': {'brand-bot': {'reauth_required': False}},
                                                 'discord': {'news': {'reauth_required': True}}})
        found = rest.connected_platforms('default', self.sender(nested))
        self.assertTrue(found['telegram'])
        self.assertFalse(found['discord'])
        self.assertFalse(found['threads'])

    def test_users_read_failure_blocks_only_that_call(self):
        for repo, user, routine in self.routes():
            m = self.new_manifest(repo, user, routine, 'bluesky')
            with self.assertRaises(ValueError):
                rest.upload(m, self.dir.name, send=self.sender(users_status=500), state_store=MemoryState())
            with self.assertRaises(ValueError):
                rest.upload(m, self.dir.name, send=self.sender(users={'success': True, 'profiles': []}),
                            state_store=MemoryState())
            self.assertEqual(self.posts, [])

    def test_pinterest_board_is_the_best_topic_board_or_pinterest_is_skipped(self):
        for repo, user, routine in self.routes():
            m = self.new_manifest(repo, user, routine, 'pinterest')
            del m['options']['pinterest_board_id']
            live = {'success': True, 'boards': [{'id': '555', 'name': 'Texas AI Docket'}, {'id': 556, 'name': 'Texas Power Grid and ERCOT'},
                                                {'id': '557', 'name': 'Texas Data Centers'}, {'id': '9', 'name': 'Recipes'}]}
            # The ERCOT pin names ercot, grid and power grid (3) against data center and abilene (2).
            result = rest.upload(m, self.dir.name, dry_run=True, send=self.sender(boards=live), state_store=MemoryState())
            self.assertEqual(result['fields']['pinterest_board_id'], '556')
            data = dict(m, title='Abilene data center zoning rules and the 1,200 megawatt Texas campus',
                        options=dict(m['options'], pinterest_description=(
                            'Abilene data center zoning rules for the Stargate AI campus in West Texas, what the '
                            'city council set for noise, water and setbacks, and the megawatts the site needs.')))
            result = rest.upload(data, self.dir.name, dry_run=True, send=self.sender(boards=live), state_store=MemoryState())
            self.assertEqual(result['fields']['pinterest_board_id'], '557')
            # A topic board gone from the account falls back to the brand board.
            result = rest.upload(m, self.dir.name, dry_run=True, send=self.sender(), state_store=MemoryState())
            self.assertEqual(result['fields']['pinterest_board_id'], '555')
            # No topic keyword at all: the brand board.
            plain = dict(m, title='Houston AI rules for Texas state agencies explained',
                         options=dict(m['options'], pinterest_description=(
                             'What Houston and Texas state agencies must do before they use AI, from the state code '
                             'of ethics to agency reports, explained in plain English for Texans and Houston readers.')))
            result = rest.upload(plain, self.dir.name, dry_run=True, send=self.sender(boards=live), state_store=MemoryState())
            self.assertEqual(result['fields']['pinterest_board_id'], '555')
            for boards, reason in (({'success': True, 'boards': [{'id': '77', 'name': 'Recipes'}]}, 'no board'),
                                   ({'success': True, 'boards': []}, 'no board'),
                                   ({'success': True, 'boards': [{'id': '1', 'name': 'Texas AI news'},
                                                                 {'id': '2', 'name': 'Texas AI policy'}]}, 'more than one'),
                                   # The brand board on the account must be the one in the config file.
                                   ({'success': True, 'boards': [{'id': '1234', 'name': 'Texas AI Docket'}]}, 'no board')):
                result = rest.upload(m, self.dir.name, send=self.sender(boards=boards), state_store=MemoryState())
                self.assertEqual(result['state'], 'SKIPPED')
                self.assertTrue(result['skip_reason'].startswith(reason), result['skip_reason'])
            wrong = self.new_manifest(repo, user, routine, 'pinterest', pinterest_board_id='9')
            with self.assertRaises(ValueError):
                rest.upload(wrong, self.dir.name, dry_run=True, send=self.sender(boards=live), state_store=MemoryState())
            self.assertEqual(self.posts, [])

    def test_deck_reel_may_go_to_new_platforms(self):
        for repo, user, routine in self.routes():
            if routine != 'carousel' or 'a deck Reel goes only' not in Path(rest.__file__).read_text():
                continue  # only the Docket's helper ships the deck as a Reel
            for platform in rest.NEW_PLATFORMS:
                _, fields, _, _ = rest.build(self.new_manifest(repo, user, routine, platform, media=self.film))
                self.assertEqual(fields['platform[]'], platform)

    def test_receipts_keep_new_platform_permalinks_but_never_a_webhook(self):
        for url in ('https://www.threads.com/@texasaidocket/post/DAbc123',
                    'https://bsky.app/profile/texasaidocket.bsky.social/post/3lbq2xyzabc2k',
                    'https://www.pinterest.com/pin/1234567890/',
                    'https://t.me/texasaidocket/42',
                    'https://discord.com/channels/1/2/3'):
            info = {'state': 'ACCEPTED', 'response': {'results': {'any': {'post_url': url}}}}
            self.assertEqual(rest.compact_receipt(info).get('post_url'), url)
        info = {'state': 'ACCEPTED', 'response': {'post_url': 'https://discord.com/api/webhooks/1/secret'}}
        self.assertNotIn('post_url', rest.compact_receipt(info))


class ScheduleTests(unittest.TestCase):
    """Owner, December 2nd, 2026: every Texas post lands in its platform's hot slot, daily."""

    def setUp(self):
        from datetime import datetime, timezone
        import post_windows
        self.w, self.dt, self.utc = post_windows, datetime, timezone.utc

    def at(self, *parts):
        return self.dt(*parts, tzinfo=self.utc)

    def test_every_platform_has_four_daily_central_slots(self):
        for platform in ('facebook', 'linkedin', 'instagram', 'tiktok', 'youtube', 'x', *rest.NEW_PLATFORMS):
            entry = self.w.table(platform)
            self.assertIn(entry['confidence'], {'high', 'moderate', 'low'})
            for key in ('daily', 'weekend'):
                hours = entry.get(key, entry['daily'])
                self.assertEqual(len(hours), 4)
                self.assertEqual(len(set(hours)), 4)
                # Listed best first. Bluesky and Pinterest rank a later hour above an earlier one.
                if platform not in {'bluesky', 'pinterest'}:
                    self.assertEqual(hours, sorted(hours))
        for platform in ('facebook', 'instagram'):
            self.assertEqual(len(self.w.table(platform, 'story')['daily']), 4)

    def test_slots_are_tried_best_first_within_a_day(self):
        # 11 PM Central on Wednesday December 2nd: Bluesky's evening slot leads Thursday, then 9 AM.
        now = self.w.datetime(2026, 12, 3, 5, 0, tzinfo=self.w.timezone.utc)
        first = self.w.plan('bluesky', 'feed', now)
        self.assertEqual(self.w.describe(first), 'Thu Dec 3, 7:30 PM Central')
        second = self.w.plan('bluesky', 'feed', now, pending=[first])
        self.assertEqual(self.w.describe(second), 'Thu Dec 3, 9:00 AM Central')
        self.assertEqual(self.w.describe(self.w.plan('pinterest', 'feed', now)), 'Thu Dec 3, 11:00 AM Central')
        self.assertEqual(self.w.describe(self.w.plan('telegram', 'feed', now)), 'Thu Dec 3, 6:00 AM Central')

    def test_next_slot_is_central_time_including_weekends(self):
        # 3:30 AM Central on a winter Wednesday: Instagram's first slot is 6:15 AM CST.
        slot = self.w.plan('instagram', 'feed', self.at(2026, 12, 2, 9, 30))
        self.assertEqual(self.w.iso(slot), '2026-12-02T12:15:00Z')
        # Saturday afternoon, Threads holds for Sunday morning, not Monday.
        slot = self.w.plan('threads', 'feed', self.at(2026, 12, 5, 20, 0))
        self.assertEqual(self.w.iso(slot), '2026-12-06T14:30:00Z')
        # Summer time shifts the UTC hour, not the Central hour.
        slot = self.w.plan('threads', 'feed', self.at(2026, 7, 6, 3, 0))
        self.assertEqual(self.w.iso(slot), '2026-07-06T13:00:00Z')

    def test_taken_and_too_soon_slots_are_skipped(self):
        now = self.at(2026, 12, 2, 12, 0)  # 6:00 AM Central, 6:15 is inside the lead time
        first = self.w.plan('instagram', 'feed', now)
        self.assertEqual(self.w.iso(first), '2026-12-02T13:30:00Z')
        second = self.w.plan('instagram', 'feed', now, [first])
        self.assertEqual(self.w.iso(second), '2026-12-02T16:15:00Z')
        pending = self.w.pending_times({'scheduled_posts': [
            {'profile_username': 'default', 'platforms': ['instagram'], 'scheduled_date': '2026-12-02T13:30:00Z'},
            {'profile_username': 'default', 'platforms': ['x'], 'scheduled_date': '2026-12-02T16:15:00Z'},
            {'profile_username': 'other', 'platforms': ['instagram'], 'scheduled_date': '2026-12-02T16:15:00Z'}]},
            'instagram')
        self.assertEqual([self.w.iso(p) for p in pending], ['2026-12-02T13:30:00Z'])

    def test_upload_sends_scheduled_date_and_records_scheduled_state(self):
        sent = []
        def send(path, fields=None, media=(), media_field=None):
            sent.append(dict(fields))
            return 202, {'success': True, 'job_id': 'job1', 'scheduled_date': fields['scheduled_date']}
        pending = lambda path: (200, {'scheduled_posts': [
            {'profile_username': 'default', 'platforms': ['facebook'], 'scheduled_date': '2026-12-02T13:15:00Z'}]})
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(manifest(), d, send=send, state_store=MemoryState(),
                                 now=self.at(2026, 12, 2, 9, 30), pending_reader=pending)
        self.assertEqual(result['state'], 'SCHEDULED')
        self.assertEqual(result['job_id'], 'job1')
        self.assertEqual(sent[0]['scheduled_date'], '2026-12-02T14:30:00Z')  # 7:15 taken, so 8:30 AM
        self.assertNotIn('async_upload', sent[0])
        self.assertEqual(rest.compact_receipt(result)['scheduled_for'], '2026-12-02T14:30:00Z')

    def test_unreadable_pending_list_still_schedules(self):
        def broken(path):
            raise RuntimeError('down')
        sent = []
        def send(path, fields=None, media=(), media_field=None):
            sent.append(dict(fields))
            return 202, {'job_id': 'job2'}
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(manifest('tiktok'), d, send=send, state_store=MemoryState(),
                                 now=self.at(2026, 12, 2, 9, 30), pending_reader=broken)
        self.assertEqual(result['state'], 'SCHEDULED')
        self.assertEqual(sent[0]['scheduled_date'], '2026-12-02T14:15:00Z')

    def test_dry_run_previews_slot_without_network(self):
        with tempfile.TemporaryDirectory() as d:
            m = manifest('linkedin')
            result = rest.upload(m, d, True, send=lambda *a: self.fail('network'),
                                 now=self.at(2026, 12, 2, 9, 30),
                                 pending_reader=lambda *a: self.fail('network'))
        self.assertEqual(result['fields']['scheduled_date'], '2026-12-02T13:30:00Z')  # 7:30 AM Central

    def test_story_segments_follow_the_first_segment_in_order(self):
        sent = []
        def send(path, fields=None, media=(), media_field=None):
            sent.append(fields['scheduled_date'])
            return 202, {'job_id': 'j' + str(len(sent))}
        store = MemoryState()
        with tempfile.TemporaryDirectory() as d:
            for index in range(3):
                m = manifest('instagram', 'video', 'story')
                m['segment_index'] = index
                rest.upload(m, d, send=send, state_store=store, now=self.at(2026, 12, 2, 9, 30),
                            pending_reader=lambda path: (200, {'scheduled_posts': []}))
        self.assertEqual(sent, ['2026-12-02T13:00:00Z', '2026-12-02T13:01:00Z', '2026-12-02T13:02:00Z'])

    def test_schedule_read_is_bound_to_the_texas_profile(self):
        with self.assertRaises(ValueError):
            rest.read('schedule', {'profile_username': 'someone_else'}, send=lambda *a: self.fail('network'))


class XSeriesTests(unittest.TestCase):
    """X series extras (owner, December 2nd, 2026). Offline; no provider calls."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        card = Path(self.dir.name) / 'card.jpg'
        card.write_bytes(b'card')
        self.card = [{'path': str(card), 'sha256': rest.file_hash(card)}]
        self.w = rest.post_windows

    @staticmethod
    def at(*parts):
        return rest.datetime(*parts, tzinfo=rest.timezone.utc)

    def extra(self, segment=1, kind='text', title='Texas schools now get a say before a chip plant cuts its tax bill.', repo=None):
        repo = repo or 'Talonsturgill/TexasAIDocket'
        return {'repository': repo, 'edition_id': '2026-12-03', 'user': 'default', 'platform': 'x',
                'placement': 'feed', 'segment_index': segment, 'media_type': kind,
                'media': [] if kind == 'text' else self.card, 'title': title, 'options': {}}

    def test_text_and_single_image_extras_build_for_both_routines(self):
        for repo in ('Talonsturgill/TexasAIDispatch', 'Talonsturgill/TexasAIDocket'):
            path, fields, media, identity = rest.build(self.extra(repo=repo))
            self.assertEqual(path, '/upload_text')
            self.assertEqual(media, [])
            self.assertEqual(identity['segment_index'], 1)
            path, _, media, _ = rest.build(self.extra(2, 'photos', repo=repo))
            self.assertEqual(path, '/upload_photos')
            self.assertEqual(len(media), 1)

    def test_extras_are_bounded(self):
        with self.assertRaises(ValueError):
            rest.build(self.extra(rest.post_windows.X_SERIES_MAX + 1))
        with self.assertRaises(ValueError):  # text only as an X extra
            rest.build(dict(self.extra(), segment_index=0))
        with self.assertRaises(ValueError):  # never the film again
            rest.build(dict(self.extra(kind='video'), media=self.card))
        with self.assertRaises(ValueError):  # one image only
            rest.build(dict(self.extra(kind='photos'), media=self.card * 2))
        with self.assertRaises(ValueError):  # a text post carries no media
            rest.build(dict(self.extra(), media=self.card))
        with self.assertRaises(ValueError):  # other platforms keep segment 0 on the feed
            rest.build(dict(self.extra(kind='photos'), platform='threads'))
        with self.assertRaises(ValueError):  # the owner's copy rules hold on extras
            rest.build(self.extra(title='The plan is simple: cut the tax.'))

    def test_budget_keeps_every_rolling_day_at_eight(self):
        base = self.at(2026, 12, 3, 14, 0)
        seven = [base + rest.post_windows.timedelta(hours=h) for h in range(7)]
        self.assertTrue(self.w.x_window_ok(seven, base + rest.post_windows.timedelta(hours=8)))
        eight = seven + [base + rest.post_windows.timedelta(hours=7, minutes=30)]
        self.assertFalse(self.w.x_window_ok(eight, base + rest.post_windows.timedelta(hours=8)))
        # A post 25 hours later sees a fresh window.
        self.assertTrue(self.w.x_window_ok(eight, base + rest.post_windows.timedelta(hours=25)))
        # Adding one earlier must not push a later window over the limit either.
        later = [base + rest.post_windows.timedelta(hours=10 + h) for h in range(8)]
        self.assertFalse(self.w.x_window_ok(later, base + rest.post_windows.timedelta(hours=9)))

    def test_extra_slots_are_central_daytime_and_spaced(self):
        now = self.at(2026, 12, 3, 5, 0)  # 11 PM Central, when the daily runs finish
        slot, _ = self.w.plan_x_extra(now)
        self.assertEqual(self.w.iso(slot), '2026-12-03T14:00:00Z')  # 8 AM Central
        main = [self.at(2026, 12, 3, 15, 0), self.at(2026, 12, 3, 16, 15)]  # 9 and 10:15 AM
        first, _ = self.w.plan_x_extra(now, main)
        self.assertEqual(self.w.iso(first), '2026-12-03T14:00:00Z')
        second, _ = self.w.plan_x_extra(now, main + [first])
        self.assertEqual(self.w.iso(second), '2026-12-03T17:30:00Z')  # 11:30 AM
        crowded = main + [self.at(2026, 12, 3, 14, 10)]
        slot, _ = self.w.plan_x_extra(now, crowded)
        self.assertEqual(self.w.iso(slot), '2026-12-03T17:30:00Z')  # 8 AM is under an hour from 8:10

    def test_no_extra_when_the_budget_is_full(self):
        now = self.at(2026, 12, 3, 5, 0)
        full = [self.at(2026, 12, 3, 12, 0) + rest.post_windows.timedelta(minutes=90 * n) for n in range(8)]
        full += [self.at(2026, 12, 4, 12, 0) + rest.post_windows.timedelta(minutes=90 * n) for n in range(8)]
        slot, reason = self.w.plan_x_extra(now, full)
        self.assertIsNone(slot)
        self.assertIn('budget', reason)

    def history(self, *moments, platform='x', profile='default'):
        return {'history': [{'platform': platform, 'profile_username': profile,
                             'upload_timestamp': self.w.iso(m)} for m in moments]}

    def test_upload_counts_history_and_schedule_then_schedules(self):
        now = self.at(2026, 12, 3, 5, 0)
        def reader(path):
            if path.startswith('/uploadposts/schedule'):
                return 200, {'scheduled_posts': [
                    {'profile_username': 'default', 'platforms': ['x'], 'scheduled_date': '2026-12-03T15:00:00Z'}]}
            return 200, self.history(self.at(2026, 12, 2, 14, 0), self.at(2026, 12, 2, 20, 0),
                                     self.at(2026, 12, 1, 9, 0))
        sent = []
        def send(path, fields=None, media=(), media_field=None):
            sent.append((path, dict(fields)))
            return 202, {'job_id': 'x1'}
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(self.extra(), d, send=send, state_store=MemoryState(), now=now,
                                 pending_reader=reader)
        self.assertEqual(result['state'], 'SCHEDULED')
        self.assertEqual(sent[0][0], '/upload_text')
        self.assertEqual(sent[0][1]['scheduled_date'], '2026-12-03T14:00:00Z')
        self.assertNotIn('async_upload', sent[0][1])

    def test_full_or_unreadable_budget_skips_without_sending(self):
        now = self.at(2026, 12, 3, 5, 0)
        busy = [self.at(2026, 12, 2, 18, 0) + rest.post_windows.timedelta(minutes=30 * n) for n in range(8)]
        ahead = [{'profile_username': 'default', 'platforms': ['x'], 'scheduled_date': self.w.iso(
            self.at(2026, 12, day, 12, 0) + rest.post_windows.timedelta(minutes=90 * n))} for day in (3, 4) for n in range(8)]
        cases = [lambda path: (200, {'scheduled_posts': ahead}) if 'schedule' in path else (200, self.history(*busy)),
                 lambda path: (500, {})]
        for reader in cases:
            with tempfile.TemporaryDirectory() as d:
                result = rest.upload(self.extra(), d, send=lambda *a: self.fail('sent'),
                                     state_store=MemoryState(), now=now, pending_reader=reader)
                self.assertEqual(result['state'], 'SKIPPED')
                self.assertEqual(list(Path(d).iterdir()), [])

    def test_series_posts_must_not_repeat_each_other(self):
        now = self.at(2026, 12, 3, 5, 0)
        reader = lambda path: (200, {'scheduled_posts': []}) if 'schedule' in path else (200, {'history': []})
        send = lambda *a, **k: (202, {'job_id': 'j'})
        with tempfile.TemporaryDirectory() as d:
            store = MemoryState()
            first = rest.upload(self.extra(1, title='Texas schools now get a say before a chip plant cuts its tax bill.'),
                                d, send=send, state_store=store, now=now, pending_reader=reader)
            self.assertEqual(first['state'], 'SCHEDULED')
            with self.assertRaises(ValueError):
                rest.upload(self.extra(2, 'photos', title='Texas schools now get a say before a chip plant cuts its tax bill.\nBig.'),
                            d, send=send, state_store=store, now=now, pending_reader=reader)
            ok = rest.upload(self.extra(2, 'photos', title='$354 million in school taxes is on the table in Brazos County.'),
                             d, send=send, state_store=store, now=now, pending_reader=reader)
            self.assertEqual(ok['state'], 'SCHEDULED')

    def weekly(self, platform='x'):
        return {'repository': 'Talonsturgill/TexasAIDocket', 'edition_id': 'weekly-2026-12-04',
                'user': 'default', 'platform': platform, 'placement': 'feed', 'segment_index': 0,
                'media_type': 'photos', 'media': self.card,
                'title': 'Five Texas AI decisions moved this week, from Denton to the Comptroller.',
                'options': {}}

    def test_weekly_roundup_x_post_is_budgeted_like_an_extra(self):
        now = self.at(2026, 12, 4, 5, 0)
        busy = [self.at(2026, 12, 3, 18, 0) + rest.post_windows.timedelta(minutes=30 * n) for n in range(8)]
        ahead = [{'profile_username': 'default', 'platforms': ['x'], 'scheduled_date': self.w.iso(
            self.at(2026, 12, day, 12, 0) + rest.post_windows.timedelta(minutes=90 * n))} for day in (4, 5) for n in range(8)]
        full = lambda path: (200, {'scheduled_posts': ahead}) if 'schedule' in path else (200, self.history(*busy))
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(self.weekly(), d, send=lambda *a: self.fail('sent'),
                                 state_store=MemoryState(), now=now, pending_reader=full)
            self.assertEqual(result['state'], 'SKIPPED')
            self.assertEqual(list(Path(d).iterdir()), [])
        empty = lambda path: (200, {'scheduled_posts': []}) if 'schedule' in path else (200, {'history': []})
        sent = []
        def send(path, fields=None, media=(), media_field=None):
            sent.append((path, dict(fields)))
            return 202, {'job_id': 'w1'}
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(self.weekly(), d, send=send, state_store=MemoryState(), now=now,
                                 pending_reader=empty)
        self.assertEqual(result['state'], 'SCHEDULED')
        self.assertEqual(sent[0][0], '/upload_photos')
        self.assertEqual(sent[0][1]['scheduled_date'], '2026-12-04T14:00:00Z')  # 8 a.m. Central, an extra slot

    def test_daily_main_x_post_is_not_budget_gated(self):
        self.assertFalse(self.w.is_weekly('2026-12-04'))
        self.assertTrue(self.w.is_weekly('weekly-2026-12-04'))

    def test_dry_run_previews_an_extra_without_network(self):
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(self.extra(), d, True, send=lambda *a: self.fail('network'),
                                 now=self.at(2026, 12, 3, 5, 0), pending_reader=lambda *a: self.fail('network'))
        self.assertEqual(result['state'], 'DRY_RUN')
        self.assertEqual(result['fields']['scheduled_date'], '2026-12-03T14:00:00Z')


class VelocityApprovalTests(unittest.TestCase):
    """Hero-post depth (owner, December 7th, 2026): velocity media goes out only when approved."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.hero = Path(self.dir.name) / 'hero.png'
        self.hero.write_bytes(b'hero art')

    def write(self, files, edition='velocity-2026-12-08-1'):
        (Path(self.dir.name) / 'approved.json').write_text(json.dumps({'edition_id': edition, 'files': files}))

    def test_media_is_approved_only_by_its_own_record(self):
        digest = rest.file_hash(self.hero)
        self.assertFalse(rest.velocity_media_approved(self.hero, 'velocity-2026-12-08-1', digest))
        self.write({'hero.png': digest})
        self.assertTrue(rest.velocity_media_approved(self.hero, 'velocity-2026-12-08-1', digest))
        self.assertFalse(rest.velocity_media_approved(self.hero, 'velocity-2026-12-08-2', digest))
        self.write({'hero.png': '0' * 64})
        self.assertFalse(rest.velocity_media_approved(self.hero, 'velocity-2026-12-08-1', digest))

    def test_unapproved_velocity_art_is_refused_before_any_send(self):
        m = {'repository': 'Talonsturgill/TexasAIDocket', 'edition_id': 'velocity-2026-12-08-1',
             'user': 'default', 'platform': 'x', 'placement': 'feed', 'segment_index': 0,
             'media_type': 'photos', 'media': [{'path': str(self.hero), 'sha256': rest.file_hash(self.hero)}],
             'title': 'Austin just put an AI model on its permit desk.'}
        with self.assertRaisesRegex(ValueError, 'approved.json'):
            rest.build(m)

    def test_a_one_line_velocity_linkedin_caption_is_refused(self):
        with patch.object(rest, 'velocity_media_approved', return_value=True):
            m = {'repository': 'Talonsturgill/TexasAIDocket', 'edition_id': 'velocity-2026-12-08-1',
                 'user': 'default', 'platform': 'linkedin', 'placement': 'feed', 'segment_index': 0,
                 'media_type': 'video', 'media': [{'path': str(MEDIA), 'sha256': SHA}],
                 'title': ('Austin just put an AI model on its permit desk, and the city says it reads every site '
                           'plan first so reviewers start with a list of what is missing. That is the whole '
                           'post, one paragraph of headline with no reporting behind it at all, which is what '
                           'the owner called slop on December 7th, 2026.')}
            with self.assertRaisesRegex(ValueError, 'hero-post reporting depth'):
                rest.build(m)


class VelocityTests(unittest.TestCase):
    """Velocity lane (owner, December 6th, 2026): three fresh-story posts a day. Offline."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        art = Path(self.dir.name) / 'hero.jpg'
        art.write_bytes(b'hero')
        self.art = [{'path': str(art), 'sha256': rest.file_hash(art)}]
        self.video = [{'path': str(MEDIA), 'sha256': SHA}]
        self.w = rest.post_windows
        day = patch.object(rest, 'central_today', return_value=date(2026, 12, 8))  # a Tuesday
        day.start()
        self.addCleanup(day.stop)
        approved = patch.object(rest, 'velocity_media_approved', return_value=True)  # VelocityApprovalTests holds it
        approved.start()
        self.addCleanup(approved.stop)

    @staticmethod
    def at(*parts):
        return rest.datetime(*parts, tzinfo=rest.timezone.utc)

    DEEP = ('Austin just put an AI model on its permit desk. The city says the tool reads each site plan '
            'before a reviewer opens it and flags the missing pages that send most applications back. '
            'Builders in the city waited a median of 41 days for a first review this fall, by the '
            'city\'s own dashboard.\n\n'
            'The model does not approve anything. It sorts plans into complete and incomplete piles and '
            'writes a short list of what is missing, and a reviewer reads that list before the plan '
            'moves on. The city plans to publish how often reviewers overrule it.\n\n'
            'For a small builder a returned plan costs weeks and a resubmission fee. If the flags are '
            'right most of the time the first review gets shorter for everyone in the line. If they '
            'are wrong the line gets longer and nobody can see why, which is the harder problem for a '
            'city that sells the tool as a time saver to the people paying the fees.\n\n'
            'Which number would you want the city to publish first? #Texas #AI #Permits')

    def post(self, platform='linkedin', n=1, kind=None, repo='TexasAIDocket', day='2026-12-07'):
        kind = kind or ('video' if platform in {'linkedin', 'facebook', 'instagram', 'tiktok', 'youtube'} else 'photos')
        options = {}
        if platform == 'facebook':
            options['facebook_page_id'] = '113073681274871'
        if platform == 'youtube':
            options['youtube_description'] = 'Austin just put an AI model on its permit desk.'
        return {'repository': 'Talonsturgill/' + repo, 'edition_id': 'velocity-' + day + '-' + str(n),
                'user': 'default', 'platform': platform, 'placement': 'feed', 'segment_index': 0,
                'media_type': kind, 'media': self.video if kind == 'video' else self.art,
                'title': self.DEEP if platform in rest.VELOCITY_DEPTH else 'Austin just put an AI model on its permit desk.',
                'options': options}

    def test_ids_parse_and_refuse_bad_shapes(self):
        self.assertEqual(self.w.velocity_parts('velocity-2026-12-07-3'), (date(2026, 12, 7), 3))
        for bad in ('velocity-2026-12-07', 'velocity-2026-12-07-4', 'velocity-2026-13-07-1', '2026-12-07', None):
            self.assertIsNone(self.w.velocity_parts(bad))
        with self.assertRaises(ValueError):
            rest.build(dict(self.post(), edition_id='velocity-2026-12-07-9'))

    def test_video_goes_to_the_five_video_platforms_from_the_docket(self):
        for platform in ('linkedin', 'facebook', 'instagram', 'tiktok', 'youtube'):
            path, fields, _, identity = rest.build(self.post(platform))
            self.assertEqual(path, '/upload')
            self.assertEqual(identity['edition_id'], 'velocity-2026-12-07-1')
        _, fields, _, _ = rest.build(self.post('facebook'))
        self.assertEqual(fields['facebook_media_type'], 'REELS')
        _, fields, _, _ = rest.build(self.post('instagram'))
        self.assertEqual(fields['media_type'], 'REELS')

    def test_art_goes_to_x_bluesky_telegram_and_a_silent_pin(self):
        for platform in ('x', 'bluesky', 'telegram'):
            path, _, media, _ = rest.build(self.post(platform))
            self.assertEqual((path, len(media)), ('/upload_photos', 1))
        # The velocity pin is the 2:3 pin built over the post's own art, linking its story page.
        pin = self.post('pinterest')
        pin['media'] = [{'path': PIN['path'], 'sha256': PIN['sha256']}]
        pin['title'] = PIN_TITLE
        pin['site_page'] = 'https://texasaidocket.com/item/tx-2026-0412/'
        pin['options'] = {'pinterest_board_id': '556', 'pinterest_description': PIN_DESCRIPTION}
        path, fields, _, _ = rest.build(pin)
        self.assertEqual(fields['pinterest_link'], 'https://texasaidocket.com/item/tx-2026-0412/')
        # The hero art itself (a 4:5 image, not the builder's pin) never goes to Pinterest.
        pin['media'] = self.art
        with self.assertRaises(ValueError):
            rest.build(pin)

    def test_wrong_media_wrong_brand_and_stories_refused(self):
        with self.assertRaises(ValueError): rest.build(self.post('linkedin', kind='photos'))
        with self.assertRaises(ValueError): rest.build(self.post('x', kind='video'))
        with self.assertRaises(ValueError): rest.build(self.post('linkedin', repo='TexasAIDispatch'))
        story = self.post('instagram'); story['placement'] = 'story'
        with self.assertRaises(ValueError): rest.build(story)

    def fallback(self, **over):
        record = {'edition_id': 'velocity-2026-12-07-1', 'lane': 'velocity', 'passed': False, 'rounds': 3,
                  'reason': "the lane's last posting slot came with the video still under the bar",
                  'platforms': {p: 'photos' for p in ('instagram', 'facebook', 'tiktok', 'linkedin')},
                  'waits_for_the_video': ['youtube'], 'photos': {'hero.jpg': self.art[0]['sha256']}}
        record.update(over)
        (Path(self.dir.name) / 'fallback.json').write_text(json.dumps(record))

    def test_a_refused_video_falls_back_to_its_pictures_only_with_the_record(self):
        # We don't skip days (owner, December 7th): a video still under the sound and motion bar after
        # its fix rounds goes out as the story's reviewed pictures, never with no record of the work.
        def pictures(platform):
            m = self.post(platform, kind='photos')
            if platform == 'tiktok':
                m['options'] = {'description': 'Austin just put an AI model on its permit desk.'}
            return m
        for platform in ('instagram', 'facebook', 'tiktok', 'linkedin'):
            with self.assertRaisesRegex(ValueError, 'fallback.json'):
                rest.build(pictures(platform))
        self.fallback()
        for platform in ('instagram', 'facebook', 'tiktok', 'linkedin'):
            path, _, _, _ = rest.build(pictures(platform))
            self.assertIn(path, {'/upload_photos'})
        # YouTube takes no photo post; it waits for the remade video.
        with self.assertRaises(ValueError):
            rest.build(self.post('youtube', kind='photos'))

    def test_a_fallback_record_that_does_not_hold_is_refused(self):
        for bad in ({'rounds': 1}, {'passed': True}, {'edition_id': 'velocity-2026-12-07-2'}, {'reason': ''},
                    {'photos': {'hero.jpg': '0' * 64}}, {'platforms': {'instagram': 'photos'}}):
            self.fallback(**bad)
            with self.assertRaises(ValueError, msg=str(bad)):
                rest.build(self.post('linkedin' if 'platforms' in bad else 'instagram', kind='photos'))

    def test_the_still_rung_posts_reviewed_pictures_when_the_video_cannot_be_made(self):
        # No exit from the loop (owner, December 9th): a voice or render failure, or a video the room
        # refused twice, still goes out tonight as the story's reviewed pictures, YouTube waiting.
        still = {'rounds': None, 'rung': 'still', 'cause': 'voice',
                 'reason': 'the voice could not be made: Gemini returned 402 three times'}
        self.fallback(**still)
        m = self.post('instagram', kind='photos')
        path, _, _, _ = rest.build(m)
        self.assertEqual(path, '/upload_photos')
        for bad in ({'cause': 'weak'}, {'rung': 'skip'}, {'reason': ''}):
            self.fallback(**{**still, **bad})
            with self.assertRaises(ValueError, msg=str(bad)):
                rest.build(self.post('instagram', kind='photos'))
        self.fallback(**still)
        with self.assertRaises(ValueError):
            rest.build(self.post('youtube', kind='photos'))

    def test_no_bills_ask_on_velocity_posts(self):
        m = self.post('instagram')
        m['options'] = {'description': self.DEEP}
        _, fields, _, _ = rest.build(m)
        self.assertNotIn('BILLS', fields['description'])

    def test_three_posts_take_three_parts_of_the_day(self):
        now = self.at(2026, 12, 7, 5, 30)  # the nightly run, 11:30 PM Central Dec 6
        got = [self.w.describe(self.w.plan_velocity('instagram', 'velocity-2026-12-07-%d' % n, now)) for n in (1, 2, 3)]
        self.assertEqual(got, ['Mon Dec 7, 9:00 AM Central', 'Mon Dec 7, 12:30 PM Central', 'Mon Dec 7, 6:45 PM Central'])
        taken = [self.w.plan_velocity('instagram', 'velocity-2026-12-07-1', now)]
        moved = self.w.plan_velocity('instagram', 'velocity-2026-12-07-1', now, taken)
        self.assertEqual(self.w.describe(moved), 'Mon Dec 7, 12:30 PM Central')
        for platform in self.w.VELOCITY_WINDOWS:
            for n in (1, 2, 3):
                self.assertIsNotNone(self.w.plan_velocity(platform, 'velocity-2026-12-07-%d' % n, now))

    def test_x_uses_the_real_cap_and_waits_instead_of_dropping(self):
        now = self.at(2026, 12, 7, 5, 30)
        slot, _ = self.w.plan_velocity_x('velocity-2026-12-07-1', now)
        self.assertEqual(self.w.describe(slot), 'Mon Dec 7, 9:30 AM Central')
        nine = [self.at(2026, 12, 6, 16, 0) + rest.post_windows.timedelta(minutes=40 * k) for k in range(9)]
        slot, _ = self.w.plan_velocity_x('velocity-2026-12-07-1', now, nine)
        self.assertIsNotNone(slot)  # nine in the window leaves the tenth
        ten = nine + [self.at(2026, 12, 7, 3, 0)]
        slot, note = self.w.plan_velocity_x('velocity-2026-12-07-1', now, ten)
        self.assertIsNotNone(slot)
        self.assertTrue(self.w.x_window_ok(ten, slot, self.w.X_ROLLING_CAP))
        # 10:15 AM, the first quarter hour once the oldest has aged out with the edge margin, not dropped
        self.assertEqual(slot, self.at(2026, 12, 7, 16, 15))
        self.assertIn('real cap of 10', note)

    def test_x_slot_never_sits_on_the_24_hour_edge(self):
        # December 7th, 2026: yesterday's 9:00 AM post went out at 9:00:32, and a post at 9:00:00
        # today would have been the 11th inside Upload-Post's rolling 24 hours.
        known = [self.at(2026, 12, 6, 15, 0) + rest.post_windows.timedelta(seconds=32)]
        known += [self.at(2026, 12, 6, 16, 15) + rest.post_windows.timedelta(minutes=50 * k) for k in range(8)]
        known.append(self.at(2026, 12, 7, 14, 0))
        self.assertFalse(self.w.x_window_ok(known, self.at(2026, 12, 7, 15, 0), self.w.X_ROLLING_CAP))
        self.assertFalse(self.w.x_window_ok(known, self.at(2026, 12, 7, 15, 5), self.w.X_ROLLING_CAP))
        self.assertTrue(self.w.x_window_ok(known, self.at(2026, 12, 7, 15, 15), self.w.X_ROLLING_CAP))
        # A pending post scheduled at exactly 9:00:00 yesterday counts too, though it reads as 24 hours old.
        pending = [self.at(2026, 12, 6, 15, 0)] + known[1:]
        self.assertFalse(self.w.x_window_ok(pending, self.at(2026, 12, 7, 15, 0), self.w.X_ROLLING_CAP))
        slot, _ = self.w.plan_velocity_x('velocity-2026-12-07-1', self.at(2026, 12, 7, 13, 0), pending)
        self.assertGreaterEqual(slot - pending[0], rest.post_windows.timedelta(hours=24, minutes=10))

    def test_upload_reads_the_live_x_count_and_schedules(self):
        now = self.at(2026, 12, 7, 5, 30)
        reader = lambda path: (200, {'scheduled_posts': []}) if 'schedule' in path else (200, {'history': []})
        sent = []
        def send(path, fields=None, media=(), media_field=None):
            sent.append((path, dict(fields)))
            return 202, {'job_id': 'v1'}
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(self.post('x', 2), d, send=send, state_store=MemoryState(), now=now,
                                 pending_reader=reader)
        self.assertEqual(result['state'], 'SCHEDULED')
        self.assertEqual(sent[0][1]['scheduled_date'], '2026-12-07T18:15:00Z')  # 12:15 PM Central
        with tempfile.TemporaryDirectory() as d:
            skipped = rest.upload(self.post('x', 3), d, send=lambda *a: self.fail('sent'),
                                  state_store=MemoryState(), now=now, pending_reader=lambda path: (500, {}))
            self.assertEqual(skipped['state'], 'SKIPPED')
            self.assertEqual(list(Path(d).iterdir()), [])

    def test_upload_schedules_other_platforms_in_velocity_slots(self):
        now = self.at(2026, 12, 7, 5, 30)
        pending = lambda path: (200, {'scheduled_posts': [
            {'profile_username': 'default', 'platforms': ['tiktok'], 'scheduled_date': '2026-12-07T16:00:00Z'}]})
        sent = []
        def send(path, fields=None, media=(), media_field=None):
            sent.append(dict(fields))
            return 202, {'job_id': 'v2'}
        with tempfile.TemporaryDirectory() as d:
            result = rest.upload(self.post('tiktok', 1), d, send=send, state_store=MemoryState(), now=now,
                                 pending_reader=pending)
        self.assertEqual(result['state'], 'SCHEDULED')
        self.assertEqual(sent[0]['scheduled_date'], '2026-12-07T21:45:00Z')  # 10 AM taken, so 3:45 PM


class CaptionGateTests(unittest.TestCase):
    """Owner, December 6th, 2026: every caption rule he gave is held in code at the moment of sending."""

    BODY = ('Bryan ISD trustees have three AI items on the agenda for a December 7th special meeting, '
            'and the district would name an AI risk officer who checks every tool before it reaches a '
            'classroom.\n\nThe policy asks each campus to list the AI tools it already uses and to stop any '
            'tool that cannot show where student data goes. Nothing is final until the vote, and the '
            'board can change any of it before trustees take the final vote on the full policy package.')

    def setUp(self):
        for real, live in ((REAL_FLOOR, caption_gate.FLOOR), (REAL_DROPPED, caption_gate.DROPPED)):
            restore = patch.dict(live, real)
            restore.start()
            self.addCleanup(restore.stop)

    def linkedin(self, body, title='Bryan ISD trustees vote on AI rules'):
        m = manifest('linkedin', 'video')
        m['title'] = title
        m['options'] = {'linkedin_description': body}
        return m

    def test_a_sources_line_moves_from_the_linkedin_post_to_the_first_comment(self):
        _, fields, _, _ = rest.build(self.linkedin(self.BODY + '\n\nSources are the Bryan ISD board agenda and Community Impact.'))
        self.assertNotIn('Sources are', fields['linkedin_description'])
        self.assertTrue(fields['first_comment'].startswith('Sources are the Bryan ISD board agenda'))

    def test_a_headline_alone_never_goes_to_linkedin_facebook_or_telegram(self):
        for platform in ('linkedin', 'facebook', 'telegram'):
            m = manifest(platform, 'photos', repo='TexasAIDocket')
            m['title'] = m['options']['description'] = 'Tesla zone grows to 690 square miles'
            with self.assertRaisesRegex(ValueError, 'headline rather than a post'):
                caption_gate.gate_fields(platform, 'photos', 'feed', {'title': m['title'], 'description': m['title']})

    def test_dashes_colons_and_semicolons_are_rewritten_before_sending(self):
        _, fields, _, _ = rest.build(self.linkedin(self.BODY.replace('meeting, and', 'meeting; and') + ' Why it counts: money.'))
        body = fields['linkedin_description']
        self.assertNotIn(';', body)
        self.assertIn('counts. Money.', body)

    def test_the_linkedin_opening_runs_past_250_characters(self):
        _, fields, _, _ = rest.build(self.linkedin('Three AI items.\n\n' + self.BODY))
        first = fields['linkedin_description'].split('\n\n')[0]
        self.assertGreaterEqual(len(first), 250)

    def test_texas_posts_nothing_to_threads(self):
        with self.assertRaisesRegex(ValueError, 'Threads'):
            caption_gate.gate_fields('threads', 'video', 'feed', {'title': self.BODY})

    def test_team_size_and_agent_setup_never_go_out(self):
        with self.assertRaisesRegex(ValueError, 'team size or the agent setup'):
            rest.build(self.linkedin(self.BODY + ' Our AI agents wrote this one.'))

    def test_the_gate_self_test_passes(self):
        self.assertEqual(caption_gate.self_test(), 0)


class PinterestSearchTests(unittest.TestCase):
    """Owner, December 6th, 2026: "why don't you make our Pinterest actually nice?" Tall 2:3 art per
    story with a readable title, search copy, topic boards, a link to the story's own page."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.prober = patch.object(rest, 'video_seconds', return_value=60.0)
        self.prober.start()
        self.addCleanup(self.prober.stop)

    def pin(self, **options):
        merged = {'pinterest_description': PIN_DESCRIPTION, 'pinterest_board_id': '556', 'pinterest_link': PIN_PAGE, **options}
        return {'repository': 'Talonsturgill/TexasAIDocket', 'edition_id': '2026-12-01', 'user': 'default',
                'platform': 'pinterest', 'placement': 'feed', 'segment_index': 0, 'media_type': 'photos',
                'media': [{'path': PIN['path'], 'sha256': PIN['sha256']}], 'title': PIN_TITLE, 'options': merged}

    def image(self, name, size, record=None):
        path = Path(self.dir.name) / name
        pinterest_pin.Image.new('RGB', size, (30, 20, 40)).save(path)
        if record is not None:
            Path(str(path) + '.pin.json').write_text(json.dumps(record))
        return [{'path': str(path), 'sha256': rest.file_hash(path)}]

    def test_the_link_is_the_story_page_never_home_videos_or_an_index(self):
        for page in ('https://texasaidocket.com/item/tx-2026-0412/', 'https://texasaidocket.com/bills/sb-481/', PIN_PAGE):
            self.assertEqual(rest.build(self.pin(pinterest_link=page))[1]['pinterest_link'], page)
        for page in ('https://texasaidocket.com/', 'https://texasaidocket.com/videos/', 'https://texasaidocket.com/videos/clip/',
                     'https://texasaidocket.com/record/', 'https://texasaidocket.com/item/tx-2026-9999/'):
            with self.assertRaises(ValueError, msg=page):
                rest.build(self.pin(pinterest_link=page))
        # With no link and no story page of its own, the home page default is refused too.
        m = self.pin()
        del m['options']['pinterest_link']
        with self.assertRaises(ValueError):
            rest.build(m)
        m['site_page'] = 'https://texasaidocket.com/item/tx-2026-0412/'
        self.assertEqual(rest.build(m)[1]['pinterest_link'], m['site_page'])

    def test_search_copy_check(self):
        self.assertEqual(rest.pinterest_copy_problems(PIN_TITLE, PIN_DESCRIPTION), [])
        bad_titles = {'ERCOT AI forecast': 'characters',
                      'How a new AI model forecasts electric demand for the grid': 'Texas place',
                      'Why Austin and Houston readers keep reading this every week': 'topic',
                      'A long careful look at how the people of Lubbock see ERCOT': 'first 40',
                      'Is ERCOT using AI to forecast Texas power demand now?': 'question',
                      'HOW ERCOT USES AI TO FORECAST TEXAS POWER DEMAND': 'capitals',
                      'Breaking news on ERCOT and AI forecasts for Texas power': 'hype',
                      'How ERCOT uses AI to forecast Texas power demand \U0001F50C': 'emoji',
                      'How ERCOT uses AI | Texas power demand forecasting': 'pipe'}
        for title, why in bad_titles.items():
            problems = ' '.join(rest.pinterest_copy_problems(title, PIN_DESCRIPTION))
            self.assertIn(why, problems, title)
        self.assertIn('characters', ' '.join(rest.pinterest_copy_problems(PIN_TITLE, 'Texas ERCOT grid AI.')))
        no_texas = PIN_DESCRIPTION.replace('Texas', 'state').replace('West ', '')
        self.assertIn('never says Texas', ' '.join(rest.pinterest_copy_problems(PIN_TITLE, no_texas)))
        thin = 'Texas readers asked us to explain this one in detail, so here it is in full with every step, ' * 2
        self.assertIn('search keywords', ' '.join(rest.pinterest_copy_problems(PIN_TITLE, thin)))
        self.assertIn('hashtag', ' '.join(rest.pinterest_copy_problems(PIN_TITLE, PIN_DESCRIPTION + ' #TexasAI')))
        # The helper refuses the same at upload, before any claim or POST.
        with self.assertRaises(ValueError):
            rest.build(self.pin(pinterest_description=thin))
        m = self.pin()
        m['title'] = 'How a new AI model forecasts electric demand for the grid'
        with self.assertRaises(ValueError):
            rest.build(m)

    def test_a_long_pin_description_is_shortened_not_refused_by_pinterest(self):
        # Velocity post 3 of December 9th, 2026 lost its pin: Upload-Post refused a description over
        # 500 characters after the helper had passed it at 800. A long one now leaves at 500 or
        # under, whole sentences dropped from the end, the caveats and the word Texas kept.
        extra = (' The grid operator plans to add the new model to its seasonal planning reports.'
                 ' Electric cooperatives in the region track the same forecasts for their members.'
                 ' Several utilities publish demand outlooks for the coming summer each spring.'
                 ' City planners in Abilene follow the outlooks when they weigh new industrial sites.')
        long = PIN_DESCRIPTION + ' ERCOT has not said how much the forecast error fell.' + extra
        self.assertGreater(len(long), 500)
        sent = rest.build(self.pin(pinterest_description=long))[1]['pinterest_description']
        self.assertLessEqual(len(sent), 500)
        self.assertTrue(sent.startswith(PIN_DESCRIPTION))
        self.assertIn('has not said how much the forecast error fell.', sent)
        self.assertIn('Texas', sent)
        # A single sentence over the limit cannot be shortened by whole sentences, so it is refused
        # before any claim or POST, never sent for Pinterest to refuse.
        with self.assertRaises(ValueError):
            rest.build(self.pin(pinterest_description='Texas ' + 'grid ' * 120 + 'forecast.'))

    def test_an_image_pin_is_the_builders_two_by_three_pin(self):
        rest.build(self.pin())
        record = json.loads(Path(PIN['record']).read_text())
        for media, why in ((self.image('slide.png', (1080, 1350)), '1000x1500'),
                           (self.image('square.png', (1080, 1080)), '1000x1500'),
                           (self.image('bare.png', (1000, 1500)), 'missing'),
                           (self.image('stale.png', (1000, 1500), record), 'does not match'),
                           (self.image('slide.jpg', (1080, 1350)), '1000x1500')):
            m = self.pin()
            m['media'] = media
            with self.assertRaisesRegex(ValueError, why):
                rest.build(m)
        for field, value, why in (('title_contrast', 3.2, 'contrast'), ('title_px', 40, 'px'),
                                  ('builder', 'hand', 'not a pin record')):
            path = Path(self.dir.name) / ('weak-' + field + '.png')
            path.write_bytes(Path(PIN['path']).read_bytes())
            Path(str(path) + '.pin.json').write_text(json.dumps(dict(record, **{field: value})))
            m = self.pin()
            m['media'] = [{'path': str(path), 'sha256': rest.file_hash(path)}]
            with self.assertRaisesRegex(ValueError, why):
                rest.build(m)
        jpg = pinterest_pin.build_pin(PIN_ART, 'Abilene data center rules explained', '', Path(self.dir.name) / 'pin.jpg')
        self.assertEqual(rest.image_size(jpg['path']), (1000, 1500))
        m = self.pin()
        m['media'] = [{'path': jpg['path'], 'sha256': jpg['sha256']}]
        rest.build(m)

    def test_a_video_pin_stays_silent(self):
        film = Path(self.dir.name) / 'pin.mp4'
        film.write_bytes(b'pin film')
        m = self.pin()
        m['media_type'], m['media'] = 'video', [{'path': str(film), 'sha256': rest.file_hash(film)}]
        with self.assertRaisesRegex(ValueError, 'Pinterest copy'):
            rest.build(m)
        Path(str(film) + '.music.json').write_text(json.dumps({'video_sha256': rest.file_hash(film), 'source': 'lyria'}))
        with self.assertRaisesRegex(ValueError, 'no music'):
            rest.build(m)
        Path(str(film) + '.music.json').write_text(json.dumps({'video_sha256': rest.file_hash(film), 'source': 'none'}))
        rest.build(m)

    def test_the_committed_board_config_routes_real_stories(self):
        boards = rest.load_pinterest_boards(rest.PINTEREST_BOARDS_FILE)
        self.assertEqual(boards['brand_board']['id'], '243335254805931709')
        self.assertEqual(len(boards['topic_boards']), 8)
        names = {b['name'] for b in boards['topic_boards']}
        self.assertFalse(any('texasai' in rest.board_key(n) for n in names))
        cases = {('How ERCOT large load rules and Batch Zero change the Texas power grid',
                  'ERCOT interconnection studies and ride-through tests for new gigawatt loads on the Texas grid.'):
                     'Texas Power Grid and ERCOT',
                 ('Waymo and Tesla robotaxi service in Austin explained',
                  'Driverless robotaxis on Austin streets, how Waymo and Tesla operate in Texas.'):
                     'Self Driving Trucks and Robotaxis in Texas',
                 ('Stargate data center in Abilene and its water use',
                  'The Abilene data center campus, its reclaimed water plan and TCEQ permits in Texas.'):
                     'Texas Data Centers',
                 ('Firefly lunar lander built in Cedar Park Texas',
                  'Firefly Aerospace and its Blue Ghost moon lander, built near Austin.'):
                     'Texas Space and Aerospace',
                 ('A quiet week in Texas', 'Nothing here names a board topic at all, just Texas.'):
                     'Texas AI Docket'}
        for (title, description), expected in cases.items():
            self.assertEqual(rest.pinterest_route(title, description, boards)[1], expected, title)
        for name in ('The Bitcoin reserve',):
            self.assertEqual(rest.pinterest_route(name, '', boards)[0], boards['brand_board']['id'])
        bad = Path(self.dir.name) / 'boards.json'
        for broken in ({}, {'profile': 'other'}, dict(boards, topic_boards=[dict(boards['topic_boards'][0], name='Texas AI Laws')]),
                       dict(boards, topic_boards=boards['topic_boards'] + [boards['topic_boards'][0]])):
            bad.write_text(json.dumps(broken))
            with self.assertRaises(ValueError):
                rest.load_pinterest_boards(bad)

    def test_the_pin_builder_and_its_self_test(self):
        self.assertEqual(pinterest_pin.self_test(), 0)
        with self.assertRaises(pinterest_pin.Refused):
            pinterest_pin.build_pin(PIN_ART, 'Texas grid rules: explained', '', Path(self.dir.name) / 'x.png')


class TelegramFirstTests(unittest.TestCase):
    """Owner, December 6th, 2026: "Push it hard", and Telegram gets breaking alerts first."""

    def setUp(self):
        import post_windows
        self.w = post_windows
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    @staticmethod
    def at(*parts):
        return rest.datetime(*parts, tzinfo=rest.timezone.utc)

    def test_telegram_is_first_for_the_daily_edition_every_day_of_the_week(self):
        others = ('instagram', 'facebook', 'youtube', 'tiktok', 'linkedin', 'x', 'bluesky', 'pinterest')
        for day in range(7):
            now = self.at(2026, 12, 7 + day, 5, 0)  # the nightly run, 11 PM Central
            telegram = self.w.plan('telegram', 'feed', now)
            for platform in others:
                self.assertLess(telegram, self.w.plan(platform, 'feed', now), (day, platform))

    def test_telegram_is_first_for_every_velocity_post(self):
        others = ('instagram', 'facebook', 'youtube', 'tiktok', 'linkedin', 'bluesky', 'pinterest')
        for day in ('2026-12-07', '2026-12-12', '2026-12-13'):  # a Monday, a Saturday, a Sunday
            now = self.at(2026, 12, int(day[-2:]) - 1, 5, 30)
            for n in (1, 2, 3):
                eid = 'velocity-%s-%d' % (day, n)
                telegram = self.w.plan_velocity('telegram', eid, now)
                for platform in others:
                    self.assertLess(telegram, self.w.plan_velocity(platform, eid, now), (eid, platform))
                self.assertLess(telegram, self.w.plan_velocity_x(eid, now)[0], eid)

    def test_telegram_posts_only_need_a_few_minutes_apart(self):
        now = self.at(2026, 12, 8, 5, 0)
        first = self.w.plan('telegram', 'feed', now)
        alerts = [self.w.plan_alert(now)]
        alerts.append(self.w.plan_alert(now, alerts))
        self.assertEqual([self.w.describe(a) for a in alerts], ['Tue Dec 8, 5:30 AM Central', 'Tue Dec 8, 5:33 AM Central'])
        self.assertEqual(self.w.plan('telegram', 'feed', now, alerts), first)
        # Inside the day an alert goes at release, twenty minutes out.
        self.assertEqual(self.w.plan_alert(self.at(2026, 12, 8, 16, 0)), self.at(2026, 12, 8, 16, 20))

    def alert(self, **change):
        art = Path(self.dir.name) / 'card.png'
        art.write_bytes(b'card')
        m = {'repository': 'Talonsturgill/TexasAIDocket', 'edition_id': 'alert-tx-2026-0412', 'user': 'default',
             'platform': 'telegram', 'placement': 'feed', 'segment_index': 0, 'media_type': 'photos',
             'media': [{'path': str(art), 'sha256': rest.file_hash(art)}],
             'title': ('EIA proposes a survey of every large US data center, Texas sites included\nComments on the '
                       'survey are open to January 26th, 2027. The form would ask each site for its power and water use.'),
             'site_page': 'https://texasaidocket.com/item/tx-2026-0412/', 'options': {}}
        m.update(change)
        return m

    def test_an_alert_is_one_telegram_image_linking_its_page(self):
        _, fields, _, identity = rest.build(self.alert())
        self.assertIn('https://texasaidocket.com/item/tx-2026-0412/', fields['telegram_title'])
        self.assertEqual(identity['edition_id'], 'alert-tx-2026-0412')
        for change in ({'platform': 'bluesky'}, {'repository': 'Talonsturgill/TexasAIDispatch'},
                       {'edition_id': 'alert-'}, {'segment_index': 1}, {'site_page': None}):
            m = self.alert(**change)
            if m.get('site_page') is None:
                del m['site_page']
            with self.assertRaises(ValueError, msg=change):
                rest.build(m)
        two = self.alert()
        two['media'] = two['media'] * 2
        with self.assertRaises(ValueError):
            rest.build(two)

    def test_an_alert_is_scheduled_on_the_alert_clock(self):
        users = {'success': True, 'profiles': [{'username': 'default', 'social_accounts': {
            'telegram': {'handle': 'texas_ai_docket', 'reauth_required': False}}}]}
        send = lambda path, *rest_: (200, users)  # noqa: E731 - the users read only; a dry run posts nothing
        result = rest.upload(self.alert(), self.dir.name, dry_run=True, send=send, now=self.at(2026, 12, 8, 5, 0))
        self.assertEqual(result['scheduled_local'], 'Tue Dec 8, 5:30 AM Central')

    def test_alerts_build_dedupe_and_pass_the_helper(self):
        import telegram_alerts
        self.assertEqual(telegram_alerts.self_test(), 0)

    def test_youtube_descriptions_carry_the_telegram_join_line(self):
        m = manifest('youtube')
        m['options'].update(youtube_title='ERCOT forecast', youtube_description='The grid desk explained.')
        fields = rest.build(m)[1]
        self.assertEqual(fields['youtube_description'], 'The grid desk explained.\n\n' + rest.TELEGRAM_JOIN)
        self.assertNotRegex(rest.TELEGRAM_JOIN, rest.FOLLOW_LINE)
        self.assertEqual(rest.with_telegram_join(fields['youtube_description']), fields['youtube_description'])
        self.assertEqual(rest.with_telegram_join('x' * 4990), 'x' * 4990)
        self.assertEqual(caption_gate.problems('youtube', fields['youtube_description'], body=False), [])


class StoryRuleTests(unittest.TestCase):
    """The seven day story rule at publish (owner, December 7th, 2026). Offline; no provider calls."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        card = Path(self.dir.name) / 'card.jpg'
        card.write_bytes(b'card')
        self.card = [{'path': str(card), 'sha256': rest.file_hash(card)}]
        self.ledger = story_guard.TOPICS.read_text()
        self.addCleanup(story_guard.TOPICS.write_text, self.ledger)

    @staticmethod
    def at(*parts):
        return rest.datetime(*parts, tzinfo=rest.timezone.utc)

    def post(self, title, edition='2026-12-08', segment=1, repo='Talonsturgill/TexasAIDocket', major=None):
        m = {'repository': repo, 'edition_id': edition, 'user': 'default', 'platform': 'x',
             'placement': 'feed', 'segment_index': segment, 'media_type': 'text', 'media': [],
             'title': title, 'options': {}}
        if major:
            m['story_major'] = major
        return m

    def reader(self, *posts, scheduled=()):
        history = [{'profile_username': 'default', 'platform': p, 'success': True, 'upload_timestamp': when,
                    'post_title': text, 'request_id': rid, 'job_id': rid + '-job'} for when, p, text, rid in posts]
        def read(path):
            if path.startswith('/uploadposts/schedule'):
                return 200, {'scheduled_posts': list(scheduled)}
            if 'page=1' in path:
                return 200, {'history': history}
            return 200, {'history': []}
        return read

    def receipt(self, edition, platform, when, request_id, segment=0):
        identity = {'repository': 'Talonsturgill/TexasAIDocket', 'edition_id': edition, 'user': 'default',
                    'platform': platform, 'placement': 'feed', 'segment_index': segment}
        (Path(self.dir.name) / ('upload-post-' + rest.digest(identity) + '.json')).write_text(json.dumps(
            {'identity': identity, 'state': 'SCHEDULED', 'scheduled_for': when, 'request_id': request_id}))

    # Told on X, where these test posts go: the rule is per platform (owner, December 8th, 2026).
    KODIAK = ('2026-12-07T15:00:00Z', 'x',
              'Kodiak sand trucks with nobody in the cab already haul frac sand on Permian Basin lease roads.', 'r-kodiak')
    KODIAK_LINKEDIN = ('2026-12-07T15:00:00Z', 'linkedin',
                       'Kodiak sand trucks with nobody in the cab already haul frac sand on Permian Basin lease roads.', 'r-kodiak-li')

    def test_a_story_told_on_another_platform_never_blocks_this_one(self):
        # Owner, December 8th, 2026: "It should be per platform on the deduplication checks."
        title = 'Kodiak trucks with nobody in the cab now run Permian Basin sand loads at night.'
        gate = rest.story_gate(self.post(title), self.dir.name, None, self.reader(self.KODIAK_LINKEDIN),
                               MemoryState(), self.at(2026, 12, 8, 13, 0))
        self.assertTrue(gate['allowed'], gate)
        self.assertEqual(gate['verdict'], 'CLEAR')
        linkedin = dict(self.post(title), platform='linkedin')
        gate = rest.story_gate(linkedin, self.dir.name, None, self.reader(self.KODIAK_LINKEDIN),
                               MemoryState(), self.at(2026, 12, 8, 13, 0))
        self.assertFalse(gate['allowed'])
        self.assertIn('on linkedin', gate['reason'])

    def test_a_post_the_owner_asked_for_is_never_blocked_or_held(self):
        # Owner, December 8th, 2026: "if I tell a post to go out, it shouldn't say, 'Oh, it can't go
        # out till a week from now'". Same story, same platform, yesterday: it still goes, now.
        sent = []
        story_guard.OVERRIDES.write_text('')
        manifest = self.post('Kodiak trucks with nobody in the cab now run Permian Basin sand loads at night.',
                             edition='operator-2026-12-08-kodiak', segment=0)
        manifest['operator_request'] = 'T asked to post the Kodiak night loads story on X now'
        result = rest.upload(manifest, self.dir.name, send=lambda *a, **k: sent.append(a) or (200, {'request_id': 'o1'}),
                             state_store=MemoryState(), now=self.at(2026, 12, 8, 13, 0),
                             pending_reader=self.reader(self.KODIAK))
        self.assertEqual(result['state'], 'ACCEPTED', result)
        self.assertEqual(len(sent), 1)
        self.assertNotIn('scheduled_date', sent[0][1])
        self.assertTrue(result['story_check']['allowed'])
        self.assertIn('owner asked', result['story_check']['reason'])
        self.assertIn('the main X post carries the photos or the video', ' '.join(result['operator_notes']))
        logged = [json.loads(line) for line in story_guard.OVERRIDES.read_text().splitlines()]
        self.assertEqual(logged[-1]['operator'], manifest['operator_request'])

    def test_only_owner_posts_carry_the_operator_marks(self):
        manifest = self.post('Galveston police test AI on cold case homicides.', edition='operator-2026-12-08-x')
        with self.assertRaises(ValueError):
            rest.build(manifest)                      # an operator- edition needs the owner's request
        manifest = self.post('Galveston police test AI on cold case homicides.', edition='2026-12-08')
        manifest['operator_request'] = 'T asked'
        with self.assertRaises(ValueError):
            rest.build(manifest)                      # a routine edition can never claim it

    def test_yesterdays_story_is_refused_before_any_claim_or_send(self):
        result = rest.upload(self.post('Kodiak trucks with nobody in the cab now run Permian Basin sand loads at night.'),
                             self.dir.name, send=lambda *a: self.fail('sent'), state_store=MemoryState(),
                             now=self.at(2026, 12, 8, 13, 0), pending_reader=self.reader(self.KODIAK))
        self.assertEqual(result['state'], 'SKIPPED')
        self.assertTrue(result['skip_reason'].startswith('story rule: repeat of a story told on x on 2026-12-07'))
        self.assertEqual(list(Path(self.dir.name).glob('upload-post-*.json')), [])

    def test_same_beat_other_company_is_a_topic_repeat(self):
        gate = rest.story_gate(self.post("Waabi's autonomous trucks now haul cement from Dallas to a West Texas campus."),
                               self.dir.name, None, self.reader(self.KODIAK), MemoryState(), self.at(2026, 12, 8, 13, 0))
        self.assertFalse(gate['allowed'])
        self.assertEqual(gate['verdict'], 'TOPIC')

    def test_a_new_story_posts_and_its_check_is_kept_in_the_receipt(self):
        result = rest.upload(self.post('Galveston police test AI on cold case homicides with a genealogy tool.'),
                             self.dir.name, send=lambda *a, **k: (202, {'job_id': 'j1'}), state_store=MemoryState(),
                             now=self.at(2026, 12, 8, 13, 0), pending_reader=self.reader(self.KODIAK))
        self.assertEqual(result['state'], 'SCHEDULED')
        self.assertEqual(result['story_check']['verdict'], 'CLEAR')
        self.assertEqual(result['story_check']['coverage'], 'coverage read live')

    def test_own_edition_on_other_platforms_never_counts(self):
        self.receipt('2026-12-07', 'linkedin', '2026-12-07T15:00:00Z', 'r-kodiak')
        gate = rest.story_gate(self.post('Kodiak sand trucks with nobody in the cab haul Permian Basin frac sand.',
                                         edition='2026-12-07'),
                               self.dir.name, self.at(2026, 12, 7, 20, 0), self.reader(self.KODIAK), MemoryState(),
                               self.at(2026, 12, 7, 18, 0))
        self.assertTrue(gate['allowed'], gate)

    def test_a_late_x_copy_is_dropped_and_a_late_feed_copy_is_pulled_into_the_day(self):
        # The late-copy rule is per platform too: the edition's main X post ran on the 7th, so an X
        # extra on the 8th is the same story twice on X.
        self.receipt('2026-12-07', 'x', '2026-12-07T15:00:00Z', 'r-kodiak')
        reader = self.reader(self.KODIAK)
        title = 'Kodiak sand trucks with nobody in the cab haul Permian Basin frac sand.'
        tomorrow = self.at(2026, 12, 8, 14, 0)     # 8 AM Central the next day
        evening = self.at(2026, 12, 8, 1, 0)       # 7 PM Central, still December 7th
        gate = rest.story_gate(self.post(title, edition='2026-12-07'), self.dir.name, tomorrow, reader,
                               MemoryState(), evening, can_pull=False)
        self.assertFalse(gate['allowed'])
        self.assertIn('would land on 2026-12-08', gate['reason'])
        gate = rest.story_gate(self.post(title, edition='2026-12-07', segment=2), self.dir.name, tomorrow, reader,
                               MemoryState(), evening, can_pull=True)
        self.assertTrue(gate['allowed'])
        self.assertEqual(gate['pull_in_to'], '2026-12-08T01:05:00Z')
        # Once the edition's day is over, a late copy cannot be pulled in, so it is dropped.
        gate = rest.story_gate(self.post(title, edition='2026-12-07', segment=2), self.dir.name, tomorrow, reader,
                               MemoryState(), self.at(2026, 12, 8, 7, 0), can_pull=True)
        self.assertFalse(gate['allowed'])
        # The edition's first LinkedIn copy the next day is LinkedIn's first telling: it goes.
        linkedin = dict(self.post(title, edition='2026-12-07', segment=0), platform='linkedin')
        gate = rest.story_gate(linkedin, self.dir.name, tomorrow, reader, MemoryState(),
                               self.at(2026, 12, 8, 7, 0), can_pull=True)
        self.assertTrue(gate['allowed'], gate)
        self.assertNotIn('pull_in_to', gate)

    def test_only_a_written_major_reason_passes_and_it_is_logged(self):
        title = 'Kodiak trucks with nobody in the cab now run Permian Basin sand loads at night.'
        story_guard.OVERRIDES.write_text('')
        for reason, allowed in ((None, False), ('huge', False),
                                ('Kodiak trucks were pulled off Texas roads by the state on Dec 8', True)):
            gate = rest.story_gate(self.post(title, major=reason), self.dir.name, None, self.reader(self.KODIAK),
                                   MemoryState(), self.at(2026, 12, 8, 13, 0))
            self.assertEqual(gate['allowed'], allowed, reason)
        logged = [json.loads(line) for line in story_guard.OVERRIDES.read_text().splitlines()]
        self.assertEqual(len(logged), 1)
        self.assertIn('pulled off Texas roads', logged[0]['reason'])

    def test_a_major_reason_in_the_manifest_posts_through_upload_and_is_never_sent(self):
        sent = []
        major = 'Kodiak trucks were pulled off Texas roads by the state on Dec 8'
        result = rest.upload(self.post('Kodiak trucks with nobody in the cab now run Permian Basin sand loads at night.', major=major),
                             self.dir.name, send=lambda *a, **k: sent.append(a) or (202, {'job_id': 'j1'}),
                             state_store=MemoryState(), now=self.at(2026, 12, 8, 13, 0), pending_reader=self.reader(self.KODIAK))
        self.assertEqual(result['state'], 'SCHEDULED', result)
        self.assertEqual(result['story_check']['override'], major)
        self.assertEqual(len(sent), 1)
        self.assertNotIn(major, json.dumps(sent[0][1]))

    def test_the_weekly_roundup_is_checked_but_never_blocked(self):
        gate = rest.story_gate(self.post('Kodiak sand trucks with nobody in the cab, Permian Basin.', edition='weekly-2026-12-11'),
                               self.dir.name, None, self.reader(self.KODIAK), MemoryState(), self.at(2026, 12, 8, 13, 0))
        self.assertTrue(gate['allowed'])
        self.assertEqual(gate['verdict'], 'STORY')

    def test_scheduled_posts_count_as_told(self):
        queued = {'profile_username': 'default', 'platforms': ['x'], 'scheduled_date': '2026-12-08T20:00:00Z',
                  'title': 'Tesla expanded its Robotaxi service area in Austin to 690 square miles.', 'job_id': 'q1'}
        gate = rest.story_gate(self.post('Waymo robotaxis now cover the Austin airport.'), self.dir.name, None,
                               self.reader(scheduled=[queued]), MemoryState(), self.at(2026, 12, 8, 13, 0))
        self.assertFalse(gate['allowed'])
        self.assertEqual(gate['verdict'], 'TOPIC')

    def test_unreadable_coverage_still_checks_the_deck_ledger(self):
        story_guard.TOPICS.write_text(json.dumps({'entries': [{'date': '2026-12-07', 'entities': ['Kodiak'],
                                                               'places': ['Permian Basin'], 'topic': 'Kodiak sand trucks'}]}))
        gate = rest.story_gate(self.post('Kodiak trucks with nobody in the cab run Permian Basin sand loads.'),
                               self.dir.name, None, lambda path: (500, {}), MemoryState(), self.at(2026, 12, 8, 13, 0))
        self.assertIn('unreadable', gate['coverage'])
        self.assertFalse(gate['allowed'])
        # The deck's own ledger entry never counts against its own posts.
        gate = rest.story_gate(self.post('Kodiak trucks with nobody in the cab run Permian Basin sand loads.',
                                         edition='2026-12-07'),
                               self.dir.name, None, lambda path: (500, {}), MemoryState(), self.at(2026, 12, 7, 13, 0))
        self.assertTrue(gate['allowed'], gate)

    def test_story_check_self_test(self):
        self.assertEqual(story_guard.self_test(), 0)


if __name__ == '__main__':
    unittest.main()
