#!/usr/bin/env python3
"""Designed sound effects for Texas videos, generated in code, so no effect carries a licence or a
copyright claim and the same cue always sounds the same.

Why it exists (December 11th, 2026): the first Texas Velocity run's films scored zero of the playbook's
four points for designed effects (A6, 4 to 8 per 45 s, each with a reason) and the rest of its ten Sound
points on every round, because scripts/deck_reel.py mixed the voice and the music and nothing else. A
plan that named an effect could not hear it. Now a velocity scene names its effects in copy.json,

    "sfx": [{"kind": "thud", "on": "seventeen", "reason": "the count lands as the wall fills"},
            {"kind": "whoosh", "on": "@cut", "reason": "the move from the kitchen to the map"}]

and deck_reel.py places each one on its word (the same word time the scene's motion is keyed to, so
the hit lands with its visual event, A7) or on the scene's cut, mixes it on its own stem, and records
every cue for scripts/video_gate.py.

Each sound is short and has one transient. `onset` is where in the sound its hit sits, so the hit, not
the sound's first sample, lands on the cue.

    python3 scripts/sfx.py --self-test
"""
from __future__ import annotations

import sys

import numpy as np

RATE = 48000
# A6: 4 to 8 designed effects per 45 s, 3 big hits at most, never more than one effect in any 2 s.
PER_45S = (4, 8)
MIN_GAP_S = 2.0
BIG = {"thud", "stamp", "impact"}
MAX_BIG = 3


def _env(n: int, attack: float, decay: float) -> np.ndarray:
    t = np.arange(n) / RATE
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-np.maximum(t - attack, 0) / max(decay, 1e-4))


def _noise(n: int, seed: int) -> np.ndarray:
    return np.random.default_rng(seed).standard_normal(n)


def _lowpass(x: np.ndarray, hz: float) -> np.ndarray:
    k = np.exp(-2 * np.pi * hz / RATE)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - k) * v + k * acc
        y[i] = acc
    return y


def _band(x: np.ndarray, lo: float, hi: float) -> np.ndarray:
    return _lowpass(x, hi) - _lowpass(x, lo)


def whoosh(dur: float = 0.42) -> tuple[np.ndarray, float]:
    n = int(dur * RATE)
    t = np.arange(n) / n
    x = _band(_noise(n, 11), 300, 4200) * np.sin(np.pi * t) ** 2
    return x, dur * 0.55


def tick(dur: float = 0.05) -> tuple[np.ndarray, float]:
    n = int(dur * RATE)
    t = np.arange(n) / RATE
    x = np.sin(2 * np.pi * 2400 * t) * _env(n, 0.001, 0.008) + 0.4 * _noise(n, 3) * _env(n, 0.0005, 0.004)
    return x, 0.001


def pop(dur: float = 0.12) -> tuple[np.ndarray, float]:
    n = int(dur * RATE)
    t = np.arange(n) / RATE
    f = 520 + 380 * np.exp(-t / 0.02)
    x = np.sin(2 * np.pi * np.cumsum(f) / RATE) * _env(n, 0.002, 0.04)
    return x, 0.002


def thud(dur: float = 0.38) -> tuple[np.ndarray, float]:
    n = int(dur * RATE)
    t = np.arange(n) / RATE
    f = 55 + 70 * np.exp(-t / 0.03)
    x = np.sin(2 * np.pi * np.cumsum(f) / RATE) * _env(n, 0.002, 0.12)
    x += 0.35 * _band(_noise(n, 7), 80, 1800) * _env(n, 0.001, 0.02)
    return x, 0.002


def stamp(dur: float = 0.3) -> tuple[np.ndarray, float]:
    n = int(dur * RATE)
    t = np.arange(n) / RATE
    body = np.sin(2 * np.pi * 180 * t) * _env(n, 0.001, 0.05)
    knock = _band(_noise(n, 5), 400, 3000) * _env(n, 0.0005, 0.015)
    return 0.7 * body + 0.8 * knock, 0.001


def chime(dur: float = 0.7) -> tuple[np.ndarray, float]:
    n = int(dur * RATE)
    t = np.arange(n) / RATE
    x = (np.sin(2 * np.pi * 1046.5 * t) + 0.6 * np.sin(2 * np.pi * 1568 * t)) * _env(n, 0.003, 0.22)
    return x, 0.003


def riser(dur: float = 0.8) -> tuple[np.ndarray, float]:
    """Builds to its cue: the hit is the sound's end."""
    n = int(dur * RATE)
    t = np.arange(n) / RATE
    f = 200 * (6 ** (t / dur))
    x = 0.5 * np.sin(2 * np.pi * np.cumsum(f) / RATE) + 0.5 * _band(_noise(n, 9), 500, 6000)
    x *= (t / dur) ** 2
    return x, dur - 0.01


