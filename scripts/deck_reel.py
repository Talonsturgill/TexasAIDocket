#!/usr/bin/env python3
"""Turn the released deck into a vertical Reel that a reader can actually read.

Owner, November 30th, 2026: the daily deck also ships as a short vertical video with motion and
sound. It goes to Instagram, Facebook and YouTube Shorts; LinkedIn and TikTok keep the carousel.
Thirty days of analytics read that day showed image decks reaching 0 to 10 people each on
Instagram and Facebook while Reels from the same accounts reached about 1,200.

Owner, December 2nd, 2026, on the TSMC Brazos County Reel: no background music, and the text went
by so fast nobody could read it. The first version held each slide 3.2 seconds, set the slide at
full width so its body copy was about 27 px tall on a 1080 px frame, and laid a quiet synthesized
hum under it. This version fixes all three.

What it makes (the TYPESET Reel, used whenever clean plates exist):
- 1080x1920 at 30 fps. Each slide's art, rendered again with its words hidden
  (scripts/carousel/reel_plates.py), fills the lower frame with a slow push.
- The slide's own kicker and headline, word for word from copy.json, are set large in the upper
  frame, inside the area Instagram and Facebook leave clear of their buttons and caption. The
  headline is 60 to 96 px, with figures in the deck's accent colour.
- Every slide holds long enough to read its headline at a relaxed pace (about 3 words a second
  plus time to look at the art), never under 4.2 s. The cover holds longer and is fully set on the
  first frame, so the first frame works as the thumbnail.
- The body copy stays in the carousel and the caption. Nine slides of body copy at a pace a
  person can follow run past the 90 s Facebook allows a Reel.
- A licensed music track (assets/reel/music.json, Kevin MacLeod, CC BY 4.0), levelled to about
  -15 LUFS under a limiter, fades out at the end, and is credited on the end card, as its licence
  asks. Which track is scripts/music_rotation.py's answer for the date and lane (owner, December
  5th, 2026: "no two posts ever should use like the same track back to back"). The deck Reel and
  the weekly roundup Reel each have their own lane, and the daily film in TexasAIDispatch asks the
  same file, so no Texas post with music repeats the one before it. A track shorter than the Reel
  loops rather than being skipped, because skipping is what used to shift the rotation.
- An end card carries the brand, the site and the music credit.

Owner, December 3rd, 2026: the Pinterest pin of the Lubbock deck Reel was muted for copyright.
Pinterest's audio matcher ties widely used library tracks to third-party claims and does not read
end cards. The owner wants the fix limited to Pinterest, and every other platform keeps the
MacLeod track with its credit, and Pinterest gets no music at all. So with --pinterest-out the
same frames are also written to a second file with no audio track and an end card with no music
credit. A sidecar `<file>.music.json` records the file's SHA-256 and that it carries no music, and
the Upload-Post helper refuses a Pinterest video without one.

Owner, December 6th, 2026: "idk why ur not using gemini tts and giving voice to the videos". Every
Reel this file makes is now narrated with Gemini TTS (scripts/reel_voice.py), in the daily film's
voice. Each slide's headline is read, plus its body's first sentence while the Reel stays near
VOICE_TARGET_SECONDS, word for word from copy.json. A slide holds until its line is done, the music
dips under the voice and comes back up between lines and on the end card, and the Pinterest copy
keeps the voice with no music (speech is not what Pinterest muted). If no voice can be made (no
GEMINI_API_KEY, the API down, a soundcheck that heard the wrong words twice), the Reel ships with
music only and the JSON line's `voice.reason` says why, so the run reports it.

Owner, December 6th, 2026, on the first Lyria beat: "it's approved. I don't want to use it for
every single post". On a Lyria turn (scripts/music_rotation.py `lyria_turn`, about one deck Reel in
three, never two in a row) the Reel plays a fresh beat made for it alone by scripts/facebook_music.py,
and its end card credits nothing. Every other Reel plays its rotation track with the CC BY credit,
and a beat that cannot be made falls back to that track. Every build also writes
`<out stem>_facebook.mp4` (or --facebook-out), which is the Reel itself with a sidecar saying what
it plays, so Facebook gets the same music as every other platform. Pinterest stays silent.

Without plates (the plate render failed), it falls back to the released slides whole, centred
over a blurred copy of themselves, with the same reading-pace holds and the same music.
It never edits the released artwork's content, never adds a claim, and never exceeds 88 seconds.

Usage:
  python3 scripts/deck_reel.py --out reel.mp4 --copy runs/carousel/<date>/copy.json \\
      --plates-dir <dir> --date YYYY-MM-DD slide-01.png slide-02.png ...
  python3 scripts/deck_reel.py --selftest
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date as Date
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import facebook_music  # noqa: E402
import music_rotation  # noqa: E402
import reel_voice  # noqa: E402

FONTS = REPO / "assets" / "fonts"
MUSIC = REPO / "assets" / "reel" / "music.json"

W, H, FPS = 1080, 1920, 30
MAX_SECONDS = 88.0          # Facebook's Reels API takes 3 to 90 s; Instagram and Shorts take more
FADE = 0.5                  # cross-fade between slides
END_CARD = 3.2
MIN_HOLD, MAX_HOLD = 4.2, 8.0
WORDS_PER_SECOND = 3.0      # relaxed reading pace for display type
LOOK_SECONDS = 1.8          # plus time to take in the art
COVER_EXTRA = 0.8
LUFS = -15.0
VOICE_TARGET_SECONDS = 70.0   # a narrated Reel aims here; MAX_SECONDS is the hard platform cap
VOICE_LEAD = 0.3            # the line starts this long after its slide begins to fade up
VOICE_ROOM = 0.9            # a slide holds at least its line plus this (the gap and the fade)
DUCK_UNDER_VOICE_DB = -14.0  # music under speech, relative to the voice
MUSIC_BETWEEN_DB = -4.0      # music between lines and on the end card, relative to the voice

# Layout, in frame pixels. Instagram and Facebook draw their own chrome over the top ~200 px, the
# bottom ~450 px and down the right edge, so every word sits between y 230 and 700 and x 70 and
# 1010. The art fills the rest, where being covered costs nothing.
MARGIN_X = 70
TEXT_RIGHT = 1010
KICK_Y = 236
HEAD_Y = 300
HEAD_W = 930
HEAD_MAX_H = 380
ART_TOP = 700
ART_FADE = 240


def font(name: str, size: int, axes: dict | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / name), size)
    if axes:
        info = f.get_variation_axes()
        names = [a["name"].decode() if isinstance(a["name"], bytes) else a["name"] for a in info]
        f.set_variation_by_axes([axes.get(n, a["default"]) for n, a in zip(names, info)])
    return f


def head_font(size: int) -> ImageFont.FreeTypeFont:
    return font("Fraunces-Var.ttf", size, {"Optical Size": min(144, size), "Weight": 680,
                                           "Softness": 0, "Wonky": 0})


def mono_font(size: int) -> ImageFont.FreeTypeFont:
    return font("JetBrainsMono-Medium.ttf", size)


# ---------------------------------------------------------------- timing

NUMBERISH = re.compile(r"\d")


def effective_words(text: str) -> float:
    """Words, with a long figure counted as more than one. $354,128,128 takes longer than 'tax'."""
    n = 0.0
    for tok in text.split():
        digits = sum(c.isdigit() for c in tok)
        n += 1 + (max(0, digits - 4) / 3.0 if digits else 0)
    return n


def hold_for(headline: str, cover: bool) -> float:
    extra = COVER_EXTRA if cover else 0.0
    t = LOOK_SECONDS + effective_words(headline) / WORDS_PER_SECOND + extra
    return max(MIN_HOLD, min(MAX_HOLD + extra, t))


def total_seconds(holds: list[float]) -> float:
    return sum(holds) - FADE * (len(holds) - 1) + END_CARD - FADE


def plan(headlines: list[str]) -> list[float]:
    holds = [hold_for(h, i == 0) for i, h in enumerate(headlines)]
    if total_seconds(holds) > MAX_SECONDS:
        room = MAX_SECONDS - END_CARD + FADE * len(holds)
        holds = [h * room / sum(holds) for h in holds]  # proportional, so the cap always holds
    return holds


# ---------------------------------------------------------------- music

def probe_seconds(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                          "csv=p=0", str(path)], capture_output=True, text=True).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return 0.0


def pick_track(day: Date, lane: str = "deck", registry: Path = MUSIC) -> dict:
    """The lane's licensed track for the date, from the one Texas rotation (music_rotation.py)."""
    tracks = {t["id"]: t for t in json.loads(registry.read_text())["tracks"]}
    tid = music_rotation.slot(lane, day)
    if tid not in tracks or not (REPO / tracks[tid]["file"]).is_file():
        raise SystemExit(f"deck_reel: the rotation names {tid!r}, which assets/reel/music.json does not carry")
    return tracks[tid]


