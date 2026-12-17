#!/usr/bin/env python3
"""panel.py — three judges, a median, and any one hard fail stops the deck.

WHY THIS EXISTS, in one measurement.

On 2026-08-19 the deck was scored twelve times. The first seven were a SINGLE scorer, which is
what `prompts/daily_routine.md` Phase 15 spawns. The last five were three independent judges.

    single scorer, 7 rounds     6.51 6.87 6.93 6.82 6.56 6.62 6.71    ZERO hard fails found
    panel of three, 5 rounds    6.53 7.14 7.01 7.44 8.03             FOUR hard fails found

Two of those four were fabrications that had already survived every gate in the suite and a
full pixel review. One grader had cleared them seven times.

WHAT ONE GRADER STRUCTURALLY CANNOT DO

On three separate rounds all three judges independently named the SAME defect, and twice that
defect had been introduced by the previous round's own fix. A single scorer has no way to tell
a real finding from its own taste, because there is nothing to compare against. Three do: an
agreement is evidence, and a lone objection is a lead worth reading rather than a verdict.

It also stopped the run twice from shipping a number over the bar. At 7.14 and again at 7.44
the deck cleared 7.0 and did not ship, because all three judges named a defect the run had just
created. A number over the threshold is not the definition of done.

THE ARITHMETIC, AND WHY IT IS HERE RATHER THAN IN A PROMPT

**Median, not mean.** One generous judge should not carry a deck and one harsh judge should not
sink it. With three judges the median is the one nobody's outlier moves.

**Hard fails UNION.** Any single judge finding a hard fail stops the deck, whatever the other
two said and whatever the median is. A hard fail is a claim about a promise this product made
in public, and two judges failing to notice it is not evidence it did not happen.

**Spread is reported.** When judges disagree by more than SPREAD_NOTE the deck is not
understood yet, and the disagreement is more informative than the median.

This is a script rather than a paragraph in the routine for the reason the whole repo is built
on: a run under pressure can reason about a paragraph. It computes a number from three files
and cannot be talked out of it, which is the same argument as `run_complete.py`.

    panel.py --date 2026-08-19 --judges a.json b.json c.json --out score.json
    panel.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import json
import statistics
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

SCORE_KEYS = ("weighted_score", "score", "weighted_total", "total", "weighted")

# Judges disagreeing by more than this are not looking at the same deck yet.
SPREAD_NOTE = 0.75

# The name this module gives a no that is about the NUMBER rather than about a fault. It is a
# label this module DERIVES and reports, never a value it reads off a judge. See `combine`.
THRESHOLD_DISSENT = "threshold"

# The lenses. Three judges reading identically are one judge with more tokens, which is the
# failure this design exists to avoid. Each is given a different thing to be suspicious of, and
# these three are the ones that actually caught the 2026-08-19 defects.
LENSES = {
    "integrity": "every claim, every numeral, every absence, every noun. Try to REFUTE the deck",
    "craft": "the art as a designer sees it. Value structure, focal, detail budget, per frame",
    "reader": "a Texan seeing this in the feed once. What do they learn and what can they do",
}


def score_of(d: dict) -> float | None:
    for k in SCORE_KEYS:
        if isinstance(d.get(k), (int, float)):
            return float(d[k])
    return None


def criteria_of(j: dict) -> dict:
    """Judge's per-criterion scores as {name: (score, weight)}, in either shape they arrive in."""
    c = j.get("criteria")
    out = {}
    if isinstance(c, dict):
        for k, v in c.items():
            if isinstance(v, dict) and "score" in v:
                out[k] = (float(v["score"]), float(v.get("weight") or 0))
    elif isinstance(c, list):
        for v in c:
            if isinstance(v, dict) and v.get("name") and "score" in v:
                out[v["name"]] = (float(v["score"]), float(v.get("weight") or 0))
    return out


RUBRIC = REPO_ROOT / "config" / "carousel" / "scoring_rubric.yaml"


