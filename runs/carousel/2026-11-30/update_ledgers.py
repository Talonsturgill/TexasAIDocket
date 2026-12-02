#!/usr/bin/env python3
"""update_ledgers.py for 2026-11-30, carousel no. 91. Appends one entry to each variety ledger,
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
D, N = "2026-11-30", 91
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
add("topics", {"date": D, "carousel_no": N, "docket_item": "tx-2026-0266", "related_items": [],
 "instrument": "Rice University's November 30th, 2026 news release on its stretchable skin sensor, fetched November 30th, 2026. The Science Advances paper answered 403 and was not read.",
 "topic": "Rice University announced on November 30th that its engineers and a Sungkyunkwan University team built a stretchable skin sensor of extremely thin silicon in a soft material that separates stretching, bending and temperature in its own hardware before a deep learning model reads it. With all three channels it identified eight test objects and stimuli more than 95% of the time against approximately 72% for one mixed signal, told heated from unheated plates in 98 out of 100 measurements and kept working after 50,000 loading cycles. Rice says it could help robots, prosthetics and wearables and that more work is needed.",
 "angle": "The skin that sorts its own signals. From the patch held up to the light, through the old one-cord problem, into the oriented elements and the two layers, then every result as a physical count, to the patch still clipped to its leads on a Rice bench.",
 "angle_note": "Dusk ember means heat, the temperature the sensor reads apart from strain, and nothing else. More than 95% stays a floor and approximately 72% stays approximate, and no difference is printed. No robot, prosthetic or wearable is drawn.",
 "entities": ["Rice University", "Sungkyunkwan University", "Raudel Avila", "Science Advances"],
 "places": ["Houston", "Harris County"],
 "what_was_refused": "The paper itself (403), any thickness figure, any difference between the two accuracies, any device or product built with the sensor, and any mapping of the three channels to stretch, bend and heat.",
 "keywords": ["electronic skin", "sensor", "silicon", "touch", "deep learning", "robotics", "prosthetics", "wearables", "Rice University", "materials"]})
add("artwork", {"date": D, "carousel_no": N,
 "written_from": "deck_coherence's median L* per frame at 432 px off the final renders, layout_check's accent share, by update_ledgers.py.",
 "register": "BESPOKE, LOOK V2 wonder tone, nine slide artists. A clear peach elastomer patch held up in steel tweezers with two crossed silicon planes (1), a lab bench of three rigs whose leads twist into one braided cord (2), a TXBENCH relief of the element field with ember meanders turning cell to cell (3), an exploded orthographic stack of two ribbon planes on a blued plate (4), a three-quarter view of the eight test objects ringed round the pressed patch on lilac felt (5), two machined racks of 100 seats, 28 proud and 5 frosted (6), a stack of 98 steel shims with 2 fallen beside a heated plate (7), a dimpled strip of 50,000 cups in 50 separate tiles bent over a steel mandrel on a cobalt plate (8), the patch clipped to three leads on a maple bench under a window (9).",
 "structural_laws": [],
 "techniques": ["a backlit macro of a clear patch in tweezers", "a lab bench of rigs with leads twisting to one cord", "an element field material relief", "an exploded orthographic layer stack", "a three-quarter tray of test objects round a pressed patch", "counted seat racks in relief", "a counted shim stack with strays", "a counted dimple field relief over a mandrel", "a clipped prototype on a bench under a window"],
 "value": {"per_frame_median_L": med, "deck_median_L": sorted(med)[4], "max_adjacent_delta": round(max(d), 1), "mean_adjacent_delta": round(sum(d) / len(d), 2), "note": "Measured by deck_coherence's median_lstar at 432 px off the final renders."},
 "accent": {"hex": ACC, "name": "dusk_ember", "frames_above_floor": [i + 1 for i, a in enumerate(acc) if a >= LC.ACCENT_PRESENT], "share": acc, "note": "Heat, the temperature the sensor reads apart from strain, only."},
 "ground": {"hex": "#f2c9a8", "note": "Wonder tone peach elastomer and honey sweep under cobalt."}})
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
