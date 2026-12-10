#!/usr/bin/env python3
"""The planned sound effects, made and placed on their actions, for the Texas Reels.

WHY (the judge's film review of the December 10th, 2026 velocity Reels): every scene plan named its
effects (a pen tap that lands the decision, a stamp, a chime), each with a reason, and
scripts/deck_reel.py never mixed one, so every draft scored 0 of 4 on the playbook's effects item
(section 8, Sound, "Effects 4 to 8 per 45s, each with a reason"). Neither repository carries effect
recordings (TexasAIDispatch keeps a catalog of designed effects, not the files), so each effect is
designed here in code, deterministic, short and dry, from the words of the plan's `what`.

WHERE. An effect lands on its visual event (playbook A7, within a frame): the shot's action peak,
which scripts/director_room.py `timing()` puts at the spoken time of the shot's peak word. Only a
plan sound of type `sfx` with a written reason is placed. Effects never overlap (A5: voice, music
and one effect at most), and at most EFFECTS_PER_45S per 45 seconds are kept, in plan order.

LEVEL. Under the voice: the effects track sits EFFECT_UNDER_VOICE_DB under the voice's loudness,
and the mixer writes it as its own stem so scripts/video_gate.py rebuilds the master from voice,
music and effects and its stray-sound check knows each cue.

    python3 scripts/reel_sfx.py --self-test
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EFFECTS_PER_45S = 8
MIN_GAP_S = 0.6
EFFECT_UNDER_VOICE_DB = -9.0

# keyword in the plan's `what` -> designed effect
KINDS = (
    (("whoosh", "swish", "swoosh", "sweep", "slide", "fly", "rush"), "whoosh"),
    (("chime", "ding", "bell", "ping", "notification", "alert", "beep"), "chime"),
    (("tick", "click", "tap", "type", "key", "switch", "toggle", "button"), "click"),
    (("stamp", "thud", "slam", "drop", "land", "hit", "knock", "gavel", "thump", "boom"), "thud"),
    (("paper", "page", "rustle", "flip", "shuffle", "sheet", "file"), "paper"),
    (("pop", "bubble", "snap"), "pop"),
)


def kind_of(what: str) -> str:
    w = (what or "").lower()
    for words, kind in KINDS:
        if any(k in w for k in words):
            return kind
    return "thud"


def _env(n: int, rate: int, attack: float, decay: float) -> np.ndarray:
    t = np.arange(n) / rate
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-np.maximum(t - attack, 0) / decay)


def _noise(n: int, seed: int) -> np.ndarray:
    return np.random.default_rng(seed).standard_normal(n)


def _lowpass(x: np.ndarray, rate: int, hz: float) -> np.ndarray:
    a = np.exp(-2 * np.pi * hz / rate)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def synth(what: str, rate: int = 48000, seed: int = 7) -> np.ndarray:
    """One designed effect, mono, peak 1.0. Deterministic for a given `what`."""
    kind = kind_of(what)
    seed = seed + sum(map(ord, what or ""))
    if kind == "whoosh":
        n = int(0.42 * rate)
        t = np.arange(n) / rate
        x = _noise(n, seed)
        # a band that rises and falls: noise through a moving one-pole, shaped by a swell
        cut = 600 + 3400 * np.sin(np.pi * t / t[-1])
        y = np.empty(n)
        acc = 0.0
        for i in range(n):
            a = np.exp(-2 * np.pi * cut[i] / rate)
            acc = (1 - a) * x[i] + a * acc
            y[i] = acc
        y *= np.sin(np.pi * t / t[-1]) ** 2
    elif kind == "chime":
        n = int(0.9 * rate)
        t = np.arange(n) / rate
        y = sum(g * np.sin(2 * np.pi * f * t) for f, g in ((1318.5, 1.0), (2637.0, 0.35), (3955.5, 0.12)))
        y *= _env(n, rate, 0.004, 0.22)
    elif kind == "click":
        n = int(0.05 * rate)
        y = _noise(n, seed) * _env(n, rate, 0.0005, 0.006)
        t = np.arange(n) / rate
        y += 0.6 * np.sin(2 * np.pi * 2200 * t) * _env(n, rate, 0.0005, 0.01)
    elif kind == "paper":
        n = int(0.3 * rate)
        y = _noise(n, seed) * _env(n, rate, 0.01, 0.08)
        y = y - _lowpass(y, rate, 1200)      # crisp, no rumble
    elif kind == "pop":
        n = int(0.12 * rate)
        t = np.arange(n) / rate
        y = np.sin(2 * np.pi * (900 - 2500 * t) * t) * _env(n, rate, 0.001, 0.03)
    else:   # thud: a low body and a short contact
        n = int(0.35 * rate)
        t = np.arange(n) / rate
        y = np.sin(2 * np.pi * (95 - 40 * t) * t) * _env(n, rate, 0.002, 0.09)
        y += 0.35 * _lowpass(_noise(n, seed), rate, 2500) * _env(n, rate, 0.0005, 0.015)
    y = np.asarray(y, dtype=np.float64)
    pk = float(np.max(np.abs(y))) or 1.0
    return (y / pk).astype(np.float32)


def cues(plan: dict, words: list[dict], offset: float = 0.0) -> tuple[list[dict], str]:
    """Each planned effect at its shot's action peak, as [{"at_s", "what", "why", "shot"}], and why
    none were placed when the list is empty. `words` are the voice's [{"word", "start"}] in Reel seconds."""
    sys.path.insert(0, str(HERE))
    import director_room
    t = director_room.timing(plan, words, offset)
    at = {b["id"]: b["at_s"] for b in t["beats"] if b.get("kind") == "action"}
    if not t["ok"] and not at:
        return [], "the plan's lines did not match the voice: " + "; ".join(t["problems"][:2])
    out: list[dict] = []
    for sh in director_room.shots_of(plan):
        for s in sh.get("sound") or []:
            if (s.get("type") or "sfx").lower() != "sfx" or len((s.get("why") or "").split()) < 3:
                continue
            when = at.get(sh.get("shot_id"))
            if when is None:
                continue
            if any(abs(when - c["at_s"]) < MIN_GAP_S for c in out):
                continue
            if sum(1 for c in out if c["at_s"] > when - 45.0) >= EFFECTS_PER_45S:
                continue
            out.append({"at_s": round(float(when), 3), "what": s.get("what") or "", "why": s.get("why"),
                        "shot": sh.get("shot_id"), "kind": kind_of(s.get("what") or "")})
    out.sort(key=lambda c: c["at_s"])
    return out, "" if out else "the plan names no effect with a reason on a shot the voice reaches"