def rubric_criteria() -> dict:
    """{name: weight} exactly as `scoring_rubric.yaml` declares them."""
    import yaml
    try:
        doc = yaml.safe_load(RUBRIC.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return {}
    out = {}
    for c in (doc.get("criteria") or []):
        if isinstance(c, dict) and c.get("name") is not None:
            out[str(c["name"])] = float(c.get("weight") or 0)
    return out


def threshold() -> float:
    """The bar, read from the rubric the judges are graded against, never carried here.

    `run_complete.py` reads the same key from the same file. Two modules with two copies of one
    number is the defect this repo has now closed four times in other places.
    """
    import yaml
    doc = yaml.safe_load(RUBRIC.read_text(encoding="utf-8"))
    t = doc.get("threshold")
    if not isinstance(t, (int, float)):
        raise SystemExit(f"panel: {RUBRIC} declares no numeric threshold")
    return float(t)


def max_rounds() -> int | None:
    """The rubric's cap, read from the rubric. `run_complete` reads the same key.

    This module never carried the number before and needed it for one thing only, which is to
    tell a HOLD that has rounds left from a HOLD that does not. Reading it here rather than
    typing it keeps one number in one file, the way `threshold()` above already does.
    """
    import yaml
    try:
        doc = yaml.safe_load(RUBRIC.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return None
    m = (doc or {}).get("max_rounds")
    return int(m) if isinstance(m, int) else None


def declared_round(judges: list) -> tuple:
    """(the round the cards agree they are, the numbers each card carried).

    A judge card carries its own `round`. This reads it and REPORTS it. It is never the
    round the cap is measured against, for the reason `count_round` gives at length: a
    number the graded party writes is a number a run under pressure can write. Cards that
    disagree with each other describe no round at all, so the value is None and the list is
    what a reader needs to see.
    """
    nums = []
    for card in judges:
        r = card.get("round") if isinstance(card, dict) else None
        nums.append(int(r) if isinstance(r, int) else None)
    real = [n for n in nums if n is not None]
    agreed = real[0] if real and len(set(real)) == 1 and len(real) == len(nums) else None
    return agreed, nums


def believable_declared(judges: list) -> tuple:
    """(the round these cards may be believed to be, or None, and why not).

    THE CARDS CAN RAISE THE COUNT AND THIS IS WHAT THEY HAVE TO PAY TO DO IT. A run that wants
    to reach the cap cheaply copies one card three times, or scores one lens, or hands back a
    set that says round 9 with nothing behind it. None of those get through here:

      three cards          a panel is three, and a round is a panel
      three distinct lenses   `LENSES` is the reason a panel is not one judge with more tokens
      three distinct digests  the same card three times is one card, by `card_digests`
      one number            cards that disagree about which round they are describe no round

    What this cannot test is whether the judges were really asked five times, and nothing
    inside one container can. `count_round` is the witness for that and it is the one that is
    believed whenever it is the larger. See `reconcile_rounds`.
    """
    decl, nums = declared_round(judges)
    if decl is None:
        return None, (f"the cards carry {nums} and a round is one number" if any(nums)
                      else "no card carries a round number")
    if len(judges) < 3:
        return None, f"{len(judges)} card(s), and a panel is three, so a round is three"
    lenses = [str(j.get("lens") or "").strip().lower() for j in judges]
    if not all(lenses) or len(set(lenses)) != len(judges):
        return None, (f"the cards carry lenses {lenses}, and three cards from one lens are one "
                      f"judge with more tokens rather than a panel")
    if len(set(card_digests(judges))) != len(judges):
        return None, "two of these cards are byte for byte the same card, so they are one card"
    return decl, None


def reconcile_rounds(verdict: dict, derived: int, declared, cap) -> dict:
    """Set `rounds` to the larger of what this counter saw and what the cards say they are.

    THE DEFECT, 2026-09-21. Three cards each carrying `"round": 5` combined to a verdict
    reading `"rounds": 2` beside a `hold_reason` of "This is a HOLD. Keep working the deck",
    on a deck that had run five scoring rounds, was at the rubric's cap, and had nothing left
    to spend. `shipped_check`'s completion gate then went red on it, correctly and for the
    wrong reason: `run_complete` reaches the cap path only when `rounds` has reached
    `max_rounds`, so at 2 it read a deck with three rounds of work left and called it held.

    WHY THE LOG WAS WRONG RATHER THAN THE CARDS, which is the whole judgement here. Rounds 1
    to 3 were scored by agents that never invoked this module, so `panel_rounds.jsonl` holds
    two lines for five rounds. **The two witnesses fail in opposite directions and that is what
    decides it.** The log can only UNDERCOUNT, because it counts what happened to be routed
    through one function and a round it never saw is a round it cannot record. A card can only
    OVERCOUNT, because a number typed on it is a number somebody could have typed. So the
    larger of the two is the honest figure whenever the smaller one is a log, and this takes
    `max(derived, declared)` rather than either alone.

    WHAT THE CARDS PAY FOR IT. `believable_declared` refuses a declared round that is not
    three distinct cards from three distinct lenses agreeing on one number, which is every
    cheap way to manufacture one. A run that wants the cap this way has to have actually
    spawned the panel.

    AND THE DOOR THIS OPENS, STATED RATHER THAN LEFT TO BE DISCOVERED. `count_round`'s docstring
    argues that a cap keyed on a number the run writes is the most valuable lie in the run, and
    that argument is still true. This is a narrower version of the same trade: the number can
    now be raised by a panel that was really spawned, and cannot be raised by a field on its
    own. What would tell us it was wrong is a deck reaching the cap path with fewer honest
    medians behind it than `rounds` claims, which is visible in the run record, because every
    round's median is written there. The durable fix is upstream and out of this lane: Phase 15
    should route every scoring round through this module, and then the log is the larger number
    and none of this is reached. Filed in `UPGRADE_BACKLOG.md`.

    Nothing here moves `ship`, `hard_fails`, the median or the bar.
    """
    verdict["rounds_derived"] = derived
    if declared is not None and declared > derived:
        verdict["rounds"] = declared
        verdict["rounds_source"] = "the judge cards"
        verdict["rounds_declared"] = declared
        verdict["rounds_disagreement"] = (
            f"this counter logged {derived} scoring round(s) on this tree and the judge cards "
            f"say they are round {declared}. `rounds` carries {declared}, because a log can only "
            f"undercount a round it never saw while a card can only overcount, so the larger is "
            f"the honest figure. The cards were checked first for three distinct lenses and three "
            f"distinct digests")
    else:
        verdict["rounds"] = derived
        verdict["rounds_source"] = "this module's own log of cards it has scored"
        if declared is not None:
            verdict["rounds_declared"] = declared
    rounds = verdict["rounds"]
    at_cap = cap is not None and rounds >= cap
    if at_cap:
        verdict["at_cap"] = True
    if "hold_reason" in verdict and at_cap:
        verdict["hold_reason"] = verdict["hold_reason"].replace(
            "This is a HOLD. Keep working the deck",
            f"This deck is AT CAP, at {rounds} of the rubric's {cap} rounds. Another scoring "
            f"round is not what is called for. `run_complete.py` is what decides whether a deck "
            f"at the cap ships under the bar")
    return verdict


def combine(judges: list, bar: float | None = None, want: dict | None = None) -> tuple:
    """Returns (verdict dict, problems list).

    PER-CRITERION MEDIAN, THEN WEIGHTED, whenever the judges supply criteria. That is what
    actually produced the 2026-08-19 shipped score, and it differs from the cruder method: the
    three judges totalled 8.09, 8.17 and 7.70, whose median is 8.09, while the per-criterion
    medians weight out to 8.034. The finer method is the right one and not because it scored
    lower. A judge can reach the same total by different routes, so a median of totals throws
    away exactly the disagreement the panel exists to surface, and it lets two judges who
    disagree about every criterion look like agreement.

    Falls back to a median of totals when a judge supplies no criteria, because a panel that
    cannot combine is worse than a coarse one.
    """
    if bar is None:
        bar = threshold()
    probs = []
    scores, fails, dissents = [], [], []
    per = {}
    card_weights: dict = {}
    for i, j in enumerate(judges):
        s = score_of(j)
        if s is None:
            probs.append(f"judge {i + 1} returned no score under any of {SCORE_KEYS}")
            continue
        scores.append(s)
        for name, (sc, w) in criteria_of(j).items():
            per.setdefault(name, {"scores": [], "weight": w})
            per[name]["scores"].append(sc)
            if w:
                per[name]["weight"] = w
            # PER CARD, because the merged weight is whatever the LAST judge said and a single
            # judge reweighting a criterion is invisible in it. The weights are the rubric's.
            card_weights.setdefault(i + 1, {})[name] = w
        for hf in (j.get("hard_fails") or []):
            fails.append({"judge": i + 1, "fail": hf})
        # WHICH KIND OF NO IT IS. 2026-08-28.
        #
        # This read `ship is False and no hard_fails` and synthesized a hard fail, worded "a
        # refusal either way". That is right about the case it was written for, a judge that
        # refuses without saying why. It fired twice on deck no. 10 for a different case. In
        # round 4 the craft judge returned 6.684 and wrote "the refusal is the threshold, not a
        # fault"; in the final pass the integrity judge returned 6.51 with an empty list and
        # wrote "I looked hard for one and I will not manufacture it". Both named the threshold.
        # Neither named a fault, and the rubric defines a hard fail as a claim about a promise
        # this product made in public, which a threshold dissent is not.
        #
        # WHAT IT COST. A hard fail stops the deck at any round, so a run AT THE CAP read its own
        # gate as saying both ship and do not ship, and resolved it in four paragraphs of prose.
        # The cap is the one rule in this rubric that exists to end a loop and it was the one rule
        # the tooling could not express.
        #
        # WHERE A DECLARED THRESHOLD DISSENT GOES. Into the SCORE, where it already is, and not
        # into a veto beside it. This module's own doctrine is median for numbers and union for
        # faults, and a judge saying "under the bar" has said it once already by scoring 6.51. A
        # dissent counted in the median AND as a stop is the same objection counted twice, which
        # is exactly how the gate ended up contradicting itself. If the panel's median is under
        # the bar the deck still holds, through `hold_reason` below.
        #
        # THE KIND OF NO IS DERIVED, NEVER DECLARED, AND THAT IS THE SECOND FIX. 2026-08-28.
        #
        # The first version of this read a `refusal_reason` field off the judge and treated the
        # word "threshold" as the thing that made a dissent a dissent. Within the same run that
        # shipped it, the hole opened exactly where it was always going to: the integrity judge
        # scored 6.51 and explained itself in prose, the field did not exist when it scored, and
        # THE RUN WROTE THE FIELD ONTO THE JUDGE'S FILE ITSELF. The panel went from HOLD to SHIP
        # on a word the run had typed on the judge's behalf. The run labelled it honestly, in a
        # `refusal_reason_source` key saying the field postdated the report by one commit, and
        # honest labelling is not a control. A gate whose input the graded party can author is
        # not a gate, it is a formality with a good comment on it.
        #
        # SO THE FIELD IS NOT CONSULTED. The `s < bar` half of the old test was already derived
        # from the judge's own number, and it carries the whole meaning on its own. A judge that
        # returns ship:false, names NO fault, and scores UNDER the bar has described a threshold
        # dissent, because there is nothing else it can be: the rubric gives a fault its own
        # list, and this judge left that list empty. The word added no information and one
        # forgery surface, so the word is gone and there is nothing left to transcribe.
        #
        # WHAT STILL FAILS CLOSED is now stronger, not weaker, because none of it is declarable:
        #   a fault refusal       any non-empty hard_fails still stops the deck at any round,
        #                         which is the judges' real veto and is untouched here
        #   an incoherent one     ship:false, no fault named, and a score that CLEARS the bar
        #                         describes nothing at all, and fails closed
        #   a written field       a `refusal_reason` in the file that disagrees with what the
        #                         judge's own numbers say now fails closed, because after this
        #                         change no judge emits one and its presence means a hand
        if j.get("ship") is False and not (j.get("hard_fails") or []):
            derived = THRESHOLD_DISSENT if (s is not None and s < bar) else None
            written = str(j.get("refusal_reason") or "").strip().lower() or None
            if written and written != derived:
                fails.append({"judge": i + 1, "fail":
                              f"judge returned ship: false carrying refusal_reason "
                              f"{written!r}, which its own numbers do not support. This panel "
                              f"derives the kind of a refusal from the judge's score and its "
                              f"hard_fails list and never from a written field, because a field "
                              f"the graded party can author is not evidence"})
            elif derived:
                dissents.append({"judge": i + 1, "score": round(s, 3),
                                 "reason": f"judge {i + 1} refused on the threshold, not on a "
                                           f"fault, and scored {round(s, 3)} against a {bar} bar. "
                                           f"That dissent is carried in the median"})
            else:
                fails.append({"judge": i + 1, "fail":
                              f"judge returned ship: false with no hard fail named while its own "
                              f"score {s} clears the {bar} bar, so the refusal describes neither "
                              f"a fault nor the number. A refusal either way"})
    if not scores:
        return {}, (probs or ["no judge returned a usable score"])
    if len(scores) < 3:
        probs.append(f"only {len(scores)} judge(s) scored. The panel is three, because a median "
                     f"of two is a mean and one outlier moves it")

    # EVERY CRITERION THE RUBRIC DECLARES, AND ONLY THOSE (2026-09-16, review).
    #
    # `complete` used to mean "the judges agree with each other", which trusts the judges to
    # supply the schema. Three judges all returning the PREVIOUS six criterion card agree
    # perfectly, so the panel weighted a six criterion rubric, reported a clean per-criterion
    # median, and never noticed `deck_coherence` was missing. A criterion nobody scores is a
    # criterion that does not exist, and the one just added is the one this product most needs
    # scored. Agreement between judges is not the same question as agreement with the rubric,
    # and the panel now asks both.
    # `want` is injectable for the same reason `bar` is: the historical replays below assert
    # real numbers from real panels judged under the rubric OF THEIR DAY, and the rubric is
    # allowed to move without those assertions being rewritten. A live run passes neither and
    # is held to the rubric as it stands.
    want = rubric_criteria() if want is None else want
    if per and want:
        for jn, ws in sorted(card_weights.items()):
            for k, w in ws.items():
                if k in want and w and abs(float(w) - float(want[k])) > 1e-9:
                    probs.append(f"judge {jn} weighted '{k}' at {w} and the rubric says "
                                 f"{want[k]}. The weights are the rubric's, never a judge's")
        missing = sorted(set(want) - set(per))
        extra = sorted(set(per) - set(want))
        if missing:
            probs.append(f"no judge scored {', '.join(missing)}, which the rubric declares. A "
                         f"criterion nobody scores is a criterion that does not exist")
        for k in extra:
            probs.append(f"the judges scored '{k}', which the rubric does not declare. A card "
                         f"invents no criteria")

    complete = per and all(len(v["scores"]) == len(scores) for v in per.values()) \
        and all(v["weight"] for v in per.values()) \
        and (not want or set(per) == set(want))
    if complete:
        merged = {k: {"score": round(statistics.median(v["scores"]), 3), "weight": v["weight"],
                      "judges": v["scores"]}
                  for k, v in per.items()}
        headline = round(sum(m["score"] * m["weight"] for m in merged.values()), 3)
        method = "per-criterion median across three judges, then weighted by the rubric"
    else:
        if per:
            probs.append("the judges did not all return the same criteria with weights, so the "
                         "panel fell back to a median of totals. That discards the per-criterion "
                         "disagreement this panel exists to surface")
        merged = {}
        headline = round(statistics.median(scores), 3)
        method = "median of judge totals (fallback)"

    spread = max(scores) - min(scores)
    verdict = {
        "weighted_score": headline,
        "judges": [round(s, 3) for s in scores],
        "spread": round(spread, 3),
        "criteria": merged,
        "hard_fails": [f["fail"] for f in fails],
        "hard_fails_by_judge": fails,
        # SHIP IS NOT "the median cleared the bar". It is that AND no judge found a hard fail.
        #
        # AND IT WAS NEITHER, FOR NINE ROUNDS. 2026-08-26.
        #
        # This field read `not fails` and this module never opened the rubric, so a 6.72 deck
        # under a 7.0 bar came back `"ship": true` with no caveat anywhere in the file. The floor
        # lived only in `run_complete.py`, which is a separate command a run has to remember to
        # run. The comment directly above stated the correct rule the whole time and the code
        # implemented half of it, which is the worst arrangement of the two, because the file
        # reads as though it had been thought about.
        #
        # A panel that cannot say "under the bar" is not a panel, it is a hard-fail counter. The
        # bar is read from the same rubric the judges are graded against, so there is one number
        # and not two.
        "ship": (not fails) and headline >= bar,
        "threshold": bar,
        "over_threshold": headline >= bar,
        "method": method,
    }
    # A THRESHOLD DISSENT IS INFORMATION AND IS NEVER SILENT. It changes no verdict field, and a
    # run that cannot see it in `score.json` would be back to reading a number with no argument
    # behind it. `run_complete` reads `hard_fails` and `ship`, so neither moves.
    if dissents:
        verdict["threshold_dissents"] = [d["reason"] for d in dissents]
        verdict["threshold_dissents_by_judge"] = dissents
    if not fails and headline < bar:
        verdict["hold_reason"] = (
            f"no judge found a hard fail, and the median {headline} is under the rubric's "
            f"{bar} bar. This is a HOLD. Keep working the deck")
    if spread > SPREAD_NOTE:
        verdict["note"] = (
            f"the judges disagree by {spread:.2f}, which is wider than {SPREAD_NOTE}. The deck is "
            f"not understood yet and the disagreement is worth more than the median. Read the "
            f"outlier's reasoning before acting on the number")
    # A criterion the judges split on is the most useful thing in this file.
    split = [k for k, m in merged.items() if m["judges"] and max(m["judges"]) - min(m["judges"]) >= 1.5]
    if split:
        verdict["contested"] = split
    wf = weakest_frames(judges)
    if wf:
        verdict["artwork_weakest_frames"] = wf
    return verdict, probs


def _slide_no(v):
    """A slide number out of a judge's card: 6, "06" or "slide-06". None for anything else."""
    import re
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        return v if v >= 1 else None
    if isinstance(v, float) and v.is_integer() and v >= 1:
        return int(v)
    m = re.fullmatch(r"\s*(?:slide[- ]?)?0*(\d{1,2})\s*", str(v), re.I) if isinstance(v, str) else None
    return int(m.group(1)) if m and int(m.group(1)) >= 1 else None


def weakest_frames(judges: list) -> list:
    """Every judge's `artwork_weakest_frames`, merged by slide (2026-10-03, the sibling's list).

    The frames named by the most judges come first, then the ones a judge put earliest, so the
    work order starts where the panel agrees. Each frame keeps every judge's problem and fix,
    because the repair is made from those words and a merge that kept one judge's would throw the
    other two readings away.
    """
    by: dict = {}
    for i, j in enumerate(judges, start=1):
        rows = j.get("artwork_weakest_frames") if isinstance(j, dict) else None
        if not isinstance(rows, list):
            continue
        for pos, r in enumerate(rows):
            n = _slide_no(r.get("slide")) if isinstance(r, dict) else None
            if n is None:
                continue
            e = by.setdefault(n, {"slide": n, "named_by": 0, "_first": pos, "notes": []})
            if all(x["judge"] != i for x in e["notes"]):
                e["named_by"] += 1
            e["_first"] = min(e["_first"], pos)
            e["notes"].append({"judge": i, "problem": str(r.get("problem") or "")[:400],
                               "fix": str(r.get("fix") or "")[:400]})
    out = sorted(by.values(), key=lambda e: (-e["named_by"], e["_first"], e["slide"]))
    for e in out:
        e.pop("_first")
    return out


def card_digests(judges: list) -> list:
    """One digest per judge card, over its content rather than its filename or its mtime.

    The filename is the run's to choose and the mtime is the filesystem's, so neither answers
    the question this counter needs answered, which is whether this card has been scored before.
    """
    return [hashlib.sha256(json.dumps(j, sort_keys=True).encode("utf-8")).hexdigest()[:16]
            for j in judges]


def count_round(date: str, judges: list, out_root: Path | None = None) -> tuple[int, list]:
    """How many times this deck has been SCORED, counted by this module rather than typed.

    THE CAP NEEDS A NUMBER AND A TYPED ONE WOULD BE WORTHLESS. `run_complete` ships a deck that
    is under the bar once `rounds` reaches the rubric's `max_rounds`, which makes that field the
    most valuable lie in the run: a run under pressure could write 10 in it at round two and be
    finished. So the run does not get to write it.

    It lives in `out/<date>/`, which is gitignored scratch, and that is the right home: the count
    is a fact about ONE run's session and means nothing to the next one. A round counter that
    survived into `runs/` would be a number a later session could edit.

    THE DEFECT (2026-09-13). This counted INVOCATIONS. The round number was the length of the
    file, so every call to this module was a round whatever it was called on. Carousel 22 ran
    five scoring rounds and the combiner was re-run once against a STALE integrity card while
    round 4's bookkeeping was being corrected, which is not a round and is a re-combination of
    cards already scored. The counter read 6, the honest figure was 5, and the run had to write a
    prose correction into `score.json` beside the number. A counter left one high is exactly the
    kind of thing the next session inherits and believes, and one high is one round nearer a cap
    that lets a deck ship UNDER the bar.

    SO A ROUND IS THREE CARDS THIS COUNTER HAS NOT SEEN. Every invocation appends its cards'
    digests. An invocation carrying any card scored in an earlier invocation is a
    re-combination, recorded and not counted. The routine spawns all three lenses fresh every
    round, so a genuine round never reuses a card.

    IT IS STRICTLY HARDER TO GAME THAN WHAT IT REPLACED, which is the test any change to a cap
    has to pass. Under the old rule a run reached the cap by running this module five times on
    one set of cards. Under this one the cards have to differ, which means judges have to have
    been asked again.
    """
    log = Path(out_root or (REPO_ROOT / "out")) / date / "panel_rounds.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    seen, rounds = set(), 0
    if log.exists():
        for ln in log.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            try:
                rec = json.loads(ln)
            except ValueError:
                continue
            # A LINE FROM BEFORE THIS FIX carries no cards. It counted as a round when it was
            # written and it still does, because rewriting history to fit a new rule would make
            # the number mean two things inside one file.
            if rec.get("counted", True):
                rounds += 1
            seen.update(rec.get("cards") or [])
    digests = card_digests(judges)
    repeats = [d for d in digests if d in seen]
    counted = not repeats
    if counted:
        rounds += 1
    with log.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"date": date, "cards": digests, "counted": counted,
                             "repeat_cards": repeats}) + "\n")
    return rounds, repeats


