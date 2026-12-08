#!/usr/bin/env python3
"""Human pacing for every Texas AI Docket upload, on every platform.

Owner, December 8th, 2026 (voice): "no platform should be uploading tons of things within 60
seconds. No platform should upload things faster than a human can, because we don't wanna trip the
wires and show everybody that we're AI channels... we wanna make sure that we're not getting flagged
as AI slop, 'cause we're really not."

What happened. On December 7th, 2026 eight one-off Texas videos reached YouTube in 51 seconds
(21:36:14 to 21:37:05 UTC), on top of three routine uploads that morning: 11 YouTube uploads in nine
hours. The next routine upload, December 8th 12:30 UTC, was refused with
youtube_channel_daily_limit. The same burst hit every platform the one-offs went to (eight posts
inside two minutes on Bluesky, Facebook, Instagram, Pinterest, Telegram and YouTube).

The rule, enforced here for the routines (upload_post_rest.upload) and for one-off posts
(/mnt/project-files/tools/caption_guard.py, which carries an identical copy of this file):
  * GAP_MINUTES: no two posts on the same platform of the Texas profile closer than this. Every post
    counts: published, refused and failed attempts from Upload-Post history, pending scheduled posts,
    and slots a one-off batch has already planned.
  * CAP_24H: at most this many posts in any rolling 24 hours, where a platform has a cap.
  * A post that would break either moves to the next paced moment. It is never dropped and never
    skips a day; a moved post keeps to DAY_HOURS Central unless its own slot was outside them.
  * Story segments after the first are one Story, posted together the way a person posts one, so
    they keep their one minute steps.

Numbers (tunable, read from live history on December 8th, 2026, profile "default", UTC):
  * YouTube CAP_24H 6. The most YouTube uploads in any rolling 24 hours with no burst was 6 (for
    example December 6th 02:07 to 23:30), all accepted. The 24 hours ending at the refusal held 11,
    eight of them one burst. YouTube does not publish the limit, so 6 is the highest count this
    channel has shown to be safe, not a known ceiling. Raise it here once a day at 7 or more passes.
  * YouTube GAP 30 minutes. Routine uploads 30 minutes apart (13:45 and 14:15 on December 6th and
    7th) were accepted every time.
  * The other gaps sit at or under the spacing the hot-window schedule already uses
    (post_windows.SPACING_MINUTES 25, Telegram 3), so routine slots rarely move. LinkedIn's 40 and
    TikTok's 30 keep a company page and a short-video account to a pace a person keeps; X and
    Bluesky are built for volume, so 15. My own reading of platform norms, no platform publishes
    these numbers.
"""
from datetime import datetime, time, timedelta, timezone

PROFILE = 'default'
GAP_MINUTES = {
    'youtube': 30,
    'tiktok': 30,
    'instagram': 25,
    'facebook': 25,
    'linkedin': 40,
    'threads': 20,
    'x': 15,
    'bluesky': 15,
    'pinterest': 15,
    'telegram': 3,
    'discord': 15,
}
DEFAULT_GAP_MINUTES = 15
CAP_24H = {'youtube': 6}
EDGE_MARGIN_MINUTES = 10        # a scheduled post lands some seconds late; keep clear of the 24 hour edge
STEP_MINUTES = 5
HORIZON_DAYS = 7
DAY_HOURS = ((6, 0), (22, 0))   # Central hours a moved post may land in
# A refusal that locks the channel until a reset. Upload-Post's refusal on December 8th, 2026: "This
# YouTube channel has reached the number of videos it may upload today... resets around midnight
# Pacific Time". Nothing goes to that platform again before the reset plus LOCK_MARGIN_MINUTES.
LOCK_ERRORS = {'youtube': 'youtube_channel_daily_limit'}
LOCK_RESET_ZONE = 'America/Los_Angeles'
LOCK_MARGIN_MINUTES = 15
ZONE_NAME = 'America/Chicago'

try:
    from zoneinfo import ZoneInfo
    _ZONE = ZoneInfo(ZONE_NAME)
except Exception:  # pragma: no cover - no tz database
    _ZONE = None


def _local(moment):
    if _ZONE is not None:
        return moment.astimezone(_ZONE)
    return moment.astimezone(timezone(timedelta(hours=-6)))


def parse(value):
    if isinstance(value, datetime):
        return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        moment = datetime.fromisoformat(value.strip().replace('Z', '+00:00'))
    except ValueError:
        return None
    return moment.replace(tzinfo=timezone.utc) if moment.tzinfo is None else moment


def iso(moment):
    return moment.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def gap(platform):
    return timedelta(minutes=GAP_MINUTES.get(platform, DEFAULT_GAP_MINUTES))


def history_times(entries, platform, now, profile=PROFILE, hours=24 + 1):
    """Upload moments of this platform and profile in the last `hours`, attempts of every outcome."""
    since = now - timedelta(hours=hours)
    out = []
    for entry in entries or []:
        if not isinstance(entry, dict) or entry.get('platform') != platform:
            continue
        if entry.get('profile_username') != profile:
            continue
        moment = parse(entry.get('upload_timestamp'))
        if moment is not None and moment > since:
            out.append(moment)
    return out


