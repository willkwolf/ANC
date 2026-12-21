import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AncPipelineTests(unittest.TestCase):
    def test_anc_security_report_is_consolidated(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "harness" / "SPEC-003" / "scripts" / "run_synthetic.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)

        source = (ROOT / "anc" / "inputs" / "propuesta-anc.md").read_text(encoding="utf-8")
        self.assertIn("Arquitectura constitucional del Estado soberano", source)
        self.assertTrue((ROOT / "anc" / "inputs" / "propuesta-anc.model.json").is_file())
        self.assertTrue((ROOT / "anc" / "inputs" / "propuesta-anc-v0.1.md").is_file())
        self.assertTrue((ROOT / "anc" / "inputs" / "propuesta-anc-v0.1.model.json").is_file())

        reports = ROOT / "harness" / "SPEC-003" / "reports"
        anc = json.loads((reports / "anc" / "security-report.json").read_text(encoding="utf-8"))
        self.assertEqual(anc["document_id"], "ANC-ANTEPROYECTO-002")
        self.assertEqual(anc["input"]["source_document"], "propuesta-anc.md")
        self.assertEqual(anc["input"]["model"], "propuesta-anc.model.json")
        self.assertTrue(anc["synthetic"])
        self.assertTrue(anc["not_empirical"])
        self.assertEqual(anc["status"], "failures_detected")
        self.assertEqual(anc["metrics"]["failures_count"], len(anc["failures"]))
        self.assertGreater(len(anc["failures"]), 0)
        self.assertGreater(len(anc["improvement_vectors"]), 0)
        for failure in anc["failures"]:
            self.assertGreaterEqual(len(failure["causal_chain"]), 2)
            self.assertTrue(failure["improvement_vector"])

        single_point = next(failure for failure in anc["failures"] if failure["id"] == "punto_unico_P")
        self.assertEqual(single_point["severity"], 0.5)

        fiscal = json.loads((reports / "anc" / "fiscal-report.json").read_text(encoding="utf-8"))
        self.assertEqual(fiscal["addendum_id"], "ANC-ARQ-004")
        self.assertEqual(fiscal["addendum_version"], "0.4")
        self.assertTrue(fiscal["synthetic"])
        self.assertTrue(fiscal["not_empirical"])
        self.assertFalse(fiscal["formal_spec004_executed"])
        self.assertEqual("PARTIAL", fiscal["status"])
        self.assertEqual(["C1", "C2", "C3", "C4", "C5"], [item["id"] for item in fiscal["criteria"]])
        self.assertEqual([f"FIS-{index:02d}" for index in range(1, 9)], [item["id"] for item in fiscal["scenarios"]])
        criteria = {item["id"]: item for item in fiscal["criteria"]}
        self.assertEqual("PASS_SYNTHETIC", criteria["C2"]["status"])
        self.assertEqual("PARTIAL", criteria["C5"]["status"])
        self.assertIn("formal_adversarial_validation", criteria["C5"]["missing_controls"])
        scenarios = {item["id"]: item for item in fiscal["scenarios"]}
        self.assertEqual("PASS_SYNTHETIC", scenarios["FIS-01"]["status"])
        self.assertEqual("PARTIAL", scenarios["FIS-06"]["status"])
        self.assertTrue(all(item["evidence_status"] == "synthetic_not_empirical" for item in fiscal["scenarios"]))
        self.assertTrue(any(
            recommendation["article"].startswith("Artículo 346.")
            and recommendation["source_text"].startswith("Artículo 346.")
            for recommendation in anc["recommendations"]
        ))

        recommendations = anc["recommendations"]
        self.assertEqual(len(recommendations), len(anc["failures"]))
        failure_ids = {failure["id"] for failure in anc["failures"]}
        required_fields = {"failure_id", "finding", "article", "problem", "mechanism", "effects", "correction", "json_field", "source", "source_text", "source_location"}
        for recommendation in recommendations:
            self.assertTrue(required_fields <= recommendation.keys())
            self.assertIn(recommendation["failure_id"], failure_ids)
            self.assertNotIn("Campo JSON", recommendation["correction"])
            self.assertTrue(recommendation["source_text"].startswith("Artículo "))
            self.assertIn("línea", recommendation["source_location"])

        synthetic_report = (reports / "synthetic-report.md").read_text(encoding="utf-8")
        self.assertIn("Evaluación de seguridad ANC", synthetic_report)
        self.assertIn("Recomendaciones para ingeniería constitucional", synthetic_report)
        self.assertIn("| Hallazgo | Artículo/regla ANC |", synthetic_report)
        self.assertIn("Revise el artículo A", synthetic_report)
        self.assertIn("Texto exacto del input asociado a los hallazgos", synthetic_report)
        self.assertIn("Artículo A. Separación de funciones ejecutivas.", synthetic_report)
        self.assertIn("Evaluación fiscal ANC-ARQ-004", synthetic_report)
        self.assertIn("Consistencia fiscal", synthetic_report)
        self.assertIn("FIS-08", synthetic_report)
        self.assertIn("validación formal SPEC-004: pendiente", synthetic_report)
        research_report = (reports / "research-report.md").read_text(encoding="utf-8")
        self.assertIn("Evaluación ANC y fiscal sintética", research_report)
        self.assertIn("Consistencia fiscal", research_report)
        self.assertNotIn("Campo JSON", synthetic_report)
        self.assertNotIn("rules[", synthetic_report)
        self.assertNotIn("concentracion_de_competencias", synthetic_report)
        aggregated = json.loads((reports / "synthetic-results.json").read_text(encoding="utf-8"))
        self.assertTrue(aggregated["not_empirical"])
        self.assertIn("anc", aggregated)
        self.assertEqual(aggregated["anc"]["failures_count"], len(anc["failures"]))
        self.assertIn("anc_report", aggregated)
        self.assertIn("fiscal_report", aggregated)
        self.assertEqual("PARTIAL", aggregated["fiscal_report"]["status"])
        self.assertEqual(8, aggregated["anc"]["fiscal_scenarios_executed"])
        self.assertFalse(aggregated["anc"]["fiscal_formal_spec004_executed"])


if __name__ == "__main__":
    unittest.main()