def integrated_lufs(path: Path) -> float:
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    return float(m[-1]) if m else -70.0


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_music_sidecar(video: Path, voice: bool = False) -> Path:
    """Record that this file carries no music, so the Pinterest upload can check it."""
    side = video.with_name(video.name + ".music.json")
    side.write_text(json.dumps({"video_sha256": sha256_file(video), "source": "none", "voice": voice},
                               indent=1))
    return side


def credit_lines(track: dict | None) -> list[str]:
    # No colons or semicolons in outgoing copy (owner's house rule). CC BY 4.0 asks for the title,
    # the author, the source and the licence with its link.
    if not track or not track.get("artist"):
        return []
    return [f"Music \u201c{track['title']}\u201d by {track['artist']}, incompetech.com",
            "Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0"]


def render_audio(src: Path, seconds: float, out: Path, tmp: Path) -> None:
    raw = tmp / "music_raw.wav"
    # -stream_loop: a track shorter than the Reel repeats under the fade instead of being skipped.
    run(["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-i", str(src), "-t", f"{seconds:.3f}",
         "-af", f"afade=t=in:d=0.25,afade=t=out:st={max(0.0, seconds - 2.4):.3f}:d=2.4",
         "-ar", "48000", "-ac", "2", str(raw)])
    gain = LUFS - integrated_lufs(raw)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af",
         f"volume={gain:.2f}dB,alimiter=limit=0.84:level=false", "-c:a", "aac", "-b:a", "192k",
         str(out)])


def read_wav(path: Path) -> tuple[np.ndarray, int]:
    import wave
    with wave.open(str(path), "rb") as w:
        rate, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0
    return x.reshape(-1, ch), rate


