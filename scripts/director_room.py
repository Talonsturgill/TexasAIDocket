#!/usr/bin/env python3
"""The director's room: no Texas video renders until its scene plan survives the room.

Owner, December 8th, 2026, on a voice call, watching the Texas videos: "you just, like, have
characters sliding on screen that are completely irrelevant to the words being said... It's like
you're trying to smash assets into the story instead of integrating them... make sure that all of
our output goes through, like, an actual, like, producers and directors room where it actually
gets planned out. Step by step, scene by scene, and actually critiqued. Like a debate room, like a
moderator's room, like a director's cut room, like where adversarial argument can happen." The
same evening: "I need you to study what makes good video." The study is knowledge/shared/video/PLAYBOOK.md,
and this file holds every plan to it.

The plan is the playbook's scene plan (section 5): a proposition, a payoff frame, a hook question,
a protagonist, five to eight beats linked by BUT or THEREFORE, every voice line with its shots, and
every shot with the action that peaks on the line's accent word, the characters that act on named
words, the props and labels that carry named words, a motivated camera, what carries into the next
cut, and every sound with a reason. The room (section 4) is recorded in the plan under `room`.
Round by round: the independent notes of the naive viewer, critic A (the swipe-away viewer),
critic B (craft) and the fact checker, each citing a time or plan field and a rubric item; the
director's answer to every note (accept, reject or counter, with a reason when not accepted); the
judge's yes/no scoring against section 8; and the moderator's end. The agents are in
.claude/agents/ and the steps in knowledge/shared/video/ROOM.md.

The code cannot argue. It refuses every plan in which a playbook hard fail can be read off the
plan, every room that did not run the way section 4 says, and every plan edited after the
moderator sealed it. The room has five rounds (owner, December 9th, 2026: review loops are hard
capped at five rounds and by round five the best cut ships, with no option for failure or holding it
back). A plan the judge passes ships on that round. At round five the moderator ends the room at the
cap and releases the best-scoring round's plan, every judge hard fail of that round fixed on it and
recorded, and the seal says `release: round_cap`. There is no sixth round. Renderers call `require()`. After the render, scripts/video_gate.py checks the
cut against the sealed plan and the beats `timing()` returns.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent / "shared"))
PLAYBOOK_PATHS = [HERE.parents[1] / "knowledge" / "shared" / "video" / "PLAYBOOK.md"]
# Playbook section 5: verbs that describe a picture instead of an action.
BANNED_VERB_STARTS = ("appear", "is shown", "shown", "stand", "slide in", "slides in", "slid in", "is present",
                      "present", "idle", "sit there", "sits there", "float", "drift", "hover", "is visible",
                      "is on screen", "waits", "wait")
ENTRANCES = {"E1", "E2", "E3", "E4", "E5", "E6"}
LINKS = {"BUT", "THEREFORE"}
ROLES = ("naive_viewer", "critic_a", "critic_b", "fact_checker")
MAX_ROUNDS = 5
# The velocity lane runs its own routine (prompts/velocity_routine.md, owner, December 10th, 2026: "The
# room is capped at three rounds"). Its first run, December 11th, 2026, was held to this file's round
# five cap while the routine stopped at three, so no velocity plan could ever be released at the cap and
# all three posts fell back to stills. A velocity plan (film_id `velocity-...`) is now capped at three:
# at round three the best round ships with its hard fails fixed, exactly as round five does elsewhere.
LANE_MAX_ROUNDS = {"velocity": 3}
SCORE_BAR = 85


def lane_of(plan: dict) -> str:
    lane = str(plan.get("lane") or "").strip().lower()
    if lane:
        return lane
    return "velocity" if str(plan.get("film_id") or "").startswith("velocity-") else "film"


def max_rounds(plan: dict) -> int:
    return LANE_MAX_ROUNDS.get(lane_of(plan), MAX_ROUNDS)
P2_HARD_S = 0.5
POSE_TOL_S = 2 / 30
STOP = set("""a an the and or but of to in on at for with by from as is are was were be been it its this that
these those their there then than so if into over under about after before up down out off not no""".split())


def norm(s: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+(?:'[a-z]+)?", (s or "").lower().replace("’", "'")))


def has_phrase(text: str, phrase: str) -> bool:
    p = norm(phrase)
    return bool(p) and f" {p} " in f" {norm(text)} "


def content(s: str) -> set[str]:
    return {w for w in norm(s).split() if w not in STOP and len(w) > 2}


def verb_banned(v: str) -> bool:
    v = norm(v)
    return not v or any(v == b or v.startswith(b + " ") or v.startswith(b + "s ") or v == b + "s"
                        for b in BANNED_VERB_STARTS)


def canonical(plan: dict) -> bytes:
    p = json.loads(json.dumps(plan))
    (p.get("room") or {}).pop("approval", None)
    return json.dumps(p, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def plan_sha(plan: dict) -> str:
    return hashlib.sha256(canonical(plan)).hexdigest()


def playbook() -> tuple[Path | None, str | None]:
    env = os.environ.get("VIDEO_PLAYBOOK")
    for p in ([Path(env)] if env else []) + PLAYBOOK_PATHS:
        if p.is_file():
            return p, hashlib.sha256(p.read_bytes()).hexdigest()
    return None, None


def lines_of(plan: dict) -> list[dict]:
    return [ln for b in plan.get("beats") or [] for ln in b.get("lines") or []]


def shots_of(plan: dict) -> list[dict]:
    return [sh for ln in lines_of(plan) for sh in ln.get("shots") or []]


TEXAS_STANDARD_PATHS = [HERE.parents[2] / "TexasAIDispatch" / "knowledge" / "craft" / "TEXAS_STANDARD.md"]


def checklist() -> list[str]:
    """What the generator plans against before the room ever sees it: every hard fail of the playbook's
    section 8, each with its rule text from sections 6 and 7, the bar, and section 3 of the sister
    brand's Texas standard (what the judges keep finding) when a checkout of it is at hand. The judge
    scores the same list, so a first plan built to it can clear the bar on round one."""
    pb, _ = playbook()
    if not pb:
        return ["no playbook found: read knowledge/shared/video/PLAYBOOK.md section 8"]
    text = pb.read_text(encoding="utf-8")
    hard = re.search(r"### Hard fails\s+Any one blocks\.\s*(.+?)\n", text)
    ids = re.findall(r"\b([A-Z]\d+)\b", hard.group(1)) if hard else []
    dm = re.search(r"detector items ([\d,\s]+(?:and\s+\d+)?)", hard.group(1)) if hard else None
    detector = [int(n) for n in re.findall(r"\d+", dm.group(1))] if dm else []
    rows = {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| ([A-Z]\d+) \| ([^|]+)\|", text, re.M)}
    det = {int(m.group(1)): (m.group(2).strip(), m.group(3).strip())
           for m in re.finditer(r"^\| (\d+) \| ([^|]+)\| ([^|]+)\|", text, re.M)}
    out = [f"Bar: zero hard fails and {SCORE_BAR} of 100 or more, the judge's own scoring "
           f"({pb.relative_to(HERE.parents[1]) if HERE.parents[1] in pb.parents else pb}, section 8)."]
    out += [f"HARD {i}: {rows.get(i, 'see the playbook')}" for i in ids]
    out += [f"HARD slideshow detector {n}: {det[n][0]} (measured: {det[n][1]})" for n in detector if n in det]
    out.append("HARD: any open fact flag")
    env = os.environ.get("TEXAS_STANDARD")
    for path in ([Path(env)] if env else []) + TEXAS_STANDARD_PATHS:
        if path.is_file():
            body = path.read_text(encoding="utf-8")
            m = re.search(r"^## 3\..*?(?=^## 4\.|\Z)", body, re.M | re.S)
            if m:
                out.append(f"TEXAS STANDARD section 3 ({path}), what the judges keep finding:")
                out += [ln for ln in m.group(0).splitlines()[1:] if ln.strip() and not ln.startswith("<!--")]
            break
    else:
        out.append("TEXAS STANDARD: no checkout found. Read section 3 of knowledge/craft/TEXAS_STANDARD.md in "
                   "Talonsturgill/TexasAIDispatch, or set TEXAS_STANDARD to its path")
    return out


def plan_problems(plan: dict, script: str | None = None) -> list[tuple[str, str]]:
    """Hard fails readable off the scene plan, as (playbook rule id, why)."""
    out: list[tuple[str, str]] = []
    bad = lambda rule, why: out.append((rule, why))  # noqa: E731

    for k, rule in (("proposition", "S1"), ("payoff_frame", "S1"), ("hook_question", "H5")):
        if len((plan.get(k) or "").split()) < 4:
            bad(rule, f"the plan has no {k.replace('_', ' ')}")
    if not isinstance(plan.get("hook_answered_at_s"), (int, float)):
        bad("H5", "the plan does not say when the hook question is answered")
    pro = plan.get("protagonist") or {}
    if not all((pro.get(k) or "").strip() for k in ("cast_id", "named_in_line", "objective", "obstacle")):
        bad("C1", "the protagonist needs a cast id, the line that names it, an objective and an obstacle")
    beats = plan.get("beats") or []
    if not beats:
        return out + [("P1", "the plan has no beats")]
    if not 3 <= len(beats) <= 8:
        bad("S2", f"{len(beats)} story beats, the playbook breaks a film into five to eight")
    for b in beats[:-1]:
        if (b.get("link_to_next") or "").upper() not in LINKS:
            bad("S2", f"{b.get('beat_id')} links to the next beat with {b.get('link_to_next') or 'nothing'}, "
                      "not BUT or THEREFORE: that is a slideshow")
    lines = lines_of(plan)
    if script is not None and norm(" ".join(ln.get("text", "") for ln in lines)) != norm(script):
        bad("P1", "the lines are not the voice track word for word, in order")
    ids = [ln.get("line_id") for ln in lines]
    if len(set(ids)) != len(ids):
        bad("P1", "two lines share an id")
    if pro.get("named_in_line") and pro["named_in_line"] not in ids:
        bad("C1", "the protagonist is named in a line the plan does not have")
    cast = plan.get("cast") or {}
    spoken = ""
    prev_here: set[str] = set()
    prev_beat = None
    for b in beats:
        for ln in b.get("lines") or []:
            lid, text = ln.get("line_id", "?"), ln.get("text", "")
            spoken += " " + text
            shots = ln.get("shots") or []
            if not shots:
                bad("P1", f"{lid} has no shot")
            acc, acc_s = ln.get("accent_word"), ln.get("accent_word_s")
            if not acc or not has_phrase(text, acc) or not isinstance(acc_s, (int, float)):
                bad("P2", f"{lid} names no accent word from its own text with its time")
            peaks = []
            for sh in shots:
                sid = sh.get("shot_id", "?")
                for k in ("framing", "what_the_viewer_sees", "what_it_adds_beyond_the_words",
                          "carry_into_next_cut", "transition"):
                    if not (sh.get(k) or "").strip():
                        bad("P1", f"{sid} leaves {k} empty")
                look = norm(sh.get("what_the_viewer_sees", "") + " " + sh.get("framing", ""))
                if any(x in look for x in ("end card", "outro", "follow for", "logo card", "title card")):
                    bad("L1", f"{sid} is a card, not a shot")
                if len(content(sh.get("what_it_adds_beyond_the_words", "")) - content(text)) < 3:
                    bad("P4", f"{sid} adds nothing the line does not already say")
                act = sh.get("action") or {}
                if not (act.get("who") or "").strip() or verb_banned(act.get("verb", "")):
                    bad("P2", f"{sid}'s action is {act.get('verb')!r}: something on screen has to do the line")
                if act.get("peak_word") and not has_phrase(text, act["peak_word"]):
                    bad("P2", f"{sid} peaks on {act['peak_word']!r}, which {lid} does not say")
                if isinstance(act.get("peak_s"), (int, float)):
                    peaks.append(float(act["peak_s"]))
                cam = sh.get("camera") or {}
                if not (cam.get("move") or "").strip() or len((cam.get("motivated_by") or "").split()) < 3:
                    bad("M1", f"{sid}'s camera move has no motive")
                here: set[str] = set()
                for c in sh.get("characters") or []:
                    cid = c.get("cast_id", "?")
                    here.add(cid)
                    if not all((c.get(k) or "").strip() for k in ("acts_on_words", "verb", "objective", "obstacle")):
                        bad("C1", f"{sid}: {cid} needs the words it acts on, a verb, an objective and an obstacle")
                    elif not has_phrase(text, c["acts_on_words"]):
                        bad("C1", f"{sid}: {cid} acts on {c['acts_on_words']!r}, which {lid} does not say")
                    if verb_banned(c.get("verb", "")):
                        bad("C1", f"{sid}: {cid} only {c.get('verb')!r}, which is decoration")
                    ent = (c.get("entrance") or "").upper()
                    if ent not in ENTRANCES:
                        bad("C3", f"{sid}: {cid} enters by {c.get('entrance')!r}, not one of E1 to E6")
                    elif cid in prev_here and prev_beat is b and ent != "E1":
                        bad("C3", f"{sid}: {cid} enters again though it was in the shot before")
                    named_as = (cast.get(cid) or {}).get("named_as") or ""
                    if cid != pro.get("cast_id") and not has_phrase(spoken, named_as) \
                            and not (c.get("reacts_to") or "").strip():
                        bad("C2", f"{sid}: the voice has not named {cid} ({named_as or 'no name given'}) "
                                  "by this line and it reacts to nothing")
                    for ps in c.get("pose_swaps") or []:
                        if not has_phrase(text, ps.get("at_word", "")):
                            bad("C4", f"{sid}: {cid} swaps pose on {ps.get('at_word')!r}, not a word of {lid}")
                for p in sh.get("props_and_labels") or []:
                    if not p.get("carries_words") or not has_phrase(text, p["carries_words"]):
                        bad("P4", f"{sid}: {p.get('id', 'a prop')} carries no words of {lid}, so it has no job")
                for s in sh.get("sound") or []:
                    if len((s.get("why") or "").split()) < 3:
                        bad("A7", f"{sid}: the {s.get('what', 'sound')} has no reason")
                prev_here = here
            prev_beat = b
            if isinstance(acc_s, (int, float)) and peaks and min(abs(p - acc_s) for p in peaks) > P2_HARD_S:
                bad("P2", f"{lid}: no action peaks within {P2_HARD_S}s of its accent word")
            if isinstance(acc_s, (int, float)) and shots and not peaks:
                bad("P2", f"{lid}: no shot gives its action a peak time")
    shots = shots_of(plan)
    if shots and any((c.get("entrance") or "").upper() not in ("E1", "E3") for c in shots[0].get("characters") or []):
        bad("H1", "frame 0 waits for a character to enter")
    music = plan.get("music") or {}
    if music.get("in_at_frame") != 0:
        bad("A2", "the music is not in at frame 0")
    if not (music.get("track_id") or "").strip():
        bad("A2", "the plan names no track")
    end = plan.get("ending") or {}
    if lines and end.get("last_line_id") != lines[-1].get("line_id"):
        bad("L1", "the film does not end on its last line")
    if plan.get("end_card"):
        bad("L1", "the plan adds an outro card after the payoff")
    return out


def room_problems(plan: dict) -> list[tuple[str, str]]:
    """Section 4: the room ran, every note was answered, the judge passed it and the moderator ended it."""
    out: list[tuple[str, str]] = []
    room = plan.get("room") or {}
    rounds = room.get("rounds") or []
    cap = max_rounds(plan)
    if not rounds:
        return [("room", "the plan never went through the room")]
    if len(rounds) > cap:
        out.append(("room", f"{len(rounds)} rounds, past the cap of {cap}: there is no round {cap + 1}, "
                            f"the round {cap} plan ships"))
    first = rounds[0].get("notes") or []
    if not first:
        out.append(("room", "suspicious agreement: round 1 has no notes, run the critics again"))
    missing = [r for r in ROLES if r not in {n.get("role") for n in first}]
    if first and missing:
        out.append(("room", "round 1 has no notes from " + ", ".join(missing)))
    fact_open = 0
    for k, rd in enumerate(rounds, 1):
        answers = {a.get("note"): a for a in rd.get("responses") or []}
        for i, n in enumerate(rd.get("notes") or [], 1):
            if n.get("role") not in ROLES:
                out.append(("room", f"round {k} note {i} comes from no room role"))
            if not (n.get("at") or "").strip() or not (n.get("rubric") or "").strip():
                out.append(("room", f"round {k} note {i} cites no time or plan field, or no rubric item"))
            if len((n.get("note") or "").split()) < 6:
                out.append(("room", f"round {k} note {i} is too thin to act on"))
            a = answers.get(i)
            if not a or a.get("decision") not in ("accept", "reject", "counter"):
                out.append(("room", f"round {k}: the director never answered note {i}"))
                a = None
            elif a["decision"] != "accept" and len((a.get("reason") or "").split()) < 5:
                out.append(("room", f"round {k}: the director answered note {i} with {a['decision']} and no reason"))
            if n.get("role") == "fact_checker" and not (a and a["decision"] == "accept"):
                fact_open += 1
    if fact_open:
        out.append(("fact", f"{fact_open} fact flag(s) stand: a fact note is fixed, never argued away"))
    judge = rounds[-1].get("judge") or {}
    items = judge.get("items") or {}
    if not items:
        out.append(("judge", "the judge did not score the plan item by item"))
    for item, v in items.items():
        if not isinstance(v, dict) or not isinstance(v.get("yes"), bool) or len((v.get("evidence") or "").split()) < 3:
            out.append(("judge", f"the judge gave {item} no yes or no with evidence"))
    mod = rounds[-1].get("moderator") or {}
    if mod.get("ended") == "cap":
        out += cap_problems(rounds, cap)
        return out + playbook_problems(room)
    if judge.get("hard_fails"):
        out.append(("judge", "the judge found hard fails: " + ", ".join(map(str, judge["hard_fails"][:6]))))
    if not isinstance(judge.get("score"), (int, float)) or judge["score"] < SCORE_BAR:
        out.append(("judge", f"the judge scored {judge.get('score')}, under {SCORE_BAR}"
                             + (f": {cap - len(rounds)} round(s) left to clear it" if len(rounds) < cap
                                else f": this is round {cap}, the last, so end the room at the cap and ship the best round")))
    if mod.get("ended") != "pass":
        out.append(("room", "the moderator did not end the room on a pass"))
    return out + playbook_problems(room)


def best_round(rounds: list[dict]) -> int:
    """The round (1-based) whose plan the judge scored highest, the latest on a tie."""
    scores = [((rd.get("judge") or {}).get("score") if isinstance((rd.get("judge") or {}).get("score"), (int, float))
               else -1, k) for k, rd in enumerate(rounds, 1)]
    return max(scores)[1]


def cap_problems(rounds: list[dict], cap: int = MAX_ROUNDS) -> list[tuple[str, str]]:
    """The room ended at the cap: only at its last round (five, three for the velocity lane), releasing the
    best-scoring round, with every judge hard fail of that round fixed on the plan and recorded. Nothing
    holds the film after that."""
    out: list[tuple[str, str]] = []
    mod = rounds[-1].get("moderator") or {}
    if len(rounds) != cap:
        out.append(("room", f"the moderator ended the room at the cap in round {len(rounds)}; the cap is round "
                            f"{cap}, and before it a plan under the bar goes round again"))
        return out
    best = best_round(rounds)
    if mod.get("released_round") != best:
        out.append(("room", f"the cap releases the best-scoring round, round {best} "
                            f"({(rounds[best - 1].get('judge') or {}).get('score')}), "
                            f"not {mod.get('released_round')!r}"))
    fixes = {str(f.get("hard_fail")): f for f in mod.get("fixed") or [] if isinstance(f, dict)}
    for hf in (rounds[best - 1].get("judge") or {}).get("hard_fails") or []:
        f = fixes.get(str(hf))
        if not f or len((f.get("how") or "").split()) < 4:
            out.append(("judge", f"at the cap the hard fail {hf!r} is fixed on the released plan and recorded "
                                 "under moderator.fixed with how"))
    return out


def playbook_problems(room: dict) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    pb, pb_sha = playbook()
    if pb_sha and room.get("playbook_sha256") != pb_sha:
        out.append(("room", f"the room did not work from the current playbook ({pb.name})"))
    return out


def problems(plan: dict, script: str | None = None) -> list[tuple[str, str]]:
    return plan_problems(plan, script) + room_problems(plan) + map_problems(plan)


def map_problems(plan: dict, art: Path | None = None) -> list[tuple[str, str]]:
    """No image model is asked to draw a map (owner, December 9th, 2026: "it needs to be geographically
    correct"). An image model cannot put a town where it is, so a plan, or the post's art.json, that
    prompts one for a map is a hard fail; the map is drawn as code through TXGeo and checked there."""
    import map_check
    found = map_check.prompt_problems(plan, "plan: ")
    if art is not None and art.is_file():
        try:
            found += map_check.prompt_problems(json.loads(art.read_text()), f"{art.name}: ")
        except ValueError:
            pass
    return [("MAP", w) for w in found]


def release(plan: dict) -> str:
    """How the room let the plan go: `pass` (the judge cleared the bar) or `round_cap` (round five, best round)."""
    rounds = (plan.get("room") or {}).get("rounds") or []
    return "round_cap" if rounds and (rounds[-1].get("moderator") or {}).get("ended") == "cap" else "pass"


def approve(path: Path, script: str | None = None) -> str:
    plan = json.loads(Path(path).read_text())
    bad = problems(plan, script)
    if bad:
        raise SystemExit("director_room: not approved: " + "; ".join(f"[{k}] {w}" for k, w in bad[:12]))
    digest = plan_sha(plan)
    plan.setdefault("room", {})["approval"] = {"ruling": "approve", "by": "moderator", "plan_sha256": digest,
                                               "release": release(plan)}
    Path(path).write_text(json.dumps(plan, indent=1, ensure_ascii=False))
    return digest


def approved(path: Path) -> tuple[bool, str, str | None]:
    """(ok, why, sha): sealed by approve(), unchanged since, and still free of problems."""
    try:
        plan = json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return False, f"{path} is not a readable plan", None
    seal = (plan.get("room") or {}).get("approval") or {}
    digest = plan_sha(plan)
    if seal.get("ruling") != "approve":
        return False, "the moderator has not approved the plan", digest
    if seal.get("plan_sha256") != digest:
        return False, "the plan changed after the moderator approved it", digest
    bad = problems(plan)
    if bad:
        return False, "the approved plan breaks " + "; ".join(f"[{k}] {w}" for k, w in bad[:4]), digest
    return True, "approved", digest


def require(path: Path) -> str:
    ok, why, digest = approved(path)
    if not ok:
        raise SystemExit(f"director_room: no render. {why}")
    return digest


def timing(plan: dict, words: list[dict], offset: float = 0.0) -> dict:
    """Hold the plan to the voice's word timestamps ([{"word","start"}...]) and return the beats the cut
    must move on: each shot's action peak and each pose swap, at the spoken time of its word. Refuses an
    accent the voice says more than P2_HARD_S away from where the plan put it, a pose swap more than two
    frames off its word (C5), and a voice that says words the plan does not hold."""
    flat = [(piece, float(w.get("start", 0.0)) + offset) for w in words for piece in norm(w.get("word", "")).split()]
    pos, beats, bad = 0, [], []
    for ln in lines_of(plan):
        n = len(norm(ln.get("text", "")).split())
        span, pos = flat[pos:pos + n], pos + n

        def when(phrase: str):
            ph = norm(phrase).split()
            for i in range(len(span) - len(ph) + 1):
                if ph and [w for w, _ in span[i:i + len(ph)]] == ph:
                    return span[i][1]
            return None
        acc = when(ln.get("accent_word", ""))
        if acc is None:
            bad.append(f"{ln.get('line_id')}: the voice does not say the accent word in this line")
            continue
        if isinstance(ln.get("accent_word_s"), (int, float)) and abs(acc - ln["accent_word_s"]) > P2_HARD_S:
            bad.append(f"{ln['line_id']}: the plan puts the accent at {ln['accent_word_s']}s, the voice at {acc:.2f}s")
        for sh in ln.get("shots") or []:
            act = sh.get("action") or {}
            t = when(act.get("peak_word") or ln["accent_word"])
            if t is None:
                bad.append(f"{sh.get('shot_id')}: its peak word is not spoken in {ln['line_id']}")
                continue
            beats.append({"id": sh.get("shot_id"), "at_s": round(t, 3), "who": act.get("who"), "kind": "action"})
            for c in sh.get("characters") or []:
                for ps in c.get("pose_swaps") or []:
                    ts = when(ps.get("at_word", ""))
                    if ts is None:
                        bad.append(f"{sh.get('shot_id')}: {c.get('cast_id')} swaps on a word the voice does not say")
                        continue
                    if isinstance(ps.get("at_s"), (int, float)) and abs(ps["at_s"] - ts) > POSE_TOL_S:
                        bad.append(f"{sh.get('shot_id')}: {c.get('cast_id')}'s swap misses {ps['at_word']!r} "
                                   f"by {abs(ps['at_s'] - ts):.2f}s")
                    beats.append({"id": f"{sh.get('shot_id')}/{c.get('cast_id')}", "at_s": round(ts, 3),
                                  "who": c.get("cast_id"), "kind": "pose"})
    if pos != len(flat):
        bad.append(f"the voice speaks {len(flat)} words and the plan's lines hold {pos}")
    return {"ok": not bad, "problems": bad, "beats": beats}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="list every hard fail in a plan and its room")
    c.add_argument("plan", type=Path)
    c.add_argument("--script", type=Path)
    c.add_argument("--plan-only", action="store_true", help="the plan alone, before the room has run")
    a = sub.add_parser("approve", help="the moderator seals a plan that passed")
    a.add_argument("plan", type=Path)
    a.add_argument("--script", type=Path)
    r = sub.add_parser("require", help="what a renderer calls")
    r.add_argument("plan", type=Path)
    t = sub.add_parser("timing", help="hold the plan to word timestamps and list the beats")
    t.add_argument("plan", type=Path)
    t.add_argument("--words", type=Path, required=True)
    t.add_argument("--offset", type=float, default=0.0)
    sub.add_parser("playbook", help="the playbook path and the hash the room must cite")
    sub.add_parser("checklist", help="the judge's hard fails and the Texas standard, for the first plan")
    args = ap.parse_args(argv)
    if args.cmd == "playbook":
        pb, sha = playbook()
        print(json.dumps({"playbook": str(pb) if pb else None, "sha256": sha}))
        return 0 if pb else 1
    if args.cmd == "checklist":
        print("\n".join(checklist()))
        return 0
    if args.cmd == "check":
        plan = json.loads(args.plan.read_text())
        script = args.script.read_text() if args.script else None
        bad = plan_problems(plan, script) if args.plan_only else problems(plan, script)
        bad += [p for p in map_problems({}, args.plan.parent / "art.json")]
        print(json.dumps({"ok": not bad, "problems": bad}, indent=1, ensure_ascii=False))
        return 0 if not bad else 1
    if args.cmd == "approve":
        print(json.dumps({"approved": approve(args.plan, args.script.read_text() if args.script else None)}))
        return 0
    if args.cmd == "timing":
        words = json.loads(args.words.read_text())
        words = words.get("words", words) if isinstance(words, dict) else words
        res = timing(json.loads(args.plan.read_text()), words, args.offset)
        print(json.dumps(res, indent=1))
        return 0 if res["ok"] else 1
    print(json.dumps({"approved": require(args.plan)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
