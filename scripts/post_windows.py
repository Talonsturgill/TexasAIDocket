#!/usr/bin/env python3
"""Daily posting windows for every Texas AI Docket social destination.

Owner's request, December 2nd, 2026: post every day, weekends included, but never the moment
a run happens to finish. Each post is scheduled through Upload-Post (`scheduled_date`) into
the next free hot slot of its platform, read in Central time (America/Chicago, the brand's
audience). Stories of the agency-find automation, the daily deck and the daily film all share
the same slots, so whatever is ready first takes the earliest free slot that day.

How a slot is picked (`plan`):
  * Candidate slots are this platform's slots for today and the next days. Within a day they are
    tried in the order listed, best first, so a platform whose best hour is late (Bluesky's
    evening) lists it first and an overnight run waits for it rather than taking a weaker hour.
  * A slot must start at least LEAD_MINUTES from now, so the provider has time to accept it.
  * A slot is taken when the profile already has a pending scheduled post for this platform
    within SPACING_MINUTES of it. The pending list comes from GET /uploadposts/schedule.
  * Story segments after the first follow the first segment's slot, one minute apart, so a
    Story keeps its order.

Sources and confidence (checked December 2nd, 2026):
  * Upload-Post best times for this account (profile "default", America/Chicago):
    Instagram own posts, high, 6 AM best then 7, 10, 5 and 11 AM, afternoons weak.
    Facebook own posts, high, 7 and 8 AM best, 2 to 3 PM next.
    YouTube own posts, medium, 5 to 8 AM best.
    TikTok follower activity, high, 8 to 9 AM peak, 6 PM next, 3 to 7 PM steady.
    LinkedIn own posts, medium, 4 to 7 AM ahead of later hours (few posts per hour).
    Threads, X, Bluesky, Pinterest, Telegram, Discord: no account data yet.
  * Buffer, "Best time to post on social media in 2026" (52M posts, March 2026) and its
    platform pages: X 9 to 10 AM weekdays, Threads 9 to 11 AM daily (2.5M posts),
    LinkedIn 3 to 5 PM weekdays and 9 AM Saturday (4.8M posts), TikTok Sunday 9 AM,
    YouTube Shorts Friday 4 PM.
  * Sprout Social, "Best times to post on social media in 2026" (2B engagements,
    March 2026): LinkedIn 11 AM to 5 PM, X noon to 6 PM, Pinterest 10 AM to 1 PM weekdays.
  * The owner asked for Threads posts in the morning (December 2nd, 2026).
  * Bluesky, Pinterest and Telegram, tuned December 2nd, 2026 (no account data yet, so the
    published studies decide):
    Bluesky, moderate. Buffer "Best time to post on Bluesky" (August 2026): weekday 6 to 9 PM,
    weekends best (Saturday 5 PM), weekday 10 AM to 1 PM weakest. SocialPilot (August 2026, 1M+
    posts): weekday 9 to 11 AM, then 6 to 8 PM. Both agree on the evening, so 7:30 PM comes first,
    then 9 AM, 5:30 PM and noon. Weekends lead with 5 PM.
    Pinterest, moderate. Sprout Social 2026: Monday to Wednesday 10 AM to 1 PM, Thursday 2 to 4 PM,
    Friday 10 to 11 AM, weekends weakest. Pinterest itself says there is no set engagement window
    and distribution builds over weeks, so timing matters least here.
    Telegram, low. Channels show posts in time order and readers see them when notified. No US
    study exists. Morning for news (Postmypost 2025), then lunch and the early evening.
  * TELEGRAM FIRST (owner, December 6th, 2026: "Push it hard", Telegram gets breaking alerts
    first). Telegram's first daily slot, 6 AM, comes before every other platform's earliest slot
    (Instagram 6:15 AM), and each velocity part's Telegram slot comes before that part's earliest
    slot anywhere (8 AM, 10:15 AM, 11:45 AM against 8:15 AM, 10:30 AM and 12:15 PM). A channel lists posts in
    time order, so Telegram posts only need TELEGRAM_SPACING_MINUTES apart. New record items and
    moved bills (`alert-` edition IDs) go at release inside ALERT_DAY, and an overnight alert waits
    for ALERT_DAWN, ahead of the day's first Telegram slot, so nobody is woken at midnight.
  * Discord was dropped by the owner on December 2nd, 2026. Its row stays for the unconnected case.
"""
from datetime import date, datetime, time, timedelta, timezone

