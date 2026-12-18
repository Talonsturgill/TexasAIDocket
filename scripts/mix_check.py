#!/usr/bin/env python3
"""Listen to the finished mix of a Texas video, as it will post, and refuse a hot or muddy one.

Owner, December 18th, 2026, on the velocity posts: "There's no audio check. The music is so loud. It's
like over the voice, and it's just like every time I go to the video, it's way louder than any other
video", and minutes later: "when I go from a normal video or a post and then I scroll randomly and I end
up on one of our posts, I have to turn my phone down because it's just so fucking loud."

The checks that existed measured the mixer's stems before the limiter and the encoder (video_gate.py)
or the voice against the pauses around it in one band (sound_motion_check.py). Neither read the file
that posts. This one does:

  loudness        the finished file's integrated loudness is on its target (-16 LUFS for a Reel since
                  December 18th, 2026) within LUFS_TOL, and its true peak is at or under PEAK_MAX
  voice_on_top    the stems the mixer wrote beside the file are fitted to the FINISHED audio (least
                  squares, so the limiter's and encoder's gain is in the measure), then every 3 s window
                  the voice speaks in is read with ffmpeg's ebur128: the voice must clear the music by
                  VMR_MEDIAN_MIN LU at the median and VMR_P10_MIN LU in nine windows of ten
  pauses_stay_under  between lines and on the tail the music's momentary loudness stays BETWEEN_MIN LU
                  under the voice's own level, so it never jumps up to meet the voice

deck_reel.py runs the same measures on every Reel it renders and corrects its own mix until they pass,
so a refusal here is a renderer bug, not a work order. video_gate.py calls `check` on every video before
it posts, so the upload refuses what this refuses.

    python3 scripts/mix_check.py VIDEO [--lufs -16]
    python3 scripts/mix_check.py --self-test
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

RATE = 48000
LUFS_DEFAULT = -16.0
LUFS_TOL = 1.0
PEAK_MAX = -1.0
VMR_MEDIAN_MIN = 15.0
VMR_P10_MIN = 13.0
BETWEEN_MIN = 6.0
# Velocity Reels (T, December 18th, 2026, evening: the music "just as loud as the voice"): the mixer holds
# the bed 22 to 26 LU under speech and 18 dB under the voice in the gaps, so a velocity file is refused
# under these, read from the finished file.
VELOCITY_VMR_MEDIAN_MIN = 21.0
VELOCITY_VMR_P10_MIN = 19.0
VELOCITY_BETWEEN_MIN = 15.0
VOICED_WITHIN = 8.0     # a 3 s window is voiced when the voice's short-term loudness is this near its own level
QUIET_UNDER = 25.0      # a 0.4 s moment is a pause when the voice's momentary loudness is this far under it


def ebur128(path: Path, peak: bool = False) -> dict:
    """Integrated loudness, true peak, and the momentary and short-term series every 0.1 s."""
    af = "ebur128=framelog=info" + (":peak=true" if peak else "")
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", af, "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    t, mm, ss = [], [], []
    for line in err.splitlines():
        m = re.search(r"t:\s*([\d.]+).*?M:\s*(-?inf|nan|-?[\d.]+)\s+S:\s*(-?inf|nan|-?[\d.]+)", line)
        if m:
            t.append(float(m.group(1)))
            # silence reads -inf, or nan once the window holds nothing; both are "nothing there"
            mm.append(-120.0 if m.group(2).endswith(("inf", "nan")) else float(m.group(2)))
            ss.append(-120.0 if m.group(3).endswith(("inf", "nan")) else float(m.group(3)))
    tail = err[err.rfind("Summary"):]
    i = re.search(r"I:\s*(-?[\d.]+|-inf)\s*LUFS", tail)
    p = re.search(r"Peak:\s*(-?[\d.]+|-inf)\s*dBFS", tail)
    return {"t": np.array(t), "M": np.array(mm), "S": np.array(ss),
            "I": float(i.group(1)) if i and i.group(1) != "-inf" else -120.0,
            "peak": float(p.group(1)) if p and p.group(1) != "-inf" else -120.0}


def read_wav(path: Path) -> np.ndarray:
    with wave.open(str(path), "rb") as w:
        if w.getframerate() != RATE or w.getsampwidth() != 2:
            raise ValueError(f"{path} is not 16-bit {RATE} Hz")
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0
        return x.reshape(-1, w.getnchannels())


def write_wav(path: Path, x: np.ndarray) -> None:
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 1:
        x = np.repeat(x[:, None], 2, axis=1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(x.shape[1])
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def stems_for(video: Path) -> dict[str, Path]:
    """The mixer's stems beside the file: <stem>.voice.wav and so on. A platform copy (reel_facebook.mp4,
    the same bytes) reads its source's."""
    video = Path(video)
    names = [video.stem]
    for suffix in ("_facebook", "_pinterest"):
        if video.stem.endswith(suffix):
            names.append(video.stem[: -len(suffix)])
    for name in names:
        found = {k: video.with_name(f"{name}.{k}.wav") for k in ("voice", "music", "sfx")}
        found = {k: p for k, p in found.items() if p.is_file()}
        if "voice" in found and "music" in found:
            return found
    return {}


