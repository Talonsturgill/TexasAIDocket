#!/usr/bin/env python3
"""Facebook gets its own music: an original bed made for each post, never a library track.

Owner, December 6th, 2026: "On those Facebook posts that you posted, I got blasted with people
claiming monetary claims on the music ... I have to submit disputes and stuff like that."

What was measured that day. Every Texas video on Facebook carried a Kevin MacLeod track under CC BY
4.0 with its credit. Facebook's Rights Manager matches audio, not credits, and MacLeod's library is
one of the most re-registered catalogues on it, so other parties' claims land on our Reels and the
owner has to dispute each one by hand. Attribution licensed music does not fix that: any CC BY
track can be registered by someone else. Meta's Sound Collection is only reachable signed in to a
browser, so a nightly routine cannot fetch it.

What is true now. Facebook gets a copy of each video whose bed is original music generated for that
one post by Google's Lyria model through the Gemini API (the same GEMINI_API_KEY the voice uses). A
bed nobody else has can match nobody's reference file, so it cannot draw a claim, and no two posts
can share a track. Every other platform keeps the MacLeod track and its credit (owner, December 3rd,
2026) and Pinterest stays silent. The Facebook copy credits no library track, and its sidecar
`<file>.music.json` records its SHA-256 and `source` (`lyria`, or `none` when the bed could not be
made, in which case it carries only the voice and sound effects it was built from, or silence).
Both repositories' Upload-Post helpers refuse a Facebook video without a matching sidecar, and
refuse a Facebook caption that credits Kevin MacLeod.

SWITCHED OFF BY DEFAULT (December 6th, 2026). Nobody has heard a generated bed yet and each one is
a paid call, so generation runs only when `FACEBOOK_MUSIC_BEDS=1` is set in the environment. With
the switch off every Facebook copy carries the narration and sound effects it was built from, or
silence, with `source` `none` and no API call. The library-track guard stays on either way.

The sound (owner, same call, as the leader of the taste): music that sounds current, that a room
can move to, "not super hood", with variety from post to post and "five to seven types". So the
bed comes from one of six lanes, picked by the story's mood:

    pop_dance              upbeat modern pop and dance, the default and most posts
    melodic_hiphop         clean melodic hip hop groove, polished, never hard or gritty
    warm_house             warm deep house with a soft four on the floor
    cinematic_electronic   big, serious stories: lawsuits, outages, emergencies
    disco_pop              funky disco pop for light stories
    trapsoul               smooth moody R&B in the trapsoul style the owner named (think Bryson
                           Tiller, never hard trap), a rare test only, judged by views

Prompts never name an artist (the API refuses that, and the sound should be ours). LinkedIn takes
only pop_dance, warm_house and cinematic_electronic if it ever gets these beds (`PLATFORM_LANES`);
today only Facebook does. The pick is a pure function of the story text and the post's own seed,
so two routines running at the same minute agree, and it never reads the network.

    python3 scripts/facebook_music.py copy --from <no-music copy> --out <facebook copy> --text "<headline>" --seed <id>
    python3 scripts/facebook_music.py segment --from <facebook copy> --out-dir <dir> --max 59
    python3 scripts/facebook_music.py lane --text "<headline>" --seed <id>
    python3 scripts/facebook_music.py --self-test

TexasAIDocket and TexasAIDispatch carry this file byte for byte.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "lyria-3.5"                     # full songs, about two minutes; the clip model stops at 30 s
SOURCES = {"lyria", "none"}             # what a Facebook video's sidecar may say it carries
RATE = 48000
BEDS_SWITCH = "FACEBOOK_MUSIC_BEDS"  # generation runs only when this is "1"; off by default
LUFS_ALONE = -15.0                      # a bed with no voice over it, like the deck Reel's music
BED_UNDER_VOICE_DB = 11.0               # the bed between lines, below the voice's loudness
LIBRARY_CREDIT = re.compile(r"kevin\s+macleod|incompetech", re.I)

LANES = {
    "pop_dance": {
        "weight": 5,
        "prompt": "An upbeat modern pop and dance instrumental, 118 BPM, bright and confident. Punchy "
                  "kick, crisp claps on two and four, a bouncy synth bass line, shimmering plucked "
                  "synths and warm chords, polished radio-ready production that makes people move.",
    },
    "melodic_hiphop": {
        "weight": 2,
        "prompt": "A clean melodic hip hop instrumental, 92 BPM, smooth and confident with a head-nodding "
                  "groove. Warm electric piano chords, a round sub bass, a tight snare and soft swung hi "
                  "hats, polished and upscale, playful rather than hard or gritty.",
    },
    "warm_house": {
        "weight": 2,
        "prompt": "A warm deep house instrumental, 122 BPM, smooth and stylish. A soft four on the floor "
                  "kick, rolling bass, airy chords, gentle percussion and a lifted feel-good mood, "
                  "modern and polished.",
    },
    "cinematic_electronic": {
        "weight": 1,
        "prompt": "A modern cinematic electronic instrumental, 100 BPM, focused and urgent with momentum. "
                  "Pulsing synth arpeggios, a deep driving bass, tight electronic drums and swelling pads, "
                  "serious and premium without being dark or scary.",
    },
    "disco_pop": {
        "weight": 1,
        "prompt": "A funky disco pop instrumental, 116 BPM, joyful and fun. Groovy slap-style bass, "
                  "chicken-scratch rhythm guitar, a tight four on the floor beat, handclaps and sparkling "
                  "string stabs, modern polished production.",
    },
    "trapsoul": {
        "weight": 0.5,                  # a rare test (owner: "pump the brakes"), judged by views
        "prompt": "A smooth moody R&B instrumental in a trapsoul style, 70 BPM, late-night and silky. Lush "
                  "reverb-soaked electric piano, a deep warm 808 bass, soft rolling hi hats and a gentle "
                  "snare, melodic and refined, never aggressive or hard.",
    },
}
PLATFORM_LANES = {
    "facebook": tuple(LANES),
    "linkedin": ("pop_dance", "warm_house", "cinematic_electronic"),
}
SERIOUS = re.compile(r"\b(lawsuits?|sues?|sued|suing|court|judge|indict\w*|charged|arrest\w*|outage\w*|"
                     r"cyber\w*|breach\w*|hack\w*|ransomware|attack\w*|died|deaths?|dead|killed|fatal\w*|"
                     r"crash\w*|fires?|wildfires?|floods?|storms?|hurricane\w*|tornado\w*|emergenc\w*|"
                     r"disasters?|shooting|investigat\w*|probe|fraud|scam\w*|ban(s|ned)?|recall\w*|"
                     r"layoffs?|surveillance|warning|shut\s?down|went dark)\b", re.I)
LIGHT = re.compile(r"\b(robots?|drones?|deliver\w*|dinner|pizza|food|festival|fair|students?|kids|school "
                   r"project|wins?|won|award\w*|record|launch\w*|celebrat\w*|fun|game\w*|music|art|pets?|"
                   r"dogs?|cats?|zoo|holiday\w*|christmas|football|rodeo|moon|space|rocket\w*)\b", re.I)
MOOD_LANES = {
    "serious": {"cinematic_electronic": 4, "warm_house": 1, "melodic_hiphop": 1},
    "light": {"pop_dance": 3, "disco_pop": 3, "warm_house": 1, "melodic_hiphop": 1},
    "neutral": {name: lane["weight"] for name, lane in LANES.items()},
}


# ------------------------------------------------------------------------------- the pick

def mood(text: str) -> str:
    serious, light = len(SERIOUS.findall(text or "")), len(LIGHT.findall(text or ""))
    if serious and serious >= light:
        return "serious"
    return "light" if light else "neutral"


def unit(seed: str) -> float:
    """A stable number in [0, 1) from the post's seed."""
    return int(hashlib.sha256(str(seed).encode("utf-8")).hexdigest()[:12], 16) / float(1 << 48)


