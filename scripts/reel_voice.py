#!/usr/bin/env python3
"""A spoken read for the deck Reel and the weekly roundup Reel, voiced with Gemini TTS.

Owner, December 6th, 2026: "idk why ur not using gemini tts and giving voice to the videos".
The daily film in TexasAIDispatch has always carried a Gemini voice. The deck Reel and the roundup
Reel carried only music. From this change every Texas Reel is narrated.

WHAT IT READS. Only words a release gate already checked. Each slide's headline is read, and its
body's first sentence when the time budget allows, both straight from copy.json. Nothing is
paraphrased, so the narration can never say something the fact gates did not see. The spoken text
follows the outgoing-writing rules: no dashes, colons or semicolons (they become plain pauses), and
a sentence carrying a banned construction is left unread rather than reworded.

HOW IT SOUNDS. The same voice as the daily film (Charon, TexasAIDispatch config/voices.yaml), the
same primary and failover models, and the film's Texas place-name lexicon, spelled phonetically
in the spoken text only. Direction lives in a preamble above a fenced script, never inline, because
a model reads what it is given. Each slide is its own call, so every slide's read has an exact
measured length and the slide holds until its line is done. Audio is never time-stretched; a read
that will not fit is cut down to headlines, never sped up.

A soundcheck transcribes the whole read once and measures word accuracy against the script, so a
dropped or invented word is caught. A failed voice never stops the edition: the Reel ships with
music only and the JSON line says exactly why, so the run reports it.

    python3 scripts/reel_voice.py --self-test
"""
from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import paid_outputs  # noqa: E402  no video model; every paid take is kept before the next paid call

VOICE = "Charon"
MODEL_PRIMARY = "gemini-3.1-flash-tts-preview"
MODEL_FAILOVER = "gemini-2.5-pro-preview-tts"
MODEL_TRANSCRIBE = "gemini-3-flash-preview"
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
RATE = 48000
WORDS_PER_SECOND = 3.0          # planning estimate only, the pace the voice delivers (180 a minute); the real length is measured
ACCURACY_FLOOR = 0.85
TAKES = REPO / "out" / "paid" / "voice"   # every paid take, written and kept the moment it returns

# TexasAIDispatch config/voices.yaml, the names the model reliably gets wrong. Miami and Bowie are
# left out here because a deck can mean the Florida city or the singer.
PRONUNCIATION = {
    "Mexia": "muh-HAY-uh", "Boerne": "BURN-ee", "Bexar": "BEAR", "Manchaca": "MAN-shack",
    "Refugio": "ruh-FYOOR-ee-oh", "Palacios": "puh-LASH-us", "Burnet": "BURN-it",
    "Gruene": "GREEN", "Llano": "LAN-oh", "Nacogdoches": "nack-uh-DOH-chiss",
    "Waxahachie": "wawks-uh-HATCH-ee", "Quanah": "KWAH-nuh", "Pedernales": "PURR-duh-NAL-iss",
    "Guadalupe": "gwah-duh-LOOP", "Lamesa": "luh-MEE-suh", "Iraan": "IRA-ann",
    "Bandera": "ban-DAIR-uh",
    # December 11th, 2026: the velocity read of "Bosque County" was transcribed as "Bastrop County".
    "Bosque": "BOSS-kee",
}

PREAMBLE = (
    "You are narrating one slide of a short vertical news video about AI in Texas. Read ONLY the "
    "text inside the fenced block at the end of this message, exactly as written, and speak none "
    "of these instructions.\n\n"
    "Delivery: a clear, natural Texas news voice. Warm and conversational, like a sharp local "
    "reporter telling a neighbor what happened. Fast-paced and punchy, like a top short-form news "
    "creator: about three and a half words a second (200 words a minute). Keep that speed through "
    "numbers and names. Minimal pauses, tight breaths, energetic but clear. Not a radio announcer, "
    "not a hushed documentary, no upward sales lilt.\n\n"
)
# Playbook A11, 160 to 185 words a minute. Until December 10th, 2026 the preamble asked for about two
# and a half words a second, 150 a minute, and that day's reads came in at 72 to 167 inside a line,
# slowest on lines full of figures, and 106 to 122 over the whole Reel. The model reads under the
# pace it is asked for, so it is asked for the middle of the band and told to hold it through figures.
# December 11th, 2026, measured on Charon with gemini-3.1-flash-tts-preview on one 25 word line of
# figures: asked for 175 a minute it read 160, asked for 200 ("fast-paced and punchy") it read 183.
# The velocity posts of that night read 105 to 147 over the whole Reel and every judge docked A11. So
# the model is asked for 200 and lands inside the band; WORDS_PER_SECOND plans at what it delivers.
# A changed prompt is a changed cache key: the next take of each line is paid for once.
FENCE_OPEN, FENCE_CLOSE = "<<<SCRIPT", "SCRIPT>>>"

