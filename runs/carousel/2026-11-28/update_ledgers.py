#!/usr/bin/env python3
"""update_ledgers.py for 2026-11-28, carousel no. 91 (built as no. 90, renumbered when it shipped late). Appends one entry to each variety ledger,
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
D, N = "2026-11-28", 91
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
add("topics", {"date": D, "carousel_no": N, "docket_item": "tx-2026-0266", "related_items": ["tx-2026-0267"],
 "instrument": "Riot Platforms' third quarter 2026 release of November 4th and its Corsicana location page, the Texas Department of Licensing and Regulation's project filing for Riot's Corsicana data center building, and the Public Utility Commission's request for comments in Project 59999, fetched November 28th, 2026.",
 "topic": "Riot Platforms leased its whole Corsicana campus in Navarro County to an unnamed frontier AI lab on a 15 year powered land lease, with rent payable on the full leased capacity irrespective of utilization, and the utility commission's draft standard agreement for every large load joining ERCOT is open for comment.",
 "angle": "The ground is the product. An empty powered bay at true size in a field of taped bays, the county with the parcel at true map scale, the 345 kV line into the campus, an exploded pad split between what Riot delivers and what the tenant brings, an open switch with the leased capacity still tagged, the delivery phases counted as bays, a gatehouse with a blank sign, a line of yearly stakes, and the first phase lit at sunset.",
 "angle_note": "Wonder yellow means the leased capacity the rent is owed on, only. Nothing for the tenant is built. The tenant is never named or hinted at. Dollar figures are Riot's own estimates.",
 "entities": ["Riot Platforms", "Public Utility Commission of Texas", "ERCOT", "Texas Department of Licensing and Regulation"],
 "places": ["Corsicana", "Navarro County"],
 "what_was_refused": "any report naming the tenant, any claim about what the Corsicana site runs today or its energized capacity, the site of the AMD contract, and any figure for the earlier Rockdale lease.",
 "keywords": ["powered land lease", "data center", "Corsicana", "Navarro County", "large load", "ERCOT", "345 kV", "Project 59999", "public comment"]})
add("artwork", {"date": D, "carousel_no": N,
 "written_from": "deck_coherence's median L* per frame at 432 px off the final renders, layout_check's accent share, by update_ledgers.py.",
 "register": "BESPOKE, LOOK V2 wonder tone, nine slide artists. One empty powered bay at a low three quarter with capped PVC stubs and yellow tape in a field of taped bays running to a 345 kV line (1), a TXBENCH relief of Navarro County with a concrete parcel chip at true map scale and a lathed pin (2), a 345 kV lattice tower from the grass with its conductors into a substation and a terrace of bays (3), an exploded pad in a studio sweep, clay section and duct bank under a chamfered pad and transformer with a frosted glass volume of rack rows above (4), an open two blade disconnect in a cobalt switchgear bay with a yellow tag on the live bus (5), three blocks of bays on plinths at 10 MW a bay split by chalk haul roads with dated pills (6), a teal gatehouse with a blank sun faded sign and a striped boom (7), fifteen survey stakes with pink pennants across shrink cracked clay (8), the first block of forty bays lit toward a low sun beside a 345 kV tower (9).",
 "structural_laws": [],
 "techniques": ["an empty concrete pad close at a low three quarter in a field", "a raked county tray with a ringed parcel at true scale", "a worm's eye transmission tower into a substation", "an exploded cutaway of a pad in a studio sweep", "an open disconnect blade carrying the leased capacity tag", "blocks of pads counted from the air", "a gatehouse with a blank sign", "a line of survey stakes at golden hour", "a lit block of pads from a high corner oblique at low sun"],
 "value": {"per_frame_median_L": med, "deck_median_L": sorted(med)[4], "max_adjacent_delta": round(max(d), 1), "mean_adjacent_delta": round(sum(d) / len(d), 2), "note": "Measured by deck_coherence's median_lstar at 432 px off the final renders."},
 "accent": {"hex": ACC, "name": "wonder yellow", "frames_above_floor": [i + 1 for i, a in enumerate(acc) if a >= LC.ACCENT_PRESENT], "share": acc, "note": "The leased capacity the rent is owed on, only."},
 "ground": {"hex": "#5a4033", "note": "Umber blackland clay under the wonder sky, violet in shadow."}})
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
