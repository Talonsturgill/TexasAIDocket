#!/usr/bin/env python3
"""Publish one approved velocity post to every Texas platform in one call (December 17th, 2026).

WHY. On the December 17th run, after each velocity post was approved, the main session spawned a
separate "Publish velocity post N" agent. Each spent about twelve calls reading
scripts/upload_post_rest.py, the caption gate and older manifests to learn the manifest shape, then
wrote nine manifests by hand, dry ran, uploaded, polled and ran platform coverage. Three of those
agents cost several dollars a night for work that is entirely mechanical. This file is that work,
written once and tested. It changes no rule: every manifest goes through the same helper, the same
dry run, the same durable claim, the same caption gate and the same seven day story rule as before,
and it posts exactly what the lane's section 5 names on each platform.

    python3 scripts/velocity/velocity.py publish out/velocity/<day>/<n> [--dry-run]

INPUTS, all in the post's folder:
  approved.json        `velocity.py approve` (or `still`): the edition ID and every approved hash
  copy.json            the post's `story` {stakes, who, source_date}, carried into check-copy
  reel.json            `velocity.py reel`'s line; `music.credit` is credited only when non-empty
  reel.mp4, reel_facebook.mp4 (+ .music.json), reel_pinterest.mp4, hero.png|jpg, scene-01-plate.png
  captions.json        written by the velocity-post agent, one caption per platform:
      {"site_page": "https://texasaidocket.com/<story page>/" or null,
       "sources_line": "Sources are ...",
       "story_major": "<only when check-copy needs --major>",
       "linkedin": "...", "facebook": "...", "instagram": "...", "tiktok": "...",
       "youtube": {"youtube_title": "...", "youtube_description": "..."},
       "x": "...", "bluesky": "...", "telegram": "<bold first line>\\n<two lines>",
       "pinterest": {"title": "...", "description": "...", "subtitle": "<pin dek>",
                     "pin_title": "<optional, the hook set on the pin; default title>",
                     "accent": "<optional #RRGGBB>"}}

WHAT IT DOES, in order, stopping before any upload when a step fails:
  1 captions   every caption present; writes copy_platforms.json and runs `velocity.py check-copy`
               on it (with --major when story_major is set), which must exit 0
  2 pin        the 2:3 pin over scene-01-plate.png with scripts/pinterest_pin.py (kept when the
               existing pin.png already matches); a new pin is added to approved.json by running
               `approve` (or `still`) again, and only when every file it already approved is
               byte for byte unchanged. When the pin cannot be built, reel_pinterest.mp4 goes
               instead. With no story page on the site, Pinterest is skipped (the helper refuses
               a pin without one), as the lane says
  3 manifests  one per platform in manifests/<platform>.json, exactly as section 5 asks: reel.mp4 to
               LinkedIn, Instagram, TikTok and YouTube; reel_facebook.mp4 to Facebook; the hero to
               Telegram, X and Bluesky; the pin to Pinterest; the sources line as first_comment on
               LinkedIn, Facebook and YouTube only; site_page on every one; never a scheduled_date;
               Threads never. A still post (approved.json `still`) sends its reviewed pictures to
               Instagram, Facebook, TikTok and LinkedIn, and YouTube waits for a remade video
  4 claims     the durable social state (upload_post_state) and the local receipts: a platform that
               already has a claim is reported from it and never uploaded again, so a rerun is safe
  5 dry run    every unclaimed manifest through `upload_post_rest.py upload --dry-run`, Telegram
               first (velocity.ORDER). Any refusal stops here with nothing uploaded
  6 upload     unless --dry-run: each one through the same helper and receipts dir, Telegram first
  7 coverage   `platform_coverage.py --hours 24`, reported in one line

Exit 0 only when every platform is SCHEDULED (or already claimed as scheduled or published) or
legitimately SKIPPED (not connected, dropped, the seven day story rule on that platform, Pinterest
with no story page, YouTube waiting on a still). 1 otherwise, with what is still owed. Rerunning is
always safe: a claimed platform is never sent twice.

    python3 scripts/velocity/publish.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
for _p in (str(REPO / "scripts"), str(HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import velocity as V  # noqa: E402
import upload_post_rest as rest  # noqa: E402

REPOSITORY = "Talonsturgill/TexasAIDocket"
USER = "default"
FACEBOOK_PAGE = "113073681274871"
REST = REPO / "scripts" / "upload_post_rest.py"
VEL = HERE / "velocity.py"
COVERAGE = REPO / "scripts" / "platform_coverage.py"
CAPTIONS = "captions.json"
TEXT_KEYS = ("linkedin", "facebook", "instagram", "tiktok", "x", "bluesky", "telegram")
COMMENT_PLATFORMS = ("linkedin", "facebook", "youtube")          # sources go in the first comment here only
DONE = {"SCHEDULED", "ACCEPTED", "PUBLISHED"}
# A skip the lane accepts as the end state for that platform. Anything else (an unreadable X count,
# a missing Pinterest board) sent nothing and is still owed, so a rerun tries it again.
LEGIT_SKIP = re.compile(r"^(?:not connected|dropped by the owner|story rule:|no story page|waits for the remade video)")
SUMMARY_MAX = 1500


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
    """The last JSON object a command printed (velocity.py reel prints one line)."""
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


def run_cmd(cmd: list[str]) -> tuple[int, str, str]:
    p = subprocess.run([str(c) for c in cmd], cwd=REPO, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def identity(edition: str, platform: str) -> dict:
    return {"repository": REPOSITORY, "edition_id": edition, "user": USER, "platform": platform,
            "placement": "feed", "segment_index": 0}


# ---------------------------------------------------------------- the post's own files

def caption_problems(c) -> list[str]:
    if not isinstance(c, dict):
        return [CAPTIONS + " must be a JSON object"]
    found = [f"{CAPTIONS}: {k} caption missing" for k in TEXT_KEYS
             if not (isinstance(c.get(k), str) and c[k].strip())]
    yt = c.get("youtube")
    if not (isinstance(yt, dict) and all(isinstance(yt.get(k), str) and yt[k].strip()
                                         for k in ("youtube_title", "youtube_description"))):
        found.append(CAPTIONS + ": youtube needs {\"youtube_title\", \"youtube_description\"}")
    pin = c.get("pinterest")
    if not (isinstance(pin, dict) and all(isinstance(pin.get(k), str) and pin[k].strip() for k in ("title", "description"))):
        found.append(CAPTIONS + ": pinterest needs {\"title\", \"description\", \"subtitle\"}")
    if not (isinstance(c.get("sources_line"), str) and c["sources_line"].strip()):
        found.append(CAPTIONS + ": sources_line (one line, \"Sources are ...\") goes in the first comment")
    if c.get("site_page") is not None and not isinstance(c.get("site_page"), str):
        found.append(CAPTIONS + ": site_page is the story's page on https://texasaidocket.com/ or null")
    return found


def music_credit(folder: Path) -> list[str]:
    """reel.json's music.credit (a list of lines; [] for a Lyria beat)."""
    line = last_json((folder / "reel.json").read_text()) if (folder / "reel.json").is_file() else None
    music = (line or {}).get("music")
    credit = music.get("credit") if isinstance(music, dict) else None
    if isinstance(credit, str):
        credit = [credit]
    return [str(x) for x in credit or [] if str(x).strip()]


