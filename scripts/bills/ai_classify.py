#!/usr/bin/env python3
"""ai_classify.py: decide whether a Texas bill is an AI bill, from its own official words.

WHAT IT READS. A bill's caption (the "Relating to ..." line the Legislature prints on every bill),
plus its description and subject terms where the data carries them. Nothing else. The decision has
to be one a reader can check against the bill itself, so it never rests on a news story or on a
model's opinion of the bill.

WHAT IT RETURNS. `ai` (bool), a `tier` and the exact `reasons`, which are the phrases in the
bill's own words that put it on the list. The reasons are published on the bill page, so a wrong
inclusion is visible and arguable rather than silent.

THE THREE TIERS.
    core            the bill is about AI itself: artificial intelligence, machine learning,
                    generative systems, algorithms that decide things about people, chatbots.
    synthetic_media deepfakes and other media an AI system made or altered.
    adjacent        the infrastructure and uses the Docket already covers: data centers,
                    facial recognition and biometric identifiers, autonomous vehicles.

WHY A WORD LIST AND NOT A MODEL. Every inclusion has to cite its reason in the bill's own text,
and a phrase list does that by construction. The traps are the words that look like AI and are
not, and each one is pinned in the self-test:
"automated external defibrillator", "synthetic cannabinoid", "automated traffic enforcement".

    ai_classify.py --self-test
    ai_classify.py "Relating to the use of artificial intelligence by state agencies."
"""
from __future__ import annotations

import argparse
import json
import re
import sys

# Each rule is (tier, label, compiled pattern). The label is what the page prints as the reason.
_R = lambda p: re.compile(p, re.I)  # noqa: E731

RULES: list[tuple[str, str, re.Pattern]] = [
    ("core", "artificial intelligence", _R(r"\bartificial[\s-]+intelligen(?:ce|t)\b")),
    ("core", "artificial intelligence", _R(r"\bA\.?I\.?(?=\s+(?:system|model|tool|technolog|generated|chatbot|companion))")),
    ("core", "machine learning", _R(r"\bmachine[\s-]+learning\b")),
    ("core", "generative system", _R(r"\bgenerative\b")),
    ("core", "large language model", _R(r"\blarge[\s-]+language[\s-]+models?\b")),
    ("core", "neural network", _R(r"\bneural[\s-]+networks?\b")),
    ("core", "chatbot", _R(r"\bchat[\s-]?bots?\b|\bcompanion\s+(?:chatbot|platform|application)s?\b")),
    ("core", "algorithm", _R(r"\balgorithm(?:s|ic)?\b")),
    ("core", "automated decision", _R(r"\bautomated\s+(?:employment\s+)?decision")),
    ("core", "automated decision", _R(r"\bautomated\s+(?:systems?|tools?)\s+(?:to|that|used\s+to)\s+(?:make|assist|determine|screen|evaluate|deny|approve)")),
    ("core", "high-risk system", _R(r"\bhigh[\s-]+risk\s+(?:artificial|automated|algorithmic|AI)\b")),
    ("synthetic_media", "deepfake", _R(r"\bdeep[\s-]?fakes?\b")),
    ("synthetic_media", "synthetic media", _R(r"\bsynthetic\s+(?:media|images?|video|audio|voices?|content|recordings?|likeness)\b")),
    ("synthetic_media", "digital replica", _R(r"\bdigital\s+replicas?\b")),
    ("synthetic_media", "artificially generated media", _R(r"\b(?:artificially|computer|digitally)[\s-]+(?:generated|created|altered|manipulated)\b")),
    ("synthetic_media", "altered media", _R(r"\b(?:altered|manipulated)\s+(?:sexual|intimate|visual|media|images?|video|audio)\b")),
    ("adjacent", "data center", _R(r"\bdata[\s-]+cent(?:er|re)s?\b")),
    ("adjacent", "facial recognition", _R(r"\bfacial[\s-]+recognition\b")),
    ("adjacent", "biometric identifier", _R(r"\bbiometric\b")),
    ("adjacent", "autonomous vehicle", _R(r"\bautonomous\s+(?:motor\s+)?vehicles?\b|\bautomated\s+(?:motor\s+)?vehicles?\b|\bautomated\s+driving\b")),
    ("adjacent", "autonomous system", _R(r"\bautonomous\s+(?:systems?|drones?|aircraft|technology)\b")),
]