def schedule_times(response, platform, profile=PROFILE):
    """Pending scheduled moments of this platform and profile from GET /uploadposts/schedule or
    the list_scheduled tool (either {'scheduled_posts': [...]} or {'result': {...}})."""
    if isinstance(response, dict) and isinstance(response.get('result'), dict):
        response = response['result']
    posts = response.get('scheduled_posts') if isinstance(response, dict) else None
    out = []
    for job in posts if isinstance(posts, list) else []:
        if not isinstance(job, dict) or job.get('profile_username') not in (None, profile):
            continue
        platforms = job.get('platforms') or job.get('platform') or []
        platforms = [platforms] if isinstance(platforms, str) else platforms
        moment = parse(job.get('scheduled_date'))
        if platform in platforms and moment is not None:
            out.append(moment)
    return out


def lock_until(entries, platform, profile=PROFILE):
    """The moment the platform's newest lock refusal in `entries` clears, or None."""
    code = LOCK_ERRORS.get(platform)
    if code is None:
        return None
    refused = [parse(e.get('upload_timestamp')) for e in entries or []
               if isinstance(e, dict) and e.get('platform') == platform and e.get('profile_username') == profile
               and e.get('error_code') == code]
    refused = [r for r in refused if r is not None]
    if not refused:
        return None
    last = max(refused)
    try:
        from zoneinfo import ZoneInfo
        zone = ZoneInfo(LOCK_RESET_ZONE)
        local = last.astimezone(zone)
        midnight = datetime.combine(local.date() + timedelta(days=1), time(0), tzinfo=zone)
    except Exception:  # pragma: no cover - no tz database: Pacific standard time
        local = last.astimezone(timezone(timedelta(hours=-8)))
        midnight = datetime.combine(local.date() + timedelta(days=1), time(0), tzinfo=local.tzinfo)
    return midnight.astimezone(timezone.utc) + timedelta(minutes=LOCK_MARGIN_MINUTES)


def cap_ok(platform, known, candidate):
    """True when adding `candidate` keeps every rolling 24 hours (widened by the edge margin) at the
    platform's cap or fewer. Always true for a platform with no cap."""
    limit = CAP_24H.get(platform)
    if limit is None:
        return True
    day = timedelta(hours=24, minutes=EDGE_MARGIN_MINUTES)
    events = sorted(list(known) + [candidate])
    for end in events:
        if candidate <= end < candidate + day:
            if sum(1 for moment in events if end - day < moment <= end) > limit:
                return False
    return True


def gap_ok(platform, known, candidate):
    return all(abs(candidate - taken) >= gap(platform) for taken in known)


def in_day(moment):
    (oh, om), (ch, cm) = DAY_HOURS
    return time(oh, om) <= _local(moment).time().replace(second=0, microsecond=0) <= time(ch, cm)


def pace(platform, wanted, known, now=None, not_before=None):
    """(moment, note). `wanted` is the slot the caller chose (or now, for a post meant to go now).
    Returns `wanted` itself when it is already human paced, otherwise the next paced moment.
    `not_before` (from lock_until) holds the platform shut until a lock clears."""
    wanted = parse(wanted)
    known = [k for k in (parse(k) for k in known) if k is not None]
    locked = not_before is not None and wanted < not_before
    if not locked and gap_ok(platform, known, wanted) and cap_ok(platform, known, wanted):
        return wanted, None
    keep_day = in_day(wanted)
    if locked:
        start = not_before - timedelta(minutes=STEP_MINUTES)
        for _ in range(HORIZON_DAYS * 24 * 60 // STEP_MINUTES):
            start += timedelta(minutes=STEP_MINUTES)
            if (not keep_day or in_day(start)) and gap_ok(platform, known, start) and cap_ok(platform, known, start):
                return start, ('moved from ' + iso(wanted) + ': ' + platform + ' is locked by a refusal until '
                               + iso(not_before))
        return start, 'locked until ' + iso(not_before) + '; latest moment looked at'
    step = timedelta(minutes=STEP_MINUTES)
    moment = wanted
    for _ in range(HORIZON_DAYS * 24 * 60 // STEP_MINUTES):
        moment += step
        if keep_day and not in_day(moment):
            continue
        if gap_ok(platform, known, moment) and cap_ok(platform, known, moment):
            why = []
            if not gap_ok(platform, known, wanted):
                why.append(str(GAP_MINUTES.get(platform, DEFAULT_GAP_MINUTES)) + ' minute gap')
            if not cap_ok(platform, known, wanted):
                why.append(str(CAP_24H[platform]) + ' in any 24 hours')
            return moment, ('moved from ' + iso(wanted) + ' to keep ' + platform + ' human paced ('
                            + ', '.join(why) + ')')
    # Nothing in a week fits: keep the post rather than drop it, as far out as we looked.
    return moment, 'no paced moment within ' + str(HORIZON_DAYS) + ' days; latest moment looked at'


def burst_problems(platform, known, candidate):
    """Plain reasons `candidate` is not human paced, for a guard that refuses rather than moves."""
    out = []
    near = [k for k in known if abs(candidate - k) < gap(platform)]
    if near:
        out.append(platform + ': ' + iso(candidate) + ' is within ' + str(GAP_MINUTES.get(platform, DEFAULT_GAP_MINUTES))
                   + ' minutes of another ' + platform + ' post at ' + iso(min(near, key=lambda k: abs(candidate - k))))
    if not cap_ok(platform, known, candidate):
        out.append(platform + ': ' + iso(candidate) + ' would put more than ' + str(CAP_24H[platform])
                   + ' ' + platform + ' posts in 24 hours')
    return out


if __name__ == '__main__':
    import json
    print(json.dumps({'gap_minutes': GAP_MINUTES, 'cap_24h': CAP_24H, 'day_hours_central': DAY_HOURS}, indent=1))