def facebook_source(folder: Path) -> str | None:
    rec = read_json(folder / "reel_facebook.mp4.music.json", {}) or {}
    return rec.get("source")


def with_credit(text: str, credit: list[str]) -> str:
    return text.rstrip() + "\n\n" + "\n".join(credit) if credit else text


def hero(folder: Path) -> Path | None:
    found = sorted(p for p in folder.glob("hero.*") if p.suffix.lower() in {".png", ".jpg", ".jpeg"})
    return found[0] if len(found) == 1 else None


def media(path: Path) -> list[dict]:
    return [{"path": str(path.resolve()), "sha256": sha256(path)}]


def copy_doc(c: dict, story) -> dict:
    """The check-copy input (velocity.py check-copy): every platform's words, the story, the comment."""
    yt = c["youtube"]
    return {"story": story, "first_comment": c["sources_line"], "site_page": c.get("site_page"),
            "platforms": {**{k: c[k] for k in TEXT_KEYS},
                          "youtube": yt["youtube_title"].strip() + "\n\n" + yt["youtube_description"].strip(),
                          "pinterest": {"title": c["pinterest"]["title"], "description": c["pinterest"]["description"]}}}


def story_page_for_pin(site_page) -> str | None:
    """The pin's link must be its own story page (upload_post_rest.pinterest_story_link)."""
    if not site_page:
        return None
    try:
        return rest.pinterest_story_link(site_page)
    except ValueError:
        return None


# ---------------------------------------------------------------- the pin and its approval

def reapprove(folder: Path, edition: str, approved: dict) -> dict:
    """Add a freshly built pin to approved.json by running the same gate again (`approve`, or `still`
    for a still post with its own recorded cause and note). Refused unless every file the first
    approval named is byte for byte unchanged, so nothing reviewed can be swapped in this way."""
    changed = [n for n, d in (approved.get("files") or {}).items()
               if n != "pin.png" and (not (folder / n).is_file() or sha256(folder / n) != d)]
    if changed:
        raise SystemExit("publish: refused. Approved media changed after approval: " + ", ".join(changed)
                         + ". Review and approve the post again; nothing was uploaded.")
    if approved.get("still"):
        fb = read_json(folder / V.FALLBACK, {}) or {}
        cause = fb.get("cause")
        prefix = V.STILL_CAUSES.get(cause, "") + ": "
        note = str(fb.get("reason") or "")
        note = note[len(prefix):] if note.startswith(prefix) else note
        V.still(folder, edition, cause, note)
    else:
        V.approve(folder, edition)
    new = read_json(folder / V.APPROVED, {}) or {}
    lost = [n for n, d in (approved.get("files") or {}).items() if n != "pin.png" and (new.get("files") or {}).get(n) != d]
    if lost or new.get("edition_id") != edition:
        raise SystemExit("publish: the second approval does not hold the first one's files: " + ", ".join(lost))
    return new


def ensure_pin(folder: Path, c: dict, edition: str, approved: dict, reapprove_fn=reapprove) -> tuple[Path | None, str, dict]:
    """(media for Pinterest or None, note, approved). The pin over scene-01-plate.png; the silent cut
    only when the pin cannot be built."""
    import pinterest_pin
    pin = c["pinterest"]
    title = str(pin.get("pin_title") or pin["title"]).strip()
    subtitle = str(pin.get("subtitle") or "").strip()
    accent = pin.get("accent") or pinterest_pin.DUSK_GOLD
    plate, out = folder / "scene-01-plate.png", folder / "pin.png"
    note = "pin.png"
    rec = read_json(out.with_name(out.name + ".pin.json"), {}) or {}
    current = (out.is_file() and plate.is_file() and rec.get("image_sha256") == sha256(out)
               and rec.get("art_sha256") == sha256(plate) and rec.get("title") == title
               and rec.get("subtitle") == subtitle)
    if not current:
        try:
            pinterest_pin.build_pin(plate, title, subtitle, out, accent)
            note = "pin.png built"
        except (pinterest_pin.Refused, OSError, ValueError) as error:
            silent = folder / "reel_pinterest.mp4"
            if silent.is_file() and (approved.get("files") or {}).get(silent.name) == sha256(silent):
                return silent, f"pin refused ({str(error)[:90]}), silent cut instead", approved
            return None, f"pin refused ({str(error)[:90]}) and no approved reel_pinterest.mp4", approved
    if (approved.get("files") or {}).get("pin.png") != sha256(out):
        approved = reapprove_fn(folder, edition, approved)
        note += ", added to approved.json"
    return out, note, approved


