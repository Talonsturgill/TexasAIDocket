#!/usr/bin/env python3
"""Deliver a released deck to every Texas platform in one call (December 17th, 2026).

WHY. On the December 17th run, PHASE 19b's two delivery agents (tonight's deck and the December
15th catch up) spent about 100 calls between them. Most of it was learning the work again: reading
the top 700 lines of prompts/daily_routine.md, the helper's manifest rules, older manifests and each
script's --help, then writing nine or ten manifests by hand, dry running, reading the durable state
before each upload and uploading one platform at a time. That is the same mechanical work every
night. This file is that work, written once and tested, the way scripts/velocity/publish.py did it
for the velocity posts. It changes no rule: every manifest goes through the same helper
(scripts/upload_post_rest.py), the same dry run, the same durable claim, the same caption gate, the
same seven day story rule and the same same-platform pacing as before.

    python3 scripts/deck_publish.py <edition YYYY-MM-DD> --dir <delivery folder> --reel <passing build folder> [--dry-run]
    python3 scripts/deck_publish.py <edition YYYY-MM-DD> --dir <delivery folder> --held "<gate reasons>" [--dry-run]

--reel names the build folder whose Reel passed the sound and motion check and the gate. --held says
it did not after the fix loop (PHASE 19b step 3), with the reasons: Instagram and Facebook then take
the photo carousel tonight and YouTube waits for the fixed Reel. One of the two is required.

INPUTS
  runs/carousel/<edition>/  slide-NN.png|webp|jpg, caption.txt, first_comment.txt,
                            document_title.txt, carousel.pdf, accent.json (the released deck)
  <dir>/social.json         written by the delivery agent, the words no file above has:
      {"x": [{"text": "<main post>"}, {"text": "<extra>"}, {"text": "<extra>", "slide": 3}],
       "telegram": "<bold first line>\\n<two lines>",
       "bluesky": "<300 characters at most>",
       "tiktok_title": "<short headline>",
       "pinterest": {"title": "...", "description": "...", "alt_text": "...",
                     "pin_title": "<the hook set on the pin>", "subtitle": "<pin dek>"},
       "youtube": {"youtube_title": "...", "youtube_description": "..."}   (with --reel only)}
  <reel>/deck_reel.mp4, deck_reel_facebook.mp4 (+ .music.json), reel.json   (with --reel only)
  <dir>/plates/slide-01-plate.png   the cover's clean art for the pin (built here when missing)

WHAT IT DOES, stopping before any upload when a step fails:
  1 files      the released deck and social.json are complete
  2 media      each slide as a JPEG in <dir>/media (X, Telegram and Bluesky take JPEG or PNG); the
               2:3 pin over the cover plate (scripts/pinterest_pin.py)
  3 manifests  <dir>/manifests/<platform>[-<n>].json: Telegram the slides; Instagram and Facebook the
               Reel (Facebook its own music cleared copy) or, held, the slides; LinkedIn the PDF;
               TikTok the slides; YouTube the Reel or, held, SKIPPED until it is fixed; X the slides
               as a thread then each extra; Bluesky the Reel (the cover when it is held); Pinterest the pin. caption.txt on
               Instagram, Facebook, LinkedIn and TikTok; first_comment.txt on LinkedIn and Facebook;
               the article link is added by the helper
  4 claims     the durable social state and local receipts: a platform already claimed is reported,
               never sent again, so a rerun is safe
  5 dry run    every unclaimed manifest through `upload_post_rest.py upload --dry-run`, Telegram
               first. Any refusal stops here with nothing uploaded
  6 upload     unless --dry-run, each through the same helper and receipts dir, Telegram first
  7 owed       `deck_delivery.py owed`, reported in one line

Exit 0 only when every platform is scheduled (or already claimed) or legitimately skipped. 1
otherwise, with what is still owed. If this file itself breaks, deliver by hand as before; the owed
check and the Stop hook still refuse a night that delivered nothing.

    python3 scripts/deck_publish.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
for _p in (str(REPO / "scripts"), str(REPO / "scripts" / "velocity")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import upload_post_rest as rest  # noqa: E402

REPOSITORY = "Talonsturgill/TexasAIDocket"
USER = "default"
FACEBOOK_PAGE = "113073681274871"
LINKEDIN_PAGE = "78748279"
REST = REPO / "scripts" / "upload_post_rest.py"
OWED = REPO / "scripts" / "deck_delivery.py"
PLATES = REPO / "scripts" / "carousel" / "reel_plates.py"
SOCIAL = "social.json"
# Telegram first (the alert), then the feeds in the order the nights have run them.
ORDER = ("telegram", "instagram", "facebook", "linkedin", "tiktok", "youtube", "x", "bluesky", "pinterest")
DONE = {"SCHEDULED", "ACCEPTED", "PUBLISHED"}
LEGIT_SKIP = re.compile(r"^(?:not connected|dropped by the owner|story rule:|waits for the fixed Reel)")
SLIDE = re.compile(r"^slide-(\d{2})\.(png|webp|jpg|jpeg)$")
SUMMARY_MAX = 1800


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_json(path: Path, default=None):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return default


def last_json(text: str):
    text = (text or "").strip()
    try:
        return json.loads(text)
    except ValueError:
        pass
    for line in reversed(text.splitlines()):
        line = line.strip()
        if line.startswith("{"):
            try:
                return json.loads(line)
            except ValueError:
                continue
    return None


def run_cmd(cmd: list) -> tuple[int, str, str]:
    p = subprocess.run([str(c) for c in cmd], cwd=REPO, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def media(path: Path) -> list[dict]:
    return [{"path": str(Path(path).resolve()), "sha256": sha256(path)}]


def key(platform: str, segment: int) -> str:
    return platform if segment == 0 else f"{platform}-{segment}"


def identity(edition: str, platform: str, segment: int = 0) -> dict:
    return {"repository": REPOSITORY, "edition_id": edition, "user": USER, "platform": platform,
            "placement": "feed", "segment_index": segment}


# ---------------------------------------------------------------- 1 files

def released(run: Path) -> tuple[dict, list[str]]:
    """The released deck's own files: {"slides": [...], "caption", "comment", "title", "pdf", "accent"}."""
    problems = []
    slides = sorted((p for p in run.glob("slide-*") if SLIDE.match(p.name)), key=lambda p: p.name)
    if not slides:
        problems.append(f"{run}: no slide-NN images")
    deck = {"slides": slides}
    for name, label in (("caption.txt", "caption"), ("first_comment.txt", "comment"),
                        ("document_title.txt", "title")):
        p = run / name
        text = p.read_text().strip() if p.is_file() else ""
        if not text:
            problems.append(f"{run}/{name} is missing or empty")
        deck[label] = text
    deck["pdf"] = run / "carousel.pdf"
    if not deck["pdf"].is_file():
        problems.append(f"{run}/carousel.pdf is missing")
    deck["accent"] = (read_json(run / "accent.json", {}) or {}).get("accent")
    return deck, problems