ZONE_NAME = 'America/Chicago'
PROFILE = 'default'
LEAD_MINUTES = 20
SPACING_MINUTES = 25
LOOKAHEAD_DAYS = 4
TELEGRAM_SPACING_MINUTES = 3
PLATFORM_SPACING_MINUTES = {'telegram': TELEGRAM_SPACING_MINUTES}

# Upload-Post's YouTube project has one daily upload cap
# shared by all its customers. It resets at midnight Pacific (2 AM Central, 11 PM Alaska) and by
# late afternoon it is spent, so evening YouTube slots were refused on December 24th and 25th, 2026
# (youtube_project_daily_upload_limit). Every YouTube slot therefore sits early in that day.
# Slots are local Central times (hour, minute). 'weekend' falls back to 'daily'.
# Every platform has four slots a day: the film, the deck and up to two agency-find stories.
WINDOWS = {
    'instagram': {'daily': [(6, 15), (7, 30), (10, 15), (11, 30)], 'confidence': 'high'},
    'facebook': {'daily': [(7, 15), (8, 30), (14, 15), (15, 30)], 'confidence': 'high'},
    'youtube': {'daily': [(6, 30), (7, 45), (9, 0), (11, 15)], 'confidence': 'moderate'},
    'tiktok': {'daily': [(8, 15), (9, 15), (17, 0), (18, 15)], 'confidence': 'high'},
    'linkedin': {'daily': [(7, 30), (11, 30), (15, 30), (16, 45)],
                 'weekend': [(9, 0), (11, 30), (18, 0), (20, 30)], 'confidence': 'moderate'},
    'x': {'daily': [(9, 0), (10, 15), (12, 30), (15, 0)], 'confidence': 'moderate'},
    'threads': {'daily': [(8, 0), (9, 15), (10, 30), (11, 45)],
                'weekend': [(8, 30), (9, 45), (10, 45), (11, 45)], 'confidence': 'moderate'},
    # Listed best first, not in clock order (see the module notes).
    'bluesky': {'daily': [(19, 30), (9, 0), (17, 30), (12, 0)],
                'weekend': [(17, 0), (19, 30), (10, 0), (13, 0)], 'confidence': 'moderate'},
    'pinterest': {'daily': [(11, 0), (14, 0), (10, 0), (12, 30)], 'confidence': 'moderate'},
    'telegram': {'daily': [(6, 0), (12, 15), (18, 30), (21, 0)], 'confidence': 'low'},
    'discord': {'daily': [(8, 0), (12, 0), (17, 0), (19, 0)], 'confidence': 'low'},
}
# Instagram and Facebook Stories keep their own slots, clear of the feed slots.
STORY_WINDOWS = {
    'instagram': {'daily': [(7, 0), (10, 45), (12, 15), (13, 0)], 'confidence': 'high'},
    'facebook': {'daily': [(7, 45), (9, 15), (14, 45), (16, 15)], 'confidence': 'high'},
}


def _first_sunday(year, month):
    day = date(year, month, 1)
    return day + timedelta(days=(6 - day.weekday()) % 7)


def _offset(local_naive):
    """UTC offset of Central time at a local wall-clock time (US rules since 2007)."""
    start = datetime.combine(_first_sunday(local_naive.year, 3) + timedelta(days=7), time(2))
    end = datetime.combine(_first_sunday(local_naive.year, 11), time(2))
    return timedelta(hours=-5) if start <= local_naive < end else timedelta(hours=-6)


try:
    from zoneinfo import ZoneInfo
    ZONE = ZoneInfo(ZONE_NAME)
