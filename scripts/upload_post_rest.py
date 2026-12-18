#!/usr/bin/env python3
"""Narrow Upload-Post REST transport for the released daily edition.

Authentication is injected by Claude cloud Network secrets for api.upload-post.com.
No credential argument, environment lookup, Authorization header, redirect or retry.
The director still owns release gates, account verification, the edition lease,
provider-history reconciliation and verification of each actual published post.
Social ownership uses a separate durable Git intent, never the production lease.
Official contract: https://docs.upload-post.com/api/upload-video (2026-11-10).
"""
import argparse
import contextvars
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from datetime import datetime, timezone
from upload_post_state import GitState
import post_windows
import caption_gate
import story_guard
import pacing
import sound_motion_check
from urllib.parse import urlencode, urlsplit, urlunsplit, parse_qsl

BASE = 'https://api.upload-post.com/api'
ROUTES = {
    'users': ('/uploadposts/users', set()),
    'facebook-pin': ('/uploadposts/users/facebook-page', {'profile_username'}),
    'linkedin-pin': ('/uploadposts/users/linkedin-page', {'profile_username'}),
    'facebook-pages': ('/uploadposts/facebook/pages', {'profile'}),
    'linkedin-pages': ('/uploadposts/linkedin/pages', {'profile'}),
    'linkedin-org': ('/uploadposts/linkedin/resolve-organization', {'user', 'url'}),
    'tiktok-settings': ('/uploadposts/tiktok/settings', {'profile'}),
    'history': ('/uploadposts/history', {'page', 'limit'}),
    'status': ('/uploadposts/status', {'request_id', 'job_id'}),
    'media': ('/uploadposts/media', {'user', 'platform', 'page_urn', 'limit', 'cursor'}),
    'pinterest-boards': ('/uploadposts/pinterest/boards', {'profile'}),
    'schedule': ('/uploadposts/schedule', {'profile_username', 'from', 'to', 'limit', 'offset'}),
    'comments': ('/uploadposts/comments', {'platform', 'user', 'post_id', 'post_url', 'limit', 'after'}),
}
BRANDS = {
    'Talonsturgill/TexasAIDispatch': ('default', '78748279', 'video'),
    'Talonsturgill/TexasAIDocket': ('default', '78748279', 'carousel'),
}
# Explicit supported subset. Unknown fields fail closed, never silently ignored.
OPTIONS = {
    'video': {
        'description', 'first_comment', 'media_type', 'facebook_media_type',
        'facebook_page_id', 'video_state', 'target_linkedin_page_id', 'visibility',
        'youtube_title', 'youtube_description', 'privacyStatus',
        'linkedin_description', 'facebook_description', 'post_mode', 'privacy_level',
        'is_ai_generated', 'is_aigc', 'containsSyntheticMedia',
        'selfDeclaredMadeForKids', 'brand_content_toggle', 'brand_organic_toggle',
        'disable_comment', 'disable_duet', 'disable_stitch',
        'made_with_ai',
    },
    'photos': {
        'description', 'first_comment', 'media_type', 'facebook_media_type',
        'facebook_page_id', 'target_linkedin_page_id', 'visibility',
        'linkedin_description', 'post_mode', 'privacy_level', 'tiktok_description',
        'auto_add_music', 'is_ai_generated', 'brand_content_toggle',
        'brand_organic_toggle', 'disable_comment',
        'x_thread_image_layout', 'made_with_ai',
    },
    'document': {'description', 'first_comment', 'target_linkedin_page_id', 'visibility'},
    # X series text posts (owner, December 2nd, 2026) carry the post copy and nothing else.
    'text': set(),
}
ENDPOINTS = {'video': ('/upload', 'video'), 'photos': ('/upload_photos', 'photos[]'),
             'document': ('/upload_document', 'document'), 'text': ('/upload_text', None)}


# Public copy is separate from attachment paths, account options and first comments.
_URL_TARGET = (
    r'(?:[a-z][a-z0-9+.-]*://|www\.)[^\s<>()\[\]{}"\x27]+'
    r'|(?<![\w@.])(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+'
    r'(?:[a-z]{2,63}|xn--[a-z0-9-]+)(?![\w-])'
    r'(?::[0-9]+)?(?:[/?#][^\s<>()\[\]{}"\x27]+)?'
)
LINK = re.compile(_URL_TARGET, re.IGNORECASE)
MARKDOWN_LINK = re.compile(r'\[([^\]\n]+)\]\((' + _URL_TARGET + r')\)', re.IGNORECASE)


def url_free_copy(value):
    if not LINK.search(value):
        return value
    value = MARKDOWN_LINK.sub(r'\1', value)
    value = LINK.sub('', value)
    # Preserve authored paragraph line breaks; only clean whitespace created by deletion.
    return '\n'.join(line.rstrip() for line in value.split('\n')).strip()


# No follow-for-daily line (owner, December 3rd, 2026). A closing line such as "Follow for a new
# Texas AI story every day." makes the publication read as an automation. Older prompts asked for
# it, so the last step before the network strips any such line from Texas copy, whatever a prompt
# or a stale run supplies.
FOLLOW_LINE = re.compile(
    r'^\s*(?:(?:follow|subscribe)\b[^.!?]*\b(?:every\s*day|daily|each\s+day)\b'
    r'|.*\b(?:story|stories)\s+(?:every\s*day|daily|each\s+day)\b).*$', re.IGNORECASE)


def follow_line_free(value):
    """Drop short standalone follow-for-daily lines. A long line is story copy and stays."""
    lines = value.split('\n')
    kept = [line for line in lines if not (len(line.strip()) <= 90 and FOLLOW_LINE.match(line))]
    if len(kept) == len(lines):
        return value
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(line.rstrip() for line in kept)).strip()

# SOURCES GO IN THE FIRST COMMENT (owner, December 6th, 2026). On reading a LinkedIn post that
# ended "Sources are the Bryan ISD board agenda...": "I previously told you to put the sources in
# as the first comment on the post. You're like adding this weird line that's definitely gonna draw
# down our engagement." So a trailing sources line never reaches a LinkedIn or Facebook post body.
# Whatever a prompt or a stale run supplies, the last step before the network moves any such line
# out of the copy and into the head of the first comment, where the site link follows it.
SOURCE_LINE = re.compile(
    r'^\s*(?:sources?\s+(?:are|is|include|includes)\b|sources?\s*[.,]|source\s+(?=(?-i:[A-Z0-9]))'
    r'|(?:sources|source)\s*$)', re.IGNORECASE)
SOURCE_SENTENCE = re.compile(r'(?:(?<=[.!?])\s+)(Sources?\s+(?:are|is|include|includes)\b[^\n]*)$')
SOURCE_COMMENT_PLATFORMS = {'linkedin', 'facebook'}


def split_sources(value):
    """(copy without any sources line, [the sources lines]). Story sentences stay where they are."""
    if not isinstance(value, str):
        return value, []
    kept, found = [], []
    for line in value.split('\n'):
        if SOURCE_LINE.match(line) and len(line.strip()) <= 300:
            found.append(line.strip())
            continue
        tail = SOURCE_SENTENCE.search(line)
        if tail:
            found.append(tail.group(1).strip())
            line = line[:tail.start()].rstrip()
        kept.append(line)
    if not found:
        return value, []
    copy = re.sub(r'\n{3,}', '\n\n', '\n'.join(l.rstrip() for l in kept)).strip()
    return copy, found


def sources_to_comment(title, options):
    """Move sources lines out of every copy field into the head of the first comment."""
    found = []
    title, moved = split_sources(title)
    found += moved
    for key in list(options):
        if key in {'title', 'description', 'caption'} or key.endswith(('_title', '_description', '_caption')):
            options[key], moved = split_sources(options[key])
            found += [line for line in moved if line not in found]
    if found:
        head = '\n'.join(dict.fromkeys(found))
        comment = options.get('first_comment')
        options['first_comment'] = head if not (isinstance(comment, str) and comment.strip()) else head + '\n\n' + comment
    return title, options


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def file_hash(path):
    h = hashlib.sha256()
    with open(path, 'rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


# A post the owner asked for directly (owner, December 8th, 2026, voice): "my rules should never
# block, like, what I'm doing, like, if I tell a post to go out, it shouldn't say, 'Oh, it can't go
# out till a week from now'... I'm the person operating this". Such a post carries
# `operator_request` (what he asked for, in a few words) and an edition ID starting `operator-`.
# His content rules (the caption gate, the copy rules, the seven day story rule, the X series
# repeat check, lane formats, music and pin rules, the hot-window schedule) still repair what they
# can, and whatever they would have refused is noted in the receipt instead: nothing blocks or
# delays it. What the platform itself enforces (length caps, file sizes, formats, durations, the
# bound accounts) and the one-delivery claim still hold, because breaking those fails or doubles
# the post rather than shaping it. The automated runs never set it.
OPERATOR_PREFIX = 'operator-'
_OPERATOR_NOTES = contextvars.ContextVar('operator_notes', default=None)


def is_operator(manifest):
    return isinstance(manifest, dict) and isinstance(manifest.get('operator_request'), str) \
        and len(manifest['operator_request'].strip()) >= 3


def rule(condition, message):
    """One of the owner's content rules: refuses an automated post, only notes it on his own."""
    if condition:
        return
    notes = _OPERATOR_NOTES.get()
    if notes is None:
        raise ValueError(message)
    notes.append(message)


def soft(fn, *args, fallback=None):
    """Run a content-rule check; on the owner's own post a refusal becomes a note and `fallback`."""
    try:
        return fn(*args)
    except ValueError as error:
        notes = _OPERATOR_NOTES.get()
        if notes is None:
            raise
        notes.append(str(error))
        return fallback


def hard_and_soft(problems):
    """Split copy problems: the platform's own limits always hold, the owner's style rules are his."""
    hard = [p for p in problems if ' is over ' in p or p.endswith('needs text')]
    return hard, [p for p in problems if p not in hard]


# X (Twitter), owner's request 2026-11-30. One post per call like every other platform.
# Free (non-Premium) X: 280 weighted characters, up to 4 images per post, video up to 140 s.
# Upload-Post strips URLs from X copy and first comments unless a paid add-on is on, so the
# X copy carries no link and no first comment is sent (a link-only comment would post empty).
X_MAX_WEIGHT = 280
X_MAX_VIDEO_SECONDS = 140
X_MAX_VIDEO_BYTES = 512 * 1024 * 1024
X_MAX_IMAGE_BYTES = 5 * 1024 * 1024
X_OPTIONS = {'x_thread_image_layout', 'made_with_ai'}
# The owner's standing rules for anything published under their name.
X_BANNED_CHARACTERS = {'—': 'em dash', '–': 'en dash', ';': 'semicolon', ':': 'colon'}
X_NOT_THIS_THAT = re.compile(
    r"\b(?:it|this|that)(?:['’]s| is)\s+not\b[^.!?\n]*?[,;]\s*(?:it|this|that)(?:['’]s| is)\b", re.I)
X_ANY_URL = re.compile(
    r'(?:[a-z][a-z0-9+.-]*://|\bwww\.|(?<![\w@-])(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+'
    r'(?:[a-z]{2,63}|xn--[a-z0-9-]+)(?![\w-]))', re.I)


def x_weight(text):
    """X's weighted length: Latin and common punctuation count 1, everything else 2."""
    import unicodedata
    total = 0
    for char in unicodedata.normalize('NFC', text):
        code = ord(char)
        light = (code <= 4351 or 8192 <= code <= 8205 or 8208 <= code <= 8223
                 or 8242 <= code <= 8247)
        total += 1 if light else 2
    return total


def x_copy_problems(text):
    problems = []
    if not isinstance(text, str) or not text.strip():
        return ['X post needs text']
    if x_weight(text) > X_MAX_WEIGHT:
        problems.append('X post is over 280 weighted characters')
    if X_ANY_URL.search(text):
        problems.append('X post must carry no link or domain')
    for char, name in X_BANNED_CHARACTERS.items():
        if char in text:
            problems.append('X post contains a ' + name)
    if re.search(r'\bpattern', text, re.I):
        problems.append('X post uses the word pattern')
    if X_NOT_THIS_THAT.search(text):
        problems.append('X post uses the "it is not X, it is Y" construction')
    if len(re.findall(r'(?<!\w)#\w+', text)) > 1:
        problems.append('X post carries more than one hashtag')
    return problems


def x_video_seconds(path):
    try:
        result = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                 '-of', 'default=noprint_wrappers=1:nokey=1', str(path)],
                                capture_output=True, text=True, timeout=60, check=False)
    except (OSError, subprocess.TimeoutExpired):
        raise ValueError('X video duration could not be probed') from None
    try:
        return float(result.stdout.strip())
    except ValueError:
        raise ValueError('X video duration could not be probed') from None


def x_contract(platform, placement, kind, media, title, options, segment=0):
    """Validate an X post in place; refuse X-only options anywhere else."""
    if platform != 'x':
        require(not (options.keys() & X_OPTIONS), 'X options on another platform')
        return
    require(placement == 'feed', 'X has no Story placement')
    if segment == 0:
        require(kind != 'document', 'X takes photos or one video, not a document')
        rule(kind in {'photos', 'video'}, 'the main X post carries the photos or the video')
    else:
        # An X series extra (owner, December 2nd, 2026) is a text post or one image, never the
        # film or the deck again: the main X post (segment 0) already carries those.
        require(kind in {'text', 'photos'}, 'an X extra is a text post or one image')
        require(kind == 'text' or len(media) == 1, 'an X extra image post carries exactly one image')
        require(not (options.keys() & X_OPTIONS - {'made_with_ai'}) and (kind == 'photos' or not options),
                'an X extra takes no thread layout, and a text extra takes no options')
    hard, style = hard_and_soft(x_copy_problems(title))
    require(not hard, '; '.join(hard))
    rule(not style, '; '.join(style))
    # No reply is sent: a link-only reply is emptied by the provider, and a plain reply adds nothing.
    options.pop('first_comment', None)
    if kind == 'text':
        return
    if kind == 'photos':
        for item in media:
            require(Path(item['path']).suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp'},
                    'X images must be JPEG, PNG or WebP')
            require(Path(item['path']).stat().st_size <= X_MAX_IMAGE_BYTES, 'X image over 5 MB')
        layout = options.get('x_thread_image_layout')
        if len(media) > 4:
            require(isinstance(layout, str), 'more than 4 X images needs x_thread_image_layout')
        if layout is not None:
            require(isinstance(layout, str) and re.fullmatch(r'[0-4](?:,[0-4])*', layout),
                    'x_thread_image_layout must be comma-separated counts of 0 to 4')
            counts = [int(n) for n in layout.split(',')]
            require(sum(counts) == len(media), 'x_thread_image_layout must add up to the image count')
            require(counts[0] >= 1, 'the first X post must carry an image')
    else:
        require('x_thread_image_layout' not in options, 'x_thread_image_layout is for photos')
        path = Path(media[0]['path'])
        require(path.stat().st_size <= X_MAX_VIDEO_BYTES, 'X video over 512 MB')
        require(x_video_seconds(path) <= X_MAX_VIDEO_SECONDS,
                'X video over 140 s, the free-account limit')