# ---------------------------------------------------------------- manifests (section 5)

def manifests(folder: Path, c: dict, edition: str, approved: dict, pin: Path | None, pin_note: str,
              credit: list[str], fb_source: str | None) -> dict:
    """{platform: manifest} plus {platform: ("SKIPPED"|"FAILED", reason)} for what cannot be sent."""
    out, skip = {}, {}
    still = bool(approved.get("still"))
    site = c.get("site_page") or None
    sources = c["sources_line"].strip()
    art = hero(folder)

    def base(platform, kind, items, title, options=None):
        m = {"repository": REPOSITORY, "edition_id": edition, "user": USER, "platform": platform,
             "placement": "feed", "segment_index": 0, "media_type": kind, "media": items,
             "title": title, "options": dict(options or {})}
        if site:
            m["site_page"] = site
        if c.get("story_major"):
            m["story_major"] = str(c["story_major"]).strip()
        if platform in COMMENT_PLATFORMS:
            m["options"]["first_comment"] = sources
        return m

    stills = []
    if still:
        fb = read_json(folder / V.FALLBACK, {}) or {}
        stills = [folder / n for n in (fb.get("photos") or {})]
    for platform in V.ORDER:
        if platform in V.VIDEO_PLATFORMS:
            if still:
                if platform == "youtube":
                    skip[platform] = ("SKIPPED", "waits for the remade video (YouTube takes no photo post)")
                    continue
                if not stills or not all(p.is_file() for p in stills):
                    skip[platform] = ("FAILED", "still post without its fallback.json photos")
                    continue
                items = [m for p in stills for m in media(p)]
                kind = "photos"
            else:
                src = folder / ("reel_facebook.mp4" if platform == "facebook" else "reel.mp4")
                if not src.is_file():
                    skip[platform] = ("FAILED", src.name + " is missing")
                    continue
                items, kind = media(src), "video"
            opts = {}
            if platform == "facebook":
                opts["facebook_page_id"] = FACEBOOK_PAGE
                # Credit the music only when reel.json carries a credit and the Facebook copy plays it.
                title = with_credit(c["facebook"], credit if (kind == "video" and fb_source == "library") else [])
            elif platform == "youtube":
                yt = c["youtube"]
                title = yt["youtube_title"].strip()
                opts["youtube_title"] = title
                opts["youtube_description"] = with_credit(yt["youtube_description"], credit)
            elif platform == "tiktok" and kind == "photos":
                title = re.split(r"(?<=[.!?])\s|\n", c["tiktok"].strip(), maxsplit=1)[0][:90]
                opts["description"] = c["tiktok"]
            else:
                # reel.mp4 plays the same track YouTube credits, so its Instagram, LinkedIn and TikTok
                # captions credit it too (CC BY needs the credit wherever the track plays). Until
                # December 18th, 2026 only YouTube and Facebook carried it (velocity-2026-12-17-1).
                title = with_credit(c[platform], credit if kind == "video" else [])
            out[platform] = base(platform, kind, items, title, opts)
        elif platform in V.ART_PLATFORMS:
            if art is None:
                skip[platform] = ("FAILED", "the post needs exactly one hero.png or hero.jpg")
                continue
            out[platform] = base(platform, "photos", media(art), c[platform])
        elif platform == "pinterest":
            if story_page_for_pin(site) is None:
                skip[platform] = ("SKIPPED", "no story page on the site covers this story (a pin needs one)")
                continue
            if pin is None:
                skip[platform] = ("FAILED", pin_note)
                continue
            kind = "video" if pin.suffix.lower() == ".mp4" else "photos"
            out[platform] = base(platform, kind, media(pin), c["pinterest"]["title"],
                                 {"pinterest_description": c["pinterest"]["description"]})
    return {"manifests": out, "skip": skip}


# ---------------------------------------------------------------- durable state

def durable(edition: str) -> list:
    import upload_post_state
    return upload_post_state.GitState(REPO, REPOSITORY).records(edition)


def claimed(edition: str, receipts: Path, records) -> dict:
    """{platform: {"state", "job_id", "request_id", "slot", "where"}} for every platform that already
    has a durable claim or a local receipt: those are reconciled, never sent again."""
    found = {}
    for entry in records or []:
        ident = entry.get("identity") or {}
        if ident.get("edition_id") != edition or ident.get("placement") != "feed" or ident.get("segment_index") != 0:
            continue
        r = entry.get("result") or {}
        found[ident.get("platform")] = {"state": r.get("state") or "UNKNOWN", "job_id": r.get("job_id"),
                                        "request_id": r.get("request_id"),
                                        "slot": r.get("provider_scheduled_date") or r.get("scheduled_for"),
                                        "where": "durable claim"}
    for platform in V.PLATFORMS:
        if platform in found:
            continue
        info = read_json(receipts / ("upload-post-" + rest.digest(identity(edition, platform)) + ".json"))
        if isinstance(info, dict):
            found[platform] = {"state": info.get("state") or "UNKNOWN", "job_id": info.get("job_id"),
                               "request_id": info.get("request_id"),
                               "slot": info.get("scheduled_local") or info.get("scheduled_for"),
                               "where": "local receipt"}
    return found