def pick_lane(text: str, seed: str, platform: str = "facebook") -> str:
    allowed = PLATFORM_LANES.get(platform, PLATFORM_LANES["facebook"])
    weights = {k: v for k, v in MOOD_LANES[mood(text)].items() if k in allowed}
    if not weights:
        weights = {k: LANES[k]["weight"] for k in allowed}
    total, at = sum(weights.values()), unit(seed)
    run = 0.0
    for name in sorted(weights):
        run += weights[name] / total
        if at < run:
            return name
    return sorted(weights)[-1]


def prompt_for(lane: str, seconds: float, under_voice: bool) -> str:
    length = int(math.ceil(seconds)) + 6
    parts = [LANES[lane]["prompt"],
             "Instrumental only: no vocals, no vocal chops, no lyrics, no spoken words.",
             f"About {length} seconds long. It starts on the groove within the first second with no slow "
             "intro, holds steady energy all the way through and ends cleanly."]
    if under_voice:
        parts.append("It sits under a spoken voiceover, so keep the midrange open and avoid a busy lead "
                     "melody that would compete with speech.")
    return " ".join(parts)


# ------------------------------------------------------------------------------- the model

def find_audio(js) -> str | None:
    """The base64 audio in an Interactions or generateContent response, wherever it sits."""
    if isinstance(js, dict):
        if js.get("type") == "audio" and isinstance(js.get("data"), str):
            return js["data"]
        inline = js.get("inline_data") or js.get("inlineData")
        if isinstance(inline, dict) and str(inline.get("mime_type") or inline.get("mimeType") or "").startswith("audio"):
            return inline.get("data")
        for value in js.values():
            found = find_audio(value)
            if found:
                return found
    elif isinstance(js, list):
        for value in js:
            found = find_audio(value)
            if found:
                return found
    return None


