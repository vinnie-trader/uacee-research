"""Offline evidence integrity and reproducible delivery checks for SCRUM-24."""
import json
import unittest
from pathlib import Path

from scripts.reconcile_genesis import citation_key, reconcile, routing_rows
from scripts.render_register import render
from scripts.render_rp016 import render as render_finding

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "library/genesis-35.json").read_text())
PAPERS = DATA["papers"]


class RegisterTest(unittest.TestCase):
    def test_order_membership_and_source_uniqueness(self):
        self.assertEqual([p["id"] for p in PAPERS], [f"RP-{i:03}" for i in range(1, 36)])
        self.assertEqual(len({citation_key(p["sourceUrl"]) for p in PAPERS}), 35)
        self.assertTrue(all(p["extractionTargets"] and p["topics"] for p in PAPERS))

    def test_baseline_and_provenance(self):
        self.assertEqual(DATA["original2026-11-24"], "missing")
        self.assertEqual(DATA["sources"]["EPISTEME_Architecture_Review_v0.1.pdf"],
                         "a914d8d5a3dbef316bd8a895172fc4f7ad57348108c2ff73bc551b844b8a3819")
        self.assertEqual([p["routingPage"] for p in PAPERS], [7]*12 + [8]*12 + [9]*11)

    def test_preserve_date_and_access_caveats(self):
        self.assertEqual(PAPERS[8]["registerYear"], 2026)
        self.assertIn("2025", PAPERS[8]["sourceNote"])
        self.assertIn("2027", PAPERS[31]["sourceNote"])
        self.assertIn("blocked", PAPERS[3]["sourceNote"])
        self.assertEqual(PAPERS[8]["sourceIdentifiers"], [])

    def test_aliases_and_charter_coverage(self):
        self.assertEqual(citation_key("https://arxiv.org/html/2305.01210v3"), "arXiv:2305.01210")
        self.assertEqual(PAPERS[23]["sourceIdentifiers"], ["doi:10.1093/jamia/ocag186"])
        expected = {1:[1,3],2:[6,12,16],3:[],4:[10,11,18],5:[6,7,17],
                    6:[2,14,27],7:[21,26],8:[],9:[22,34],10:[15,29,33]}
        for question, ids in expected.items():
            self.assertEqual([i for i,p in enumerate(PAPERS,1)
                              if any(q["question"] == question for q in p["charterCitations"])], ids)

    def test_no_review_or_role_promotion(self):
        self.assertTrue(all(p["reviewState"] == "metadata-verified" and p["wholePaperReview"] == "unknown"
                            and p["contributionRole"] == "unclassified" and p["differentiationStatus"] == "unknown"
                            for p in PAPERS))

    def test_incomplete_or_duplicate_routing_fails(self):
        with self.assertRaisesRegex(ValueError, "membership"):
            routing_rows(["001 HELM baseline"])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            routing_rows(["001 HELM baseline\n001 HELM duplicate"])

    def test_duplicate_work_or_missing_crosswalk_row_fails(self):
        pages = ["\n".join(f"{i:03} title targets P2 | project site" for i in range(1, 36))]
        rows = [f"| RP-{i:03} | title | Title {i} | 2026 | [Publication record](https://example.org/{i}) |"
                for i in range(1, 36)]
        charter = "\n".join(f"| **{i}. Question** | evidence | action |" for i in range(1, 11))
        with self.assertRaisesRegex(ValueError, "membership"):
            reconcile(pages, "\n".join(rows[:-1]), charter)
        rows[-1] = rows[-1].replace(".org/35", ".org/1")
        with self.assertRaisesRegex(ValueError, "Duplicate source"):
            reconcile(pages, "\n".join(rows), charter)

    def test_rp016_private_review_receipt(self):
        folder = ROOT / "library/findings"
        receipt = json.loads((folder / "RF-016-001.check.json").read_text())
        self.assertEqual(receipt["inventoryProjection"]["sources"], [])
        self.assertEqual(receipt["inventoryProjection"]["observations"], {})
        self.assertEqual(receipt["chronosAdmission"], "not submitted")
        self.assertEqual((folder / "RF-016-001.html").read_text(), render_finding())
        anchor = json.loads((folder / "RF-016-001.json").read_text())["source"]["anchor"]
        self.assertNotIn(anchor, render())
        self.assertNotIn(anchor, render_finding())

    def test_html_matches_json(self):
        self.assertEqual((ROOT / "library/genesis-35.html").read_text(), render())


if __name__ == "__main__":
    unittest.main()
