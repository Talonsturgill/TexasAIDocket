# One-off story queue

One folder per story, `oneoff/stories/<slug>/story.json`, in the story kit's schema
(`oneoff/kit/storykit.py`), with its plates beside it. Put the slug in a slot of `oneoff/plan.json`.

The nightly Texas run ("One-off voice queue" in `prompts/daily_routine.md` on main) runs
`oneoff/run.py` on this branch. It writes `oneoff/out/<slug>/voice/` (Gemini TTS takes and
`manifest.json`) and `oneoff/out/<slug>/music/` (the track or Lyria beat and `track.json`), then
commits and pushes to this branch only. A story with a voice manifest and a track record is done.

This branch is scratch. It is never merged and never opened as a pull request.
