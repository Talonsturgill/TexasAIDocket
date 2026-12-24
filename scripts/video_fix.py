#!/usr/bin/env python3
"""The fix path for a Texas video the sound and motion check refused: work orders back to its lane.

WHY (owner, December 9th, 2026, voice): "the Texas one needs that also" (the sound and motion check),
and "If something fails, it just needs to get improved until it passes." December 7th: "We don't
skip days... ever." December 8th: "it's not about blocking bad, it's about creating good."

So a refusal is never the end of a post. Every Docket lane that makes video (the deck Reel, the three
velocity posts, the weekly roundup, a one-off Reel) builds through scripts/deck_reel.py, and this file
turns the check's verdict on that build into orders the lane's builder carries out:

  SOUND orders become settings the next build reads from fix.json (`deck_reel.py --fix fix.json`):
    the bed fights the voice     -> duck the music further under the voice (duck_db)
    the bed starts late          -> no fade in, the bed at level on frame 0 (fade_in 0)
    the bed drops out in a pause -> duck less deep so the bed stays audible under the read
    the bed ends on a fade       -> build again on the music's own ending (A9, judged here on the
                                    un-ducked bed against the music file, or by ear without it)
  The voice is read from the takes already paid for and the Lyria beat from the file already paid
  for, so a remake never pays twice (reel_voice.kept_take, deck_reel's kept beat).

  MOTION orders name the SCENES that hold each dead shot, from the Reel's own timeline (the facts
  deck_reel.py prints): a scene that played as a still plate is rigged (its code gets
  `window.txMotion`, scripts/carousel/motion_plates.py renders it moving, and deck_reel plays the
  clip); a scene that moved too little gets its parts more travel. Real motion inside the picture,
  never the picture pushed harder: the check measures a push as a slideshow.

The lane then builds again, checks again, and repeats, the same day, with no round cap, until it
passes. The bars are scripts/sound_motion_check.py's and are never lowered here.

Only when a lane truly cannot reach the bar does `fallback` let the day post another format of the
same story, and it is refused unless the record shows it: at least two failed checks with a fix
round between them, AND either the motion engine itself cannot render in this machine
(`--engine-broken`, with motion_plates.py's error) or the lane's last posting slot of the day has
come (`--deadline` passed). The fallback is the story's own reviewed pictures as a photo post on the
platforms that take photos. YouTube takes no photo post, so it waits for the remade video.

Usage:
  python3 scripts/video_fix.py check <reel.mp4> --facts <reel.json> --out <fix.json> [--words words.json]
  python3 scripts/video_fix.py fallback --fix <fix.json> --lane velocity --edition <id> --photos <scene-01.png ...>
                                        (--deadline <ISO time> | --engine-broken "<error>")
  python3 scripts/video_fix.py --self-test
check exits 0 when the video passes, 1 with orders, 2 when the file could not be read.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402
import sound_motion_check  # noqa: E402

PORT = REPO / "config" / "sound_motion_check.json"
DUCK_FLOOR_DB = -30.0        # deeper than this the bed is gone under the voice, which is its own failure
DUCK_CEILING_DB = -16.0      # deck_reel.DUCK_CEILING_DB: never louder than this under the voice (December 18th, 2026)
BETWEEN_CEILING_DB = -8.0    # deck_reel.BETWEEN_CEILING_DB: between lines the bed stays this far under the voice
MUSIC_FIRST_SOUND_S = 6 / 30   # playbook A2, the bed is in from frame 0, any fade in six frames at most
FALLBACK = "fallback.json"
PHOTO_PLATFORMS = ("instagram", "facebook", "tiktok", "linkedin")   # YouTube takes no photo post
LANES = ("deck", "velocity", "roundup", "oneoff")


def sha256(path: Path) -> str:
    return sound_motion_check.file_sha(Path(path))


def load_facts(path: Path | None) -> dict:
    """deck_reel.py prints one JSON line of facts; the last line of the file is the one."""
    if not path or not Path(path).is_file():
        return {}
    lines = [x for x in Path(path).read_text().strip().splitlines() if x.strip().startswith("{")]
    return json.loads(lines[-1]) if lines else {}


def sound_orders(verdict: dict, facts: dict) -> tuple[dict, list[str]]:
    """The next build's mix, and the orders in words."""
    now = dict(facts.get("mix") or {})
    duck = float(now.get("duck_db", -20.0))
    mix = {"duck_db": duck, "between_db": float(now.get("between_db", -10.0)),
           "fade_in": float(now.get("fade_in", 0.25))}
    music = facts.get("music") if isinstance(facts.get("music"), dict) else {}
    if music.get("source") == "lyria" and music.get("beat_file"):
        mix.update(beat_file=music["beat_file"], beat_sha256=music.get("beat_sha256"),
                   beat={"lane": music.get("style"), "model": music.get("model"), "prompt": music.get("prompt", "")})
    words = []
    problems = " ".join(p for p in verdict.get("problems", []) if p.startswith("sound:"))
    s = verdict.get("sound") or {}
    if "fights the voice" in problems or "sits under" in problems:
        vmr = float(s.get("voice_to_music_db", 0.0))
        need = max(4.0, sound_motion_check.MIN_VMR_DB - vmr + 2.0)
        mix["duck_db"] = max(DUCK_FLOOR_DB, duck - need)
        words.append(f"duck the music to {mix['duck_db']:.0f} dB under the voice (was {duck:.0f})")
    if "not in from the first frame" in problems:
        mix["fade_in"] = 0.0
        words.append("start the bed at level on frame 0, no fade in, from the music file's own first sound "
                     "(deck_reel cuts the file's leading silence)")
    if "real ending" in problems:
        words.append("end the bed on the music's own ending: build again, and deck_reel joins the track's outro "
                     "on a bar line so its final hit lands in the last 2 s (A9)")
    if "drops out" in problems:
        mix["duck_db"] = min(DUCK_CEILING_DB, mix["duck_db"] + 4.0)
        mix["between_db"] = min(BETWEEN_CEILING_DB, mix["between_db"] + 2.0)
        words.append(f"keep the bed audible under the read: duck only to {mix['duck_db']:.0f} dB")
    for p in verdict.get("problems", []):
        if p.startswith("sound:") and any(k in p for k in ("voice speaks for only", "no voice", "no audio track")):
            words.append("the Reel has no read: it is narrated (scripts/reel_voice.py) before it posts, "
                         "so build it again with its voice")
        elif p.startswith("sound:") and any(k in p for k in ("dBFS while speaking", "clip")):
            words.append("re-master the mix (deck_reel masters to -16 LUFS behind a limiter, measured on the finished file): build again")
    return mix, words


