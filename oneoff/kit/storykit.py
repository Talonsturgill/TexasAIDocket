#!/usr/bin/env python3
"""Story kit: one Texas story in, a full custom post set out.

    voice  STORY --out OUT          Gemini TTS takes for every line the Reel can read (needs GEMINI_API_KEY)
    build  STORY --out OUT          stills + narrated Reel with caption band (uses OUT/voice/ if present)
    qa     OUT                      re-check every deliverable in OUT against the specs
    copy   STORY                    run the velocity lane's copy rules on the story's copy_platforms.json

Deliverables in OUT:
    reel.mp4                1080x1920 Reel, Gemini voice, music ducked under it, caption band timed to the voice
    reel_facebook.mp4       the Reel itself with a sidecar naming its music (Facebook)
    reel_pinterest.mp4      same frames, voice only, no music, no music credit (+ .music.json sidecar)
    pin_video.mp4           optional (--pin-video): same frames with no audio at all (+ sidecar)
    carousel.pdf            LinkedIn document, 1080x1350 pages (slides also as scene-NN.png)
    pin.jpg                 Pinterest 1000x1500, title set on the image
    card_x.jpg              1600x900 for X, Bluesky, Telegram
    card_4x5.jpg            1080x1350 alternative for the same
    contact.jpg             frame grabs for review
    report.json             every fact the QA read, music and voice records, publishable flag

The kit imports the Docket's own code from a copy (KIT_REPO, default ../repo): deck_reel.build for
the Reel, its timing, mix, end card, Pinterest and Facebook copies; reel_voice for the lines, the
Gemini calls and the soundcheck; music_rotation for which tracks a one-off may use; facebook_music
for Lyria beats and the Facebook sidecar; velocity.check_copy for platform copy. It adds a caption
band (captions.py), 2.5D depth layers (scene25d.py) and the stills (stills.py).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import wave
from datetime import date as Date, datetime, timezone
from pathlib import Path

import numpy as np
from PIL import Image

KIT = Path(__file__).resolve().parent
REPO = Path(os.environ.get("KIT_REPO", KIT.parent / "repo")).resolve()
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(KIT))

import deck_reel  # noqa: E402
import facebook_music  # noqa: E402
import music_rotation  # noqa: E402
import reel_voice  # noqa: E402
import captions  # noqa: E402
import scene25d  # noqa: E402
import stills  # noqa: E402

FONTS = REPO / "assets" / "fonts"
MUSIC = REPO / "assets" / "reel" / "music.json"


# ---------------------------------------------------------------- the story

def load_story(path: Path) -> dict:
    s = json.loads(path.read_text())
    s["_dir"] = path.parent.resolve()
    for sc in s["scenes"]:
        sc.setdefault("kicker", s.get("kicker", ""))
        sc.setdefault("body", "")
    return s


def p(story: dict, rel: str) -> Path:
    q = Path(rel)
    return q if q.is_absolute() else story["_dir"] / q


def rows_of(story: dict) -> list[dict]:
    return [{"n": i + 1, "kicker": sc["kicker"], "headline": sc["headline"], "body": sc.get("body", "")}
            for i, sc in enumerate(story["scenes"])]


def accent_of(story: dict):
    return deck_reel.readable_accent(story.get("accent", "#E0956A"))


def story_problems(story: dict) -> list[str]:
    probs = []
    for i, sc in enumerate(story["scenes"], 1):
        for k in ("kicker", "headline", "body"):
            probs += stills.text_problems(f"scene {i} {k}", sc.get(k, ""))
        if not p(story, sc["plate"]).is_file():
            probs.append(f"scene {i} plate {sc['plate']} is missing")
    for k in ("title", "subtitle"):
        probs += stills.text_problems(f"pin {k}", story.get("pin", {}).get(k, ""))
    for k in ("kicker", "headline"):
        probs += stills.text_problems(f"card {k}", story.get("card", {}).get(k, ""))
    for k in ("headline", "body"):
        probs += stills.text_problems(f"end slide {k}", story.get("end", {}).get(k, ""))
    return probs


# ---------------------------------------------------------------- voice

def voiced_lines(rows: list[dict]) -> list[str]:
    """Every line deck_reel.narrate can ask for: the full plan and each headline alone."""
    n = len(rows)
    budget = deck_reel.VOICE_TARGET_SECONDS - deck_reel.END_CARD + deck_reel.FADE * n - deck_reel.VOICE_ROOM * n
    full = reel_voice.plan_lines(rows, max(0.0, budget))
    heads = reel_voice.plan_lines(rows, 0.0)
    return full, list(dict.fromkeys([l for l in full + heads if l]))


def key(line: str) -> str:
    return hashlib.sha1(line.encode()).hexdigest()[:16]


def write_pcm(path: Path, x: np.ndarray, rate: int) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def read_pcm(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0, w.getframerate()


def cmd_voice(a) -> int:
    story = load_story(a.story)
    probs = story_problems(story)
    if probs:
        print("\n".join(probs))
        return 1
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    if not k:
        print(json.dumps({"voice": "not made", "reason": "GEMINI_API_KEY is not set in this environment"}))
        return 2
    vdir = a.out / "voice"
    vdir.mkdir(parents=True, exist_ok=True)
    full, lines = voiced_lines(rows_of(story))
    raw = {}

    def synth(line):
        x, rate = reel_voice.gemini_synth(line, k)
        raw[line] = (x, rate)
        return x, rate

    best = None
    for attempt in range(2):     # the same two tries deck_reel.narrate gives a misheard read
        v = reel_voice.voice_lines(full, synth, lambda x, r: reel_voice.gemini_transcribe(x, r, k))
        best = v
        if v.get("accuracy") is None or v["accuracy"] >= reel_voice.ACCURACY_FLOOR:
            break
    for line in lines:
        if line not in raw:
            synth(line)
    manifest = {"voice": reel_voice.VOICE, "models": [reel_voice.MODEL_PRIMARY, reel_voice.MODEL_FAILOVER],
                "accuracy": best.get("accuracy"), "made_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "placeholder": False, "lines": {}}
    for line, (x, rate) in raw.items():
        f = vdir / f"{key(line)}.wav"
        write_pcm(f, x, rate)
        manifest["lines"][key(line)] = {"text": line, "file": f.name, "rate": rate}
    (vdir / "manifest.json").write_text(json.dumps(manifest, indent=1))
    ok = best.get("accuracy") is None or best["accuracy"] >= reel_voice.ACCURACY_FLOOR
    print(json.dumps({"voice": "made", "lines": len(raw), "accuracy": best.get("accuracy"), "clean": ok}))
    return 0 if ok else 3


def cached_synth(vdir: Path):
    man = json.loads((vdir / "manifest.json").read_text())
    def synth(line: str):
        rec = man["lines"].get(key(line))
        if not rec:
            raise reel_voice.VoiceUnavailable(f"no take on file for {line[:50]!r}; run storykit.py voice again")
        return read_pcm(vdir / rec["file"])
    return synth, man


# ---------------------------------------------------------------- music

def ledger_path(out: Path) -> Path:
    return Path(os.environ.get("KIT_LEDGER", out.parent / "kit-plays.json"))


def choose_track(a, day: Date, out: Path) -> dict:
    tracks = {t["id"]: t for t in json.loads(MUSIC.read_text())["tracks"]}
    if a.track_json:
        rec = json.loads(Path(a.track_json).read_text())
        rec.setdefault("licence", "CC BY 4.0")
        return rec
    led = json.loads(ledger_path(out).read_text()) if ledger_path(out).is_file() else []
    last = led[-1]["track"] if led else None
    if a.track and a.track != "auto":
        if a.track not in tracks:
            raise SystemExit(f"storykit: {a.track} is not in assets/reel/music.json")
        if a.track == last:
            raise SystemExit(f"storykit: {a.track} is the track the previous kit post used")
        return tracks[a.track]
    allowed = [t for t in music_rotation.oneoff_choices(day) if t in tracks and t != last]
    if not allowed:
        raise SystemExit("storykit: no one-off track is free for this date; pass --track-json from "
                         "velocity.py track or --lyria")
    return tracks[allowed[0]]


def log_play(out: Path, story: dict, music: dict) -> None:
    lp = ledger_path(out)
    led = json.loads(lp.read_text()) if lp.is_file() else []
    led.append({"story": story.get("id"), "track": music.get("id") or music.get("source"),
                "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    lp.write_text(json.dumps(led, indent=1))


# ---------------------------------------------------------------- build

def build_stills(story: dict, out: Path) -> dict:
    T = stills.Type(FONTS)
    acc = accent_of(story)
    scenes = story["scenes"]
    end = story.get("end")
    total = len(scenes) + (1 if end else 0)
    slides, legib = [], {}
    for i, sc in enumerate(scenes, 1):
        plate = p(story, sc["plate"])
        if sc.get("slide"):
            im = stills.cover_fit(Image.open(p(story, sc["slide"])), 1080, 1350)
        else:
            im = stills.carousel_slide(T, plate, sc["kicker"], sc["headline"], sc.get("body", ""), i, total, acc)
        im.save(out / f"scene-{i:02d}.png")
        shutil.copyfile(plate, out / f"scene-{i:02d}-plate.png")
        lay = plate.with_suffix(".layers.json")
        if lay.is_file():      # 2.5D layers travel with the plate
            spec = json.loads(lay.read_text())
            for L in spec["layers"]:
                shutil.copyfile(plate.parent / L["file"], out / L["file"])
            (out / f"scene-{i:02d}-plate.layers.json").write_text(json.dumps(spec))
        slides.append(im)
        legib[f"scene-{i:02d}.png"] = {k: im.info.get(k) for k in ("title_contrast", "title_px")}
    if end:
        slides.append(stills.end_slide(T, p(story, scenes[-1]["plate"]), end["headline"], end.get("body", ""),
                                       total, total, acc))
        slides[-1].save(out / f"scene-{total:02d}-end.png")
    stills.save_pdf(slides, out / "carousel.pdf")
    hero = p(story, story.get("hero") or scenes[0]["plate"])
    pin = story.get("pin", {})
    pim = stills.pin(T, hero, pin.get("title") or scenes[0]["headline"], pin.get("subtitle", ""), acc)
    pim.save(out / "pin.jpg", quality=92)
    legib["pin.jpg"] = {k: pim.info.get(k) for k in ("title_contrast", "title_px")}
    c = story.get("card", {})
    for name, size in (("card_x.jpg", (1600, 900)), ("card_4x5.jpg", (1080, 1350))):
        cim = stills.card(T, hero, c.get("kicker") or scenes[0]["kicker"], c.get("headline") or scenes[0]["headline"],
                          acc, size)
        cim.save(out / name, quality=92)
        legib[name] = {k: cim.info.get(k) for k in ("title_contrast", "title_px")}
    (out / "stills.json").write_text(json.dumps(legib, indent=1))
    return {"slides": len(slides), "legibility": legib}


def build_reel(story: dict, out: Path, a, day: Date) -> dict:
    rows = rows_of(story)
    (out / "copy.json").write_text(json.dumps({"slides": rows}, indent=1))
    (out / "accent.json").write_text(json.dumps({"hex": story.get("accent", "#E0956A")}))
    vdir = Path(a.voice_dir) if a.voice_dir else out / "voice"
    placeholder = False
    if a.placeholder_voice:
        synth, man, placeholder = reel_voice.stub_synth, {"voice": "PLACEHOLDER stub_synth", "accuracy": None}, True
    elif (vdir / "manifest.json").is_file():
        synth, man = cached_synth(vdir)
        placeholder = bool(man.get("placeholder"))
    else:
        raise SystemExit("storykit: no voice on file. Run `storykit.py voice` where GEMINI_API_KEY is set, "
                         "or pass --placeholder-voice for a test render that is never posted")
    track = choose_track(a, day, out)
    record = dict(track)
    deck_reel.pick_track = lambda d, lane="deck", registry=None: record      # this post's own track
    scene25d.install()
    raw = out / "raw"
    raw.mkdir(exist_ok=True)
    slides = [out / f"scene-{i:02d}.png" for i in range(1, len(rows) + 1)]
    facts = deck_reel.build(slides, raw / "reel.mp4", out / "copy.json", out, day, None,
                            raw / "reel_pinterest.mp4", "deck", raw / "reel_facebook.mp4",
                            voice=True, voice_synth=synth, voice_transcribe=None,
                            lyria=bool(a.lyria), lyria_platform="linkedin" if a.lyria else "facebook")
    if not facts["voice"].get("used"):
        raise SystemExit(f"storykit: the Reel came out with no voice ({facts['voice'].get('reason')}); not shipped")
    # The caption band, timed to the takes deck_reel actually laid down.
    lines = facts["voice"]["lines"]
    takes = [reel_voice.trim(reel_voice.resample(*synth(l)), reel_voice.RATE) if l else None for l in lines]
    starts, t0 = [], 0.0
    for h in facts["holds"]:
        starts.append(t0)
        t0 += h - deck_reel.FADE
    pages = captions.build_pages(lines, takes, starts, deck_reel.VOICE_LEAD, reel_voice.RATE, FONTS)
    geo = captions.geometry_problems(pages, FONTS)
    if geo:
        raise SystemExit("storykit: caption band " + "; ".join(geo))
    acc = accent_of(story)
    burn = captions.burn(raw / "reel.mp4", out / "reel.mp4", pages, FONTS, acc, placeholder)
    captions.burn(raw / "reel_pinterest.mp4", out / "reel_pinterest.mp4", pages, FONTS, acc, placeholder)
    deck_reel.write_music_sidecar(out / "reel_pinterest.mp4", voice=True)
    fbm = {k: v for k, v in facts["facebook"]["music"].items() if v}
    fb = facebook_music.facebook_copy(out / "reel.mp4", out / "reel_facebook.mp4", fbm)
    res = {"reel": facts, "captions": {**burn, "size_px": captions.SIZE,
                                       "band_box_max": [captions.BAND_LEFT, None, captions.BAND_RIGHT, captions.BAND_BOTTOM],
                                       "timing": "page breaks on measured pauses, word times modelled by letters"},
           "facebook": {k: fb[k] for k in ("path", "sha256", "sidecar")},
           "voice_record": {"voice": man.get("voice"), "accuracy": man.get("accuracy"), "placeholder": placeholder}}
    if a.pin_video:
        deck_reel.run(["ffmpeg", "-y", "-v", "error", "-i", str(out / "reel_pinterest.mp4"), "-map", "0:v",
                       "-c:v", "copy", "-an", "-movflags", "+faststart", str(out / "pin_video.mp4")])
        deck_reel.write_music_sidecar(out / "pin_video.mp4", voice=False)
        res["pin_video"] = str(out / "pin_video.mp4")
    shutil.rmtree(raw)
    if not placeholder:
        log_play(out, story, facts["music"] if isinstance(facts["music"], dict) else {"id": "file"})
    return res


def contact_sheet(out: Path, seconds: float) -> None:
    times = [0.2, 2.5, seconds * 0.3, seconds * 0.5, seconds * 0.75, seconds - 1.0]
    tiles = []
    for i, t in enumerate(times):
        f = out / f"_grab{i}.png"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(out / "reel.mp4"),
                        "-frames:v", "1", str(f)], check=True)
        tiles.append(Image.open(f).resize((360, 640)))
        f.unlink()
    sheet = Image.new("RGB", (360 * 3, 640 * 2))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % 3) * 360, (i // 3) * 640))
    sheet.save(out / "contact.jpg", quality=88)


def cmd_build(a) -> int:
    story = load_story(a.story)
    probs = story_problems(story)
    if probs:
        print("storykit: refused\n" + "\n".join(probs))
        return 1
    out = a.out
    out.mkdir(parents=True, exist_ok=True)
    day = Date.fromisoformat(story.get("date") or Date.today().isoformat())
    report = {"story": story.get("id"), "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "stills": build_stills(story, out)}
    if not a.no_reel:
        report.update(build_reel(story, out, a, day))
        contact_sheet(out, report["reel"]["seconds"])
    qa = run_qa(out, require_reel=not a.no_reel)
    report["qa"] = qa
    report["publishable"] = (not qa["problems"] and not a.no_reel
                             and not report.get("voice_record", {}).get("placeholder"))
    if report.get("voice_record", {}).get("placeholder"):
        (out / "PLACEHOLDER_VOICE_DO_NOT_POST").write_text("The voice in this Reel is a stand-in.\n")
    (out / "report.json").write_text(json.dumps(report, indent=1, default=str))
    print(json.dumps({"out": str(out), "publishable": report["publishable"], "problems": qa["problems"]}))
    return 0 if not qa["problems"] else 4


# ---------------------------------------------------------------- QA

def ffprobe(path: Path) -> dict:
    return json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                      "format=duration:stream=codec_type,width,height", "-of", "json", str(path)],
                                     capture_output=True, text=True, check=True).stdout)


def run_qa(out: Path, require_reel: bool = True) -> dict:
    probs, facts = [], {}

    def need(cond, msg):
        if not cond:
            probs.append(msg)

    for name, size in (("pin.jpg", (1000, 1500)), ("card_x.jpg", (1600, 900)), ("card_4x5.jpg", (1080, 1350))):
        f = out / name
        need(f.is_file(), f"{name} missing")
        if f.is_file():
            im = Image.open(f)
            need(im.size == size, f"{name} is {im.size}, not {size}")
            need(f.stat().st_size < 5_000_000, f"{name} is over 5 MB")
            facts[name] = {"size": im.size, "bytes": f.stat().st_size}
    leg = out / "stills.json"
    need(leg.is_file(), "stills.json (legibility record) missing")
    if leg.is_file():
        facts["legibility"] = json.loads(leg.read_text())
        for name, rec in facts["legibility"].items():
            c, px = rec.get("title_contrast") or 0, rec.get("title_px") or 0
            need(c >= 4.5, f"{name} title contrast {c}:1 is under 4.5:1 (measured on the art under the words)")
            need(px >= 52, f"{name} title type {px}px is too small to read in a feed")
    pdf = out / "carousel.pdf"
    need(pdf.is_file(), "carousel.pdf missing")
    if pdf.is_file():
        data = pdf.read_bytes()
        import re as _re
        boxes = set(_re.findall(rb"/MediaBox \[ ?0 0 ([\d.]+) ([\d.]+) ?\]", data))
        facts["carousel"] = {"pages": len(_re.findall(rb"/Type /Page\b(?!s)", data)), "mediabox": [b.decode() for bx in boxes for b in bx],
                             "bytes": len(data)}
        need(all(tuple(float(v) for v in bx) == (1080.0, 1350.0) for bx in boxes), f"carousel pages are {boxes}")
        need(len(data) < 100_000_000, "carousel.pdf over LinkedIn's 100 MB")
    if require_reel:
        for name in ("reel.mp4", "reel_facebook.mp4", "reel_pinterest.mp4"):
            f = out / name
            need(f.is_file(), f"{name} missing")
            if not f.is_file():
                continue
            m = ffprobe(f)
            v = next(s for s in m["streams"] if s["codec_type"] == "video")
            dur = float(m["format"]["duration"])
            audio = any(s["codec_type"] == "audio" for s in m["streams"])
            facts[name] = {"w": v["width"], "h": v["height"], "seconds": round(dur, 2), "audio": audio}
            need((v["width"], v["height"]) == (1080, 1920), f"{name} is {v['width']}x{v['height']}")
            need(3 <= dur <= deck_reel.MAX_SECONDS + 0.3, f"{name} runs {dur:.1f}s")
            need(audio, f"{name} has no audio")
            if audio:
                facts[name]["lufs"] = round(deck_reel.integrated_lufs(f), 1)
        side = out / "reel_pinterest.mp4.music.json"
        need(side.is_file(), "Pinterest sidecar missing")
        if side.is_file() and (out / "reel_pinterest.mp4").is_file():
            s = json.loads(side.read_text())
            need(s["video_sha256"] == deck_reel.sha256_file(out / "reel_pinterest.mp4"), "Pinterest sidecar hash is stale")
            need(s["source"] == "none", "Pinterest copy carries music")
        fside = out / "reel_facebook.mp4.music.json"
        need(fside.is_file(), "Facebook sidecar missing")
        if fside.is_file() and (out / "reel_facebook.mp4").is_file():
            s = json.loads(fside.read_text())
            need(s["video_sha256"] == deck_reel.sha256_file(out / "reel_facebook.mp4"), "Facebook sidecar hash is stale")
        if (out / "reel.mp4").is_file() and (out / "reel_pinterest.mp4").is_file():
            # The voice must sit over the music: the Reel is louder than voice alone only by the bed.
            tmp = out / "_qa"
            tmp.mkdir(exist_ok=True)
            mix, r = deck_reel.read_wav_from(out / "reel.mp4", tmp)
            vo, _ = deck_reel.read_wav_from(out / "reel_pinterest.mp4", tmp)
            n = min(len(mix), len(vo))
            act = deck_reel.voice_activity(vo[:n], r) > 0.9
            bed = mix[:n] - vo[:n] * (np.sqrt(np.mean(mix[:n][act] ** 2)) / max(1e-9, np.sqrt(np.mean(vo[:n][act] ** 2))))
            facts["voice_over_music_db"] = round(deck_reel.rms_db(vo[:n][act]) - deck_reel.rms_db(bed[act]), 1) if act.any() else None
            shutil.rmtree(tmp)
        if (out / "pin_video.mp4").is_file():
            m = ffprobe(out / "pin_video.mp4")
            need(not any(s["codec_type"] == "audio" for s in m["streams"]), "pin_video.mp4 carries audio")
    return {"problems": probs, "facts": facts}


def cmd_qa(a) -> int:
    qa = run_qa(a.out, require_reel=(a.out / "reel.mp4").exists())
    print(json.dumps(qa, indent=1, default=str))
    return 0 if not qa["problems"] else 4


def cmd_copy(a) -> int:
    from velocity import velocity
    story = load_story(a.story)
    cp = p(story, story.get("copy_platforms", "copy_platforms.json"))
    res = velocity.check_copy(json.loads(cp.read_text()))
    bad = {k: v for k, v in res.items() if v}
    print(json.dumps(bad or "clean", indent=1))
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("voice")
    v.add_argument("story", type=Path)
    v.add_argument("--out", type=Path, required=True)
    b = sub.add_parser("build")
    b.add_argument("story", type=Path)
    b.add_argument("--out", type=Path, required=True)
    b.add_argument("--voice-dir", help="takes from `voice` (default OUT/voice)")
    b.add_argument("--placeholder-voice", action="store_true",
                   help="TEST ONLY: reel_voice.stub_synth bursts in place of speech, stamped on screen")
    b.add_argument("--track", default="auto", help="assets/reel/music.json id, or auto (music_rotation one-off choice)")
    b.add_argument("--track-json", help="a track record from velocity.py track")
    b.add_argument("--lyria", action="store_true", help="fresh Lyria beat (needs GEMINI_API_KEY), track is the fallback")
    b.add_argument("--pin-video", action="store_true", help="also write pin_video.mp4 with no audio")
    b.add_argument("--no-reel", action="store_true", help="stills only")
    q = sub.add_parser("qa")
    q.add_argument("out", type=Path)
    c = sub.add_parser("copy")
    c.add_argument("story", type=Path)
    a = ap.parse_args()
    return {"voice": cmd_voice, "build": cmd_build, "qa": cmd_qa, "copy": cmd_copy}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
