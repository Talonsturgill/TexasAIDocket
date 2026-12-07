#!/usr/bin/env python3
"""TEST for oneoff/run.py with no network: Gemini TTS, Lyria and the track downloads are stubbed.

    KIT_REPO=<checkout of main> python3 oneoff/test_run.py

Two dummy stories in a temporary queue (slot 1 a Kevin MacLeod track, slot 2 a Lyria beat) go through
the real run(): the kit's real `voice` command with reel_voice's Gemini calls patched, the real
velocity download with its fetch patched to write the exact listed size, and the real make_beat with
a stand-in generator. Then it checks the outputs, that a second run does nothing, that a failing
story is reported while the other goes on, that a commit lands as the owner on a scratch branch,
and that run() refuses any branch but oneoff/voice-*. Nothing touches this branch or the network.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run  # noqa: E402

fails = []


def ok(label, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + label + (f"  {detail}" if detail and not cond else ""))
    if not cond:
        fails.append(label)


def dummy_story(d: Path, slug: str, place: str) -> None:
    d.mkdir(parents=True)
    rng = np.random.default_rng(len(slug))
    scenes = []
    for i in range(1, 4):
        a = (rng.random((1350, 1080, 3)) * 60 + [40, 30, 90]).astype("uint8")
        Image.fromarray(a).save(d / f"scene-{i:02d}-plate.png")
        scenes.append({"plate": f"scene-{i:02d}-plate.png", "kicker": "Kit test",
                       "headline": f"{place} test scene {i} weighs a placeholder plan",
                       "body": f"Placeholder body for scene {i} in {place}. It is a second sentence."})
    story = {"id": slug, "date": "2026-12-07", "accent": "#E0956A", "kicker": "Kit test", "scenes": scenes,
             "hero": "scene-01-plate.png", "pin": {"title": f"{place} test pin", "subtitle": "Placeholder"},
             "card": {"kicker": "Kit test", "headline": f"{place} weighs a placeholder plan"},
             "end": {"headline": "Placeholder end", "body": "Test only."}}
    (d / "story.json").write_text(json.dumps(story, indent=1))


def main() -> int:
    repo = run.kit_repo()
    m = run.load_modules(repo)
    rv = m.storykit.reel_voice
    calls = {"tts": 0, "fetch": 0, "lyria": 0}

    def synth(line, key):
        calls["tts"] += 1
        return rv.stub_synth(line)

    rv.gemini_synth = synth
    heard = {}
    rv.gemini_transcribe = lambda x, r, key: heard.get("text", "")
    real_voice_lines = rv.voice_lines

    def voice_lines(lines, synth_fn, transcribe):     # an exact transcript of whatever was read
        heard["text"] = " ".join(lines)
        return real_voice_lines(lines, synth_fn, transcribe)

    rv.voice_lines = voice_lines
    os.environ["GEMINI_API_KEY"] = "test-only-placeholder"
    sizes = {t["id"]: t["size_bytes"] for t in m.velocity.pool()}

    def fetch(url, dest):
        calls["fetch"] += 1
        tid = Path(dest).stem                         # velocity.download writes <id>.part
        Path(dest).write_bytes(b"\0" * sizes[tid])

    def beat(prompt, out):
        calls["lyria"] += 1
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=frequency=220:duration=8",
                        "-c:a", "libmp3lame", "-b:a", "128k", str(out)], check=True)
        return out

    run.FETCH, run.LYRIA_GENERATOR = fetch, beat

    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        run.STORIES, run.OUT, run.PLAN = t / "stories", t / "out", t / "plan.json"
        run.HERE = t
        plan = json.loads((HERE / "plan.json").read_text())
        plan["slots"][0]["slug"], plan["slots"][1]["slug"] = "dummy-a", "dummy-b"
        plan["slots"][1]["lyria"] = True
        run.PLAN.write_text(json.dumps(plan))
        dummy_story(run.STORIES / "dummy-a", "dummy-a", "Lubbock")
        dummy_story(run.STORIES / "dummy-b", "dummy-b", "Amarillo")
        now = datetime(2026, 12, 7, 5, 30, tzinfo=timezone.utc)

        rc = run.run(commit=False, now=now)
        ok("both dummies voiced and scored, exit 0", rc == 0, str(rc))
        for slug in ("dummy-a", "dummy-b"):
            man = json.loads((run.OUT / slug / "voice" / "manifest.json").read_text())
            ok(f"{slug}: voice manifest with takes on disk and a clean soundcheck",
               man["lines"] and all((run.OUT / slug / "voice" / v["file"]).is_file() for v in man["lines"].values())
               and man["accuracy"] is not None and man["accuracy"] >= rv.ACCURACY_FLOOR, str(man.get("accuracy")))
        a = json.loads((run.OUT / "dummy-a" / "music" / "track.json").read_text())
        ok("slot 1 got a pool track at its exact size with a CC BY credit",
           a["id"] in sizes and (run.OUT / "dummy-a" / "music" / a["file"]).stat().st_size == sizes[a["id"]]
           and "CC BY 4.0" in a["credit"] and a["lyria"] is False)
        night = m.velocity.target_day(now)
        tonight = {m.velocity.picks(night, n)[0] for n in range(1, 4)}
        ok("the track is not one of the run's own velocity posts tonight", a["id"] not in tonight)
        ok("the track is not one the velocity lane played in the last three days",
           a["id"] not in run.velocity_tracks(m, repo, night.replace(day=night.day - 1)))
        b = json.loads((run.OUT / "dummy-b" / "music" / "track.json").read_text())
        ok("slot 2 got a Lyria beat in a LinkedIn lane with no credit",
           b["lyria"] is True and b["source"] == "lyria" and b["credit"] == ""
           and b["lane"] in m.fbm.PLATFORM_LANES["linkedin"] and (run.OUT / "dummy-b" / "music" / "beat.mp3").is_file())
        ok("Gemini TTS, the download and Lyria were each called (stubbed)",
           calls["tts"] > 0 and calls["fetch"] >= 1 and calls["lyria"] == 1, str(calls))

        before = dict(calls)
        rc = run.run(commit=False, now=now)
        ok("a second run does nothing and exits 0", rc == 0 and calls == before, f"{rc} {calls}")

        dummy_story(run.STORIES / "dummy-c", "dummy-c", "Waco")
        (run.STORIES / "dummy-c" / "scene-02-plate.png").unlink()          # a broken story
        dummy_story(run.STORIES / "dummy-d", "dummy-d", "Tyler")
        rc = run.run(commit=False, now=now)
        ok("a failing story is reported (exit 1) while the next one still finishes",
           rc == 1 and not run.voice_done("dummy-c") and run.voice_done("dummy-d") and run.music_done("dummy-d"))
        ids = [json.loads(f.read_text()).get("id") for f in run.OUT.glob("*/music/track.json")]
        ids = [i for i in ids if i]
        ok("every Kevin MacLeod track in the queue is different", len(ids) == len(set(ids)), str(ids))

        # A commit on a throwaway scratch repo, as the owner, never pushed.
        g = t / "g"
        subprocess.run(["git", "init", "-q", "-b", "oneoff/voice-test", str(g)], check=True)
        (g / "oneoff" / "out" / "x").mkdir(parents=True)
        (g / ".gitignore").write_text("out/\n")                     # as the Docket's own .gitignore does
        (g / "oneoff" / "out" / "x" / "f.txt").write_text("x")
        run.ROOT = g
        msg = run.commit_and_push(["x: done"], push=False)
        author = subprocess.run(["git", "log", "-1", "--format=%an <%ae>|%cn|%B"], cwd=g, capture_output=True,
                                text=True).stdout
        ok("outputs commit as Talon Sturgill with no Claude attribution",
           "committed" in msg and author.startswith("Talon Sturgill <Talon.sturgill@gmail.com>|Talon Sturgill")
           and "claude" not in author.lower() and "anthropic" not in author.lower(), author)
        ok("nothing new means no commit", run.commit_and_push([], push=False) == "nothing new to commit")
        subprocess.run(["git", "checkout", "-q", "-b", "main"], cwd=g, check=True)
        ok("run() refuses a branch that is not oneoff/voice-*", run.run(commit=False, now=now) == 2)

    print(f"{'FAILED' if fails else 'passed'}: {len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
