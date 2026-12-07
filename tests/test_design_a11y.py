"""Share cards, the bill pace chart, the services counts and the a11y fixes of 2026-12-07.

Run by `site_build.py --self-test`, which CI already runs, so no workflow names this file.
Every figure asserted here is recounted independently from the ledgers rather than typed, so a
chart or a stat that drifts from its data goes red here before it reaches a reader.
"""
import gzip
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "site"))
sys.path.insert(0, str(ROOT / "scripts" / "bills"))

import agency_ai  # noqa: E402
import ai_classify  # noqa: E402
import odds  # noqa: E402
import theme  # noqa: E402
from site_pages import bills as bills_page  # noqa: E402
from site_pages import watch  # noqa: E402

TODAY = "2026-12-07"


def independent_pace(today: str) -> dict:
    """Recount AI bills filed by the same point, straight from the gzipped session files."""
    out = {}
    off = odds.offset_of("90R", today)
    for f in sorted((ROOT / "ledger" / "bills" / "past").glob("*.jsonl.gz")):
        tag = f.name.split(".")[0]
        cut = odds.dt.date.fromordinal(odds.session_start(tag).toordinal() + off).isoformat()
        n = 0
        with gzip.open(f, "rt", encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line)
                if not ai_classify.classify(r.get("caption") or "", "", r.get("subjects") or [])["ai"]:
                    continue
                filed = [a[1] for a in r["actions"] if a[2].startswith("Filed")]
                if filed and min(filed) <= cut:
                    n += 1
        out[tag] = n
    return out


class BillPaceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = bills_page.bills_ledger()

    def test_pace_matches_an_independent_recount(self):
        pace = bills_page.prefiled_pace(self.doc, TODAY)
        self.assertIsNotNone(pace)
        got = {r["tag"]: r["n"] for r in pace["rows"] if not r["now"]}
        self.assertEqual(got, independent_pace(TODAY))
        now = pace["rows"][-1]
        self.assertTrue(now["now"])
        # The live row counts every tracked bill already filed by the build day, read here
        # straight from each bill's own history rather than through the page's date helper.
        filed_by = 0
        for b in self.doc["bills"].values():
            dates = [h.get("date") or "" for h in b.get("history") or []
                     if (h.get("action") or "").startswith("Filed")]
            if not dates or min(dates) <= TODAY:
                filed_by += 1
        self.assertEqual(now["n"], filed_by)

    def test_chart_is_a_table_printing_exactly_the_computed_figures(self):
        html, allowed = bills_page.bills_index_page(self.doc, TODAY)
        sec = re.search(r'<section class="bpace".*?</section>', html, re.S)
        self.assertIsNotNone(sec, "the pace chart is drawn above the list")
        sec = sec.group(0)
        self.assertIn("<caption", sec)
        self.assertIn('scope="row"', sec)
        cells = re.findall(r'<td class="pn">([^<]+)</td>', sec)
        pace = bills_page.prefiled_pace(self.doc, TODAY)
        self.assertEqual(cells, [f"{r['n']:,}" for r in pace["rows"]])
        self.assertTrue(set(cells) <= allowed, "every printed count is authorised by the gate")
        self.assertNotRegex(re.sub(r"<[^>]+>", "", sec), r"[;:—]",
                            "house style, no colon, semicolon or em dash")
        # Bars are drawn to scale against the largest count, and only this session is lit.
        top = max(r["n"] for r in pace["rows"])
        widths = re.findall(r'class="pbar( pnow)?" style="width:([\d.]+)%"', sec)
        drawn = [r for r in pace["rows"] if r["n"]]
        self.assertEqual([float(w) for _, w in widths],
                         [round(100 * r["n"] / top, 2) for r in drawn])
        self.assertEqual([bool(n) for n, _ in widths], [r["now"] for r in drawn])

    def test_chart_palette_is_the_validated_ordinal_pair(self):
        css = theme.bills_css()
        self.assertIn(".pbar { display:block; height:18px", css)
        self.assertIn("background:var(--accent-deep)", css)
        self.assertIn(".pbar.pnow { background:var(--accent); }", css)
        pal = theme.palette()["dark"]
        self.assertGreaterEqual(theme.contrast(pal["accent-deep"], pal["bg"]), 3.0)