def scene_spans(facts: dict) -> list[tuple[int, str, float, float, bool]]:
    tl = facts.get("timeline") or {}
    starts, holds = tl.get("starts") or [], facts.get("holds") or []
    names = tl.get("scenes") or [f"scene-{i + 1:02d}" for i in range(len(starts))]
    moving = tl.get("moving") or [False] * len(starts)
    return [(i, names[i], float(a), float(a) + float(h), bool(moving[i]))
            for i, (a, h) in enumerate(zip(starts, holds))]


def motion_orders(verdict: dict, facts: dict) -> list[dict]:
    """One order per scene that holds a dead shot (or, with no shots named, every still scene)."""
    if not any(p.startswith("motion:") for p in verdict.get("problems", [])):
        return []
    spans = scene_spans(facts)
    dead = (verdict.get("motion") or {}).get("dead_shots") or []
    tl = facts.get("timeline") or {}
    # A build with `end_fade` has no end card (L1, December 10th, 2026): its last slide runs to the cut,
    # so a dead shot at the very end is that scene's.
    end = 1e9 if "end_fade" in tl else float(tl.get("end_start") or 1e9)
    hit: dict[int, list] = {}
    tail = []
    for a, b, act, what in dead:
        a, b = float(a), float(b)
        if a >= end - 0.5:
            tail.append((a, b))
            continue
        for i, name, s0, s1, moving in spans:
            if min(b, s1) - max(a, s0) > 0.3:
                hit.setdefault(i, []).append((a, b, act, what))
    if not dead or not hit:
        hit = {i: [] for i, *_ in spans if not spans[i][4]} or {i: [] for i, *_ in spans}
    orders = []
    for i in sorted(hit):
        _, name, s0, s1, moving = spans[i] if i < len(spans) else (i, f"scene-{i + 1:02d}", 0, 0, False)
        when = "; ".join(f"{a:.1f} to {b:.1f} s, {float(act):.0%} acting, {what}" for a, b, act, what in hit[i])
        if not moving:
            order = (f"{name} plays as a still plate. Rig it: give its code window.txMotion.frame(t) moving the "
                     f"parts this beat is about (a person's arm, mouth and eyes, the machine's working part, the "
                     f"counter ticking to its sourced figure, the stamp landing, the light switching), render it "
                     f"with scripts/carousel/motion_plates.py and build again")
        else:
            order = (f"{name} moves, but too little of it acts: give more of the picture parts that move on their "
                     f"own (more than one at a time, travelling further and faster, through the whole hold), "
                     f"never a bigger push of the whole picture, render it again and build again")
        orders.append({"scene": i + 1, "name": name, "seconds": [round(s0, 2), round(s1, 2)],
                       "rigged": moving, "dead": when, "order": order})
    if tail:
        orders.append({"scene": None, "name": "end card", "seconds": [round(tail[0][0], 2), round(tail[-1][1], 2)],
                       "rigged": False, "dead": "held still",
                       "order": "the end card is a still; the scenes before it carry the film, so they act enough "
                                "to keep the whole Reel over the bar"})
    return orders


def music_stem(video: Path, facts: dict) -> Path | None:
    """The music stem deck_reel.py wrote for this build: the render manifest's, else `<stem>.music.wav`
    beside the video. None for a cut that carries no music or has no stem."""
    music = facts.get("music")
    if isinstance(music, str) or (isinstance(music, dict) and music.get("source") == "none"):
        return None
    man = (Path(facts["render_manifest"]) if facts.get("render_manifest")
           else video.with_name(video.name + ".render.json"))
    try:
        stem = (json.loads(man.read_text()).get("stems") or {}).get("music")
    except (OSError, ValueError):
        stem = None
    for cand in ([Path(stem)] if stem else []) + [video.with_name(video.stem + ".music.wav")]:
        if cand.is_file():
            return cand
    return None


def _stems(video: Path, facts: dict) -> dict:
    """The stems deck_reel.py wrote for this cut, from its render manifest, only those on disk."""
    man = (Path(facts["render_manifest"]) if facts.get("render_manifest")
           else video.with_name(video.name + ".render.json"))
    try:
        stems = json.loads(man.read_text()).get("stems") or {}
    except (OSError, ValueError):
        return {}
    return {k: Path(v) for k, v in stems.items() if k in ("voice", "music", "sfx") and v and Path(v).is_file()}


STEM_MATCH_DB = 30.0   # the stems must rebuild the mix to this far under it, or the mix is measured


def stem_ratio(video: Path, words: Path | None, facts: dict) -> dict | None:
    """The voice to bed ratio measured on the stems themselves (December 24th, 2026).

    The mix check finds the bed in the pauses words.json leaves between spoken runs. When the word
    timings end before the voice does, a pause still holds the read, the "bed" is the voice itself,
    and every nearby line reads about -100 dB over the music (velocity-2026-12-24-2: the voice stem
    sat at -13.7 dB inside a pause whose music was -52 dB, and 56% of the read was called a clash
    while the music never came within 20 dB of the voice). When the cut's own voice, music and
    sfx stems rebuild its audio, the ratio is measured on them: same spoken runs, same speech band,
    same bars (MIN_VMR_DB, LOW_VMR_DB, MAX_CLASH_SHARE). None when the stems are missing or do not
    rebuild the mix, and the mix check stands."""
    smc = sound_motion_check
    stems = _stems(Path(video), facts)
    if "voice" not in stems or not ({"music", "sfx"} & set(stems)):
        return None
    try:
        mix = smc.decode_audio(Path(video))
        parts = {k: smc.decode_audio(v) for k, v in stems.items()}
    except (RuntimeError, OSError, ValueError):
        return None
    n = min([len(mix)] + [len(x) for x in parts.values()])
    if n < smc.SR * 2:
        return None
    mix = mix[:n].astype(np.float64)
    voice = parts["voice"][:n].astype(np.float64)
    bed = sum(parts[k][:n].astype(np.float64) for k in ("music", "sfx") if k in parts)
    rebuilt = voice + bed
    # deck_reel masters the sum: one gain fits it back to the mix before the residual is read.
    g = float(np.dot(rebuilt, mix) / max(np.dot(rebuilt, rebuilt), 1e-12))
    resid = float(smc.db(np.mean((mix - g * rebuilt) ** 2)) - smc.db(np.mean(mix ** 2)))
    if resid > -STEM_MATCH_DB:
        return None
    _, v_sp = smc.frame_powers(g * voice)
    _, b_sp = smc.frame_powers(g * bed)
    frames = min(len(v_sp), len(b_sp))
    spans = smc.load_words(words) if words else None
    mask = (smc.speech_mask_from_words(spans, frames) if spans
            else smc.speech_mask_from_audio(v_sp[:frames]))
    talk = smc._runs(mask)
    if not talk:
        return None
    ratios = np.array([float(smc.db(np.mean(v_sp[a:b])) - smc.db(np.mean(b_sp[a:b]))) for a, b in talk])
    weights = np.array([b - a for a, b in talk], dtype=float)
    order = np.argsort(ratios)
    cum = np.cumsum(weights[order]) / weights.sum()
    vmr = float(ratios[order][np.searchsorted(cum, 0.5)])
    clash = float(weights[ratios < smc.LOW_VMR_DB].sum() / weights.sum())
    problems = []
    if vmr < smc.MIN_VMR_DB:
        problems.append(f"sound: the music fights the voice: the voice sits only {vmr:.1f} dB over the bed in the "
                        f"speech band, measured on the stems (needs {smc.MIN_VMR_DB:.0f})")
    if clash > smc.MAX_CLASH_SHARE:
        worst = [(round(talk[i][0] * smc.HOP_S, 1), round(float(ratios[i]), 1)) for i in order[:3]]
        problems.append(f"sound: {clash:.0%} of the read sits under {smc.LOW_VMR_DB:.0f} dB over the music, "
                        "measured on the stems (worst at " + ", ".join(f"{t} s {r} dB" for t, r in worst) + ")")
    return {"voice_to_music_db": round(vmr, 1), "clash_share": round(clash, 3),
            "stem_residual_db": round(resid, 1), "problems": problems}