BANNED = (re.compile(r"\bpatterns?\b", re.I),
          re.compile(r"\bit'?s not\b[^.]{0,80}\bit'?s\b", re.I),
          re.compile(r"\bfollow (us|for)\b", re.I))


class VoiceUnavailable(RuntimeError):
    """No voice can be made in this environment or on this run."""


# ---------------------------------------------------------------- the words

# A period after a title or abbreviation never ends a sentence: no. 102's deck Reel stopped slide 8 at
# "state Rep." because the split took "Rep. John Bucy" for two sentences (December 16th, 2026).
ABBREVIATIONS = ("Rep", "Reps", "Sen", "Sens", "Gov", "Lt", "Dr", "Mr", "Mrs", "Ms", "St", "Jr", "Sr",
                 "Co", "Corp", "Inc", "Ltd", "Mt", "Ft", "No", "Gen", "Col", "Capt", "Prof", "vs", "U.S",
                 "U.K", "D.C")
_NO_BREAK = re.compile(r"(?:^|(?<=[\s(\"“]))(?:" + "|".join(re.escape(a) for a in ABBREVIATIONS) + r")\.$")


def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“$])", (text or "").strip())
    out: list[str] = []
    for p in (q.strip() for q in parts):
        if not p:
            continue
        if out and _NO_BREAK.search(out[-1]):
            out[-1] = f"{out[-1]} {p}"
        else:
            out.append(p)
    return out


def house_style(text: str) -> str:
    """Outgoing-writing rules on the spoken text: no dashes, colons or semicolons."""
    t = re.sub(r"\s*[—–]\s*|\s+-\s+", ", ", text)
    t = re.sub(r"(?<!\d):(?!\d)", ".", t)          # keep times like 9:30
    t = t.replace(";", ".")
    t = re.sub(r"[()\[\]]", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"\s+([.,!?])", r"\1", t)
    t = re.sub(r"\.\s*\.", ".", t)
    if t and t[-1] not in ".!?":
        t += "."
    return t


def clean_sentences(text: str) -> list[str]:
    return [house_style(s) for s in sentences(text) if not any(b.search(s) for b in BANNED)]


def estimate_seconds(text: str) -> float:
    return len(text.split()) / WORDS_PER_SECOND + 0.4


def plan_lines(rows: list[dict], budget_s: float) -> list[str]:
    """One spoken line per slide: every headline, then body first sentences while time allows.

    The cover gets its body sentence first, then the slides in order. Text comes word for word
    from copy.json, so nothing unchecked is ever said."""
    heads = [" ".join(clean_sentences(r.get("headline", ""))) for r in rows]
    bodies = [(clean_sentences(r.get("body", "")) or [""])[0] for r in rows]
    lines = list(heads)
    used = sum(estimate_seconds(l) for l in lines if l)
    for i in range(len(rows)):
        b = bodies[i]
        if not b or b in lines[i]:
            continue
        extra = estimate_seconds(b) - 0.4
        if used + extra <= budget_s:
            lines[i] = (lines[i] + " " + b).strip()
            used += extra
    return lines


def spoken_form(line: str) -> str:
    """What the model is given: the line with tricky Texas names spelled the way they sound."""
    out = line
    for name, say in PRONUNCIATION.items():
        out = re.sub(rf"\b{re.escape(name)}\b", say, out)
    return out


RETAKE_NOTE = ("This is a second take of a line the first take misread. Say every word in the block exactly "
               "as written, in order, dropping none and adding none.\n\n")


def prompt_for(line: str, retake: bool = False) -> str:
    return PREAMBLE + (RETAKE_NOTE if retake else "") + FENCE_OPEN + "\n" + spoken_form(line) + "\n" + FENCE_CLOSE + "\n"


def take_name(line: str, retake: bool = False) -> str:
    return hashlib.sha256((VOICE + "\n" + prompt_for(line, retake)).encode()).hexdigest()[:16]


# ---------------------------------------------------------------- the API

