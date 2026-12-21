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

        reports = ROOT / "harness" / "SPEC-003" / "reports"
        anc = json.loads((reports / "anc" / "security-report.json").read_text(encoding="utf-8"))
        self.assertEqual(anc["document_id"], "ANC-ANTEPROYECTO-001")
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
        self.assertNotIn("Campo JSON", synthetic_report)
        self.assertNotIn("rules[", synthetic_report)
        self.assertNotIn("concentracion_de_competencias", synthetic_report)
        aggregated = json.loads((reports / "synthetic-results.json").read_text(encoding="utf-8"))
        self.assertTrue(aggregated["not_empirical"])
        self.assertIn("anc", aggregated)
        self.assertEqual(aggregated["anc"]["failures_count"], len(anc["failures"]))
        self.assertIn("anc_report", aggregated)


if __name__ == "__main__":
    unittest.main()
