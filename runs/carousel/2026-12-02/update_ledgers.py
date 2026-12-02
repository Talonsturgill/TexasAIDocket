#!/usr/bin/env python3
"""update_ledgers.py for 2026-12-02, carousel no. 92. Appends one entry to each variety ledger,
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
D, N = "2026-12-02", 92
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
add("topics", {"date": D, "carousel_no": N, "docket_item": "tx-2026-0261", "related_items": [],
 "instrument": "The Comptroller's recommendation packet and application for JETI application J0055, posted November 23rd and 24th, 2026, fetched December 2nd, 2026, with KCEN's and Manufacturing Dive's reports of the county release.",
 "topic": "TSMC Arizona Corporation applied under the Texas JETI Act for a College Station ISD school tax limitation on a proposed leading edge chip campus in Brazos County. The Comptroller estimates the plant's school levy at $759,302,247 without the limitation and $405,174,120 with it, a gross benefit of $354,128,128, and its twenty year table counts $123,575,386 of the loss before the incentive period starts in 2032. The bond is $35,412,813. TSMC weighs Texas against Arizona, for this site its executed agreement is with a land broker, and the governor and the board still have to approve.",
 "angle": "Twenty years of a school levy standing in a Brazos County field. The Comptroller's table as a rail of concrete pillars with the estimated loss cast in gold, then the cut, the first incentive year in brick, the table as a machined plate, where it ends, the bond as a weight lifted from its case, a shut gate and the board room.",
 "angle_note": "Brazos gold means the estimated school levy loss as the Comptroller's table counts it, and nothing else. The county's $22.6 billion and 2,099 jobs are named as the county's. December 10th is Manufacturing Dive's report. No plant is drawn as built.",
 "entities": ["TSMC", "TSMC Arizona Corporation", "College Station ISD", "Texas Comptroller of Public Accounts", "Brazos County"],
 "places": ["Brazos County", "College Station"],
 "what_was_refused": "The application's image pages, a recommendation letter that is only an image, a jobs year only one outlet attributes, any claim that the plant will be built, any statement of who pays for the lost levy.",
 "keywords": ["TSMC", "JETI", "school tax limitation", "College Station ISD", "Brazos County", "semiconductor", "2 nanometer", "Comptroller", "tax abatement", "chip plant"]})
add("artwork", {"date": D, "carousel_no": N,
 "written_from": "deck_coherence's median L* per frame at 432 px off the final renders, layout_check's accent share, by update_ledgers.py.",
 "register": "BESPOKE, LOOK V2 explainer tone, nine slide artists. A rail of twenty concrete levy pillars with gold crowns in a Brazos County pasture, seen from the 2031 end (1), a raised red loam relief of Brazos County with a silicon die resting on it (2), a sawn concrete bar on pine saw horses with its gold offcut slid aside (3), two brick piers of 81 and 41 courses with a gold story pole in a school courtyard (4), the Comptroller's twenty year table milled into a cobalt plate with gold loss floors (5), the rail seen from its 2046 end with a person at the first plain pillar (6), a walnut case of ten gilt weights with one lifted out (7), a chained galvanized ranch gate on a caliche road with a folded sheet under the chain (8), a school board room from behind the empty public lectern (9).",
 "structural_laws": [],
 "techniques": ["a true scale field installation of measured pillars", "a county outline material relief with one object on it", "a sawn measured bar in a studio sweep", "a worm's eye of counted brick courses", "a document table as a machined plate", "the same rail from its far end against the sun", "a fitted case of counted weights with one lifted", "a vernacular gate square on at road height", "a lit interior from the public's position"],
 "value": {"per_frame_median_L": med, "deck_median_L": sorted(med)[4], "max_adjacent_delta": round(max(d), 1), "mean_adjacent_delta": round(sum(d) / len(d), 2), "note": "Measured by deck_coherence's median_lstar at 432 px off the final renders."},
 "accent": {"hex": ACC, "name": "brazos_gold", "frames_above_floor": [i + 1 for i, a in enumerate(acc) if a >= LC.ACCENT_PRESENT], "share": acc, "note": "The estimated school levy loss only."},
 "ground": {"hex": "#ffc68a", "note": "Explainer tone cerulean sky over Brazos red clay and pasture."}})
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
