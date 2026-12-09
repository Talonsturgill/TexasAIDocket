#!/usr/bin/env python3
"""roundup.py — the weekly "What moved in Texas AI this week" post.

Owner, December 2nd, 2026: a weekly "what moved in AI this week" post for the brand, built into
the existing nightly run rather than a new automation, tuned for each platform, fully autonomous.

WHEN. The deck run dated a Friday fires on Thursday night in Central time, so its posts are
scheduled into Friday's slots. That run builds the roundup for the week ending that Friday
(Saturday to Friday, by run date). A Saturday or Sunday run builds it only when Friday's did not,
which the routine learns from the durable social state (no entry for the roundup's edition).

WHAT. Three to five moves from the record's own week, each tied to one record and one of that
record's own sources:
  * a docket item with a history line dated inside the week (admitted or moved),
  * an AI bill the Legislature's own history shows filed or moved inside the week,
  * a state agency AI purchase first seen inside the week (never the tracker's first baseline).
The routine picks the moves and writes the words. This script gathers the candidates, refuses a
spec that breaks the rules, and renders the cards. No fetch, no network.

THE RULES `check` ENFORCES, each of which can go red in the self-test:
  * every move names a record that exists and moved inside the week,
  * its source URL is one that record already cites,
  * every figure of two or more digits in its words appears in that record,
  * no two moves share a record,
  * no URL or domain in the words, and the owner's rules for anything published under their
    name: no em or en dash, no semicolon, no colon, never "pattern", never "it's not X, it's Y".

    roundup.py due --date 2026-12-04            exit 0 and the week as JSON when the run is a roundup day
    roundup.py inputs --date 2026-12-04 --out out/2026-12-04/weekly/inputs.json
    roundup.py check --date 2026-12-04 --spec out/2026-12-04/weekly/roundup.json
    roundup.py render --date 2026-12-04 --spec <spec> --out-dir out/2026-12-04/weekly/cards [--reel]
    roundup.py --self-test
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "bills"))

SITE = "https://texasaidocket.com"
FONTS = ROOT / "assets" / "fonts"
GRAIN = ROOT / "docs" / "grain.png"
LEGISLATURE_CONVENES = dt.date(2027, 1, 12)   # second Tuesday of January 2027, Gov't Code 301.001
MIN_MOVES, MAX_MOVES = 3, 5
LIMITS = {"kicker": 40, "headline": 90, "line": 190}
TITLE = "What moved in Texas AI this week"
BULK_DAY = 20   # a day that admitted more than this is a coverage sweep, flagged for the routine

# Site palette (docs/site.css, config/brand.yaml site_palette).
NIGHT, SURFACE, PANEL = (8, 6, 15), (15, 12, 28), (25, 21, 48)
INK, INK_BRIGHT, INK_MUTE = (228, 216, 195), (237, 230, 214), (201, 179, 147)
ACCENT, FLAG_BLUE, STAR, RULE = (224, 149, 106), (0, 32, 91), (255, 255, 255), (43, 36, 71)
W, H, SS = 1080, 1350, 2

BANNED = {"—": "em dash", "–": "en dash", ";": "semicolon", ":": "colon"}
NOT_THIS_THAT = re.compile(r"\b(?:it|this|that)(?:'|’)?s\s+not\b[^.!?\n]{0,80}?[,.]\s*(?:it|this|that)(?:'|’)?s\b"
                           r"|\b(?:it|this|that)\s+is\s+not\b[^.!?\n]{0,80}?[,.]\s*(?:it|this|that)\s+is\b", re.I)
DOMAIN = re.compile(r"(?:[a-z][a-z0-9+.-]*://|www\.)\S+|(?<![\w@.])(?:[a-z0-9-]+\.)+(?:com|org|gov|net|edu|us|io|ai|info)\b", re.I)
FIGURE = re.compile(r"\d[\d,]*(?:\.\d+)?")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# ---------------------------------------------------------------- the week

def week_for(day: dt.date) -> dict | None:
    """The roundup week a run date belongs to, or None when the run is not a roundup day."""
    if day.weekday() not in (4, 5, 6):          # Friday, Saturday, Sunday
        return None
    friday = day - dt.timedelta(days=day.weekday() - 4)
    start = friday - dt.timedelta(days=6)
    return {"edition_id": f"weekly-{friday.isoformat()}", "week_start": start.isoformat(),
            "week_end": friday.isoformat(), "catch_up": day != friday,
            "label": span_label(start, friday)}


def span_label(start: dt.date, end: dt.date) -> str:
    a = f"{MONTHS[start.month - 1]} {start.day}"
    b = f"{end.day}" if start.month == end.month else f"{MONTHS[end.month - 1]} {end.day}"
    return f"{a} to {b}, {end.year}"


def in_week(value: str | None, week: dict) -> bool:
    return isinstance(value, str) and week["week_start"] <= value[:10] <= week["week_end"]


# ---------------------------------------------------------------- the ledgers

def load_json(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def load_ledgers(root: Path = ROOT) -> dict:
    docket = load_json(root / "ledger" / "docket.json", {"items": []}).get("items", [])
    raw = load_json(root / "ledger" / "bills" / "tx.json", {}).get("bills") or {}
    bills = raw if isinstance(raw, dict) else {b["slug"]: b for b in raw}
    changes_path = root / "ledger" / "bills" / "changes.jsonl"
    changes = ([json.loads(l) for l in changes_path.read_text(encoding="utf-8").splitlines() if l.strip()]
               if changes_path.exists() else [])
    agency = load_json(root / "ledger" / "agencyai" / "records.json", {})
    decks = {}
    runs = root / "runs" / "carousel"
    if runs.is_dir():
        for d in sorted(runs.iterdir()):
            copy = d / "copy.json"
            if not copy.is_file():
                continue
            try:
                c = json.loads(copy.read_text(encoding="utf-8"))
                claims = load_json(d / "claims.json", {}).get("claims", [])
            except (OSError, ValueError):
                continue
            slides = c.get("slides") or {}
            rows = sorted(slides.values() if isinstance(slides, dict) else slides, key=lambda s: s.get("n", 0))
            ids = Counter(cl.get("item_id") for cl in claims if cl.get("item_id"))
            decks[d.name] = {"date": d.name, "kicker": rows[0].get("kicker", "") if rows else "",
                             "headline": rows[0].get("headline", "") if rows else "",
                             "item_ids": [i for i, _ in ids.most_common()]}
    return {"docket": {i["id"]: i for i in docket}, "bills": bills, "changes": changes,
            "agency": agency, "decks": decks}


def moved_bills(led: dict, week: dict) -> list[dict]:
    import moved
    days = (dt.date.fromisoformat(week["week_end"]) - dt.date.fromisoformat(week["week_start"])).days
    return moved.fresh(led["changes"], led["bills"], days, week["week_end"])


def docket_moves(item: dict, week: dict) -> list[dict]:
    """History lines dated inside the week, leaving out the re-verification sweeps (checked: true),
    which say the record still reads as it did rather than that anything moved."""
    return [h for h in item.get("history") or [] if in_week(h.get("date"), week) and not h.get("checked")]


def deck_items(led: dict, week: dict) -> set[str]:
    return {i for d, deck in led["decks"].items() if in_week(d, week) for i in deck["item_ids"][:1]}


def agency_new(led: dict, week: dict) -> list[dict]:
    baseline = led["agency"].get("baseline")
    return [r for r in led["agency"].get("records") or []
            if in_week(r.get("first_seen"), week) and r.get("first_seen") != baseline]


# ---------------------------------------------------------------- inputs for the routine

def inputs(led: dict, week: dict) -> dict:
    admitted_by_day = Counter()
    docket = []
    ours = deck_items(led, week)
    for item in led["docket"].values():
        moves = docket_moves(item, week)
        if not moves and item["id"] not in ours:
            continue
        hist = item.get("history") or []
        first = hist[0].get("date") if hist else None
        if in_week(first, week):
            admitted_by_day[first] += 1
        docket.append({
            "id": item["id"], "title": item.get("title"), "decider": (item.get("decider") or {}).get("name"),
            "topic": item.get("topic"), "status": item.get("status"),
            "counties": (item.get("geography") or {}).get("counties") or [],
            "kind": "admitted" if in_week(first, week) else ("moved" if moves else "covered"),
            "our_deck": item["id"] in ours,
            "moves": moves, "summary": item.get("summary"),
            "next_dates": [k for k in item.get("key_dates") or [] if (k.get("date") or "") > week["week_end"]][:3],
            "sources": [{"url": c.get("source_url"), "title": c.get("source_title"), "claim": c.get("text")}
                        for c in item.get("claims") or []],
            "page": f"{SITE}/item/{item['id']}/"})
    bulk = {d for d, n in admitted_by_day.items() if n > BULK_DAY}
    for row in docket:
        hist = led["docket"][row["id"]].get("history") or []
        row["bulk_sweep"] = row["kind"] == "admitted" and bool(hist) and hist[0].get("date") in bulk
    docket.sort(key=lambda r: (not r["our_deck"], r["kind"] != "moved", r["bulk_sweep"], r["id"]))
    upcoming = sorted(({"id": i["id"], "title": i.get("title"), **k}
                       for i in led["docket"].values() for k in i.get("key_dates") or []
                       if week["week_end"] < (k.get("date") or "") <= (dt.date.fromisoformat(week["week_end"]) + dt.timedelta(days=21)).isoformat()),
                      key=lambda r: r["date"])
    end = dt.date.fromisoformat(week["week_end"])
    return {
        **week,
        "decks": [d for k, d in sorted(led["decks"].items()) if in_week(k, week)],
        "docket": docket,
        "bills": moved_bills(led, week),
        "agency": [{"id": r["id"], "agency": r.get("agency"), "vendor": r.get("vendor"),
                    "title": r.get("title"), "description": r.get("description"), "amount": r.get("amount"),
                    "amount_label": r.get("amount_label"), "date": r.get("date"), "first_seen": r.get("first_seen"),
                    "url": r.get("url"), "page": f"{SITE}/agency-ai/{r['id']}/"} for r in agency_new(led, week)],
        "upcoming": upcoming[:12],
        "counts": {"docket_admitted": sum(admitted_by_day.values()), "admitted_by_day": dict(sorted(admitted_by_day.items())),
                   "bulk_sweep_days": sorted(bulk), "docket_moved": sum(1 for r in docket if r["kind"] == "moved"),
                   "bills_moved": len(moved_bills(led, week)),
                   "ai_bills_tracked": sum(1 for b in led["bills"].values() if (b.get("classification") or {}).get("ai"))},
        "legislature": ({"convenes": LEGISLATURE_CONVENES.isoformat(), "days_out": (LEGISLATURE_CONVENES - end).days}
                        if 0 < (LEGISLATURE_CONVENES - end).days <= 120 else None),
    }


# ---------------------------------------------------------------- the check

def copy_problems(label: str, text: str) -> list[str]:
    out = []
    for ch, name in BANNED.items():
        if ch in text:
            out.append(f"{label} contains a {name}")
    if re.search(r"\bpattern", text, re.I):
        out.append(f"{label} uses the word pattern")
    if NOT_THIS_THAT.search(text):
        out.append(f'{label} uses the "it\'s not X, it\'s Y" construction')
    if DOMAIN.search(text):
        out.append(f"{label} carries a link or domain")
    return out


def record_for(led: dict, source: dict, week: dict):
    """(record text haystack, allowed source urls, source name, page) or a refusal string."""
    kind, rid = source.get("kind"), source.get("id")
    if kind == "docket":
        item = led["docket"].get(rid)
        if item is None:
            return f"docket item {rid} is not in the record"
        if not docket_moves(item, week) and rid not in deck_items(led, week):
            return f"docket item {rid} did not move this week"
        urls = {}
        for c in item.get("claims") or []:
            if c.get("source_url"):
                urls.setdefault(c["source_url"], c.get("source_title") or "")   # the first, most general title
        return json.dumps(item, ensure_ascii=False), urls, f"{SITE}/item/{rid}/"
    if kind == "bill":
        bill = led["bills"].get(rid)
        if bill is None:
            return f"bill {rid} is not in the bill ledger"
        if rid not in {b["slug"] for b in moved_bills(led, week)}:
            return f"bill {rid} was not filed or moved this week"
        urls = {bill.get("official_url"): f"Texas Legislature Online, {bill.get('number')} bill history"}
        return json.dumps(bill, ensure_ascii=False), urls, f"{SITE}/bills/{rid}/"
    if kind == "agencyai":
        rec = next((r for r in agency_new(led, week) if r.get("id") == rid), None)
        if rec is None:
            return f"agency AI record {rid} was not first seen this week"
        name = "Texas DIR cooperative contract sales, Texas Open Data Portal"
        urls = {u: name for u in (rec.get("url"), rec.get("rows_url")) if u}
        return json.dumps(rec, ensure_ascii=False), urls, f"{SITE}/agency-ai/{rid}/"
    return f"unknown source kind {kind!r}"


def figures(text: str) -> list[str]:
    out = []
    for m in FIGURE.finditer(text):
        digits = m.group(0).replace(",", "").rstrip(".")
        if len(re.sub(r"\D", "", digits)) >= 2:
            out.append(digits)
    return out


def check(spec: dict, led: dict, week: dict) -> list[str]:
    problems = []
    if spec.get("edition_id") != week["edition_id"]:
        problems.append(f"edition_id must be {week['edition_id']}")
    moves = spec.get("moves")
    if not isinstance(moves, list) or not MIN_MOVES <= len(moves) <= MAX_MOVES:
        return problems + [f"a roundup carries {MIN_MOVES} to {MAX_MOVES} moves"]
    seen = set()
    for n, move in enumerate(moves, 1):
        tag = f"move {n}"
        if not isinstance(move, dict):
            problems.append(f"{tag} must be an object")
            continue
        for key, limit in LIMITS.items():
            value = move.get(key)
            if not isinstance(value, str) or not value.strip():
                problems.append(f"{tag} needs a {key}")
                continue
            if len(value) > limit:
                problems.append(f"{tag} {key} is over {limit} characters")
            problems += copy_problems(f"{tag} {key}", value)
        source = move.get("source") or {}
        key = (source.get("kind"), source.get("id"))
        if key in seen:
            problems.append(f"{tag} repeats the record of an earlier move")
        seen.add(key)
        found = record_for(led, source, week)
        if isinstance(found, str):
            problems.append(f"{tag}: {found}")
            continue
        haystack, urls, _ = found
        if move.get("source_url") not in urls:
            problems.append(f"{tag} source_url is not a source this record cites")
        plain = haystack.replace(",", "")
        words = " ".join(str(move.get(k, "")) for k in LIMITS)
        for fig in figures(words):
            if fig not in plain:
                problems.append(f"{tag} figure {fig} does not appear in its record")
    return problems


def resolved(spec: dict, led: dict, week: dict) -> list[dict]:
    """The moves with their source name and site page, for the cards and the copy."""
    out = []
    for move in spec["moves"]:
        haystack, urls, page = record_for(led, move["source"], week)
        name = urls.get(move["source_url"]) or ""
        name = re.sub(r"\s*[—–;:]\s*", ", ", name).strip(" ,")
        if len(name) > 90:
            name = name[:90].rsplit(" ", 1)[0]
        out.append({**move, "source_name": name, "page": page})
    return out


# ---------------------------------------------------------------- the cards

def font(name: str, size: float, weight: int | None = None, opsz: int | None = None):
    from PIL import ImageFont
    face = ImageFont.truetype(str(FONTS / name), round(size * SS), layout_engine=ImageFont.Layout.BASIC)
    if name.endswith("-Var.ttf"):
        want = {b"Weight": weight or 500, b"Optical Size": opsz or 72, b"Softness": 0, b"Wonky": 0}
        face.set_variation_by_axes([want.get(a["name"], a["default"]) for a in face.get_variation_axes()])
    return face


def wrap(draw, text: str, face, width: float) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=face) <= width * SS or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def fit(draw, text, name, sizes, width, max_lines, weight=None, opsz=None):
    for size in sizes:
        face = font(name, size, weight, opsz)
        lines = wrap(draw, text, face, width)
        if len(lines) <= max_lines:
            return face, lines, size
    return face, lines[:max_lines], size


def star(draw, cx, cy, r, fill):
    import math
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.382
        pts.append(((cx + rr * math.cos(a)) * SS, (cy + rr * math.sin(a)) * SS))
    draw.polygon(pts, fill=fill)


def canvas():
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W * SS, H * SS), NIGHT)
    draw = ImageDraw.Draw(img)
    for y in range(0, H * SS, 8):   # a quiet fall from surface to night
        t = y / (H * SS)
        c = tuple(round(SURFACE[i] + (NIGHT[i] - SURFACE[i]) * t) for i in range(3))
        draw.rectangle([0, y, W * SS, y + 8], fill=c)
    draw.rectangle([0, 0, 112 * SS, H * SS], fill=FLAG_BLUE)
    star(draw, 56, 118, 34, STAR)
    return img, draw


def footer(draw, page: str | None):
    mono = font("JetBrainsMono-Bold.ttf", 22)
    draw.line([(176 * SS, 1238 * SS), (1004 * SS, 1238 * SS)], fill=RULE, width=2 * SS)
    draw.text((176 * SS, 1290 * SS), "TEXAS AI DOCKET", font=mono, fill=INK_BRIGHT, anchor="ls")
    if page:
        draw.text((1004 * SS, 1290 * SS), page, font=mono, fill=INK_MUTE, anchor="rs")


def finish(img, path: Path):
    from PIL import Image
    out = img.resize((W, H), Image.Resampling.LANCZOS)
    if GRAIN.is_file():
        grain = Image.open(GRAIN).convert("RGB")
        tiled = Image.new("RGB", (W, H))
        for x in range(0, W, grain.width):
            for y in range(0, H, grain.height):
                tiled.paste(grain, (x, y))
        out = Image.blend(out, tiled, 0.035)
    out.save(path, "PNG", optimize=True)


def spaced(text: str) -> str:
    return " ".join(text.upper())


def cover_card(moves, week, path: Path):
    img, draw = canvas()
    x, right = 176, 1004
    draw.text((x * SS, 150 * SS), "THE WEEK IN TEXAS AI", font=font("JetBrainsMono-Bold.ttf", 25), fill=ACCENT, anchor="ls")
    draw.text((x * SS, 192 * SS), week["label"], font=font("Manrope-Var.ttf", 27, 500), fill=INK_MUTE, anchor="ls")
    face, lines, size = fit(draw, TITLE, "Fraunces-Var.ttf", (82, 76, 70), right - x, 2, 750, 144)
    y = 290
    for line in lines:
        draw.text((x * SS, y * SS), line, font=face, fill=INK_BRIGHT, anchor="ls")
        y += size * 1.08
    y += 26
    draw.line([(x * SS, y * SS), (right * SS, y * SS)], fill=RULE, width=2 * SS)
    y += 34
    room = 1206 - y
    for sizes in ((34, 13, 30), (31, 12, 27), (28, 11, 25), (26, 10, 23)):
        head, kick, gap = sizes
        hf, kf = font("Manrope-Var.ttf", head, 650), font("JetBrainsMono-Bold.ttf", kick + 7)
        blocks = [wrap(draw, m["headline"], hf, right - x - 76)[:3] for m in moves]
        need = sum(len(b) * head * 1.22 + kick + 30 + gap for b in blocks)
        if need <= room:
            break
    num = font("Fraunces-Var.ttf", head + 12, 800, 72)
    for i, (m, block) in enumerate(zip(moves, blocks), 1):
        draw.text((x * SS, (y + kick + 8) * SS), m["kicker"].upper(), font=kf, fill=INK_MUTE, anchor="ls")
        y += kick + 30
        draw.text((x * SS, (y + head * 0.9) * SS), str(i), font=num, fill=ACCENT, anchor="ls")
        for line in block:
            draw.text(((x + 76) * SS, (y + head * 0.9) * SS), line, font=hf, fill=INK, anchor="ls")
            y += head * 1.22
        y += gap
    footer(draw, f"1 / {len(moves) + 2}")
    finish(img, path)


def move_card(n, total, move, path: Path):
    img, draw = canvas()
    x, right = 176, 1004
    draw.text((x * SS, 250 * SS), f"{n:02d}", font=font("Fraunces-Var.ttf", 150, 800, 144), fill=ACCENT, anchor="ls")
    draw.text((x * SS, 330 * SS), move["kicker"].upper(), font=font("JetBrainsMono-Bold.ttf", 26), fill=ACCENT, anchor="ls")
    face, lines, size = fit(draw, move["headline"], "Fraunces-Var.ttf", (72, 66, 60, 54), right - x, 4, 700, 96)
    y = 420
    for line in lines:
        draw.text((x * SS, y * SS), line, font=face, fill=INK_BRIGHT, anchor="ls")
        y += size * 1.12
    y += 40
    bface, blines, bsize = fit(draw, move["line"], "Manrope-Var.ttf", (38, 35, 32, 30), right - x, 7, 450)
    for line in blines:
        draw.text((x * SS, y * SS), line, font=bface, fill=INK, anchor="ls")
        y += bsize * 1.38
    sface = font("Manrope-Var.ttf", 24, 500)
    slines = wrap(draw, move["source_name"], sface, right - x)[:2]
    sy = 1200 - 32 * len(slines)
    draw.text((x * SS, (sy - 14) * SS), "SOURCE", font=font("JetBrainsMono-Bold.ttf", 20), fill=INK_MUTE, anchor="ls")
    for line in slines:
        sy += 32
        draw.text((x * SS, sy * SS), line, font=sface, fill=INK_MUTE, anchor="ls")
    footer(draw, f"{n + 1} / {total}")
    finish(img, path)


def end_card(total, week, legislature, path: Path):
    img, draw = canvas()
    x, right = 176, 1004
    face, lines, size = fit(draw, "Every decision, sourced.", "Fraunces-Var.ttf", (84, 76), right - x, 2, 750, 144)
    y = 330
    for line in lines:
        draw.text((x * SS, y * SS), line, font=face, fill=INK_BRIGHT, anchor="ls")
        y += size * 1.1
    y += 30
    body = font("Manrope-Var.ttf", 36, 450)
    for line in wrap(draw, "Who decided, by when, and whether Texans still have a way in. The full record, every deadline and the AI bill tracker are on the Texas AI Docket.", body, right - x):
        draw.text((x * SS, y * SS), line, font=body, fill=INK, anchor="ls")
        y += 50
    if legislature:
        top = 840
        draw.rounded_rectangle([x * SS, top * SS, right * SS, (top + 250) * SS], radius=18 * SS, fill=PANEL)
        draw.text(((x + 40) * SS, (top + 70) * SS), "THE LEGISLATURE CONVENES JANUARY 12TH",
                  font=font("JetBrainsMono-Bold.ttf", 23), fill=ACCENT, anchor="ls")
        days = legislature["days_out"]
        draw.text(((x + 40) * SS, (top + 200) * SS), f"{days} days", font=font("Fraunces-Var.ttf", 104, 800, 144),
                  fill=INK_BRIGHT, anchor="ls")
    footer(draw, f"{total} / {total}")
    finish(img, path)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render(spec: dict, led: dict, week: dict, out_dir: Path, reel: bool = False, plates_dir: Path | None = None,
           mix: dict | None = None, room_plan: Path | None = None) -> dict:
    from PIL import Image
    out_dir.mkdir(parents=True, exist_ok=True)
    moves = resolved(spec, led, week)
    total = len(moves) + 2
    legislature = inputs_legislature(week)
    cards = [out_dir / f"card-{i:02d}.png" for i in range(1, total + 1)]
    cover_card(moves, week, cards[0])
    for n, (move, path) in enumerate(zip(moves, cards[1:-1]), 1):
        move_card(n, total, move, path)
    end_card(total, week, legislature, cards[-1])
    jpgs = []
    for c in cards:
        j = c.with_suffix(".jpg")
        Image.open(c).convert("RGB").save(j, "JPEG", quality=92, optimize=True)
        jpgs.append(j)
    pdf = out_dir / "roundup.pdf"
    first, *rest = [Image.open(j).convert("RGB") for j in jpgs]
    first.save(pdf, "PDF", save_all=True, append_images=rest, resolution=144)
    copy = {"slides": [{"n": 1, "kicker": "The week in Texas AI",
                        "headline": TITLE + ". " + " ".join(m["headline"] for m in moves)}]
            + [{"n": i + 2, "kicker": m["kicker"], "headline": m["headline"] + " " + m["line"]} for i, m in enumerate(moves)]
            + [{"n": total, "kicker": "", "headline": "Every decision, sourced. The full record is on the Texas AI Docket."}]}
    (out_dir / "copy.json").write_text(json.dumps(copy, indent=1), encoding="utf-8")
    (out_dir / "accent.json").write_text(json.dumps({"hex": "#E0956A"}), encoding="utf-8")
    result = {"edition_id": week["edition_id"], "week": week["label"],
              "cards": [{"path": str(j), "sha256": sha(j)} for j in jpgs],
              "pdf": {"path": str(pdf), "sha256": sha(pdf)},
              "moves": [{"kicker": m["kicker"], "headline": m["headline"], "source": m["source"],
                         "source_url": m["source_url"], "page": m["page"]} for m in moves],
              "legislature": legislature}
    if reel:
        import deck_reel
        day = dt.date.fromisoformat(week["week_end"])
        # The sound and motion check (owner, December 9th, 2026) refuses a Reel of still cards. Its fix
        # path: each card's art drawn as a rigged scene (`card-NN.html` with window.txMotion), rendered
        # moving by scripts/carousel/motion_plates.py into `--plates-dir`, the words set over it from
        # copy.json; `--fix fix.json` carries scripts/video_fix.py's mix. The facts go to
        # roundup_reel.json for `video_fix.py check --facts`.
        facts = deck_reel.build(cards, out_dir / "roundup_reel.mp4", out_dir / "copy.json", plates_dir, day,
                                lane="roundup", mix=mix, room_plan=room_plan)
        (out_dir / "roundup_reel.json").write_text(json.dumps(facts) + "\n", encoding="utf-8")
        result["reel"] = {"path": facts["path"], "sha256": sha(Path(facts["path"])), "seconds": facts["seconds"],
                          "mode": facts["mode"], "audio": facts["audio"], "music": facts["music"],
                          "voice": {k: v for k, v in facts.get("voice", {}).items() if k != "lines"},
                          "facebook": facts.get("facebook")}
    (out_dir / "render.json").write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    return result


def inputs_legislature(week: dict):
    end = dt.date.fromisoformat(week["week_end"])
    days = (LEGISLATURE_CONVENES - end).days
    return {"convenes": LEGISLATURE_CONVENES.isoformat(), "days_out": days} if 0 < days <= 120 else None


# ---------------------------------------------------------------- self-test

def self_test() -> int:
    fails = 0

    def expect(name, cond):
        nonlocal fails
        if not cond:
            print(f"FAIL {name}")
            fails += 1

    expect("Thursday is not a roundup day", week_for(dt.date(2026, 12, 3)) is None)
    fri = week_for(dt.date(2026, 12, 4))
    expect("Friday builds the week ending that Friday", fri and fri["edition_id"] == "weekly-2026-12-04"
           and fri["week_start"] == "2026-11-28" and not fri["catch_up"])
    sun = week_for(dt.date(2026, 12, 6))
    expect("Sunday catches up the same week", sun and sun["edition_id"] == "weekly-2026-12-04" and sun["catch_up"])
    expect("the label crosses months", fri["label"] == "Nov 28 to 4, 2026" or fri["label"] == "Nov 28 to Dec 4, 2026")

    led = {
        "docket": {
            "tx-1": {"id": "tx-1", "title": "Denton adopts a data center moratorium", "summary": "Adopted 6 to 0 for 180 days.",
                     "history": [{"date": "2026-11-01", "note": "admitted"}, {"date": "2026-12-01", "note": "adopted 6 to 0"}],
                     "claims": [{"source_url": "https://denton.example/legistar", "source_title": "City of Denton: Legistar"}]},
            "tx-2": {"id": "tx-2", "title": "Old item", "summary": "Nothing new, $4,500,000.",
                     "history": [{"date": "2026-10-01", "note": "admitted"},
                                 {"date": "2026-12-01", "note": "still reads as cited", "checked": True}],
                     "claims": [{"source_url": "https://old.example/x", "source_title": "Old"}]},
            "tx-3": {"id": "tx-3", "title": "PUCT takes comment on large loads", "summary": "Comments close December 20th, 2026, 75 megawatts.",
                     "history": [{"date": "2026-12-02", "note": "admitted"}],
                     "claims": [{"source_url": "https://puc.example/58000", "source_title": "PUCT Project 58000"}]},
        },
        "bills": {"hb-9": {"number": "HB 9", "slug": "hb-9", "caption": "Relating to artificial intelligence in 2027.",
                           "official_url": "https://capitol.example/HB9", "classification": {"ai": True, "tier": "core"},
                           "last_action": {"date": "2026-12-01", "action": "Filed"}}},
        "changes": [{"date": "2026-11-30", "slug": "hb-0", "moved": ["filed"], "last_action": {"date": "2026-11-09"}},
                    {"date": "2026-12-01", "slug": "hb-9", "moved": ["filed"], "last_action": {"date": "2026-12-01"}}],
        "agency": {"baseline": "2026-11-20", "records": [{"id": "dir-1", "agency": "TxDOT", "first_seen": "2026-12-02",
                                                          "amount": 228622.4, "url": "https://data.example/d", "rows_url": "https://data.example/r"}]},
        "decks": {},
    }
    good = {"edition_id": "weekly-2026-12-04", "moves": [
        {"kicker": "Denton", "headline": "Council adopts a data center moratorium 6 to 0",
         "line": "The pause runs 180 days while the city writes its rules.",
         "source": {"kind": "docket", "id": "tx-1"}, "source_url": "https://denton.example/legistar"},
        {"kicker": "PUCT", "headline": "Comments on large loads close December 20th",
         "line": "Anyone may file, and the 75 megawatt line is in play.",
         "source": {"kind": "docket", "id": "tx-3"}, "source_url": "https://puc.example/58000"},
        {"kicker": "Legislature", "headline": "HB 9 filed on artificial intelligence",
         "line": "Filed for the 2027 session.", "source": {"kind": "bill", "id": "hb-9"},
         "source_url": "https://capitol.example/HB9"},
    ]}
    expect("a good spec passes", check(good, led, fri) == [])

    def broken(**change):
        spec = json.loads(json.dumps(good))
        i, key, value = change["at"]
        if key == "moves":
            spec["moves"] = value
        else:
            spec["moves"][i][key] = value
        return check(spec, led, fri)

    expect("an invented figure goes red", any("figure 240" in p for p in broken(at=(0, "line", "The pause runs 240 days."))))
    expect("a source the record does not cite goes red", any("source_url" in p for p in broken(at=(0, "source_url", "https://elsewhere.example/"))))
    expect("an item that did not move this week goes red",
           any("did not move" in p for p in broken(at=(0, "source", {"kind": "docket", "id": "tx-2"}))))
    expect("a colon goes red", any("colon" in p for p in broken(at=(0, "headline", "Denton: a pause"))))
    expect("an em dash goes red", any("em dash" in p for p in broken(at=(0, "line", "A pause — for now."))))
    expect("a domain goes red", any("domain" in p for p in broken(at=(0, "line", "Read it on texasaidocket.com today."))))
    expect("the word pattern goes red", any("pattern" in p for p in broken(at=(0, "line", "A familiar pattern in Texas."))))
    expect("it's not X, it's Y goes red", any("construction" in p for p in broken(at=(0, "line", "It's not a ban, it's a pause."))))
    expect("too few moves go red", any("3 to 5" in p for p in broken(at=(0, "moves", good["moves"][:2]))))
    expect("a repeated record goes red", any("repeats" in p for p in broken(at=(0, "moves", good["moves"] + [good["moves"][0]]))))
    expect("a bill that did not move goes red",
           any("not in the bill ledger" in p or "not filed" in p for p in broken(at=(2, "source", {"kind": "bill", "id": "hb-0"}))))
    expect("an agency find from this week passes", check({"edition_id": "weekly-2026-12-04", "moves": good["moves"] + [
        {"kicker": "TxDOT", "headline": "TxDOT buys AI software for $228,622",
         "line": "A new state AI purchase.", "source": {"kind": "agencyai", "id": "dir-1"},
         "source_url": "https://data.example/d"}]}, led, fri) == [])
    expect("a wrong edition goes red", any("edition_id" in p for p in check(dict(good, edition_id="weekly-2026-11-27"), led, fri)))

    got = inputs(led, fri)
    expect("inputs carry the week's moved and admitted items, not the old one",
           {r["id"] for r in got["docket"]} == {"tx-1", "tx-3"})
    expect("inputs carry the bill filed this week, not the baseline back catalogue",
           [b["slug"] for b in got["bills"]] == ["hb-9"])
    expect("inputs count the Legislature countdown", got["legislature"]["days_out"] == 39)

    with tempfile.TemporaryDirectory() as tmp:
        out = render(good, led, fri, Path(tmp))
        from PIL import Image
        sizes = {Image.open(c["path"]).size for c in out["cards"]}
        expect("render makes a cover, one card per move and an end card", len(out["cards"]) == 5)
        expect("every card is 1080 by 1350", sizes == {(W, H)})
        expect("render makes the LinkedIn PDF", Path(out["pdf"]["path"]).stat().st_size > 10_000)
        expect("source names lose their colon", ":" not in out["moves"][0]["source"]["kind"] and
               resolved(good, led, fri)[0]["source_name"] == "City of Denton, Legistar")
    print(f"roundup self-test: {'ok' if not fails else f'{fails} failure(s)'}")
    return 1 if fails else 0


# ---------------------------------------------------------------- cli

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", nargs="?", choices=["due", "inputs", "check", "render"])
    ap.add_argument("--date", help="the run date, YYYY-MM-DD")
    ap.add_argument("--spec", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--out-dir", type=Path)
    ap.add_argument("--reel", action="store_true", help="also render the roundup Reel with deck_reel.py")
    ap.add_argument("--plates-dir", type=Path, help="the cards' moving plates from motion_plates.py (card-NN-plate.mp4)")
    ap.add_argument("--fix", type=Path, help="video_fix.py's fix.json: the mix the remake uses")
    ap.add_argument("--plan", type=Path, help="the director's room plan approved for the roundup Reel")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.command or not a.date:
        ap.error("a command and --date are required")
    week = week_for(dt.date.fromisoformat(a.date))
    if a.command == "due":
        print(json.dumps(week or {"due": False, "reason": "the roundup is built on Friday runs, with Saturday and Sunday as catch up"}))
        return 0 if week else 1
    if week is None:
        print(f"roundup: {a.date} is not a roundup day", file=sys.stderr)
        return 2
    led = load_ledgers()
    if a.command == "inputs":
        doc = inputs(led, week)
        text = json.dumps(doc, indent=1, ensure_ascii=False)
        if a.out:
            a.out.parent.mkdir(parents=True, exist_ok=True)
            a.out.write_text(text, encoding="utf-8")
            c = doc["counts"]
            print(json.dumps({"edition_id": week["edition_id"], "week": week["label"], "decks": len(doc["decks"]),
                              "docket_candidates": len(doc["docket"]), "bills_moved": c["bills_moved"],
                              "agency_new": len(doc["agency"]), "bulk_sweep_days": c["bulk_sweep_days"],
                              "out": str(a.out)}))
        else:
            print(text)
        return 0
    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    problems = check(spec, led, week)
    if a.command == "check" or problems:
        print(json.dumps({"ok": not problems, "problems": problems}, indent=1))
        return 1 if problems else 0
    out = render(spec, led, week, a.out_dir, a.reel, a.plates_dir,
                 json.loads(a.fix.read_text()).get("mix") if a.fix else None, a.plan)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
