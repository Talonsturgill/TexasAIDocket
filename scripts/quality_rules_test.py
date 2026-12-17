#!/usr/bin/env python3
"""Replay every past failure the owner corrected and show the named rule now blocks it.

One replay per rule in scripts/quality_rules.py. Each builds the failure as it shipped (a still with
a voice on it, music that comes in late, a LinkedIn body that is the X copy, eight YouTube uploads a
minute apart ...), runs the function the rule names, and checks the refusal carries that rule. Where
it is cheap the replay also shows the good input passing. Videos are synthesized with ffmpeg into a
temporary directory; nothing here reads or writes the network.

    python3 scripts/quality_rules_test.py
"""
from __future__ import annotations

import importlib
import json
import math
import os
import subprocess
import sys
import tempfile
import wave
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop("VIDEO_PLAYBOOK", None)
import quality_rules  # noqa: E402
import video_gate  # noqa: E402
import director_room  # noqa: E402
import caption_gate  # noqa: E402

SECONDS = 11.0
RATE = 48000
SPANS = [(0.2, 2.8), (4.0, 6.6), (7.8, 10.4)]   # the first word by 0.3 s [H2]
LINES = ["Harmattan AI signed for a factory in Austin.",
         "The site covers one hundred thousand square feet.",
         "Hiring starts next spring, the company said."]
SCRIPT = " ".join(LINES)
ACCENTS = [("factory", 1.6), ("thousand", 5.2), ("spring", 8.9)]   # accent word, when the voice says it
MOVING = "testsrc2=s={w}x{h}:r=30:d={d},scroll=vertical=0.003:horizontal=0.002"


def ids(found):
    return {k for k, _ in found}


def expect(cond, why):
    if not cond:
        raise AssertionError(why)


def refused(fn, *args, **kw):
    """The message a refusal raised (ValueError, SystemExit and their kin), or None if it passed."""
    try:
        fn(*args, **kw)
    except (ValueError, SystemExit, PermissionError) as e:  # paid_outputs.Refused is a PermissionError
        return str(e)
    return None


# ---------------------------------------------------------------- synthetic media

def write_wav(path, x):
    y = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((y * 32767).astype("<i2").tobytes())


def envelope(t, spans, inside, outside, ramp=0.1):
    """`inside` during the spans, `outside` elsewhere, with short linear ramps."""
    e = np.full_like(t, outside)
    for a, b in spans:
        up = np.clip((t - (a - ramp)) / ramp, 0, 1) * np.clip(((b + ramp) - t) / ramp, 0, 1)
        e = e + (inside - outside) * up
    return e


def audio(d: Path, name, *, music_from=0.0, music_under_db=None, silence=None, hit=None, lufs=-14.0):
    """voice and music stems and their mix. A voice like tone that moves in syllables during the
    spans; music that ducks under it and comes back up between lines."""
    t = np.arange(int(SECONDS * RATE)) / RATE
    voice = np.zeros_like(t)
    for a, b in SPANS:
        m = (t >= a) & (t < b)
        fade = np.clip(np.minimum(t - a, b - t) / 0.02, 0, 1)
        voice += m * fade * 0.3 * np.sin(2 * np.pi * 180 * t) * (0.75 + 0.25 * np.sin(2 * np.pi * 4 * t))
    tone = (np.sin(2 * np.pi * 110 * t) + 0.6 * np.sin(2 * np.pi * 165 * t)) / 1.6
    if music_under_db is None:
        level = envelope(t, SPANS, 0.025, 0.12)
    else:  # the clash: music sits only this far under the voice and never ducks
        level = np.full_like(t, 0.3 * 0.75 * 10 ** (-music_under_db / 20))
    music = tone * level * np.clip((t - music_from) / 0.05, 0, 1)
    if silence:
        a, b = silence
        cut = (t >= a) & (t < b)
        voice[cut] = 0
        music[cut] = 0
    mix = voice + music
    if hit is not None:  # a 30 ms click between lines, in the mix and in neither stem
        k, n = int(hit * RATE), int(0.03 * RATE)
        mix[k:k + n] += 0.5 * np.sign(np.sin(2 * np.pi * 1000 * t[k:k + n]))
    paths = {k: d / f"{name}.{k}.wav" for k in ("voice", "music", "mix")}
    write_wav(paths["voice"], voice)
    write_wav(paths["music"], music)
    write_wav(paths["mix"], mix)
    have, _ = video_gate.loudness(paths["mix"])
    write_wav(paths["mix"], mix * 10 ** ((lufs - have) / 20))
    return paths


def video(d: Path, name, picture, mix_wav, w=1080, h=1920):
    out = d / f"{name}.mp4"
    pic = picture.format(w=w, h=h, d=SECONDS)
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", pic, "-i", str(mix_wav),
                        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-t", str(SECONDS), str(out)], capture_output=True, text=True)
    expect(r.returncode == 0, "ffmpeg: " + r.stderr[-300:])
    return out


