import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "harness" / "SPEC-004" / "scripts"))

from spec004_engine import run_meta_tests, validate_execution_summary, validate_finding


class Spec004PipelineTests(unittest.TestCase):
    def test_pipeline_generates_consistent_partial_report(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "harness" / "SPEC-004" / "scripts" / "run_spec004.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        reports = ROOT / "harness" / "SPEC-004" / "reports"
        machine = json.loads((reports / "machine-output.json").read_text(encoding="utf-8"))
        self.assertEqual(machine["spec_id"], "SPEC-004")
        self.assertEqual(machine["status"], "PARTIAL")
        self.assertEqual(len(machine["findings"]), 6)
        self.assertEqual(len(machine["rejected_findings"]), 6)
        self.assertEqual(len(machine["meta_tests"]), 17)
        self.assertTrue(all(test["status"] == "PASS" for test in machine["meta_tests"]))
        for finding in machine["findings"]:
            self.assertEqual(validate_finding(finding), [])
            self.assertTrue(finding["affected_clause"].startswith("Artículo "))
            self.assertTrue(finding["source_refs"])
            self.assertNotIn(finding["evidence_class"], {"HIS", "EMP"})
        gates = {gate["gate"]: gate["status"] for gate in machine["gates"]}
        self.assertEqual(gates["G4"], "BLOCKED")
        self.assertEqual(gates["G5"], "BLOCKED")
        self.assertEqual(gates["G6"], "BLOCKED")
        self.assertIsNone(machine["metrics"]["universal_score"])
        report = (reports / "report.md").read_text(encoding="utf-8")
        sections = [
            "## 1. Execution certificate",
            "## 2. Executive findings",
            "## 3. Findings by vector",
            "## 4. Cross-vector dependencies",
            "## 5. Historical and empirical evidence",
            "## 6. Recovery analysis",
            "## 7. False positives and rejected findings",
            "## 8. Unresolved questions",
            "## 9. Corrective requirements",
            "## 10. Regression plan",
            "## 11. Machine-readable output",
        ]
        positions = [report.index(section) for section in sections]
        self.assertEqual(positions, sorted(positions))
        for finding in machine["findings"] + machine["rejected_findings"]:
            self.assertIn(finding["finding_id"], report)
        single_point = next(finding for finding in machine["findings"] if finding["finding_id"] == "punto_unico_P")
        self.assertIn("Artículo P. Interoperabilidad y soberanía digital.", single_point["affected_clause"])

    def test_open_choices_are_rejected_as_defects(self):
        reports = ROOT / "harness" / "SPEC-004" / "reports"
        machine = json.loads((reports / "machine-output.json").read_text(encoding="utf-8"))
        rejected = {finding["finding_id"]: finding for finding in machine["rejected_findings"]}
        self.assertEqual(rejected["REJ-ambigua_G"]["requirement_status"], "DESIGN_OPTION_PENDING")
        self.assertEqual(rejected["REJ-ambigua_F"]["requirement_status"], "STATUTORY_DELEGATION")
        self.assertTrue(all(finding["finding_type"] == "FALSE_POSITIVE" for finding in rejected.values()))
        self.assertNotIn("ambigua_G", {finding["finding_id"] for finding in machine["findings"]})

    def test_meta_tests_and_execution_integrity(self):
        results = run_meta_tests()
        self.assertEqual(len(results), 17)
        self.assertTrue(all(result["status"] == "PASS" for result in results))
        reports = ROOT / "harness" / "SPEC-004" / "reports"
        certificate = json.loads((reports / "execution-certificate.json").read_text(encoding="utf-8"))
        validate_execution_summary(certificate["counters"])
        contradictory = dict(certificate["counters"])
        contradictory["cases_executed"] = 0
        with self.assertRaises(ValueError):
            validate_execution_summary(contradictory, claimed_all_executed=True)


if __name__ == "__main__":
    unittest.main()
