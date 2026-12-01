#!/usr/bin/env python3
"""classify.py — decide whether an official procurement record is about artificial intelligence.

WHY IT IS RULES AND NOT A MODEL

Every page this beat publishes says "this record is about AI" in the site's own voice, and the
reader is owed the reason. A rule can show its reason. The page quotes the exact words in the
agency's own record that matched, so a reader checks the call against the source in one glance
instead of trusting a score nobody can see.

TWO TIERS, AND ONLY ONE IS PUBLISHED

  PUBLISH  the agency's own text names AI in words nobody uses for anything else
           ("artificial intelligence", "machine learning", "chatbot", "large language model").
  HOLD     the text names a technique that is often AI and often not ("robotic process
           automation", "optical character recognition", "predictive analytics"). These are
           counted and kept for a person to read, never published on their own say so.

A false positive on this beat is worse than a miss. A page that calls a road resurfacing contract
an AI purchase is a public error with the agency's name on it, so ambiguity resolves to HOLD.

    classify.py "Contract for an AI chatbot pilot"     prints the decision
    classify.py --self-test
"""
from __future__ import annotations

import re
import sys

RULE_VERSION = 1

# Phrases that mean AI and nothing else. Matched case-insensitively on word boundaries.
STRONG = (
    "artificial intelligence", "machine learning", "deep learning", "generative ai",
    "gen ai", "genai", "large language model", "large language models", "llm", "llms",
    "natural language processing", "computer vision", "neural network", "neural networks",
    "chatbot", "chatbots", "chat bot", "chat bots", "conversational ai", "virtual agent",
    "intelligent document processing", "facial recognition",
    "face recognition", "chatgpt", "openai", "azure openai", "anthropic", "microsoft copilot",
    "copilot", "ai-powered", "ai powered", "ai-enabled", "ai enabled", "ai-driven",
    "ai driven", "ai-based", "ai based", "ai-assisted", "ai assisted", "ai tool", "ai tools",
    "ai platform", "ai solution", "ai solutions", "ai software", "ai model", "ai models",
    "ai services", "ai service", "ai pilot", "ai system", "ai systems", "a.i.",
)

# Often AI, often not. Recorded, never published without a person.
WEAK = (
    "robotic process automation", "rpa", "optical character recognition", "ocr",
    "predictive analytics", "predictive model", "predictive modeling", "speech recognition",
    "speech to text", "speech-to-text", "license plate recognition", "license plate reader",
    "automated decision", "automated decision system", "intelligent automation",
    "data science", "advanced analytics", "virtual assistant",
)

# "AI" alone counts only in capitals, so "Hawaii", "air" and "aid" can never match, and only
# where the source wrote the two letters as a word of their own.
BARE_AI = re.compile(r"(?<![A-Za-z0-9.&'/-])AI(?![A-Za-z0-9&'-])")
# "co-pilot" with a hyphen is the aviation seat, and aviation contracts are common.
COPILOT_SEAT = re.compile(r"co-pilot", re.I)


def _phrase(term: str) -> re.Pattern:
    body = re.escape(term).replace(r"\ ", r"[\s\-]+")
    return re.compile(rf"(?<![A-Za-z0-9]){body}(?![A-Za-z0-9])", re.I)


_STRONG = [(t, _phrase(t)) for t in STRONG]
_WEAK = [(t, _phrase(t)) for t in WEAK]


def hits(text: str) -> tuple[list[str], list[str]]:
    """The strong and weak matches in `text`, each as the exact words the source used."""
    text = text or ""
    strong: list[str] = []
    weak: list[str] = []
    scrub = COPILOT_SEAT.sub(" ", text)
    for _, rx in _STRONG:
        for m in rx.finditer(scrub):
            w = m.group(0)
            if w.lower() not in (s.lower() for s in strong):
                strong.append(w)
    for m in BARE_AI.finditer(text):
        if "AI" not in strong:
            strong.append("AI")
    for _, rx in _WEAK:
        for m in rx.finditer(text):
            w = m.group(0)
            if w.lower() not in (s.lower() for s in weak):
                weak.append(w)
    return strong, weak


def decide(*texts: str) -> dict:
    """PUBLISH, HOLD or NONE for a record, with the words that decided it."""
    strong: list[str] = []
    weak: list[str] = []
    for t in texts:
        s, w = hits(t)
        strong += [x for x in s if x.lower() not in (y.lower() for y in strong)]
        weak += [x for x in w if x.lower() not in (y.lower() for y in weak)]
    tier = "publish" if strong else ("hold" if weak else "none")
    return {"tier": tier, "matched": strong if strong else weak, "rule_version": RULE_VERSION}


CASES = [
    ("Generative AI chatbot pilot for call center", "publish"),
    ("Artificial Intelligence Services", "publish"),
    ("Azure OpenAI Service consumption", "publish"),
    ("Microsoft Copilot licenses", "publish"),
    ("Machine-learning fraud model", "publish"),
    ("AI-powered document review", "publish"),
    ("Annual maintenance of AI system", "publish"),
    ("Hawaii travel and air conditioning repair", "none"),
    ("Financial aid processing", "none"),
    ("Aircraft co-pilot training simulator", "none"),
    ("Robotic process automation bots", "hold"),
    ("OCR scanning of paper records", "hold"),
    ("Road resurfacing on SH 130", "none"),
    ("MAIN STREET AID PROGRAM", "none"),
    ("Data center hosting services", "none"),
    ("CAIRO consulting", "none"),
    ("Retain A.I. counsel", "publish"),
    ("Facial recognition software", "publish"),
]


def self_test() -> int:
    bad = 0
    for text, want in CASES:
        got = decide(text)["tier"]
        if got != want:
            print(f"FAIL {text!r}: want {want}, got {got}")
            bad += 1
    # The gate must be able to go red. A classifier that publishes everything passes nothing above.
    if decide("Hawaii")["tier"] != "none" or decide("chatbot")["tier"] != "publish":
        print("FAIL the two anchor cases")
        bad += 1
    print(f"classify self-test: {len(CASES) - bad} of {len(CASES)} cases hold")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        sys.exit(self_test())
    print(decide(" ".join(sys.argv[1:])))