def apply_stem_ratio(verdict: dict, stem: dict | None) -> dict:
    """The mix check's clash findings give way to the stems' when the stems rebuild the mix."""
    if not stem:
        return verdict
    clash_keys = ("fights the voice", "sits under")
    kept = [p for p in verdict.get("problems", []) if not (p.startswith("sound:") and any(k in p for k in clash_keys))]
    orders = [o for o in verdict.get("work_orders", [])
              if not (o.startswith("sound:") and ("duck the music bed under the voice" in o or "re-mix those lines" in o))]
    problems = kept + stem["problems"]
    s = dict(verdict.get("sound") or {})
    s.update(voice_to_music_db_mix=s.get("voice_to_music_db"), clash_share_mix=s.get("clash_share"),
             voice_to_music_db=stem["voice_to_music_db"], clash_share=stem["clash_share"],
             ratio_from="stems", stem_residual_db=stem["stem_residual_db"])
    return dict(verdict, problems=problems, work_orders=orders, sound=s, passed=not problems)


def music_problems(video: Path, facts: dict) -> tuple[list[str], dict]:
    """H2 and A2 judged on the music itself (December 10th, 2026). The sound and motion check measures
    the mix, where the voice at 0.2 s counts as the first sound, so a bed that was silent until 0.9 s
    passed. Here the music stem's own first sound must come within six frames of frame 0."""
    stem = music_stem(Path(video), facts)
    if not stem:
        return [], {}
    import deck_reel
    x, rate = deck_reel.read_wav(stem)
    at = deck_reel.music_onset(x, rate)
    m = {"music_stem": str(stem), "music_first_sound_s": round(at, 2)}
    if at > MUSIC_FIRST_SOUND_S:
        return [f"sound: the music is not in from the first frame: the music stem is silent until {at:.2f} s "
                f"(the voice hid it in the mix), and the bed must sound by {MUSIC_FIRST_SOUND_S:.2f} s"], m
    return [], m


ENDING_WINDOW_S = 2.0          # playbook A9, the last 2 s hold the track's real ending
ENDING_MATCH_MIN = 0.5         # the bed's last 2 s must be found in the music file this well
ENDING_GAIN_DROP_DB = 4.0      # more than this fall of the bed against its file over the last 2 s is a fade
FADE_DROP_DB = 10.0            # without the file: a fall this deep over the last 2.4 s ...
FADE_BEAT_ON = 1.0             # ... with the beat still hitting under it is a fade of a sustained section


def bed_stem(video: Path, facts: dict) -> tuple[Path | None, bool]:
    """The bed as played before any ducking (deck_reel writes `<stem>.bed.wav`), else the ducked music
    stem. The flag says whether it is the un-ducked bed, the one a gain fade can be read on."""
    music = facts.get("music")
    if isinstance(music, str) or (isinstance(music, dict) and music.get("source") == "none"):
        return None, False
    man = (Path(facts["render_manifest"]) if facts.get("render_manifest")
           else video.with_name(video.name + ".render.json"))
    try:
        stem = (json.loads(man.read_text()).get("stems") or {}).get("bed")
    except (OSError, ValueError):
        stem = None
    for cand in ([Path(stem)] if stem else []) + [video.with_name(video.stem + ".bed.wav")]:
        if cand.is_file():
            return cand, True
    return music_stem(video, facts), False


def music_source(video: Path, facts: dict) -> Path | None:
    """The music file the bed was cut from: the Lyria beat kept beside the Reel, or the library track,
    when it is on this machine and its bytes are the ones the facts name."""
    music = facts.get("music") if isinstance(facts.get("music"), dict) else {}
    name, sha = ((music.get("beat_file"), music.get("beat_sha256")) if music.get("source") == "lyria"
                 else (music.get("file"), music.get("file_sha256")))
    cands = []
    if name:
        cands += [Path(name), REPO / name, video.with_name(Path(name).name)]
    if music.get("source") == "lyria":
        cands += sorted(video.parent.glob(video.stem + ".beat.*"))
    for c in cands:
        if c.is_file() and (not sha or sha256(c) == sha):
            return c
    return None