def typing(dur: float = 0.55) -> tuple[np.ndarray, float]:
    n = int(dur * RATE)
    x = np.zeros(n)
    rng = np.random.default_rng(13)
    at = 0.0
    while at < dur - 0.05:
        k, _ = tick(0.03)
        i = int(at * RATE)
        x[i:i + len(k)] += k[: n - i] * rng.uniform(0.5, 1.0)
        at += rng.uniform(0.06, 0.11)
    return x, 0.001


def paper(dur: float = 0.25) -> tuple[np.ndarray, float]:
    n = int(dur * RATE)
    t = np.arange(n) / n
    x = _band(_noise(n, 21), 1500, 7000) * np.sin(np.pi * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t))
    return x, dur * 0.3


KINDS = {"whoosh": whoosh, "tick": tick, "pop": pop, "thud": thud, "stamp": stamp, "chime": chime,
         "riser": riser, "typing": typing, "paper": paper, "impact": thud, "click": tick}


def sound(kind: str) -> tuple[np.ndarray, float]:
    """(mono float array peaking at 1.0, seconds into it where its hit sits)."""
    if kind not in KINDS:
        raise ValueError(f"sfx: no effect called {kind!r}; the kinds are {', '.join(sorted(KINDS))}")
    x, onset = KINDS[kind]()
    x = np.asarray(x, dtype=np.float64)
    fade = min(len(x), int(0.004 * RATE))
    x[-fade:] *= np.linspace(1, 0, fade)
    return x / (np.max(np.abs(x)) + 1e-12), onset


def cue_problems(cues: list[dict], seconds: float) -> list[str]:
    """Playbook A6 and A7 on a list of placed cues [{kind, at, reason}]: the count per 45 s, the big
    hits, the spacing, and a written reason tied to meaning for each."""
    out = []
    lo, hi = PER_45S
    need = max(2, int(np.floor(lo * seconds / 45.0)))
    most = max(need, int(np.ceil(hi * seconds / 45.0)))
    if len(cues) < need:
        out.append(f"{len(cues)} designed effect(s) in {seconds:.0f} s; playbook A6 asks {lo} to {hi} per 45 s, "
                   f"so at least {need} here")
    if len(cues) > most:
        out.append(f"{len(cues)} designed effects in {seconds:.0f} s; playbook A6 allows at most {most} here")
    if sum(1 for c in cues if c.get("kind") in BIG) > MAX_BIG:
        out.append(f"more than {MAX_BIG} big hits (thud, stamp, impact)")
    ats = sorted(float(c["at"]) for c in cues if c.get("at") is not None)
    close = [round(b, 2) for a, b in zip(ats, ats[1:]) if b - a < MIN_GAP_S]
    if close:
        out.append(f"effects closer than {MIN_GAP_S:.0f} s apart at {close}")
    for c in cues:
        if c.get("kind") not in KINDS:
            out.append(f"no effect called {c.get('kind')!r}")
        if len(str(c.get("reason") or "").split()) < 4:
            out.append(f"the {c.get('kind')} at {c.get('at')} has no reason tied to the story (A7)")
    return out


def self_test() -> int:
    bad = 0

    def ok(name, cond):
        nonlocal bad
        bad += 0 if cond else 1
        print(f"  {'ok  ' if cond else 'FAIL'}  {name}")

    for k in KINDS:
        x, onset = sound(k)
        ok(f"{k} is short, peaks at full scale and has its hit inside it",
           0.02 < len(x) / RATE < 1.0 and abs(np.max(np.abs(x)) - 1.0) < 1e-6 and 0 <= onset < len(x) / RATE)
    good = [{"kind": "whoosh", "at": 1.0, "reason": "the move into the map"},
            {"kind": "thud", "at": 6.0, "reason": "the count lands on the wall"},
            {"kind": "tick", "at": 12.0, "reason": "the number types into the phone"},
            {"kind": "chime", "at": 20.0, "reason": "the payoff number resolves the question"}]
    ok("four reasoned, spaced effects in 30 s pass A6 and A7", cue_problems(good, 30.0) == [])
    ok("one effect in 30 s is too few", any("at least" in p for p in cue_problems(good[:1], 30.0)))
    ok("two effects a second apart fail the spacing",
       any("closer" in p for p in cue_problems(good + [{"kind": "pop", "at": 6.8, "reason": "a pop on the tag"}], 30.0)))
    ok("an effect with no reason fails A7",
       any("no reason" in p for p in cue_problems(good[:3] + [{"kind": "pop", "at": 25.0, "reason": ""}], 30.0)))
    ok("an unknown effect is refused", any("no effect" in p for p in
                                          cue_problems(good + [{"kind": "laser", "at": 27, "reason": "x y z w"}], 30.0)))
    print("sfx self-test:", "clean" if not bad else f"{bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else 0)
