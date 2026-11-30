#!/usr/bin/env python3
"""Turn the released deck slides into a short vertical Reel.

Owner, November 30th, 2026: the daily deck also ships as a 20 to 30 second video with motion
and sound. The Reel goes to Instagram, Facebook and YouTube Shorts; LinkedIn and TikTok keep
the carousel. Thirty days of analytics read that day showed image decks reaching 0 to 10
people each on Instagram and Facebook while Reels from the same accounts reached about 1,200.

What it does, and what it never does:
- Every slide is shown whole, in order, on a 1080x1920 frame. The slide sits centred at full
  width over a blurred, darkened copy of itself, so no text is ever cropped.
- Each slide eases in from 94% to 100% of the frame width (a slow push), and slides cross-fade.
- A music bed from a licence the brand may use runs under it, faded in and out and normalised
  to about -16 LUFS.
- It never edits the artwork, never adds words and never exceeds 59 seconds.

Usage:
  python3 scripts/deck_reel.py --out reel.mp4 --music path/to/bed.wav slide-01.png slide-02.png ...
  python3 scripts/deck_reel.py --selftest
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

W, H, FPS = 1080, 1920, 30
MAX_SECONDS = 59.0


def run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-8:])
        raise SystemExit(f"deck_reel: ffmpeg failed\n{tail}")


def probe(path: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration:stream=codec_type,width,height", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def plan(n: int, first: float, each: float, fade: float) -> list[float]:
    """Seconds each slide is on screen, shrunk evenly if the whole would pass the cap."""
    holds = [first] + [each] * (n - 1)
    total = sum(holds) - fade * (n - 1)
    if total > MAX_SECONDS:
        k = (MAX_SECONDS - 0.5 + fade * (n - 1)) / sum(holds)
        holds = [h * k for h in holds]
    return holds


def segment(slide: Path, seconds: float, out: Path) -> None:
    grow = f"trunc({W}*(0.94+0.06*min(t/{seconds:.3f}\\,1))/2)*2"
    graph = (
        f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
        f"boxblur=40:3,eq=brightness=-0.22:saturation=0.8[bg];"
        f"[0:v]scale={W}:-2,scale=w='{grow}':h=-2:eval=frame[fg];"
        f"[bg][fg]overlay=x=(W-w)/2:y=(H-h)/2:eval=frame,format=yuv420p,fps={FPS}[v]"
    )
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(FPS), "-t", f"{seconds:.3f}",
         "-i", str(slide), "-filter_complex", graph, "-map", "[v]", "-an",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", str(FPS), str(out)])


def build(slides: list[Path], out: Path, music: Path | None, first: float, each: float, fade: float) -> dict:
    if not slides:
        raise SystemExit("deck_reel: no slides given")
    for s in slides:
        if not s.is_file():
            raise SystemExit(f"deck_reel: {s} is missing")
    holds = plan(len(slides), first, each, fade)
    with tempfile.TemporaryDirectory(prefix="deck_reel_") as tmp:
        parts = []
        for i, (slide, sec) in enumerate(zip(slides, holds)):
            p = Path(tmp) / f"seg{i:02d}.mp4"
            segment(slide, sec, p)
            parts.append(p)
        total = sum(holds) - fade * (len(slides) - 1)
        cmd = ["ffmpeg", "-y", "-v", "error"]
        for p in parts:
            cmd += ["-i", str(p)]
        if music:
            cmd += ["-stream_loop", "-1", "-i", str(music)]
        chain, last, offset = [], "0:v", 0.0
        for i in range(1, len(parts)):
            offset += holds[i - 1] - fade
            label = f"x{i}"
            chain.append(f"[{last}][{i}:v]xfade=transition=fade:duration={fade:.3f}:offset={offset:.3f}[{label}]")
            last = label
        if not chain:
            chain.append("[0:v]null[x0]")
            last = "x0"
        graph = ";".join(chain)
        maps = ["-map", f"[{last}]"]
        if music:
            a = len(parts)
            graph += (f";[{a}:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.6,"
                      f"afade=t=out:st={max(total - 1.5, 0):.3f}:d=1.5,loudnorm=I=-16:TP=-1.5:LRA=11,"
                      f"aresample=48000[a]")
            maps += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
        cmd += ["-filter_complex", graph, *maps, "-t", f"{total:.3f}", "-c:v", "libx264",
                "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-movflags", "+faststart", str(out)]
        run(cmd)
    meta = probe(out)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    dur = float(meta["format"]["duration"])
    facts = {"path": str(out), "seconds": round(dur, 2), "width": v["width"], "height": v["height"],
             "slides": len(slides), "audio": any(s["codec_type"] == "audio" for s in meta["streams"])}
    if (v["width"], v["height"]) != (W, H):
        raise SystemExit(f"deck_reel: rendered {v['width']}x{v['height']}, not {W}x{H}")
    if dur > MAX_SECONDS + 0.2:
        raise SystemExit(f"deck_reel: rendered {dur:.1f}s, over the {MAX_SECONDS:.0f}s cap")
    if music and not facts["audio"]:
        raise SystemExit("deck_reel: the music bed did not make it into the file")
    return facts


def selftest() -> int:
    if not shutil.which("ffmpeg"):
        print("deck_reel selftest: ffmpeg missing")
        return 1
    with tempfile.TemporaryDirectory(prefix="deck_reel_test_") as tmp:
        t = Path(tmp)
        slides = []
        for i, colour in enumerate(["red", "navy", "darkgreen"]):
            p = t / f"s{i}.png"
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c={colour}:s=864x1080",
                 "-frames:v", "1", str(p)])
            slides.append(p)
        bed = t / "bed.wav"
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "sine=frequency=220:duration=4", str(bed)])
        facts = build(slides, t / "reel.mp4", bed, 3.5, 3.2, 0.4)
        want = 3.5 + 3.2 * 2 - 0.4 * 2
        ok = (facts["width"], facts["height"]) == (W, H) and facts["audio"] and abs(facts["seconds"] - want) < 0.25
        holds = plan(40, 3.5, 3.2, 0.4)
        capped = sum(holds) - 0.4 * 39 <= MAX_SECONDS
        print(f"  {'ok' if ok else 'FAIL'}   three slides render to {W}x{H} with sound, {facts['seconds']}s (want {want:.1f}s)")
        print(f"  {'ok' if capped else 'FAIL'}   a forty-slide deck is held under {MAX_SECONDS:.0f}s")
        good = ok and capped
    print("deck_reel selftest: " + ("clean" if good else "FAILED"))
    return 0 if good else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slides", nargs="*", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--music", type=Path)
    ap.add_argument("--first", type=float, default=3.5, help="seconds on the cover slide")
    ap.add_argument("--each", type=float, default=3.2, help="seconds on every later slide")
    ap.add_argument("--fade", type=float, default=0.4)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.out:
        ap.error("--out is required")
    print(json.dumps(build(a.slides, a.out, a.music, a.first, a.each, a.fade)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