def lag_of(final: np.ndarray, ref: np.ndarray, most: int = RATE // 10) -> int:
    """Samples the finished audio runs behind the stems (the AAC encoder's priming delay), by
    cross-correlation over the first 20 s, within +-`most`."""
    n = min(len(final), len(ref), RATE * 20)
    a, b = final[:n].mean(axis=1), ref[:n].mean(axis=1)
    size = 1 << int(np.ceil(np.log2(2 * n)))
    c = np.fft.irfft(np.fft.rfft(a, size) * np.conj(np.fft.rfft(b, size)), size)
    c = np.concatenate([c[-most:], c[:most + 1]])
    return int(np.argmax(c)) - most


def fitted(final: np.ndarray, stems: dict[str, np.ndarray]) -> dict[str, float]:
    """Each stem's gain in the finished audio, by least squares over the whole file."""
    n = min([len(final)] + [len(x) for x in stems.values()])
    keys = list(stems)
    a = np.stack([stems[k][:n].mean(axis=1) for k in keys], axis=1)
    coef, *_ = np.linalg.lstsq(a, final[:n].mean(axis=1), rcond=None)
    return {k: float(max(c, 0.0)) for k, c in zip(keys, coef)}


def measure(video: Path, target: float = LUFS_DEFAULT, music: bool = True, style: str | None = None) -> dict:
    """{"measures", "problems"} for the finished file. `style` "velocity" holds it to the velocity mix."""
    med_min, p10_min, between_min = ((VELOCITY_VMR_MEDIAN_MIN, VELOCITY_VMR_P10_MIN, VELOCITY_BETWEEN_MIN)
                                     if style == "velocity" else (VMR_MEDIAN_MIN, VMR_P10_MIN, BETWEEN_MIN))
    video = Path(video)
    problems: list[str] = []
    with tempfile.TemporaryDirectory(prefix="mix_check_") as td:
        tmp = Path(td)
        wav = tmp / "final.wav"
        got = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vn", "-ac", "2", "-ar", str(RATE),
                              "-c:a", "pcm_s16le", str(wav)], capture_output=True, text=True)
        if got.returncode or not wav.is_file():
            return {"measures": {}, "problems": ["the file has no audio that can be read"]}
        whole = ebur128(video, peak=True)
        m = {"lufs": round(whole["I"], 1), "true_peak": round(whole["peak"], 1), "lufs_target": target}
        # How hot the loudest moments run beside the integrated figure: a file can sit at its target
        # and still jump out of a feed if its dynamics swing (short-term from 3 s, when the window fills).
        full = whole["t"] >= 2.95
        if full.any():
            m["short_term_max_lufs"] = round(float(np.max(whole["S"][full])), 1)
        if len(whole["M"]):
            m["momentary_max_lufs"] = round(float(np.max(whole["M"])), 1)
        if abs(whole["I"] - target) > LUFS_TOL:
            problems.append(f"loudness: the finished file is {whole['I']:.1f} LUFS; it posts at {target:.0f} "
                            f"+-{LUFS_TOL:.0f} LUFS ({'too loud' if whole['I'] > target else 'too quiet'})")
        if whole["peak"] > PEAK_MAX:
            problems.append(f"loudness: true peak {whole['peak']:.1f} dBTP, over {PEAK_MAX:.0f} dBTP")
        found = stems_for(video) if music else {}
        if not found:
            m["stems"] = "none"
            return {"measures": m, "problems": problems}
        final = read_wav(wav)
        raw = {k: read_wav(p) for k, p in found.items()}
        lag = lag_of(final, sum(x[:min(len(y) for y in raw.values())] for x in raw.values()))
        if lag > 0:
            final = final[lag:]
        elif lag < 0:
            raw = {k: x[-lag:] for k, x in raw.items()}
        m["encoder_lag_samples"] = lag
        g = fitted(final, raw)
        m["stem_gain_db"] = {k: round(20 * np.log10(v), 1) if v > 0 else None for k, v in g.items()}
        n = min([len(final)] + [len(x) for x in raw.values()])
        series = {}
        for k in ("voice", "music"):
            p = tmp / f"fit_{k}.wav"
            write_wav(p, raw[k][:n] * g[k])
            series[k] = ebur128(p)
        v, mu = series["voice"], series["music"]
        k = min(len(v["t"]), len(mu["t"]))
        if k == 0 or v["I"] <= -70:
            problems.append("voice_on_top: the voice stem is silent in the finished file")
            return {"measures": m, "problems": problems}
        st_ok = v["t"][:k] >= 2.95
        voiced = st_ok & (v["S"][:k] >= v["I"] - VOICED_WITHIN)
        vmr = (v["S"][:k] - mu["S"][:k])[voiced]
        pause = v["M"][:k] <= v["I"] - QUIET_UNDER
        between = (v["I"] - mu["M"][:k])[pause & (mu["M"][:k] > -70)]
        m.update(voice_lufs=round(v["I"], 1), music_lufs=round(mu["I"], 1),
                 voiced_windows=int(voiced.sum()), pause_moments=int(len(between)))
        if len(vmr):
            med, p10 = float(np.median(vmr)), float(np.percentile(vmr, 10))
            m.update(voice_over_music_median_lu=round(med, 1), voice_over_music_p10_lu=round(p10, 1))
            if med < med_min or p10 < p10_min:
                worst = float(v["t"][:k][voiced][int(np.argmin(vmr))])
                problems.append(f"voice_on_top: while the voice speaks it clears the music by {med:.1f} LU at the "
                                f"median and {p10:.1f} LU in the worst tenth (needs {med_min:.0f} and "
                                f"{p10_min:.0f}), worst at {worst:.1f} s")
        if len(between):
            low = float(np.percentile(between, 5))
            m["pause_music_under_voice_lu"] = round(low, 1)
            if low < between_min:
                problems.append(f"pauses_stay_under: between lines the music comes up to {low:.1f} LU under the "
                                f"voice's level (it stays {between_min:.0f} LU or more under)")
    return {"measures": m, "problems": problems}