def social_problems(s, reel: bool) -> list[str]:
    if not isinstance(s, dict):
        return [SOCIAL + " must be a JSON object"]
    out = []
    xs = s.get("x")
    if not (isinstance(xs, list) and 1 <= len(xs) <= 3 and all(isinstance(e, dict) and isinstance(e.get("text"), str)
                                                              and e["text"].strip() for e in xs)):
        out.append(SOCIAL + ': x is 1 to 3 posts, [{"text": ...}, {"text": ..., "slide": N}]')
    elif xs[0].get("slide") is not None:
        out.append(SOCIAL + ": the main X post carries every slide, so x[0] names no slide")
    for k in ("telegram", "bluesky", "tiktok_title"):
        if not (isinstance(s.get(k), str) and s[k].strip()):
            out.append(f"{SOCIAL}: {k} missing")
    pin = s.get("pinterest")
    if not (isinstance(pin, dict) and all(isinstance(pin.get(k), str) and pin[k].strip()
                                          for k in ("title", "description", "alt_text"))):
        out.append(SOCIAL + ': pinterest needs {"title", "description", "alt_text"} (and "pin_title", "subtitle")')
    if reel:
        yt = s.get("youtube")
        if not (isinstance(yt, dict) and all(isinstance(yt.get(k), str) and yt[k].strip()
                                             for k in ("youtube_title", "youtube_description"))):
            out.append(SOCIAL + ': youtube needs {"youtube_title", "youtube_description"} when the Reel posts')
    return out


def reel_problems(d: Path) -> list[str]:
    need = [d / "deck_reel.mp4", d / "deck_reel_facebook.mp4", d / "deck_reel_facebook.mp4.music.json", d / "reel.json"]
    return [f"--reel but {p.name} is missing in {d}" for p in need if not p.is_file()]


def music_credit(d: Path) -> list[str]:
    line = last_json((d / "reel.json").read_text()) if (d / "reel.json").is_file() else None
    music = (line or {}).get("music")
    credit = music.get("credit") if isinstance(music, dict) else None
    if isinstance(credit, str):
        credit = [credit]
    return [str(x) for x in credit or [] if str(x).strip()]


def with_credit(text: str, credit: list[str]) -> str:
    return text.rstrip() + "\n\n" + "\n".join(credit) if credit else text


# ---------------------------------------------------------------- 2 media

def jpegs(slides: list[Path], out: Path) -> list[Path]:
    from PIL import Image
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for src in slides:
        dst = out / (src.stem + ".jpg")
        if not (dst.is_file() and dst.stat().st_mtime >= src.stat().st_mtime):
            with Image.open(src) as im:
                im.load()
                im.convert("RGB").save(dst, "JPEG", quality=92, optimize=True)
        made.append(dst)
    return made