# Threads, Bluesky, Pinterest, Telegram and Discord, owner's request 2026-12-01. Texas profile only.
# Each is used only while `read users` shows it connected on the bound profile (account present,
# reauth_required false). Otherwise upload() skips it with state SKIPPED and makes no claim or POST.
# Limits, from Upload-Post's upload-photo, upload-video and upload-text pages (2026-12-01) unless noted:
# - Threads: 500 characters, up to 20 images in one carousel (JPEG or PNG, 8 MB each, Meta's Threads
#   API), video up to 300 s and 1 GB (Meta). One topic tag of 1 to 50 characters, alt text 1,000.
# - Bluesky: 300 graphemes (counted here as code points, never fewer than graphemes), 4 images
#   (Upload-Post publishes the first 4 and drops the rest), video up to 10 min and 300 MB.
# - Pinterest: board required (read from the pinterest-boards route), title 100, description 800,
#   alt text 500 (Pinterest API v5 PinCreate), 1 image or a 2 to 5 image carousel, video 4 s to
#   15 min and 2 GB (Pinterest spec). The pin links to the edition's own page on the brand site
#   (tuned December 2nd, 2026, below), the home page when there is none.
# - Telegram: caption 1,024 characters, album of up to 10 photos (10 MB each, Bot API sendPhoto),
#   video up to 50 MB (Bot API upload limit). The helper bolds the headline and adds the page link.
# - Discord: message 2,000 characters, up to 10 attachments, each up to 10 MiB (an unboosted
#   server's limit) and 25 MiB in all (Discord's request limit).
# Public copy and alt text follow the X copy rules except length: no link or domain, at most one
# hashtag, no em or en dash, semicolon or colon, never "pattern", never "it's not X, it's Y".
NEW_PLATFORMS = ('threads', 'bluesky', 'pinterest', 'telegram', 'discord')
NEW_PLATFORM_USER = 'default'
# Dropped by the owner on December 5th, 2026: Texas no longer posts to Threads at all (Threads asked
# for repeated picture checks and a selfie to reconnect, and the owner said not to post there).
# A dropped platform is skipped like an unconnected one, before any read, claim or POST, even if
# the account shows connected again later. Only the owner can bring it back.
DROPPED_PLATFORMS = {'threads': 'dropped by the owner'}
BRAND_SITE = 'https://texasaidocket.com/'
NEW_LABEL = {'threads': 'Threads', 'bluesky': 'Bluesky', 'pinterest': 'Pinterest',
             'telegram': 'Telegram', 'discord': 'Discord'}
MB = 1024 * 1024
NEW_LIMITS = {
    'threads': {'text': 500, 'photos': (1, 20), 'image_bytes': 8 * MB, 'seconds': (0, 300), 'video_bytes': 1024 * MB},
    'bluesky': {'text': 300, 'photos': (1, 4), 'image_bytes': 20 * MB, 'seconds': (0, 600), 'video_bytes': 300 * MB},
    'pinterest': {'text': 100, 'photos': (1, 5), 'image_bytes': 20 * MB, 'seconds': (4, 900), 'video_bytes': 2048 * MB},
    # 1,024 less the link line the helper appends (two line breaks and 34 characters).
    'telegram': {'text': 988, 'photos': (1, 10), 'image_bytes': 10 * MB, 'seconds': (0, None), 'video_bytes': 50 * MB},
    'discord': {'text': 2000, 'photos': (1, 10), 'image_bytes': 10 * MB, 'seconds': (0, None), 'video_bytes': 10 * MB},
}
DISCORD_MAX_TOTAL_BYTES = 25 * MB
NEW_OPTIONS = {
    'threads': {'threads_topic_tag', 'threads_alt_text', 'threads_is_made_with_ai'},
    'bluesky': {'bluesky_alt_text', 'bluesky_langs'},
    'pinterest': {'pinterest_description', 'pinterest_alt_text', 'pinterest_link', 'pinterest_board_id',
                  'pinterest_cover_image_key_frame_time'},
    'telegram': {'telegram_disable_notification', 'telegram_link'},
    'discord': {'discord_alt_text'},
}
# Public text options and their character limits. Every one obeys the copy rules.
# The Pinterest description cap is Upload-Post's own (maxLength=500), kept in one place in the gate.
NEW_TEXT_OPTIONS = {'threads_alt_text': 1000, 'bluesky_alt_text': 2000,
                    'pinterest_description': caption_gate.BODY_LIMIT['pinterest'],
                    'pinterest_alt_text': 500, 'discord_alt_text': 1024}
NEW_IMAGE_SUFFIXES = {'.jpg', '.jpeg', '.png'}
NEW_VIDEO_SUFFIXES = {'.mp4', '.mov'}
BOARD_ID = re.compile(r'[A-Za-z0-9_-]{1,64}')

# Tuned for Pinterest and Telegram (owner, December 2nd, 2026). Sources read December 2nd, 2026:
# Pinterest's own help (keywords in the title, description, board and URL count toward relevance)
# and Tailwind's 2025 benchmark (a fresh image on a fresh URL kept most of its distribution, the same
# URL again kept far less), so each pin links to the edition's own page, never always the home page.
# Telegram channels show posts in time order with no ranking, so the post must read at a glance:
# Bot API HTML captions (1,024 characters counted after parsing) let the headline go bold, and the
# post ends with one link to the edition's page. The routine writes plain copy. The helper escapes
# it, bolds the first line and appends the link, so no markup or URL is ever written by hand.
BRAND_PAGE = re.compile(r'https://texasaidocket\.com/(?:[A-Za-z0-9_~-]+(?:[./][A-Za-z0-9_~-]+)*/?)?')
TELEGRAM_LINK_TEXT = 'Full record on the Texas AI Docket'


def brand_page(link, name):
    require(isinstance(link, str) and BRAND_PAGE.fullmatch(link) is not None,
            'the ' + name + ' link must be a page on https://texasaidocket.com/')
    return link


# PINTEREST MADE FOR SEARCH (owner, December 6th, 2026: "why don't you make our Pinterest actually
# nice?"). Pinterest read 0 impressions in 30 days on 19 pins: silent 9:16 deck videos and 4:5 slides on
# one board with an empty description, 13 of them linking the home page. The standard the owner set
# that day, held here so no prompt or stale run can post under it:
#   * every pin links its OWN story page on the site, never the home page, an index page or /videos/
#     (Pinterest's help counts the URL toward relevance, and a fresh URL keeps its distribution);
#   * a pin image is the tall 2:3 pin scripts/pinterest_pin.py builds over the story's own art,
#     1000x1500 with a measured title, never a reused square or slide; a pin video is the silent cut;
#   * the title and description are written for Pinterest search: lengths, Texas and topic keywords,
#     no banned characters (pinterest_copy_problems below);
#   * each pin goes to the topic board in config/pinterest_boards.json whose keywords best match it,
#     and the brand board when none does. No board outside that file is ever used.
REPO_ROOT = Path(__file__).resolve().parents[1]
PINTEREST_BOARDS_FILE = REPO_ROOT / 'config' / 'pinterest_boards.json'
PIN_SIZE = (1000, 1500)
PIN_MIN_CONTRAST = 4.5
PIN_MIN_TITLE_PX = 64
PIN_BUILDER = 'scripts/pinterest_pin.py'
PIN_TITLE_LENGTH = (40, 100)
PIN_DESCRIPTION_LENGTH = (150, caption_gate.BODY_LIMIT['pinterest'])
PIN_LEAD = 40  # Pinterest often shows only the first 40 characters of a title
PIN_DESCRIPTION_KEYWORDS = 3
PIN_HYPE = re.compile(r'\b(?:breaking|just in|you won.?t believe|click|must see|link in bio)\b', re.I)
PIN_EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍⃣]')
NOT_A_STORY_PAGE = re.compile(r'videos(?:/.*)?')
PINTEREST_BOARDS = None  # read from PINTEREST_BOARDS_FILE on first use; a bad file blocks Pinterest only


def load_pinterest_boards(path=None):
    """The brand board and the topic boards, validated. A malformed file refuses every pin."""
    path = Path(path or PINTEREST_BOARDS_FILE)
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        raise ValueError('config/pinterest_boards.json is missing or not JSON') from None
    require(isinstance(data, dict) and data.get('profile') == NEW_PLATFORM_USER,
            'config/pinterest_boards.json is not for the Texas profile')
    brand = data.get('brand_board')
    topics = data.get('topic_boards')
    require(isinstance(brand, dict) and isinstance(topics, list) and topics, 'config/pinterest_boards.json needs a brand board and topic boards')
    seen = set()
    for board in [brand, *topics]:
        require(isinstance(board, dict) and isinstance(board.get('id'), str) and BOARD_ID.fullmatch(board['id'])
                and isinstance(board.get('name'), str) and board['name'].strip(), 'every Pinterest board needs an id and a name')
        require(board['id'] not in seen, 'duplicate Pinterest board id in config/pinterest_boards.json')
        seen.add(board['id'])
    for board in topics:
        require('texasai' not in board_key(board['name']), 'a topic board name must not read like the brand board')
        words = board.get('routing_keywords')
        require(isinstance(words, list) and words and all(isinstance(w, str) and w.strip() for w in words),
                board['name'] + ' needs routing keywords')
    return data


def boards_config():
    global PINTEREST_BOARDS
    if PINTEREST_BOARDS is None:
        PINTEREST_BOARDS = load_pinterest_boards()
    return PINTEREST_BOARDS


def keyword_hits(text, keywords):
    """The keywords found in `text` as whole words or phrases, case ignored, a plural counted."""
    found = set()
    low = (text or '').lower()
    for word in keywords:
        word = word.strip().lower()
        if word and re.search(r'(?<![a-z0-9])' + re.escape(word) + r'(?:s|es)?(?![a-z0-9])', low):
            found.add(word)
    return found


def pinterest_route(title, description, boards=None):
    """(board id, board name, matched keywords): the topic board with the most keyword matches in the
    pin's title and description, ties to the earlier board, the brand board when none matches."""
    boards = boards or boards_config()
    text = (title or '') + '\n' + (description or '')
    best, hits = None, set()
    for board in boards['topic_boards']:
        found = keyword_hits(text, board['routing_keywords'])
        if len(found) > len(hits):
            best, hits = board, found
    best = best or boards['brand_board']
    return best['id'], best['name'], sorted(hits)


def pinterest_board_ids(boards=None):
    boards = boards or boards_config()
    return {boards['brand_board']['id'], *(b['id'] for b in boards['topic_boards'])}


_PLACES = []


def texas_places():
    """Texas place names a searcher types: every county ("Lubbock County") and every metro's cities."""
    if not _PLACES:
        names = {'texas', 'west texas', 'east texas', 'south texas', 'north texas', 'central texas',
                 'permian basin', 'rio grande valley', 'hill country', 'gulf coast', 'panhandle', 'dfw'}
        try:
            places = json.loads((REPO_ROOT / 'assets' / 'geo' / 'tx-places.json').read_text(encoding='utf-8'))['places']
        except (OSError, ValueError, KeyError, TypeError):
            places = []
        for place in places:
            if not isinstance(place, dict):
                continue
            if place.get('full_name'):
                names.add(str(place['full_name']).lower())
            metro = place.get('metro') or {}
            for key in ('cbsa_name', 'csa_name'):
                name = metro.get(key) if isinstance(metro, dict) else None
                if isinstance(name, str):
                    for city in re.split(r'[-,]', name.replace(', TX', '')):
                        if city.strip() and city.strip() not in {'TX', 'OK', 'LA', 'NM', 'AR'}:
                            names.add(city.strip().lower())
        _PLACES.extend(sorted(names))
    return _PLACES


def pinterest_topics(boards=None):
    boards = boards or boards_config()
    words = {'ai', 'artificial intelligence', 'machine learning', 'chatgpt', 'gemini', 'openai'}
    for board in boards['topic_boards']:
        words.update(w.strip().lower() for w in board['routing_keywords'])
    return words


def pinterest_copy_problems(title, description, boards=None):
    """The Pinterest search copy check, on top of the copy rules every platform shares."""
    problems = []
    title = title if isinstance(title, str) else ''
    description = description if isinstance(description, str) else ''
    lo, hi = PIN_TITLE_LENGTH
    if not lo <= len(title.strip()) <= hi:
        problems.append('Pinterest title is ' + str(len(title.strip())) + ' characters (write ' + str(lo) + ' to ' + str(hi) + ')')
    lo, hi = PIN_DESCRIPTION_LENGTH
    if not lo <= len(description.strip()) <= hi:
        problems.append('Pinterest description is ' + str(len(description.strip())) + ' characters (write ' + str(lo) + ' to ' + str(hi) + ')')
    places, topics = texas_places(), pinterest_topics(boards)
    title_places, title_topics = keyword_hits(title, places), keyword_hits(title, topics)
    if not title_places:
        problems.append('Pinterest title names no Texas place (Texas, a city or a county) a searcher would type')
    if not title_topics:
        problems.append('Pinterest title names no topic a searcher would type (data centers, ERCOT, robotaxis, AI ...)')
    if not keyword_hits(title[:PIN_LEAD], set(places) | set(topics)):
        problems.append('Pinterest title holds no search keyword in its first ' + str(PIN_LEAD) + ' characters')
    if 'texas' not in keyword_hits(description, ['texas']):
        problems.append('Pinterest description never says Texas')
    found = keyword_hits(description, places) | keyword_hits(description, topics)
    if len(found) < PIN_DESCRIPTION_KEYWORDS:
        problems.append('Pinterest description carries ' + str(len(found)) + ' search keywords (at least '
                        + str(PIN_DESCRIPTION_KEYWORDS) + ', places and topics)')
    for label, text in (('title', title), ('description', description)):
        if '#' in text:
            problems.append('Pinterest ' + label + ' carries a hashtag (Pinterest search reads words)')
        if PIN_EMOJI.search(text):
            problems.append('Pinterest ' + label + ' carries an emoji')
        if '|' in text:
            problems.append('Pinterest ' + label + ' carries a pipe')
        if PIN_HYPE.search(text):
            problems.append('Pinterest ' + label + ' reads as hype (' + PIN_HYPE.search(text).group(0) + ')')
    if re.search(r'[?!]', title):
        problems.append('Pinterest title is an explainer, never a question or an exclamation')
    letters = re.sub(r'[^A-Za-z]', '', title)
    if letters and letters.isupper():
        problems.append('Pinterest title is all capitals')
    return problems