def apply_ladder(verdict: dict, date: str) -> dict:
    """THE LADDER, the sibling's gate (owner, 2026-09-24). From the rubric's `ladder_from`, `ship`
    is judged against THIS round's rung, and at the round cap the finished deck ships whatever it
    scored. `run_complete.py` reads the same rubric block, so there is one ladder and not two.

    A deck under its rung is a work order, never a hold: the owner's words are "there's never a
    reason to stop editing it to actually just meet the standard". A hard fail still stops the
    deck at any round, because it is repaired and never shipped.
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import run_complete as rc
    import re
    lf = rc.ladder_from()
    if not lf or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(date)) or str(date) < lf:
        return verdict
    need = rc.rung(verdict.get("rounds"))
    verdict["rung"] = need
    fails = verdict.get("hard_fails") or []
    headline = verdict.get("weighted_score")
    verdict["ship"] = (not fails) and headline is not None and (need is None or headline >= need)
    verdict.pop("hold_reason", None)
    if not fails and need is not None and headline is not None and headline < need:
        verdict["work_order"] = (
            f"no judge found a hard fail, and the median {headline} is under this round's rung of "
            f"{need}. KEEP EDITING: fix the judges' named defects, re-render and re-score. At the "
            f"round cap the finished deck ships whatever it scored")
    elif not fails and need is None and headline is not None and headline < verdict.get("threshold", headline):
        verdict["shortfall"] = (
            f"at the round cap the finished deck ships at {headline}, "
            f"{round(verdict['threshold'] - headline, 3)} under the {verdict['threshold']} top rung. "
            f"Name that in the email and the run record")
    return verdict


def apply_craft_floor(verdict: dict, date: str, out_root: Path | None = None) -> dict:
    """THE CRAFT FLOOR (2026-10-03, the sibling product's). `run_complete.py` carries the rule and
    its reasons. This is the half that keeps the record: a deck over its rung with the art median
    under the floor and rounds left gets `ship: false` and a work order for ONE craft cycle on the
    frames the judges named, and the next counted round closes the cycle and writes `craft_cycle`
    from the two medians. The state lives in `out/<date>/craft_cycle.json`, beside the round log,
    so a re-combination of cards already scored can't close it. Nothing in it is typed by a run.
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import run_complete as rc
    import re
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(date)) or str(date) < rc.CRAFT_FLOOR_FROM:
        return verdict
    art, rounds = rc.art_of(verdict), verdict.get("rounds")
    named = [e["slide"] for e in verdict.get("artwork_weakest_frames") or []]
    state_p = Path(out_root or (REPO_ROOT / "out")) / date / "craft_cycle.json"
    state = None
    if state_p.exists():
        try:
            state = json.loads(state_p.read_text(encoding="utf-8"))
        except ValueError:
            state = None
    state = state if isinstance(state, dict) and isinstance(state.get("opened_round"), int) else None
    if state and "closed_round" not in state and isinstance(rounds, int) and rounds > state["opened_round"]:
        state.update({"closed_round": rounds, "art_after": art})
        state_p.write_text(json.dumps(state, indent=1) + "\n", encoding="utf-8")
    if state and "closed_round" in state:
        verdict["craft_floor"] = "closed"
        verdict["craft_cycle"] = {k: state.get(k) for k in
                                  ("frames", "art_before", "art_after", "opened_round", "closed_round")}
        before = state.get("art_before")
        if state.get("closed_round") == rounds and rc._num(before) and art is not None and art < before:
            verdict["craft_note"] = (
                f"the craft cycle moved the art median from {before} to {art}. The repaired frames "
                f"ship, because this score was measured on them. Name it in the run record")
        return verdict
    if verdict.get("hard_fails"):
        verdict["craft_floor"] = "waiting, because a hard fail is repaired first"
        return verdict
    if "rung" in verdict and verdict["rung"] is None:
        verdict["craft_floor"] = "capped"
        if art is not None and art < rc.CRAFT_FLOOR:
            verdict["craft_note"] = (
                f"at the round cap the craft floor stands down. The art median {art} is under "
                f"{rc.CRAFT_FLOOR} and the deck ships as it is. Name it in the run record")
        return verdict
    if art is not None and art >= rc.CRAFT_FLOOR:
        verdict["craft_floor"] = "met"
        return verdict
    if not verdict.get("ship"):
        verdict["craft_floor"] = "pending, because a deck under its rung is sent back by the work order first"
        if named and verdict.get("work_order"):
            verdict["work_order"] += (
                f". Start with the frames the judges charge the art for, in this order, slides "
                f"{', '.join(str(n) for n in named)} (`artwork_weakest_frames`), one concrete "
                f"change each")
        return verdict
    verdict["ship"] = False
    verdict["craft_floor"] = "open"
    if art is None:
        verdict["work_order"] = (
            f"CRAFT FLOOR. The median clears this round's rung and the score carries no "
            f"`{rc.ART}` median, so the floor can't be read. Re-run the three judges with "
            f"per-criterion scores")
        return verdict
    if state is None:
        state = {"opened_round": rounds, "art_before": art,
                 "weighted_before": verdict.get("weighted_score"), "frames": named}
        state_p.parent.mkdir(parents=True, exist_ok=True)
        state_p.write_text(json.dumps(state, indent=1) + "\n", encoding="utf-8")
    frames = state.get("frames") or []
    verdict["work_order"] = (
        f"CRAFT FLOOR. The median {verdict.get('weighted_score')} clears this round's "
        f"{verdict.get('rung')} rung and the art median {art} is under {rc.CRAFT_FLOOR}, with rounds "
        f"left. Run ONE craft cycle. "
        + (f"Repair slides {', '.join(str(n) for n in frames)}, the frames in "
           f"`artwork_weakest_frames`, one concrete change each, most named first. "
           if frames else
           "No judge named a frame in `artwork_weakest_frames`, which their brief requires under "
           "9, so repair the flow critic's `craft.weakest_frames` and say so in the run record. ")
        + "Then re-render those frames, run qa.py, print_ban.py and panel_ready.py, and re-score "
          "with three fresh judges. That re-score is a round, this module closes the cycle on it, "
          "and the deck then ships on the ladder. One cycle, never more")
    return verdict


