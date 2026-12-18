"""Measure each velocity pool track for groove, hook, intro and drop, and say which to keep.

T, December 18th, 2026, on the free velocity tracks: pick by ear, not by tag, and keep only the ones
with a real drum groove and a hook. This script cannot listen. It measures the things a listener
hears as groove and hook, and the table it prints is labelled as measurement, not listening:

  grid      how steady the beat is (beat_grid confidence, 0 to 1; under 0.12 there is no grid)
  kick      how hard the kick and bass sit on the beat: the sub-200 Hz onset strength on the beat
            lines over its mean everywhere else (1.0 means the low end ignores the beat)
  hook      how much of the track comes back: the share of bars whose sound (pitch classes plus
            band levels, each normalised across the track) returns at least 4 bars away
  intro_s   seconds before the track is within 6 dB of its loud level
  drop      the strongest drop on a downbeat (full-band and sub-200 Hz rise), when there is one

A track is cut when it has no grid, when its kick or its repeats are plainly missing (kick under
KICK_FLOOR, hook under HOOK_FLOOR), or when it is weak on both at once (kick under KICK_MIN and hook
under HOOK_MIN). The first read of the pool (CI, December 18th, 2026) found every one of the 18 tracks
with a grid, kick 2.4 to 5.3 and hook 0.57 to 0.93; the two weakest on both were cut. The CI job (.github/workflows/track-ear.yml) downloads the pool and prints the
table; the pool itself is changed by hand in a separate commit from what the table shows.

  python scripts/velocity/track_ear.py --self-test
  python scripts/velocity/track_ear.py --cache .cache/velocity-tracks [--json out.json]
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

import deck_reel as dr  # noqa: E402

KICK_FLOOR = 2.0
HOOK_FLOOR = 0.5
KICK_MIN = 2.75
HOOK_MIN = 0.70
REPEAT_MIN = 0.8        # cosine similarity of two bars' normalised sound that counts as the same bar
REPEAT_GAP_BARS = 4


def kick_on_beat(low_env: np.ndarray, grid: dict | None) -> float:
    if not grid or not len(low_env) or low_env.mean() <= 0:
        return 0.0
    fps = dr.ANALYSIS_RATE / dr.ANALYSIS_HOP
    beat = grid["beat_s"] * fps
    first = (grid["downbeat_s"] * fps) % beat
    lines = np.round(np.arange(first, len(low_env) - 3, beat)).astype(int)
    if not len(lines):
        return 0.0
    on = np.zeros(len(low_env), bool)
    for d in (-2, -1, 0, 1, 2):
        idx = lines + d
        on[idx[(idx >= 0) & (idx < len(on))]] = True
    rest = low_env[~on]
    hit = np.array([low_env[max(0, i - 2):i + 3].max() for i in lines])
    return float(hit.mean() / (rest.mean() or 1e-9))


def bar_features(y: np.ndarray, grid: dict) -> np.ndarray:
    """One vector per bar: 12 pitch-class energies and 16 log band levels, z-scored across bars."""
    rate = dr.ANALYSIS_RATE
    n_fft = 4096
    freqs = np.fft.rfftfreq(n_fft, 1 / rate)
    keep = (freqs >= 60) & (freqs <= 3000)
    pc = (np.round(12 * np.log2(freqs[keep] / 440.0)) % 12).astype(int)
    edges = np.geomspace(40, 5500, 17)
    band = np.digitize(freqs, edges) - 1
    win = np.hanning(n_fft).astype(np.float32)
    bar_s = grid["bar_s"]
    start = grid["downbeat_s"] % bar_s
    rows = []
    t = start
    while (t + bar_s) * rate <= len(y):
        a, b = int(t * rate), int((t + bar_s) * rate)
        seg = y[a:b]
        hop = n_fft // 2
        frames = [seg[i:i + n_fft] * win for i in range(0, len(seg) - n_fft, hop)]
        if frames:
            mag = np.abs(np.fft.rfft(np.array(frames), axis=1)).mean(axis=0)
            chroma = np.bincount(pc, weights=mag[keep] ** 2, minlength=12)
            chroma = chroma / (chroma.sum() or 1.0)
            bands = np.array([np.log10((mag[band == k] ** 2).sum() + 1e-9) for k in range(16)])
            rows.append(np.concatenate([chroma, bands]))
        t += bar_s
    if len(rows) < 2:
        return np.zeros((len(rows), 28))
    f = np.array(rows)
    return (f - f.mean(axis=0)) / (f.std(axis=0) + 1e-9)


def hook_share(feat: np.ndarray) -> float:
    n = len(feat)
    if n < REPEAT_GAP_BARS + 2:
        return 0.0
    unit = feat / (np.linalg.norm(feat, axis=1, keepdims=True) + 1e-9)
    sim = unit @ unit.T
    hits = 0
    for i in range(n):
        far = [j for j in range(n) if abs(i - j) >= REPEAT_GAP_BARS]
        if far and sim[i, far].max() >= REPEAT_MIN:
            hits += 1
    return hits / n


def measure(path: Path) -> dict:
    x = dr.decode_audio(path)
    y = dr.analysis_mono(x, 48000)
    env = dr.onset_envelope(y)
    low_env = dr.onset_envelope(y, max_hz=200)
    grid = dr.beat_grid(env, None, low_env)
    level = dr.frame_levels(y)
    heard = level[level > dr.BED_FLOOR_DB]
    loud = float(np.percentile(heard, 95)) if len(heard) else None
    fps = dr.ANALYSIS_RATE / dr.ANALYSIS_HOP
    intro = None
    if loud is not None:
        up = np.flatnonzero(level > loud - 6.0)
        intro = round(float(up[0]) / fps, 2) if len(up) else None
    dur = len(y) / dr.ANALYSIS_RATE
    drop = dr.find_drop(y, grid, 0.0, dur, loud, env) if grid else None
    out = {"seconds": round(dur, 1), "bpm": grid["bpm"] if grid else None,
           "grid": grid["confidence"] if grid else 0.0,
           "kick": round(kick_on_beat(low_env, grid), 2),
           "hook": round(hook_share(bar_features(y, grid)), 2) if grid else 0.0,
           "intro_s": intro,
           "drop_s": round(drop["drop_s"], 1) if drop else None,
           "drop_db": round(drop["rise_db"], 1) if drop else None}
    why = []
    if not grid:
        why.append("no steady beat")
    if out["kick"] < KICK_FLOOR:
        why.append(f"kick off the beat ({out['kick']} < {KICK_FLOOR})")
    if out["hook"] < HOOK_FLOOR:
        why.append(f"little repeats ({out['hook']} < {HOOK_FLOOR})")
    if grid and out["kick"] < KICK_MIN and out["hook"] < HOOK_MIN and not why:
        why.append(f"weak groove and weak hook together (kick {out['kick']} < {KICK_MIN}, "
                   f"hook {out['hook']} < {HOOK_MIN})")
    out["keep"] = not why
    out["why"] = "; ".join(why)
    return out


def self_test() -> int:
    bad = []
    with tempfile.TemporaryDirectory() as d:
        groove = Path(d) / "groove.wav"
        dr.groove_fixture(groove, body=30.0)
        g = measure(groove)
        print("groove fixture:", json.dumps(g))
        if not g["keep"]:
            bad.append(f"a steady groove that repeats every bar was cut: {g['why']}")
        rng = np.random.default_rng(7)
        rate = 48000
        n = rate * 30
        t = np.arange(n) / rate
        # A drifting drone with noise bursts at random times: no beat, nothing comes back.
        drone = 0.2 * np.sin(2 * np.pi * (110 + 40 * np.sin(t / 7)) * t)
        for s in rng.uniform(0, 29.5, 40):
            a = int(s * rate)
            m = min(n - a, int(0.15 * rate))
            drone[a:a + m] += 0.3 * rng.standard_normal(m) * np.exp(-np.arange(m) / (0.03 * rate))
        free = Path(d) / "free.wav"
        import wave
        with wave.open(str(free), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            w.writeframes((np.clip(drone, -1, 1) * 32000).astype("<i2").tobytes())
        f = measure(free)
        print("drone fixture:", json.dumps(f))
        if f["keep"]:
            bad.append("a drone with random bursts was kept")
    for b in bad:
        print("FAIL", b)
    print("track_ear selftest:", "clean" if not bad else f"{len(bad)} failure(s)")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--cache", type=Path, default=Path(".cache/velocity-tracks"))
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    import velocity
    rows = []
    for t in velocity.pool():
        got = velocity.download(t, a.cache)
        if got is None:
            rows.append({"id": t["id"], "title": t["title"], "artist": t["artist"], "error": "download failed"})
            continue
        rows.append({"id": t["id"], "title": t["title"], "artist": t["artist"], "mood": t.get("mood"),
                     **measure(got)})
    print("Measured, not listened to. keep = a beat grid, the kick on the beat, and bars that come back.")
    print(f"{'id':28} {'bpm':>6} {'grid':>5} {'kick':>5} {'hook':>5} {'intro':>6} {'drop':>6} keep  why")
    for r in rows:
        if "error" in r:
            print(f"{r['id']:28} {r['error']}")
            continue
        print(f"{r['id']:28} {str(r['bpm']):>6} {r['grid']:>5} {r['kick']:>5} {r['hook']:>5} "
              f"{str(r['intro_s']):>6} {str(r['drop_s']):>6} {'yes' if r['keep'] else 'no ':4} {r['why']}")
    if a.json:
        a.json.write_text(json.dumps(rows, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
