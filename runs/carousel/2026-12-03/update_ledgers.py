#!/usr/bin/env python3
"""update_ledgers.py for 2026-12-03, carousel no. 93. Appends one entry to each variety ledger,
the artwork values measured off the final renders by deck_coherence and layout_check's own
functions, the caption's counts measured off caption.txt. Then ledger_check --derive rewrites the
caption exclusion lists."""
import json, re, sys, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = Path("/home/user/TexasAIDocket")
sys.path.insert(0, str(ROOT / "scripts/carousel"))
import deck_coherence as DC, layout_check as LC
from PIL import Image
D, N = "2026-12-03", 93
OUT = ROOT / "out" / D
L = ROOT / "ledger/carousel"
def add(name, entry):
    p = L / f"{name}.json"; t = json.loads(p.read_text())
    t["entries"] = [e for e in t["entries"] if e.get("date") != D] + [entry]
    p.write_text(json.dumps(t, indent=1, ensure_ascii=False) + "\n")
frames = [OUT / "render" / f"slide-{i:02d}.png" for i in range(1, 10)]
med = [round(DC.median_lstar(f), 1) for f in frames]
d = [abs(a - b) for a, b in zip(med, med[1:])]
ACC = json.loads((OUT / "accent.json").read_text())["hex"]
acc = [round(LC.accent_coverage(Image.open(f).convert("RGB"), ACC), 4) for f in frames]
add("topics", {"date": D, "carousel_no": N, "docket_item": "tx-2026-0138", "related_items": [],
 "instrument": "Lubbock Lights' report of the December 1st, 2026 Lubbock City Council meeting and its preview of the agenda, fetched December 3rd, 2026. The city's agenda and ordinance PDFs sit on a host whose robots.txt disallows this project and were not used.",
 "topic": "On December 1st, 2026 the Lubbock City Council voted 6 to 1 to postpone its proposed zoning rules for large data centers to January 26th, 2027, and voted 7 to 0 to advance a separate water reservation fee on first reading. The draft would cap noise at 57 decibels at the property line, set buildings 300 feet back from property outside the industrial districts and on-site power 500 feet back. The fee covers developments projected to use at least 100,000 gallons of city water a day, staff estimate $2,264 a month at the threshold, and the city keeps it if no building permit follows. A 90 day moratorium has its second hearing December 10th. Nothing is adopted.",
 "angle": "Every limit in the draft is measured from a property line, so the deck is a line on the ground. Flagged survey stakes behind a house, the hearing room, the building setback as a football field drawn from a roof, the power setbacks grooved into a plan, a sound meter over the pin, a day of water at the threshold as a cube, the fee as a stock tank held back among empty ones, a steel calendar rule, and the stake seen back from the field.",
 "angle_note": "Flagging pink means a line on the ground that the draft's limits are measured along, and nothing else. The draft is never drawn as adopted and no data center is drawn. The cube is drawn to illustrate one day at the threshold.",
 "entities": ["Lubbock City Council", "City of Lubbock", "Mark McBrayer", "Matt Wade", "Lubbock Lights"],
 "places": ["Lubbock", "Lubbock County"],
 "what_was_refused": "The city's agenda item and ordinance PDFs, refused for robots.txt. Houston Methodist's AI story for want of a primary source. Any statement that a data center is coming to Lubbock. Any claim the fee or the rules are adopted.",
 "keywords": ["Lubbock", "data center zoning", "setback", "noise limit", "water reservation fee", "moratorium", "City Council", "South Plains", "property line", "first reading"]})
add("artwork", {"date": D, "carousel_no": N,
 "written_from": "deck_coherence's median L* per frame at 432 px off the final renders, layout_check's accent share, by update_ledgers.py.",
 "register": "BESPOKE, LOOK V2 people tone, nine slide artists. Flagged pine lath stakes on a pink string across harvested cotton stubble behind a brick ranch house (1), the council chamber from the public seats with a resident at the lectern (2), a football field drawn from a house roof across red soil to a property pin (3), a plan relief with 500 and 1,000 foot copper grooves from a row of roofs (4), a sound level meter on a tripod over a pink capped property pin at dusk (5), one day of water at the threshold as a glass cube on a caliche lot beside a person (6), five galvanized stock tanks in a plan relief with one held full (7), a steel calendar rule on walnut with brass pins at the hearing and the return date (8), the flagged stake seen back from the field to the fence with the resident at the gate (9).",
 "structural_laws": [],
 "techniques": ["a staked survey line in a field behind a house", "a civic interior from the public's seats", "an aerial scale comparison drawn from a roof", "a plan relief of measured grooves", "a macro instrument over a survey pin", "a volume made visible beside a person", "a counted plan relief with one filled", "a studio macro of a calendar rule with pins", "the cover's line seen back from its far end under a long lens"],
 "value": {"per_frame_median_L": med, "deck_median_L": sorted(med)[4], "max_adjacent_delta": round(max(d), 1), "mean_adjacent_delta": round(sum(d) / len(d), 2), "note": "Measured by deck_coherence's median_lstar at 432 px off the final renders."},
 "accent": {"hex": ACC, "name": "flagging_pink", "frames_above_floor": [i + 1 for i, a in enumerate(acc) if a >= LC.ACCENT_PRESENT], "share": acc, "note": "A line on the ground that the draft's limits are measured along, only."},
 "ground": {"hex": "#ff9f62", "note": "People tone periwinkle sky and apricot key over South Plains red soil."}})
cap = (OUT / "caption.txt").read_text().strip()
import caption_check as CC
rate, commas, words = CC.comma_rate(cap)
mv = json.loads((OUT / "caption_moves.json").read_text())
add("captions", {"date": D, "carousel_no": N, "opening_move": mv["opening_move"], "structure": mv["structure"],
 "closing_move": mv["closing_move"],
 "first_line": cap.splitlines()[0], "words": words, "commas": commas, "commas_per_100w": rate,
 "chars": len(cap), "hashtags": re.findall(r"#\w+", cap),
 "critic_note": mv["critic_note"], "move_note": mv["move_note"]})
subprocess.run([sys.executable, str(ROOT / "scripts/carousel/ledger_check.py"), "--derive"], check=True, cwd=ROOT)
print("ledgers:", med, acc)