except Exception:  # No tz database on the runner: fall back to the fixed US rule above.
    ZONE = None


def to_utc(local_naive):
    if ZONE is not None:
        return local_naive.replace(tzinfo=ZONE).astimezone(timezone.utc)
    return (local_naive - _offset(local_naive)).replace(tzinfo=timezone.utc)


def to_local(moment):
    if ZONE is not None:
        return moment.astimezone(ZONE).replace(tzinfo=None)
    utc = moment.astimezone(timezone.utc).replace(tzinfo=None)
    return utc + _offset(utc - timedelta(hours=6))


def iso(moment):
    return moment.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def parse(value):
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip().replace('Z', '+00:00')
    try:
        moment = datetime.fromisoformat(text)
    except ValueError:
        return None
    return moment.replace(tzinfo=timezone.utc) if moment.tzinfo is None else moment


def table(platform, placement='feed'):
    source = STORY_WINDOWS if placement == 'story' else WINDOWS
    if platform not in source:
        raise ValueError('no posting window for ' + platform + ' ' + placement)
    return source[platform]


def slots(platform, placement, day):
    entry = table(platform, placement)
    hours = entry.get('weekend', entry['daily']) if day.weekday() >= 5 else entry['daily']
    return [to_utc(datetime.combine(day, time(h, m))) for h, m in hours]


def pending_times(response, platform):
    """Scheduled times of the profile's pending posts for one platform."""
    found = []
    posts = response.get('scheduled_posts') if isinstance(response, dict) else None
    for job in posts if isinstance(posts, list) else []:
        if not isinstance(job, dict):
            continue
        if job.get('profile_username') not in (None, PROFILE):
            continue
        platforms = job.get('platforms') or job.get('platform') or []
        platforms = [platforms] if isinstance(platforms, str) else platforms
        moment = parse(job.get('scheduled_date'))
        if platform in platforms and moment is not None:
            found.append(moment)
    return found


def plan(platform, placement, now, pending=(), lookahead=LOOKAHEAD_DAYS):
    """Return the UTC datetime of the next free hot slot for this destination."""
    now = now.astimezone(timezone.utc)
    earliest = now + timedelta(minutes=LEAD_MINUTES)
    spacing = timedelta(minutes=PLATFORM_SPACING_MINUTES.get(platform, SPACING_MINUTES))
    first_day = to_local(now).date()
    candidates = []
    for offset in range(lookahead + 1):
        for slot in slots(platform, placement, first_day + timedelta(days=offset)):
            if slot >= earliest:
                candidates.append(slot)
    for slot in candidates:
        if all(abs(slot - taken) >= spacing for taken in pending):
            return slot
    # Every slot in the lookahead is taken: use the last one rather than drop the post.
    return candidates[-1]


def describe(moment):
    local = to_local(moment)
    return local.strftime('%a %b %d, %I:%M %p').replace(' 0', ' ') + ' Central'


# X series (owner, December 2nd, 2026). X is built for volume, so each daily run adds up to
# X_SERIES_MAX extra X posts (segment_index 1 and up) to its main X post: a text post and a
# single image post written from a different angle of the same story. They take their own Central
# slots, between the main X slots, and never the evening.
# Sources (checked December 2nd, 2026):
#   * Buffer, "The Best Time to Post on Twitter/X in 2026" (8.7M posts, March 2026): 9, 10 and
#     11 AM local lead every day, 8 AM next, 6 to 11 PM significantly lower every day.
#   * Buffer, "Best Content Format on Social Platforms in 2026" (March 2026): X median engagement
#     rate text 3.56%, images 3.40%, video 2.96%, links 2.25%.
#   * Buffer, "How the Twitter (Now X) Algorithm Works in 2026": replies are the strongest signal,
#     three to five posts a day suggested, no more than one or two hashtags.
#   * Upload-Post (December 1st, 2026, live refusals on this account): at most 10 X posts per
#     profile in a ROLLING 24 hours, judged at the scheduled time, and refused or failed attempts
#     count. So extras keep every rolling 24 hours at X_BUDGET or fewer, leaving room for the
#     agency-find stories and anything breaking.
X_EXTRA_WINDOWS = {'daily': [(8, 0), (11, 30), (13, 45), (16, 30)], 'confidence': 'moderate'}
X_SERIES_MAX = 3
X_ROLLING_CAP = 10
X_BUDGET = 8
X_EXTRA_SPACING_MINUTES = 60
X_EXTRA_FRESH_HOURS = 36


