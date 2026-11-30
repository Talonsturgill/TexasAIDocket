#!/usr/bin/env python3
"""update_ledgers.py for 2026-11-29, carousel no. 90. Appends one entry to each variety ledger,
the artwork values measured off the final renders by deck_coherence and layout_check's own
functions, the caption's counts measured off caption.txt. Then ledger_check --derive rewrites the
caption exclusion lists."""
import json, re, sys, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] if HERE.parent.name == "out" else HERE.parents[2]
sys.path.insert(0, str(ROOT / "scripts/carousel"))
import deck_coherence as DC, layout_check as LC
from PIL import Image
D, N = "2026-11-29", 90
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
add("topics", {"date": D, "carousel_no": N, "docket_item": "tx-2026-0256", "related_items": ["tx-2026-0250", "tx-2026-0245"],
 "instrument": "UT Austin's November 17th, 2026 release on Horizon opening to early users, the NSF award record 2323116 through the NSF award API and the November 2026 TOP500 list, fetched November 30th, 2026.",
 "topic": "UT Austin announced on November 17th that TACC's Horizon, the NSF Leadership-Class Computing Facility supercomputer, opened to early users with a first phase of 4,000 GPUs in a new 20 megawatt liquid cooled data center in Round Rock, No. 24 on the November 2026 TOP500 by the university's account, 132 petaflops measured and 180 projected once CPUs arrive in early 2027. The release names no first projects, no count of early users, no route to apply and no owner of the building.",
 "angle": "The machine and the creek. From the Hill Country flash flood and the iced line the research chief named, up the road to an unbranded Round Rock building with a blank sign, through the machine's figures as physical counts and lengths, to what the record leaves out and home to Williamson County.",
 "angle_note": "Lime means a figure measured or printed for Horizon, or the route of its work. Glass means a claim or a projection. No. 24 and 10 times Frontera are the university's own statements. No first project, user, owner or operator is named or drawn.",
 "entities": ["Texas Advanced Computing Center", "The University of Texas at Austin", "National Science Foundation", "NSF Leadership-Class Computing Facility", "Horizon", "Frontera", "Vista", "Fernanda Leite", "Dan Stanzione", "Katie Antypas", "John West", "TOP500"],
 "places": ["Round Rock", "Williamson County", "Hill Country"],
 "what_was_refused": "400PB of storage, any application route or deadline, any owner or operator of the Round Rock building, any power figure, any total NSF sum, any fastest in the world wording, and any claim that the flood or grid work has results.",
 "keywords": ["Horizon", "TACC", "supercomputer", "GPU", "TOP500", "Round Rock", "liquid cooling", "NSF", "research computing", "flash flood"]})
add("artwork", {"date": D, "carousel_no": N,
 "written_from": "deck_coherence's median L* per frame at 432 px off the final renders, layout_check's accent share, by update_ledgers.py.",
 "register": "BESPOKE, LOOK V2 win tone, nine slide artists. A Hill Country low water crossing in flood with a blank depth gauge and one lime route up the valley (1), a TXBENCH relief of a terraced limestone watershed cut into 4,000 tiles in 40 blocks with a lime flood path (2), a worm's eye under an iced 345 kV lattice tower with a lineworker and one lime phase (3), a raked aerial of an unbranded liquid cooled hall with 20 rooftop cells and a blank limestone entry wall (4), a milled copper cold plate with channels at 132, 140 and 180 on one scale (5), a stack of 500 teal anodised plates with plate 24 pulled out in lime (6), an oak bench with one weathered gunmetal cube and ten empty glass cubes in window light (7), a heat blued fixture plate with 201 brass slugs in one pocket and three empty pockets (8), the real county relief with Williamson raised in copper under an empty glass sleeve and glass threads to a creek and a tower (9).",
 "structural_laws": [],
 "techniques": ["a creek crossing in flood at water level", "a tiled watershed material relief", "a worm's eye under an iced transmission tower", "a raked aerial of a building with a blank sign", "a machined cold plate as a measured scale", "a counted plate stack with one pulled", "empty glass forms beside a solid block", "a fixture plate with full and empty pockets", "a county relief with one county raised"],
 "value": {"per_frame_median_L": med, "deck_median_L": sorted(med)[4], "max_adjacent_delta": round(max(d), 1), "mean_adjacent_delta": round(sum(d) / len(d), 2), "note": "Measured by deck_coherence's median_lstar at 432 px off the final renders."},
 "accent": {"hex": ACC, "name": "lime", "frames_above_floor": [i + 1 for i, a in enumerate(acc) if a >= LC.ACCENT_PRESENT], "share": acc, "note": "A figure measured or printed for Horizon, or the route of its work, only."},
 "ground": {"hex": "#ffd36a", "note": "Win tone butter floor under cerulean and teal."}})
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