def generate(prompt: str, out: Path, key: str, model: str = MODEL, attempts: int = 3) -> Path:
    """One Lyria call, with a short wait and retry on 429 and 5xx. Writes the encoded audio to out."""
    body = json.dumps({"model": model, "input": prompt}).encode("utf-8")
    last = ""
    for attempt in range(1, attempts + 1):
        req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                     headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            with urllib.request.urlopen(req, timeout=420) as r:
                js = json.loads(r.read().decode("utf-8"))
            data = find_audio(js)
            if not data:
                raise RuntimeError("the response carried no audio: " + json.dumps(js)[:300])
            out.write_bytes(base64.b64decode(data))
            return out
        except urllib.error.HTTPError as exc:
            last = f"HTTP {exc.code}: {exc.read().decode('utf-8', 'replace')[:300]}"
            if exc.code != 429 and exc.code < 500:
                break
        except (urllib.error.URLError, TimeoutError, OSError, ValueError, RuntimeError) as exc:
            last = str(exc)[:300]
        time.sleep(10 * attempt)
    raise RuntimeError(f"Lyria ({model}) made no bed: {last}")


# ------------------------------------------------------------------------------- audio

def probe(path: Path) -> dict:
    return json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json",
                                      str(path)], check=True, capture_output=True, text=True).stdout)


def seconds_of(path: Path) -> float:
    return float(probe(path)["format"]["duration"])


def has_audio(path: Path) -> bool:
    return any(s.get("codec_type") == "audio" for s in probe(path)["streams"])


def lufs(path: Path) -> float | None:
    proc = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                          capture_output=True, text=True)
    found = re.findall(r"I:\s+(-?[\d.]+|-inf)\s+LUFS", proc.stderr)
    if not found or found[-1] == "-inf":
        return None
    value = float(found[-1])
    return value if value > -70 else None


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd: list) -> None:
    proc = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError("ffmpeg failed: " + (proc.stderr or proc.stdout)[-600:])