def _post(model: str, payload: dict, key: str, timeout: int = 180) -> dict:
    url = ENDPOINT.format(model=model)
    # Owner, December 8th, 2026: no video model, ever, and nothing paid may be left unkept.
    paid_outputs.refuse_request(url, payload)
    try:
        paid_outputs.may_spend(model)
    except paid_outputs.NotSaved as exc:
        raise VoiceUnavailable(f"spending stopped: {exc}") from exc
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key},
                                 method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def _retry_after(err: urllib.error.HTTPError) -> float:
    try:
        body = json.loads(err.read() or b"{}")
        for d in body.get("error", {}).get("details", []):
            if "retryDelay" in d:
                return min(90.0, float(str(d["retryDelay"]).rstrip("s")) + 1)
    except Exception:
        pass
    return 20.0


def call(models: list[str], payload: dict, key: str, attempts: int = 3) -> dict:
    """Primary model, then failover on repeated server errors. Rate limits wait and retry, at most
    `attempts` requests a model. Billing, quota and key refusals (402, 403) stop at once: a retry
    could only be another paid attempt."""
    last = ""
    for model in models:
        server_errors = 0
        for _ in range(attempts):
            try:
                return _post(model, payload, key)
            except urllib.error.HTTPError as e:
                last = f"{model} HTTP {e.code}"
                if e.code == 429:
                    time.sleep(_retry_after(e))
                    continue
                if e.code >= 500:
                    server_errors += 1
                    if server_errors >= 2:
                        break
                    time.sleep(4)
                    continue
                if e.code == 404:
                    break
                if e.code in (402, 403):
                    raise VoiceUnavailable(f"{last}: billing, quota or key refused, no retry") from e
                raise VoiceUnavailable(f"{last}: the request was refused") from e
            except (urllib.error.URLError, TimeoutError) as e:
                last = f"{model} unreachable ({e})"
                time.sleep(4)
    raise VoiceUnavailable(f"no answer from the voice models ({last})")


def parse_pcm(data: bytes, mime: str) -> tuple[np.ndarray, int]:
    m = re.search(r"rate=(\d+)", mime or "")
    if not m:
        raise VoiceUnavailable(f"no sample rate in mimeType {mime!r}")
    low = (mime or "").lower()
    if "l16" not in low and "pcm" not in low:
        raise VoiceUnavailable(f"unexpected audio encoding {mime!r}")
    return np.frombuffer(data, dtype="<i2").astype(np.float64) / 32768.0, int(m.group(1))


def gemini_synth(line: str, key: str, retake: bool = False) -> tuple[np.ndarray, int]:
    payload = {"contents": [{"parts": [{"text": prompt_for(line, retake)}]}],
               "generationConfig": {"responseModalities": ["AUDIO"],
                                    "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    js = call([MODEL_PRIMARY, MODEL_FAILOVER], payload, key)
    try:
        part = js["candidates"][0]["content"]["parts"][0]["inlineData"]
    except (KeyError, IndexError) as exc:
        raise VoiceUnavailable(f"no audio in the response: {json.dumps(js)[:200]}") from exc
    raw = base64.b64decode(part["data"])
    model = js.get("modelVersion") or MODEL_PRIMARY
    paid_outputs.paid(model)        # paid audio is in hand: it is kept before the next paid call
    return keep_take(line, raw, part.get("mimeType", ""), model, retake)


def keep_take(line: str, raw: bytes, mime: str, model: str, retake: bool = False) -> tuple[np.ndarray, int]:
    """Owner, December 8th, 2026: "Don't you ever burn money and receive no output." The paid take
    is written to out/paid/voice/ and kept on the paid-assets branch before anything else is spent,
    as a WAV, or as the raw bytes when they can't be read as one."""
    TAKES.mkdir(parents=True, exist_ok=True)
    name = take_name(line, retake)
    (TAKES / f"{name}.txt").write_text(line, encoding="utf-8")   # so `velocity.py takes` can list kept wordings
    try:
        x, rate = parse_pcm(raw, mime)
        path = TAKES / f"{name}.wav"
        path.write_bytes(wav_bytes(x, rate))
    except VoiceUnavailable:
        path = TAKES / f"{name}.bin"
        path.write_bytes(raw)
        _keep(path, model)
        raise
    _keep(path, model)
    return x, rate


def kept_take(line: str) -> tuple[np.ndarray, int] | None:
    """The take already paid for and kept for this exact line, if this machine has it (December 9th,
    2026: a Reel remade after the sound and motion check refused it reads the same words, and paying
    again for words already in hand is money burned)."""
    # A retake, when one was paid for, replaces the first take of the same words (December 11th, 2026).
    path = next((TAKES / f"{take_name(line, r)}.wav" for r in (True, False)
                 if (TAKES / f"{take_name(line, r)}.wav").is_file()), None)
    if path is None:
        return None
    import wave
    try:
        with wave.open(str(path), "rb") as w:
            rate, ch = w.getframerate(), w.getnchannels()
            x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0
    except (OSError, EOFError, wave.Error):
        return None
    x = x.reshape(-1, ch).mean(axis=1) if ch > 1 else x
    return (x, rate) if len(x) > rate * 0.3 else None


def _keep(path: Path, model: str) -> None:
    try:
        paid_outputs.keep(path, "voice", model)
    except paid_outputs.NotSaved as exc:
        raise VoiceUnavailable(f"spending stopped: {exc}") from exc


def wav_bytes(x: np.ndarray, rate: int) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    return buf.getvalue()


def gemini_transcribe(x: np.ndarray, rate: int, key: str) -> str:
    payload = {"contents": [{"parts": [
        {"text": "Transcribe this audio VERBATIM. Every word actually spoken, including any word "
                 "that seems out of place. Do not correct, tidy or summarise. Output the transcript alone."},
        {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(wav_bytes(x, rate)).decode()}}]}]}
    js = call([MODEL_TRANSCRIBE], payload, key, attempts=3)
    try:
        return js["candidates"][0]["content"]["parts"][0]["text"].strip()
    except (KeyError, IndexError):
        return ""


# ---------------------------------------------------------------- measuring

def resample(x: np.ndarray, rate: int, to: int = RATE) -> np.ndarray:
    if rate == to or len(x) == 0:
        return x
    n = int(round(len(x) * to / rate))
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)


