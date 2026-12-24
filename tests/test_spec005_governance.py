import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC005 = ROOT / "harness" / "SPEC-005"


class Spec005GovernanceTests(unittest.TestCase):
    def test_governance_report_preserves_blocked_implementation_state(self):
        result = subprocess.run(
            [sys.executable, "-B", str(SPEC005 / "scripts" / "run_spec005.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        report = json.loads((SPEC005 / "reports" / "governance-report.json").read_text(encoding="utf-8"))
        self.assertEqual(report["status"], "proposed")
        self.assertEqual(report["validation_status"], "passed")
        self.assertIs(report["implementation_ready"], False)
        gates = {gate["gate"]: gate["status"] for gate in report["gates"]}
        self.assertEqual(gates["G0"], "BLOCKED")
        self.assertEqual(gates["G3"], "PARTIAL")
        self.assertEqual(gates["G7"], "PARTIAL")
        self.assertEqual(len(report["legacy_fixtures"]), 12)
        self.assertTrue(all(len(item["sha256"]) == 64 for item in report["legacy_fixtures"]))
        matrix = json.loads((SPEC005 / "contracts" / "scenario-matrix.json").read_text(encoding="utf-8"))
        self.assertEqual(len(matrix["scenarios"]), 17)
        schema = json.loads((SPEC005 / "contracts" / "model-contract.schema.json").read_text(encoding="utf-8"))
        for field in ("information", "strategies", "preferences", "solution", "reproducibility"):
            self.assertIn(field, schema["required"])
        markdown = (SPEC005 / "reports" / "governance-report.md").read_text(encoding="utf-8")
        self.assertIn("Implementación lista: `false`", markdown)
        self.assertIn("G0 | BLOCKED", markdown)
        self.assertIn("No se copió, vendorizó, enlazó ni distribuyó código OGE", markdown)


if __name__ == "__main__":
    unittest.main()
