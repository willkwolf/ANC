import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC004_SCRIPTS = ROOT / "harness" / "SPEC-004" / "scripts"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SPEC004_SCRIPTS))

import spec004_engine


class Spec004PipelineTests(unittest.TestCase):
    def test_versioned_empirical_snapshots_are_reproducible_and_private(self):
        manifest = json.loads((ROOT / "harness" / "SPEC-004" / "data" / "inputs" / "empirical" / "manifest.json").read_text(encoding="utf-8"))
        errors, entries = spec004_engine.validate_dataset_manifest(manifest)
        self.assertEqual([], errors)
        self.assertEqual(2, len(entries))
        self.assertTrue(all(entry["permitted_use"] == "DESCRIPTIVE_ONLY" for entry in entries))
        secop_fields = next(entry["variables"] for entry in entries if entry["dataset_id"] == "EMP-SECOP-001")
        self.assertTrue(spec004_engine.FORBIDDEN_SECOP_FIELDS.isdisjoint(secop_fields))

    def test_missing_world_bank_values_are_preserved_not_imputed(self):
        path = ROOT / "harness" / "SPEC-004" / "data" / "inputs" / "empirical" / "world_bank" / "macro_fiscal.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertTrue(rows)
        self.assertTrue(any(row["value_missing"] == "true" and row["value"] == "" for row in rows))
        self.assertTrue(all(row["value_missing"] in {"true", "false"} for row in rows))

    def test_hash_and_sensitive_field_violations_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / "secop.csv"
            path.write_text("month,proveedor_adjudicado\n2024-01,Example\n", encoding="utf-8")
            manifest = {
                "datasets": [{
                    "id": "EMP-SECOP-001",
                    "path": "secop.csv",
                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                    "rows": 1,
                    "variables": ["month", "proveedor_adjudicado"],
                    "permitted_use": "DESCRIPTIVE_ONLY",
                }]
            }
            with patch.object(spec004_engine, "REPO_ROOT", root):
                errors, _ = spec004_engine.validate_dataset_manifest(manifest)
            self.assertTrue(any("campos sensibles" in error for error in errors))
            manifest["datasets"][0]["sha256"] = "0" * 64
            with patch.object(spec004_engine, "REPO_ROOT", root):
                errors, _ = spec004_engine.validate_dataset_manifest(manifest)
            self.assertTrue(any("hash no coincide" in error for error in errors))

    def test_contradictory_execution_counters_are_rejected(self):
        counters = {
            "cases_indexed": 1,
            "cases_prepared": 1,
            "cases_executed": 0,
            "cases_passed": 1,
            "cases_failed": 0,
            "cases_blocked": 0,
            "cases_skipped": 0,
            "cases_invalidated_missing_evidence": 0,
            "experiments_executed": 5,
            "empirical_experiments_completed": 0,
        }
        errors = spec004_engine.validate_execution_summary(counters, claimed_all_executed=True)
        self.assertTrue(any("excede cases_executed" in error for error in errors))
        self.assertTrue(any("todos los casos ejecutados" in error for error in errors))

    def test_runner_generates_c1_c5_matrix_and_keeps_formal_pending(self):
        result = subprocess.run(
            [sys.executable, "-B", str(SPEC004_SCRIPTS / "run_spec004.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        reports = ROOT / "harness" / "SPEC-004" / "reports"
        summary = json.loads((reports / "summary.json").read_text(encoding="utf-8"))
        machine = json.loads((reports / "machine-output.json").read_text(encoding="utf-8"))
        self.assertEqual("PARTIAL", summary["status"])
        self.assertEqual(summary["meta_tests_total"], summary["meta_tests_passed"])
        self.assertEqual(["C1", "C2", "C3", "C4", "C5"], [item["id"] for item in machine["acceptance_matrix"]])
        self.assertTrue(all(item["formal_status"] == "PENDING" and not item["superada_formalmente"] for item in machine["acceptance_matrix"]))
        gates = {gate["gate"]: gate["status"] for gate in machine["gates"]}
        self.assertEqual("BLOCKED", gates["G6"])
        self.assertEqual("BLOCKED", gates["G7"])
        self.assertIsNone(machine["universal_score"])
        self.assertEqual({f"FIS-{index:02d}" for index in range(1, 9)}, {log["case_id"] for log in machine["scenarios"] if log["family"] == "FIS"})

    def test_integral_pipeline_links_layers_without_overwriting_mx_models(self):
        mx_paths = [ROOT / "harness" / "SPEC-003" / "game" / "models" / f"MX-{index:02d}.json" for index in range(1, 5)]
        before = {path: path.read_bytes() for path in mx_paths}
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "harness" / "SPEC-003" / "scripts" / "run_research.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        self.assertEqual(before, {path: path.read_bytes() for path in mx_paths})
        synthetic = json.loads((ROOT / "harness" / "SPEC-003" / "reports" / "synthetic-results.json").read_text(encoding="utf-8"))
        self.assertIn("spec004", synthetic)
        self.assertEqual("PARTIAL", synthetic["spec004"]["status"])
        report = (ROOT / "harness" / "SPEC-003" / "reports" / "synthetic-report.md").read_text(encoding="utf-8")
        self.assertIn("Validación SPEC-004", report)
        self.assertIn("C1", report)
        self.assertIn("Distinción operativa", report)
        research = (ROOT / "harness" / "SPEC-003" / "reports" / "research-report.md").read_text(encoding="utf-8")
        self.assertIn("Validación SPEC-004", research)


if __name__ == "__main__":
    unittest.main()