def check(video: Path, target: float = LUFS_DEFAULT, music: bool = True, style: str | None = None) -> list[str]:
    return measure(video, target, music, style)["problems"]


# ---------------------------------------------------------------- self-test

def _speechish(rng, secs: float) -> np.ndarray:
    n = int(RATE * secs)
    t = np.arange(n) / RATE
    x = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / RATE)
    x[(f < 150) | (f > 4000)] = 0
    x = np.fft.irfft(x, n)
    x = x / (np.max(np.abs(x)) or 1) + 0.3 * np.sign(np.sin(2 * np.pi * 130 * t))
    return 0.3 * x * np.clip(np.sin(2 * np.pi * 3.5 * t), 0, 1) ** 0.7


def _make(tmp: Path, name: str, rng, music_under: float, between: float, master: float) -> Path:
    """A fake finished Reel: six lines of speech-like sound, a busy bed `music_under` dB under the voice
    while it speaks and `between` dB under it in the pauses, mastered to `master` LUFS."""
    lines = []
    for i, s in enumerate((3.0, 3.6, 3.2, 3.8, 3.0, 3.4)):
        lines += [_speechish(rng, s), np.zeros(int(RATE * (0.75 if i == 4 else 0.12)))]
    voice = np.concatenate([np.zeros(int(RATE * 0.15))] + lines + [np.zeros(int(RATE * 1.6))])
    n = len(voice)
    t = np.arange(n) / RATE
    bed = 0.25 * (np.sin(2 * np.pi * 55 * t) * (np.mod(t, 0.5) < 0.12)
                  + 0.5 * np.sin(2 * np.pi * 880 * t) * (np.mod(t, 0.25) < 0.05)
                  + 0.3 * np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) *
                                       (np.fft.rfftfreq(n, 1 / RATE) < 5000), n))
    env = np.convolve((np.abs(voice) > 1e-4).astype(float), np.ones(int(RATE * 0.3)), "same") > 0
    rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-12
    vr = rms(voice[env])
    bed = bed / rms(bed)
    level = np.where(env, vr * 10 ** (-music_under / 20), vr * 10 ** (-between / 20))
    level = np.convolve(level, np.ones(2400) / 2400, "same")
    mus = bed * level
    voice_p, mus_p = tmp / f"{name}.voice.wav", tmp / f"{name}.music.wav"
    mix = np.stack([voice + mus] * 2, axis=1)
    pk = np.max(np.abs(mix)) or 1
    write_wav(tmp / "pre.wav", mix / pk * 0.98)
    I = ebur128(tmp / "pre.wav")["I"]
    gain = master - I
    vid = tmp / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=black:s=108x192:d={n / RATE:.2f}",
                    "-i", str(tmp / "pre.wav"), "-af", f"aformat=sample_fmts=dbl,volume={gain:.2f}dB,"
                    "alimiter=limit=0.70:level=false", "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", str(vid)], check=True)
    k = 10 ** (gain / 20) * 0.98 / pk
    write_wav(voice_p, voice * k)
    write_wav(mus_p, mus * k)
    return vid