def _mono(x, rate: int, to: int = 8000):
    pass  # numpy is imported at module level
    m = np.asarray(x, dtype=np.float64)
    m = m.mean(axis=1) if m.ndim == 2 else m
    k = max(1, rate // to)
    n = len(m) // k
    return m[:n * k].reshape(n, k).mean(axis=1), rate / k


def ending_against_file(bed, rate: int, src: Path, unducked: bool) -> tuple[list[str], dict]:
    """A9 judged against the music file itself: find where the bed's last 2 s come from in the file.
    They must reach the file's own final hit (or its decay after it), and, on the un-ducked bed, play at
    the file's own level, not under a gain fade."""
    pass  # numpy is imported at module level
    import deck_reel
    x = deck_reel.decode_audio(src, rate)
    t, r = _mono(bed[-int(ENDING_WINDOW_S * rate):], rate)
    s, _ = _mono(x, rate)
    m = {"music_file": str(src)}
    if np.sqrt(np.mean(t ** 2)) < 1e-4:
        return [f"sound: the music's last {ENDING_WINDOW_S:.0f} s are silent, so the Reel does not end on the "
                "track's own ending (A9)"], m
    pad = np.zeros(len(t))
    sp = np.concatenate([pad, s, pad])
    n = len(sp) + len(t)
    size = 1 << int(np.ceil(np.log2(n)))
    num = np.fft.irfft(np.fft.rfft(sp, size) * np.conj(np.fft.rfft(t, size)), size)[:len(sp) - len(t) + 1]
    c2 = np.concatenate([[0.0], np.cumsum(sp ** 2)])
    energy = c2[len(t):] - c2[:-len(t)]
    rho = num / (np.sqrt(np.maximum(energy, 1e-12)) * np.sqrt(np.sum(t ** 2)))
    best = float(rho.max())
    at = int(np.flatnonzero(rho >= best - 0.02)[-1])    # a repeating sound: its latest match
    from_s = (at - len(pad)) / r
    until_s = from_s + len(t) / r
    y = deck_reel.analysis_mono(x, rate)
    end = deck_reel.track_ending(y)
    m.update({"ending_match": round(best, 2), "ending_from_file_s": round(from_s, 2),
              "ending_until_file_s": round(until_s, 2), "file_hit_s": round(end["hit_s"], 2),
              "file_end_s": round(end["end_s"], 2)})
    if best < ENDING_MATCH_MIN:
        return [f"sound: the music's last {ENDING_WINDOW_S:.0f} s cannot be found in its own file (match "
                f"{best:.2f}), so they are not the track's real ending (A9)"], m
    if until_s < end["hit_s"] - 0.05:
        return [f"sound: the music's last {ENDING_WINDOW_S:.0f} s are a fade of a sustained section, not the "
                f"track's real ending: they play the file at {from_s:.1f} to {until_s:.1f} s, and its ending "
                f"(final hit at {end['hit_s']:.1f} s, decay to {end['end_s']:.1f} s) never plays (A9)"], m
    if unducked:
        seg = x[max(0, int(from_s * rate)):max(0, int(until_s * rate))]
        bb = np.asarray(bed[-len(seg):], dtype=np.float64) if len(seg) else bed[:0]
        w = int(0.1 * rate)
        k = min(len(seg), len(bb)) // w
        if k >= 6:
            def lev(a):
                a = a[-k * w:].mean(axis=1) if a.ndim == 2 else a[-k * w:]
                return 20 * np.log10(np.sqrt(np.mean(a.reshape(k, w) ** 2, axis=1)) + 1e-9)
            ratio = lev(bb) - lev(np.asarray(seg, dtype=np.float64))
            heard = lev(np.asarray(seg, dtype=np.float64)) > lev(np.asarray(seg, dtype=np.float64)).max() - 40
            ratio = ratio[:-1][heard[:-1]]          # the last 0.1 s carries the declick
            if len(ratio) >= 4:
                drop = float(np.median(ratio[:len(ratio) // 3]) - np.median(ratio[-max(2, len(ratio) // 4):]))
                m["ending_gain_drop_db"] = round(drop, 1)
                if drop > ENDING_GAIN_DROP_DB:
                    return [f"sound: the music's last {ENDING_WINDOW_S:.0f} s are faded {drop:.0f} dB under the "
                            "file's own level, a gain fade, not the track's real ending (A9)"], m
    return [], m


def ending_by_ear(bed, rate: int) -> tuple[list[str], dict]:
    """A9 with no music file to compare: a fade of a sustained section falls FADE_DROP_DB or more over
    the last 2.4 s while the beat keeps hitting to the end; a real ending stops hitting and decays."""
    pass  # numpy is imported at module level
    import deck_reel
    y = deck_reel.analysis_mono(bed, rate)
    fps = deck_reel.ANALYSIS_RATE / deck_reel.ANALYSIS_HOP
    level = np.maximum(deck_reel.frame_levels(y), -90.0)   # digital silence counts as -90 dB, not -240
    env = deck_reel.onset_envelope(y)
    n = min(len(level), len(env))
    if n < int(8 * fps):
        return [], {}
    level, env = level[:n], env[:n]
    before = slice(n - int(5.4 * fps), n - int(2.4 * fps))
    drop = float(np.median(level[before]) - np.median(level[n - int(0.5 * fps):n - int(0.1 * fps)]))
    pk = np.flatnonzero((env[1:-1] > env[:-2]) & (env[1:-1] >= env[2:])) + 1
    ref = pk[(pk >= n - int(10 * fps)) & (pk < n - int(2.4 * fps))]
    if not len(ref):
        return [], {"ending_drop_db": round(drop, 1)}
    strong = env[ref].max() * 0.25
    rate_before = np.sum(env[ref] >= strong) / ((len(range(*slice(n - int(10 * fps), n - int(2.4 * fps)).indices(n))))
                                                / fps)
    last = pk[(pk >= n - int(0.8 * fps)) & (pk < n - int(0.1 * fps))]
    hits_last = int(np.sum(env[last] >= strong * 0.5))
    # A gain fade (ffmpeg's afade, linear in amplitude) falls ever faster in dB toward the cut, where a
    # natural decay falls at an even rate: compare the fall over its last 0.3 s with the 0.8 s before.
    def at(sec: float) -> float:
        i = n - int(sec * fps)
        return float(np.median(level[max(0, i - 5):i + 5]))
    early, late = (at(1.2) - at(0.4)) / 0.8, (at(0.4) - at(0.1)) / 0.3
    speeding = late >= 20.0 and late >= 1.6 * max(early, 1.0)
    m = {"ending_drop_db": round(drop, 1), "ending_hits_last_s": hits_last,
         "ending_fall_db_s": [round(early, 1), round(late, 1)]}
    if drop >= FADE_DROP_DB and ((rate_before >= FADE_BEAT_ON and hits_last >= 1) or speeding):
        how = ("while its beat keeps hitting to the cut" if hits_last >= 1 and rate_before >= FADE_BEAT_ON
               else f"ever faster toward the cut ({early:.0f} then {late:.0f} dB a second), a gain fade's curve")
        return [f"sound: the music's last {ENDING_WINDOW_S:.0f} s are a fade of a sustained section, not the "
                f"track's real ending: the bed falls {drop:.0f} dB {how} (A9)"], m
    return [], m


def ending_problems(video: Path, facts: dict) -> tuple[list[str], dict]:
    """A9 (December 10th, 2026): the music's last 2 s are its own ending. Judged on the bed against
    the music file when the file is here, else on the bed by ear."""
    stem, unducked = bed_stem(Path(video), facts)
    if not stem:
        return [], {}
    import deck_reel
    x, rate = deck_reel.read_wav(stem)
    if len(x) < rate * (ENDING_WINDOW_S + 1):
        return [], {}
    src = music_source(Path(video), facts)
    probs, m = ending_against_file(x, rate, src, unducked) if src else ending_by_ear(x, rate)
    m["ending_stem"] = str(stem)
    return probs, m


def check(video: Path, facts_path: Path | None, out: Path | None, words: Path | None = None) -> tuple[int, dict]:
    facts = load_facts(facts_path)
    try:
        verdict = sound_motion_check.cached(Path(video), words)
    except (RuntimeError, OSError, ValueError) as error:
        rec = {"video": str(video), "passed": False, "unreadable": True,
               "problems": [f"the check could not read the video: {str(error)[:200]}"],
               "orders": ["build the Reel again: the file is unreadable, so it is never posted"]}
        _write(out, rec, None)
        return 2, rec
    verdict = apply_stem_ratio(verdict, stem_ratio(Path(video), words or sound_motion_check.find_words(Path(video)),
                                                   facts))
    late, heard = music_problems(Path(video), facts)
    tail, ear = ending_problems(Path(video), facts)
    late, heard = late + tail, dict(heard, **ear)
    if late or heard:
        verdict = dict(verdict, problems=list(verdict.get("problems", [])) + late,
                       sound=dict(verdict.get("sound") or {}, **heard),
                       passed=bool(verdict.get("passed")) and not late)
    mix, sound_words = sound_orders(verdict, facts)
    scenes = motion_orders(verdict, facts)
    rec = {"video": str(video), "video_sha256": verdict.get("sha256"), "passed": bool(verdict.get("passed")),
           "check_version": verdict.get("version"), "sound": verdict.get("sound"), "motion": verdict.get("motion"),
           "timeline": verdict.get("timeline"), "problems": verdict.get("problems", []),
           "work_orders": verdict.get("work_orders", []), "mix": mix, "sound_orders": sound_words,
           "scene_orders": scenes}
    _write(out, rec, verdict)
    return (0 if rec["passed"] else 1), rec


def _write(out: Path | None, rec: dict, verdict: dict | None) -> None:
    """fix.json keeps every round, so the record shows the work done before any fallback."""
    if not out:
        return
    out = Path(out)
    old = {}
    if out.is_file():
        try:
            old = json.loads(out.read_text())
        except ValueError:
            old = {}
    rounds = list(old.get("rounds") or [])
    rounds.append({"at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                   "video_sha256": rec.get("video_sha256"), "passed": rec["passed"],
                   "problems": rec.get("problems", [])[:12]})
    out.write_text(json.dumps(dict(rec, rounds=rounds), indent=1) + "\n")


def fallback(fix: Path, lane: str, edition: str, photos: list[Path], deadline: str | None,
             engine_broken: str | None, now: datetime | None = None) -> dict:
    """Write fallback.json beside the photos, or refuse. Never lowers the check's bar: the video still
    may not post; the same story goes out as its reviewed pictures on the platforms that take them."""
    now = now or datetime.now(timezone.utc)
    rec = json.loads(Path(fix).read_text())
    rounds = rec.get("rounds") or []
    failed = [r for r in rounds if not r.get("passed")]
    if rec.get("passed") or any(r.get("passed") for r in rounds[-1:]):
        raise SystemExit("video_fix: the video passes, so it posts; there is nothing to fall back from")
    if len(failed) < 2 or len({r.get("video_sha256") for r in failed}) < 2:
        raise SystemExit("video_fix: a fallback needs the record of work: at least two failed checks on two "
                         "different builds (a fix round between them). Carry out the orders and build again")
    if not engine_broken:
        if not deadline:
            raise SystemExit("video_fix: a fallback needs --deadline (the lane's last posting slot today) or "
                             "--engine-broken with the motion engine's own error")
        cut = datetime.fromisoformat(deadline)
        if cut.tzinfo is None:
            raise SystemExit("video_fix: --deadline needs a time zone")
        if now < cut:
            raise SystemExit(f"video_fix: it is before the lane's last slot ({deadline}); keep fixing")
    if lane not in LANES:
        raise SystemExit(f"video_fix: unknown lane {lane!r}")
    photos = [Path(p) for p in photos]
    if not photos or any(not p.is_file() for p in photos):
        raise SystemExit("video_fix: the fallback posts the story's own reviewed pictures; give them")
    folder = photos[0].parent
    if lane == "velocity":
        try:
            approved = json.loads((folder / "approved.json").read_text())
        except (OSError, ValueError):
            approved = {}
        files = approved.get("files") if approved.get("edition_id") == edition else None
        loose = [p.name for p in photos if not isinstance(files, dict) or files.get(p.name) != sha256(p)]
        if loose:
            raise SystemExit("video_fix: the fallback posts only reviewed pictures, and these are not in this "
                             "edition's approved.json (scripts/velocity/velocity.py approve): " + ", ".join(loose))
    out = {"edition_id": edition, "lane": lane, "at": now.isoformat(timespec="seconds"),
           "video": rec.get("video"), "video_sha256": rec.get("video_sha256"), "passed": False,
           "reason": ("the motion engine cannot render here: " + engine_broken[:200]) if engine_broken
           else f"the lane's last posting slot ({deadline}) came with the video still under the bar",
           "rounds": len(rounds), "last_problems": rec.get("problems", [])[:8],
           "platforms": {p: "photos" for p in PHOTO_PLATFORMS},
           "waits_for_the_video": ["youtube"],
           "photos": {p.name: sha256(p) for p in photos}}
    (folder / FALLBACK).write_text(json.dumps(out, indent=1) + "\n")
    return out


def port_problems() -> list[str]:
    """The check is TexasAIDispatch's file carried byte for byte; config/sound_motion_check.json pins it."""
    try:
        pin = json.loads(PORT.read_text())
    except (OSError, ValueError):
        return [f"{PORT.relative_to(REPO)} is missing or unreadable"]
    have = sha256(HERE / "sound_motion_check.py")
    if have != pin.get("sha256"):
        return [f"scripts/sound_motion_check.py is not the pinned copy of {pin.get('source_repo')} "
                f"{pin.get('source_commit', '')[:12]} (sha256 {have[:12]} against {str(pin.get('sha256'))[:12]}): "
                f"copy the sibling's file byte for byte and pin its commit and hash, never edit this copy"]
    return []


# ----------------------------------------------------------------------------------------------
# self-test: a Reel refused for a slideshow and a clashing bed is remade from its orders and passes

def _rigged_scene(seed: int) -> str:
    return f"""<!doctype html><html><head><style>html,body{{margin:0;background:#1d3b4f}}</style></head><body>
<svg id="s" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
 <rect width="1080" height="1350" fill="hsl({seed * 47 % 360},35%,24%)"/>
 <rect x="0" y="900" width="1080" height="450" fill="hsl({seed * 47 % 360},30%,34%)"/>
 <rect x="560" y="420" width="360" height="480" fill="#d9a441"/>
 <rect id="ram" x="640" y="470" width="200" height="120" fill="#7a3b2e"/>
 <g transform="translate(300,560)"><rect x="-60" y="0" width="120" height="260" rx="30" fill="#e8d5b5"/>
  <circle cx="0" cy="-60" r="70" fill="#c98b5f"/>
  <rect id="eye" x="-35" y="-80" width="70" height="16" fill="#1b1b1b"/>
  <rect id="mouth" x="-25" y="-30" width="50" height="8" fill="#5a1f1f"/>
  <g id="arm"><rect x="0" y="-14" width="190" height="28" rx="14" fill="#f2e3c9"/></g></g>
 <g id="gear" transform="translate(220,1120)"><rect x="-90" y="-16" width="180" height="32" fill="#f0f0f0"/>
  <rect x="-16" y="-90" width="32" height="180" fill="#f0f0f0"/></g>
 <rect id="lamp" x="860" y="960" width="120" height="120" fill="#333"/>
</svg>
<script>
window.renderReady = Promise.resolve(true);
const $ = (id) => document.getElementById(id);
window.txMotion = {{ seconds: 12, frame: (t) => {{
  const k = (Math.sin(t * 2.4 + {seed}) + 1) / 2;
  $('ram').setAttribute('y', 470 + 230 * k);
  $('arm').setAttribute('transform', 'translate(40,60) rotate(' + (-40 + 70 * k) + ')');
  $('eye').setAttribute('height', (t % 2.1) < 0.2 ? 3 : 16);
  $('mouth').setAttribute('height', 6 + 26 * Math.abs(Math.sin(t * 7.1)));
  $('gear').setAttribute('transform', 'translate(220,1120) rotate(' + (t * 90) + ')');
  $('lamp').setAttribute('fill', Math.floor(t * 2) % 2 ? '#ffd23f' : '#333');
}}}};
</script></body></html>"""


def self_test() -> int:
    bad = 0

    def ok(name, cond, detail=""):
        nonlocal bad
        print(("ok   " if cond else "FAIL ") + name + (f"  ({str(detail)[:400]})" if detail else ""))
        bad += not cond

    ok("the check is the sibling's file, byte for byte as pinned", not port_problems(), port_problems())

    # Mapping a verdict to orders, without rendering.
    facts = {"holds": [6.0, 6.0, 6.0], "mix": {"duck_db": -14.0, "between_db": -4.0, "fade_in": 0.25},
             "timeline": {"starts": [0.0, 5.5, 11.0], "end_start": 16.5, "scenes": ["slide-01", "slide-02", "slide-03"],
                          "moving": [True, False, False]}}
    verdict = {"passed": False, "sound": {"voice_to_music_db": 4.0},
               "motion": {"dead_shots": [[6.0, 11.0, 0.1, "a moving picture with nothing acting in it"],
                                         [16.8, 19.0, 0.0, "held still"]]},
               "problems": ["sound: the music fights the voice: 4.0 dB", "sound: the music is not in from the first frame",
                            "motion: this is a slideshow"]}
    mix, words = sound_orders(verdict, facts)
    ok("a clash ducks the bed deeper, by what the ratio is short and a margin", mix["duck_db"] == -22.0, mix)
    # The clash is measured on the stems when they rebuild the mix (December 24th, 2026): a pause in
    # words.json that still holds the voice made the mix check read -100 dB over a bed 20 dB down.
    import wave
    (REPO / "out").mkdir(exist_ok=True)     # gitignored scratch; a fresh CI checkout has none
    with tempfile.TemporaryDirectory(dir=REPO / "out") as td:
        td, sr = Path(td), sound_motion_check.SR
        rng = np.random.default_rng(7)
        t = np.arange(sr * 6) / sr
        voice = np.zeros_like(t)
        for a in (0.3, 1.5, 2.7, 3.9):                 # four spoken runs of one second
            seg = (t >= a) & (t < a + 1.0)
            voice[seg] = 0.2 * np.sin(2 * np.pi * 700 * t[seg]) * (1 + 0.3 * np.sin(2 * np.pi * 3 * t[seg]))
        tone = np.sin(2 * np.pi * 1100 * t) + 0.2 * rng.standard_normal(len(t))

        def wav(name, x):
            with wave.open(str(td / name), "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
                w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
            return str(td / name)

        # words.json ends each run 0.4 s early, so the "pauses" hold the voice.
        (td / "words.json").write_text(json.dumps({"words": [{"start": a, "end": a + 0.6}
                                                             for a in (0.3, 1.5, 2.7, 3.9)]}))
        res = {}
        for name, level in (("quiet", 0.004), ("loud", 0.15)):
            music = level * tone
            stems = {"voice": wav(f"{name}.voice.wav", voice), "music": wav(f"{name}.music.wav", music)}
            mixf = Path(wav(f"{name}.wav", voice + music))
            (td / f"{name}.wav.render.json").write_text(json.dumps({"stems": stems}))
            r = stem_ratio(mixf, td / "words.json", {})
            mixed = sound_motion_check.sound(mixf, td / "words.json")
            res[name] = (r, mixed["problems"])
        ok("a voice the word timings cut short is not read as a clash when the stems show the bed far under it",
           res["quiet"][0] is not None and not res["quiet"][0]["problems"]
           and res["quiet"][0]["voice_to_music_db"] >= sound_motion_check.MIN_VMR_DB, res["quiet"])
        ok("a bed as loud as the voice is still a clash on the stems",
           res["loud"][0] is not None and any("fights the voice" in q for q in res["loud"][0]["problems"]),
           res["loud"][0])
        v2 = apply_stem_ratio({"passed": False, "problems": ["sound: the music fights the voice: 4.0 dB",
                                                             "motion: this is a slideshow"],
                               "work_orders": [], "sound": {"voice_to_music_db": 4.0}}, res["quiet"][0])
        ok("the stems' verdict replaces only the mix's clash findings",
           v2["problems"] == ["motion: this is a slideshow"] and v2["sound"]["ratio_from"] == "stems"
           and v2["passed"] is False, v2)
        ok("missing stems leave the mix check standing", stem_ratio(td / "words.json", None, {}) is None)

    ok("a late bed starts at level on frame 0", mix["fade_in"] == 0.0)
    orders = motion_orders(verdict, facts)
    named = [o["name"] for o in orders]
    ok("a dead shot names the scene that holds it", "slide-02" in named and "slide-01" not in named, orders)
    ok("a still plate is ordered rigged with window.txMotion", any("window.txMotion" in o["order"] for o in orders
                                                                    if o["name"] == "slide-02"))
    ok("the end card is named, not blamed on a scene", any(o["name"] == "end card" for o in orders))
    lyria = dict(facts, music={"source": "lyria", "beat_file": "/x/reel.beat.mp3", "beat_sha256": "ab", "style": "s",
                               "model": "m"})
    ok("a remake reads the beat it already paid for", sound_orders({"problems": []}, lyria)[0].get("beat_file")
       == "/x/reel.beat.mp3")
    cut = dict(facts, timeline=dict(facts["timeline"], end_start=17.0, end_fade=0.0))
    tail = dict(verdict, motion={"dead_shots": [[15.8, 17.0, 0.0, "held still"]]})
    named = [o["name"] for o in motion_orders(tail, cut)]
    ok("with no end card, a dead shot at the cut is the last scene's", named == ["slide-03"], named)

    # H2 and A2 on the music itself (December 10th, 2026): a bed silent until 0.9 s under a voice that
    # starts at 0.2 s is refused, though the mix's first sound is the voice.
    try:
        pass  # numpy is imported at module level
        import deck_reel
    except ImportError as e:
        print(f"FAIL the music check needs deck_reel ({e})")
        return 1
    with tempfile.TemporaryDirectory(prefix="video_fix_music_") as d:
        t = Path(d)
        rate = 48000
        tt = np.arange(rate * 4) / rate
        bed = 0.2 * np.sin(2 * np.pi * 330 * tt)
        late_bed = bed.copy()
        late_bed[: int(0.9 * rate)] = 0.0
        deck_reel.write_wav(t / "late.music.wav", np.stack([late_bed, late_bed], axis=1), rate)
        deck_reel.write_wav(t / "ontime.music.wav", np.stack([bed, bed], axis=1), rate)
        lib = {"music": {"source": "lyria"}}
        probs, m = music_problems(t / "late.mp4", lib)
        ok("a bed silent until 0.9 s is refused, judged on the music stem, not the mix",
           probs and "not in from the first frame" in probs[0] and abs(m["music_first_sound_s"] - 0.9) < 0.02,
           (probs, m))
        ok("its order starts the bed at level on frame 0", sound_orders({"problems": probs}, lib)[0]["fade_in"] == 0.0)
        ok("a bed in from frame 0 passes", music_problems(t / "ontime.mp4", lib)[0] == [])
        ok("a cut that carries no music is not judged for music",
           music_problems(t / "late.mp4", {"music": {"source": "none"}}) == ([], {}))

        # A9 (December 10th, 2026): the music's last 2 s are its own ending. Post 2's Lyria beat was cut
        # at 40.69 s with a gain fade on its sustained groove, 22 s before the beat's own ending.
        fx = deck_reel.groove_fixture(t / "groove.wav")
        deck_reel.run(["ffmpeg", "-y", "-v", "error", "-i", str(t / "groove.wav"), "-t", "17.9", "-af",
                       f"atrim=start={fx['lead_s']},asetpts=PTS-STARTPTS,afade=t=out:st=14.9:d=2.4",
                       "-ar", "48000", "-ac", "2", str(t / "faded.bed.wav")])
        faded, fr = deck_reel.read_wav(t / "faded.bed.wav")
        good, gf = deck_reel.bed_with_ending(t / "groove.wav", 17.3, t)
        deck_reel.write_wav(t / "ended.bed.wav", good.astype(np.float64), rate)
        probs, m = ending_against_file(faded, fr, t / "groove.wav", True)
        ok("a bed faded on its sustained groove is refused against its file (A9)",
           probs and "real ending" in probs[0] and m["ending_until_file_s"] < fx["hit_s"], (probs, m))
        ok("the same fade is refused by ear when the file is not here",
           bool(ending_by_ear(faded, fr)[0]), ending_by_ear(faded, fr))
        probs, m = ending_against_file(good, rate, t / "groove.wav", True)
        ok("a bed joined into the track's outro on a bar line passes against its file",
           probs == [] and m["ending_until_file_s"] >= fx["hit_s"], (probs, m, gf))
        ok("and passes by ear", ending_by_ear(good, rate)[0] == [], ending_by_ear(good, rate))
        quiet = good.astype(np.float64).copy()
        k = int(2.4 * rate)
        quiet[-k:] *= np.linspace(1.0, 0.0, k)[:, None]
        ok("the real ending under a gain fade of its own is still refused (A9)",
           any("gain fade" in p for p in ending_against_file(quiet, rate, t / "groove.wav", True)[0]))
        lib = {"music": {"source": "library", "file": str(t / "groove.wav"),
                         "file_sha256": deck_reel.sha256_file(t / "groove.wav")}}
        probs, m = ending_problems(t / "faded.mp4", lib)
        ok("the check reads the un-ducked bed beside the Reel and refuses its fade",
           probs and m["ending_stem"].endswith("faded.bed.wav"), (probs, m))
        ok("its order builds the bed again on the music's own ending",
           any("own ending" in w for w in sound_orders({"problems": probs}, lib)[1]))
        ok("the bed on its own ending passes the check", ending_problems(t / "ended.mp4", lib)[0] == [])
        wrong = {"music": dict(lib["music"], file_sha256="0" * 64)}
        ok("a music file whose bytes are not the ones the Reel names is not trusted (judged by ear)",
           music_source(t / "faded.mp4", wrong) is None and ending_problems(t / "faded.mp4", wrong)[0])

    # The whole loop, rendered: a slideshow Reel with a bed on the voice is refused, the orders are
    # carried out (scenes rigged and rendered moving, the bed ducked), and the remake passes.
    try:
        import deck_reel
        import reel_voice
        from PIL import Image
        sys.path.insert(0, str(HERE / "carousel"))
        import motion_plates
    except ImportError as e:
        print(f"FAIL the loop test needs deck_reel and Pillow ({e})")
        return 1
    from datetime import date as Date
    with tempfile.TemporaryDirectory(prefix="video_fix_test_") as d:
        t = Path(d)
        plates, slides, rows = t / "plates", [], []
        plates.mkdir()
        heads = ["A press in Lubbock stamps steel all night", "The line counts every panel it makes",
                 "Four workers watch the whole floor", "The plant asks for power in March"]
        for i, h in enumerate(heads):
            stem = f"slide-0{i + 1}"
            (t / f"{stem}.html").write_text(_rigged_scene(i + 1))
            Image.new("RGB", (1080, 1350), (40 + 30 * i, 60, 80)).save(t / f"{stem}.png")
            slides.append(t / f"{stem}.png")
            rows.append({"n": i + 1, "kicker": "THE PRESS", "headline": h,
                         "body": "The press runs on the same schedule every night of the week."})
        (t / "copy.json").write_text(json.dumps({"slides": rows}))
        stills = motion_plates.render_all([t / f"slide-0{i + 1}.html" for i in range(4)], t / "rendered", seconds=1)
        if stills.get("error"):
            print("FAIL " + stills["error"])
            return 1
        for i in range(4):
            Image.open(t / "rendered" / f"slide-0{i + 1}-plate.png").save(plates / f"slide-0{i + 1}-plate.png")

        def loud_bed(prompt, out):     # a stand-in beat: a chord across the speech band, loud
            import subprocess
            tones = [f"sine=f={f}:d=60" for f in (220, 330, 440, 660, 1200, 2400)]
            args = sum((["-f", "lavfi", "-i", x] for x in tones), [])
            subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex",
                            "amix=inputs=6:normalize=0,volume=0.15", str(out)], check=True)
            return out

        def read(line):                # a stand-in read with its energy where speech has it (formants)
            pass  # numpy is imported at module level
            rate = 24000
            secs = max(0.6, len(line.split()) / reel_voice.WORDS_PER_SECOND)
            t = np.arange(int(rate * secs)) / rate
            env = np.clip(np.sin(2 * np.pi * 2.2 * t), 0, None) ** 0.5
            rng = np.random.default_rng(len(line))
            x = env * (np.sin(2 * np.pi * 180 * t) + 0.6 * np.sin(2 * np.pi * 900 * t)
                       + 0.4 * np.sin(2 * np.pi * 2100 * t) + 0.2 * rng.standard_normal(len(t)))
            pad = np.zeros(int(rate * 0.3))
            return np.concatenate([pad, 0.2 * x, pad]), rate

        common = dict(day=Date(2026, 12, 9), voice_synth=read, lyria=True,
                      beat_generator=loud_bed)
        # deck_reel will not mix the bed this near the voice (DUCK_CEILING_DB, BETWEEN_CEILING_DB), so
        # the ceilings are lifted for this one build: the check has to be shown going red on such a mix.
        ceilings = deck_reel.DUCK_CEILING_DB, deck_reel.BETWEEN_CEILING_DB
        deck_reel.DUCK_CEILING_DB = deck_reel.BETWEEN_CEILING_DB = 0.0
        try:
            first = deck_reel.build(slides, t / "reel.mp4", t / "copy.json", plates,
                                    mix={"duck_db": -2.0, "between_db": 0.0}, **common)
        finally:
            deck_reel.DUCK_CEILING_DB, deck_reel.BETWEEN_CEILING_DB = ceilings
        (t / "reel.json").write_text(json.dumps(first))
        code, rec = check(t / "reel.mp4", t / "reel.json", t / "fix.json")
        ok("a slideshow Reel with the bed on the voice is refused", code == 1 and any(
            p.startswith("motion:") for p in rec["problems"]) and any("fights" in p for p in rec["problems"]),
            rec["problems"])
        ok("every still scene is ordered rigged", {o["name"] for o in rec["scene_orders"] if o["scene"]}
           <= {f"slide-0{i + 1}" for i in range(4)} and rec["scene_orders"], rec["scene_orders"])
        ok("the remake reuses the beat it paid for", rec["mix"].get("beat_file") and Path(rec["mix"]["beat_file"]).is_file())
        ok("the remake ducks the bed under the voice", rec["mix"]["duck_db"] < -2.0, rec["mix"])
        try:
            fallback(t / "fix.json", "velocity", "velocity-2026-12-09-1", slides, "2026-12-09T00:00:00+00:00", None)
            ok("one failed check is no reason to fall back", False)
        except SystemExit:
            ok("one failed check is no reason to fall back", True)
        # Carry out the orders: the scenes render moving, the mix is the order's.
        moving = motion_plates.render_all([t / f"slide-0{i + 1}.html" for i in range(4)], plates)
        ok("the rigged scenes render moving", moving["ok"], moving)
        calls, code2, rec2, n = [], 1, rec, 1
        while code2 != 0 and n < 4:    # the lane's loop: build from the orders, check, again, until it passes
            n += 1
            built = deck_reel.build(slides, t / f"reel{n}.mp4", t / "copy.json", plates, mix=rec2["mix"],
                                    **dict(common, beat_generator=lambda p, o: calls.append(1)))
            (t / f"reel{n}.json").write_text(json.dumps(built))
            code2, rec2 = check(t / f"reel{n}.mp4", t / f"reel{n}.json", t / "fix.json")
            (t / f"reel{n}.mp4").unlink()
        ok("no new beat was paid for on any remake", not calls and built["music"].get("source") == "lyria")
        ok(f"the remade Reel passes the sound and motion check (round {n})", code2 == 0,
           (rec2["problems"], rec2["motion"], rec2["sound"]))
        hist = json.loads((t / "fix.json").read_text())["rounds"]
        ok("fix.json keeps every round", len(hist) == n and hist[-1]["passed"] and not hist[0]["passed"])
        try:
            fallback(t / "fix.json", "velocity", "velocity-2026-12-09-1", slides, "2026-12-09T00:00:00+00:00", None)
            ok("a passing video never falls back", False)
        except SystemExit:
            ok("a passing video never falls back", True)
        # Two failed builds and the slot gone: the day still posts, as pictures, with YouTube waiting.
        f = t / "fix_failed.json"
        f.write_text(json.dumps({"passed": False, "video_sha256": "b", "problems": ["motion: slideshow"],
                                 "rounds": [{"passed": False, "video_sha256": "a"}, {"passed": False, "video_sha256": "b"}]}))
        try:
            fallback(f, "velocity", "velocity-2026-12-09-1", slides, "2026-12-10T05:00:00+00:00", None,
                     now=datetime(2026, 12, 9, 20, tzinfo=timezone.utc))
            ok("before the last slot it keeps fixing", False)
        except SystemExit:
            ok("before the last slot it keeps fixing", True)
        (t / "approved.json").write_text(json.dumps({"edition_id": "velocity-2026-12-09-1",
                                                     "files": {p.name: sha256(p) for p in slides}}))
        fb = fallback(f, "velocity", "velocity-2026-12-09-1", slides, "2026-12-10T05:00:00+00:00", None,
                      now=datetime(2026, 12, 10, 5, 1, tzinfo=timezone.utc))
        ok("at the last slot the story falls back to its pictures, YouTube waiting",
           (t / FALLBACK).is_file() and fb["platforms"]["instagram"] == "photos" and "youtube" not in fb["platforms"])
    print("video_fix self-test:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("check")
    c.add_argument("video", type=Path)
    c.add_argument("--facts", type=Path, help="the JSON line deck_reel.py printed for this build")
    c.add_argument("--out", type=Path, help="fix.json (rounds are kept)")
    c.add_argument("--words", type=Path)
    f = sub.add_parser("fallback")
    f.add_argument("--fix", type=Path, required=True)
    f.add_argument("--lane", required=True, choices=LANES)
    f.add_argument("--edition", required=True)
    f.add_argument("--photos", type=Path, nargs="+", required=True)
    f.add_argument("--deadline")
    f.add_argument("--engine-broken")
    sub.add_parser("port")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd == "check":
        code, rec = check(a.video, a.facts, a.out, a.words)
        print(json.dumps({k: rec.get(k) for k in ("passed", "problems", "sound_orders", "scene_orders", "mix")}))
        return code
    if a.cmd == "fallback":
        print(json.dumps(fallback(a.fix, a.lane, a.edition, a.photos, a.deadline, a.engine_broken)))
        return 0
    if a.cmd == "port":
        probs = port_problems()
        print("\n".join(probs) or "sound_motion_check.py is the pinned copy")
        return 1 if probs else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