# ---------------------------------------------------------------- the plan, argued and sealed

def good_plan():
    """The playbook's scene plan (section 5) for the three lines, with the room it went through (section 4)."""
    acts = [("founder", "signs", "the founder signs the lease and slaps the pen down on the desk",
             "the lease page with the Austin address the founder is signing, which the line never shows"),
            ("floor plan", "unrolls", "the floor plan unrolls across the table to its full length",
             "the size made physical, a plan so long it rolls off the table edge onto the floor"),
            ("new hires", "march", "a line of new hires marches in through the gate on the word spring",
             "the people the factory brings, a crowd at the gate where there was an empty lot before")]
    beats = []
    for i, (line, (word, at), (who, verb, sees, adds)) in enumerate(zip(LINES, ACCENTS, acts)):
        chars = []
        if who == "founder":
            chars = [{"cast_id": "founder", "acts_on_words": "Harmattan AI", "verb": "signs the lease",
                      "pose_card_meaning": "decided", "entrance": "E1", "objective": "close the deal today",
                      "obstacle": "the landlord's pen will not write",
                      "pose_swaps": [{"at_word": word, "at_s": at}]}]
        if who == "new hires":
            chars = [{"cast_id": "hires", "acts_on_words": "Hiring", "verb": "march in", "pose_card_meaning": "eager",
                      "entrance": "E3", "objective": "get through the gate first", "obstacle": "the gate is still locked"}]
        props = [{"id": "plan", "carries_words": "one hundred thousand square feet",
                  "text_on_screen": "100,000 sq ft"}] if who == "floor plan" else []
        shot = {"shot_id": f"sh{i + 1}", "start_s": SPANS[i][0], "duration_s": SPANS[i][1] - SPANS[i][0] + 1.2,
                "framing": "medium close, hand painted, warm light", "what_the_viewer_sees": sees,
                "what_it_adds_beyond_the_words": adds,
                "action": {"who": who, "verb": verb, "peak_s": at, "peak_word": word},
                "characters": chars, "props_and_labels": props,
                "camera": {"move": "push in", "motivated_by": "the action lands on the accent word"},
                "carry_into_next_cut": "the motion of the action carries across the cut", "transition": "match cut",
                "sound": [{"type": "sfx", "what": "pen tap", "at_s": at, "why": "lands the decision on the word"}],
                "caption_chunk": line}
        beats.append({"beat_id": f"b{i + 1}", "summary": line, "link_to_next": "THEREFORE" if i < 2 else "",
                      "lines": [{"line_id": f"L{i + 1}", "text": line, "start_s": SPANS[i][0], "end_s": SPANS[i][1],
                                 "accent_word": word, "accent_word_s": at, "claim_ids": [f"c{i + 1}"],
                                 "shots": [shot]}]})
    roles = ("naive_viewer", "critic_a", "critic_b", "fact_checker")
    notes = [{"role": r, "at": "L2.sh2", "rubric": "P4",
              "note": "the floor plan needs a scale reference or the number reads as abstract"} for r in roles]
    room = {"playbook_sha256": director_room.playbook()[1], "rounds": [{
        "notes": notes,
        "responses": [{"note": i + 1, "decision": "accept", "change": "added the rolling edge"} for i in range(4)],
        "judge": {"score": 91, "hard_fails": [],
                  "items": {k: {"yes": True, "evidence": "checked against the plan field"} for k in
                            ("H1", "H2", "S2", "P2", "C1", "C2", "C4", "A2", "L1")}},
        "moderator": {"ended": "pass"}}]}
    return {"film_id": "test-harmattan", "proposition": "Harmattan AI is building a real factory in Austin",
            "payoff_frame": "a crowd of new hires at the factory gate", "hook_question": "who just signed for Austin",
            "hook_answered_at_s": 1.6,
            "protagonist": {"cast_id": "founder", "named_in_line": "L1", "objective": "open the factory",
                            "obstacle": "a hundred thousand feet to fill"},
            "cast": {"founder": {"named_as": "Harmattan AI"}, "hires": {"named_as": "Hiring"}},
            "beats": beats, "music": {"track_id": "macleod-test", "bpm": 120, "in_at_frame": 0,
                                      "ending": "button", "edits_on_downbeats": True},
            "ending": {"last_line_id": "L3", "loops_to_frame_0": True}, "length_s": SECONDS, "room": room}


def captions():
    out = []
    for (a, b), line in zip(SPANS, LINES):
        out.append({"start": a, "end": b, "text": line, "lines": 2, "px": 64, "x": 140, "y": 1000, "w": 760, "h": 170})
    return out