# The weekly roundup (owner, December 2nd, 2026) ships as its own edition, `weekly-<Friday>`. Its X
# post is one more post on top of the daily series, so it takes an X extra slot and counts against
# the same X_BUDGET: it is scheduled only where every rolling 24 hours stays inside the budget.
WEEKLY_PREFIX = 'weekly-'


def is_weekly(edition_id):
    return isinstance(edition_id, str) and edition_id.startswith(WEEKLY_PREFIX)


# A post scheduled for 9:00:00 publishes some seconds later (9:00:32 on December 6th, 2026), and
# Upload-Post judges the cap at that real moment. So a slot exactly 24 hours after another post
# would still see it and be refused. Every window is read X_EDGE_MARGIN_MINUTES wider than 24 hours,
# which keeps any X post at least that far from the 24 hour edge of another.
X_EDGE_MARGIN_MINUTES = 10


def x_window_ok(known, candidate, limit=X_BUDGET):
    """True when adding `candidate` keeps every rolling 24 hours at `limit` X posts or fewer.

    Each window is widened by X_EDGE_MARGIN_MINUTES so a post never lands within seconds of
    the moment an earlier post leaves the window."""
    day = timedelta(hours=24) + timedelta(minutes=X_EDGE_MARGIN_MINUTES)
    events = sorted(list(known) + [candidate])
    for end in events:
        if candidate <= end < candidate + day:
            if sum(1 for moment in events if end - day < moment <= end) > limit:
                return False
    return True


def plan_x_extra(now, known=(), limit=X_BUDGET):
    """Return (slot, note) for one X extra, or (None, reason) when none fits the budget.

    `known` holds every X post of the profile the budget must see: published or failed posts
    from history and pending scheduled ones. An extra is only worth posting while the story is
    fresh, so it never looks past X_EXTRA_FRESH_HOURS."""
    now = now.astimezone(timezone.utc)
    earliest = now + timedelta(minutes=LEAD_MINUTES)
    latest = now + timedelta(hours=X_EXTRA_FRESH_HOURS)
    spacing = timedelta(minutes=X_EXTRA_SPACING_MINUTES)
    first_day = to_local(now).date()
    known = list(known)
    for offset in range(3):
        day = first_day + timedelta(days=offset)
        hours = X_EXTRA_WINDOWS.get('weekend', X_EXTRA_WINDOWS['daily']) if day.weekday() >= 5 else X_EXTRA_WINDOWS['daily']
        for h, m in hours:
            slot = to_utc(datetime.combine(day, time(h, m)))
            if slot < earliest or slot > latest:
                continue
            if any(abs(slot - taken) < spacing for taken in known):
                continue
            if x_window_ok(known, slot, limit):
                return slot, 'next X extra slot inside the budget of ' + str(limit) + ' a day'
    return None, ('X budget full: no X extra slot in the next ' + str(X_EXTRA_FRESH_HOURS) +
                  ' hours keeps every rolling 24 hours at ' + str(limit) + ' X posts or fewer')