def write_wav(path: Path, x: np.ndarray, rate: int) -> None:
    import wave
    x = x if x.ndim == 2 else x[:, None]
    with wave.open(str(path), "wb") as w:
        w.setnchannels(x.shape[1])
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def lufs_of(x: np.ndarray, rate: int, tmp: Path) -> float:
    probe_wav = tmp / "lufs_probe.wav"
    write_wav(probe_wav, x, rate)
    return integrated_lufs(probe_wav)


def voice_activity(v: np.ndarray, rate: int) -> np.ndarray:
    """A smooth 0 to 1 curve that is 1 while the narrator speaks, for ducking the music."""
    win = int(rate * 0.02)
    n = len(v) // win + 1
    pad = np.zeros(n * win)
    pad[:len(v)] = v
    rms = np.sqrt(np.mean(pad.reshape(n, win) ** 2, axis=1) + 1e-12)
    on = (20 * np.log10(rms) > -42).astype(float)
    hold = int(0.3 / 0.02)                       # bridge the short breaths inside a line
    on = np.convolve(on, np.ones(2 * hold + 1), mode="same") > 0
    curve = np.zeros(n)
    level = 0.0
    for i, target in enumerate(on.astype(float)):
        k = 0.35 if target > level else 0.06     # quick dip, slow return
        level += (target - level) * k
        curve[i] = level
    return np.repeat(curve, win)[:len(v)]


def mix_voice(music_raw: Path, voice: np.ndarray, out: Path, tmp: Path,
              pinterest_out: Path | None = None) -> dict:
    """Voice on top, music ducked under it, mastered to LUFS behind a limiter."""
    music, rate = read_wav(music_raw)
    if rate != reel_voice.RATE:
        raise SystemExit("deck_reel: the music bed was not rendered at 48 kHz")
    n = min(len(music), len(voice))
    music, voice = music[:n], voice[:n]
    v_lufs = lufs_of(voice, rate, tmp)
    m_lufs = lufs_of(music, rate, tmp)
    duck = voice_activity(voice, rate)
    rel_db = MUSIC_BETWEEN_DB + (DUCK_UNDER_VOICE_DB - MUSIC_BETWEEN_DB) * duck
    gain = 10 ** ((v_lufs - m_lufs + rel_db) / 20)
    mixed = music * gain[:, None] + voice[:, None]
    master = LUFS - lufs_of(mixed, rate, tmp)
    wav = tmp / "mix.wav"
    write_wav(wav, mixed * 10 ** (master / 20) * 0.9, rate)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af", "alimiter=limit=0.84:level=false",
         "-c:a", "aac", "-b:a", "192k", str(out)])
    if pinterest_out:
        vo = np.repeat(voice[:, None], 2, axis=1)
        g = LUFS - lufs_of(vo, rate, tmp)
        wav_p = tmp / "voice_only.wav"
        write_wav(wav_p, vo * 10 ** (g / 20) * 0.9, rate)
        run(["ffmpeg", "-y", "-v", "error", "-i", str(wav_p), "-af", "alimiter=limit=0.84:level=false",
             "-c:a", "aac", "-b:a", "192k", str(pinterest_out)])
    return {"music_under_voice_db": DUCK_UNDER_VOICE_DB, "music_between_lines_db": MUSIC_BETWEEN_DB}


def narrate(rows: list[dict], read_holds: list[float], synth=None, transcribe=None) -> tuple[dict | None, list[float], str]:
    """Voice every slide and stretch the holds to fit each line. Returns (voice, holds, reason)."""
    n = len(rows)
    budget = VOICE_TARGET_SECONDS - END_CARD + FADE * n - VOICE_ROOM * n
    lines = reel_voice.plan_lines(rows, max(0.0, budget))
    heads = reel_voice.plan_lines(rows, 0.0)
    reason = ""
    for attempt in range(2):
        try:
            v = reel_voice.voice_lines(lines, synth, transcribe)
        except reel_voice.VoiceUnavailable as e:
            return None, read_holds, str(e)
        acc = v.get("accuracy")
        if acc is not None and acc < reel_voice.ACCURACY_FLOOR:
            reason = f"the soundcheck heard {acc:.0%} of the words, under {reel_voice.ACCURACY_FLOOR:.0%}"
            continue
        # Never speed a read up. A Reel that would run past the cap reads headlines on its
        # longest slides instead, one slide at a time, measured again each time.
        for _ in range(n + 1):
            holds = [max(h, s + VOICE_ROOM) if s else h for h, s in zip(read_holds, v["seconds"])]
            if total_seconds(holds) <= MAX_SECONDS:
                return v, holds, ""
            longer = [i for i in range(n) if v["lines"][i] != heads[i]]
            if not longer:
                return None, read_holds, "even the headlines alone read longer than the Reel can run"
            i = max(longer, key=lambda k: v["seconds"][k])
            lines = list(v["lines"])
            lines[i] = heads[i]
            try:
                one = reel_voice.voice_lines([lines[i]], synth, None)
            except reel_voice.VoiceUnavailable as e:
                return None, read_holds, str(e)
            v["takes"][i], v["seconds"][i], v["lines"] = one["takes"][0], one["seconds"][0], lines
        return None, read_holds, "the narrated Reel would not fit under the cap"
    return None, read_holds, reason


def voice_track(v: dict, starts: list[float], seconds: float) -> np.ndarray:
    rate = reel_voice.RATE
    track = np.zeros(int(round(seconds * rate)) + rate)
    for take, st in zip(v["takes"], starts):
        if len(take):
            a = int(round((st + VOICE_LEAD) * rate))
            track[a:a + len(take)] += take[:max(0, len(track) - a)]
    return track[:int(round(seconds * rate))]