def pinterest_story_link(link, docs=None):
    """The pin's link: one built story page on the site, never the home page, an index or /videos/."""
    page = brand_page(link, 'Pinterest')
    rest = page[len(BRAND_SITE):]
    require(rest and not NOT_A_STORY_PAGE.fullmatch(rest) and len([p for p in rest.split('/') if p]) >= 2,
            'a pin links its own story page on https://texasaidocket.com/ (an article, record item, bill or '
            'hub page), never the home page, an index page or /videos/: ' + page)
    require(page_built(page, docs), 'the pin link is not a page the site builds: ' + page)
    return page


def image_size(path):
    """(width, height) read from a PNG or JPEG header, or None."""
    with open(path, 'rb') as stream:
        head = stream.read(32)
        if head[:8] == b'\x89PNG\r\n\x1a\n' and head[12:16] == b'IHDR':
            return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')
        if head[:2] != b'\xff\xd8':
            return None
        stream.seek(2)
        while True:
            marker = stream.read(2)
            if len(marker) < 2 or marker[0] != 0xFF:
                return None
            while marker[1] == 0xFF:
                marker = marker[:1] + stream.read(1)
            kind = marker[1]
            if kind in (0xD8, 0x01) or 0xD0 <= kind <= 0xD7:
                continue
            length = int.from_bytes(stream.read(2), 'big')
            if 0xC0 <= kind <= 0xCF and kind not in (0xC4, 0xC8, 0xCC):
                body = stream.read(5)
                return int.from_bytes(body[3:5], 'big'), int.from_bytes(body[1:3], 'big')
            if length < 2:
                return None
            stream.seek(length - 2, 1)


def pinterest_pin_cleared(path):
    """A Pinterest image is the builder's 2:3 pin, its record matching these bytes and its measures."""
    path = Path(path)
    size = image_size(path)
    require(size == PIN_SIZE, 'a Pinterest image is the 1000x1500 (2:3) pin from ' + PIN_BUILDER +
            ', never a square, a slide or other art (this one is ' + ('x'.join(map(str, size)) if size else 'unreadable') + ')')
    side = path.with_name(path.name + '.pin.json')
    require(side.is_file(), 'a Pinterest image must be built by ' + PIN_BUILDER + ' (its ' + side.name + ' is missing)')
    try:
        record = json.loads(side.read_text())
    except (OSError, ValueError):
        record = None
    require(isinstance(record, dict) and record.get('builder') == PIN_BUILDER and record.get('kind') == 'pin',
            side.name + ' is not a pin record from ' + PIN_BUILDER)
    require(record.get('image_sha256') == file_hash(path), side.name + ' does not match this image')
    require((record.get('width'), record.get('height')) == PIN_SIZE, side.name + ' does not record a 1000x1500 pin')
    contrast = record.get('title_contrast')
    require(isinstance(contrast, (int, float)) and contrast >= PIN_MIN_CONTRAST,
            'the pin title contrast is under ' + str(PIN_MIN_CONTRAST) + ' to 1')
    px = record.get('title_px')
    require(isinstance(px, int) and px >= PIN_MIN_TITLE_PX, 'the pin title is set under ' + str(PIN_MIN_TITLE_PX) + ' px')


# TELEGRAM FIRST (owner, December 6th, 2026: "Push it hard", and Telegram gets breaking alerts first).
# The channel is the one place a Texas AI decision reaches readers the minute it lands, so the join
# line rides in YouTube descriptions, the one feed whose body may carry a link. It carries no follow
# or daily wording, so the follow-line rule never strips it.
TELEGRAM_CHANNEL = 'https://t.me/texas_ai_docket'
TELEGRAM_JOIN = 'New records as they land, on Telegram ' + TELEGRAM_CHANNEL
YOUTUBE_DESCRIPTION_LIMIT = 5000


def with_telegram_join(description):
    if not isinstance(description, str) or not description.strip() or TELEGRAM_CHANNEL in description:
        return description
    out = description.rstrip() + '\n\n' + TELEGRAM_JOIN
    return out if len(out) <= YOUTUBE_DESCRIPTION_LIMIT else description


# SITE CLICK-THROUGH (owner, December 6th, 2026). The owner said yes to sending social readers back
# to the full story on texasaidocket.com, so every Texas feed post names one page on the site.
# The post body stays link free, as it always has. The link travels where each platform lets a
# reader tap it: the first comment on LinkedIn, Facebook and YouTube, the pin's own link on
# Pinterest and the closing line on Telegram. Instagram and TikTok comments do not make a link
# tappable and X strips URLs, so those carry none.
#
# THE PAGE. A deck (edition ID is its run date) goes to its own article, articles/<date>/, once
# this checkout has built it. Any post may name a better page as the manifest's `site_page`, which
# must be a page this checkout's docs/ actually builds, so a post never sends readers to a 404.
# With neither, the home page.
LINK_COMMENT_PLATFORMS = {'linkedin', 'facebook', 'youtube'}
RUN_DATE = re.compile(r'\d{4}-\d{2}-\d{2}')
DOCS = Path(__file__).resolve().parents[1] / 'docs'


def page_built(page, docs=None):
    rest = page[len(BRAND_SITE):]
    if not rest:
        return True
    target = (docs or DOCS) / rest
    return (target / 'index.html').is_file() if rest.endswith('/') else target.is_file()


def story_page(manifest, docs=None):
    explicit = manifest.get('site_page')
    if explicit is not None:
        page = brand_page(explicit, 'site_page')
        require(page_built(page, docs), 'site_page is not a page the site builds: ' + page)
        return page
    edition = manifest['edition_id']
    if manifest['repository'] == 'Talonsturgill/TexasAIDocket' and RUN_DATE.fullmatch(edition):
        page = BRAND_SITE + 'articles/' + edition + '/'
        if page_built(page, docs):
            return page
    return BRAND_SITE


def site_comment(page):
    if '/articles/' in page:
        return 'Read the full story with every source on the Texas AI Docket ' + page
    if page == BRAND_SITE:
        return 'Every Texas AI decision and its sources are on the Texas AI Docket ' + page
    return 'The record behind this story is on the Texas AI Docket ' + page


def with_site_link(comment, page):
    """The routine's own first comment keeps its words. One without a site link gains the line."""
    line = site_comment(page)
    if not isinstance(comment, str) or not comment.strip():
        return line
    if BRAND_PAGE.search(comment):
        return comment
    return comment.rstrip() + '\n\n' + line


def telegram_caption(text, link):
    """HTML caption: escaped copy, first line bold, then the edition link. Returns (caption, visible length)."""
    import html
    lines = text.strip().split('\n')
    head = lines[0].strip()
    # The head is bolded here, so a writer's own Markdown bold would show its asterisks (December 16th, 2026).
    for mark in ('**', '__'):
        if len(head) > 2 * len(mark) and head.startswith(mark) and head.endswith(mark):
            head = head[len(mark):-len(mark)].strip()
    rest = '\n'.join(lines[1:]).strip('\n')
    caption = '<b>' + html.escape(head, quote=False) + '</b>'
    visible = len(head)
    if rest.strip():
        caption += '\n' + html.escape(rest, quote=False)
        visible += 1 + len(rest)
    caption += '\n\n<a href="' + html.escape(link, quote=True) + '">' + TELEGRAM_LINK_TEXT + '</a>'
    visible += 2 + len(TELEGRAM_LINK_TEXT)
    return caption, visible


def video_seconds(path):
    """Duration by ffprobe. Any probe failure refuses the post (fail closed)."""
    try:
        result = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                 '-of', 'default=noprint_wrappers=1:nokey=1', str(path)],
                                capture_output=True, text=True, timeout=60, check=False)
    except (OSError, subprocess.TimeoutExpired):
        raise ValueError('video duration could not be probed') from None
    try:
        seconds = float(result.stdout.strip())
    except ValueError:
        raise ValueError('video duration could not be probed') from None
    require(seconds == seconds and 0 < seconds < float('inf'), 'video duration could not be probed')
    return seconds


def sound_motion_verdict(path):
    """The sound and motion check's verdict on these exact bytes (cached beside the file by SHA256)."""
    try:
        return sound_motion_check.cached(Path(path))
    except (RuntimeError, OSError, ValueError) as error:
        raise ValueError('sound and motion check could not read the video, so it is not posted: ' + str(error)[:200]) from None


def sound_and_motion(media):
    """Owner, December 9th, 2026, voice: "the Texas one needs that also". Every Texas video, from every
    lane of this repository (the deck Reel, the velocity posts, the weekly roundup, a one-off), is
    watched and listened to by scripts/sound_motion_check.py before it posts: music in from the first
    frame and under the voice with no clash, a clear voice, and real motion inside the picture, not
    stills or pictures pushed and slid. A failing video goes back to its lane to be remade from the
    work orders (scripts/video_fix.py), never posted. A file the check cannot read is refused outright.
    On a post the owner asked for directly a failed verdict is noted instead."""
    for item in media:
        verdict = sound_motion_verdict(item['path'])
        orders = verdict.get('work_orders') or []
        rule(verdict.get('passed') is True,
             'sound and motion check failed on ' + Path(item['path']).name + ': ' + '; '.join(verdict.get('problems') or ['no verdict'])
             + ('. Remake it: ' + '; '.join(orders) if orders else ''))


def public_copy_problems(label, text, limit):
    """The owner's copy rules, shared with X, at another platform's length limit."""
    if not isinstance(text, str) or not text.strip():
        return [label + ' needs text']
    problems = []
    import unicodedata
    if len(unicodedata.normalize('NFC', text)) > limit:
        problems.append(label + ' is over ' + str(limit) + ' characters')
    if X_ANY_URL.search(text):
        problems.append(label + ' must carry no link or domain')
    for char, name in X_BANNED_CHARACTERS.items():
        if char in text:
            problems.append(label + ' contains a ' + name)
    if re.search(r'\bpattern', text, re.I):
        problems.append(label + ' uses the word pattern')
    if X_NOT_THIS_THAT.search(text):
        problems.append(label + ' uses the "it is not X, it is Y" construction')
    if len(re.findall(r'(?<!\w)#\w+', text)) > 1:
        problems.append(label + ' carries more than one hashtag')
    return problems


# Threads, tuned for Threads (owner, December 1st, 2026). Sources read December 1st, 2026:
# Meta's Threads API docs (one topic tag per post, sent as its own field; an in-text hashtag is
# the "not preferred" way and only the first one counts), Meta's March 2025 note that posts with
# a topic "generally receive more views", and Buffer's 2025 Threads data (link posts have the
# lowest median engagement). So every Texas post carries the Texas topic tag through the API, no
# hashtag in the text and no link in the post, and the site link goes in a reply under it.
THREADS_TOPIC_TAG = 'Texas'
THREADS_REPLY = 'Every Texas AI decision, sourced and searchable https://texasaidocket.com/'
THREADS_REPLY_LINK = re.compile(r'https://(?:www\.)?texasaidocket\.com(?:/[^\s]*)?')


def threads_native(options, reply, title):
    """Set the brand topic tag and the site-link reply; return copy problems."""
    tag = options.setdefault('threads_topic_tag', THREADS_TOPIC_TAG)
    require(tag == THREADS_TOPIC_TAG, 'the Threads topic tag is always ' + THREADS_TOPIC_TAG)
    problems = []
    if isinstance(title, str) and re.search(r'(?<!\w)#\w+', title):
        problems.append('Threads post carries a hashtag (the topic tag goes through the API)')
    reply = THREADS_REPLY if reply is None else reply
    require(isinstance(reply, str), 'the Threads reply must be text')
    words = reply.split()
    links = [word for word in words if X_ANY_URL.search(word)]
    require(len(links) == 1 and THREADS_REPLY_LINK.fullmatch(links[0]) is not None,
            'the Threads reply carries exactly one link, to https://texasaidocket.com/')
    text = ' '.join(word for word in words if word not in links)
    problems += public_copy_problems('Threads reply', text, 400)
    if re.search(r'(?<!\w)#\w+', text):
        problems.append('Threads reply carries a hashtag')
    options['first_comment'] = reply
    return problems


# Owner, December 3rd, 2026: a Texas AI Docket deck Reel pinned to Pinterest was muted for
# copyright. It ran a Kevin MacLeod library track under CC BY 4.0 with the credit on its end card.
# Pinterest's audio matcher ties widely used library tracks to third-party claims and does not read
# credits. The owner limited the fix to Pinterest: every other platform keeps the MacLeod track with
# its credit, and Pinterest gets no music at all. So a Pinterest video must be the copy rendered for
# Pinterest with no music, as its sidecar <file>.music.json records with the file's SHA-256.
PINTEREST_MUSIC_SOURCES = {'none'}


def pinterest_music_cleared(path):
    side = path.with_name(path.name + '.music.json')
    require(side.is_file(), 'a Pinterest video must be the Pinterest copy, rendered without library music '
            '(its ' + side.name + ' is missing)')
    try:
        record = json.loads(side.read_text())
    except (OSError, ValueError):
        record = None
    require(isinstance(record, dict), side.name + ' is not a JSON object')
    require(record.get('video_sha256') == file_hash(path), side.name + ' does not match this video')
    require(record.get('source') in PINTEREST_MUSIC_SOURCES,
            'a Pinterest video must carry no music, not ' + repr(record.get('source')))