# ---------------------------------------------------------------- outcomes

def provider_error(info: dict, err: str) -> str:
    resp = info.get("response") if isinstance(info, dict) else None
    msg = ""
    if isinstance(resp, dict):
        msg = str(resp.get("message") or resp.get("error") or resp.get("detail") or "")
    msg = msg or str((info or {}).get("error") or "")
    if not msg:
        # The helper's own refusal is one line starting BLOCKED; a tool's chatter may come with it.
        lines = [l for l in (err or "").strip().splitlines() if l.strip()]
        blocked = [l for l in lines if l.startswith("BLOCKED")]
        msg = blocked[-1] if blocked else (lines[-1] if lines else "no result")
    return " ".join(msg.split())[:160]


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
        return {"state": "SCHEDULED" if state == "SCHEDULED" else state, "job_id": info.get("job_id"),
                "request_id": info.get("request_id"), "slot": info.get("scheduled_local") or info.get("scheduled_for"),
                "ok": True}
    return {"state": "FAILED" if code == 2 else (state or "UNKNOWN"), "reason": provider_error(info, err),
            "request_id": info.get("request_id"), "ok": False}


def line(platform: str, o: dict) -> str:
    s = o["state"]
    if s in DONE or s == "DRY_RUN":
        ids = " ".join(f"{k}={o[k]}" for k in ("job_id", "request_id") if o.get(k))
        bits = [platform.ljust(9), s, ids, f"slot={o.get('slot')}" if o.get("slot") else "", o.get("note", "")]
        return " ".join(b for b in bits if b)
    return f"{platform.ljust(9)} {s} {o.get('reason', '')}".rstrip()


def summary(edition: str, folder: Path, results: dict, extra: list[str], code: int, dry: bool) -> str:
    head = f"velocity publish {edition}{' (dry run)' if dry else ''} {folder}"
    rows = [line(p, results[p]) for p in V.ORDER if p in results]
    owed = [p for p in V.ORDER if p in results and not results[p]["ok"]]
    tail = ["RESULT ok, every platform scheduled or legitimately skipped" if not code
            else "RESULT exit 1, still owed: " + (", ".join(owed) or "see above")]
    text = "\n".join([head, *rows, *extra, *tail])
    if len(text) > SUMMARY_MAX:
        rows = [r[:150] for r in rows]
        text = "\n".join([head, *rows, *[e[:160] for e in extra], *tail])[:SUMMARY_MAX]
    return text


# ---------------------------------------------------------------- the run

def publish(folder: Path, dry_run: bool = False, runner=run_cmd, records=None, reapprove_fn=reapprove) -> tuple[int, str]:
    folder = Path(folder)
    approved = read_json(folder / V.APPROVED)
    if not isinstance(approved, dict) or not approved.get("edition_id"):
        return 1, f"velocity publish {folder}\nFAILED approved.json is missing; run velocity.py approve first. Nothing uploaded."
    edition = approved["edition_id"]
    c = read_json(folder / CAPTIONS)
    problems = caption_problems(c)
    if not problems and c.get("edition_id") not in (None, edition):
        problems.append(f"{CAPTIONS} edition_id {c.get('edition_id')} is not approved.json's {edition}")
    if problems:
        return 1, f"velocity publish {edition} {folder}\nFAILED " + "\nFAILED ".join(problems) + "\nNothing uploaded."
    extra = []

    # 1 captions through check-copy, exactly as the agent ran it by hand
    story = (read_json(folder / "copy.json", {}) or {}).get("story")
    (folder / "copy_platforms.json").write_text(json.dumps(copy_doc(c, story), indent=1, ensure_ascii=False) + "\n")
    cmd = ["python3", VEL, "check-copy", folder / "copy_platforms.json", "--edition", edition]
    if c.get("story_major"):
        cmd += ["--major", str(c["story_major"])]
    code, out, err = runner(cmd)
    if code != 0:
        res = last_json(out) or {}
        bad = [f"{k}: {'; '.join(map(str, v))[:220]}" for k, v in res.items() if v] or [(err or out).strip()[-300:]]
        return 1, (f"velocity publish {edition} {folder}\nFAILED check-copy (rewrite captions.json, then run again)\n"
                   + "\n".join(bad))[:SUMMARY_MAX]

    # 2 the pin
    try:
        pin, pin_note, approved = ensure_pin(folder, c, edition, approved, reapprove_fn)
    except SystemExit as stop:
        return 1, f"velocity publish {edition} {folder}\nFAILED {stop}"
    # 3 manifests
    built = manifests(folder, c, edition, approved, pin, pin_note, music_credit(folder), facebook_source(folder))
    mdir, receipts = folder / "manifests", folder / "receipts"
    mdir.mkdir(exist_ok=True)
    receipts.mkdir(exist_ok=True)
    paths = {}
    for platform, m in built["manifests"].items():
        paths[platform] = mdir / f"{platform}.json"
        paths[platform].write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    results = {p: {"state": s, "reason": r, "ok": s == "SKIPPED" and bool(LEGIT_SKIP.match(r))}
               for p, (s, r) in built["skip"].items()}

    # 4 what already went (durable claims and receipts): reconciled, never sent again
    try:
        recs = records(edition) if callable(records) else (records if records is not None else durable(edition))
    except Exception as error:  # noqa: BLE001 - an unreadable state blocks the uploads, never guesses
        if not dry_run:
            return 1, (f"velocity publish {edition} {folder}\nFAILED durable social state unreadable "
                       f"({str(error)[:160]}); nothing uploaded, run again")
        recs = []
        extra.append("note: durable state unreadable in the dry run")
    have = claimed(edition, receipts, recs)
    for platform, h in have.items():
        if platform in paths:
            ok = h["state"] in DONE
            results[platform] = {"state": h["state"] if ok else "CLAIMED " + h["state"], "job_id": h.get("job_id"),
                                 "request_id": h.get("request_id"), "slot": h.get("slot"), "ok": ok,
                                 "note": "(already claimed)",
                                 "reason": f"already claimed ({h['where']}), outcome {h['state']}; reconcile "
                                           f"request {h.get('request_id') or h.get('job_id') or 'unknown'}, never resend"}
    todo = [p for p in V.ORDER if p in paths and p not in have]

    # 5 dry run every unclaimed manifest, Telegram first; any refusal stops before any upload
    dry = {}
    for platform in todo:
        dry[platform] = outcome(*runner(["python3", REST, "upload", "--manifest", paths[platform],
                                         "--receipt-dir", receipts, "--dry-run"]), dry=True)
    refused = [p for p, o in dry.items() if o["state"] == "FAILED"]
    if dry_run or refused:
        for p, o in dry.items():
            # Without --dry-run a passing dry run was still not sent, so it is still owed.
            results[p] = o if dry_run or o["state"] != "DRY_RUN" else {**o, "note": "(not sent)", "ok": False}
        if refused:
            extra.append("nothing uploaded: fix the refused copy or media, then run again")
        code = 0 if all(o["ok"] for o in results.values()) and not refused else 1
        return code, summary(edition, folder, results, extra, code, dry_run)

    # 6 upload, Telegram first, through the same helper and receipts
    for platform in todo:
        if dry[platform]["state"] == "SKIPPED":
            results[platform] = dry[platform]
            continue
        results[platform] = outcome(*runner(["python3", REST, "upload", "--manifest", paths[platform],
                                             "--receipt-dir", receipts]), dry=False)

    # 7 platform coverage, reported
    ccode, cout, cerr = runner(["python3", COVERAGE, "--hours", "24"])
    cov = last_json(cout)
    if isinstance(cov, dict):
        short = cov.get("short") or []
        extra.append(f"coverage: {cov.get('stories', '?')} stories in 24 h, {len(short)} short of a platform"
                     + (": " + "; ".join(f"{s.get('headline', '')[:50]} missing {','.join(s.get('missing') or [])}"
                                         for s in short[:2]) if short else ""))
    else:
        extra.append(f"coverage: not read (exit {ccode}) {(cerr or cout).strip()[-120:]}")
    code = 0 if all(results.get(p, {}).get("ok") for p in V.PLATFORMS) else 1
    return code, summary(edition, folder, results, extra, code, False)