# Phrases that contain a trigger word and are not about AI. Removed from the text before the rules
# run, so a bill about both (a defibrillator AND an algorithm) still matches on the algorithm.
FALSE_FRIENDS = [
    _R(r"\bautomated\s+external\s+defibrillators?\b"),
    _R(r"\bautomated\s+traffic\s+(?:control|enforcement)\b"),
    _R(r"\bautomated\s+teller\s+machines?\b"),
    _R(r"\bsynthetic\s+(?:cannabinoids?|marihuana|marijuana|drugs?|substances?|opioids?|turf|fibers?|rubber)\b"),
    _R(r"\bcomputer[\s-]+generated\s+(?:lottery|drawing|random)\b"),
]

TIER_ORDER = ("core", "synthetic_media", "adjacent")


def _clean(text: str) -> str:
    t = " ".join(str(text or "").split())
    for ff in FALSE_FRIENDS:
        t = ff.sub(" ", t)
    return t


def classify(caption: str, description: str = "", subjects=None) -> dict:
    """Classify one bill. Pure, deterministic, no network."""
    text = _clean(" | ".join([caption or "", description or "", " | ".join(subjects or [])]))
    reasons: list[str] = []
    tiers: set[str] = set()
    for tier, label, pat in RULES:
        if pat.search(text) and label not in reasons:
            reasons.append(label)
            tiers.add(tier)
    tier = next((t for t in TIER_ORDER if t in tiers), None)
    return {"ai": tier is not None, "tier": tier, "reasons": reasons}


# Real Texas caption shapes. Each false case is a phrase that once looked like a hit.
CASES = [
    ("Relating to regulation of the use of artificial intelligence systems in this state; providing civil penalties.", True, "core"),
    ("Relating to the use of an automated employment decision tool by an employer.", True, "core"),
    ("Relating to the disclosure of algorithmic pricing by a landlord.", True, "core"),
    ("Relating to minors' use of companion chatbots.", True, "core"),
    ("Relating to the creation of a deep fake video intended to influence an election.", True, "synthetic_media"),
    ("Relating to the criminal offense of producing or distributing certain sexually explicit visual material created with a computer-generated or digitally altered image.", True, "synthetic_media"),
    ("Relating to the interconnection of large loads, including data centers, to the ERCOT power grid.", True, "adjacent"),
    ("Relating to the use of facial recognition technology by a law enforcement agency.", True, "adjacent"),
    ("Relating to the operation of automated motor vehicles.", True, "adjacent"),
    ("Relating to the placement of automated external defibrillators in public schools.", False, None),
    ("Relating to the regulation of synthetic cannabinoids; creating a criminal offense.", False, None),
    ("Relating to the use of automated traffic enforcement systems.", False, None),
    ("Relating to the property tax exemption for certain residence homesteads.", False, None),
    ("Relating to the computer-generated drawing of lottery numbers.", False, None),
    ("Relating to automated external defibrillators and the use of artificial intelligence in emergency dispatch.", True, "core"),
]


def self_test() -> int:
    bad = 0
    for caption, want_ai, want_tier in CASES:
        got = classify(caption)
        if got["ai"] != want_ai or got["tier"] != want_tier:
            bad += 1
            print(f"FAIL {caption!r}: want {want_ai}/{want_tier}, got {got}")
    # A rule that can never fire is a rule nobody is checking. Every tier must be reachable.
    seen = {classify(c)["tier"] for c, _, _ in CASES}
    for t in TIER_ORDER:
        if t not in seen:
            bad += 1
            print(f"FAIL tier {t} is never produced by the cases")
    print(f"ai_classify self-test: {len(CASES) - bad if bad < len(CASES) else 0}/{len(CASES)} ok"
          if not bad else f"ai_classify self-test: {bad} failure(s)")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("caption", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.caption:
        ap.error("give a caption or --self-test")
    print(json.dumps(classify(a.caption), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