def fit_bed(src: Path, seconds: float, out: Path) -> None:
    """The bed at 48 kHz stereo, exactly the video's length, looped only if the model ran short."""
    have = seconds_of(src)
    loop = ["-stream_loop", "-1"] if have < seconds - 0.2 else []
    fade = min(2.5, seconds / 4)
    run(["ffmpeg", "-v", "error", "-y", *loop, "-i", src, "-t", f"{seconds:.3f}", "-af",
         f"aresample={RATE},afade=t=in:d=0.04,afade=t=out:st={seconds - fade:.3f}:d={fade:.3f}",
         "-ac", "2", "-ar", str(RATE), "-c:a", "pcm_s16le", out])


def mix_audio(base: Path, bed: Path | None, seconds: float, out: Path, tmp: Path) -> dict:
    """The Facebook copy's audio: the base's voice and sound effects, with the bed under them."""
    voice = None
    if has_audio(base):
        voice = tmp / "voice.wav"
        run(["ffmpeg", "-v", "error", "-y", "-i", base, "-vn", "-t", f"{seconds:.3f}", "-ac", "2", "-ar", str(RATE),
             "-af", f"apad=whole_dur={seconds:.3f}", "-c:a", "pcm_s16le", voice])
    v_lufs = lufs(voice) if voice else None
    if bed is None:
        if voice:
            run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-c:a", "aac", "-b:a", "192k", out])
        return {"voice_lufs": v_lufs, "bed": False}
    b_lufs = lufs(bed) or -20.0
    if v_lufs is None:           # music only: level it like the deck Reel's music
        gain = LUFS_ALONE - b_lufs
        run(["ffmpeg", "-v", "error", "-y", "-i", bed, "-af",
             f"volume={gain:.2f}dB,alimiter=limit=0.89:level=false", "-c:a", "aac", "-b:a", "192k", out])
        return {"voice_lufs": None, "bed": True, "bed_lufs": round(b_lufs, 1), "mode": "music only"}
    gain = (v_lufs - BED_UNDER_VOICE_DB) - b_lufs
    # The bed sits about 11 dB under the voice between lines and ducks about 6 dB more under speech,
    # then the whole mix returns to the voice-only copy's loudness so Facebook plays it as loud as before.
    graph = (f"[1:a]volume={gain:.2f}dB[b];[0:a]asplit=2[v][key];"
             f"[b][key]sidechaincompress=threshold=0.04:ratio=4:attack=25:release=450:makeup=1[d];"
             f"[v][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89:level=false[m]")
    run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-i", bed, "-filter_complex", graph, "-map", "[m]",
         "-ac", "2", "-ar", str(RATE), "-c:a", "pcm_s16le", tmp / "mixed.wav"])
    m_lufs = lufs(tmp / "mixed.wav")
    trim = (v_lufs - m_lufs) if m_lufs is not None else 0.0
    run(["ffmpeg", "-v", "error", "-y", "-i", tmp / "mixed.wav", "-af",
         f"volume={trim:.2f}dB,alimiter=limit=0.89:level=false", "-c:a", "aac", "-b:a", "192k", out])
    return {"voice_lufs": round(v_lufs, 1), "bed": True, "bed_lufs": round(b_lufs, 1), "mode": "under voice"}


def write_sidecar(video: Path, record: dict) -> Path:
    side = video.with_name(video.name + ".music.json")
    side.write_text(json.dumps({"video_sha256": sha256_file(video), **record}, indent=1) + "\n", encoding="utf-8")
    return side


# ------------------------------------------------------------------------------- the copy

def beds_on() -> bool:
    """Whether paid bed generation is switched on. Off unless the environment says exactly 1."""
    return os.environ.get(BEDS_SWITCH, "").strip() == "1"