# ---------------------------------------------------------------- self-test (no network)

DEEP = ("Austin just put an AI model on its permit desk. The city says the tool reads each site plan before "
        "a reviewer opens it and flags the missing pages that send most applications back. Builders in the "
        "city waited a median of 41 days for a first review this fall by the city's own dashboard.\n\n"
        "The model approves nothing. It sorts plans into complete and incomplete piles and writes a short list "
        "of what is missing, and a reviewer reads that list before the plan moves on. The city plans to publish "
        "how often reviewers overrule it.\n\n"
        "For a small builder a returned plan costs weeks and a resubmission fee. If the flags are right most of "
        "the time the first review gets shorter for everyone in the line. If they are wrong the line gets longer "
        "and nobody can see why, which is the harder problem for a city that sells the tool as a time saver to "
        "the people paying the fees.\n\nWhich number would you want the city to publish first? #Austin")


def _fixture(d: Path, edition: str, credit=True, still=False) -> Path:
    from PIL import Image
    f = d / "post"
    f.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1080, 1920), (40, 34, 60)).save(f / "scene-01-plate.png")
    Image.new("RGB", (1080, 1350), (60, 50, 80)).save(f / "hero.png")
    Image.new("RGB", (1080, 1920), (70, 60, 90)).save(f / "scene-01.png")
    for n in ("reel.mp4", "reel_facebook.mp4", "reel_pinterest.mp4"):
        (f / n).write_bytes(b"video " + n.encode())
    (f / "reel_facebook.mp4.music.json").write_text(json.dumps(
        {"video_sha256": sha256(f / "reel_facebook.mp4"), "source": "library" if credit else "lyria"}))
    (f / "reel_pinterest.mp4.music.json").write_text(json.dumps(
        {"video_sha256": sha256(f / "reel_pinterest.mp4"), "source": "none"}))
    lines = ["Music \u201cSneaky Snitch\u201d by Kevin MacLeod, incompetech.com",
             "Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0"] if credit else []
    (f / "reel.json").write_text("rendering...\n" + json.dumps({"music": {"source": "library" if credit else "lyria",
                                                                           "credit": lines}}) + "\n")
    (f / "copy.json").write_text(json.dumps({"edition_id": edition, "story": {
        "stakes": ["money", "local_fight"], "who": "Builders in Austin waiting on city permit reviews",
        "source_date": "2026-12-16"}}))
    files = {n: sha256(f / n) for n in ("reel.mp4", "reel_facebook.mp4", "reel_pinterest.mp4", "hero.png", "scene-01.png")}
    record = {"edition_id": edition, "reviewer": "velocity-reviewer", "files": files}
    if still:
        record["still"] = True
        (f / "fallback.json").write_text(json.dumps({"edition_id": edition, "rung": "still", "cause": "voice",
                                                     "reason": V.STILL_CAUSES["voice"] + ": the provider refused three times",
                                                     "photos": {"hero.png": files["hero.png"], "scene-01.png": files["scene-01.png"]}}))
    (f / "approved.json").write_text(json.dumps(record))
    page = next(iter(sorted((REPO / "docs" / "bills").glob("*/index.html"))), None)
    site = rest.BRAND_SITE + "bills/" + page.parent.name + "/" if page else None
    (f / CAPTIONS).write_text(json.dumps({
        "site_page": site, "sources_line": "Sources are the City of Austin permit dashboard and KUT.",
        "linkedin": DEEP, "facebook": DEEP.replace("#Austin", "").strip(),
        "instagram": ("Every site plan filed in Austin now goes past an AI model before a city reviewer opens it. "
                      "The tool flags the missing pages that send most applications back.\n\n"
                      "Builders waited a median of 41 days for a first review this fall. The city says a person "
                      "still makes every call and it will publish how often reviewers overrule the model."),
        "tiktok": "Austin's permit desk now reads every site plan with AI before a reviewer does.",
        "youtube": {"youtube_title": "Austin puts AI on its permit desk",
                    "youtube_description": "The city says the model flags missing pages before review."},
        "x": "Austin's permit desk now runs every site plan past an AI model before a reviewer opens it.",
        "bluesky": ("Austin now runs every site plan past an AI model before a person reviews it. Builders waited "
                    "a median of 41 days for a first review this fall."),
        "telegram": ("Austin puts AI on its permit desk\nThe model reads every site plan first and flags the "
                     "missing pages that send most applications back.\nA city reviewer still makes every call."),
        "pinterest": {"title": "Austin permit review uses AI to flag missing site plan pages",
                      "description": ("How Austin, Texas uses an AI model to check every site plan before a city "
                                      "reviewer opens it, and what the permit backlog means for builders and "
                                      "housing costs in Central Texas."),
                      "subtitle": "The permit desk"}}))
    return f