def self_test() -> int:
    rng = np.random.default_rng(7)
    bad = 0

    def ok(name: str, cond: bool, detail=None) -> None:
        nonlocal bad
        print(("  ok   " if cond else "  FAIL ") + name + ("" if cond else f"  {detail}"))
        bad += 0 if cond else 1

    with tempfile.TemporaryDirectory(prefix="mix_check_test_") as td:
        tmp = Path(td)
        old = measure(_make(tmp, "old", rng, 12.0, 4.0, -14.0))
        ok("the December 17th mix (music 12 dB under speech, 4 dB under between lines, -14 LUFS) is refused "
           "for loudness, the voice and the pauses",
           any(p.startswith("loudness") for p in old["problems"])
           and any(p.startswith("voice_on_top") for p in old["problems"])
           and any(p.startswith("pauses_stay_under") for p in old["problems"]), old)
        new = measure(_make(tmp, "new", rng, 20.0, 10.0, -16.0))
        ok("the house mix (20 dB under speech, 10 between, -16 LUFS) passes", not new["problems"], new)
        ok("the fitted stems read the voice near its level in the finished file",
           new["measures"].get("voice_over_music_median_lu", 0) >= VMR_MEDIAN_MIN, new["measures"])
        vel_old = measure(tmp / "new.mp4", style="velocity")
        ok("a velocity file at the house mix (music about 18 LU under speech, 10 dB under in the gaps) is refused",
           any(p.startswith("voice_on_top") for p in vel_old["problems"])
           and any(p.startswith("pauses_stay_under") for p in vel_old["problems"]), vel_old)
        vel = measure(_make(tmp, "vel", rng, 25.0, 19.0, -16.0), style="velocity")
        ok("the velocity mix (25 dB under speech, 19 between, -16 LUFS) passes", not vel["problems"], vel)
        hot = measure(_make(tmp, "hot", rng, 20.0, 10.0, -12.0))
        ok("a good balance mastered hot is still refused for loudness",
           any("too loud" in p for p in hot["problems"]), hot)
        cp = tmp / "new_facebook.mp4"
        cp.write_bytes((tmp / "new.mp4").read_bytes())
        ok("a platform copy reads its source's stems", stems_for(cp).get("voice") == tmp / "new.voice.wav")
        (tmp / "lone.mp4").write_bytes((tmp / "hot.mp4").read_bytes())
        lone = measure(tmp / "lone.mp4")
        ok("a file with no stems is still held to its loudness",
           lone["measures"].get("stems") == "none" and any("too loud" in p for p in lone["problems"]), lone)
    print("mix_check self-test: " + ("clean" if not bad else f"{bad} failed"))
    return 1 if bad else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video", nargs="?")
    ap.add_argument("--lufs", type=float, default=LUFS_DEFAULT)
    ap.add_argument("--style", choices=["velocity"], default=None)
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if not a.video:
        ap.error("give a video or --self-test")
    res = measure(Path(a.video), a.lufs, style=a.style)
    print(json.dumps(res, indent=1))
    return 1 if res["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())