class Fixtures:
    def __init__(self, d: Path):
        self.d = d
        self._cache = {}
        plan = good_plan()
        self.plan_path = d / "plan.json"
        self.plan_path.write_text(json.dumps(plan))
        self.plan_sha = director_room.approve(self.plan_path, SCRIPT)

    def manifest(self, stems, **over):
        beats = director_room.timing(json.loads(self.plan_path.read_text()), self.words())["beats"]
        m = {"lane": "reel", "music": "library", "script": SCRIPT, "voice_spans": [list(s) for s in SPANS],
             "stems": {"voice": str(stems["voice"]), "music": str(stems["music"])},
             "plan": str(self.plan_path), "plan_sha256": self.plan_sha, "sfx_cues": [a for _, a in ACCENTS],
             "beats": beats, "captions": captions(), "text": []}
        m.update(over)
        return m

    @staticmethod
    def words():
        """Word timestamps as the aligner writes them: even spacing in each span, accents where planned."""
        out = []
        for (a, b), line, (acc, at) in zip(SPANS, LINES, ACCENTS):
            ws = line.split()
            for j, w in enumerate(ws):
                t = a + (b - a) * j / len(ws)
                out.append({"word": w, "start": at if director_room.norm(w) == acc else round(t, 3)})
        return out

    def review(self, path):
        return {"video_sha256": video_gate.sha256(path), "verdict": "ship", "plan_sha256": self.plan_sha,
                "score": 90, "hard_fails": [],
                "frames_seen": [f"t{i}.jpg" for i in range(video_gate.WATCH_FRAMES)],
                "items": {k: {"yes": True, "evidence": "watched every sampled frame for this and it holds"}
                          for k in video_gate.REVIEW_RULES}}

    def cut(self, name, picture=MOVING, w=1080, h=1920, **sound):
        """(video, manifest, review, gate result) for one synthetic cut, built once."""
        if name not in self._cache:
            stems = audio(self.d, name, **sound)
            v = video(self.d, name, picture, stems["mix"], w, h)
            m, r = self.manifest(stems), self.review(v)
            res = video_gate.check(v, manifest=m, review=r, transcript=SCRIPT)
            self._cache[name] = (v, m, r, res)
        return self._cache[name]

    def good(self):
        return self.cut("good")


def measured(ctx, rule, name, **kw):
    """The bad cut is refused with `rule`; the good cut is not."""
    *_, bad = ctx.cut(name, **kw)
    expect(rule in ids(bad["problems"]), f"{name} not refused with {rule}: {bad['problems']}")
    good = ctx.good()[3]
    expect(rule not in ids(good["problems"]), f"the good cut is refused with {rule}: {good['problems']}")


# ---------------------------------------------------------------- video replays

def replay_music_from_frame_zero(ctx):
    measured(ctx, "music_from_frame_zero", "late_music", music_from=4.0)


def replay_voice_clear_over_ducked_music(ctx):
    measured(ctx, "voice_clear_over_ducked_music", "clash", music_under_db=3.0)


def replay_sound_loudness(ctx):
    measured(ctx, "sound_loudness", "quiet", lufs=-25.0)


def replay_no_silent_gaps(ctx):
    measured(ctx, "no_silent_gaps", "dead_air", silence=(3.0, 5.0))


def replay_no_stray_sounds(ctx):
    measured(ctx, "no_stray_sounds", "click", hit=3.3)


def replay_voice_reads_script(ctx):
    v, m, r, good = ctx.good()
    bad = video_gate.check(v, manifest=m, review=r, transcript="wrong words")
    expect("voice_reads_script" in ids(bad["problems"]), bad["problems"])
    expect("voice_reads_script" not in ids(good["problems"]), good["problems"])


def replay_every_video_voiced(ctx):
    v, m, r, good = ctx.good()
    bad = video_gate.check(v, manifest={**m, "voice_spans": []}, review=r, transcript=SCRIPT)
    expect("every_video_voiced" in ids(bad["problems"]), bad["problems"])
    expect("every_video_voiced" not in ids(good["problems"]), good["problems"])


def replay_pinterest_no_music(ctx):
    import upload_post_rest as rest
    v, m, r, _ = ctx.good()
    bad = video_gate.check(v, kind="pinterest", manifest=m, review=r, transcript=SCRIPT)
    expect("pinterest_no_music" in ids(bad["problems"]), bad["problems"])
    quiet = {**m, "music": "none", "stems": {"voice": m["stems"]["voice"]}}
    ok = video_gate.check(v, kind="pinterest", manifest=quiet, review=r, transcript=SCRIPT)
    expect("pinterest_no_music" not in ids(ok["problems"]), ok["problems"])
    pin = ctx.d / "pin.mp4"
    pin.write_bytes(b"pinterest copy")
    expect(refused(rest.pinterest_music_cleared, pin), "a Pinterest video with no sidecar passed")
    side = pin.with_name(pin.name + ".music.json")
    side.write_text(json.dumps({"video_sha256": rest.file_hash(pin), "source": "library"}))
    expect(refused(rest.pinterest_music_cleared, pin), "a Pinterest video playing library music passed")
    side.write_text(json.dumps({"video_sha256": rest.file_hash(pin), "source": "none"}))
    expect(refused(rest.pinterest_music_cleared, pin) is None, "the silent Pinterest copy was refused")