def self_test() -> int:
    fails = []

    def ok(label, cond, detail=""):
        print(("ok   " if cond else "FAIL ") + label + ("" if cond or not detail else f"  [{detail}]"))
        if not cond:
            fails.append(label)

    eid = "velocity-2026-12-18-1"
    allowed_keys = {"repository", "edition_id", "user", "platform", "placement", "segment_index", "media_type",
                    "media", "title", "options", "mentions", "site_page", "story_major", "operator_request"}

    def fake_approve(folder, edition, approved):
        new = dict(approved, files={**approved["files"], "pin.png": sha256(folder / "pin.png")})
        (folder / V.APPROVED).write_text(json.dumps(new))
        return new

    with tempfile.TemporaryDirectory() as tmp:
        f = _fixture(Path(tmp), eid)
        c = read_json(f / CAPTIONS)
        ok("the fixture captions pass the captions.json check", not caption_problems(c), caption_problems(c))
        ok("a caption missing is named", any("bluesky" in p for p in caption_problems({**c, "bluesky": ""})))
        seen = []
        cc, ct = check_captions(f, eid, runner=lambda cmd: seen.append(cmd) or (0, "{}", ""))
        ok("captions-only runs check-copy with the edition and needs no approval", cc == 0 and seen
           and "check-copy" in map(str, seen[0]) and eid in map(str, seen[0]), ct)
        cc2, ct2 = check_captions(f, eid, runner=lambda cmd: (1, '{"linkedin": ["too short"]}', ""))
        ok("captions-only reports a check-copy refusal", cc2 == 1 and "too short" in ct2, ct2)
        approved = read_json(f / V.APPROVED)
        pin, note, approved = ensure_pin(f, c, eid, approved, fake_approve)
        ok("the pin is built over scene-01-plate.png and added to approved.json",
           pin == f / "pin.png" and approved["files"].get("pin.png") == sha256(pin), note)
        calls = []
        pin2, note2, _ = ensure_pin(f, c, eid, approved, lambda *a: calls.append(a) or approved)
        ok("an existing pin that matches is kept, not rebuilt or re-approved", pin2 == pin and not calls, note2)
        built = manifests(f, c, eid, approved, pin, note, music_credit(f), facebook_source(f))
        ms, skip = built["manifests"], built["skip"]
        ok("one manifest per Texas platform, Threads never", set(ms) == set(V.PLATFORMS) and not skip, sorted(skip))
        ok("Telegram is first in the submit order", list(ms)[0] == "telegram")
        ok("every manifest uses only the helper's own fields",
           all(set(m) <= allowed_keys for m in ms.values()))
        opt_ok = all(set(m["options"]) <= (rest.NEW_OPTIONS[p] | {"first_comment"} if p in rest.NEW_PLATFORMS
                                           else rest.OPTIONS[m["media_type"]]) for p, m in ms.items())
        ok("every option is one the helper accepts for that platform and media", opt_ok)
        ok("no manifest carries its own scheduled_date",
           not any("scheduled_date" in json.dumps(m) for m in ms.values()))
        ok("the sources line is the first comment on LinkedIn, Facebook and YouTube only",
           all(ms[p]["options"].get("first_comment", "").startswith("Sources are") for p in COMMENT_PLATFORMS)
           and not any("first_comment" in ms[p]["options"] for p in ms if p not in COMMENT_PLATFORMS))
        ok("every manifest names the site page", all(m.get("site_page") == c["site_page"] for m in ms.values()))
        media_of = {p: Path(m["media"][0]["path"]).name for p, m in ms.items()}
        ok("reel.mp4 to LinkedIn, Instagram, TikTok, YouTube; reel_facebook.mp4 to Facebook",
           all(media_of[p] == "reel.mp4" for p in ("linkedin", "instagram", "tiktok", "youtube"))
           and media_of["facebook"] == "reel_facebook.mp4")
        ok("the hero to Telegram, X and Bluesky; the pin to Pinterest",
           all(media_of[p] == "hero.png" for p in ("telegram", "x", "bluesky")) and media_of["pinterest"] == "pin.png")
        ok("a library credit goes in the YouTube description and the Facebook caption",
           "Kevin MacLeod" in ms["youtube"]["options"]["youtube_description"] and "Kevin MacLeod" in ms["facebook"]["title"])
        ok("the library credit rides every video caption that plays it (Instagram, LinkedIn, TikTok too)",
           all("Kevin MacLeod" in ms[p]["title"] for p in ("linkedin", "instagram", "tiktok")))
        ok("no credit on a post that plays no music (X, Telegram, Bluesky)",
           not any("MacLeod" in json.dumps(ms[p]) for p in ("x", "telegram", "bluesky") if p in ms))
        hashes_ok = all(m["media"][0]["sha256"] == sha256(Path(m["media"][0]["path"])) for m in ms.values())
        ok("every media item carries its file's SHA-256", hashes_ok)
        doc = copy_doc(c, read_json(f / "copy.json")["story"])
        lane = V.lane_copy_check(doc, V.velocity_day(eid))
        ok("the check-copy document passes the lane's copy rules offline", not any(lane.values()),
           {k: v for k, v in lane.items() if v})

        # The helper's own build() takes every manifest (video checks stubbed: the fixture is not a film)
        boards = rest.pinterest_board_ids()
        with_board = json.loads(json.dumps(ms["pinterest"]))
        with_board["options"]["pinterest_board_id"] = rest.pinterest_route(with_board["title"],
                                                                         with_board["options"]["pinterest_description"])[0]
        saved = (rest.sound_and_motion, rest.video_cleared, rest.facebook_music_cleared)
        rest.sound_and_motion = lambda items: None
        rest.video_cleared = lambda path, platform: None
        try:
            refused = {}
            for p, m in {**ms, "pinterest": with_board}.items():
                try:
                    rest.build(m)
                except ValueError as error:
                    refused[p] = str(error)[:160]
            ok("upload_post_rest.build accepts every manifest (approved.json checked for real)",
               not refused and with_board["options"]["pinterest_board_id"] in boards, refused)
        finally:
            rest.sound_and_motion, rest.video_cleared, rest.facebook_music_cleared = saved

        # Lyria: no credit anywhere
        f2 = _fixture(Path(tmp) / "lyria", eid, credit=False)
        c2 = read_json(f2 / CAPTIONS)
        ms2 = manifests(f2, c2, eid, read_json(f2 / V.APPROVED), f2 / "reel_pinterest.mp4", "", music_credit(f2),
                        facebook_source(f2))["manifests"]
        ok("a Lyria beat is credited nowhere", not any("MacLeod" in json.dumps(m) for m in ms2.values()))

        # The pin cannot be built: the approved silent cut instead
        bad = dict(c2, pinterest=dict(c2["pinterest"], pin_title="word " * 60))
        pin3, note3, _ = ensure_pin(f2, bad, eid, read_json(f2 / V.APPROVED), fake_approve)
        ok("a pin that cannot be built falls back to the approved reel_pinterest.mp4",
           pin3 == f2 / "reel_pinterest.mp4" and "silent cut" in note3, note3)
        ms3 = manifests(f2, bad, eid, read_json(f2 / V.APPROVED), pin3, note3, [], "lyria")["manifests"]
        ok("the silent cut goes to Pinterest as a video", ms3["pinterest"]["media_type"] == "video")
        none = manifests(f2, dict(c2, site_page=None), eid, read_json(f2 / V.APPROVED), pin3, "", [], "lyria")
        ok("with no story page Pinterest is skipped and the rest still go",
           none["skip"].get("pinterest", ("",))[0] == "SKIPPED" and len(none["manifests"]) == len(V.PLATFORMS) - 1
           and "site_page" not in none["manifests"]["linkedin"])

        # Approved media changed after approval: the pin is never used to launder it
        (f2 / "reel.mp4").write_bytes(b"swapped after review")
        try:
            reapprove(f2, eid, read_json(f2 / V.APPROVED))
            ok("re-approval refuses media changed after review", False)
        except SystemExit as stop:
            ok("re-approval refuses media changed after review", "changed after approval" in str(stop))

        # The still rung: pictures on four platforms, YouTube waits
        f4 = _fixture(Path(tmp) / "still", eid, still=True)
        built4 = manifests(f4, read_json(f4 / CAPTIONS), eid, read_json(f4 / V.APPROVED), None, "pin refused", [], "library")
        ms4 = built4["manifests"]
        ok("a still post sends its reviewed pictures to Instagram, Facebook, TikTok and LinkedIn",
           all(ms4[p]["media_type"] == "photos" and len(ms4[p]["media"]) == 2 for p in V.STILL_PLATFORMS)
           and ms4["tiktok"]["options"].get("description"))
        ok("a still post's YouTube waits for the remade video, a legitimate skip",
           built4["skip"]["youtube"][0] == "SKIPPED" and LEGIT_SKIP.match(built4["skip"]["youtube"][1]))

        # The run, with a fake runner: claims are never resent, dry runs gate every upload
        f5 = _fixture(Path(tmp) / "run", eid)
        sent = []
        receipt_platform = "facebook"

        def runner_for(dry_fail=None, skip=None):
            def runner(cmd):
                cmd = [str(x) for x in cmd]
                if "check-copy" in cmd:
                    return 0, "{}", ""
                if str(COVERAGE) in cmd:
                    return 1, json.dumps({"stories": 4, "short": []}), ""
                platform = Path(cmd[cmd.index("--manifest") + 1]).stem
                if "--dry-run" in cmd:
                    if platform == dry_fail:
                        return 2, "", "BLOCKED: caption gate refused the x post. Rewrite that copy"
                    if skip and platform in skip:
                        return 4, json.dumps({"state": "SKIPPED", "skip_reason": skip[platform]}), ""
                    return 0, json.dumps({"state": "DRY_RUN", "scheduled_local": "Fri Dec 18, 9:00 AM Central"}), ""
                sent.append(platform)
                return 3, json.dumps({"state": "SCHEDULED", "job_id": "j-" + platform,
                                      "scheduled_local": "Fri Dec 18, 9:00 AM Central"}), ""
            return runner

        recs = [{"identity": identity(eid, "linkedin"), "result": {"state": "SCHEDULED", "job_id": "j-old",
                                                                   "scheduled_for": "2026-12-18T15:00:00Z"}}]
        receipts = f5 / "receipts"
        receipts.mkdir()
        (receipts / ("upload-post-" + rest.digest(identity(eid, receipt_platform)) + ".json")).write_text(
            json.dumps({"state": "SCHEDULED", "job_id": "j-fb", "scheduled_local": "Fri Dec 18, 10:00 AM Central"}))
        code, text = publish(f5, False, runner_for(), recs, fake_approve)
        ok("a platform with a durable claim or a receipt is never uploaded again",
           "linkedin" not in sent and receipt_platform not in sent and len(sent) == len(V.PLATFORMS) - 2, sent)
        ok("Telegram is the first upload", sent[:1] == ["telegram"], sent)
        ok("every platform scheduled or claimed: exit 0, summary under 1500 characters",
           code == 0 and len(text) <= SUMMARY_MAX and "already claimed" in text, text)
        sent.clear()
        code, text = publish(f5, False, runner_for(), recs + [{"identity": identity(eid, p), "result": {"state": "SCHEDULED"}}
                                                               for p in V.PLATFORMS], fake_approve)
        ok("a rerun after everything went sends nothing and exits 0", code == 0 and not sent, text)

        f6 = _fixture(Path(tmp) / "fail", eid)
        sent.clear()
        code, text = publish(f6, False, runner_for(dry_fail="x"), [], fake_approve)
        ok("one refused dry run uploads nothing and exits 1", code == 1 and not sent and "x" in text.split("owed:")[-1], text)
        sent.clear()
        code, text = publish(f6, True, runner_for(), [], fake_approve)
        ok("--dry-run uploads nothing and exits 0 when every dry run passes", code == 0 and not sent, text)

        f7 = _fixture(Path(tmp) / "skip", eid)
        sent.clear()
        code, text = publish(f7, False, runner_for(skip={"bluesky": "story rule: told on Bluesky Dec 15"}), [], fake_approve)
        ok("a seven day story rule skip on one platform is legitimate: exit 0", code == 0 and "bluesky" not in sent, text)
        sent.clear()
        f8 = _fixture(Path(tmp) / "xcount", eid)
        code, text = publish(f8, False, runner_for(skip={"x": "X count unreadable (schedule or history read failed)"}), [],
                             fake_approve)
        ok("an X post skipped on an unreadable count is still owed: exit 1", code == 1 and "owed: x" in text, text)

        ok("no approved.json: refused before anything", publish(Path(tmp) / "none", True, runner_for(), [])[0] == 1)
    print(f"{'FAILED' if fails else 'passed'}: {len(fails)} failure(s)")
    return 1 if fails else 0


