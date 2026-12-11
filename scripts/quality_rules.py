#!/usr/bin/env python3
"""Every correction the owner has made to the Texas posts and videos, as a named rule.

Owner, December 6th, 2026: "if I have rules and I give them to you and you put them in your notes
and in your instructions, then why the fuck would you not put them in the code?" And December 8th,
2026: "make our automations so good that I don't have to manually do this every day."

Each rule names the function that blocks it (`enforced_by`, as module.function in scripts/) and the
replay in scripts/quality_rules_test.py that rebuilds the past failure and shows that function
refusing it. A rule with no blocking function and no replay does not belong in this list.

This file is data only and imports nothing from scripts/, so director_room.py and video_gate.py can
import it for the rule ids without a cycle.

    python3 scripts/quality_rules.py list
"""
from __future__ import annotations

import sys

WATCH = "all I want is for you to watch and listen to the video before it goes out and make sure it's good"
STILL = "Why did you take a still image and add a voice on it and music and call it a video?"
WRITING = "owner writing rules"
STUDY = "I need you to study what makes good video."


def _r(id, kind, enforced_by, date, owner_words=""):
    return {"id": id, "owner_words": owner_words, "date": date, "kind": kind,
            "enforced_by": enforced_by, "replay": "replay_" + id}


RULES = [
    # ---- the finished cut, measured (scripts/video_gate.py)
    _r("music_from_frame_zero", "video", "video_gate.check", "2026-12-08",
       "the music doesn't like really come in until the end"),
    _r("voice_clear_over_ducked_music", "video", "video_gate.check", "2026-12-08",
       "the voice is clashing with the music"),
    _r("sound_loudness", "video", "video_gate.check", "2026-12-08", WATCH),
    _r("no_silent_gaps", "video", "video_gate.check", "2026-12-08", WATCH),
    _r("no_stray_sounds", "video", "video_gate.check", "2026-12-08", WATCH),
    _r("voice_reads_script", "video", "video_gate.check", "2026-12-08", WATCH),
    _r("every_video_voiced", "video", "video_gate.check", "2026-12-05",
       "idk why ur not using gemini tts and giving voice to the videos"),
    _r("pinterest_no_music", "music", "upload_post_rest.pinterest_music_cleared", "2026-12-03",
       "No music on Pinterest"),
    _r("video_spec", "video", "video_gate.check", "2026-12-08", WATCH),
    _r("no_still_as_video", "video", "video_gate.check", "2026-12-08", STILL),
    _r("no_frozen_stretch", "video", "video_gate.check", "2026-12-08", STILL),
    _r("opening_moves", "video", "video_gate.check", "2026-12-08", STILL),
    _r("frames_look_right", "video", "video_gate.check", "2026-12-08", STILL),
    # ---- the plan, argued before anything renders (scripts/director_room.py)
    _r("director_room_before_render", "plan", "director_room.approved", "2026-12-08",
       "an actual, like, producers and directors room where it actually gets planned out. Step by step, "
       "scene by scene, and actually critiqued"),
    _r("characters_act_the_words", "plan", "director_room.problems", "2026-12-08",
       "characters sliding on screen that are completely irrelevant to the words being said"),
    _r("no_slideshow_feel", "plan", "director_room.problems", "2026-12-08",
       "you keep on trying to get into like slideshows"),
    _r("actions_on_accent_words", "plan", "director_room.timing", "2026-12-09",
       "characters sliding on screen that are completely irrelevant to the words being said"),
    _r("room_ran_as_playbook", "plan", "director_room.room_problems", "2026-12-09",
       "Like a debate room, like a moderator's room, like a director's cut room, like where adversarial "
       "argument can happen"),
    _r("judge_checklist_to_generator", "plan", "director_room.checklist", "2026-12-10"),
    _r("first_word_by_0_3s", "video", "video_gate.check", "2026-12-09", STUDY),
    _r("no_outro_card", "video", "video_gate.check", "2026-12-09", STUDY),
    _r("captions_readable", "video", "video_gate.check", "2026-12-09", STUDY),
    _r("captions_on_the_voice", "video", "video_gate.check", "2026-12-10", STUDY),
    _r("cut_review_ship", "video", "video_gate.check", "2026-12-08",
       "make our automations so good that I don't have to manually do this every day"),
    _r("reels_readable_pace", "video", "deck_reel.hold_for", "2026-12-02"),
    # ---- music
    _r("no_two_same_track_back_to_back", "music", "music_rotation.film_choices", "2026-12-05",
       "no two posts ever should use like the same track back to back"),
    _r("facebook_has_music", "music", "upload_post_rest.facebook_music_cleared", "2026-12-06",
       "I don't want to use it for every single post"),
    _r("macleod_credit_kept", "music", "caption_gate.repair", "2026-12-03",
       "that was just for Pinterest... our Kevin MacLeod track that we were giving attributions for"),
    _r("no_paid_video_gen", "video", "paid_outputs.refuse", "2026-12-08",
       "Don't you ever burn money and receive no output"),
    # ---- copy (scripts/caption_gate.py)
    _r("no_thin_or_x_copy_body", "copy", "caption_gate.problems", "2026-12-06",
       "if I have rules and I give them to you ... then why the fuck would you not put them in the code?"),
    _r("sources_first_comment_only", "copy", "caption_gate.gate_fields", "2026-12-06",
       "I previously told you to put the sources in as the first comment"),
    _r("linkedin_opening_paragraph", "copy", "caption_gate.problems", "2026-12-06"),
    _r("no_follow_daily_line", "copy", "caption_gate.problems", "2026-12-03",
       "makes our publication just seem like an automation"),
    _r("no_dash_colon_semicolon", "copy", "caption_gate.problems", "2026-12-02", ""),
    _r("banned_words_pattern_gap_matters", "copy", "caption_gate.problems", "2026-09-27", ""),
    _r("no_not_x_its_y", "copy", "caption_gate.problems", "2026-09-27", ""),
    _r("no_team_or_agent_disclosure", "copy", "caption_gate.problems", "2026-12-05",
       "we would never say that publicly"),
    _r("no_genz_slang", "copy", "caption_gate.problems", "2026-12-05", "it's got to be subtle"),
    # ---- distribution
    _r("seven_day_story_rule_per_platform", "distribution", "story_guard.decide", "2026-12-08",
       "It should be per platform on the deduplication checks"),
    _r("human_paced_uploads", "distribution", "pacing.burst_problems", "2026-12-08",
       "No platform should upload things faster than a human can"),
    _r("every_story_every_platform_no_threads", "distribution", "platform_coverage.report", "2026-12-08",
       "When did I ever tell you to put stories on only 1 platform and not across all platforms?"),
    _r("video_first", "distribution", "upload_post_rest.build", "2026-12-08", "I want, like, video first."),
]

IDS = tuple(r["id"] for r in RULES)


def by_id() -> dict[str, dict]:
    return {r["id"]: r for r in RULES}


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] != ["list"]:
        print("usage: quality_rules.py list", file=sys.stderr)
        return 2
    for r in RULES:
        print(f"{r['id']:<40} {r['kind']:<13} {r['enforced_by']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