def build_pin(d: Path, run: Path, s: dict, accent, runner=run_cmd) -> tuple[Path | None, str]:
    """The 2:3 pin over the cover's clean plate. Plates are rendered here only when missing."""
    plate = d / "plates" / "slide-01-plate.png"
    if not plate.is_file():
        code, out, err = runner(["python3", PLATES, "--slides-dir", run / "slides", "--out-dir", d / "plates"])
        if not plate.is_file():
            return None, f"no cover plate (reel_plates.py exit {code}: {(err or out).strip()[-120:]})"
    import pinterest_pin
    pin = s["pinterest"]
    title = str(pin.get("pin_title") or pin["title"]).strip()
    subtitle = str(pin.get("subtitle") or "").strip()
    out = d / "media" / "pin.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        pinterest_pin.build_pin(plate, title, subtitle, out, accent or pinterest_pin.DUSK_GOLD)
    except (pinterest_pin.Refused, OSError, ValueError) as error:
        return None, f"pin refused ({str(error)[:120]}); write a shorter pin_title and run again"
    return out, "pin.png built"


# ---------------------------------------------------------------- 3 manifests

def manifests(edition: str, deck: dict, jpgs: list[Path], s: dict, reel: Path | None, pin: Path | None,
              pin_note: str) -> dict:
    """{key: manifest} plus {key: ("SKIPPED"|"FAILED", reason)} for what cannot be sent."""
    out, skip = {}, {}
    slides = [m for p in jpgs for m in media(p)]
    caption, comment, title = deck["caption"], deck["comment"], deck["title"]
    credit = music_credit(reel) if reel else []
    fb_source = (read_json(reel / "deck_reel_facebook.mp4.music.json", {}) or {}).get("source") if reel else None

    def base(platform, kind, items, text, options=None, segment=0):
        return {"repository": REPOSITORY, "edition_id": edition, "user": USER, "platform": platform,
                "placement": "feed", "segment_index": segment, "media_type": kind, "media": items,
                "title": text, "options": dict(options or {})}

    # Owner, December 24th, 2026: "we always want reels, not photos". With a Reel, every platform that
    # takes a video gets the Reel; LinkedIn keeps the released PDF the helper requires, Pinterest its pin.
    reel_media = media(reel / "deck_reel.mp4") if reel else None
    if reel:
        out["telegram"] = base("telegram", "video", reel_media, s["telegram"])
    else:
        out["telegram"] = base("telegram", "photos", slides, s["telegram"])
    for platform in ("instagram", "facebook"):
        opts = {"description": caption}
        if platform == "facebook":
            opts.update(first_comment=comment, facebook_page_id=FACEBOOK_PAGE)
        if reel:
            src = reel / ("deck_reel_facebook.mp4" if platform == "facebook" else "deck_reel.mp4")
            if platform == "instagram" or fb_source == "library":
                opts["description"] = with_credit(caption, credit)
            out[platform] = base(platform, "video", media(src), title, opts)
        else:
            out[platform] = base(platform, "photos", slides, title, opts)
    out["linkedin"] = base("linkedin", "document", media(deck["pdf"]), title,
                           {"description": caption, "first_comment": comment,
                            "target_linkedin_page_id": LINKEDIN_PAGE, "visibility": "PUBLIC"})
    out["tiktok"] = base("tiktok", "video" if reel else "photos", reel_media or slides, s["tiktok_title"].strip(),
                         {"description": caption, "post_mode": "DIRECT_POST", "privacy_level": "PUBLIC_TO_EVERYONE"})
    if reel:
        yt = s["youtube"]
        out["youtube"] = base("youtube", "video", media(reel / "deck_reel.mp4"), yt["youtube_title"].strip(),
                              {"youtube_title": yt["youtube_title"].strip(),
                               "youtube_description": with_credit(yt["youtube_description"], credit)})
    else:
        skip["youtube"] = ("SKIPPED", "waits for the fixed Reel (YouTube takes no photo post)")
    for n, post in enumerate(s["x"]):
        text = post["text"].strip()
        if n == 0 and reel:
            out["x"] = base("x", "video", reel_media, text)
        elif n == 0:
            counts = [1] + [4] * ((len(slides) - 1) // 4) + ([(len(slides) - 1) % 4] if (len(slides) - 1) % 4 else [])
            opts = {"x_thread_image_layout": ",".join(map(str, counts))} if len(slides) > 4 else {}
            out["x"] = base("x", "photos", slides, text, opts)
        elif post.get("slide") is not None:
            i = int(post["slide"]) - 1
            if not 0 <= i < len(jpgs):
                skip[key("x", n)] = ("FAILED", f"social.json x[{n}] names slide {post['slide']}, the deck has {len(jpgs)}")
                continue
            out[key("x", n)] = base("x", "photos", media(jpgs[i]), text, segment=n)
        else:
            out[key("x", n)] = base("x", "text", [], text, segment=n)
    # Bluesky shows at most four images, so the deck goes as the Reel (delivery rules); only when the
    # Reel is held does it take the cover, never nothing (queue check-bluesky-deck-lost-when-reel-held,
    # December 15th and 16th, 2026). The Reel's CC BY credit rides the post when it fits 300, else the alt text.
    sky = s["bluesky"].strip()
    if reel:
        text, opts = with_credit(sky, credit), {}
        if len(text) > 300:
            # Bluesky alt text carries no link or domain (the helper refuses one, December 24th, 2026),
            # so the credit there keeps its names and licence and drops the addresses.
            bare = [re.sub(r",?\s*\S+\.(?:com|org|net)\S*", "", c).strip() for c in credit]
            text, opts = sky, {"bluesky_alt_text": "The deck as a Reel. " + " ".join(b for b in bare if b)}
        out["bluesky"] = base("bluesky", "video", media(reel / "deck_reel.mp4"), text, opts)
    else:
        out["bluesky"] = base("bluesky", "photos", slides[:1], sky)
    if pin is None:
        skip["pinterest"] = ("FAILED", pin_note)
    else:
        p = s["pinterest"]
        out["pinterest"] = base("pinterest", "photos", media(pin), p["title"].strip(),
                                {"pinterest_description": p["description"].strip(),
                                 "pinterest_alt_text": p["alt_text"].strip()})
    return {"manifests": out, "skip": skip}


def ordered(keys) -> list[str]:
    def rank(k):
        platform, _, seg = k.partition("-")
        return (ORDER.index(platform) if platform in ORDER else 99, int(seg or 0))
    return sorted(keys, key=rank)


# ---------------------------------------------------------------- 4 claims

def durable(edition: str) -> list:
    import upload_post_state
    return upload_post_state.GitState(REPO, REPOSITORY).records(edition)


def claimed(edition: str, keys, receipts: Path, records) -> dict:
    """{key: {"state", "job_id", "request_id", "slot", "where"}} for every post that already has a
    durable claim or a local receipt: reconciled, never sent again."""
    found = {}
    for entry in records or []:
        ident = entry.get("identity") or {}
        if ident.get("edition_id") != edition or ident.get("placement") != "feed":
            continue
        r = entry.get("result") or {}
        found[key(ident.get("platform"), int(ident.get("segment_index") or 0))] = {
            "state": r.get("state") or "UNKNOWN", "job_id": r.get("job_id"), "request_id": r.get("request_id"),
            "slot": r.get("provider_scheduled_date") or r.get("scheduled_for"), "where": "durable claim"}
    for k in keys:
        if k in found:
            continue
        platform, _, seg = k.partition("-")
        info = read_json(receipts / ("upload-post-" + rest.digest(identity(edition, platform, int(seg or 0))) + ".json"))
        if isinstance(info, dict):
            found[k] = {"state": info.get("state") or "UNKNOWN", "job_id": info.get("job_id"),
                        "request_id": info.get("request_id"),
                        "slot": info.get("scheduled_local") or info.get("scheduled_for"), "where": "local receipt"}
    return found


# ---------------------------------------------------------------- outcomes

def provider_error(info: dict, err: str) -> str:
    resp = info.get("response") if isinstance(info, dict) else None
    msg = str(resp.get("message") or resp.get("error") or resp.get("detail") or "") if isinstance(resp, dict) else ""
    msg = msg or str((info or {}).get("error") or "")
    if not msg:
        lines = [l for l in (err or "").strip().splitlines() if l.strip()]
        blocked = [l for l in lines if l.startswith("BLOCKED")]
        msg = blocked[-1] if blocked else (lines[-1] if lines else "no result")
    return " ".join(msg.split())[:200]


def outcome(code: int, out: str, err: str, dry: bool) -> dict:
    info = last_json(out) or {}
    state = info.get("state")
    if code == 4 or state == "SKIPPED":
        reason = str(info.get("skip_reason") or "skipped")
        return {"state": "SKIPPED", "reason": reason, "ok": bool(LEGIT_SKIP.match(reason))}
    if dry:
        if code == 0 and state == "DRY_RUN":
            return {"state": "DRY_RUN", "slot": info.get("scheduled_local") or info.get("scheduled_for"), "ok": True}
        return {"state": "FAILED", "reason": provider_error(info, err), "ok": False}
    if state in DONE:
        return {"state": state, "job_id": info.get("job_id"), "request_id": info.get("request_id"),
                "slot": info.get("scheduled_local") or info.get("scheduled_for"), "ok": True}
    return {"state": "FAILED" if code == 2 else (state or "UNKNOWN"), "reason": provider_error(info, err),
            "request_id": info.get("request_id"), "ok": False}


def line(k: str, o: dict) -> str:
    s = o["state"]
    if s in DONE or s == "DRY_RUN":
        ids = " ".join(f"{f}={o[f]}" for f in ("job_id", "request_id") if o.get(f))
        bits = [k.ljust(11), s, ids, f"slot={o.get('slot')}" if o.get("slot") else "", o.get("note", "")]
        return " ".join(b for b in bits if b)
    return f"{k.ljust(11)} {s} {o.get('reason', '')}".rstrip()


def summary(edition: str, mode: str, results: dict, extra: list[str], code: int, dry: bool) -> str:
    head = f"deck publish {edition} ({mode}){' dry run' if dry else ''}"
    keys = ordered(results)
    rows = [line(k, results[k]) for k in keys]
    owed = [k for k in keys if not results[k]["ok"]]
    tail = ["RESULT ok, every platform scheduled or legitimately skipped" if not code
            else "RESULT exit 1, still owed: " + (", ".join(owed) or "see above")]
    text = "\n".join([head, *rows, *extra, *tail])
    if len(text) > SUMMARY_MAX:
        text = "\n".join([head, *[r[:150] for r in rows], *[e[:180] for e in extra], *tail])[:SUMMARY_MAX]
    return text


# ---------------------------------------------------------------- the run

def publish(edition: str, d: Path, reel: Path | None, held: str | None, dry_run: bool = False, runner=run_cmd,
            records=None, run_dir: Path | None = None, pin_fn=build_pin) -> tuple[int, str]:
    d = Path(d)
    run = Path(run_dir) if run_dir else REPO / "runs" / "carousel" / edition
    mode = "Reel" if reel else f"Reel HELD: {(held or '').strip()[:120]}"
    fail = lambda why: (1, f"deck publish {edition}\nFAILED " + "\nFAILED ".join(why) + "\nNothing uploaded.")
    if bool(reel) == bool(held):
        return fail(["pass exactly one of --reel <passing build folder> or --held \"<reasons>\""])
    reel = Path(reel) if reel else None
    deck, problems = released(run)
    s = read_json(d / SOCIAL)
    problems += social_problems(s, reel)
    if reel:
        problems += reel_problems(reel)
    if problems:
        return fail(problems)

    # 2 media
    jpgs = jpegs(deck["slides"], d / "media")
    pin, pin_note = pin_fn(d, run, s, deck["accent"], runner)
    # 3 manifests
    built = manifests(edition, deck, jpgs, s, reel, pin, pin_note)
    mdir, receipts = d / "manifests", d / "receipts"
    mdir.mkdir(parents=True, exist_ok=True)
    receipts.mkdir(parents=True, exist_ok=True)
    paths = {}
    for k, m in built["manifests"].items():
        paths[k] = mdir / f"{k}.json"
        paths[k].write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    results = {k: {"state": st, "reason": r, "ok": st == "SKIPPED" and bool(LEGIT_SKIP.match(r))}
               for k, (st, r) in built["skip"].items()}
    extra = [] if reel else ["Instagram and Facebook take the photo carousel tonight; YouTube waits for the fixed Reel"]

    # 4 what already went: reconciled, never sent again
    try:
        recs = records(edition) if callable(records) else (records if records is not None else durable(edition))
    except Exception as error:  # noqa: BLE001 - an unreadable state blocks the uploads, never guesses
        if not dry_run:
            return 1, (f"deck publish {edition}\nFAILED durable social state unreadable "
                       f"({str(error)[:160]}); nothing uploaded, run again")
        recs = []
        extra.append("note: durable state unreadable in the dry run")
    have = claimed(edition, list(paths) + list(results), receipts, recs)
    for k, h in have.items():
        if k in paths or k in results:
            ok = h["state"] in DONE
            results[k] = {"state": h["state"] if ok else "CLAIMED " + h["state"], "job_id": h.get("job_id"),
                          "request_id": h.get("request_id"), "slot": h.get("slot"), "ok": ok, "note": "(already claimed)",
                          "reason": f"already claimed ({h['where']}), outcome {h['state']}; reconcile request "
                                    f"{h.get('request_id') or h.get('job_id') or 'unknown'}, never resend"}
    todo = [k for k in ordered(paths) if k not in have]

    # 5 dry run every unclaimed manifest, Telegram first; any refusal stops before any upload
    dry = {k: outcome(*runner(["python3", REST, "upload", "--manifest", paths[k], "--receipt-dir", receipts,
                               "--dry-run"]), dry=True) for k in todo}
    refused = [k for k, o in dry.items() if o["state"] == "FAILED"]
    if dry_run or refused:
        for k, o in dry.items():
            results[k] = o if dry_run or o["state"] != "DRY_RUN" else {**o, "note": "(not sent)", "ok": False}
        if refused:
            extra.append("nothing uploaded: fix the refused copy or media (social.json, or the Reel), then run again")
        code = 0 if all(o["ok"] for o in results.values()) and not refused else 1
        return code, summary(edition, mode, results, extra, code, dry_run)

    # 6 upload, Telegram first, through the same helper and receipts
    for k in todo:
        if dry[k]["state"] == "SKIPPED":
            results[k] = dry[k]
            continue
        results[k] = outcome(*runner(["python3", REST, "upload", "--manifest", paths[k], "--receipt-dir", receipts]),
                             dry=False)

    # 7 the owed check, reported
    ocode, oout, oerr = runner(["python3", OWED, "owed", "--date", edition])
    extra.append(f"owed check exit {ocode}: {((oout or '') + (oerr or '')).strip()[-200:]}")
    code = 0 if all(o["ok"] for o in results.values()) else 1
    return code, summary(edition, mode, results, extra, code, False)


# ---------------------------------------------------------------- self-test (no network)

def _fixture(root: Path, edition: str, reel: bool, x=None) -> tuple[Path, Path]:
    from PIL import Image
    run, d = root / "run", root / "out"
    run.mkdir(parents=True)
    d.mkdir(parents=True)
    for i in range(1, 10):
        Image.new("RGB", (108, 135), (20 * i, 40, 60)).save(run / (f"slide-{i:02d}.webp" if i == 6 else f"slide-{i:02d}.png"))
    (run / "caption.txt").write_text("Round Rock police switched off all 63 of their plate reader cameras. Why?\n")
    (run / "first_comment.txt").write_text("Sources\nc1 Round Rock police https://www.roundrocktexas.gov/news/\n")
    (run / "document_title.txt").write_text("Why Round Rock police switched every Flock camera off\n")
    (run / "carousel.pdf").write_bytes(b"%PDF-1.4 test\n")
    (run / "accent.json").write_text('{"accent": "#E0956A"}')
    social = {"x": x or [{"text": "Round Rock police switched off all 63 plate reader cameras."},
                         {"text": "Seven other cities recently chose to end Flock too."},
                         {"text": "A state grant paid for 30 of the 63 cameras.", "slide": 3}],
              "telegram": "Round Rock police shut off their Flock cameras.\nThe chief named three reasons.",
              "bluesky": "Round Rock police switched off all 63 of their plate reader cameras.",
              "tiktok_title": "Why Round Rock switched its cameras off",
              "pinterest": {"title": "Round Rock Flock cameras explained", "description": "Round Rock police ended "
                            "their Flock contract.", "alt_text": "A plate reader camera on a pole at dusk.",
                            "pin_title": "Why Round Rock switched its cameras off", "subtitle": "Texas plate readers"}}
    if reel:
        social["youtube"] = {"youtube_title": "Why Round Rock switched its Flock cameras off",
                             "youtube_description": "Round Rock police ended their Flock contract."}
        (d / "deck_reel.mp4").write_bytes(b"main")
        (d / "deck_reel_facebook.mp4").write_bytes(b"main")
        (d / "deck_reel_facebook.mp4.music.json").write_text('{"source": "library"}')
        (d / "reel.json").write_text(json.dumps({"music": {"credit": ["Music Wholesome by Kevin MacLeod"]}}))
    (d / SOCIAL).write_text(json.dumps(social))
    return run, d


def self_test() -> int:
    failures = []

    def ok(label, cond, detail=""):
        print(("ok   " if cond else "FAIL ") + label + ("" if cond else f"  {detail}"))
        if not cond:
            failures.append(label)

    def fake_pin(d, run, s, accent, runner):
        p = d / "media" / "pin.png"
        p.parent.mkdir(parents=True, exist_ok=True)
        from PIL import Image
        Image.new("RGB", (100, 150)).save(p)
        return p, "pin.png built"

    class Runner:
        def __init__(self, refuse=(), skip=()):
            self.calls, self.refuse, self.skip = [], set(refuse), dict(skip)

        def __call__(self, cmd):
            cmd = [str(c) for c in cmd]
            self.calls.append(cmd)
            if cmd[1].endswith("deck_delivery.py"):
                return 0, "deck delivery: nothing owed", ""
            m = json.loads(Path(cmd[cmd.index("--manifest") + 1]).read_text())
            k = key(m["platform"], m["segment_index"])
            if k in self.skip:
                return 4, json.dumps({"state": "SKIPPED", "skip_reason": self.skip[k]}), ""
            if "--dry-run" in cmd:
                if k in self.refuse:
                    return 2, "", "BLOCKED " + k + " refused"
                return 0, json.dumps({"state": "DRY_RUN", "scheduled_local": "6:00 AM"}), ""
            return 0, json.dumps({"state": "SCHEDULED", "request_id": "r-" + k}), ""

    ed = "2026-12-16"
    with tempfile.TemporaryDirectory() as t:
        run, d = _fixture(Path(t), ed, reel=False)
        r = Runner()
        code, text = publish(ed, d, None, "two builds failed the motion check", runner=r, records=[], run_dir=run, pin_fn=fake_pin)
        ms = {p.stem: json.loads(p.read_text()) for p in (d / "manifests").glob("*.json")}
        ok("held: every platform but YouTube gets a manifest, X as a three post thread",
           set(ms) == {"telegram", "instagram", "facebook", "linkedin", "tiktok", "x", "x-1", "x-2", "bluesky", "pinterest"}, sorted(ms))
        ok("held: exit 0 with YouTube skipped until the Reel is fixed", code == 0 and "youtube" in text and "waits for the fixed Reel" in text, text)
        ok("held: Instagram and Facebook take the nine slides as photos",
           all(ms[p]["media_type"] == "photos" and len(ms[p]["media"]) == 9 for p in ("instagram", "facebook")))
        ok("every slide went out as a JPEG", all(Path(m["path"]).suffix == ".jpg" for m in ms["telegram"]["media"]))
        ok("LinkedIn takes the PDF on the brand page with the sources comment",
           ms["linkedin"]["media_type"] == "document" and ms["linkedin"]["options"]["target_linkedin_page_id"] == LINKEDIN_PAGE
           and ms["linkedin"]["options"]["first_comment"].startswith("Sources"))
        ok("the sources comment goes on LinkedIn and Facebook only",
           all(("first_comment" in ms[k]["options"]) == (k in ("linkedin", "facebook")) for k in ms))
        ok("Facebook names the verified page", ms["facebook"]["options"]["facebook_page_id"] == FACEBOOK_PAGE)
        ok("the caption rides on Instagram, Facebook, LinkedIn and TikTok",
           all(ms[k]["options"]["description"].startswith("Round Rock") for k in ("instagram", "facebook", "linkedin", "tiktok")))
        ok("X main post carries all nine slides as 1,4,4; the extras are text and one slide",
           ms["x"]["options"] == {"x_thread_image_layout": "1,4,4"} and len(ms["x"]["media"]) == 9
           and ms["x-1"]["media_type"] == "text" and ms["x-1"]["segment_index"] == 1
           and len(ms["x-2"]["media"]) == 1 and ms["x-2"]["media"][0]["path"].endswith("slide-03.jpg"))
        ok("held: Bluesky takes the cover alone, Pinterest the pin", len(ms["bluesky"]["media"]) == 1
           and ms["pinterest"]["media"][0]["path"].endswith("pin.png")
           and set(ms["pinterest"]["options"]) == {"pinterest_description", "pinterest_alt_text"})
        ups = [c for c in r.calls if "upload" in c and "--dry-run" not in c]
        dries = [c for c in r.calls if "--dry-run" in c]
        ok("every manifest dry ran before any upload, Telegram first",
           len(dries) == 10 and len(ups) == 10 and r.calls.index(dries[-1]) < r.calls.index(ups[0])
           and ups[0][ups[0].index("--manifest") + 1].endswith("telegram.json"))
        ok("the owed check runs last", r.calls[-1][1].endswith("deck_delivery.py"))

        # a rerun with everything claimed sends nothing
        recs = [{"identity": identity(ed, k.partition("-")[0], int(k.partition("-")[2] or 0)),
                 "result": {"state": "SCHEDULED", "request_id": "r"}} for k in sorted(ms)]
        tg = [x for k, x in zip(sorted(ms), recs) if k == "telegram"]
        r2 = Runner()
        code2, text2 = publish(ed, d, None, "held", runner=r2, records=recs, run_dir=run, pin_fn=fake_pin)
        ok("a rerun sends nothing already claimed", code2 == 0 and not [c for c in r2.calls if "upload" in c], text2)
        # Telegram claimed, the rest sent (named, since a folder lists in no fixed order)
        r3 = Runner()
        publish(ed, d, None, "held", runner=r3, records=tg, run_dir=run, pin_fn=fake_pin)
        sent = [Path(c[c.index("--manifest") + 1]).stem for c in r3.calls if "upload" in c and "--dry-run" not in c]
        ok("a claimed post is skipped and the others still go", "telegram" not in sent and len(sent) == 9, sent)

    with tempfile.TemporaryDirectory() as t:
        run, d = _fixture(Path(t), ed, reel=True)
        r = Runner(skip={"bluesky": "not connected"})
        code, text = publish(ed, d, d, None, runner=r, records=[], run_dir=run, pin_fn=fake_pin)
        ms = {p.stem: json.loads(p.read_text()) for p in (d / "manifests").glob("*.json")}
        ok("reel: Instagram and YouTube the Reel, Facebook its own copy",
           ms["instagram"]["media_type"] == "video" and ms["instagram"]["media"][0]["path"].endswith("deck_reel.mp4")
           and ms["facebook"]["media"][0]["path"].endswith("deck_reel_facebook.mp4")
           and ms["youtube"]["options"]["youtube_title"].startswith("Why"), sorted(ms))
        ok("reel: the library track is credited on Instagram, Facebook and YouTube, never on TikTok",
           all("Kevin MacLeod" in ms[k]["options"][f] for k, f in (("instagram", "description"), ("facebook", "description"),
                                                                    ("youtube", "youtube_description")))
           and "Kevin MacLeod" not in ms["tiktok"]["options"]["description"])
        ok("reel: TikTok, Telegram and the main X post take the Reel, never photos",
           all(ms[k]["media_type"] == "video" and ms[k]["media"][0]["path"].endswith("deck_reel.mp4")
               for k in ("tiktok", "telegram", "x")), {k: ms[k]["media_type"] for k in ("tiktok", "telegram", "x")})
        ok("a platform that is not connected is a legitimate skip", code == 0 and "bluesky" in text, text)
        ok("reel: Bluesky takes the Reel with its music credited",
           ms["bluesky"]["media_type"] == "video" and ms["bluesky"]["media"][0]["path"].endswith("deck_reel.mp4")
           and "Kevin MacLeod" in ms["bluesky"]["title"] + json.dumps(ms["bluesky"]["options"]))
        (d / "deck_reel_facebook.mp4.music.json").write_text('{"source": "lyria"}')
        (d / "reel.json").write_text(json.dumps({"music": {"credit": []}}))
        publish(ed, d, d, None, runner=Runner(), records=[], run_dir=run, pin_fn=fake_pin)
        ms = {p.stem: json.loads(p.read_text()) for p in (d / "manifests").glob("*.json")}
        ok("reel: a Lyria beat is never credited", "MacLeod" not in json.dumps(ms))

        r = Runner(refuse={"x-1"})
        code, text = publish(ed, d, d, None, runner=r, records=[], run_dir=run, pin_fn=fake_pin)
        ok("one refusal in the dry run stops every upload",
           code == 1 and not [c for c in r.calls if "upload" in c and "--dry-run" not in c] and "x-1" in text, text)
        code, text = publish(ed, d, d, None, dry_run=True, runner=Runner(), records=[], run_dir=run, pin_fn=fake_pin)
        ok("--dry-run uploads nothing and exits 0 when all pass", code == 0 and "dry run" in text, text)
        code, text = publish(ed, d, d, "held too", runner=Runner(), records=[], run_dir=run, pin_fn=fake_pin)
        ok("--reel and --held together are refused", code == 1 and "exactly one" in text)
        (d / "deck_reel.mp4").unlink()
        code, text = publish(ed, d, d, None, runner=Runner(), records=[], run_dir=run, pin_fn=fake_pin)
        ok("--reel with no Reel file is refused before any upload", code == 1 and "deck_reel.mp4 is missing" in text, text)
        code, text = publish(ed, d, None, "held", runner=Runner(), records=lambda e: 1 / 0, run_dir=run, pin_fn=fake_pin)
        ok("an unreadable durable state uploads nothing", code == 1 and "unreadable" in text, text)

    with tempfile.TemporaryDirectory() as t:
        run, d = _fixture(Path(t), ed, reel=False, x=[{"text": "Main post.", "slide": 2}])
        code, text = publish(ed, d, None, "held", runner=Runner(), records=[], run_dir=run, pin_fn=fake_pin)
        ok("social.json problems stop before any upload", code == 1 and "x[0] names no slide" in text, text)
        s = json.loads((d / SOCIAL).read_text())
        s["x"] = [{"text": "Main."}]
        del s["bluesky"]
        (d / SOCIAL).write_text(json.dumps(s))
        code, text = publish(ed, d, None, "held", runner=Runner(), records=[], run_dir=run, pin_fn=fake_pin)
        ok("a missing platform's words are named", code == 1 and "bluesky missing" in text, text)
        (run / "caption.txt").unlink()
        code, text = publish(ed, d, None, "held", runner=Runner(), records=[], run_dir=run, pin_fn=fake_pin)
        ok("a deck without its caption is refused", code == 1 and "caption.txt is missing" in text, text)

    print("deck_publish self-test:", "PASS" if not failures else f"{len(failures)} FAILED")
    return 1 if failures else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edition", nargs="?", help="the deck's edition id, YYYY-MM-DD")
    ap.add_argument("--dir", type=Path, help="the delivery folder (social.json, the Reel, plates/)")
    ap.add_argument("--reel", type=Path, help="the build folder whose Reel passed the check and the gate")
    ap.add_argument("--held", help="the Reel did not pass after its fix loop: the gate's reasons")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not (a.edition and a.dir):
        ap.error("edition and --dir are required")
    code, text = publish(a.edition, a.dir, a.reel, a.held, dry_run=a.dry_run)
    print(text)
    return code


if __name__ == "__main__":
    sys.exit(main())