# ---------------------------------------------------------------- wiring (velocity.py publish)

def add_parsers(sub) -> None:
    p = sub.add_parser("publish", help="build every platform's manifest from captions.json, check-copy, dry run "
                                       "them all, then upload each through upload_post_rest.py (Telegram first) "
                                       "and run platform coverage; safe to rerun")
    p.add_argument("folder", type=Path)
    p.add_argument("--dry-run", action="store_true", help="everything up to the uploads; sends nothing")
    p.add_argument("--captions-only", metavar="EDITION",
                   help="before approval: check captions.json's shape and run check-copy for this edition id; "
                        "needs no approved.json and sends nothing")


def check_captions(folder: Path, edition: str, runner=run_cmd) -> tuple[int, str]:
    """The post agent's own check before it hands back: captions.json shape plus check-copy. No approval
    is needed and nothing is built or sent, so the real publish after approval never needs the agent back."""
    folder = Path(folder)
    c = read_json(folder / CAPTIONS)
    problems = caption_problems(c)
    if problems:
        return 1, f"velocity captions {edition} {folder}\nFAILED " + "\nFAILED ".join(problems)
    story = (read_json(folder / "copy.json", {}) or {}).get("story")
    (folder / "copy_platforms.json").write_text(json.dumps(copy_doc(c, story), indent=1, ensure_ascii=False) + "\n")
    cmd = ["python3", VEL, "check-copy", folder / "copy_platforms.json", "--edition", edition]
    if c.get("story_major"):
        cmd += ["--major", str(c["story_major"])]
    code, out, err = runner(cmd)
    if code != 0:
        res = last_json(out) or {}
        bad = [f"{k}: {'; '.join(map(str, v))[:220]}" for k, v in res.items() if v] or [(err or out).strip()[-300:]]
        return 1, (f"velocity captions {edition} {folder}\nFAILED check-copy (rewrite captions.json, then run again)\n"
                   + "\n".join(bad))[:SUMMARY_MAX]
    return 0, f"velocity captions {edition} {folder}\nOK captions.json and check-copy; publish runs after approval"


def dispatch(a) -> int:
    if getattr(a, "captions_only", None):
        code, text = check_captions(a.folder, a.captions_only)
    else:
        code, text = publish(a.folder, a.dry_run)
    print(text)
    return code


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    add_parsers(sub)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.cmd:
        ap.print_help()
        return 2
    return dispatch(a)


if __name__ == "__main__":
    sys.exit(main())