# Facebook (owner, December 6th, 2026). The morning's copyright claims took Facebook down to the voice
# alone; that evening the owner approved the Lyria beat and the claims were judged occasional, so
# Facebook gets music again. A Texas Facebook video is still the Facebook copy that
# scripts/facebook_music.py wrote, whose sidecar <file>.music.json records the file's SHA-256 and what
# it plays: `library` (a rotation track, credited), `lyria` (a fresh beat made for that one video, no
# credit) or `none`. A caption may credit a library track only on a video that plays one, so a credit
# never names music the video does not carry.
FACEBOOK_MUSIC_SOURCES = {'library', 'lyria', 'none'}
LIBRARY_CREDIT = re.compile(r'kevin\s+macleod|incompetech|broke\s+for\s+free|loyalty\s+freak', re.I)


def facebook_music_cleared(path):
    """The source the Facebook copy's sidecar names, after checking it matches the file."""
    side = path.with_name(path.name + '.music.json')
    require(side.is_file(), 'a Texas Facebook video must be the Facebook copy with its music sidecar '
            '(its ' + side.name + ' is missing)')
    try:
        record = json.loads(side.read_text())
    except (OSError, ValueError):
        record = None
    require(isinstance(record, dict), side.name + ' is not a JSON object')
    require(record.get('video_sha256') == file_hash(path), side.name + ' does not match this video')
    require(record.get('source') in FACEBOOK_MUSIC_SOURCES,
            'a Texas Facebook video plays a library track, a Lyria beat or no music, not '
            + repr(record.get('source')))
    return record['source']


def facebook_copy_cleared(title, options, sources=()):
    """A library credit only on a Facebook video that plays a library track."""
    if sources and all(s == 'library' for s in sources):
        return
    for text in [title, *(v for v in options.values() if isinstance(v, str))]:
        require(not LIBRARY_CREDIT.search(text or ''),
                'a Texas Facebook caption credits no library track unless the video plays one')

