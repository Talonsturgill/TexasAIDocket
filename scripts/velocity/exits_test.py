#!/usr/bin/env python3
"""Every way a velocity post used to stop without a video, replayed against the code (December 11th, 2026).

The owner, after the first Texas Velocity run posted three stills: "there is no excuse for failure...
we must get a video out... Exiting the loops without success is not an option... close any potential
failure exits... through simulation." Each case below is a way that night, or the simulation run after
it, found a post could end without its video, or pay twice for one. Each asserts the next step exists.

    python3 scripts/velocity/exits_test.py
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path[:0] = [str(HERE.parent), str(HERE.parents[1]), str(HERE.parents[1] / "shared")]

import numpy as np  # noqa: E402

import deck_reel  # noqa: E402
import director_room  # noqa: E402
import paid_outputs  # noqa: E402
import reel_voice  # noqa: E402
import velocity  # noqa: E402
import video_gate  # noqa: E402

bad = 0


def ok(name: str, cond: bool, detail: str = "") -> None:
    global bad
    bad += 0 if cond else 1
    print(f"  {'ok  ' if cond else 'FAIL'}  {name}" + (f"  ({detail})" if detail and not cond else ""))


def room(scores, film_id="velocity-2026-12-12-1"):
    rounds = []
    for sc in scores:
        rounds.append({"notes": [], "responses": [], "judge": {"score": sc, "hard_fails": [], "items": {}},
                       "moderator": {"ended": "revise"}})
    return {"film_id": film_id, "room": {"rounds": rounds}}


# 1. The room could not release a velocity film before round five while its routine stopped at three.
plan = room([61, 78, 74])
ok("a velocity room is capped at three rounds", director_room.max_rounds(plan) == 3)
ok("a film room outside the velocity lane keeps five", director_room.max_rounds(room([70], "film-x")) == 5)
plan["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 2}
ok("round three may end at the cap and release the best round",
   not any("cap is round" in w for _, w in director_room.cap_problems(plan["room"]["rounds"], 3)))

# 2. The upload gate held a released film to 85, a refusal at upload with no next step.
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "scene_plan.json"
    capped = room([61, 78, 74])
    capped["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 2}
    capped["room"]["approval"] = {"ruling": "approve", "release": "round_cap"}
    p.write_text(json.dumps(capped))
    ok("the upload gate holds a capped film to its released round's score",
       video_gate.released_at_cap({"plan": str(p)}) == 78.0)
    capped["room"]["approval"]["release"] = "pass"
    p.write_text(json.dumps(capped))
    ok("a film the room passed is still held to 85", video_gate.released_at_cap({"plan": str(p)}) is None)

# 3. A post whose recut would pass its voice share refuses BEFORE paying, and kept wordings stay free.
with tempfile.TemporaryDirectory() as d:
    old_takes, old_env = reel_voice.TAKES, dict(os.environ)
    reel_voice.TAKES = Path(d) / "voice"
    reel_voice.TAKES.mkdir()
    os.environ["PAID_BUDGET"] = str(Path(d) / "budget.json")
    try:
        rows = [{"n": i, "headline": "", "body": f"Line number {i} says one thing."} for i in range(1, 7)]
        b = velocity.budget(rows, "velocity-2026-12-12-2")
        ok("six new lines fit a fresh post's share", b["fits"] and b["new_takes_needed"] == 6 and b["tts_left"] == 24)
        Path(os.environ["PAID_BUDGET"]).write_text(json.dumps(
            {"tts": 22, "editions": {"velocity-2026-12-12-2": {"tts": 22}}}))
        b = velocity.budget(rows, "velocity-2026-12-12-2")
        ok("a recut past the share is caught before any call", not b["fits"] and b["tts_left"] == 2)
        x = (np.sin(np.arange(48000) / 9) * 0.3).astype(np.float64)
        for r in rows:          # every wording already voiced: kept, so the build pays nothing
            name = reel_voice.take_name(r["body"])
            (reel_voice.TAKES / f"{name}.wav").write_bytes(reel_voice.wav_bytes(x, 48000))
            (reel_voice.TAKES / f"{name}.txt").write_text(r["body"])
        b = velocity.budget(rows, "velocity-2026-12-12-2")
        ok("kept wordings rebuild the film at no cost, whatever is left", b["fits"] and b["new_takes_needed"] == 0)
        ok("the kept wordings are listed for the agent to put back", len(reel_voice.kept_lines()) == 6)
        try:
            paid_outputs.charge("gemini-3.1-flash-tts-preview")
            os.environ["PAID_EDITION"] = "velocity-2026-12-12-2"
            paid_outputs.charge("gemini-3.1-flash-tts-preview")
            paid_outputs.charge("gemini-3.1-flash-tts-preview")
            paid_outputs.charge("gemini-3.1-flash-tts-preview")
            ok("a call past the post's share is refused", False)
        except paid_outputs.OverBudget:
            ok("a call past the post's share is refused, and nothing is sent", True)
        os.environ["PAID_EDITION"] = "velocity-2026-12-12-3"
        try:
            paid_outputs.charge("gemini-3.1-flash-tts-preview")
            ok("one post's spending never starves another", True)
        except paid_outputs.OverBudget:
            ok("one post's spending never starves another", False)
    finally:
        reel_voice.TAKES = old_takes
        os.environ.clear()
        os.environ.update(old_env)

# 4. A soundcheck under the floor re-read the same kept takes and shipped a silent film.
rows = [{"n": 1, "headline": "One line.", "body": ""}, {"n": 2, "headline": "Two line.", "body": ""}]
v, holds, why = deck_reel.narrate(rows, [3.0, 3.0], reel_voice.stub_synth, lambda x, r: "nothing like the script")
ok("a misread soundcheck still ships the film voiced, and says so",
   v is not None and "shipped with the best takes" in v.get("soundcheck", ""), why)
ok("a script read as numerals is not a misread",
   reel_voice.accuracy("Two hundred thirty four passed.", "234 passed.") == 1.0)

# 5. The still was reachable before the room had even ended.
with tempfile.TemporaryDirectory() as d:
    from PIL import Image
    post = Path(d)
    for name in ("hero.png", "scene-01.png"):
        Image.new("RGB", (40, 50), (90, 90, 90)).save(post / name)
    clean = {"verdict": "pass", "ai_tells": [], "story_specific": True}
    (post / "review.json").write_text(json.dumps({"reviewer": "r", "hero": clean, "scenes": [{"n": 1, **clean}]}))
    (post / "copy.json").write_text(json.dumps({"story": {"stakes": ["power"], "source_date": "2026-12-10",
                                                          "who": "Texans on the ERCOT grid around Abilene, on their bills."}}))
    try:
        velocity.still(post, "velocity-2026-12-11-1", "held_twice", "the room refused the film twice in a row tonight and the sound check failed twice after it")
        ok("held_twice is refused while no film is sealed", False)
    except SystemExit as exc:
        ok("held_twice is refused while no film is sealed", "finish the room" in str(exc), str(exc)[:200])

# 6. A redraw loop had no end.
craft = {"verdict": "redo", "ai_tells": ["broken_anatomy_or_hands"], "story_specific": True}
clean = {"verdict": "pass", "ai_tells": [], "story_specific": True}
rv = {"reviewer": "r", "round": velocity.REVIEW_ROUNDS, "hero": clean, "scenes": [{"n": 1, **craft}]}
ok("the last picture review round ships a craft note, reported", velocity.review_problems(rv, 1) == [])

# 7. Length, sentence and effects were found only after the voice was paid for.
long_rows = [{"n": i, "headline": "", "body": "A long line with many words that keeps going to fill the film up."}
             for i in range(1, 9)]
ok("an overlong script is refused before any voice is bought", bool(velocity.script_problems(long_rows)))

# 8. Spoken numbers, the read's pace and the day the run plans.
ok("the voice is asked for the pace that lands it inside 160 to 185",
   "200 words a minute" in reel_voice.PREAMBLE and 160 <= reel_voice.WORDS_PER_SECOND * 60 <= 185)
from datetime import datetime, timezone  # noqa: E402
early = datetime(2026, 12, 10, 23, 49, tzinfo=timezone.utc)      # 5:49 PM Central, the trigger's early fire
ok("a run that fires before 6 PM Central still plans tomorrow",
   velocity.target_day(early).isoformat() == "2026-12-11")

print("velocity exits:", "every exit has its next step" if not bad else f"{bad} open")
sys.exit(1 if bad else 0)
