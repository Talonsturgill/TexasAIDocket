# The room, step by step

Every Texas video runs these steps. No step is skipped for a batch: every film in a batch gets its
own full room. The agents are in `.claude/agents/film-*.md`, the rubric is `knowledge/shared/video/PLAYBOOK.md`.

1. **Brief.** `film-producer` writes `brief.json` and the source sheet. `film-fact-checker` signs every claim.
2. **Beats.** `film-director` breaks the story into five to eight beats, worked back from the payoff
   frame, each linked to the next by BUT or THEREFORE.
3. **Script and voice.** Write for the ear, render the Gemini TTS voice once, align it to word
   timestamps (`words.json`). Save the paid take before anything else.
4. **Scene plan.** `film-director` writes `scene_plan.json` in the template of section 5. Then
   `python3 scripts/director_room.py check scene_plan.json --script vo_script.txt --plan-only` and
   `python3 scripts/director_room.py timing scene_plan.json --words words.json` until both pass.
5. **Animatic.** Render a draft with the real voice, timing and music.
6. **The room.** The naive viewer, critic A, critic B and the fact checker each write notes alone.
   The director answers every note. The judge scores the plan. The moderator records the round in
   `scene_plan.json` under `room`, with `playbook_sha256` from `director_room.py playbook`, and ends it
   on pass or sends it back. Five rounds at most (owner, December 9th, 2026, enforced in
   `director_room.py`, ahead of the playbook's older three-round line): before round five a plan under
   the bar goes round again with every note fixed. In round five, if it still has not passed, the
   moderator ends the room at the cap (`ended: "cap"`), names the best-scoring round in
   `released_round`, restores that round's plan, fixes each of its judge hard fails on it and records
   each under `moderator.fixed` as `{hard_fail, how}`. That plan is sealed and ships. There is no sixth
   round and no hold. **A velocity film (`film_id` `velocity-...`) has three rounds, not five** (December
   11th, 2026, `director_room.LANE_MAX_ROUNDS`): round three ends at the cap the same way, and the upload
   gate holds that cut to the released round's own score (`video_gate.released_at_cap`).
   `prompts/velocity_routine.md` THE BOUNDS sets who sits in each velocity round: one
   `velocity-room-critic` holding the four critic seats (each note tagged with its role), the post agent
   as director, and one `velocity-room-judge` that scores and moderates, resumed across the rounds.
7. **Seal.** `python3 scripts/director_room.py approve scene_plan.json --script vo_script.txt`.
   Renderers refuse any plan that is not sealed or was edited after sealing.
8. **Final render.** The renderer writes `<video>.render.json` beside the cut: lane, script,
   voice_spans, stems {voice, music}, music, sfx_cues, plan, plan_sha256, beats from
   `director_room.py timing`, captions with their boxes, take {voice_sha256, transcript}.
   Loudness -14 LUFS for films and -16 LUFS for narrated Reels, true peak -1 dBTP, music from frame 0, no outro card.
9. **Dailies.** `python3 scripts/video_gate.py frames <video> <dir>`, then `film-judge` watches the
   frames and writes `<video>.review.json`. `python3 scripts/video_gate.py check <video>` must pass,
   and the Pinterest copy with `--kind pinterest`.
10. **Publish.** `upload_post_rest.py` runs the gate again on the exact file for every platform. A
    cut that fails is held, never posted, and the reason goes in the run report.