class ShareCardTest(unittest.TestCase):
    def test_every_bill_and_page_has_its_own_card(self):
        doc = bills_page.bills_ledger()
        cards = bills_page.bill_share_cards(doc)
        self.assertIn("og/bills.png", cards)
        for b in doc["bills"].values():
            spec = cards[f"og/bill-{b['slug']}.png"]
            self.assertEqual(spec["title"], b["number"])
            self.assertEqual(spec["chip"], b.get("status") or "")
            self.assertTrue(spec["sub"])
        self.assertIn(f"{len(doc['bills'])} bills tracked", cards["og/bills.png"]["chip"])

    def test_pages_declare_their_card_not_the_generic_one(self):
        doc = bills_page.bills_ledger()
        b = next(iter(doc["bills"].values()))
        html, _ = bills_page.bill_page(b, doc, TODAY, bills_page.bills_summaries().get(b["slug"]))
        self.assertIn(f'/og/bill-{b["slug"]}.png"', html)
        self.assertNotIn('content="https://texasaidocket.com/og.png"', html)
        index, _ = bills_page.bills_index_page(doc, TODAY)
        self.assertIn('/og/bills.png"', index)
        services = watch.services_page([], TODAY)
        self.assertIn("/og/services.png\"", services)


class ServicesTest(unittest.TestCase):
    def test_live_counts_come_from_the_ledgers(self):
        counts = dict((label, n) for n, label in watch.services_counts())
        doc = bills_page.bills_ledger()
        self.assertEqual(counts["AI bills tracked"], f"{len(doc['bills']):,}")
        buys = [r for r in agency_ai.published(agency_ai.load()) if r["kind"] == "purchase"]
        self.assertEqual(counts["Agency AI purchases read"], f"{len(buys):,}")

    def test_one_public_body_card_and_both_counts_on_the_page(self):
        html = watch.services_page([], TODAY)
        self.assertEqual(html.count('id="public-bodies"'), 1)
        self.assertIn("For Texas public bodies", html)
        self.assertIn("school district", html)
        for n, label in watch.services_counts():
            self.assertRegex(html, rf'<span class="n">{re.escape(n)}</span>'
                                   rf'<span class="l">{re.escape(label)}</span>')
        card = re.search(r'id="public-bodies".*?</div>', html, re.S).group(0)
        self.assertNotRegex(re.sub(r"<[^>]+>", "", card), r"[;:—]")


class AccessibilityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.css = theme.css()

    def test_phone_nav_is_readable_and_thumb_sized(self):
        narrow = re.search(r"@media \(max-width:56rem\) \{(.*?)\} \}", self.css, re.S).group(1)
        self.assertRegex(narrow, r"nav\.main a \{ min-height:44px;")
        phone = re.search(r"@media \(max-width:32\.5rem\) \{(.*?)\} \}", self.css, re.S).group(1)
        self.assertIn("font-size:var(--s0)", phone)
        self.assertIn("width:44px; height:44px", phone)

    def test_labels_and_table_text_have_a_reading_floor(self):
        floor = float(re.search(r"--s-1:([.\d]+)rem", self.css).group(1))
        self.assertGreaterEqual(floor * 16, 12.5, "07-design S3, 12.5 px for any value a reader reads")
        for sel in (r"(?:^|[\s}])th \{[^}]*font-size:var\(--s-1\)",
                    r"\.field label \{[^}]*font-size:var\(--s-1\)",
                    r"\.rtable th \{[^}]*font-size:var\(--s-1\)",
                    r"\.rtable td\.num \{[^}]*font-size:var\(--s-1\)"):
            self.assertRegex(self.css, sel)

    def test_sky_can_be_paused_and_honours_reduced_motion(self):
        self.assertRegex(self.css, r"\.skyhold \{ min-height:44px;")
        self.assertRegex(self.css, r"@media \(prefers-reduced-motion:reduce\) \{\s*html \{ "
                                   r"scroll-behavior:auto; \}")
        self.assertIn("animation-iteration-count:1!important", self.css)
        html = watch.services_page([], TODAY)
        self.assertIn('<button class="skyhold" type="button" hidden>Pause the sky</button>', html)
        self.assertIn("b.hidden=false", html)
        self.assertIn("el.style.animationPlayState=on?'paused':''", html)
        self.assertIn("'Play the sky'", html)
        self.assertIn("localStorage.setItem(KEY", html)


if __name__ == "__main__":
    unittest.main()