def new_platform_contract(platform, placement, kind, media, title, options, raw_options):
    """Validate a Threads, Bluesky, Pinterest, Telegram or Discord post in place.

    `title` and `raw_options` are the copy as the manifest wrote it, before any URL stripping,
    so a link is refused rather than silently cut out of a sentence."""
    if platform not in NEW_PLATFORMS:
        require(not any(key.startswith(tuple(p + '_' for p in NEW_PLATFORMS)) for key in options),
                'options for a new platform on another platform')
        return
    name = NEW_LABEL[platform]
    limits = NEW_LIMITS[platform]
    require(placement == 'feed', name + ' has no Story placement')
    require(kind in {'photos', 'video'}, name + ' takes photos or one video, not a document')
    # No reply on Bluesky, Pinterest, Telegram or Discord. Threads keeps a link-free post and
    # carries the site link in its own reply (threads_native below).
    reply = options.pop('first_comment', None)
    require(options.keys() <= NEW_OPTIONS[platform], 'unsupported ' + name + ' option')
    problems = public_copy_problems(name + (' title' if platform == 'pinterest' else ' post'), title, limits['text'])
    if platform == 'threads':
        problems += threads_native(options, reply, title)
    for key, limit in NEW_TEXT_OPTIONS.items():
        if key in options:
            problems += public_copy_problems(name + ' ' + key, raw_options.get(key), limit)
    if platform == 'pinterest':
        problems += pinterest_copy_problems(title, raw_options.get('pinterest_description'))
    hard, style = hard_and_soft(problems)
    require(not hard, '; '.join(hard))
    rule(not style, '; '.join(style))
    if kind == 'photos':
        low, high = limits['photos']
        require(low <= len(media) <= high, name + ' takes ' + str(low) + ' to ' + str(high) + ' images')
        total = 0
        for item in media:
            path = Path(item['path'])
            require(path.suffix.lower() in NEW_IMAGE_SUFFIXES, name + ' images must be JPEG or PNG')
            size = path.stat().st_size
            require(size <= limits['image_bytes'], name + ' image over ' + str(limits['image_bytes'] // MB) + ' MB')
            total += size
        if platform == 'discord':
            require(total <= DISCORD_MAX_TOTAL_BYTES, 'Discord attachments over 25 MB in all')
        require('pinterest_cover_image_key_frame_time' not in options, 'a Pinterest cover frame is for video')
        if platform == 'pinterest':
            rule(len(media) == 1, 'a pin is one 2:3 image, never a carousel of slides')
            soft(pinterest_pin_cleared, media[0]['path'])
    else:
        path = Path(media[0]['path'])
        require(path.suffix.lower() in NEW_VIDEO_SUFFIXES, name + ' video must be MP4 or MOV')
        require(path.stat().st_size <= limits['video_bytes'],
                name + ' video over ' + str(limits['video_bytes'] // MB) + ' MB')
        seconds = video_seconds(path)
        shortest, longest = limits['seconds']
        require(seconds >= shortest, name + ' video under ' + str(shortest) + ' s')
        require(longest is None or seconds <= longest, name + ' video over ' + str(longest) + ' s')
        if platform == 'pinterest':
            soft(pinterest_music_cleared, path)
    if platform == 'threads':
        tag = options.get('threads_topic_tag')
        if tag is not None:
            require(isinstance(tag, str) and 1 <= len(tag) <= 50 and not set(tag) & set('.&#')
                    and not public_copy_problems('Threads topic tag', tag, 50),
                    'threads_topic_tag must be 1 to 50 characters with no period, ampersand or hash')
        if 'threads_is_made_with_ai' in options:
            require(isinstance(options['threads_is_made_with_ai'], bool), 'threads_is_made_with_ai must be true or false')
    if platform == 'bluesky':
        langs = options.setdefault('bluesky_langs', 'en')
        require(isinstance(langs, str) and re.fullmatch(r'[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})?(?:,[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})?){0,2}', langs),
                'bluesky_langs must be up to 3 comma-separated language codes')
    if platform == 'pinterest':
        description = options.get('pinterest_description')
        require(isinstance(description, str) and description.strip(), 'Pinterest needs pinterest_description')
        board = options.get('pinterest_board_id')
        require(isinstance(board, str) and BOARD_ID.fullmatch(board) and board in pinterest_board_ids(),
                'Pinterest needs a board from config/pinterest_boards.json')
        options['pinterest_link'] = soft(pinterest_story_link, options.get('pinterest_link', BRAND_SITE),
                                         fallback=BRAND_SITE)
        frame = options.get('pinterest_cover_image_key_frame_time')
        require(frame is None or (type(frame) is int and frame >= 0), 'pinterest_cover_image_key_frame_time must be whole seconds')
    if platform == 'telegram':
        if 'telegram_disable_notification' in options:
            require(isinstance(options['telegram_disable_notification'], bool), 'telegram_disable_notification must be true or false')
        link = brand_page(options.pop('telegram_link', BRAND_SITE), 'Telegram')
        caption, visible = telegram_caption(title, link)
        require(visible <= 1024, 'Telegram caption over 1024 characters with the link line')
        options['telegram_title'] = caption
        options['telegram_parse_mode'] = 'HTML'


def account_connected(entry):
    """Connected means the account is present and reauth_required is exactly false."""
    if not isinstance(entry, dict) or not entry:
        return False
    if 'reauth_required' in entry:
        return entry['reauth_required'] is False
    # Telegram and Discord accounts may be keyed by a connection name.
    return any(isinstance(item, dict) and item.get('reauth_required') is False for item in entry.values())


def connected_platforms(user, send):
    """Which new platforms the bound profile has connected, from the users route."""
    require(user == NEW_PLATFORM_USER, 'new platforms are for the Texas profile only')
    code, response = read('users', {}, send)
    require(200 <= code < 300 and isinstance(response, dict), 'Upload-Post users read failed; HTTP ' + str(code))
    profiles = response.get('profiles')
    require(isinstance(profiles, list), 'Upload-Post users read returned no profiles')
    profile = next((p for p in profiles if isinstance(p, dict) and p.get('username') == user), None)
    require(profile is not None, 'bound profile ' + user + ' not found')
    accounts = profile.get('social_accounts') or {}
    require(isinstance(accounts, dict), 'social_accounts is not an object')
    return {platform: account_connected(accounts.get(platform)) for platform in NEW_PLATFORMS}


def board_key(name):
    return re.sub(r'[^a-z0-9]', '', name.lower()) if isinstance(name, str) else ''


def live_boards(user, send):
    """The profile's Pinterest boards as the provider lists them now."""
    code, response = read('pinterest-boards', {'profile': user}, send)
    require(200 <= code < 300 and isinstance(response, dict) and isinstance(response.get('boards'), list),
            'Upload-Post Pinterest boards read failed; HTTP ' + str(code))
    return [b for b in response['boards'] if isinstance(b, dict) and isinstance(b.get('id'), (str, int))
            and BOARD_ID.fullmatch(str(b['id'])) and isinstance(b.get('name'), str)]


def brand_board(user, send, boards=None):
    """Return (board_id, board_name, None) for the board named like the brand, or (None, None, reason)."""
    boards = live_boards(user, send) if boards is None else boards
    for test in (lambda key: key == 'texasaidocket', lambda key: 'texasai' in key):
        found = [b for b in boards if test(board_key(b['name']))]
        if len(found) == 1:
            return str(found[0]['id']), found[0]['name'], None
        if len(found) > 1:
            return None, None, 'more than one Pinterest board is named like the brand'
    return None, None, 'no board: no Pinterest board is named like the brand (Texas AI Docket)'


def gate_new_platform(manifest, send):
    """Skip a new platform that is not connected, and bind Pinterest to its topic board.

    Returns (manifest, skip_reason). A read failure raises, which blocks this platform only."""
    platform = manifest.get('platform')
    if platform not in NEW_PLATFORMS:
        return manifest, None
    require(manifest.get('repository') in BRANDS, 'repository is not an authorized daily routine')
    user = BRANDS[manifest['repository']][0]
    require(manifest.get('user') == user == NEW_PLATFORM_USER, 'new platforms are for the Texas profile only')
    if platform in DROPPED_PLATFORMS and not is_operator(manifest):
        return manifest, DROPPED_PLATFORMS[platform]
    if not connected_platforms(user, send)[platform]:
        return manifest, 'not connected'
    if platform == 'pinterest':
        boards = live_boards(user, send)
        brand, _, reason = brand_board(user, send, boards)
        if brand is None:
            return manifest, reason
        config = boards_config()
        if brand != config['brand_board']['id']:
            return manifest, ('no board: the brand board on Pinterest (' + brand + ') is not the one in '
                              'config/pinterest_boards.json (' + config['brand_board']['id'] + ')')
        options = dict(manifest.get('options', {}))
        # The best topic board for this pin (owner, December 6th, 2026), the brand board when no topic
        # matches or the topic board is gone from the account. Only boards in the config file.
        chosen = options.get('pinterest_board_id')
        if chosen is None:
            chosen, _, _ = pinterest_route(manifest.get('title'), options.get('pinterest_description'))
        require(isinstance(chosen, str) and chosen in pinterest_board_ids(),
                'pinterest_board_id is not a board in config/pinterest_boards.json')
        if chosen not in {str(b['id']) for b in boards}:
            chosen = brand
        options['pinterest_board_id'] = chosen
        manifest = {**manifest, 'options': options}
    return manifest, None


# LinkedIn organization tags (owner, November 30th, 2026). Texas only, LinkedIn only, organizations
# only. LinkedIn lets an app tag a person only when that person has connected their own LinkedIn to
# Upload-Post, so officials and legislators are never tagged. A tag renders only when the name in
# the post matches the Page name exactly, so the helper tags a name only where the caption already
# writes it word for word, and re-checks every tag against Upload-Post before posting. Anything it
# cannot confirm stays as the plain name. Tags never delay or block a post.
MENTION_LIMIT = 5
ORG_URN = re.compile(r'urn:li:organization:[0-9]{1,15}')
MENTION_TOKEN = re.compile(r'@\[([^\]\n]+)\]\((urn:li:organization:[0-9]{1,15})\)')
LINKEDIN_COMPANY = re.compile(r'https://(?:www\.)?linkedin\.com/(?:company|showcase|school)/[A-Za-z0-9_-]{1,100}/?')
VANITY = re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]{0,99}')


def plain_mentions(text):
    """Turn any mention token back into the plain name. Only verified tags are ever added."""
    return MENTION_TOKEN.sub(r'\1', text) if isinstance(text, str) else text


def mention_list(manifest):
    mentions = manifest.get('mentions', [])
    require(isinstance(mentions, list) and len(mentions) <= MENTION_LIMIT,
            'mentions must be a list of at most ' + str(MENTION_LIMIT))
    seen = set()
    for item in mentions:
        require(isinstance(item, dict) and set(item) == {'name', 'urn'}, 'each mention needs only name and urn')
        name, urn = item['name'], item['urn']
        require(isinstance(name, str) and name and name == name.strip() and not set(name) & set('[]()@\n'),
                'mention name must be the exact LinkedIn Page name')
        require(isinstance(urn, str) and ORG_URN.fullmatch(urn) is not None,
                'mention urn must be urn:li:organization:<id>')
        require(urn not in seen, 'duplicate mention')
        seen.add(urn)
    return mentions


def tag_text(text, mentions):
    """Tag the first exact, whole-word use of each name, never inside a tag already placed."""
    tagged = []
    for item in mentions:
        name = item['name']
        found = re.compile(r'(?<![\w@\[])' + re.escape(name) + r'(?![\w\]])')
        pieces = MENTION_TOKEN.split(text)
        # split() returns text, name, urn, text, ...; only the plain text pieces are searched.
        for index in range(0, len(pieces), 3):
            hit = found.search(pieces[index])
            if hit:
                segment = pieces[index]
                pieces[index] = segment[:hit.start()] + '@[' + name + '](' + item['urn'] + ')' + segment[hit.end():]
                tagged.append(name)
                break
        text = rejoin(pieces)
    return text, tagged


def rejoin(pieces):
    out = []
    for index, piece in enumerate(pieces):
        if index % 3 == 0:
            out.append(piece)
        elif index % 3 == 1:
            out.append('@[' + piece + '](' + pieces[index + 1] + ')')
    return ''.join(out)


def verify_mentions(manifest, send):
    """Keep only tags Upload-Post resolves to the same organization and the same exact name."""
    if not manifest.get('mentions'):
        return manifest, []
    kept, skipped = [], []
    for item in mention_list(manifest):
        try:
            code, response = read('linkedin-org', {'user': manifest['user'], 'url': item['urn']}, send)
        except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
            code, response = 0, None
        good = (200 <= code < 300 and isinstance(response, dict) and response.get('success') is True
                and response.get('urn') == item['urn'] and response.get('name') == item['name'])
        (kept if good else skipped).append(item)
    out = {key: value for key, value in manifest.items() if key != 'mentions'}
    if kept:
        out['mentions'] = kept
    return out, [item['name'] for item in skipped]


# Comment BILLS (owner, December 2nd, 2026). Texas Instagram reached about 12,000 people in 30 days
# with 0 link taps and the newsletter had 1 subscriber. An Upload-Post account rule on the Texas
# Instagram DMs the newsletter signup to anyone who comments BILLS. Two set days a week, and never
# every post, the deck's Instagram caption ends with one useful ask that names what the reader gets.
# The list is the daily story email (scripts/newsletter/story_email.py), so the ask promises that
# email and never a bill-only alert service that does not exist.
# The owner's worry was that it could feel gimmicky, so it is one line on two days, tied to the bills.
BILLS_REPOSITORY = 'Talonsturgill/TexasAIDocket'
BILLS_WEEKDAYS = {1, 3}  # Tuesday and Thursday in Central time (Monday is 0)
BILLS_SESSION_OPENS = (2027, 1, 12)  # the 90th Legislature convenes January 12th, 2027
INSTAGRAM_CAPTION_LIMIT = 2200


def central_today():
    """Today's date in the brand's time zone (America/Chicago)."""
    return post_windows.to_local(datetime.now(timezone.utc)).date()


def bills_ask(day):
    """The comment BILLS line for this Central date, or None on the other five days."""
    if day.weekday() not in BILLS_WEEKDAYS:
        return None
    if (day.year, day.month, day.day) < BILLS_SESSION_OPENS:
        return ("Comment BILLS and we'll DM you a link to our free daily Texas AI email, "
                "with the bills to watch before the Legislature opens January 12.")
    return "Comment BILLS and we'll DM you a link to our free daily Texas AI email, bills included."


def with_bills_ask(repo, platform, placement, title, day=None):
    """Append the BILLS ask to the Texas deck's Instagram feed caption on its two days."""
    if repo != BILLS_REPOSITORY or platform != 'instagram' or placement != 'feed':
        return title
    ask = bills_ask(day or central_today())
    if ask is None or re.search(r'\bBILLS\b', title):
        return title
    out = title.rstrip() + '\n\n' + ask
    return out if len(out) <= INSTAGRAM_CAPTION_LIMIT else title


VELOCITY_DEPTH = {'linkedin': 900, 'facebook': 300, 'instagram': 250}  # scripts/velocity/velocity.py DEPTH


def video_cleared(path, platform):
    """Watch and listen to the cut before it posts (owner, December 8th, 2026: "all I want is for you
    to watch and listen to the video before it goes out and make sure it's good"). scripts/video_gate.py
    measures the sound and the picture, requires the director's room plan the cut was rendered from
    and the judge's review of this exact file, and writes its report beside the video."""
    import video_gate
    res = video_gate.check(path, kind=video_gate.kind_for(platform))
    video_gate.write_report(path, res)
    if not res['ok']:
        raise ValueError('video gate refused ' + Path(path).name + ': '
                         + '; '.join(f'[{k}] {w}' for k, w in res['problems'][:6]))
    return res


def velocity_media_approved(path, edition_id, digest):
    record = path.parent / 'approved.json'
    try:
        data = json.loads(record.read_text())
    except (OSError, ValueError):
        return False
    return (isinstance(data, dict) and data.get('edition_id') == edition_id
            and isinstance(data.get('files'), dict) and data['files'].get(path.name) == digest)


def velocity_fallback(edition_id, platform, media):
    """True when every picture is listed, by its hash, in the fallback.json beside it that
    `scripts/video_fix.py fallback` wrote for this edition: a video still under the sound and
    motion bar after two failed builds, and either the lane's last slot come or the engine broken;
    or that `scripts/velocity/velocity.py still` wrote for a video that cannot be made tonight."""
    if not media:
        return False
    for item in media:
        path = Path(item['path'])
        try:
            data = json.loads((path.parent / 'fallback.json').read_text())
        except (OSError, ValueError):
            return False
        # Two records hold: video_fix.py's (two failed builds, then the last slot or a broken engine),
        # and velocity.py still's, the bottom rung (owner, December 9th, 2026: no exit from the loop),
        # written when the video cannot be made tonight for a named cause, on reviewed pictures only.
        worked = (isinstance(data, dict) and isinstance(data.get('rounds'), int) and data['rounds'] >= 2) or (
            isinstance(data, dict) and data.get('rung') == 'still'
            and data.get('cause') in {'held_twice', 'voice', 'render'})
        if not (isinstance(data, dict) and data.get('edition_id') == edition_id and data.get('passed') is False
                and worked and data.get('reason')
                and isinstance(data.get('platforms'), dict) and data['platforms'].get(platform) == 'photos'
                and isinstance(data.get('photos'), dict) and data['photos'].get(path.name) == item['sha256']):
            return False
    return True


def build(manifest, notes=None):
    """Validate a single bound destination and return path, fields, media, identity.

    On a post the owner asked for directly, what his content rules would have refused is appended
    to `notes` instead of raised."""
    if not is_operator(manifest):
        return _build(manifest)
    token = _OPERATOR_NOTES.set(notes if notes is not None else [])
    try:
        return _build(manifest)
    finally:
        _OPERATOR_NOTES.reset(token)


def _build(manifest):
    require(isinstance(manifest, dict), 'manifest must be an object')
    required = {'repository', 'edition_id', 'user', 'platform', 'placement',
                'segment_index', 'media_type', 'media', 'title'}
    require(required <= manifest.keys() <= required | {'options', 'mentions', 'site_page', 'story_major', 'operator_request'}, 'invalid manifest fields')
    operator = is_operator(manifest)
    require(('operator_request' in manifest) == operator, 'operator_request is what the owner asked for, in a few words')
    require(operator == str(manifest.get('edition_id', '')).startswith(OPERATOR_PREFIX),
            'a post the owner asked for directly has an edition ID starting ' + OPERATOR_PREFIX + ', and only such a post')
    require(not isinstance(manifest.get('story_major'), (dict, list)) and (manifest.get('story_major') is None or isinstance(manifest['story_major'], str)),
            'story_major must be one sentence saying what changed')
    repo = manifest['repository']
    require(repo in BRANDS, 'repository is not an authorized daily routine')
    user, organization, routine = BRANDS[repo]
    require(manifest['user'] == user, 'profile does not match repository')
    require(isinstance(manifest['edition_id'], str) and manifest['edition_id'].strip(), 'edition ID required')
    platform, placement, kind = (manifest[k] for k in ('platform', 'placement', 'media_type'))
    require(platform in {'facebook', 'linkedin', 'instagram', 'tiktok', 'youtube', 'x', *NEW_PLATFORMS}, 'unsupported platform')
    require(platform not in NEW_PLATFORMS or user == NEW_PLATFORM_USER, 'new platforms are for the Texas profile only')
    require(placement in {'feed', 'story'}, 'unsupported placement')
    require(type(manifest['segment_index']) is int and manifest['segment_index'] >= 0, 'invalid segment index')
    # X series (owner, December 2nd, 2026): X feed segments 1 to X_SERIES_MAX are extra X posts.
    x_extra = platform == 'x' and placement == 'feed' and manifest['segment_index'] >= 1
    require(placement == 'story' or manifest['segment_index'] == 0 or
            (x_extra and manifest['segment_index'] <= post_windows.X_SERIES_MAX),
            'feed segment index must be zero (X extras 1 to ' + str(post_windows.X_SERIES_MAX) + ')')
    require(kind in ENDPOINTS, 'unsupported media type')
    # Velocity lane (owner, December 6th, 2026): three fresh-story posts a day from the nightly
    # Docket run, `velocity-<date>-<1..3>`. Video to LinkedIn, Facebook, Instagram, TikTok and
    # YouTube; one piece of art to X, Bluesky and Telegram; a silent pin (art or the silent cut)
    # to Pinterest. Feed only, segment 0, Texas Docket profile only.
    velocity = post_windows.is_velocity(manifest['edition_id'])
    if velocity:
        require(repo == 'Talonsturgill/TexasAIDocket', 'velocity posts come from the Texas AI Docket run only')
        require(post_windows.velocity_parts(manifest['edition_id']) is not None,
                'velocity edition ID must be velocity-YYYY-MM-DD-N with N 1 to ' + str(post_windows.VELOCITY_POSTS))
        require(placement == 'feed' and manifest['segment_index'] == 0, 'a velocity post is one feed post, segment 0')
        require(platform in post_windows.VELOCITY_WINDOWS, 'no velocity window for ' + platform)
        if platform in {'linkedin', 'facebook', 'instagram', 'tiktok', 'youtube'}:
            # The one way a velocity post here is not the video (owner, December 7th: "We don't skip
            # days... ever."): its video was refused by the sound and motion check, fixed and refused
            # again, and the day ran out (scripts/video_fix.py fallback). The same story then goes as
            # its reviewed pictures. YouTube takes no photo post, so it waits for the remade video.
            require(kind == 'video' or (kind == 'photos' and platform != 'youtube'
                                        and velocity_fallback(manifest['edition_id'], platform, manifest['media'])),
                    'a velocity post is the story video on ' + platform +
                    ' (pictures only under a fallback.json from scripts/video_fix.py fallback)')
        elif platform in {'x', 'bluesky', 'telegram'}:
            require(kind == 'photos' and len(manifest['media']) == 1, 'a velocity post is one piece of art on ' + platform)
        elif platform == 'pinterest':
            require(kind in {'photos', 'video'} and len(manifest['media']) == 1, 'a velocity pin is one image or the silent cut')
    # Telegram alerts (owner, December 6th, 2026: "Push it hard", Telegram gets breaking alerts first).
    # A new record item or a moved bill gets one short Telegram post from the nightly run, its edition
    # ID `alert-<item or bill move>` (scripts/telegram_alerts.py). Telegram only, one image, and the
    # page that covers it, so the durable claim on that ID is what stops it ever alerting twice.
    if post_windows.is_alert(manifest['edition_id']):
        require(repo == 'Talonsturgill/TexasAIDocket', 'Telegram alerts come from the Texas AI Docket run only')
        require(post_windows.alert_key(manifest['edition_id']) is not None,
                'alert edition ID must be alert-<record item ID or bill move key>')
        require(platform == 'telegram', 'an alert goes to Telegram only')
        require(placement == 'feed' and manifest['segment_index'] == 0, 'an alert is one feed post, segment 0')
        require(kind == 'photos' and len(manifest['media']) == 1, 'an alert carries exactly one image')
        require(isinstance(manifest.get('site_page'), str), 'an alert names the page that covers it as site_page')
    rule(kind != 'text' or x_extra or (operator and platform == 'x'), 'a text post is an X extra only (X feed, segment 1 or more)')
    if x_extra:
        require(user == post_windows.PROFILE, 'X extras are for the Texas profile only')
        require(kind in {'text', 'photos'}, 'an X extra is a text post or one image')
    else:
        rule(operator or (kind == 'video' if routine == 'video' else kind in {'document', 'photos', 'video'}), 'media does not match routine')
    # The deck also ships as a short Reel (owner, November 30th, 2026): Instagram, Facebook and
    # YouTube feed. LinkedIn keeps the PDF and TikTok keeps the photo carousel. The new platforms
    # (December 1st, 2026) may take the Reel where their image cap would drop slides.
    rule(operator or velocity or routine != 'carousel' or kind != 'video' or (placement == 'feed' and platform in {'instagram', 'facebook', 'youtube', *NEW_PLATFORMS}),
            'a deck Reel goes only to the Instagram, Facebook, YouTube or a new platform feed')
    require(kind != 'document' or (platform == 'linkedin' and placement == 'feed'), 'documents require LinkedIn feed')
    require(kind != 'photos' or platform != 'youtube', 'YouTube cannot publish a photo carousel')
    rule(operator or velocity or routine != 'carousel' or platform != 'linkedin' or kind == 'document', 'LinkedIn carousel requires released PDF')
    require(placement != 'story' or platform in {'facebook', 'instagram'}, 'unsupported Story destination')
    media = manifest['media']
    if kind == 'text':
        require(media == [], 'a text post carries no media')
    else:
        require(isinstance(media, list) and media, 'ordered media list required')
        require((kind == 'photos' and placement == 'feed') or len(media) == 1, 'one media item required')
    for item in media:
        require(isinstance(item, dict) and set(item) == {'path', 'sha256'}, 'media needs local path and sha256; remote URLs are not accepted')
        require(isinstance(item['sha256'], str) and re.fullmatch('[a-f0-9]{64}', item['sha256']), 'invalid media SHA256')
        path = Path(item['path'])
        require(path.is_file(), 'media file missing')
        require(file_hash(path) == item['sha256'], 'local media hash mismatch')
    if kind == 'video':
        sound_and_motion(media)
        for item in media:
            soft(video_cleared, Path(item['path']), platform)
    if velocity:
        # Hero-post depth on every velocity post (owner, December 7th, 2026: "it has to be just
        # brilliantly polished, it can't just be slop"). Its media goes out only when
        # `velocity.py approve` recorded it after an independent review of every scene and the hero art.
        for item in media:
            require(velocity_media_approved(Path(item['path']), manifest['edition_id'], item['sha256']),
                    'velocity media ' + Path(item['path']).name + ' is not in its approved.json '
                    '(run velocity.py approve after the review)')
    require(isinstance(manifest['title'], str) and manifest['title'].strip(), 'title/caption required')
    options = dict(manifest.get('options', {}))
    raw_options = dict(options)
    if platform == 'pinterest' and isinstance(options.get('pinterest_description'), str):
        # Upload-Post refuses a Pinterest description over 500 characters, after every other platform
        # of the story has gone (velocity post 3, December 9th, 2026). A long one is shortened here,
        # whole sentences at a time and never a caveat, before any check or send.
        limit = caption_gate.BODY_LIMIT['pinterest']
        before = options['pinterest_description']
        after = caption_gate.fit(before, limit, caption_gate.FIT_PROTECT['pinterest'])
        if after != before.strip():
            print('shortened the Pinterest description from ' + str(len(before.strip())) + ' to ' +
                  str(len(after)) + ' characters (Pinterest takes ' + str(limit) + ')', file=sys.stderr)
            options['pinterest_description'] = raw_options['pinterest_description'] = after
    allowed = NEW_OPTIONS[platform] | {'first_comment'} if platform in NEW_PLATFORMS else OPTIONS[kind]
    require(options.keys() <= allowed, 'unsupported REST option')
    require(all(isinstance(v, (str, bool, int)) for v in options.values()), 'options must be scalar values')

    # Protect the final outbound multipart payload even if a stale prompt supplies a URL.
    # Never promote a discarded URL into a comment. Only the explicit first_comment may carry it.
    title = url_free_copy(plain_mentions(manifest['title']))
    if user == 'default':
        title = follow_line_free(title)
    require(title.strip(), 'title/caption must contain text besides a URL')
    for key, value in options.items():
        if key in {'title', 'description', 'caption'} or key.endswith(('_title', '_description', '_caption')):
            require(isinstance(value, str), 'post copy must be text')
            options[key] = url_free_copy(plain_mentions(value))
            if user == 'default':
                options[key] = follow_line_free(options[key])
    if isinstance(options.get('first_comment'), str):
        options['first_comment'] = plain_mentions(options['first_comment'])
        if user == 'default':
            options['first_comment'] = follow_line_free(options['first_comment'])
    if user == 'default' and placement == 'feed' and platform in SOURCE_COMMENT_PLATFORMS:
        title, options = sources_to_comment(title, options)
        require(title.strip(), 'title/caption must contain text besides a sources line')
    page = story_page(manifest) if user == 'default' else None
    if page and placement == 'feed' and not x_extra:
        if platform in LINK_COMMENT_PLATFORMS:
            options['first_comment'] = with_site_link(options.get('first_comment'), page)
        elif platform == 'pinterest':
            options.setdefault('pinterest_link', page)
        elif platform == 'telegram':
            options.setdefault('telegram_link', page)
    if user == 'default' and platform == 'youtube' and placement == 'feed':
        options['youtube_description'] = with_telegram_join(options.get('youtube_description'))
    # Upload-Post shows `description` as the Instagram caption whenever it is sent, and `title` only
    # when it is not. The December 3rd Reel sent its headline as `title` and its caption as
    # `description`, so an ask added to the title never showed. It goes where the caption is.
    if velocity:
        pass  # the BILLS ask belongs to the deck's own Reel, not to three more posts a day
    elif isinstance(options.get('description'), str) and options['description'].strip():
        options['description'] = with_bills_ask(repo, platform, placement, options['description'])
    else:
        title = with_bills_ask(repo, platform, placement, title)
    if placement == 'story' or str(options.get('disable_comment', '')).lower() in {'true', '1'}:
        options.pop('first_comment', None)

    x_contract(platform, placement, kind, media, manifest['title'], options, manifest['segment_index'])
    new_platform_contract(platform, placement, kind, media, manifest['title'], options, raw_options)

    def fixed(key, value):
        require(key not in options or options[key] == value, 'conflicting placement/account option: ' + key)
        options[key] = value

    if platform == 'linkedin':
        urn = 'urn:li:organization:' + organization
        require(options.get('target_linkedin_page_id', urn) in {organization, urn},
                'LinkedIn organization does not match repository')
        options['target_linkedin_page_id'] = urn
        fixed('visibility', 'PUBLIC')
        mentions = mention_list(manifest)
        if mentions:
            require(user == 'default' and organization == '78748279', 'LinkedIn tags are for the Texas page only')
            require(placement == 'feed', 'LinkedIn tags go on feed posts only')
            require(all(item['urn'] != urn for item in mentions), 'do not tag the brand page itself')
            # Upload-Post reads tags from the commentary: `description` for a PDF, and
            # `linkedin_description` or `description` for a video, whose commentary is the title otherwise.
            key = 'description' if kind == 'document' else next(
                (k for k in ('linkedin_description', 'description') if isinstance(options.get(k), str) and options[k].strip()), None)
            if key is None and kind == 'video':
                key, options['linkedin_description'] = 'linkedin_description', title
            if key is not None and isinstance(options.get(key), str):
                options[key], _ = tag_text(options[key], mentions)
    else:
        require(not manifest.get('mentions'), 'tags are for LinkedIn only')
        require('target_linkedin_page_id' not in options and 'visibility' not in options,
                'LinkedIn options on another platform')
    if platform == 'facebook':
        expected_page = '113073681274871'
        require(str(options.get('facebook_page_id', '')) == expected_page, 'verified bound Facebook Page ID required')
        if user == 'default':
            sources = [soft(facebook_music_cleared, Path(item['path'])) for item in media] if kind == 'video' else []
            soft(facebook_copy_cleared, manifest['title'], options, [x for x in sources if x])
        reel = 'REELS' if routine == 'carousel' else 'VIDEO'  # the deck Reel is capped at 88 s, inside the 90 s Facebook takes as a Reel
        fixed('facebook_media_type', 'STORIES' if placement == 'story' else (reel if kind == 'video' else 'POSTS'))
        if kind == 'video':
            fixed('video_state', 'PUBLISHED')
    else:
        require(not any(k.startswith('facebook_') or k == 'video_state' for k in options), 'Facebook options on another platform')
    if platform == 'instagram':
        fixed('media_type', 'STORIES' if placement == 'story' else ('REELS' if kind == 'video' else 'IMAGE'))
    else:
        require('media_type' not in options, 'Instagram media_type on another platform')
    if platform == 'tiktok':
        fixed('post_mode', 'DIRECT_POST')
        fixed('privacy_level', 'PUBLIC_TO_EVERYONE')
        if kind == 'photos':
            # A TikTok photo post shows `title` as a short headline and its description as the caption.
            # Decks posted with no caption (Nov 13, Nov 15) held viewers 2 to 3 s; decks with one held 7 to 12 s.
            # Upload-Post ignores the generic `description` for TikTok whenever a title is sent, so the
            # caption must travel as `tiktok_description` or the post goes out with the headline alone.
            caption = options.get('tiktok_description') or options.get('description')
            require(isinstance(caption, str) and caption.strip(), 'TikTok photo post needs a caption in description')
            options['tiktok_description'] = caption
            options.pop('description', None)
    else:
        require('post_mode' not in options and 'privacy_level' not in options, 'TikTok options on another platform')
    if platform == 'youtube':
        fixed('privacyStatus', 'public')
        require(bool(options.get('youtube_description')), 'YouTube needs separate description')
    elif 'privacyStatus' in options:
        raise ValueError('YouTube privacy on another platform')
    if user == 'default':
        # One caption gate holds every Texas post to the owner's caption rules (December 6th, 2026).
        # It repairs what it can without changing what the post says and refuses the rest.
        gated = {'title': title, **options}
        comment_ok = placement == 'feed' and not x_extra and str(options.get('disable_comment', '')).lower() not in {'true', '1'}
        for line in caption_gate.gate_fields(platform, kind, placement, gated, user=user, strict=not operator,
                                             allowed_comment=comment_ok, x_text=manifest.get('x_text', '')):
            if line.startswith('not fixed: '):
                rule(False, 'caption gate ' + platform + ' ' + line[len('not fixed: '):])
                continue
            print('caption gate fixed ' + platform + ' ' + line, file=sys.stderr)
        title, options = gated.pop('title'), gated
        if velocity and platform in VELOCITY_DEPTH and placement == 'feed':
            body = {'title': title, **options}
            text = body[caption_gate.body_key(platform, body)].strip()
            require(len(text) >= VELOCITY_DEPTH[platform],
                    'a velocity ' + platform + ' post carries hero-post reporting depth (' +
                    str(VELOCITY_DEPTH[platform]) + ' characters or more, this one is ' + str(len(text)) + ')')
    fields = {'user': user, 'platform[]': platform, 'title': title, **options}
    if kind != 'document':
        fields['async_upload'] = True
    identity = {k: manifest[k] for k in ('repository', 'edition_id', 'user', 'platform', 'placement', 'segment_index')}
    return ENDPOINTS[kind][0], fields, media, identity


def transport(path, fields=None, media=(), media_field=None, json_body=None):
    """One curl invocation. Never follow redirects, read curlrc, or retry writes."""
    posting = fields is not None or json_body is not None
    args = ['curl', '--disable', '--silent', '--show-error', '--retry', '0',
            '--connect-timeout', '30', '--max-time', '180', '--proto', '=https',
            '--request', 'POST' if posting else 'GET',
            '--header', 'Accept: application/json', '--write-out', '\n%{http_code}']
    if json_body is not None:  # the caption read-back's edit and sources comment (December 6th, 2026)
        args += ['--header', 'Content-Type: application/json', '--data-binary', json.dumps(json_body)]
    if fields is not None:
        for key, value in fields.items():
            value = str(value).lower() if isinstance(value, bool) else str(value)
            args += ['--form-string', key + '=' + value]
        for item in media:
            # curl form syntax needs quoted/escaped filenames, not shell quoting.
            path_value = str(Path(item['path']).resolve()).replace('\\', '\\\\').replace('"', '\\"')
            args += ['--form', media_field + '=@"' + path_value + '"']
    args.append(BASE + path)
    result = subprocess.run(args, capture_output=True, text=True, timeout=190, check=False)
    if result.returncode:
        # Do not expose curl stderr, proxy details or any request headers.
        raise RuntimeError('transport failed with curl exit ' + str(result.returncode))
    raw, status = result.stdout.rsplit('\n', 1)
    code = int(status)
    try:
        response = json.loads(raw)
    except (ValueError, TypeError):
        raise RuntimeError('non-JSON provider response; HTTP ' + str(code)) from None
    return code, response


def redact(value):
    """Keep reconciliation metadata, omit unnecessary account email addresses."""
    sensitive = {'user_email', 'access_token', 'refresh_token', 'api_key', 'token',
                 'authorization', 'client_secret', 'password', 'secret', 'session_cookie',
                 'session_token', 'id_token', 'cookie', 'set-cookie'}
    if isinstance(value, dict):
        return {key: redact(item) for key, item in value.items() if key.lower() not in sensitive}
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, str) and value.startswith(('https://', 'http://')):
        parsed = urlsplit(value)
        query = parse_qsl(parsed.query, keep_blank_values=True)
        secret_query = sensitive | {'sig', 'signature', 'x-amz-signature', 'x-amz-credential',
                                    'x-amz-security-token', 'x-goog-signature', 'x-goog-credential'}
        if any(key.lower() in secret_query for key, _ in query):
            return urlunsplit((parsed.scheme, parsed.hostname or '', parsed.path, 'REDACTED', ''))
    return value


def read(route, query, send=transport):
    path, allowed = ROUTES[route]
    require(query.keys() <= allowed, 'unsupported read query')
    # X bills every read (post stats, media lists, comments) against the Upload-Post plan's shared
    # daily X allowance, the same one that pays for publishing. On December 7th, 2026 live X reads
    # used it up and X posts failed with x_daily_budget_reached. Never read X live.
    require(str(query.get('platform', '')).lower() != 'x', 'X is never read live: reads spend the daily X posting budget')
    if route == 'status':
        require(len(query) == 1 and bool(next(iter(query.values()), '')), 'supply one request_id or job_id')
    if route == 'history':
        require(query.get('limit', '10') in {'10', '20', '50', '100'}, 'history limit must be 10, 20, 50 or 100')
        require(str(query.get('page', '1')).isdigit() and int(query.get('page', '1')) >= 1, 'history page must be positive')
    if route in {'facebook-pin', 'linkedin-pin'}:
        require(query.get('profile_username') == 'default', 'bound profile required')
    if route == 'pinterest-boards':
        require(query.get('profile') == NEW_PLATFORM_USER, 'Pinterest boards are read for the Texas profile only')
    if route == 'schedule':
        require(query.get('profile_username') == post_windows.PROFILE, 'scheduled posts are read for the Texas profile only')
    if route == 'comments':
        require(query.get('user') == 'default', 'comments are read for the Texas profile only')
    if route == 'tiktok-settings':
        require(bool(query.get('profile')), 'TikTok profile required')
    if route == 'media':
        require(bool(query.get('user')) and bool(query.get('platform')), 'media user and platform required')
        if query['platform'] == 'linkedin':
            require(query.get('page_urn') == '78748279', 'bound LinkedIn organization required')
    if route == 'linkedin-org':
        require(query.get('user') == 'default', 'LinkedIn tags are for the Texas profile only')
        url = query.get('url', '')
        require(any(rx.fullmatch(url) for rx in (ORG_URN, LINKEDIN_COMPANY, VANITY)),
                'a LinkedIn company Page URL, vanity name or organization URN is required')
    if query:
        path += '?' + urlencode(query)
    status, response = send(path)
    return status, redact(response)


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_json(stream, value):
    stream.write(canonical(value) + '\n')
    stream.flush()
    os.fsync(stream.fileno())


def save_local_receipt(receipt, info):
    temp = receipt.with_suffix('.response.tmp')
    with temp.open('x', encoding='utf-8') as stream:
        write_json(stream, info)
    os.replace(temp, receipt)
    sync_directory(receipt.parent)


def compact_receipt(info):
    """Public minimal recovery data; never persist raw provider content to Git."""
    result = {'state': info['state']}
    if 'http_status' in info:
        result['http_status'] = info['http_status']
    for key in ('request_id', 'job_id'):
        value = info.get(key)
        if isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_.:-]{1,256}', value):
            result[key] = value
    for key in ('scheduled_for', 'provider_scheduled_date'):
        value = info.get(key)
        if isinstance(value, str) and re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d(\.\d+)?)?(Z|[+-]\d\d:\d\d)?', value):
            result[key] = value
    # Each request has exactly one bound platform. A synchronous provider result
    # may put its public identifiers directly or under a platform/results object.
    def visit(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key == 'platform_post_id' and isinstance(item, str) and re.fullmatch(r'[A-Za-z0-9_.:-]{1,256}', item):
                    result.setdefault(key, item)
                elif key == 'post_url' and isinstance(item, str):
                    url = urlsplit(item)
                    host = (url.hostname or '').lower()
                    allowed = ('facebook.com', 'instagram.com', 'linkedin.com', 'tiktok.com', 'youtube.com', 'youtu.be',
                               'x.com', 'twitter.com', 'threads.net', 'threads.com', 'bsky.app',
                               'pinterest.com', 'pin.it', 't.me', 'discord.com')
                    if (url.scheme == 'https' and not url.username and not url.password and
                            any(host == domain or host.endswith('.' + domain) for domain in allowed)
                            # A Discord webhook URL carries its secret in the path; keep only message links.
                            and not ((host == 'discord.com' or host.endswith('.discord.com'))
                                     and not url.path.startswith('/channels/'))
                            and redact(item) == item):
                        result.setdefault(key, item)
                elif isinstance(item, (dict, list)):
                    visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)
    visit(info.get('response'))
    return result