def make_copy(base: Path, out: Path, text: str, seed: str, key: str | None = None,
              generator=None, platform: str = "facebook") -> dict:
    """Write the Facebook copy of a video from its no-music copy.

    `base` is the same picture with no library music (the Pinterest copy, or the film's picture over
    its voice and sound effects). The bed is generated for this post; when it cannot be made the copy
    carries the base's own audio (or none) and says so. Never raises for a music failure: the caller's
    post must not stop because Facebook's bed could not be made."""
    base, out = Path(base), Path(out)
    seconds = seconds_of(base)
    lane = pick_lane(text, seed, platform)
    under_voice = has_audio(base)
    prompt = prompt_for(lane, seconds, under_voice)
    key = (key if key is not None else os.environ.get("GEMINI_API_KEY", "")).strip()
    record = {"source": "none", "lane": lane, "mood": mood(text), "seed": str(seed), "platform": platform,
              "made_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "from_sha256": sha256_file(base)}
    with tempfile.TemporaryDirectory(prefix="facebook_music_") as td:
        tmp = Path(td)
        bed = None
        try:
            if generator is None and not beds_on():
                raise RuntimeError(f"bed generation is switched off ({BEDS_SWITCH} is not 1), so no bed was made")
            if generator is None and not key:
                raise RuntimeError("GEMINI_API_KEY is not set, so no bed was made")
            raw = (generator or (lambda p, o: generate(p, o, key)))(prompt, tmp / "bed_raw.mp3")
            fit_bed(Path(raw), seconds, tmp / "bed.wav")
            if lufs(tmp / "bed.wav") is None:
                raise RuntimeError("the generated bed is silent")
            bed = tmp / "bed.wav"
            record.update({"source": "lyria", "model": MODEL if generator is None else "stand-in",
                           "prompt": prompt, "bed_sha256": sha256_file(Path(raw))})
        except Exception as exc:  # noqa: BLE001 - any failure leaves a claim-free copy without music
            record["reason"] = str(exc)[:400]
        audio = tmp / "audio.m4a"
        facts = mix_audio(base, bed, seconds, audio, tmp)
        out.parent.mkdir(parents=True, exist_ok=True)
        if audio.is_file():
            run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", audio, "-map", "0:v:0", "-map", "1:a:0",
                 "-c:v", "copy", "-c:a", "copy", "-t", f"{seconds:.3f}", "-movflags", "+faststart", out])
        else:
            run(["ffmpeg", "-v", "error", "-y", "-i", base, "-map", "0:v:0", "-c:v", "copy", "-an",
                 "-movflags", "+faststart", out])
    got = seconds_of(out)
    if abs(got - seconds) > 0.3:
        raise RuntimeError(f"the Facebook copy runs {got:.2f}s against {seconds:.2f}s")
    record.update({"seconds": round(got, 2), "lufs": lufs(out) if has_audio(out) else None, **facts})
    side = write_sidecar(out, record)
    return {"path": str(out), "sha256": sha256_file(out), "sidecar": str(side), "music": record}


def segment(src: Path, out_dir: Path, max_s: float = 59.0) -> list[dict]:
    """Facebook Story segments cut from the Facebook copy, each with its own sidecar."""
    src, out_dir = Path(src), Path(out_dir)
    side = src.with_name(src.name + ".music.json")
    record = json.loads(side.read_text())
    if record.get("video_sha256") != sha256_file(src) or record.get("source") not in SOURCES:
        raise SystemExit("facebook_music: segment only a Facebook copy whose sidecar matches it")
    total = seconds_of(src)
    count = max(1, math.ceil(total / max_s - 1e-6))
    length = total / count
    out_dir.mkdir(parents=True, exist_ok=True)
    made = []
    for i in range(count):
        dest = out_dir / f"facebook-story-{i + 1:02d}.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{i * length:.3f}", "-i", src, "-t", f"{length:.3f}",
             "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac",
             "-b:a", "192k", "-movflags", "+faststart", dest])
        seg = {k: v for k, v in record.items() if k not in ("video_sha256",)}
        seg.update({"derived_from": record["video_sha256"], "segment_index": i, "seconds": round(seconds_of(dest), 2)})
        write_sidecar(dest, seg)
        made.append({"path": str(dest), "sha256": sha256_file(dest), "seconds": seg["seconds"]})
    return made