# Velocity lane (owner, December 6th, 2026): "may as well have an automation that puts 3 posts per
# day on each brand". Three fresh-story posts a day, `velocity-<Central date>-<1..3>`, built by the
# nightly Texas AI Docket run after its normal delivery. Each post takes its own part of the day
# (morning, midday, evening) on every platform, so the three never stack and never take the film's,
# the deck's or a story's slot. Times are read from the same sources as WINDOWS above, moved off
# the WINDOWS slots so the 25 minute spacing rarely bites. When a velocity slot is taken it moves
# to that day's next velocity slot, then the next days; nothing is dropped.
VELOCITY_PREFIX = 'velocity-'
VELOCITY_POSTS = 3
VELOCITY_WINDOWS = {
    'instagram': {'daily': [(9, 0), (12, 30), (18, 45)], 'confidence': 'high'},
    'facebook': {'daily': [(9, 45), (12, 0), (18, 30)], 'confidence': 'high'},
    'youtube': {'daily': [(8, 15), (10, 30), (12, 15)], 'confidence': 'moderate'},
    'tiktok': {'daily': [(10, 0), (15, 45), (19, 30)], 'confidence': 'high'},
    'linkedin': {'daily': [(8, 30), (12, 45), (17, 30)],
                 'weekend': [(10, 15), (13, 0), (19, 15)], 'confidence': 'moderate'},
    'x': {'daily': [(9, 30), (12, 15), (17, 15)], 'confidence': 'moderate'},
    'threads': {'daily': [(8, 45), (11, 15), (13, 30)], 'confidence': 'moderate'},
    'bluesky': {'daily': [(8, 15), (13, 0), (20, 30)],
                'weekend': [(11, 0), (14, 0), (18, 15)], 'confidence': 'moderate'},
    'pinterest': {'daily': [(10, 30), (13, 30), (20, 0)], 'confidence': 'moderate'},
    'telegram': {'daily': [(8, 0), (10, 15), (11, 45)], 'confidence': 'low'},
    'discord': {'daily': [(8, 45), (13, 15), (19, 45)], 'confidence': 'low'},
}
# X is checked against the real cap, never a lower self-made budget (owner, December 5th, 2026:
# "create an outstanding rule to not create limits for yourself"). The live count is read every
# time (x_series_known in upload_post_rest.py) and the post goes in the next quarter hour that keeps
# every rolling 24 hours at X_ROLLING_CAP or fewer, between 8 AM and 9 PM Central.
X_VELOCITY_SPACING_MINUTES = 30
X_VELOCITY_DAY = ((8, 0), (21, 0))


def is_velocity(edition_id):
    return isinstance(edition_id, str) and edition_id.startswith(VELOCITY_PREFIX)


def velocity_parts(edition_id):
    """(Central date, post number 1 to 3) of a velocity edition ID, or None."""
    import re
    m = re.fullmatch(r'velocity-(\d{4}-\d{2}-\d{2})-([1-9])', edition_id or '') if isinstance(edition_id, str) else None
    if not m:
        return None
    n = int(m.group(2))
    if n > VELOCITY_POSTS:
        return None
    try:
        return date.fromisoformat(m.group(1)), n
    except ValueError:
        return None


def velocity_candidates(platform, edition_id, now, lookahead=LOOKAHEAD_DAYS):
    """Velocity slots for this post, best first: its own part of its day, then that day's other
    velocity slots after it, then the next days in the same order. Every one starts LEAD_MINUTES out."""
    parts = velocity_parts(edition_id)
    if parts is None:
        raise ValueError('not a velocity edition ID: ' + str(edition_id))
    if platform not in VELOCITY_WINDOWS:
        raise ValueError('no velocity window for ' + platform)
    day, n = parts
    now = now.astimezone(timezone.utc)
    earliest = now + timedelta(minutes=LEAD_MINUTES)
    first = max(day, to_local(now).date())
    out = []
    for offset in range(lookahead + 1):
        d = first + timedelta(days=offset)
        entry = VELOCITY_WINDOWS[platform]
        hours = entry.get('weekend', entry['daily']) if d.weekday() >= 5 else entry['daily']
        for h, m in hours[n - 1:] + hours[:n - 1]:
            slot = to_utc(datetime.combine(d, time(h, m)))
            if slot >= earliest:
                out.append(slot)
    return out


def plan_velocity(platform, edition_id, now, pending=()):
    """UTC slot for one velocity post on one platform; never None (the last candidate if all are taken)."""
    spacing = timedelta(minutes=PLATFORM_SPACING_MINUTES.get(platform, SPACING_MINUTES))
    candidates = velocity_candidates(platform, edition_id, now)
    for slot in candidates:
        if all(abs(slot - taken) >= spacing for taken in pending):
            return slot
    return candidates[-1]