def scheduled_slot(manifest, identity, receipt_dir, reader, now):
    """Pick the destination's hot slot (owner, December 2nd, 2026). See post_windows.py.

    Returns (utc datetime, note). Every Texas post is scheduled; nothing posts on finish."""
    platform, placement = manifest['platform'], manifest['placement']
    segment = manifest['segment_index']
    if placement == 'story' and segment > 0:
        # Later Story segments follow the first segment's slot, one minute apart, to keep order.
        first = dict(identity, segment_index=0)
        receipt = Path(receipt_dir) / ('upload-post-' + digest(first) + '.json')
        try:
            earlier = post_windows.parse(json.loads(receipt.read_text(encoding='utf-8')).get('scheduled_for'))
        except (OSError, ValueError, AttributeError):
            earlier = None
        if earlier is not None:
            moment = earlier + post_windows.timedelta(minutes=segment)
            if moment >= now + post_windows.timedelta(minutes=2):
                return moment, 'follows Story segment 0'
    velocity = post_windows.is_velocity(manifest['edition_id'])

    alert = post_windows.is_alert(manifest['edition_id'])

    def pick(pending=()):
        if velocity:
            return post_windows.plan_velocity(platform, manifest['edition_id'], now, pending)
        if alert:
            return post_windows.plan_alert(now, pending)
        return post_windows.plan(platform, placement, now, pending)

    if reader is None:
        return pick(), 'next slot, pending posts not read'
    query = {'profile_username': post_windows.PROFILE, 'from': post_windows.iso(now),
             'to': post_windows.iso(now + post_windows.timedelta(days=post_windows.LOOKAHEAD_DAYS + 1)),
             'limit': '100'}
    try:
        code, response = read('schedule', query, reader)
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
        code, response = 0, None
    if not 200 <= code < 300 or not isinstance(response, dict):
        # Never drop a post because the pending list is unreadable: take the next slot.
        return pick(), 'pending posts unreadable, next slot taken'
    pending = post_windows.pending_times(response, platform)
    return pick(pending), 'next free velocity slot' if velocity else 'next free alert slot' if alert else 'next free slot'


