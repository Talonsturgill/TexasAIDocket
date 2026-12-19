#!/usr/bin/env python3
"""One music rotation for every Texas AI Docket post that carries a track.

Owner, December 5th, 2026: "I do want you to start rotating fresh tracks and no two posts ever
should use like the same track back to back."

What was measured that day. The deck Reel took `tracks[day % len(usable)]`, where `usable` shrank
whenever a long deck outran the shortest track, so the index jumped and two days in a row could
land on the same file. The weekly roundup Reel called the same picker with the same date, so on a
roundup day it shipped the deck Reel's track a few hours later. The daily film (TexasAIDispatch)
picked by hand from the same Kevin MacLeod library and leaned on three favourites, with nothing
stopping it from matching the deck Reel posted the same morning.

What is true now. Both repositories carry this same file, byte for byte, and every lane asks it:

    deck Reel       ORDER[(3 * day + 0) % 7]            fixed by the edition date
    roundup Reel    ORDER[(3 * friday + 1) % 7]         fixed by the week's Friday, catch up too
    daily film      any ready track the film_choices() list allows, freshest first
    one-off post    any track oneoff_choices() allows

ORDER has seven tracks and the stride is 3, so the deck walks all seven before it repeats, two
days in a row are always three steps apart, and the roundup never meets a deck Reel from Thursday
to Monday. The film may not use a track promised to the deck Reels of the day before, the day and
the day after, the week's roundup when it is near, or the film the day before; among what is left
the least recently used comes first. Nothing here reads the network or a ledger, so two routines
running at the same minute still agree.

Lyria (owner, December 6th, 2026, on the first Lyria beat: "it's approved. I don't want to use it
for every single post because... we don't do that"). A Lyria beat is generated fresh for one video
by scripts/facebook_music.py and never played again, so it can never sit next to the same track.
It takes some posts, never all of them, by date alone (lyria_turn below):

    deck Reel       every third edition date (ordinal % 3 == 1), never two in a row
    daily film      every third date too, a different day from the deck (ordinal % 3 == 2)
    roundup Reel    every other week, by the week's Friday
    velocity        one of the day's three posts, a different slot each day

On a Lyria turn the lane's library track above is still its fallback: when no beat can be made the
post carries that track and its credit, so a failure never changes who sits next to whom.

    python3 scripts/music_rotation.py --date 2026-12-06                 the day's plan
    python3 scripts/music_rotation.py --date 2026-12-06 --films-from ../TexasAIDispatch
    python3 scripts/music_rotation.py --self-test
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date as Date, timedelta
from pathlib import Path

# The seven Kevin MacLeod tracks both libraries carry (TexasAIDocket assets/reel/music.json,
# TexasAIDispatch config/music/tracks.json). Reordering this list reshuffles every future day,
# so append, never reorder, and keep the two copies of this file identical.
ORDER = ["deep_haze", "echoes_of_time_v2", "sincerely", "thinking_music", "immersed",
         "amazing_plan", "wholesome"]
STRIDE = 3
FRIDAY = 4                      # date.weekday()
ROUNDUP_NEAR = {3, 4, 5, 6, 0}  # Thursday to Monday: a roundup may post on Friday, Saturday or Sunday
SWITCH = Date(2026, 12, 6)      # the first edition on this rotation; before it the deck took ORDER[day % 7]
LYRIA = "lyria"                 # a fresh generated beat, made for one post (scripts/facebook_music.py)
LYRIA_START = Date(2026, 12, 7)  # the first date a lane may take a Lyria turn
# T, December 17th, 2026, on velocity: "they sound like computer generated bullshit instead of like publicly
# attributable tracks". From the first velocity day planned after that, velocity plays licensed tracks only.
VELOCITY_LYRIA_END = Date(2026, 12, 19)
# T's December 17th rule, enforced December 18th, 2026: real, publicly usable tracks with the attribution
# drawn into the video, never generated music. From this date no lane takes a Lyria turn. The schedule
# before it stays as it was, so the records of posts already made still read right.
LYRIA_END = Date(2026, 12, 19)
LYRIA_LANES = ("deck", "film", "roundup", "velocity")

# Tracks Texas posts used outside the scheduled lanes, by UTC posting date, oldest first within a
# day. Before SWITCH the roundup took the deck Reel's track. Every one-off post with music (an
# announcement, a story Reel posted outside the daily runs) picks from `--date <posting date>`
# oneoff_may_use and logs its track here, in both repos' copies. The newest one-off is a hard block
# for the next film and one-off, since it may be the post right before them. Older one-offs within a
# day are skipped for freshness while at least two tracks stay free.
OTHER_USES = {
    "2026-12-05": ["wholesome",           # the deck Reel and the catch up roundup Reel, old rotation
                   "echoes_of_time_v2",   # the Bitcoin reserve announcement Reel
                   "deep_haze"],          # the Midland power plant Reel, about 23:54 UTC
    "2026-12-06": ["sincerely",           # the Abilene rent Reel, about 00:03 UTC
                   "lightless_dawn",      # the TCEQ outage Reel, about 02:04 UTC
                   "immersed"],           # the Gemini school lawsuit Reel, about 02:06 UTC
    "2026-12-07": ["backed_vibes_clean",  # the Hughey AI transcripts Reel, about 21:20 UTC
                   "as_i_figure",         # the SB 481 upcoding Reel
                   "calmant",             # the Austin park cameras Reel
                   "cattails",            # the Conroe Flock ballot Reel
                   "cipher2",             # the Saronic Brownsville Reel
                   "at_launch"],          # the Ector facial recognition Reel
}


def oneoffs_through(day) -> list[tuple[Date, str]]:
    """Every logged one-off posted on or before `day`, oldest first."""
    day = as_date(day)
    return [(as_date(d), t) for d in sorted(OTHER_USES) if as_date(d) <= day for t in OTHER_USES[d]]


def nearby_oneoffs(day) -> list[str]:
    """One-off tracks posted the day before, the same day or the day after, newest first."""
    day = as_date(day)
    near = [t for d in sorted(OTHER_USES) if abs((as_date(d) - day).days) <= 1 for t in OTHER_USES[d]]
    return list(dict.fromkeys(reversed(near)))


def as_date(value) -> Date:
    return value if isinstance(value, Date) else Date.fromisoformat(str(value))


def week_friday(day) -> Date:
    day = as_date(day)
    return day - timedelta(days=(day.weekday() - FRIDAY) % 7)


def slot(lane: str, day) -> str:
    """The track a scheduled lane uses on a date."""
    day = as_date(day)
    if lane == "deck":
        if day < SWITCH:
            return ORDER[day.toordinal() % len(ORDER)]
        return ORDER[(STRIDE * day.toordinal()) % len(ORDER)]
    if lane == "roundup":
        return ORDER[(STRIDE * week_friday(day).toordinal() + 1) % len(ORDER)]
    raise ValueError(f"unknown lane {lane!r}")


def lyria_turn(lane: str, day, n: int = 1) -> bool:
    """Whether this lane's post on `day` (velocity: post n of the day) gets a fresh Lyria beat.

    Never every post: the deck and the film each take one date in three, on different dates, the
    roundup one week in two and velocity one post of its three. Pure date arithmetic, so the two
    repositories and any two routines agree without reading anything."""
    day = as_date(day)
    if day >= LYRIA_END:
        return False
    return _lyria_schedule(lane, day, n)


def _lyria_schedule(lane: str, day, n: int = 1) -> bool:
    """The Lyria rotation as it ran before LYRIA_END."""
    day = as_date(day)
    if day < LYRIA_START:
        return False
    k = day.toordinal()
    if lane == "deck":
        return k % 3 == 1
    if lane == "film":
        return k % 3 == 2
    if lane == "roundup":
        return (week_friday(day).toordinal() // 7) % 2 == 0
    if lane == "velocity":
        return day < VELOCITY_LYRIA_END and int(n) == (k % 3) + 1
    raise ValueError(f"unknown lane {lane!r}")


def promised(day) -> dict[str, str]:
    """Tracks the scheduled Texas posts around this date already own, track -> why."""
    day = as_date(day)
    out: dict[str, str] = {}
    for off, name in ((-1, "the day before"), (0, "the same day"), (1, "the day after")):
        out.setdefault(slot("deck", day + timedelta(days=off)), f"the deck Reel {name}")
    if day.weekday() in ROUNDUP_NEAR and week_friday(day) >= SWITCH:
        out.setdefault(slot("roundup", day), "the weekly roundup Reel")
    logged = oneoffs_through(day)
    if logged and logged[-1][0] >= day - timedelta(days=1):
        out.setdefault(logged[-1][1], "the newest one-off Reel, which may post right before it")
    return out


def last_scheduled_use(track: str, before) -> Date | None:
    """The latest date before `before` that a scheduled lane used this track."""
    before = as_date(before)
    for back in range(1, 60):
        d = before - timedelta(days=back)
        if slot("deck", d) == track:
            return d
        if d.weekday() == FRIDAY and slot("roundup", d) == track:
            return d
    return None


def film_choices(day, library: list[str], films: dict[str, str]) -> tuple[list[str], dict[str, str]]:
    """Tracks the daily film may use on `day`, freshest first, and why the rest may not.

    library  ready track ids in the film's registry
    films    earlier film dates (YYYY-MM-DD) -> track id, from the released storyboards
    """
    day = as_date(day)
    blocked = {t: why for t, why in promised(day).items() if t in library}
    past = sorted((as_date(d), t) for d, t in films.items() if t and as_date(d) < day)
    if past and past[-1][1] in library:
        blocked.setdefault(past[-1][1], "the film before it")
    allowed = [t for t in library if t not in blocked]
    # Freshness, soft: skip other one-offs near this date, newest first, while more than two remain.
    for track in nearby_oneoffs(day):
        if track in allowed and len(allowed) > 2:
            allowed.remove(track)
            blocked[track] = "another Texas post near it (freshness)"
    # Freshness, soft: skip the film two days back too, unless that would leave fewer than two.
    if len(past) >= 2:
        older = past[-2][1]
        if older in allowed and len(allowed) > 2 and past[-2][0] >= day - timedelta(days=2):
            allowed.remove(older)
            blocked[older] = "the film two days before (freshness)"

    def last_used(track: str) -> Date:
        dates = [d for d, t in past if t == track]
        sched = last_scheduled_use(track, day)
        if sched:
            dates.append(sched)
        dates += [d for d, t in oneoffs_through(day) if t == track]
        return max(dates) if dates else Date.min

    allowed.sort(key=lambda t: (last_used(t), library.index(t)))
    return allowed, blocked


def oneoff_choices(day, films: dict[str, str] | None = None) -> list[str]:
    """Tracks a one-off Texas post with music may use on `day`, freshest first."""
    day = as_date(day)
    films = films or {}
    taken = set(promised(day)) | {slot("roundup", day)}
    taken |= {t for d, t in films.items() if t and abs((as_date(d) - day).days) <= 1}
    free = [t for t in ORDER if t not in taken]
    near = nearby_oneoffs(day)

    def freshness(t: str):
        used = [d for d, x in oneoffs_through(day) if x == t] + [last_scheduled_use(t, day) or Date.min]
        return (t in near, max(used))

    return sorted(free, key=freshness)


def films_from(dispatch: Path) -> dict[str, str]:
    """date -> track for every released film in a TexasAIDispatch checkout."""
    out = {}
    for board in sorted((dispatch / "runs").glob("*/storyboard.json")):
        try:
            track = (json.loads(board.read_text(encoding="utf-8")).get("music") or {}).get("track")
        except (OSError, ValueError):
            continue
        if track:
            out[board.parent.name] = track
    return out


def self_test() -> int:
    fails = []

    def ok(label: str, cond: bool) -> None:
        print(f"  {'ok  ' if cond else 'FAIL'} {label}")
        if not cond:
            fails.append(label)

    start = SWITCH
    days = [start + timedelta(days=i) for i in range(800)]
    decks = [slot("deck", d) for d in days]
    ok("two deck Reels in a row never share a track",
       all(a != b for a, b in zip(decks, decks[1:])))
    ok("the deck walks all seven tracks before any repeats",
       all(len(set(decks[i:i + 7])) == 7 for i in range(len(decks) - 7)))
    ok("the roundup never matches a deck Reel from Thursday to Monday",
       all(slot("roundup", d) != slot("deck", d + timedelta(days=o))
           for d in days if d.weekday() == FRIDAY for o in range(-1, 4)))
    ok("a Saturday or Sunday catch up roundup keeps the Friday track",
       all(slot("roundup", d) == slot("roundup", d + timedelta(days=o))
           for d in days if d.weekday() == FRIDAY for o in (1, 2)))
    library = ORDER + ["sallie_gooden_1923"]
    films: dict[str, str] = {}
    seq = []
    for d in days:
        allowed, blocked = film_choices(d, library, films)
        if not allowed:
            fails.append(f"no film track allowed on {d}")
            break
        films[d.isoformat()] = allowed[0]
        seq.append((d, allowed[0]))
    ok("the film always has at least one allowed track", len(seq) == len(days))
    ok("the film never repeats the film before it",
       all(a[1] != b[1] for a, b in zip(seq, seq[1:])))
    ok("the film never matches a deck Reel the day before, same day or day after",
       all(t not in {slot("deck", d + timedelta(days=o)) for o in (-1, 0, 1)} for d, t in seq))
    ok("the film never matches a roundup posted Friday to Sunday next to it",
       all(t != slot("roundup", d) for d, t in seq if d.weekday() in ROUNDUP_NEAR))
    used = {t for _, t in seq[-60:]}
    ok(f"the film uses a spread of tracks over 60 days ({len(used)})", len(used) >= 6)
    one = oneoff_choices(Date(2026, 12, 5), films)
    ok("a one-off gets a track that no scheduled post near it owns",
       bool(one) and not set(one) & (set(promised(Date(2026, 12, 5))) | {slot("roundup", Date(2026, 12, 5))}))
    busy = sorted(set(ORDER) | {"lightless_dawn", "sallie_gooden_1923"})
    for d in sorted(OTHER_USES):
        newest = OTHER_USES[d][-1]
        free, _ = film_choices(d, busy, {})
        ok(f"after the one-offs of {d} the film still has two tracks and skips the newest",
           len(free) >= 2 and newest not in free)
        ok(f"a one-off after those of {d} never repeats the newest", newest not in oneoff_choices(d))
    span = [LYRIA_START + timedelta(days=i) for i in range(900)]
    ok("from LYRIA_END no lane takes a Lyria turn, every post plays a real track",
       not any(lyria_turn(l, LYRIA_END + timedelta(days=i), n) for l in LYRIA_LANES for i in range(900)
               for n in (1, 2, 3)))
    ok("the schedule before LYRIA_END is unchanged, so earlier posts' records still read right",
       all(lyria_turn(l, d, n) == _lyria_schedule(l, d, n) for l in LYRIA_LANES for n in (1, 2, 3)
           for d in span if d < LYRIA_END))
    deck_l = [_lyria_schedule("deck", d) for d in span]
    film_l = [_lyria_schedule("film", d) for d in span]
    ok("Lyria never takes every post: a third of deck Reels and a third of films",
       abs(sum(deck_l) / len(span) - 1 / 3) < 0.01 and abs(sum(film_l) / len(span) - 1 / 3) < 0.01)
    ok("Lyria never takes two deck Reels or two films in a row",
       not any(a and b for a, b in zip(deck_l, deck_l[1:])) and not any(a and b for a, b in zip(film_l, film_l[1:])))
    ok("the deck and the film never take a Lyria turn on the same date",
       not any(a and b for a, b in zip(deck_l, film_l)))
    ok("velocity gave Lyria exactly one of its three posts a day until VELOCITY_LYRIA_END",
       all(sum(_lyria_schedule("velocity", d, n) for n in (1, 2, 3)) == 1 for d in span if d < VELOCITY_LYRIA_END))
    ok("from VELOCITY_LYRIA_END velocity plays licensed tracks only, never a generated beat",
       not any(_lyria_schedule("velocity", d, n) for d in span if d >= VELOCITY_LYRIA_END for n in (1, 2, 3)))
    fridays = [d for d in span if d.weekday() == FRIDAY]
    rl = [_lyria_schedule("roundup", d) for d in fridays]
    ok("the roundup takes Lyria every other week, and its catch up days agree with its Friday",
       all(a != b for a, b in zip(rl, rl[1:]))
       and all(_lyria_schedule("roundup", d) == _lyria_schedule("roundup", d + timedelta(days=o)) for d in fridays for o in (1, 2)))
    ok("no lane takes a Lyria turn before LYRIA_START",
       not any(_lyria_schedule(l, LYRIA_START - timedelta(days=i), n) for l in LYRIA_LANES for i in range(1, 30)
               for n in (1, 2, 3)))
    if fails:
        print(f"music_rotation: {len(fails)} failure(s)")
        return 1
    print("music_rotation: self-test passed")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--date", help="YYYY-MM-DD, the edition or posting date")
    ap.add_argument("--films-from", type=Path, help="a TexasAIDispatch checkout, to count its films")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.date:
        ap.error("--date is required")
    day = as_date(a.date)
    films = films_from(a.films_from) if a.films_from else {}
    allowed, blocked = film_choices(day, ORDER + ["lightless_dawn", "sallie_gooden_1923"], films)
    lyria = {lane: lyria_turn(lane, day) for lane in ("deck", "film", "roundup")}
    lyria["velocity_post"] = next((n for n in (1, 2, 3) if lyria_turn("velocity", day, n)), None)
    print(json.dumps({"date": day.isoformat(), "lyria_turns": lyria, "deck_reel": slot("deck", day),
                      "roundup_reel": slot("roundup", day), "film_may_use": allowed,
                      "film_may_not_use": blocked, "oneoff_may_use": oneoff_choices(day, films)},
                     indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