# ---------------------------------------------------------------- pictures

def cover_fit(im: Image.Image, w: int, h: int) -> Image.Image:
    s = max(w / im.width, h / im.height)
    r = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    x, y = (r.width - w) // 2, (r.height - h) // 2
    return r.crop((x, y, x + w, y + h))


def backdrop(art: Image.Image) -> np.ndarray:
    """The slide's own colours, blurred and darkened, darkest where the words sit."""
    bg = cover_fit(art.convert("RGB"), W // 4, H // 4).filter(ImageFilter.GaussianBlur(14))
    bg = np.asarray(bg.resize((W, H), Image.BICUBIC)).astype(np.float32)
    ys = np.arange(H, dtype=np.float32)[:, None, None]
    shade = 0.30 + 0.25 * np.clip((ys - ART_TOP + 120) / 600, 0, 1)
    return bg * shade


def ease(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def wrap(text: str, f: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if f.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_headline(text: str) -> tuple[ImageFont.FreeTypeFont, list[str], int]:
    for size in range(96, 58, -2):
        f = head_font(size)
        lines = wrap(text, f, HEAD_W)
        lh = int(size * 1.1)
        if len(lines) <= 4 and lh * len(lines) <= HEAD_MAX_H and all(f.getlength(l) <= HEAD_W for l in lines):
            return f, lines, lh
    f = head_font(60)
    return f, wrap(text, f, HEAD_W), 66


def readable_accent(hex_colour: str | None) -> tuple[int, int, int]:
    try:
        c = tuple(int(hex_colour.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    except Exception:
        c = (242, 181, 68)
    lum = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    if lum < 150:   # it has to read on the dark ground
        c = tuple(min(255, int(v * 150 / max(lum, 1))) for v in c)
    return c


def text_layers(kicker: str, counter: str, headline: str, accent) -> list[tuple[Image.Image, int, int, float]]:
    """(rgba, x, y, appear_delay) for the kicker row and each headline line."""
    ink, soft = (246, 248, 252, 255), (214, 226, 250, 235)
    out = []
    mf = mono_font(28)
    row = Image.new("RGBA", (W, 44), (0, 0, 0, 0))
    d = ImageDraw.Draw(row)
    x = MARGIN_X
    for ch in kicker.upper():       # tracked mono, like the slide's own kicker
        d.text((x, 4), ch, font=mf, fill=soft)
        x += mf.getlength(ch) + 2.2
    d.text((TEXT_RIGHT - mf.getlength(counter), 4), counter, font=mf, fill=soft)
    out.append((row, 0, KICK_Y, 0.0))
    f, lines, lh = fit_headline(headline)
    for i, line in enumerate(lines):
        im = Image.new("RGBA", (W, lh + 30), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        x = MARGIN_X
        for word in line.split(" "):
            col = accent + (255,) if NUMBERISH.search(word) else ink
            dd.text((x + 2, 5), word, font=f, fill=(0, 0, 0, 120))   # keeps type crisp over art
            dd.text((x, 2), word, font=f, fill=col)
            x += f.getlength(word + " ")
        out.append((im, 0, HEAD_Y + i * lh, 0.12 + 0.11 * i))
    return out


def end_card(art: Image.Image, track: dict | None) -> np.ndarray:
    base = Image.fromarray(np.clip(backdrop(art) * 0.8, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(base)
    f1 = head_font(96)
    for i, word in enumerate(["Texas AI", "Docket"]):
        d.text(((W - f1.getlength(word)) / 2, 540 + i * 108), word, font=f1, fill=(246, 248, 252))
    f2 = mono_font(34)
    site = "texasaidocket.com"
    d.text(((W - f2.getlength(site)) / 2, 810), site, font=f2, fill=(214, 226, 250))
    f3 = font("Manrope-Var.ttf", 27, {"Weight": 500})
    for i, line in enumerate(credit_lines(track)):
        d.text(((W - f3.getlength(line)) / 2, 1110 + i * 40), line, font=f3, fill=(196, 206, 230))
    return np.asarray(base).astype(np.float32)


class Scene:
    """One slide: its backdrop, its art, its words, and how they move."""

    def __init__(self, art: Image.Image, plate: bool, words, hold: float):
        self.plate, self.hold, self.words = plate, hold, words
        self.bg = Image.fromarray(np.clip(backdrop(art), 0, 255).astype(np.uint8))
        art = art.convert("RGB")
        k = 1.08 if plate else 1.0
        self.base = art.resize((int(W * k), int(W * k * art.height / art.width)), Image.LANCZOS)
        if plate:   # the top of the art melts into the dark band the words sit on
            ramp = np.clip(np.arange(self.base.height) / ART_FADE, 0, 1) ** 1.4
            self.ramp = Image.fromarray((ramp[:, None] * 255 * np.ones((1, self.base.width))).astype(np.uint8))

    def frame(self, t: float, first: bool) -> np.ndarray:
        img = self.bg.copy()
        p = ease(t / (self.hold + FADE))
        if self.plate:
            aw = int(W * (1.0 + 0.07 * p))
            ah = int(aw * self.base.height / self.base.width)
            img.paste(self.base.resize((aw, ah), Image.BILINEAR), ((W - aw) // 2, ART_TOP - int(26 * p)),
                      self.ramp.resize((aw, ah), Image.BILINEAR))
        else:
            aw = int(W * (0.96 + 0.04 * p))
            ah = int(aw * self.base.height / self.base.width)
            img.paste(self.base.resize((aw, ah), Image.BILINEAR), ((W - aw) // 2, (H - ah) // 2 - 40))
        if self.words:
            leave = self.hold - FADE - 0.05
            out_a = 1.0 - ease((t - leave) / 0.3) if t > leave else 1.0
            for layer, x, y, delay in self.words:
                grow = 1.0 if first else ease((t - delay) / 0.42)
                a = grow * out_a
                if a <= 0.01:
                    continue
                lay = layer
                if a < 0.999:
                    lay = layer.copy()
                    lay.putalpha(Image.fromarray((np.asarray(layer.getchannel("A")) * a).astype(np.uint8)))
                img.paste(lay, (x, y + int(22 * (1 - grow))), lay)
        return np.asarray(img).astype(np.float32)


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


def load_copy(path: Path | None, n: int) -> tuple[list[dict], str | None]:
    if not path:
        return [{"kicker": "", "headline": ""} for _ in range(n)], None
    slides = json.loads(path.read_text())["slides"]
    rows = sorted(slides.values() if isinstance(slides, dict) else slides, key=lambda s: s["n"])
    acc = path.parent / "accent.json"
    accent = json.loads(acc.read_text()).get("hex") if acc.is_file() else None
    return rows, accent


def build(slides: list[Path], out: Path, copy: Path | None = None, plates_dir: Path | None = None,
          day: Date | None = None, music: Path | None = None,
          pinterest_out: Path | None = None, lane: str = "deck", facebook_out: Path | None = None,
          voice: bool = True, voice_synth=None, voice_transcribe=None,
          lyria: bool | None = None, lyria_platform: str = "facebook", beat_generator=None) -> dict:
    if not slides:
        raise SystemExit("deck_reel: no slides given")
    for s in slides:
        if not s.is_file():
            raise SystemExit(f"deck_reel: {s} is missing")
    rows, accent_hex = load_copy(copy, len(slides))
    if len(rows) != len(slides):
        raise SystemExit(f"deck_reel: copy has {len(rows)} slides, {len(slides)} images given")
    plates = []
    if plates_dir and copy:
        for s in slides:
            p = plates_dir / f"{s.stem}-plate.png"
            plates.append(p if p.is_file() else None)
    typeset = bool(plates) and all(plates)
    accent = readable_accent(accent_hex)
    holds = plan([r["headline"] for r in rows]) if copy else [5.0] * len(slides)
    spoken, voice_reason = None, "turned off for this render"
    if voice and copy:
        spoken, holds, voice_reason = narrate(rows, holds, voice_synth, voice_transcribe)
    elif voice:
        voice_reason = "no copy.json, so there are no checked words to read"
    seconds = total_seconds(holds)
    n = len(slides)
    scenes = []
    for i, (s, r) in enumerate(zip(slides, rows)):
        art = Image.open(plates[i] if typeset else s)
        words = text_layers(r.get("kicker", ""), f"{i + 1:02d} / {n:02d}", r["headline"], accent) if typeset else None
        scenes.append(Scene(art, typeset, words, holds[i]))
    track = None if music else pick_track(day or Date.today(), lane)
    headlines = " ".join(r["headline"] for r in rows)
    if lyria is None:
        lyria = music is None and music_rotation.lyria_turn(lane, day or Date.today())
    beat_dir = tempfile.TemporaryDirectory(prefix="deck_reel_beat_")
    beat, lyria_reason = None, None
    if lyria and music is None:
        try:   # one fresh beat for this Reel alone, never played again
            beat = facebook_music.make_beat(headlines, f"{lane}:{day or Date.today()}:{out.name}", seconds,
                                            Path(beat_dir.name) / "beat.mp3", under_voice=bool(spoken),
                                            platform=lyria_platform, generator=beat_generator)
        except (RuntimeError, OSError, subprocess.CalledProcessError) as exc:
            lyria_reason = f"no beat could be made, so the rotation track plays ({str(exc)[:160]})"
    if beat:
        track = None   # a Lyria beat needs no credit
    card = end_card(Image.open(plates[-1] if typeset else slides[-1]), track)
    # The Pinterest copy carries no music, so its end card credits none.
    facebook_out = facebook_out or out.with_name(out.stem + "_facebook.mp4")
    card_p = end_card(Image.open(plates[-1] if typeset else slides[-1]), None)
    starts, t0 = [], 0.0
    for h in holds:
        starts.append(t0)
        t0 += h - FADE
    end_start = t0
    frames = int(round(seconds * FPS))
    with tempfile.TemporaryDirectory(prefix="deck_reel_") as tmpd:
        tmp = Path(tmpd)
        audio = tmp / "music.m4a"
        render_audio(Path(beat["file"]) if beat else REPO / track["file"] if track else music, seconds, audio, tmp)
        audio_p = None
        mix_facts = {}
        if spoken:
            audio = tmp / "mix.m4a"
            audio_p = tmp / "voice.m4a"   # Pinterest takes it alone, Facebook under its own bed
            mix_facts = mix_voice(tmp / "music_raw.wav", voice_track(spoken, starts, seconds), audio,
                                  tmp, audio_p)

        def encoder(dest: Path) -> subprocess.Popen:
            return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                                     "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(dest)],
                                    stdin=subprocess.PIPE)
        video = tmp / "video.mp4"
        video_p = tmp / "video_pinterest.mp4"
        enc = encoder(video)
        enc_p = encoder(video_p)
        for k in range(frames):
            t = k / FPS
            frame = None
            for i, sc in enumerate(scenes):
                lt = t - starts[i]
                if lt < 0 or lt > sc.hold:
                    continue
                f = sc.frame(lt, first=(i == 0))
                if frame is None:
                    frame = f
                else:   # the incoming slide fades up over the outgoing one
                    a = ease(lt / FADE)
                    frame = frame * (1 - a) + f * a
            lt = t - end_start
            frame_p = frame
            if lt >= 0:
                a = ease(lt / FADE)
                frame = card if frame is None else frame * (1 - a) + card * a
                if enc_p:
                    frame_p = card_p if frame_p is None else frame_p * (1 - a) + card_p * a
            enc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
            if enc_p:
                enc_p.stdin.write(np.clip(frame_p, 0, 255).astype(np.uint8).tobytes())
        for e in (enc, enc_p):
            if e:
                e.stdin.close()
                if e.wait() != 0:
                    raise SystemExit("deck_reel: the video encoder failed")
        run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(audio), "-map", "0:v",
             "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart",
             str(out)])
        # The music-free copy: the voice alone when the Reel is narrated, silence when it is not.
        # Pinterest takes it as is.
        no_music = pinterest_out or tmp / "no_music.mp4"
        if audio_p:
            run(["ffmpeg", "-y", "-v", "error", "-i", str(video_p), "-i", str(audio_p), "-map", "0:v",
                 "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart",
                 str(no_music)])
        else:
            run(["ffmpeg", "-y", "-v", "error", "-i", str(video_p), "-map", "0:v", "-c:v", "copy",
                 "-an", "-movflags", "+faststart", str(no_music)])
    meta = probe(out)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    dur = float(meta["format"]["duration"])
    facts = {"path": str(out), "seconds": round(dur, 2), "width": v["width"], "height": v["height"],
             "slides": n, "mode": "typeset" if typeset else "whole-slides",
             "holds": [round(h, 2) for h in holds],
             "audio": any(s["codec_type"] == "audio" for s in meta["streams"]),
             "music": ({"source": "lyria", "id": "lyria", "lane": lane, "style": beat["lane"],
                        "model": beat["model"], "prompt": beat["prompt"], "beat_sha256": beat["beat_sha256"],
                        "fallback_track": pick_track(day or Date.today(), lane)["id"], "credit": []}
                       if beat else
                       {"source": "library", "id": track["id"], "lane": lane, "credit": credit_lines(track),
                        **({"lyria_reason": lyria_reason} if lyria_reason else {})}
                       if track else str(music)),
             "voice": ({"used": True, "voice": spoken["voice"], "lines": spoken["lines"],
                        "seconds": spoken["seconds"], "accuracy": spoken.get("accuracy"),
                        **({"soundcheck": spoken["soundcheck"]} if spoken.get("soundcheck") else {}),
                        **mix_facts}
                       if spoken else {"used": False, "reason": voice_reason})}
    if (v["width"], v["height"]) != (W, H):
        raise SystemExit(f"deck_reel: rendered {v['width']}x{v['height']}, not {W}x{H}")
    if dur > MAX_SECONDS + 0.3:
        raise SystemExit(f"deck_reel: rendered {dur:.1f}s, over the {MAX_SECONDS:.0f}s cap")
    if not facts["audio"]:
        raise SystemExit("deck_reel: the music did not make it into the file")
    loud = integrated_lufs(out)
    facts["lufs"] = round(loud, 1)
    if loud < LUFS - 4:
        raise SystemExit(f"deck_reel: the music is too quiet to hear ({loud:.1f} LUFS)")
    if pinterest_out:
        pm = probe(pinterest_out)
        has_audio = any(s["codec_type"] == "audio" for s in pm["streams"])
        if has_audio != bool(spoken):
            raise SystemExit("deck_reel: the Pinterest copy should carry the voice and nothing else"
                             if spoken else "deck_reel: the Pinterest copy has an audio track")
        if abs(float(pm["format"]["duration"]) - dur) > 0.5:
            raise SystemExit("deck_reel: the Pinterest copy runs a different length")
        side = write_music_sidecar(pinterest_out, voice=bool(spoken))
        facts["pinterest"] = {"path": str(pinterest_out), "sha256": sha256_file(pinterest_out),
                              "sidecar": str(side), "music": {"source": "none"}, "voice": bool(spoken)}
    beat_dir.cleanup()
    # Facebook takes the Reel itself, music and end card included, with a sidecar naming the music.
    fb_music = ({"source": "lyria", "lane": beat["lane"], "model": beat["model"]} if beat else
                {"source": "library", "track": track["id"]} if track else
                {"source": "none", "reason": "a one-off music file was given"})
    fb = facebook_music.facebook_copy(out, facebook_out, fb_music)
    if abs(fb["music"]["seconds"] - dur) > 0.5:
        raise SystemExit("deck_reel: the Facebook copy runs a different length")
    facts["facebook"] = {k: fb[k] for k in ("path", "sha256", "sidecar")}
    facts["facebook"]["music"] = {k: fb["music"].get(k) for k in ("source", "track", "lane", "reason")}
    facts["facebook"]["voice"] = bool(spoken)
    return facts


def read_wav_from(video: Path, tmp: Path) -> tuple[np.ndarray, int]:
    wav = tmp / (video.stem + "_probe.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", "48000", str(wav)])
    x, rate = read_wav(wav)
    return x[:, 0], rate


def rms_db(x: np.ndarray) -> float:
    return float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12))


def selftest() -> int:
    if not shutil.which("ffmpeg"):
        print("deck_reel selftest: ffmpeg missing")
        return 1
    good = True

    def check(name, cond):
        nonlocal good
        good &= bool(cond)
        print(f"  {'ok' if cond else 'FAIL'}   {name}")

    tracks = json.loads(MUSIC.read_text())["tracks"]
    check("a ten-word headline holds at least 4.5 s",
          hold_for("TSMC asks to limit a school tax, an estimated large sum", False) >= 4.5)
    check("a long figure counts as more than one word", effective_words("$354,128,128") > 2)
    check("a twenty-slide deck of long headlines stays under the cap",
          total_seconds(plan(["word " * 30] * 20)) <= MAX_SECONDS + 0.01)
    check("every licensed track is on disk and CC BY 4.0",
          all((REPO / t["file"]).is_file() and t["licence"] == "cc-by-4.0" for t in tracks))
    check("the rotation's own self-test passes", music_rotation.self_test() == 0)
    check("every track the rotation names is in the registry",
          set(music_rotation.ORDER) <= {t["id"] for t in tracks})
    check("the deck Reel and the roundup Reel never share a track on a roundup day",
          all(pick_track(d)["id"] != pick_track(d, "roundup")["id"]
              for d in (Date(2026, 12, 11), Date(2026, 12, 12), Date(2026, 12, 13))))
    check("two deck Reels in a row never share a track",
          all(pick_track(Date.fromordinal(n))["id"] != pick_track(Date.fromordinal(n + 1))["id"]
              for n in range(Date(2026, 12, 6).toordinal(), Date(2027, 12, 6).toordinal())))
    check("credits carry no colon or semicolon outside the link",
          all(";" not in l and ":" not in l for t in tracks for l in credit_lines(t)))
    with tempfile.TemporaryDirectory(prefix="deck_reel_test_") as tmpd:
        t = Path(tmpd)
        slides, rows = [], {}
        plates = t / "plates"
        plates.mkdir()
        for i, colour in enumerate(["#3050c8", "#2a7a40", "#8a3a20"]):
            p = t / f"slide-0{i + 1}.png"
            Image.new("RGB", (2160, 2700), colour).save(p)
            Image.new("RGB", (2160, 2700), colour).save(plates / f"slide-0{i + 1}-plate.png")
            slides.append(p)
            rows[f"S{i + 1}"] = {"n": i + 1, "kicker": "Test kicker",
                                 "headline": f"Headline number {i + 1} costs $1,234,567"}
        (t / "copy.json").write_text(json.dumps({"slides": rows}))
        a = build(slides, t / "reel.mp4", t / "copy.json", plates, Date(2026, 12, 3), voice=False)
        check(f"three typeset slides render {W}x{H} with music at {a['lufs']} LUFS, {a['seconds']} s",
              a["mode"] == "typeset" and a["audio"] and (a["width"], a["height"]) == (W, H))
        p = build(slides, t / "reel3.mp4", t / "copy.json", plates, Date(2026, 12, 3),
                  pinterest_out=t / "reel3_pinterest.mp4", voice=False)
        side = json.loads(Path(p["pinterest"]["sidecar"]).read_text())
        silent = not any(s["codec_type"] == "audio" for s in probe(t / "reel3_pinterest.mp4")["streams"])
        check("the Pinterest copy has no audio and a sidecar that matches it",
              silent and side["source"] == "none" and side["video_sha256"] == sha256_file(t / "reel3_pinterest.mp4"))
        check("the Facebook copy is the Reel itself, its library track included, and clears the check",
              Path(p["facebook"]["path"]) == t / "reel3_facebook.mp4"
              and facebook_music.cleared(t / "reel3_facebook.mp4") == []
              and sha256_file(t / "reel3_facebook.mp4") == sha256_file(t / "reel3.mp4")
              and p["facebook"]["music"] == {"source": "library", "track": p["music"]["id"], "lane": None,
                                             "reason": None})
        check("the main Reel still carries the licensed track and its credit",
              bool(p["music"]["credit"]) and sha256_file(t / "reel3.mp4") != sha256_file(t / "reel3_pinterest.mp4"))
        b = build(slides, t / "reel2.mp4", t / "copy.json", t / "none", Date(2026, 12, 3), voice=False)
        check("without plates it falls back to whole slides, still with music",
              b["mode"] == "whole-slides" and b["audio"])
        # The narrated Reel, with a speech-shaped stand-in so the test never calls the API.
        for k in rows:
            rows[k]["body"] = "The agency says the system went live in October. It flags every case."
        (t / "copy.json").write_text(json.dumps({"slides": rows}))
        nv = build(slides, t / "reel4.mp4", t / "copy.json", plates, Date(2026, 12, 3),
                   pinterest_out=t / "reel4_pinterest.mp4", voice_synth=reel_voice.stub_synth)
        vo = nv["voice"]
        check(f"the narrated Reel carries a voice on every slide ({nv['seconds']} s, {nv['lufs']} LUFS)",
              vo["used"] and len(vo["lines"]) == 3 and all(vo["seconds"]))
        check("every slide holds until its line is done",
              all(h >= s + VOICE_ROOM - 0.01 for h, s in zip(nv["holds"], vo["seconds"])))
        check("the narrated Reel stays loud enough and under the cap",
              nv["lufs"] >= LUFS - 2 and nv["seconds"] <= MAX_SECONDS + 0.3)
        pv = probe(t / "reel4_pinterest.mp4")
        side = json.loads((t / "reel4_pinterest.mp4.music.json").read_text())
        check("the Pinterest copy keeps the voice, with no music, and its sidecar says so",
              any(s["codec_type"] == "audio" for s in pv["streams"]) and side["source"] == "none"
              and side["voice"] is True)
        fv = probe(t / "reel4_facebook.mp4")
        check("the Facebook copy keeps the voice and the music",
              any(s["codec_type"] == "audio" for s in fv["streams"]) and nv["facebook"]["voice"] is True
              and facebook_music.cleared(t / "reel4_facebook.mp4") == []
              and sha256_file(t / "reel4_facebook.mp4") == sha256_file(t / "reel4.mp4"))
        # Music under speech sits well below music on the end card, where nobody is talking.
        mixed, rate = read_wav_from(t / "reel4.mp4", t)
        under = rms_db(mixed[int(rate * 1.0):int(rate * 2.0)])
        card = rms_db(mixed[-int(rate * 2.5):-int(rate * 1.0)])
        check(f"the voice sits well above the music as the end card fades ({under:.1f} vs {card:.1f} dBFS)",
              under > card)
        def stand_in(prompt, dest):
            wav = Path(dest).with_suffix(".wav")
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                 "sine=frequency=330:sample_rate=44100:duration=8", "-ac", "2", str(wav)])
            return wav
        ly = build(slides, t / "reel6.mp4", t / "copy.json", plates, Date(2026, 12, 7),
                   pinterest_out=t / "reel6_pinterest.mp4", voice_synth=reel_voice.stub_synth,
                   beat_generator=stand_in)
        side = json.loads((t / "reel6_facebook.mp4.music.json").read_text())
        check("a Lyria turn plays a fresh beat with no credit, and Facebook gets the same Reel",
              music_rotation.lyria_turn("deck", Date(2026, 12, 7)) and ly["music"]["source"] == "lyria"
              and ly["music"]["credit"] == [] and ly["music"]["style"] in facebook_music.LANES
              and side["source"] == "lyria" and facebook_music.cleared(t / "reel6_facebook.mp4") == []
              and sha256_file(t / "reel6_facebook.mp4") == sha256_file(t / "reel6.mp4"))
        check("a Lyria turn's Pinterest copy is still the voice alone",
              json.loads((t / "reel6_pinterest.mp4.music.json").read_text())["source"] == "none")
        dead = build(slides, t / "reel7.mp4", t / "copy.json", plates, Date(2026, 12, 7), voice=False,
                     beat_generator=lambda prompt, dest: (_ for _ in ()).throw(RuntimeError("test outage")))
        check("a beat that cannot be made falls back to the rotation track and its credit",
              dead["music"]["source"] == "library" and dead["music"]["credit"]
              and "test outage" in dead["music"]["lyria_reason"])
        off = build(slides, t / "reel8.mp4", t / "copy.json", plates, Date(2026, 12, 8), voice=False,
                    beat_generator=stand_in)
        check("the day after a Lyria turn plays a library track",
              off["music"]["source"] == "library")
        empty = build(slides, t / "reel5.mp4", t / "copy.json", plates, Date(2026, 12, 3),
                      voice_synth=lambda line: (_ for _ in ()).throw(reel_voice.VoiceUnavailable("test outage")))
        check("a voice outage still ships the Reel with music and names why",
              empty["audio"] and not empty["voice"]["used"] and "test outage" in empty["voice"]["reason"])
    print("deck_reel selftest: " + ("clean" if good else "FAILED"))
    return 0 if good else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slides", nargs="*", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--copy", type=Path, help="the edition's copy.json (kicker and headline per slide)")
    ap.add_argument("--plates-dir", type=Path, help="clean art from scripts/carousel/reel_plates.py")
    ap.add_argument("--date", help="edition date, which picks the music track (YYYY-MM-DD)")
    ap.add_argument("--lane", choices=["deck", "roundup"], default="deck",
                    help="which rotation lane picks the track (scripts/music_rotation.py)")
    ap.add_argument("--music", type=Path, help="override the licensed rotation with one file")
    ap.add_argument("--pinterest-out", type=Path,
                    help="also write the Pinterest copy, same frames, no music, no credit")
    ap.add_argument("--no-voice", action="store_true",
                    help="render without narration (tests only; production Reels are narrated)")
    ap.add_argument("--facebook-out", type=Path,
                    help="where the Facebook copy goes (default <out stem>_facebook.mp4): the Reel itself, "
                         "with a sidecar naming its music")
    ap.add_argument("--lyria", choices=["auto", "yes", "no"], default="auto",
                    help="play a fresh Lyria beat: auto follows music_rotation.lyria_turn")
    ap.add_argument("--lyria-platform", default="facebook",
                    help="linkedin when the Reel also goes to LinkedIn (narrower lanes)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.out:
        ap.error("--out is required")
    day = Date.fromisoformat(a.date) if a.date else None
    print(json.dumps(build(a.slides, a.out, a.copy, a.plates_dir, day, a.music, a.pinterest_out, a.lane,
                           a.facebook_out, voice=not a.no_voice,
                           lyria={"auto": None, "yes": True, "no": False}[a.lyria],
                           lyria_platform=a.lyria_platform)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