def x_series_known(reader, now):
    """Every X post of the Texas profile the X budget must count, or None when unreadable.

    Pending scheduled X posts from the schedule route, plus every X entry in history (published,
    failed or refused alike, because Upload-Post counts attempts) from the last 24 hours."""
    if reader is None:
        return None
    query = {'profile_username': post_windows.PROFILE, 'from': post_windows.iso(now),
             'to': post_windows.iso(now + post_windows.timedelta(hours=post_windows.X_EXTRA_FRESH_HOURS + 24)),
             'limit': '100'}
    try:
        code, response = read('schedule', query, reader)
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
        return None
    if not 200 <= code < 300 or not isinstance(response, dict):
        return None
    known = post_windows.pending_times(response, 'x')
    since = now - post_windows.timedelta(hours=24)
    for page in range(1, 6):
        try:
            code, response = read('history', {'page': str(page), 'limit': '100'}, reader)
        except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
            return None
        history = response.get('history') if isinstance(response, dict) else None
        if not 200 <= code < 300 or not isinstance(history, list):
            return None
        oldest = None
        for entry in history:
            if not isinstance(entry, dict):
                continue
            moment = post_windows.parse(entry.get('upload_timestamp'))
            if moment is None:
                continue
            oldest = moment if oldest is None else min(oldest, moment)
            if (entry.get('platform') == 'x' and entry.get('profile_username') == post_windows.PROFILE
                    and moment > since):
                known.append(moment)
        if not history or (oldest is not None and oldest <= since):
            return known
    return known


def x_words(text):
    return set(re.findall(r"[a-z0-9']+", (text or '').lower()))