def run(date: str, paths: list, out: str | None) -> int:
    judges = []
    for p in paths:
        f = Path(p)
        if not f.exists():
            print(f"panel: no judge file at {f}", file=sys.stderr)
            return 1
        judges.append(json.loads(f.read_text(encoding="utf-8")))
    verdict, probs = combine(judges)
    if verdict:
        rounds, repeats = count_round(date, judges)
        decl, why_not = believable_declared(judges)
        reconcile_rounds(verdict, rounds, decl, max_rounds())
        if decl is None and any(n is not None for n in declared_round(judges)[1]):
            verdict["rounds_declared_note"] = (
                f"the cards carry a round number and it was not believed, because {why_not}. "
                f"`rounds` is this module's own count of {rounds}")
            print(f"  note  {verdict['rounds_declared_note']}", file=sys.stderr)
        if verdict.get("rounds_disagreement"):
            print(f"  note  {verdict['rounds_disagreement']}", file=sys.stderr)
        if repeats:
            # SAID OUT LOUD, in the file and on the terminal. A re-combination that passed
            # silently is how the count drifted in the first place, and a run that does not know
            # it re-combined will write the number it was given into the record.
            verdict["rounds_note"] = (
                f"{len(repeats)} of {len(judges)} judge card(s) in this invocation had already "
                f"been scored, so this was a re-combination rather than a scoring round and the "
                f"round count did not advance. Re-run the judges to score again")
            print(f"  note  {verdict['rounds_note']}", file=sys.stderr)
    if verdict:
        apply_ladder(verdict, date)
        apply_craft_floor(verdict, date)
    for p in probs:
        print(f"  note  {p}", file=sys.stderr)
    if not verdict:
        return 1
    dest = Path(out) if out else (REPO_ROOT / "out" / date / "score.json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(verdict, indent=1) + "\n", encoding="utf-8")
    rung_now = verdict.get("rung", verdict["threshold"]) if "rung" in verdict else verdict["threshold"]
    if verdict.get("craft_floor") == "open":
        why = "CRAFT FLOOR: one craft cycle on the frames the judges named, then re-score"
    elif verdict["ship"] and "rung" in verdict and rung_now is None:
        why = "SHIP (the round cap: the finished deck ships, shortfall named)" if verdict.get("shortfall") \
            else "SHIP (the round cap, no hard fail)"
    elif verdict["ship"]:
        why = f"SHIP (over the {rung_now} rung, no hard fail)"
    elif verdict["hard_fails"]:
        why = f"{len(verdict['hard_fails'])} hard fail(s): repair them, then the deck ships"
    elif "rung" in verdict:
        why = f"KEEP EDITING, under this round's {rung_now} rung"
    else:
        why = f"HOLD, under the {verdict['threshold']} bar"
    print(f"panel: {verdict['judges']} -> median {verdict['weighted_score']}, "
          f"spread {verdict['spread']}, round {verdict['rounds']}, {why}")
    if verdict.get("craft_note"):
        print(f"  note  {verdict['craft_note']}")
    if verdict.get("work_order"):
        print(f"  work order  {verdict['work_order']}")
    print(f"panel: written to {dest}")
    return 0


# --------------------------------------------------------------------------- self-test
def self_test() -> int:
    bad = 0

    def ok(label, cond, extra=""):
        nonlocal bad
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + extra}")
        if not cond:
            bad += 1

    def j(score, fails=None, ship=True):
        return {"weighted_score": score, "hard_fails": fails or [], "ship": ship}

    BAR = 7.0          # the hermetic bar for these cases, so the rubric can move without
                       # rewriting every assertion below

    # THE REAL FINAL ROUND of 2026-08-19, with the real per-criterion scores. The three judges
    # totalled 8.09, 8.17 and 7.70. A median of TOTALS is 8.09. The per-criterion medians weight
    # out to 8.034, which is what actually shipped, and this asserts the finer method is used.
    # THE RUBRIC OF THAT DAY, six criteria, which is what those judges were scoring against.
    # Passed to `combine` as `want` so the replay stays a replay: `deck_coherence` did not exist
    # on 2026-08-19 and a case asserting a 2026-08-19 number must not require it.
    W = {"artwork_craft": 0.28, "claim_integrity": 0.20, "story_and_stakes": 0.18,
         "sequence_and_momentum": 0.12, "voice": 0.12, "variety": 0.10}

    def jc(total, per):
        return {"weighted_score": total, "hard_fails": [], "ship": True,
                "criteria": {k: {"score": v, "weight": W[k]} for k, v in per.items()}}

    A = jc(8.09, {"artwork_craft": 8.0, "claim_integrity": 8.5, "story_and_stakes": 8.0,
                  "sequence_and_momentum": 8.0, "voice": 7.5, "variety": 8.5})
    B = jc(8.17, {"artwork_craft": 7.8, "claim_integrity": 8.7, "story_and_stakes": 8.2,
                  "sequence_and_momentum": 8.2, "voice": 7.8, "variety": 9.0})
    C = jc(7.70, {"artwork_craft": 7.5, "claim_integrity": 8.5, "story_and_stakes": 7.8,
                  "sequence_and_momentum": 7.8, "voice": 7.5, "variety": 8.0})
    # ---- THE RUBRIC'S OWN SCHEMA IS REQUIRED (2026-09-16, review) ----------------------
    # Three judges all returning the SAME stale card agree perfectly with each other, and the
    # panel used to take that as completeness and weight a rubric that was missing a criterion.
    SEVEN = dict(W, deck_coherence=0.12)
    v, probs = combine([A, B, C], want=SEVEN)
    ok("a criterion the rubric declares and no judge scored is named",
       any("deck_coherence" in p and "no judge scored" in p for p in probs), str(probs))
    ok("...and the panel does NOT report a per-criterion result it could not compute",
       not v.get("criteria"), str(v.get("criteria")))

    FIVE = {k: w for k, w in W.items() if k != "variety"}
    v, probs = combine([A, B, C], want=FIVE)
    ok("a criterion the judges invented is named",
       any("'variety'" in p and "does not declare" in p for p in probs), str(probs))

    heavy = jc(8.09, {"artwork_craft": 8.0, "claim_integrity": 8.5, "story_and_stakes": 8.0,
                      "sequence_and_momentum": 8.0, "voice": 7.5, "variety": 8.5})
    heavy["criteria"]["artwork_craft"]["weight"] = 0.40
    v, probs = combine([heavy, B, C], want=W)
    ok("a judge reweighting a criterion is named",
       any("weighted 'artwork_craft' at 0.4" in p and "rubric says 0.28" in p
           for p in probs), str(probs))

    v, _ = combine([A, B, C], want=W)
    ok("the real round-five panel weights to the 8.034 that shipped",
       v["weighted_score"] == 8.034, str(v.get("weighted_score")))
    ok("...by per-criterion median rather than a median of totals",
       "per-criterion" in v["method"] and v["weighted_score"] != 8.09, v["method"])
    ok("...and ships", v["ship"] is True)
    ok("...and the per-criterion medians are kept, so a reader sees where they split",
       v["criteria"]["artwork_craft"]["score"] == 7.8, str(v["criteria"].get("artwork_craft")))

    # A criterion the judges genuinely split on is surfaced by name.
    D = jc(7.5, {"artwork_craft": 9.0, "claim_integrity": 8.5, "story_and_stakes": 8.0,
                 "sequence_and_momentum": 8.0, "voice": 7.5, "variety": 8.5})
    E = jc(7.5, {"artwork_craft": 5.0, "claim_integrity": 8.5, "story_and_stakes": 8.0,
                 "sequence_and_momentum": 8.0, "voice": 7.5, "variety": 8.5})
    v, _ = combine([D, E, A], want=W)
    ok("a criterion the judges split on by 1.5 or more is named",
       "artwork_craft" in (v.get("contested") or []), str(v.get("contested")))

    # A judge omitting criteria drops the panel to the coarse method, and says so.
    v, probs = combine([A, B, j(7.70)])
    ok("a judge with no criteria falls back to a median of totals, loudly",
       "fallback" in v["method"] and any("fell back" in p for p in probs), v["method"])

    # THE REAL ROUND ONE, where two judges found hard fails.
    v, _ = combine([j(6.32, ["slide 3 strips c2's date qualifier"], ship=False),
                    j(6.82),
                    j(6.53, ["slide 7 asserts a suppression no claim supports"], ship=False)])
    ok("the real round-one panel medians to 6.53", v["weighted_score"] == 6.53, str(v))
    ok("...and does not ship", v["ship"] is False)
    ok("...and carries BOTH judges' hard fails", len(v["hard_fails"]) == 2, str(v["hard_fails"]))

    # THE PROPERTY THAT MATTERS MOST. A high median does not outvote one hard fail.
    v, _ = combine([j(9.0), j(9.0), j(8.5, ["an unverified fact on slide 4"], ship=False)])
    ok("a 9.0 median with ONE judge's hard fail does NOT ship", v["ship"] is False, str(v))
    ok("...and the median is still reported honestly", v["weighted_score"] == 9.0, str(v))

    # Median resists a single outlier in both directions.
    v, _ = combine([j(6.0), j(7.5), j(7.6)])
    ok("one harsh judge does not sink a deck two judges cleared", v["weighted_score"] == 7.5, str(v))
    v, _ = combine([j(7.4), j(7.5), j(9.9)])
    ok("one generous judge does not carry a deck", v["weighted_score"] == 7.5, str(v))

    # A refusal with no hard fail named, from a judge whose own score CLEARS the bar, describes
    # neither a fault nor the number, and is still a refusal.
    # The scores here must CLEAR the rubric's bar for the case to be the one under test, which
    # is a refusal that names neither a fault nor the number. They were 7.5 against a 6.7 bar
    # until 2026-09-16, when the bar went to 8.0 and 7.5 stopped clearing it, which turned this
    # case into an ordinary threshold dissent and took the assertion below with it.
    v, _ = combine([j(8.6), j(8.6), j(8.6, ship=False)])
    ok("a judge returning ship:false with no hard fail still stops the deck",
       v["ship"] is False, str(v))

    # ---- WHICH KIND OF NO IT IS (2026-08-28) -------------------------------------------
    # THE INCOHERENT REFUSAL STILL FAILS CLOSED, and this is the load-bearing assertion.
    ok("...and that refusal is still recorded as a hard fail rather than a dissent",
       len(v["hard_fails"]) == 1 and "threshold_dissents" not in v, str(v))

    def jd(score, reason=None, ship=False):
        d = {"weighted_score": score, "hard_fails": [], "ship": ship}
        if reason is not None:
            d["refusal_reason"] = reason
        return d

    # THE REAL FINAL PASS ON DECK NO. 10. The integrity judge returned 6.51 with an empty
    # hard_fails list and wrote "I looked hard for one and I will not manufacture it", against a
    # 6.8 bar, on a deck whose median was 6.806. Under the old rule this synthesized a hard fail,
    # a hard fail stops a deck at any round, and the run had to argue in prose that its own gate
    # did not mean what it said.
    v, _ = combine([j(6.95), j(6.96), jd(6.51)], bar=6.8)
    ok("a threshold dissent DERIVED from the judge's own numbers is not a hard fail",
       v["hard_fails"] == [], str(v))
    ok("...and it is never silent, it is stated in the verdict",
       len(v.get("threshold_dissents") or []) == 1, str(v.get("threshold_dissents")))
    ok("...and the dissenting judge's own number is still in the median",
       6.51 in v["judges"] and v["weighted_score"] == 6.95, str(v))
    ok("...and a deck whose median clears the bar ships", v["ship"] is True, str(v))

    # ---- AND THE RUN CANNOT WRITE ITS WAY PAST THE GATE (2026-08-28, second pass) --------
    # THE HOLE THIS CLOSES OPENED INSIDE THE RUN THAT SHIPPED THE FIRST VERSION. The rule above
    # used to turn on a `refusal_reason` field read off the judge. The integrity judge scored
    # 6.51 and explained itself in prose; the field did not exist when it scored; and the RUN
    # wrote the field onto the judge's file itself, moving this panel from HOLD to SHIP on a word
    # the graded party had typed. It was labelled honestly and honest labelling is not a control.
    #
    # These four assertions are the control. A written field can no longer buy anything, and one
    # that disagrees with the judge's own numbers now stops the deck.
    ok("a threshold dissent needs NO written field at all",
       combine([j(6.95), j(6.96), jd(6.51)], bar=6.8)[0]["hard_fails"] == [], "derived")

    forged = combine([j(6.95), j(6.96), jd(7.9, "threshold")], bar=6.8)[0]
    ok("a refusal_reason a judge's own score does not support is CAUGHT",
       forged["ship"] is False and len(forged["hard_fails"]) == 1, str(forged))
    ok("...and the verdict says the field was the problem",
       "refusal_reason" in forged["hard_fails"][0], str(forged["hard_fails"]))

    # Writing the word onto a judge that already qualifies changes NOTHING, which is the point:
    # the field is inert, so there is no longer anything a run can gain by touching it.
    with_field = combine([j(6.95), j(6.96), jd(6.51, "threshold")], bar=6.8)[0]
    without    = combine([j(6.95), j(6.96), jd(6.51)], bar=6.8)[0]
    ok("...and writing it onto a judge that already qualifies buys nothing",
       with_field["ship"] == without["ship"]
       and with_field["hard_fails"] == without["hard_fails"], str(with_field))

    # ...AND THE DISSENT DOES NOT BUY A DECK ANYTHING. This is the assertion that proves the
    # change is not a widening: when the panel's own median is under the bar, a declared
    # threshold dissent leaves the deck exactly as held as it was before.
    v, _ = combine([j(6.4), j(6.5), jd(6.2, "threshold")], bar=6.8)
    ok("a declared dissent does NOT ship a deck the median holds", v["ship"] is False, str(v))
    ok("...and the hold is stated as a bar shortfall", "under the" in v.get("hold_reason", ""),
       str(v))

    # AN UNRECOGNISED REASON IS A FAULT REFUSAL. A judge cannot invent a word to get past this.
    v, _ = combine([j(9.0), j(9.0), jd(6.5, "taste")], bar=6.8)
    ok("a refusal_reason this panel cannot derive still stops the deck",
       v["ship"] is False and len(v["hard_fails"]) == 1, str(v))
    ok("...and the message names the word the judge used",
       "'taste'" in v["hard_fails"][0], str(v["hard_fails"]))

    # AN INCOHERENT DISSENT IS A FAULT REFUSAL. A judge claiming its no is about the number,
    # while its own number clears the bar, has not described its own refusal.
    v, _ = combine([j(9.0), j(9.0), jd(8.9, "threshold")], bar=6.8)
    ok("a threshold dissent from a judge whose own score clears the bar is NOT accepted",
       v["ship"] is False and len(v["hard_fails"]) == 1, str(v))
    ok("...and says the judge's own numbers do not support the field",
       "own numbers do not support" in v["hard_fails"][0], str(v["hard_fails"]))

    # AND A NAMED FAULT IS UNTOUCHED BY ANY OF THIS. A judge that names a hard fail AND calls its
    # refusal a threshold dissent is still stopped by the fault.
    v, _ = combine([j(9.0), j(9.0), {"weighted_score": 6.5, "ship": False,
                                     "refusal_reason": "threshold",
                                     "hard_fails": ["slide 6 states a decomposition no claim "
                                                    "supports"]}], bar=6.8)
    ok("a named hard fail beside a threshold reason still stops the deck",
       v["ship"] is False and len(v["hard_fails"]) == 1, str(v))
    ok("...and it is the judge's own words, not a synthesized line",
       "decomposition" in v["hard_fails"][0], str(v["hard_fails"]))

    # Disagreement is surfaced.
    v, _ = combine([j(6.2), j(7.0), j(8.1)])
    ok("judges disagreeing by more than the note threshold say so", "note" in v, str(v))
    v, _ = combine([j(7.4), j(7.5), j(7.6)])
    ok("...and judges who agree do not", "note" not in v, str(v))

    # Two judges is not a panel.
    v, probs = combine([j(7.0), j(8.0)])
    ok("a panel of two is flagged, because a median of two is a mean",
       any("median of two is a mean" in p for p in probs), str(probs))

    # A judge with no score at all.
    v, probs = combine([j(7.0), {"criteria": []}, j(7.4)])
    ok("a judge returning no score is reported rather than silently dropped",
       any("no score" in p for p in probs), str(probs))

    ok("three lenses are defined, and they differ", len(LENSES) == 3 and len(set(LENSES.values())) == 3)

    # THE BAR, WHICH THIS MODULE DID NOT READ FOR NINE ROUNDS (2026-08-26).
    v, _ = combine([j(6.52), j(7.14), j(6.36)], bar=BAR)
    ok("a 6.72 median with no hard fail does NOT ship", v["ship"] is False, str(v))
    ok("...and the file says why in words", "under the" in v.get("hold_reason", ""), str(v))
    ok("...and carries the bar it was judged against", v["threshold"] == BAR)
    ok("...and over_threshold is false", v["over_threshold"] is False)
    v, _ = combine([j(7.0), j(7.0), j(7.0)], bar=BAR)
    ok("a median exactly ON the bar ships", v["ship"] is True, str(v))
    ok("...with no hold_reason", "hold_reason" not in v)
    v, _ = combine([j(8.4), j(8.6), j(8.5, ["a fabricated figure on slide 3"], ship=False)], bar=BAR)
    ok("a hard fail still stops a deck well over the bar", v["ship"] is False, str(v))
    ok("...and hold_reason is not used for the hard-fail case, which has its own field",
       "hold_reason" not in v, str(v))
    ok("the live rubric still declares a numeric bar", isinstance(threshold(), float))

    # THE CONTRACT IS PUBLISHED WHERE THE JUDGES READ IT, AND THE TWO SPELLINGS ARE ONE. A
    # mechanism a judge has no way to invoke is GATE_LESSONS 37 pointed the other way: not a law
    # with nothing implementing it, but an implementation nothing can reach. This assertion goes
    # red if the rubric renames the field or drops the value, which is the only way they drift.
    import yaml
    _doc = yaml.safe_load(RUBRIC.read_text(encoding="utf-8"))
    _ref = (_doc or {}).get("refusal") or {}
    ok("the rubric says the refusal kind is DERIVED, not declared",
       _ref.get("derived") is True, str(_ref.get("derived")))
    ok("...and tells a judge not to emit the field at all",
       "do not" in str(_ref.get("field", "")).lower(), str(_ref.get("field"))[:90])
    ok("...and says out loud that a written one which disagrees stops the deck",
       "stops the deck" in str(_ref.get("written", "")), str(_ref.get("written"))[:90])
    ok("...and states what a fault refusal is, which is the judges' real veto",
       "hard_fails" in str(_ref.get("fault", "")), str(_ref.get("fault"))[:90])

    # ---- THE ROUND COUNTER, REPLAYED ON CAROUSEL 22 (2026-09-13) -----------------------
    #
    # Five scoring rounds, then one re-combination against a STALE integrity card while round
    # 4's bookkeeping was corrected. The old counter read the length of the file and said 6.
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        DATE = "2026-09-13"

        def card(lens, rnd, score):
            return {"lens": lens, "round": rnd, "weighted_score": score, "hard_fails": [],
                    "ship": False, "one_sentence_fix": f"{lens} {rnd}"}

        panels = [[card(l, r, s) for l in ("integrity", "craft", "reader")]
                  for r, s in enumerate([6.26, 6.46, 6.578, 6.638, 6.784], 1)]
        counts = [count_round(DATE, p, root)[0] for p in panels[:4]]
        ok("four panels of three fresh cards count as four rounds", counts == [1, 2, 3, 4],
           str(counts))

        # THE RE-COMBINATION ITSELF. Round 4's own integrity card, carried into an invocation
        # made while that round's bookkeeping was being corrected, beside two cards that had not
        # been scored before. One stale card is enough, and this is the line the whole change is
        # for: the deck was not judged again, so the round did not advance.
        stale = [panels[3][0]] + [card(l, 4, 6.7) for l in ("craft", "reader")]
        n, repeats = count_round(DATE, stale, root)
        ok("...and an invocation reusing round 4's integrity card does NOT advance the count",
           n == 4, f"counted {n}, and the counter this replaces read 5 here")
        ok("...and it names the one card it had already scored", len(repeats) == 1, str(repeats))
        ok("...and the real round 5 that followed still counts",
           count_round(DATE, panels[4], root)[0] == 5)

        # AND IT IS NOT A CAP THAT CANNOT BE REACHED. A genuine sixth panel still counts.
        sixth = [card(l, 6, 6.9) for l in ("integrity", "craft", "reader")]
        ok("...while a genuine sixth panel of fresh cards DOES advance it",
           count_round(DATE, sixth, root)[0] == 6)

        # THE OLD RULE IS WHAT THIS IS MEASURED AGAINST. Seven invocations were made above and
        # the file holds seven lines, which is the number the old counter would have returned.
        lines = (root / DATE / "panel_rounds.jsonl").read_text(encoding="utf-8").splitlines()
        ok("the log still records every invocation, counted or not",
           len([ln for ln in lines if ln.strip()]) == 7, str(len(lines)))
        ok("...so the old rule, the length of the file, would have said 7 where the truth is 6",
           len([ln for ln in lines if ln.strip()]) != 6)

        # RUNNING THE SAME CARDS AGAIN BUYS NOTHING, which is the anti-gaming assertion. Under
        # the old rule this was the cheapest way to reach a cap that ships a deck under the bar.
        before = count_round(DATE, sixth, root)[0]
        after = count_round(DATE, sixth, root)[0]
        ok("re-running one panel of cards over and over cannot climb toward the cap",
           before == after == 6, f"{before} then {after}")

        # A LINE FROM BEFORE THIS FIX still counts, so a log half written by each rule does not
        # renumber itself under the new one.
        with (root / DATE / "panel_rounds.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"date": DATE}) + "\n")
        fresh = [card(l, 9, 7.1) for l in ("integrity", "craft", "reader")]
        ok("an old-format line with no cards is still counted as the round it was",
           count_round(DATE, fresh, root)[0] == 8, "the old line plus this one")

    # ---- THE ROUND THE CARDS SAY, REPLAYED ON CAROUSEL 31 (2026-09-21) -----------------
    #
    # THE DEFECT. Three judge cards each carrying `"round": 5` were combined and the verdict
    # came back `"rounds": 2`, with `hold_reason` reading "This is a HOLD. Keep working the
    # deck" on a deck that was AT the rubric's cap of 5. The cards are archived at
    # `runs/carousel/2026-09-21/scores/` and `out/2026-09-21/panel_rounds.jsonl` holds two
    # counted lines, so both numbers are real and they are three apart. Rounds 1 to 3 were
    # scored without this counter ever being invoked, which is how the gap opened.
    #
    # WHAT IT COST, which is why this is not cosmetic. `shipped_check`'s completion gate calls
    # `run_complete.check`, whose cap path is the only one that licenses a deck under the bar
    # with no hard fail, and that path is reachable only when `rounds` has reached `max_rounds`.
    # At 2 the gate read a deck with three rounds of work left and went red on a run that had
    # spent all five.
    #
    # THE LOG WAS THE WRONG WITNESS HERE AND THE CARDS WERE THE RIGHT ONE. Rounds 1 to 3 were
    # scored by agents that never invoked this module. A log can only UNDERCOUNT and a card can
    # only OVERCOUNT, so the larger is the honest figure, and what the cards pay to be believed
    # is three distinct lenses and three distinct digests.
    def rc(rnd, lenses=("integrity", "craft", "reader"), scores=(7.2, 7.1, 7.204)):
        return [{"lens": l, "round": rnd, "weighted_score": s, "hard_fails": [], "ship": False}
                for l, s in zip(lenses, scores)]

    ok("three cards agreeing on a round number report it", declared_round(rc(5))[0] == 5)
    mixed = rc(5)
    mixed[1]["round"] = 4
    ok("...and cards that disagree with EACH OTHER report no number",
       declared_round(mixed)[0] is None, str(declared_round(mixed)))
    ok("...and name the numbers they carried", declared_round(mixed)[1] == [5, 4, 5],
       str(declared_round(mixed)[1]))
    ok("...and cards carrying no round at all are not invented for",
       declared_round([j(7.2), j(7.1)])[0] is None)

    # ---- WHAT A DECLARED ROUND HAS TO PAY TO BE BELIEVED --------------------------------
    ok("a real panel's declared round is believed", believable_declared(rc(5))[0] == 5)
    ok("two cards are not a round", believable_declared(rc(5)[:2])[0] is None)
    ok("...and three cards from ONE lens are not either",
       believable_declared(rc(5, lenses=("craft", "craft", "craft")))[0] is None)
    same = rc(5, scores=(7.2, 7.2, 7.2), lenses=("integrity", "craft", "reader"))
    for c in same:
        c["lens"] = "craft"
    ok("...and the same card three times is one card, whatever number is on it",
       believable_declared(same)[0] is None, str(believable_declared(same)))
    ok("...and the refusal says which of those it was",
       "one judge with more tokens" in (believable_declared(same)[1] or ""),
       str(believable_declared(same)[1]))
    ok("...and a card set that disagrees with itself buys nothing",
       believable_declared(mixed)[0] is None)

    # THE REAL VERDICT OF 2026-09-21. Derived 2, the cards said 5, the cap is 5, and the gate
    # downstream could not reach its cap path.
    v, _ = combine(rc(5), bar=8.0)
    v["weighted_score"] = 7.21
    v["hold_reason"] = ("no judge found a hard fail, and the median 7.21 is under the rubric's "
                        "8.0 bar. This is a HOLD. Keep working the deck")
    reconcile_rounds(v, derived=2, declared=believable_declared(rc(5))[0], cap=5)
    ok("the deck that ran five rounds carries rounds 5", v["rounds"] == 5, str(v.get("rounds")))
    ok("...and says which witness said so", v.get("rounds_source") == "the judge cards", str(v))
    ok("...and keeps the log's own number beside it rather than overwriting the record",
       v.get("rounds_derived") == 2, str(v.get("rounds_derived")))
    ok("...and states the disagreement in the file",
       "2" in v.get("rounds_disagreement", "") and "5" in v.get("rounds_disagreement", ""),
       str(v.get("rounds_disagreement")))
    ok("...and the HOLD says AT CAP rather than keep working",
       "AT CAP" in v.get("hold_reason", "")
       and "keep working" not in v.get("hold_reason", "").lower(), str(v.get("hold_reason")))
    ok("...and the verdict carries the cap flag a later reader can act on", v.get("at_cap") is True)

    # AND THE DOWNSTREAM GATE CAN NOW REACH ITS CAP PATH, which is the assertion the whole
    # change is for. This is the gate that was red, run against the number this module writes.
    import importlib.util as _ilu
    _spec = _ilu.spec_from_file_location("rc_mod", Path(__file__).with_name("run_complete.py"))
    _rc = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_rc)
    at2 = _rc._check_dict(dict(v, rounds=2), 8.0, 5)
    at5 = _rc._check_dict(dict(v, rounds=5), 8.0, 5)
    ok("run_complete says THE DECK DID NOT SHIP when `rounds` says 2 of 5",
       any("DID NOT SHIP" in x for x in at2), str(at2)[:160])
    ok("...and stops saying it once `rounds` carries the 5 the panel really ran",
       not any("DID NOT SHIP" in x for x in at5), str(at5)[:200])

    # A DECK WITH ROUNDS LEFT IS STILL TOLD TO KEEP WORKING, which is the assertion that proves
    # this is not a widening. A forged card set cannot buy the cap.
    v3, _ = combine([j(7.2), j(7.1), j(7.3)], bar=8.0)
    before_ship = v3["ship"]
    reconcile_rounds(v3, derived=2, declared=believable_declared(same)[0], cap=5)
    ok("a deck whose cards were refused keeps the log's count", v3["rounds"] == 2, str(v3))
    ok("...and is still told to keep working",
       "keep working" in v3.get("hold_reason", "").lower(), str(v3.get("hold_reason")))
    ok("...and no reconciliation changes the ship decision", v3["ship"] is before_ship is False)
    ok("...and run_complete still holds it",
       any("DID NOT SHIP" in x for x in _rc._check_dict(v3, 8.0, 5)))

    # THE LOG STILL WINS WHEN IT IS THE LARGER, so a card claiming an EARLIER round cannot walk
    # a count backwards to buy another pass.
    v5, _ = combine([j(7.2), j(7.1), j(7.3)], bar=8.0)
    reconcile_rounds(v5, derived=5, declared=2, cap=5)
    ok("a card claiming an earlier round cannot walk the count back", v5["rounds"] == 5, str(v5))
    ok("...and that deck is AT CAP", "AT CAP" in v5.get("hold_reason", ""))

    # A SHIPPING DECK HAS NO hold_reason AND STILL GETS NONE.
    v4, _ = combine([j(8.4), j(8.5), j(8.6)], bar=8.0)
    reconcile_rounds(v4, derived=5, declared=5, cap=5)
    ok("a deck that ships is given no hold_reason by any of this",
       "hold_reason" not in v4 and v4["ship"] is True, str(v4))

    ok("the live rubric still declares a numeric cap", isinstance(max_rounds(), int))

    # THE LADDER (owner, 2026-09-24), against the rubric's own rungs rather than typed numbers.
    import run_complete as _rc
    lf, cap = _rc.ladder_from(), _rc.max_rounds()
    top = _rc.rung(1)

    def lv(score, rounds, fails=()):
        return apply_ladder({"weighted_score": score, "rounds": rounds, "threshold": top,
                             "hard_fails": list(fails), "ship": False,
                             "hold_reason": "old"}, lf)

    v = lv(top, 1)
    ok("ladder: round 1 at the top rung ships", v["ship"] is True and "hold_reason" not in v, str(v))
    v = lv(round(top - 0.01, 2), 1)
    ok("ladder: under the rung is a WORK ORDER, never a hold",
       v["ship"] is False and "KEEP EDITING" in v.get("work_order", "") and "hold_reason" not in v, str(v))
    v = lv(_rc.rung(cap - 1), cap - 1)
    ok(f"ladder: round {cap - 1}'s lower rung ships a deck on it", v["ship"] is True, str(v))
    v = lv(5.0, cap)
    ok("ladder: at the cap the finished deck ships, with the shortfall named",
       v["ship"] is True and v.get("rung", 1) is None and "shortfall" in v, str(v))
    v = lv(9.5, cap, fails=["an unverified fact presented as verified"])
    ok("ladder: a hard fail still stops the deck, even on the cap", v["ship"] is False, str(v))
    v = apply_ladder({"weighted_score": 6.0, "rounds": 1, "threshold": top, "hard_fails": [],
                      "ship": False, "hold_reason": "kept"}, "2026-09-23")
    ok("ladder: a deck dated before it keeps the old verdict untouched",
       v["ship"] is False and v.get("hold_reason") == "kept" and "rung" not in v, str(v))

    # THE WEAKEST FRAMES AND THE CRAFT FLOOR (2026-10-03, the sibling's).
    wf = weakest_frames([
        {"artwork_weakest_frames": [{"slide": 6, "problem": "p", "fix": "f"}, {"slide": "04", "fix": "g"}]},
        {"artwork_weakest_frames": [{"slide": "slide-04", "problem": "q"}, {"slide": 9}]},
        {"artwork_weakest_frames": [{"slide": 4}, {"slide": True}, {"slide": 0}, "junk"]},
    ])
    ok("weakest frames: merged by slide, the most named first, a bool or a zero never a slide",
       [e["slide"] for e in wf] == [4, 6, 9] and wf[0]["named_by"] == 3 and len(wf[0]["notes"]) == 3,
       str(wf))
    ff = REPO_ROOT / "out" / "tmp"
    ff.mkdir(parents=True, exist_ok=True)
    import tempfile as _tf
    from run_complete import CRAFT_FLOOR as _CF, CRAFT_FLOOR_FROM as _CFF, ART as _ART
    with _tf.TemporaryDirectory(dir=ff) as td:
        root = Path(td)

        def cv(score, rounds, art, fails=(), named=(6, 4)):
            v = {"weighted_score": score, "rounds": rounds, "threshold": top, "hard_fails": list(fails),
                 "ship": False, "criteria": {} if art is None else {_ART: {"score": art, "weight": 0.22}},
                 "artwork_weakest_frames": [{"slide": n, "named_by": 1, "notes": []} for n in named]}
            apply_ladder(v, _CFF)
            return apply_craft_floor(v, _CFF, out_root=root)

        v = cv(top, 1, _CF - 1.0)
        ok("craft floor: over the rung with the art under it OPENS one cycle and holds the ship",
           v["ship"] is False and v["craft_floor"] == "open" and "slides 6, 4" in v["work_order"], str(v))
        st = json.loads((root / _CFF / "craft_cycle.json").read_text())
        ok("...and records what it measured, not what a run typed",
           st["opened_round"] == 1 and st["art_before"] == _CF - 1.0 and st["frames"] == [6, 4], str(st))
        v = cv(top, 1, _CF - 0.2, named=(9,))
        ok("...a re-combination in the same round neither closes it nor moves its frames",
           v["craft_floor"] == "open" and "slides 6, 4" in v["work_order"], str(v))
        v = cv(_rc.rung(2) if _rc.rung(2) is not None else top, 2, _CF - 0.5)   # round 2 is the cap since 2026-12-17
        ok("the next counted round CLOSES it, and the deck ships on the ladder",
           v["craft_floor"] == "closed" and v["ship"] is True
           and v["craft_cycle"]["art_before"] == _CF - 1.0 and v["craft_cycle"]["art_after"] == _CF - 0.5
           and v["craft_cycle"]["closed_round"] == 2, str(v))
        ok("...and run_complete accepts the record panel.py wrote",
           _rc.craft_cycle_problem(root, dict(v, rounds=2)) is None,
           str(_rc.craft_cycle_problem(root, dict(v, rounds=2))))
        v = cv(_rc.rung(2), 3, _CF - 0.5)
        ok("...and it is never opened twice", v["craft_floor"] == "closed", str(v))
        (root / _CFF / "craft_cycle.json").unlink()
        cv(top, 1, _CF - 1.0)
        v = cv(_rc.rung(2), 2, _CF - 1.5)
        ok("a cycle that closes LOWER than it opened is said, never hidden",
           v["craft_floor"] == "closed" and "craft_note" in v and str(_CF - 1.5) in v["craft_note"], str(v))
        (root / _CFF / "craft_cycle.json").unlink()
        v = cv(top, 1, _CF)
        ok("craft floor: the art ON the floor is met and the deck ships", v["craft_floor"] == "met" and v["ship"] is True, str(v))
        (root / _CFF / "craft_cycle.json").unlink(missing_ok=True)
        v = cv(round(top - 0.5, 2), 1, 6.0)
        ok("craft floor: under the rung it waits, and the work order leads with the named frames",
           v["craft_floor"].startswith("pending") and "slides 6, 4" in v.get("work_order", "")
           and not (root / _CFF / "craft_cycle.json").exists(), str(v))
        v = cv(5.0, cap, 6.0)
        ok("craft floor: at the cap it stands down and the deck ships, the shortfall said",
           v["craft_floor"] == "capped" and v["ship"] is True and "craft_note" in v, str(v))
        v = cv(top, 1, 6.0, fails=["an unverified fact"])
        ok("craft floor: a hard fail comes first", v["craft_floor"].startswith("waiting") and v["ship"] is False, str(v))
        v = cv(top, 1, None)
        ok("craft floor: no art median holds the ship rather than passing it",
           v["craft_floor"] == "open" and v["ship"] is False and "can't be read" in v["work_order"], str(v))
        v = {"weighted_score": top, "rounds": 1, "threshold": top, "hard_fails": [], "ship": True,
             "criteria": {_ART: {"score": 6.0}}}
        ok("craft floor: a deck dated before it is untouched",
           "craft_floor" not in apply_craft_floor(v, "2026-10-02", out_root=root), str(v))

    print("\npanel self-test: " + ("all passed" if not bad else f"{bad} FAILED"))
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--date")
    ap.add_argument("--judges", nargs="*", default=[])
    ap.add_argument("--out")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not (a.date and a.judges):
        ap.error("--date and --judges, or --self-test")
    return run(a.date, a.judges, a.out)


if __name__ == "__main__":
    raise SystemExit(main())