def trim(x: np.ndarray, rate: int, floor_db: float = -45.0, pad: float = 0.06) -> np.ndarray:
    """Cut the dead air a model leaves at each end, keeping a breath of room."""
    win = max(1, int(rate * 0.01))
    n = len(x) // win
    if n == 0:
        return x
    rms = np.sqrt(np.mean(x[:n * win].reshape(n, win) ** 2, axis=1) + 1e-12)
    loud = np.where(20 * np.log10(rms) > floor_db)[0]
    if len(loud) == 0:
        return x[:0]
    a = max(0, loud[0] * win - int(pad * rate))
    b = min(len(x), (loud[-1] + 1) * win + int(pad * rate))
    return x[a:b]


_ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
         "sixteen seventeen eighteen nineteen").split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def number_words(n: int) -> list[str]:
    """A whole number as it is spoken, for comparing a read with its script (December 11th, 2026: a
    word-perfect read scored 78 percent because the transcript wrote 18 where the script said eighteen,
    and two retakes were paid for nothing)."""
    if n < 20:
        return [_ONES[n]]
    if n < 100:
        return [_TENS[n // 10]] + ([_ONES[n % 10]] if n % 10 else [])
    for size, name in ((10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand"), (100, "hundred")):
        if n >= size:
            return number_words(n // size) + [name] + (number_words(n % size) if n % size else [])
    return [str(n)]


def words(text: str) -> list[str]:
    out = []
    for tok in re.findall(r"[a-z0-9]+", text.lower().replace(",", "")):
        out += number_words(int(tok)) if tok.isdigit() and len(tok) < 13 else [tok]
    return out


def accuracy(script: str, heard: str) -> float:
    """1 minus the word error rate, by edit distance over words."""
    a, b = words(script), words(heard)
    if not a:
        return 1.0
    prev = list(range(len(b) + 1))
    for i, wa in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, wb in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (wa != wb))
        prev = cur
    return max(0.0, 1 - prev[-1] / len(a))


# ---------------------------------------------------------------- the read

def kept_lines() -> dict[str, str]:
    """Every wording this machine holds a paid take for: {line: take file}."""
    out = {}
    for txt in sorted(TAKES.glob("*.txt")) if TAKES.is_dir() else []:
        if txt.with_suffix(".wav").is_file():
            out[txt.read_text(encoding="utf-8")] = txt.with_suffix(".wav").name
    return out


def retake_lines(lines: list[str], bad: list[int], transcribe) -> list[int]:
    """Measure each flagged line alone and pay one retake for each that reads under the floor. Returns the
    indexes retaken. Bounded: one retake per line, ever (a second retake reads the kept one)."""
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not key:
        return []
    done = []
    for i in bad:
        line = lines[i]
        if not line or (TAKES / f"{take_name(line, True)}.wav").is_file():
            continue
        got = kept_take(line)
        if got is None:
            continue
        x = trim(resample(*got), RATE)
        try:
            heard = transcribe(x, RATE)
        except VoiceUnavailable:
            break
        if accuracy(line, heard) >= ACCURACY_FLOOR:
            continue
        try:
            gemini_synth(line, key, retake=True)
            done.append(i)
        except VoiceUnavailable:
            break
    return done


def voice_lines(lines: list[str], synth=None, transcribe=None) -> dict:
    """Synthesize every line. Returns takes at 48 kHz mono with their measured lengths.

    `synth` and `transcribe` default to Gemini and need GEMINI_API_KEY; the self-test passes stubs."""
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    synth_is_real = synth is None and transcribe is None    # stubs in a self-test never touch the cache
    if synth is None:
        def synth(line):
            got = kept_take(line)       # a line already paid for is read from its kept take
            if got is not None:
                return got
            if not key:
                raise VoiceUnavailable("GEMINI_API_KEY is not set in this environment")
            return gemini_synth(line, key)
        if key:
            transcribe = transcribe or (lambda x, r: gemini_transcribe(x, r, key))
    takes = []
    for line in lines:
        if not line:
            takes.append(np.zeros(0))
            continue
        x, rate = synth(line)
        x = trim(resample(x, rate), RATE)
        if len(x) < RATE * 0.3:
            raise VoiceUnavailable(f"the read of {line[:40]!r} came back empty")
        takes.append(x)
    result = {"voice": VOICE, "takes": takes, "seconds": [round(len(t) / RATE, 3) for t in takes],
              "lines": lines}
    if transcribe:
        gap = np.zeros(int(RATE * 0.4))
        joined = np.concatenate([np.concatenate([t, gap]) for t in takes if len(t)])
        # The soundcheck of an unchanged read is read from its kept transcript (December 11th, 2026: the
        # first velocity run paid for a fresh transcription on every rebuild of the same takes).
        tkey = hashlib.sha256(np.round(joined * 32767).astype("<i2").tobytes()).hexdigest()[:32]
        tfile = TAKES / "transcripts" / f"{tkey}.txt"
        try:
            if tfile.is_file():
                heard = tfile.read_text(encoding="utf-8")
            else:
                heard = transcribe(joined, RATE)
                if heard and synth_is_real:
                    tfile.parent.mkdir(parents=True, exist_ok=True)
                    tfile.write_text(heard, encoding="utf-8")
            result["transcript"] = heard    # the take transcript video_gate.py checks the script against
            result["accuracy"] = round(accuracy(" ".join(l for l in lines if l), heard), 3)
        except VoiceUnavailable as e:
            result["accuracy"] = None
            result["soundcheck"] = f"not measured ({e})"
    return result


def stub_synth(line: str) -> tuple[np.ndarray, int]:
    """A speech-shaped stand-in for tests: syllable bursts at the planning pace."""
    rate = 24000
    secs = max(0.6, len(line.split()) / WORDS_PER_SECOND)
    t = np.arange(int(rate * secs)) / rate
    env = 0.5 + 0.5 * np.sin(2 * np.pi * 4.0 * t) ** 2
    rng = np.random.default_rng(len(line))
    x = 0.25 * env * (np.sin(2 * np.pi * 140 * t) + 0.3 * rng.standard_normal(len(t)))
    pad = np.zeros(int(rate * 0.3))
    return np.concatenate([pad, x, pad]), rate


def self_test() -> int:
    good = True

    def check(name, cond):
        nonlocal good
        good &= bool(cond)
        print(f"  {'ok' if cond else 'FAIL'}   {name}")

    rows = [{"headline": "At sunrise, Firefly's first lander picked its own ground",
             "body": "Firefly says its mission will land in long shadows. Launch is targeted for 2029."},
            {"headline": "Craters, slopes and rocks: tracked on the way down",
             "body": "This is a pattern you will see again. Its vision system picked a safe spot."}]
    lines = plan_lines(rows, 60)
    check("headlines are always read", lines[0].startswith("At sunrise") and lines[1].startswith("Craters"))
    check("the body's first clean sentence joins when time allows", "long shadows" in lines[0])
    check("a sentence with a banned word is left unread", "pattern" not in " ".join(lines).lower())
    check("no colon, semicolon or dash reaches the voice",
          not re.search(r"[:;—–]", " ".join(lines)))
    tight = plan_lines(rows, 1)
    check("a tight budget reads headlines only", "long shadows" not in tight[0])
    check("Texas names are spelled the way they sound", "BURN-ee" in spoken_form("A plant in Boerne."))
    asked = re.search(r"(\d+) words a minute", PREAMBLE)
    # The model reads about 9% under the pace it is asked for (measured December 11th, 2026), so it is
    # asked for up to 205 and planned at what it delivers, inside playbook A11's 160 to 185.
    check("the voice is asked for a pace that lands inside playbook A11, and planned inside 160 to 185",
          asked is not None and 175 <= int(asked.group(1)) <= 205 and 160 <= WORDS_PER_SECOND * 60 <= 185
          and "two and a half words" not in PREAMBLE)
    check("the spoken text sits inside the fence, direction outside it",
          prompt_for("Hello.").split(FENCE_OPEN)[1].strip().startswith("Hello."))
    rep = "One from Austin-Round Rock state Rep. John Bucy said the U.S. Department wants it. It passed."
    check("a title or abbreviation never ends a sentence (no. 102, slide 8)",
          sentences(rep) == ["One from Austin-Round Rock state Rep. John Bucy said the U.S. Department wants it.",
                             "It passed."])
    check("Sen., Gov., Dr. and Inc. hold too, and a real stop still splits",
          len(sentences("Sen. Cruz met Gov. Abbott. Dr. Lee of Acme Inc. Spoke later.")) == 2)
    check("word accuracy is exact for an exact read", accuracy("The car reported it.", "the car reported it") == 1.0)
    check("a figure read as words matches the script's numerals and the transcript's",
          accuracy("ERCOT cut eighteen projects, two hundred thirty four passed.", "ERCOT cut 18 projects, 234 passed.") == 1.0)
    check("a dropped word lowers accuracy", accuracy("The car reported it today.", "the car reported") < 0.7)
    old = os.environ.pop("GEMINI_API_KEY", None)
    try:
        voice_lines(["Hello."])
        check("no key is a named refusal, never a silent pass", False)
    except VoiceUnavailable as e:
        check("no key is a named refusal, never a silent pass", "GEMINI_API_KEY" in str(e))
    finally:
        if old is not None:
            os.environ["GEMINI_API_KEY"] = old
    v = voice_lines(lines, synth=stub_synth, transcribe=lambda x, r: " ".join(lines))
    check("each take is trimmed and measured at 48 kHz",
          all(s > 0.5 for s in v["seconds"]) and v["accuracy"] == 1.0)
    global TAKES
    import tempfile
    saved = {k: os.environ.get(k) for k in ("PAID_OUTPUTS_OFFLINE", "PAID_LEDGER")}
    old_takes = TAKES
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["PAID_OUTPUTS_OFFLINE"] = "1"
        os.environ["PAID_LEDGER"] = str(Path(tmp) / "ledger.jsonl")
        TAKES = Path(tmp) / "voice"
        try:
            x, rate = stub_synth("Hello.")
            raw = (np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()
            paid_outputs.paid(MODEL_PRIMARY)
            try:
                _post(MODEL_PRIMARY, {}, "no-key")
                check("no paid call while a paid take is unkept", False)
            except VoiceUnavailable as e:
                check("no paid call while a paid take is unkept", "spending stopped" in str(e))
            y, r = keep_take("Hello.", raw, f"audio/L16;codec=pcm;rate={rate}", MODEL_PRIMARY)
            kept = paid_outputs.read_ledger()
            check("a paid take is written and kept before anything else is spent",
                  r == rate and len(y) == len(x) and paid_outputs.unkept() == 0 and len(kept) == 1
                  and len(list(TAKES.glob("*.wav"))) == 1)
            try:
                _post(paid_outputs.VIDEO_PROBE, {}, "no-key")
                check("a video model is refused before any request", False)
            except paid_outputs.Refused:
                check("a video model is refused before any request", True)
        finally:
            TAKES = old_takes
            for k, v in saved.items():
                os.environ.pop(k, None)
                if v is not None:
                    os.environ[k] = v
    print("reel_voice self-test: " + ("clean" if good else "FAILED"))
    return 0 if good else 1


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    print(__doc__)