def cleared(path: Path) -> list[str]:
    """Why a file may not go to Facebook, or [] when it may (the helpers' check)."""
    path = Path(path)
    side = path.with_name(path.name + ".music.json")
    if not side.is_file():
        return [f"a Facebook video must be the Facebook copy with its own music ({side.name} is missing)"]
    try:
        record = json.loads(side.read_text())
    except (OSError, ValueError):
        return [side.name + " is not JSON"]
    problems = []
    if not isinstance(record, dict) or record.get("video_sha256") != sha256_file(path):
        problems.append(side.name + " does not match this video")
    elif record.get("source") not in SOURCES:
        problems.append("a Facebook video must carry an original bed or no music, not " + repr(record.get("source")))
    return problems


# ------------------------------------------------------------------------------- self-test

def self_test() -> int:
    failures = 0

    def ok(label: str, cond: bool, detail: str = "") -> None:
        nonlocal failures
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + str(detail)}")
        failures += 0 if cond else 1

    ok("six lanes, each with a prompt that names no artist",
       len(LANES) == 6 and not any(re.search(r"drake|travis|tiller|weeknd|dua|bieber", l["prompt"], re.I)
                                   for l in LANES.values()))
    ok("every prompt asks for an instrumental", all("Instrumental only" in prompt_for(k, 40, False) for k in LANES))
    ok("a lawsuit reads serious and gets a serious lane",
       mood("Parents sue Google in federal court") == "serious"
       and all(pick_lane("Parents sue Google in federal court", s) in MOOD_LANES["serious"] for s in map(str, range(40))))
    ok("a drone dinner reads light", mood("Dinner by drone lands in Spring") == "light")
    picks = [pick_lane("Comptroller weighs a data processing rule", f"seed-{i}") for i in range(2000)]
    share = {k: picks.count(k) / len(picks) for k in LANES}
    ok("pop dance leads the neutral mix", max(share, key=share.get) == "pop_dance", share)
    ok("trapsoul stays a rare test, under 7 percent", 0 < share["trapsoul"] < 0.07, share)
    ok("the pick is stable for a seed", pick_lane("x", "abc") == pick_lane("x", "abc"))
    ok("LinkedIn never gets trapsoul or hip hop",
       all(pick_lane("Comptroller weighs a rule", f"s{i}", "linkedin") in PLATFORM_LANES["linkedin"] for i in range(300)))
    ok("a nested Interactions response yields its audio",
       find_audio({"steps": [{"type": "model_output", "content": [{"type": "text", "text": "x"},
                                                                     {"type": "audio", "data": "QUJD"}]}]}) == "QUJD")
    ok("a generateContent response yields its audio",
       find_audio({"candidates": [{"content": {"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": "WFla"}}]}}]}) == "WFla")
    ok("library credits are caught", bool(LIBRARY_CREDIT.search('Music "Immersed" by Kevin MacLeod (incompetech.com)')))

    with tempfile.TemporaryDirectory() as td:
        t = Path(td)
        picture = t / "picture.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=navy:s=360x640:r=30:d=6.2",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(picture)], check=True)
        voiced = t / "voiced.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(picture), "-f", "lavfi", "-i",
                        "sine=frequency=220:sample_rate=48000:duration=6.2,volume=0.3,apulsator=hz=1.5",
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", str(voiced)], check=True)

        def stand_in(prompt, out):
            p = Path(out).with_suffix(".wav")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                            "sine=frequency=110:sample_rate=44100:duration=4.0", "-ac", "2", str(p)], check=True)
            return p

        a = make_copy(picture, t / "silent_fb.mp4", "Robots deliver dinner", "s1", generator=stand_in)
        ok("a music-only copy gets the bed, levelled near -15 LUFS",
           a["music"]["source"] == "lyria" and a["music"]["lufs"] is not None and abs(a["music"]["lufs"] - LUFS_ALONE) < 2.5,
           a["music"])
        ok("a short bed loops to the full length", abs(seconds_of(t / "silent_fb.mp4") - 6.2) < 0.3)
        b = make_copy(voiced, t / "voiced_fb.mp4", "Robots deliver dinner", "s2", generator=stand_in)
        ok("a voiced copy keeps the voice's loudness with the bed under it",
           b["music"]["mode"] == "under voice" and abs(b["music"]["lufs"] - b["music"]["voice_lufs"]) < 1.5, b["music"])
        ok("the helper check clears a matching copy", cleared(t / "voiced_fb.mp4") == [])
        saved = os.environ.pop(BEDS_SWITCH, None)
        calls = []

        def must_not_run(prompt, out):
            calls.append(prompt)
            raise AssertionError("generate ran with the switch off")
        real_generate = globals()["generate"]
        globals()["generate"] = must_not_run
        try:
            off = make_copy(voiced, t / "off_fb.mp4", "Robots deliver dinner", "s0", key="a-key")
        finally:
            globals()["generate"] = real_generate
        ok("with the switch off no bed is generated, even with a key, and the voice stays",
           off["music"]["source"] == "none" and not calls and has_audio(t / "off_fb.mp4")
           and BEDS_SWITCH in off["music"]["reason"] and cleared(t / "off_fb.mp4") == [], off["music"])
        os.environ[BEDS_SWITCH] = "1"
        try:
            c = make_copy(voiced, t / "nokey_fb.mp4", "x", "s3", key="")
        finally:
            os.environ.pop(BEDS_SWITCH, None)
            if saved is not None:
                os.environ[BEDS_SWITCH] = saved
        ok("switched on with no key the copy keeps the voice, no music, and says why",
           c["music"]["source"] == "none" and has_audio(t / "nokey_fb.mp4") and "GEMINI_API_KEY" in c["music"]["reason"])

        def broken(prompt, out):
            raise RuntimeError("HTTP 500")
        d = make_copy(picture, t / "broken_fb.mp4", "x", "s4", generator=broken)
        ok("a failed bed leaves a silent claim-free copy", d["music"]["source"] == "none" and not has_audio(t / "broken_fb.mp4"))
        ok("the master is refused on Facebook", bool(cleared(voiced)))
        (t / "voiced_fb.mp4").write_bytes((t / "voiced_fb.mp4").read_bytes() + b"x")
        ok("a changed copy is refused", bool(cleared(t / "voiced_fb.mp4")))
        long = t / "long.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=navy:s=360x640:r=30:d=7",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(long)], check=True)
        make_copy(long, t / "long_fb.mp4", "x", "s5", generator=stand_in)
        segs = segment(t / "long_fb.mp4", t / "stories", max_s=3.0)
        ok("story segments cover the copy, each cleared", len(segs) == 3 and all(cleared(Path(s["path"])) == [] for s in segs),
           segs)
    print(f"facebook_music: {failures} failure(s)")
    return 1 if failures else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("copy", help="write the Facebook copy from a no-music copy")
    c.add_argument("--from", dest="base", type=Path, required=True)
    c.add_argument("--out", type=Path, required=True)
    c.add_argument("--text", default="")
    c.add_argument("--text-file", type=Path)
    c.add_argument("--seed")
    s = sub.add_parser("segment", help="cut Facebook Story segments from the Facebook copy")
    s.add_argument("--from", dest="base", type=Path, required=True)
    s.add_argument("--out-dir", type=Path, required=True)
    s.add_argument("--max", type=float, default=59.0)
    l = sub.add_parser("lane", help="print the lane a story would get")
    l.add_argument("--text", default="")
    l.add_argument("--seed", required=True)
    l.add_argument("--platform", default="facebook")
    k = sub.add_parser("check", help="exit 1 unless the file may go to Facebook")
    k.add_argument("file", type=Path)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd == "copy":
        text = a.text_file.read_text(encoding="utf-8") if a.text_file else a.text
        print(json.dumps(make_copy(a.base, a.out, text, a.seed or sha256_file(a.base))))
        return 0
    if a.cmd == "segment":
        print(json.dumps(segment(a.base, a.out_dir, a.max)))
        return 0
    if a.cmd == "lane":
        print(json.dumps({"lane": pick_lane(a.text, a.seed, a.platform), "mood": mood(a.text)}))
        return 0
    if a.cmd == "check":
        problems = cleared(a.file)
        print("\n".join(problems) or "cleared for Facebook")
        return 1 if problems else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