def replay_video_spec(ctx):
    measured(ctx, "video_spec", "small", w=720, h=1280)


def replay_no_still_as_video(ctx):
    still = "testsrc2=s={w}x{h}:r=30:d=0.04,tpad=stop_mode=clone:stop_duration={d}"
    measured(ctx, "no_still_as_video", "still", picture=still)


def replay_no_frozen_stretch(ctx):
    frozen = "testsrc2=s={w}x{h}:r=30:d=1,scroll=vertical=0.003:horizontal=0.002,tpad=stop_mode=clone:stop_duration=10"
    measured(ctx, "no_frozen_stretch", "frozen", picture=frozen)


def replay_opening_moves(ctx):
    late = "testsrc2=s={w}x{h}:r=30:d=10,scroll=vertical=0.003:horizontal=0.002,tpad=start_mode=clone:start_duration=1"
    measured(ctx, "opening_moves", "static_open", picture=late)


def replay_frames_look_right(ctx):
    measured(ctx, "frames_look_right", "black", picture="color=c=black:s={w}x{h}:r=30:d={d}")


def replay_director_room_before_render(ctx):
    plan = good_plan()
    del plan["room"]
    expect("room" in ids(director_room.problems(plan)), "an unargued plan passed")
    edited = ctx.d / "edited.json"
    p = json.loads(ctx.plan_path.read_text())
    p["beats"][0]["lines"][0]["shots"][0]["framing"] = "a stock photo of a skyline"
    edited.write_text(json.dumps(p))
    ok, why, _ = director_room.approved(edited)
    expect(not ok and "changed after" in why, f"a plan edited after approval passed: {why}")
    expect(director_room.approved(ctx.plan_path)[0], "the sealed plan is refused")
    v, _, r, good = ctx.good()
    bad = video_gate.check(v, manifest=None, review=r, transcript=SCRIPT)
    expect("director_room_before_render" in ids(bad["problems"]), bad["problems"])
    expect("director_room_before_render" not in ids(good["problems"]), good["problems"])


def replay_characters_act_the_words(ctx):
    # December 7th: an inventory lead in 13 of 17 shots that the narration never names, sliding in.
    plan = good_plan()
    plan["cast"]["lead"] = {"named_as": "inventory lead"}
    plan["beats"][1]["lines"][0]["shots"][0]["characters"].append(
        {"cast_id": "lead", "acts_on_words": "", "verb": "stands", "entrance": "slide",
         "objective": "", "obstacle": ""})
    found = director_room.problems(plan)
    expect({"C1", "C2", "C3"} <= ids(found), found)
    expect(director_room.problems(good_plan()) == [], director_room.problems(good_plan()))
    frozen = ctx.cut("frozen", picture="testsrc2=s={w}x{h}:r=30:d=1,scroll=vertical=0.003:horizontal=0.002,"
                                       "tpad=stop_mode=clone:stop_duration=10")[3]
    expect("characters_act_the_words" in ids(frozen["problems"]), frozen["problems"])
    expect("characters_act_the_words" not in ids(ctx.good()[3]["problems"]), ctx.good()[3]["problems"])


def replay_no_slideshow_feel(ctx):
    # The "and then" slideshow: beats that only follow each other, a photo that only gets pushed in on.
    plan = good_plan()
    plan["beats"][0]["link_to_next"] = "AND THEN"
    sh = plan["beats"][0]["lines"][0]["shots"][0]
    sh["action"] = {"who": "the factory photo", "verb": "slides in", "peak_s": 1.6, "peak_word": "factory"}
    found = director_room.problems(plan)
    expect({"S2", "P2"} <= ids(found), found)


def replay_actions_on_accent_words(ctx):
    # Pose swaps fired at 55% of the shot whatever word was spoken.
    plan = good_plan()
    plan["beats"][0]["lines"][0]["shots"][0]["action"]["peak_s"] = 0.4
    expect("P2" in ids(director_room.problems(plan)), director_room.problems(plan))
    plan = good_plan()
    plan["beats"][0]["lines"][0]["shots"][0]["characters"][0]["pose_swaps"] = [{"at_word": "factory", "at_s": 1.9}]
    t = director_room.timing(plan, ctx.words())
    expect(not t["ok"] and any("swap misses" in w for w in t["problems"]), t)
    expect(director_room.timing(good_plan(), ctx.words())["ok"], director_room.timing(good_plan(), ctx.words()))


