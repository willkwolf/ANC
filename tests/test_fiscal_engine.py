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
        self.model = run_anc.load_proposal(ROOT / "anc" / "inputs" / "propuesta-anc.md")

    def test_fiscal_assessment_distinguishes_synthetic_and_formal_results(self):
        report = fiscal_engine.evaluate_fiscal_architecture(self.model)
        self.assertEqual("PARTIAL", report["status"])
        self.assertFalse(report["formal_spec004_executed"])
        self.assertTrue(all(not item["superada_formalmente"] for item in report["acceptance"].values()))
        self.assertEqual(5, len(report["criteria"]))
        self.assertEqual(8, len(report["scenarios"]))
        self.assertGreaterEqual(report["summary"]["scenarios_passed_synthetic"], 5)
        self.assertLessEqual(report["summary"]["scenarios_partial"], 3)
        criteria = {item["id"]: item["status"] for item in report["criteria"]}
        self.assertEqual("PASS_SYNTHETIC", criteria["C1"])
        self.assertEqual("PASS_SYNTHETIC", criteria["C3"])
        self.assertEqual("PASS_SYNTHETIC", criteria["C4"])
        self.assertEqual("PARTIAL", criteria["C5"])
        self.assertTrue(report["not_empirical"])

    def test_unknown_control_is_rejected(self):
        model = copy.deepcopy(self.model)
        model["fiscal_architecture"]["criteria"][0]["required_controls"].append("control_inexistente")
        with self.assertRaises(ValueError):
            fiscal_engine.evaluate_fiscal_architecture(model)

    def test_numbered_and_new_article_sources_are_extracted(self):
        blocks = run_anc.extract_source_blocks(ROOT / "anc" / "inputs" / "propuesta-anc.md")
        for article_id in ["334", "346", "357", "S", "U", "V", "W", "X", "Y", "Z"]:
            self.assertIn(article_id, blocks)
            self.assertTrue(blocks[article_id]["text"].startswith(f"Artículo {article_id}."))
            self.assertIn("12. Integración ANC-ARQ-004", blocks[article_id]["section"])
            self.assertGreater(blocks[article_id]["line"], 0)

    def test_single_input_contains_versioned_model_and_integrated_addendum(self):
        self.assertEqual("ANC-ANTEPROYECTO-002", self.model["document_id"])
        self.assertEqual("0.4", self.model["version"])
        self.assertEqual("ANC-ARQ-004", self.model["integrated_addendum"]["id"])
        self.assertIn("territorial_commons_architecture", self.model)
        territorial = self.model["territorial_commons_architecture"]
        self.assertEqual("0.4", territorial["version"])
        expected_units = {"macrocuenca", "cuenca", "subcuenca", "microcuenca", "acuifero"}
        self.assertTrue(expected_units <= set(territorial["functional_units"]))
        source_register = json.loads(
            (ROOT / "harness" / "SPEC-004" / "data" / "inputs" / "sources" / "source-register.json").read_text(encoding="utf-8")
        )
        registered_ids = {source["id"] for source in source_register["sources"]}
        self.assertTrue(set(territorial["legal_sources"]) <= registered_ids)

        graph = {}
        nodes = set()
        for edge in self.model["dependencies"]:
            graph.setdefault(edge["from"], []).append(edge["to"])
            graph.setdefault(edge["to"], [])
            nodes.update([edge["from"], edge["to"]])
        indegree = {node: 0 for node in nodes}
        for source, targets in graph.items():
            for target in targets:
                indegree[target] += 1
        ready = [node for node, degree in indegree.items() if degree == 0]
        visited = 0
        while ready:
            node = ready.pop()
            visited += 1
            for target in graph.get(node, []):
                indegree[target] -= 1
                if indegree[target] == 0:
                    ready.append(target)
        self.assertEqual(len(nodes), visited, "La arquitectura de dependencias no debe introducir ciclos.")

        manifest = json.loads((ROOT / "harness" / "SPEC-003" / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual("0.7.0", manifest["version"])
        self.assertEqual("0.4", manifest["anc"]["proposal_version"])
        self.assertEqual("embedded_json", manifest["anc"]["model_source"])
        self.assertTrue(manifest["anc"]["single_input"])
        self.assertFalse(manifest["anc"]["formal_spec004_executed"])


if __name__ == "__main__":
    unittest.main()
