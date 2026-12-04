#!/usr/bin/env python3
"""update_ledgers.py for 2026-12-04, carousel no. 94. Appends one entry to each variety ledger,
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
D, N = "2026-12-04", 94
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
add("topics", {"date": D, "carousel_no": N, "docket_item": "tx-2026-0409", "related_items": ["tx-2026-0114", "tx-2026-0202"],
 "instrument": "ERCOT's own slides to its Large Load Working Group, November 2026, on preliminary Batch Zero voltage ride-through test results, read in full from the PDF on December 4th, 2026, with ERCOT's NOGRR 289 page for the pending cooling load grace.",
 "topic": "ERCOT ran voltage ride-through tests on the computer models of about 260 large load projects in ERCOT's first large load batch from September to November 2026. By its preliminary count 31% of the tested large computational loads rode through the voltage disturbance and its chart shows 69% failing. 68% of the deficiencies were full or partial load loss and 24% slow recovery. A project whose model fails the required ride-through is not eligible for the QSA, and without a QSA it is not granted initial energization. There is a single update window, with updated models due February 1st, 2027 on a tentative timeline and first energization in Q4 2027.",
 "angle": "A lit window is how a reader already knows a thing is still on, so the deck follows a 345 kV line from a tower's foot to a hall of a hundred windows where 31 stay lit. A strip chart with a pen holding through the dip and another falling, the hundred windows, trays of load cartridges for each failure mode, an unwired frame outside a test pad, a lowered gate boom, a closed padlock and a notched rule of days at a chiller, a single open bay in a wall of closed ones, and the road to the hall as a timeline.",
 "angle_note": "Dusk gold means a load whose model stayed on through the dip, and nothing else. The test was of each project's model, so no frame shows an outage or a building going dark. No project, company, county or site is named or drawn. The cover carries no accent because the result arrives on frame 2 and 3.",
 "entities": ["ERCOT", "Large Load Working Group", "Public Utility Commission of Texas"],
 "places": ["Texas", "ERCOT region"],
 "what_was_refused": "The board update's gas queue figure, unreadable. Any quoted definition of ride-through, none found. Houston Methodist's AI return rule, journalism only. HB 605 and the plate reader bills, filings behind the crawl boundary. Any statement that a data center dropped off the grid.",
 "keywords": ["ERCOT", "Batch Zero", "voltage ride-through", "large load", "data center", "QSA", "energization", "Large Load Working Group", "dynamic model", "NOGRR 289"]})
add("artwork", {"date": D, "carousel_no": N,
 "written_from": "deck_coherence's median L* per frame at 432 px off the final renders, layout_check's accent share, by update_ledgers.py.",
 "register": "BESPOKE, LOOK V2 watch tone, nine slide artists. A worm's eye at a 345 kV lattice tower footing with a crowd of load sites along the line (1), a strip chart recorder macro with two pen traces parting at a notch (2), a data hall facade of a hundred window bays with 31 lit (3), a socket block with two trays of load cartridges, 68 knocked out and 24 half seated (4), a fenced test pad with wired sister frames and an unwired primed frame outside (5), a lowered checkpoint boom before a dark campus (6), an open padlock and a notched steel strip on a chiller panel door (7), an office window wall with one open bay framing a tower (8), the road to the hall as a timeline from the air (9).",
 "structural_laws": [],
 "techniques": ["a worm's eye at a lattice tower footing", "a studio macro of an instrument", "a raked facade with a computed count lit", "a plan relief of seated and knocked out parts", "an aerial three quarter of a fenced pad", "a low lens on a gate boom", "a close studio shot of a lock on a panel", "an interior with one open bay", "an aerial road as a timeline"],
 "value": {"per_frame_median_L": med, "deck_median_L": sorted(med)[4], "max_adjacent_delta": round(max(d), 1), "mean_adjacent_delta": round(sum(d) / len(d), 2), "note": "Measured by deck_coherence's median_lstar at 432 px off the final renders."},
 "accent": {"hex": ACC, "name": "dusk_gold", "frames_above_floor": [i + 1 for i, a in enumerate(acc) if a >= LC.ACCENT_PRESENT], "share": acc, "note": "A load whose model stayed on through the dip, only."},
 "ground": {"hex": "#ff8a5a", "note": "Watch tone violet over rose with a coral key over caliche."}})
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