def replay_room_ran_as_playbook(ctx):
    plan = good_plan()
    plan["room"]["rounds"][0]["notes"] = []
    plan["room"]["rounds"][0]["responses"] = []
    expect(any("suspicious agreement" in w for _, w in director_room.problems(plan)), "a room with no notes passed")
    plan = good_plan()
    plan["room"]["rounds"][0]["responses"][3] = {"note": 4, "decision": "reject", "reason": "the number reads fine as it is"}
    expect("fact" in ids(director_room.problems(plan)), "a fact flag argued away passed")
    plan = good_plan()
    plan["room"]["rounds"][0]["judge"]["score"] = 78
    expect("judge" in ids(director_room.problems(plan)), "a plan the judge scored 78 passed")
    plan = good_plan()
    plan["room"]["playbook_sha256"] = "0" * 64
    expect(any("playbook" in w for _, w in director_room.problems(plan)), "a room on an old playbook passed")
    # Five rounds, and the round five plan ships (owner, December 9th, 2026).
    expect(director_room.MAX_ROUNDS == 5, director_room.MAX_ROUNDS)

    def room_of(scores, hard=None):
        plan = good_plan()
        one = plan["room"]["rounds"][0]
        plan["room"]["rounds"] = [json.loads(json.dumps(one)) for _ in scores]
        for rd, sc in zip(plan["room"]["rounds"], scores):
            rd["judge"]["score"] = sc
            rd["moderator"] = {"ended": "revise"}
        if hard:
            plan["room"]["rounds"][hard[0] - 1]["judge"]["hard_fails"] = [hard[1]]
        return plan
    plan = room_of([70, 76, 80])
    expect("judge" in ids(director_room.problems(plan)), "a plan under the bar in round three passed")
    plan["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 3}
    expect(any("cap is round 5" in w for _, w in director_room.problems(plan)), "the room ended at the cap in round three")
    plan = room_of([70, 82, 76, 79, 78], hard=(2, "T5 red label on cream"))
    plan["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 5}
    expect(any("best-scoring round, round 2" in w for _, w in director_room.problems(plan)),
           "the cap released a round that did not score best")
    plan["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 2}
    expect(any("T5 red label" in w for _, w in director_room.problems(plan)), "a hard fail at the cap shipped unfixed")
    plan["room"]["rounds"][-1]["moderator"]["fixed"] = [
        {"hard_fail": "T5 red label on cream", "how": "the label is ink on cream at 56 px"}]
    expect(director_room.problems(plan) == [], director_room.problems(plan))
    expect(director_room.release(plan) == "round_cap", director_room.release(plan))
    path = ctx.d / "capped.json"
    path.write_text(json.dumps(plan))
    director_room.approve(path, SCRIPT)
    ok, why, _ = director_room.approved(path)
    expect(ok and json.loads(path.read_text())["room"]["approval"]["release"] == "round_cap", why)
    six = room_of([70, 72, 74, 76, 78, 80])
    six["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 6}
    expect(any("no round 6" in w for _, w in director_room.problems(six)), "a sixth round was accepted")
    # The velocity lane's room is three rounds (prompts/velocity_routine.md; December 11th, 2026: held to
    # five while its routine stopped at three, no velocity plan could be released and all three posts
    # went out as stills). At round three the best round ships with its hard fails fixed.
    vel = room_of([60, 74, 71], hard=(2, "T5 pill at 44 px"))
    vel["film_id"] = "velocity-2026-12-12-1"
    expect(director_room.max_rounds(vel) == 3, director_room.max_rounds(vel))
    vel["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 2,
                                              "fixed": [{"hard_fail": "T5 pill at 44 px", "how": "the pill is set at 52 px"}]}
    expect(director_room.problems(vel) == [], director_room.problems(vel))
    expect(director_room.release(vel) == "round_cap", director_room.release(vel))
    four = room_of([60, 62, 64, 66])
    four["film_id"] = "velocity-2026-12-12-2"
    four["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 4}
    expect(any("no round 4" in w for _, w in director_room.problems(four)), "a fourth velocity round was accepted")
    early = room_of([60, 70])
    early["film_id"] = "velocity-2026-12-12-3"
    early["room"]["rounds"][-1]["moderator"] = {"ended": "cap", "released_round": 2}
    expect(any("cap is round 3" in w for _, w in director_room.problems(early)), "a velocity room capped in round two")
    deck = {**early, "lane": "deck"}
    expect(director_room.max_rounds(deck) == 2, "a deck Reel's room is capped at round two")
    expect(not any("cap is round" in w for _, w in director_room.problems(deck)), "a deck room ends at the cap in round two")


def replay_cut_review_ship(ctx):
    v, m, r, good = ctx.good()
    none = video_gate.check(v, manifest=m, review=None, transcript=SCRIPT)
    other = video_gate.check(v, manifest=m, review={**r, "video_sha256": "0" * 64}, transcript=SCRIPT)
    low = video_gate.check(v, manifest=m, review={**r, "score": 80}, transcript=SCRIPT)
    hard = video_gate.check(v, manifest=m, review={**r, "hard_fails": ["C4"]}, transcript=SCRIPT)
    for bad in (none, other, low, hard):
        expect("cut_review_ship" in ids(bad["problems"]), bad["problems"])
    expect("cut_review_ship" not in ids(good["problems"]), good["problems"])
    # The last cut round ships its best cut (December 17th, 2026): no score bar and no ship verdict at the
    # cut cap, but a wrong fact or a torn face still holds it, and the cap must be on the record.
    earlier = [{"video_sha256": "1" * 64, "score": 71}]
    capped = {**r, "verdict": "hold", "score": 74, "hard_fails": ["no_slideshow_feel"], "released": "cut_cap",
              "round": 2, "earlier_rounds": earlier}
    ships = video_gate.check(v, manifest=m, review=capped, transcript=SCRIPT)
    expect("cut_review_ship" not in ids(ships["problems"]), ships["problems"])
    expect(ships["facts"].get("released_at_cut_cap") is True, ships["facts"])
    for held in ({**capped, "hard_fails": ["wrong_fact_on_screen"]}, {**capped, "hard_fails": ["torn_or_blurry_face"]},
                 {**capped, "round": 1, "earlier_rounds": []}, {**capped, "earlier_rounds": []},
                 {**capped, "items": {**capped["items"], "humans_not_deformed": {"yes": False, "evidence": "x" * 30}}}):
        expect("cut_review_ship" in ids(video_gate.check(v, manifest=m, review=held, transcript=SCRIPT)["problems"]),
               held)


def replay_first_word_by_0_3s(ctx):
    v, m, r, good = ctx.good()
    late = video_gate.check(v, manifest={**m, "voice_spans": [[1.4, 2.8]] + m["voice_spans"][1:]}, review=r,
                            transcript=SCRIPT, skip_transcript=True)
    expect("first_word_by_0_3s" in ids(late["problems"]), late["problems"])
    expect("first_word_by_0_3s" not in ids(good["problems"]), good["problems"])


def replay_no_outro_card(ctx):
    v, m, r, good = ctx.good()
    card = video_gate.check(v, manifest={**m, "end_card_start": 7.8}, review=r, transcript=SCRIPT, skip_transcript=True)
    expect("no_outro_card" in ids(card["problems"]), card["problems"])
    expect("no_outro_card" not in ids(good["problems"]), good["problems"])
    plan = good_plan()
    plan["end_card"] = {"text": "Follow for more"}
    expect("L1" in ids(director_room.problems(plan)), "a plan with an outro card passed")


def replay_captions_readable(ctx):
    v, m, r, good = ctx.good()
    fast = [{"start": 0.2, "end": 1.0, "text": "Harmattan AI signed for a factory in Austin today", "lines": 3,
             "px": 40, "x": 40, "y": 1700, "w": 1000, "h": 200}]
    bad = video_gate.check(v, manifest={**m, "captions": fast}, review=r, transcript=SCRIPT, skip_transcript=True)
    why = dict(bad["problems"]).get("captions_readable", "")
    expect(all(x in why for x in ("characters a second", "lines", "px", "safe area")), bad["problems"])
    expect("captions_readable" not in ids(good["problems"]), good["problems"])


def replay_captions_on_the_voice(ctx):
    # December 10th, 2026: whisper.cpp's word starts put 8 of a velocity post's 19 captions up 4 to 5
    # frames before their word, and the gate passed it. T1 is now measured on the voice stem.
    v, m, r, good = ctx.good()
    early = [dict(c, start=round(c["start"] - 0.15, 2)) for c in captions()]
    bad = video_gate.check(v, manifest={**m, "captions": early}, review=r, transcript=SCRIPT, skip_transcript=True)
    why = dict(bad["problems"]).get("captions_on_the_voice", "")
    expect("frames before its word" in why, bad["problems"])
    expect("captions_on_the_voice" not in ids(good["problems"]), good["problems"])


def replay_reels_readable_pace(ctx):
    import deck_reel
    first_reel = 3.2  # December 2nd, 2026: every slide held 3.2 s and nobody could read it
    holds = deck_reel.plan(["Austin votes", "TSMC asks to limit a school tax", "ERCOT", "Waymo", "HB 1201"])
    expect(min(holds) >= deck_reel.MIN_HOLD > first_reel, f"a slide holds {min(holds):.1f} s")
    expect(deck_reel.hold_for("Tax", False) >= 4.2, "a one word slide holds under 4.2 s")


# ---------------------------------------------------------------- music

def replay_no_two_same_track_back_to_back(ctx):
    import music_rotation as mr
    day = mr.as_date("2026-12-09")
    library = list(mr.ORDER)
    yesterday = next(t for t in library if t not in mr.promised(day))
    allowed, blocked = mr.film_choices(day, library, {"2026-12-08": yesterday})
    expect(yesterday not in allowed and "before" in blocked.get(yesterday, ""), (allowed, blocked))
    decks = [mr.slot("deck", day + timedelta(days=i)) for i in range(30)]
    expect(all(a != b for a, b in zip(decks, decks[1:])), "two deck Reels in a row share a track")


def replay_facebook_has_music(ctx):
    import upload_post_rest as rest
    fb = ctx.d / "fb.mp4"
    fb.write_bytes(b"facebook copy")
    expect(refused(rest.facebook_music_cleared, fb), "a Facebook video with no music sidecar passed")
    fb.with_name(fb.name + ".music.json").write_text(json.dumps({"video_sha256": rest.file_hash(fb),
                                                                 "source": "library"}))
    expect(rest.facebook_music_cleared(fb) == "library", "the Facebook copy with its track was refused")


def replay_macleod_credit_kept(ctx):
    import upload_post_rest as rest
    credit = '\n\nMUSIC\n"Amazing Plan" by Kevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0'
    body = ("Harmattan AI signed for a factory in Austin and the site covers one hundred thousand square feet, "
            "with hiring set to start next spring according to the company. ") * 3
    for platform in ("facebook", "linkedin", "instagram"):
        text = body.strip() + credit
        fixed = caption_gate.repair(platform, text)[0]
        expect("Kevin MacLeod (incompetech.com)" in fixed and "Licensed under Creative Commons: By Attribution 4.0" in fixed,
               f"the MacLeod credit was cut on {platform}")
    expect(refused(rest.facebook_copy_cleared, "t", {"description": credit}, ["library"]) is None,
           "the credit was refused on a video that plays the track")


def replay_no_paid_video_gen(ctx):
    import paid_outputs
    expect(refused(paid_outputs.refuse, paid_outputs.VIDEO_PROBE), "a video model was allowed")
    expect(refused(paid_outputs.refuse_request, "https://example.invalid/v1/models/m:generateContent",
                   {"generationConfig": {"responseModalities": ["VIDEO"]}}), "video output was allowed")
    expect(refused(paid_outputs.refuse, "gemini-2.5-flash-image") is None, "an image model was refused")


# ---------------------------------------------------------------- copy

LONG = ("Harmattan AI signed an agreement for DUNE Austin, a 100,000 square foot manufacturing site in the "
        "city, and the company says it will hire locally for the build starting next spring.")
GOOD_LINKEDIN = (LONG + " " + LONG.replace("Harmattan AI", "The company") + "\n\n"
                 "The city has not set a date for the permit hearing, and the agreement runs ten years.")


def copy_blocks(text, needle, platform="x"):
    found = caption_gate.problems(platform, text)
    expect(any(needle in p for p in found), f"{text[:60]!r} passed: {found}")
    clean = caption_gate.problems("linkedin", GOOD_LINKEDIN)
    expect(not any(needle in p for p in clean), f"good LinkedIn copy refused: {clean}")


def replay_no_thin_or_x_copy_body(ctx):
    x = LONG[:120]
    found = caption_gate.problems("linkedin", x, x_text=x)
    expect(any("headline rather than a post" in p for p in found), found)
    long_x = GOOD_LINKEDIN
    found = caption_gate.problems("facebook", long_x, x_text=long_x)
    expect(any("only the X copy" in p for p in found), found)
    expect(caption_gate.problems("linkedin", GOOD_LINKEDIN, x_text=x) == [],
           caption_gate.problems("linkedin", GOOD_LINKEDIN, x_text=x))


def replay_sources_first_comment_only(ctx):
    for body in (GOOD_LINKEDIN + "\n\nSource. Harmattan AI", GOOD_LINKEDIN + " Source. Harmattan AI"):
        expect(any("sources line" in p for p in caption_gate.problems("linkedin", body)), body[-40:])
        fields = {"title": "Harmattan AI in Austin", "linkedin_description": body}
        msg = refused(caption_gate.gate_fields, "linkedin", "video", "feed", fields)
        moved = "Source. Harmattan AI" not in fields["linkedin_description"] and \
            "Harmattan AI" in fields.get("first_comment", "")
        expect(msg or moved, f"the sources stayed in the LinkedIn body: {fields['linkedin_description'][-60:]!r}")


def replay_linkedin_opening_paragraph(ctx):
    copy_blocks("Short hook.\n\n" + GOOD_LINKEDIN, "LinkedIn opening breaks", platform="linkedin")


def replay_no_follow_daily_line(ctx):
    copy_blocks(LONG + "\nFollow for a new Texas AI story every day", "follow-for-daily", platform="facebook")


def replay_no_dash_colon_semicolon(ctx):
    copy_blocks("The rule — approved Thursday — caps noise.", "em or en dash")
    copy_blocks("Why it counts: a vote.", "a colon")
    copy_blocks("It runs at night; the city says so.", "a semicolon")


def replay_banned_words_pattern_gap_matters(ctx):
    copy_blocks("This matters for every school district in Texas.", "banned word")


def replay_no_not_x_its_y(ctx):
    copy_blocks("It's not a ban, it's a pause on new permits.", '"it is not X, it is Y"')


def replay_no_team_or_agent_disclosure(ctx):
    copy_blocks("Built by our AI agents, every day.", "team size or the agent setup")


def replay_no_genz_slang(ctx):
    copy_blocks("no cap this bill is bussin", "Gen Z slang")
    expect(not caption_gate.problems("x", "A safe bet. The fire was lit by a fault, police said."),
           "plain English refused as slang")


# ---------------------------------------------------------------- distribution

def replay_seven_day_story_rule_per_platform(ctx):
    import story_guard as sg
    day1 = datetime(2026, 12, 7, 9, tzinfo=sg.ZONE)
    told = "Foxconn in Houston will be the first to build NVIDIA's DSX POD containers for Vera Rubin."
    again = "Foxconn Houston builds the first NVIDIA DSX POD units, arriving with Vera Rubin inside."
    items = [{"at": day1, "platform": "instagram", "text": told, "source": "posted", "ids": set()}]
    now = day1 + timedelta(days=1)
    on_ig = sg.check(again, items, now, platform="instagram")
    allowed, why = sg.decide(on_ig, "2026-12-08")
    expect(on_ig["verdict"] == "STORY" and not allowed, f"the repeat on Instagram passed: {why}")
    on_x = sg.check(again, items, now, platform="x")
    expect(on_x["verdict"] == "CLEAR" and sg.decide(on_x, "2026-12-08")[0], "per platform: X was blocked too")


def replay_human_paced_uploads(ctx):
    import pacing
    start = datetime(2026, 12, 7, 21, 36, tzinfo=timezone.utc)
    burst = [start + timedelta(seconds=51 * i) for i in range(8)]
    refusals = [pacing.burst_problems("youtube", burst[:i], burst[i]) for i in range(1, 8)]
    expect(all(refusals), f"a burst upload passed: {refusals}")
    paced = [start + timedelta(minutes=45 * i) for i in range(4)]
    expect(not any(pacing.burst_problems("youtube", paced[:i], paced[i]) for i in range(1, 4)), "paced uploads refused")


def replay_every_story_every_platform_no_threads(ctx):
    import platform_coverage as pc
    import story_guard as sg
    now = datetime(2026, 12, 8, 14, tzinfo=sg.ZONE)
    text = "Harmattan AI signed an agreement for DUNE Austin, a 100,000 square foot manufacturing site."
    items = [{"at": now.replace(hour=6), "platform": "telegram", "text": text, "source": "posted", "ids": set()}]
    out = pc.report(items, now)
    short = [s for s in out["short"] if s["headline"].startswith("Harmattan")]
    expect(short and set(short[0]["missing"]) == set(pc.PLATFORMS) - {"telegram"}, out)
    expect("threads" not in pc.PLATFORMS, "Threads is a Texas platform again")
    expect(refused(caption_gate.gate_fields, "threads", "video", "feed", {"title": GOOD_LINKEDIN}),
           "a Texas Threads post passed")


def replay_video_first(ctx):
    import upload_post_rest as rest
    art = ctx.d / "art.jpg"
    art.write_bytes(b"art")
    manifest = {"repository": "Talonsturgill/TexasAIDocket", "edition_id": "velocity-2026-12-08-1",
                "user": "default", "platform": "linkedin", "placement": "feed", "segment_index": 0,
                "media_type": "photos", "media": [{"path": str(art), "sha256": rest.file_hash(art)}],
                "title": "Harmattan AI in Austin"}
    msg = refused(rest.build, manifest)
    expect(msg and "story video" in msg, f"a still went out as a velocity LinkedIn post: {msg}")


# ---------------------------------------------------------------- run

def enforcer(dotted):
    mod, fn = dotted.split(".")
    return getattr(importlib.import_module(mod), fn)


def main() -> int:
    failed = 0
    seen = set()
    with tempfile.TemporaryDirectory(prefix="quality_rules_") as d:
        ctx = Fixtures(Path(d))
        for r in quality_rules.RULES:
            expect(r["id"] not in seen, "duplicate rule " + r["id"])
            seen.add(r["id"])
            try:
                expect(set(r) == {"id", "owner_words", "date", "kind", "enforced_by", "replay"}, "rule fields")
                expect(r["kind"] in {"video", "plan", "copy", "distribution", "music"}, "rule kind")
                expect(callable(enforcer(r["enforced_by"])), "enforced_by is not a function")
                replay = globals().get(r["replay"])
                expect(callable(replay), "no replay named " + r["replay"])
                replay(ctx)
                print("ok", r["id"])
            except Exception as e:  # noqa: BLE001 - every failure is reported, then the run fails
                failed += 1
                print("FAIL", r["id"], "-", f"{type(e).__name__}: {e}"[:600])
        try:
            res = ctx.good()[3]
            expect(res["ok"], f"the good cut is refused: {res['problems']} {res['facts']}")
            print("ok good_cut_ships")
        except Exception as e:  # noqa: BLE001
            failed += 1
            print("FAIL good_cut_ships -", str(e)[:600])
    print(f"quality_rules: {len(quality_rules.RULES)} rules, " + ("all replays blocked" if not failed else f"{failed} failed"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
