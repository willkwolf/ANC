import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "harness" / "SPEC-003" / "scripts"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPTS))

import fiscal_engine
import run_anc


class FiscalEngineTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / "anc" / "inputs" / "propuesta-anc.model.json").read_text(encoding="utf-8"))

    def test_fiscal_assessment_distinguishes_synthetic_and_formal_results(self):
        report = fiscal_engine.evaluate_fiscal_architecture(self.model)
        self.assertEqual("PARTIAL", report["status"])
        self.assertFalse(report["formal_spec004_executed"])
        self.assertTrue(all(not item["superada_formalmente"] for item in report["acceptance"].values()))
        self.assertEqual(5, len(report["criteria"]))
        self.assertEqual(8, len(report["scenarios"]))
        self.assertEqual(3, report["summary"]["scenarios_passed_synthetic"])
        self.assertEqual(5, report["summary"]["scenarios_partial"])
        self.assertTrue(report["not_empirical"])

    def test_unknown_control_is_rejected(self):
        model = copy.deepcopy(self.model)
        model["fiscal_architecture"]["criteria"][0]["required_controls"].append("control_inexistente")
        with self.assertRaises(ValueError):
            fiscal_engine.evaluate_fiscal_architecture(model)

    def test_numbered_and_new_article_sources_are_extracted(self):
        blocks = run_anc.extract_source_blocks(ROOT / "anc" / "inputs" / "propuesta-anc.md")
        for article_id in ["334", "346", "357", "S", "U", "V"]:
            self.assertIn(article_id, blocks)
            self.assertTrue(blocks[article_id]["text"].startswith(f"Artículo {article_id}."))
            self.assertIn("12. Integración ANC-ARQ-004", blocks[article_id]["section"])
            self.assertGreater(blocks[article_id]["line"], 0)

    def test_baseline_and_integrated_versions_are_preserved(self):
        baseline = json.loads((ROOT / "anc" / "inputs" / "propuesta-anc-v0.1.model.json").read_text(encoding="utf-8"))
        self.assertEqual("ANC-ANTEPROYECTO-001", baseline["document_id"])
        self.assertEqual("ANC-ANTEPROYECTO-002", self.model["document_id"])
        self.assertEqual("ANC-ARQ-004", self.model["integrated_addendum"]["id"])
        manifest = json.loads((ROOT / "harness" / "SPEC-003" / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual("0.7.0", manifest["version"])
        self.assertEqual("0.2", manifest["anc"]["proposal_version"])
        self.assertFalse(manifest["anc"]["formal_spec004_executed"])


if __name__ == "__main__":
    unittest.main()
