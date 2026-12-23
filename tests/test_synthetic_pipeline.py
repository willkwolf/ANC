import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SyntheticPipelineTests(unittest.TestCase):
    def test_synthetic_pipeline_generates_report_with_limitations(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "harness" / "SPEC-003" / "scripts" / "run_synthetic.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        report = (ROOT / "harness" / "SPEC-003" / "reports" / "synthetic-report.md").read_text(encoding="utf-8")
        self.assertIn("ADVERTENCIA", report)
        self.assertIn("Limitaciones acumuladas", report)
        self.assertIn("Errores de ejecución", report)
        for experiment_id in ["EXP-01", "EXP-02", "EXP-03", "EXP-04", "EXP-05"]:
            self.assertIn(experiment_id, report)
        self.assertIn("Experimentos empíricos completados: 0", report)
        self.assertIn("EXP-04 | MOD | formal_verification | SYNTHETIC_EXECUTED", report)
        self.assertIn("EXP-05 | SYN | operational_test | SYNTHETIC_EXECUTED", report)


if __name__ == "__main__":
    unittest.main()