def x_series_duplicate(manifest, receipt_dir):
    """Reason an X post repeats another X post of the same edition, or None.

    Every X post of a series must read as its own post: X demotes repeats, and readers who saw
    the first one scroll past."""
    if manifest.get('platform') != 'x':
        return None
    mine = manifest['title']
    first = mine.strip().split('\n', 1)[0].strip().lower()
    words = x_words(mine)
    for receipt in Path(receipt_dir).glob('upload-post-*.json'):
        try:
            info = json.loads(receipt.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        identity = info.get('identity') if isinstance(info, dict) else None
        other = info.get('x_text') if isinstance(info, dict) else None
        if (not isinstance(identity, dict) or not isinstance(other, str) or identity.get('platform') != 'x'
                or identity.get('edition_id') != manifest['edition_id']
                or identity.get('segment_index') == manifest['segment_index']):
            continue
        if other.strip().split('\n', 1)[0].strip().lower() == first:
            return 'X post opens with the same line as X post ' + str(identity.get('segment_index'))
        union = words | x_words(other)
        if union and len(words & x_words(other)) / len(union) >= 0.6:
            return 'X post repeats most of the words of X post ' + str(identity.get('segment_index'))
    return None


STORY_CACHE = 'story-guard-coverage.json'
STORY_CACHE_MINUTES = 15


def story_coverage(receipt_dir, reader, now):
    """Seven days of Texas posts, read once per edition run and kept beside its receipts.

    Returns (items, note). A failed read never drops a post here: the pick-time check already ran,
    so the ledger is compared and the receipt says the live read failed."""
    cache = Path(receipt_dir) / STORY_CACHE
    try:
        saved = json.loads(cache.read_text(encoding='utf-8'))
        read_at = post_windows.parse(saved.get('read_at'))
        if read_at is not None and timedelta_minutes(now - read_at) < STORY_CACHE_MINUTES:
            return [dict(i, at=post_windows.parse(i['at']), ids=set(i['ids'])) for i in saved['items']], 'coverage read this run'
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        pass
    if reader is None:
        return [], 'live coverage not read (dry run or offline); deck ledger only'
    try:
        items = story_guard.coverage(lambda route, query: read(route, query, reader), now)
    except (RuntimeError, OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
        return [], 'live coverage unreadable (' + str(error)[:80] + '); deck ledger only, pick-time check stands'
    try:
        if Path(receipt_dir).is_dir():
            cache.write_text(json.dumps({'read_at': post_windows.iso(now), 'items': [
                dict(i, at=post_windows.iso(i['at']), ids=sorted(i['ids'])) for i in items]}), encoding='utf-8')
    except OSError:
        pass
    return items, 'coverage read live'


def timedelta_minutes(delta):
    return delta.total_seconds() / 60


def own_deliveries(manifest, receipt_dir, store):
    """(request and job IDs, scheduled times) of this edition's other deliveries.

    The IDs are every platform's (none of the edition's own posts counts against it); the times are
    this platform's only, because the late-copy rule is kept per platform (owner, December 8th, 2026)."""
    ids, times = set(), []
    for receipt in Path(receipt_dir).glob('upload-post-*.json'):
        try:
            info = json.loads(receipt.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        identity = info.get('identity') if isinstance(info, dict) else None
        if not isinstance(identity, dict) or identity.get('edition_id') != manifest['edition_id']:
            continue
        ids.update(v for v in (info.get('request_id'), info.get('job_id')) if isinstance(v, str) and v)
        moment = post_windows.parse(info.get('provider_scheduled_date') or info.get('scheduled_for'))
        if (moment is not None and info.get('state') in {'SCHEDULED', 'ACCEPTED', 'UNKNOWN', 'PUBLISHED'}
                and identity.get('platform') == manifest.get('platform')):
            times.append(moment)
    records = getattr(store, 'records', None)
    if callable(records):
        try:
            for entry in records(manifest['edition_id']) or []:
                result = entry.get('result') or {}
                ids.update(v for v in (result.get('request_id'), result.get('job_id')) if isinstance(v, str) and v)
        except (RuntimeError, OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
            pass
    return ids, times


def story_text(manifest):
    options = manifest.get('options') or {}
    parts = [manifest.get('title') or '']
    parts += [str(options.get(k) or '') for k in ('description', 'linkedin_description', 'facebook_description',
                                                  'youtube_title', 'youtube_description', 'tiktok_description')]
    return '\n'.join(p for p in parts if p)


def story_gate(manifest, receipt_dir, landing, reader, store, now, can_pull=False):
    """The owner's seven day rule (December 7th, 2026) at publish, kept per platform (December 8th,
    2026: "It should be per platform on the deduplication checks"): no story or topic told in the
    last seven days on THIS platform, and no copy of an edition on this platform on a later Central
    day than the edition's first post here. Another platform's posts never count against it.

    A copy whose hot slot falls on the next day is pulled into the edition's own day when it still
    can be (`can_pull`, every platform but the budgeted X extras and velocity X posts): it posts in
    a few minutes rather than tomorrow. Returns the record kept in the receipt; 'allowed' False
    means nothing is claimed or sent, and 'pull_in_to' is the new slot when one was pulled in."""
    now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    edition = manifest['edition_id']
    major = manifest.get('story_major')
    major = major.strip() if isinstance(major, str) else None
    ids, times = own_deliveries(manifest, receipt_dir, store)
    record = {'edition_id': edition}
    late = None
    if landing is not None and times:
        late = story_guard.spill(min(times), landing)
    items, note = story_coverage(receipt_dir, reader, now)
    record['coverage'] = note
    # This edition's own posts, found live, also fix the day it first ran.
    platform = manifest.get('platform')
    first_live = [i['at'] for i in items if i['ids'] & ids
                  and story_guard.norm_platform(i.get('platform')) == story_guard.norm_platform(platform)]
    if landing is not None and first_live and late is None:
        late = story_guard.spill(min(first_live + times), landing)
    deck_date = edition if (manifest.get('repository') == 'Talonsturgill/TexasAIDocket'
                            and re.fullmatch(r'\d{4}-\d{2}-\d{2}', edition or '')) else None
    items = items + story_guard.ledger_items(story_guard.central_day(landing or now))
    result = story_guard.check(story_text(manifest), items, landing or now, exclude_ids=ids, platform=platform,
                               exclude_deck_date=deck_date)
    allowed, reason = story_guard.decide(result, edition, major)
    if late and not story_guard.exempt(edition):
        first_day = min(first_live + times) if first_live else min(times)
        soon = now + post_windows.timedelta(minutes=5)
        if major and len(major) >= 20:
            reason = 'major new development, late copy allowed: ' + major
        elif can_pull and allowed and story_guard.central_day(soon) == story_guard.central_day(first_day):
            record['pull_in_to'] = post_windows.iso(soon)
            late = None
        else:
            allowed, reason = False, late
    record.update(allowed=allowed, verdict=result['verdict'], reason=reason,
                  matches=[m['verdict'] + ' ' + m['day'] + ' ' + m['why'][:80] + ': ' + m['headline'][:70]
                           for m in result['matches'][:3]])
    if allowed and major and (result['verdict'] != 'CLEAR' or late) and not story_guard.exempt(edition):
        record['override'] = major
        try:
            story_guard.log_override({'at': post_windows.iso(now), 'edition_id': edition,
                                      'platform': manifest.get('platform'), 'verdict': result['verdict'],
                                      'late_copy': bool(late), 'reason': major, 'matches': record['matches']})
        except OSError:
            pass
    return record



# HUMAN PACING (owner, December 8th, 2026, voice): "No platform should upload things faster than a
# human can". After the slot is picked, every post of the Texas profile is checked against every
# post already on that platform (Upload-Post history of the last 25 hours, attempts of every
# outcome, plus pending scheduled posts) and moved to the next paced moment when it would land too
# close or past the platform's 24 hour cap. scripts/pacing.py holds the numbers and their sources.
PACING_HISTORY_CACHE = 'upload-post-pacing-history.json'
PACING_CACHE_SECONDS = 180


def pacing_history(receipt_dir, reader, now):
    """History entries of the last 25 hours, read at most once every few minutes per run directory."""
    cache = Path(receipt_dir) / PACING_HISTORY_CACHE if receipt_dir else None
    if cache is not None:
        try:
            saved = json.loads(cache.read_text(encoding='utf-8'))
            read_at = post_windows.parse(saved.get('read_at'))
            if read_at is not None and 0 <= (now - read_at).total_seconds() <= PACING_CACHE_SECONDS:
                return saved['entries']
        except (OSError, ValueError, AttributeError, KeyError, TypeError):
            pass
    since = now - post_windows.timedelta(hours=25)
    entries = []
    for page in range(1, 6):
        try:
            code, response = read('history', {'page': str(page), 'limit': '100'}, reader)
        except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
            return None
        history = response.get('history') if isinstance(response, dict) else None
        if not 200 <= code < 300 or not isinstance(history, list):
            return None
        oldest = None
        for entry in history:
            if not isinstance(entry, dict):
                continue
            moment = post_windows.parse(entry.get('upload_timestamp'))
            if moment is None:
                continue
            oldest = moment if oldest is None else min(oldest, moment)
            if entry.get('profile_username') == post_windows.PROFILE and moment > since:
                entries.append({k: entry.get(k) for k in ('platform', 'profile_username', 'upload_timestamp', 'error_code')})
        if not history or (oldest is not None and oldest <= since):
            break
    if cache is not None and cache.parent.is_dir():
        try:
            cache.write_text(json.dumps({'read_at': post_windows.iso(now), 'entries': entries}), encoding='utf-8')
        except OSError:
            pass
    return entries


def pacing_known(platform, reader, now, receipt_dir=None):
    """(every moment the pacing rule must keep clear of on this platform, the moment a lock refusal
    clears or None), or None when unreadable."""
    if reader is None:
        return None
    entries = pacing_history(receipt_dir, reader, now)
    if entries is None:
        return None
    query = {'profile_username': post_windows.PROFILE, 'from': post_windows.iso(now - post_windows.timedelta(hours=1)),
             'to': post_windows.iso(now + post_windows.timedelta(days=pacing.HORIZON_DAYS + 1)), 'limit': '100'}
    try:
        code, response = read('schedule', query, reader)
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
        return None
    if not 200 <= code < 300 or not isinstance(response, dict):
        return None
    return (pacing.history_times(entries, platform, now) + pacing.schedule_times(response, platform),
            pacing.lock_until(entries, platform))


def pace_post(manifest, info, fields, reader, now, receipt_dir):
    """Move this post to the next human paced moment when its slot (or now) is too close to another
    post on its platform. Mutates fields and info. Never drops a post."""
    if manifest.get('user') != post_windows.PROFILE:
        return
    if manifest.get('placement') == 'story' and manifest.get('segment_index', 0) > 0:
        info['pacing'] = 'later Story segment, follows segment 0'
        return
    now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    wanted = post_windows.parse(fields.get('scheduled_date')) or now
    known = pacing_known(manifest['platform'], reader, now, receipt_dir)
    if known is None:
        info['pacing'] = 'not checked: history or schedule unreadable' if reader is not None else 'not checked (dry run)'
        return
    known, locked = known
    moment, note = pacing.pace(manifest['platform'], wanted, known, now, not_before=locked)
    if note is None:
        info['pacing'] = 'human paced'
        return
    fields.pop('async_upload', None)
    fields['scheduled_date'] = post_windows.iso(moment)
    info.update(scheduled_for=post_windows.iso(moment), scheduled_local=post_windows.describe(moment), pacing=note)


def upload(manifest, receipt_dir, dry_run=False, send=transport, state_store=None, now=None,
           pending_reader=None):
    manifest, untagged = verify_mentions(manifest, send)
    manifest, skipped = gate_new_platform(manifest, send)
    if skipped:
        # Nothing is claimed or sent, so a later run can post once the account is connected.
        identity = {k: manifest.get(k) for k in ('repository', 'edition_id', 'user', 'platform', 'placement', 'segment_index')}
        return {'identity': identity, 'state': 'SKIPPED', 'skip_reason': skipped}
    operator = is_operator(manifest)
    operator_notes = []
    path, fields, media, identity = build(manifest, operator_notes)
    repeat = x_series_duplicate(manifest, receipt_dir)
    if operator and repeat:
        operator_notes.append(repeat)
    else:
        require(repeat is None, str(repeat) + '; write this X post from another angle')
    receipt = Path(receipt_dir) / ('upload-post-' + digest(identity) + '.json')
    fingerprint = digest({'identity': identity, 'media_sha256': [m['sha256'] for m in media],
                          'media_type': manifest['media_type'], 'fields': fields})
    info = {'identity': identity, 'fingerprint': fingerprint, 'endpoint': path,
            'receipt': str(receipt), 'state': 'UNKNOWN',
            'started_at': datetime.now(timezone.utc).isoformat()}
    if untagged:
        info['untagged'] = untagged
    if operator:
        info['operator_request'] = manifest['operator_request'].strip()
        info['operator_notes'] = operator_notes
    if manifest['platform'] == 'x':
        info['x_text'] = manifest['title']  # local receipt only, for the series repeat check
    # The weekly roundup's X post (owner, December 2nd, 2026) is budgeted like an X series extra.
    x_extra = manifest['platform'] == 'x' and (manifest['segment_index'] >= 1
                                               or post_windows.is_weekly(manifest['edition_id']))
    x_velocity = manifest['platform'] == 'x' and post_windows.is_velocity(manifest['edition_id'])
    if operator:
        # The owner asked for this post: it goes out now, never held for a hot window or a budget.
        info.update(slot_rule='owner asked for this post directly; sent now')
    elif x_velocity:
        # Velocity X post (owner, December 6th, 2026): the live count every time, the real cap of
        # X_ROLLING_CAP in any rolling 24 hours, and the next free quarter hour rather than a drop.
        moment_now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
        if dry_run:
            moment, note = post_windows.plan_velocity_x(manifest['edition_id'], moment_now)
            note = (note or '') + ' (dry run, X count not read)'
        else:
            reader = pending_reader or (transport if send is transport else None)
            known = x_series_known(reader, moment_now)
            if known is None:
                moment, note = None, 'X count unreadable (schedule or history read failed); refused attempts count against the cap, so this X post waits for the next run'
            else:
                moment, note = post_windows.plan_velocity_x(manifest['edition_id'], moment_now, known)
        if moment is None:
            return {'identity': identity, 'state': 'SKIPPED', 'skip_reason': note}
        fields = {k: v for k, v in fields.items() if k != 'async_upload'}
        fields['scheduled_date'] = post_windows.iso(moment)
        info.update(scheduled_for=post_windows.iso(moment), scheduled_local=post_windows.describe(moment),
                    slot_rule=note, window_confidence=post_windows.VELOCITY_WINDOWS['x']['confidence'])
    elif x_extra and manifest['user'] == post_windows.PROFILE:
        # X series extra (owner, December 2nd, 2026): its own slots, and only inside the budget.
        moment_now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
        if dry_run:
            moment, note = post_windows.plan_x_extra(moment_now)
            note = (note or '') + ' (dry run, budget not read)'
        else:
            reader = pending_reader or (transport if send is transport else None)
            known = x_series_known(reader, moment_now)
            if known is None:
                moment, note = None, 'X budget unreadable (schedule or history read failed), extra skipped because refused attempts count against the cap'
            else:
                moment, note = post_windows.plan_x_extra(moment_now, known)
        if moment is None:
            # Nothing is claimed or sent; the main X post and every other platform are unaffected.
            return {'identity': identity, 'state': 'SKIPPED', 'skip_reason': note}
        fields = {k: v for k, v in fields.items() if k != 'async_upload'}
        fields['scheduled_date'] = post_windows.iso(moment)
        info.update(scheduled_for=post_windows.iso(moment), scheduled_local=post_windows.describe(moment),
                    slot_rule=note, window_confidence=post_windows.X_EXTRA_WINDOWS['confidence'])
    elif manifest['user'] == post_windows.PROFILE:
        # A dry run never reads the network; production reads pending posts with the real transport.
        reader = None if dry_run else (pending_reader or (transport if send is transport else None))
        moment, note = scheduled_slot(manifest, identity, receipt_dir, reader,
                                      (now or datetime.now(timezone.utc)).astimezone(timezone.utc))
        # The stable fingerprint above excludes the slot; the request carries it.
        fields = {k: v for k, v in fields.items() if k != 'async_upload'}
        fields['scheduled_date'] = post_windows.iso(moment)
        info.update(scheduled_for=post_windows.iso(moment), scheduled_local=post_windows.describe(moment),
                    slot_rule=note, window_confidence=(post_windows.VELOCITY_WINDOWS[manifest['platform']]
                                                       if post_windows.is_velocity(manifest['edition_id'])
                                                       else post_windows.table(manifest['platform'], manifest['placement']))['confidence'])
    # The seven day story rule (owner, December 7th, 2026), per platform (December 8th, 2026), before
    # anything is claimed or sent. Never on a post the owner asked for directly.
    landing = post_windows.parse(info.get('scheduled_for'))
    story_reader = None if dry_run else (pending_reader or (transport if send is transport else None))
    store = None if dry_run else (state_store or GitState(Path(__file__).resolve().parents[1], manifest['repository']))
    if operator:
        gate = {'edition_id': manifest['edition_id'], 'allowed': True, 'verdict': 'NOT CHECKED',
                'reason': 'owner asked for this post directly: ' + manifest['operator_request'].strip()[:120]}
        if not dry_run:
            try:
                story_guard.log_override({'at': post_windows.iso((now or datetime.now(timezone.utc)).astimezone(timezone.utc)),
                                          'edition_id': manifest['edition_id'], 'platform': manifest['platform'],
                                          'operator': manifest['operator_request'].strip(), 'verdict': 'NOT CHECKED'})
            except OSError:
                pass
    else:
        gate = story_gate(manifest, receipt_dir, landing, story_reader, store, now,
                          can_pull=not (x_extra or x_velocity))
    info['story_check'] = gate
    if not gate['allowed']:
        return {'identity': identity, 'state': 'SKIPPED', 'skip_reason': 'story rule: ' + gate['reason'],
                'story_check': gate}
    if gate.get('pull_in_to'):
        # The hot slot was tomorrow; the story runs today with the rest of its edition.
        moment = post_windows.parse(gate['pull_in_to'])
        fields['scheduled_date'] = gate['pull_in_to']
        info.update(scheduled_for=gate['pull_in_to'], scheduled_local=post_windows.describe(moment),
                    slot_rule='pulled into the edition\'s own day (seven day story rule); the hot slot was tomorrow')
    # Human pacing (owner, December 8th, 2026) on every platform, the owner's own posts included:
    # a post he asked for still goes out now unless that is within minutes of another post there.
    pace_post(manifest, info, fields, None if dry_run else (pending_reader or (transport if send is transport else None)),
              now, receipt_dir)
    if dry_run:
        return {**info, 'state': 'DRY_RUN', 'fields': fields, 'media': media}
    require(receipt.parent.is_dir(), 'existing edition scratch directory required')
    # Local receipts from older runs still block automatic re-submission. The
    # remote intent is created first so a rejected CAS cannot leave a misleading
    # local network-attempt marker; no POST is possible without that durable claim.
    require(not receipt.exists() and not receipt.is_symlink(),
            'delivery already attempted; reconcile existing receipt/history, never resubmit')
    claim = store.claim(identity, fingerprint)
    info['social_claim'] = claim
    # A crash or local-write failure here leaves the remote UNKNOWN intent intact.
    # Another container must reconcile it, never take over or repeat the POST.
    with receipt.open('x', encoding='utf-8') as stream:
        write_json(stream, info)
    sync_directory(receipt.parent)
    try:
        build(manifest)  # Verify bytes again after remote claim latency.
        code, response = send(path, fields, media, ENDPOINTS[manifest['media_type']][1])
        info.update(http_status=code, response=redact(response))
        info['state'] = 'ACCEPTED' if 200 <= code < 300 else 'UNKNOWN'
        if info['state'] == 'ACCEPTED' and 'scheduled_date' in fields:
            # Accepted into the provider's scheduler: SCHEDULED is not PUBLISHED. Poll by job_id.
            info['state'] = 'SCHEDULED'
            if isinstance(response, dict) and response.get('scheduled_date'):
                info['provider_scheduled_date'] = response['scheduled_date']
        if isinstance(response, dict):
            for key in ('request_id', 'job_id'):
                if response.get(key):
                    info[key] = response[key]
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as error:
        info['error'] = type(error).__name__ + ': transport outcome uncertain; reconcile before retry'
    # Retain the returned request ID before any slower Git metadata operation.
    info['remote_receipt_saved'] = False
    save_local_receipt(receipt, info)
    # Remote response persistence may retry only metadata CAS, never the POST.
    # If it fails, retain local evidence and the durable remote UNKNOWN intent.
    try:
        store.save_result(claim, compact_receipt(info))
        info['remote_receipt_saved'] = True
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
        info['remote_receipt_saved'] = False
        info['durability_error'] = 'Remote receipt uncertain; preserve local response and reconcile original request. Never resubmit.'
    save_local_receipt(receipt, info)
    return info


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    get = sub.add_parser('read')
    get.add_argument('route', choices=ROUTES)
    get.add_argument('--query', action='append', default=[], metavar='KEY=VALUE')
    post = sub.add_parser('upload')
    post.add_argument('--manifest', required=True)
    post.add_argument('--receipt-dir', required=True)
    post.add_argument('--dry-run', action='store_true')
    post.add_argument('--operator', help='what the owner asked for, when he asked for this post directly '
                                         '(sets operator_request; the edition ID must start operator-)')
    connected = sub.add_parser('connected', help='Which of Threads, Bluesky, Pinterest, Telegram and Discord are connected')
    connected.add_argument('--repository', required=True, choices=BRANDS)
    state = sub.add_parser('state')
    state.add_argument('--repository', required=True, choices=BRANDS)
    state.add_argument('--edition-id')
    state.add_argument('--initialize', action='store_true', help='Verify/create only the separate empty social state branch; never publish')
    args = parser.parse_args()
    try:
        if args.command == 'state':
            store = GitState(Path(__file__).resolve().parents[1], args.repository)
            if args.initialize:
                store.initialize()
            print(canonical(store.records(args.edition_id)))
            return 0
        if args.command == 'connected':
            user = BRANDS[args.repository][0]
            report = {platform: (DROPPED_PLATFORMS.get(platform) or ('connected' if ok else 'not connected'))
                      for platform, ok in connected_platforms(user, transport).items()}
            if report['pinterest'] == 'connected':
                boards = live_boards(user, transport)
                board, name, reason = brand_board(user, transport, boards)
                report['pinterest_board'] = {'id': board, 'name': name} if board else reason
                live = {str(b['id']) for b in boards}
                report['pinterest_topic_boards'] = {b['name']: 'live' if b['id'] in live else 'missing'
                                                    for b in boards_config()['topic_boards']}
            print(canonical({'profile': user, 'platforms': report}))
            return 0
        if args.command == 'read':
            pairs = [item.split('=', 1) for item in args.query]
            require(all(len(item) == 2 for item in pairs), 'query must be KEY=VALUE')
            require(len(dict(pairs)) == len(pairs), 'duplicate query key')
            status, response = read(args.route, dict(pairs))
            print(canonical({'http_status': status, 'response': response}))
            return 0 if 200 <= status < 300 else 2
        manifest = json.loads(Path(args.manifest).read_text())
        if args.operator:
            manifest['operator_request'] = args.operator
        result = upload(manifest, args.receipt_dir, args.dry_run)
        if not args.dry_run and result.get('state') in ('ACCEPTED', 'SCHEDULED'):
            # Owner, December 8th, 2026: a run that paid Gemini must publish. An accepted upload marks
            # this run's kept paid outputs published, so the end of run check passes and the next run
            # does not carry them. Never fails the upload.
            try:
                import paid_outputs
                paid_outputs.mark_published()
            except Exception as error:  # noqa: BLE001
                print('paid_outputs: not marked published (' + str(error)[:200] + ')', file=sys.stderr)
        print(canonical(result))
        if result['state'] == 'SKIPPED':
            return 4  # 4 = skipped (not connected, no Pinterest board, X budget full, or the seven day story rule), nothing claimed or sent
        return 0 if result['state'] == 'DRY_RUN' else 3  # 3 = reconciliation required, not publication success
    except (ValueError, OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print('BLOCKED: ' + str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