def plan_velocity_x(edition_id, now, known=(), limit=X_ROLLING_CAP):
    """Return (slot, note) for a velocity X post inside the real rolling cap, or (None, reason).

    Starts at the post's own X velocity slot and walks forward a quarter hour at a time, inside
    8 AM to 9 PM Central, for up to LOOKAHEAD_DAYS days, so a full window delays the post rather than
    dropping it."""
    parts = velocity_parts(edition_id)
    if parts is None:
        raise ValueError('not a velocity edition ID: ' + str(edition_id))
    day, n = parts
    now = now.astimezone(timezone.utc)
    earliest = now + timedelta(minutes=LEAD_MINUTES)
    spacing = timedelta(minutes=X_VELOCITY_SPACING_MINUTES)
    known = list(known)
    (oh, om), (ch, cm) = X_VELOCITY_DAY
    own = VELOCITY_WINDOWS['x']
    first = max(day, to_local(now).date())
    for offset in range(LOOKAHEAD_DAYS + 1):
        d = first + timedelta(days=offset)
        hours = own.get('weekend', own['daily']) if d.weekday() >= 5 else own['daily']
        h, m = hours[n - 1] if d == day else (oh, om)
        local = datetime.combine(d, time(h, m))
        close = datetime.combine(d, time(ch, cm))
        while local <= close:
            slot = to_utc(local)
            local += timedelta(minutes=15)
            if slot < earliest or any(abs(slot - taken) < spacing for taken in known):
                continue
            if x_window_ok(known, slot, limit):
                return slot, 'next X slot inside the real cap of ' + str(limit) + ' in any rolling 24 hours'
    return None, ('no X slot in the next ' + str(LOOKAHEAD_DAYS) + ' days keeps every rolling 24 hours at '
                  + str(limit) + ' X posts or fewer')

ALERT_PREFIX = 'alert-'
ALERT_DAY = ((6, 0), (22, 0))   # Central hours an alert goes at release
ALERT_DAWN = (5, 30)            # an overnight alert waits for this, ahead of the 6 AM Telegram slot


def is_alert(edition_id):
    return isinstance(edition_id, str) and edition_id.startswith(ALERT_PREFIX)


def alert_key(edition_id):
    """The record item ID or bill move key of an `alert-` edition ID, or None."""
    import re
    m = re.fullmatch(r'alert-([a-z0-9][a-z0-9-]{2,90})', edition_id) if isinstance(edition_id, str) else None
    return m.group(1) if m else None


def plan_alert(now, pending=()):
    """UTC slot for a Telegram alert: at release inside ALERT_DAY, otherwise at ALERT_DAWN, then the
    next TELEGRAM_SPACING_MINUTES step clear of every pending Telegram post."""
    now = now.astimezone(timezone.utc)
    earliest = now + timedelta(minutes=LEAD_MINUTES)
    local = to_local(earliest)
    (oh, om), (ch, cm) = ALERT_DAY
    if time(oh, om) <= local.time() < time(ch, cm):
        slot = earliest
    else:
        day = local.date() if local.time() < time(*ALERT_DAWN) else local.date() + timedelta(days=1)
        slot = max(earliest, to_utc(datetime.combine(day, time(*ALERT_DAWN))))
    spacing = timedelta(minutes=TELEGRAM_SPACING_MINUTES)
    for _ in range(24 * 60 // TELEGRAM_SPACING_MINUTES):
        if all(abs(slot - taken) >= spacing for taken in pending):
            return slot
        slot += spacing
    return slot


if __name__ == '__main__':
    import json
    print(json.dumps({'zone': ZONE_NAME, 'feed': WINDOWS, 'story': STORY_WINDOWS, 'x_extra': X_EXTRA_WINDOWS,
                      'velocity': VELOCITY_WINDOWS}, indent=1))