def track(placed: list[dict], n: int, rate: int = 48000) -> np.ndarray:
    """The effects on one mono track of n samples, each starting on its cue, none overlapping."""
    x = np.zeros(n, dtype=np.float32)
    for i, c in enumerate(placed):
        a = int(round(c["at_s"] * rate))
        if a >= n:
            continue
        fx = synth(c["what"], rate)
        nxt = int(round(placed[i + 1]["at_s"] * rate)) if i + 1 < len(placed) else n
        fx = fx[:max(0, min(len(fx), nxt - a, n - a))]
        if len(fx) > 64:
            fx[-64:] *= np.linspace(1, 0, 64, dtype=np.float32)   # no click where an effect is cut short
        x[a:a + len(fx)] += fx
    return x


def self_test() -> int:
    bad = 0

    def ok(name, cond, detail=""):
        nonlocal bad
        print(("ok   " if cond else "FAIL ") + name + (f"  ({detail})" if detail else ""))
        bad += not cond

    for what in ("pen tap", "whoosh", "soft chime", "stamp lands", "paper flip", "pop", "unknown hum"):
        fx = synth(what)
        ok(f"{what!r} is a short, peak-normalized {kind_of(what)}",
           0.02 < len(fx) / 48000 < 1.0 and abs(float(np.max(np.abs(fx))) - 1.0) < 1e-3
           and np.array_equal(fx, synth(what)))
    plan = {"beats": [{"beat_id": "b1", "lines": [
        {"line_id": "L1", "text": "Austin signs the permit today.", "accent_word": "signs", "shots": [
            {"shot_id": "s1", "action": {"peak_word": "signs"},
             "sound": [{"type": "sfx", "what": "pen tap", "why": "lands the decision on the word"}]},
            {"shot_id": "s2", "action": {"peak_word": "the"},
             "sound": [{"type": "sfx", "what": "stamp", "why": "too close to the tap before it"}]}]},
        {"line_id": "L2", "text": "Nine thousand plans move faster.", "accent_word": "faster", "shots": [
            {"shot_id": "s3", "action": {"peak_word": "faster"},
             "sound": [{"type": "sfx", "what": "whoosh", "why": "the stack flies through the desk"},
                       {"type": "ambience", "what": "room tone", "why": "not an effect on an action"}]},
            {"shot_id": "s4", "action": {"peak_word": "move"},
             "sound": [{"type": "sfx", "what": "click"}]}]}]}]}
    spoken = "Austin signs the permit today. Nine thousand plans move faster.".split()
    words = [{"word": w, "start": 0.3 + 0.35 * i} for i, w in enumerate(spoken)]
    got, why = cues(plan, words)
    ok("each effect lands on its shot's peak word as spoken", [c["at_s"] for c in got] == [0.65, 3.45], got)
    ok("an effect within 0.6 s of another, one with no reason and a non-effect are left out",
       [c["shot"] for c in got] == ["s1", "s3"], got)
    tr = track(got, 48000 * 5)
    onset = int(np.argmax(np.abs(tr) > 0.05))
    ok("the track starts the first effect on its cue", abs(onset / 48000 - 0.65) < 1 / 30, onset / 48000)
    ok("nothing sounds before the first cue", float(np.max(np.abs(tr[:int(0.64 * 48000)]))) == 0.0)
    none, why = cues({"beats": []}, words)
    ok("a plan with no effects says why", none == [] and why)
    print("reel_sfx self-test:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else 2)
